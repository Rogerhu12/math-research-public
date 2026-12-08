"""Continuous complementary material loads of the scaled metric and frozen column."""
import json
import sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball
from r596_joined_physical_load import Bank,arcs,choose,poly,high,gauss10


class Coefficients:
    def __init__(self,bank,borders):
        self.B,self.borders=bank,borders
        self.start=[bank.starts,bank.clock[:,0]]+[np.array(a.starts) for a in borders]

    def evaluate(self,u,v,x):
        def local(left,right):
            return ((Ball(u)-left)+(Ball(v)-right)+(Ball(v)-u)*x)/(Ball(right)-left)
        # At a rightmost endpoint the value of either adjacent polynomial
        # can select an approximate interpolation value.
        idx=[min(len(c)-1,np.searchsorted(c,u,'right')-1) for c in self.start]
        b=self.B
        i,k,lo,hi=idx
        a,d,*_=b.rows[i][0];cl=b.clock[k]
        assert v<=min(d,cl[1])
        z=local(a,d);t=local(cl[0],cl[1])
        gp=poly(cl[3:6],t);g=poly(cl[7:10],t)
        co=b.data(i)
        p=gp*poly(co[:,4,:355],z)/16
        q=(g*poly(co[:,5,:355],z)+gp*poly(co[:,6,:355],z))/16
        out=[]
        for bd,j in zip(self.borders,[lo,hi]):
            l,r,err,_,_=bd.rows[j];assert v<=r
            out.append(poly(bd.data(j),local(l,r)))
        kw=Ball(np.concatenate([y.c for y in out],axis=1),
                np.concatenate([np.broadcast_to(y.r,y.c.shape) for y in out],axis=1))
        return p,q,kw


def run(root):
    nodes=np.load(next(root.rglob('nodes.npy')))
    B=Bank(list(root.rglob('rows.bin')),next(root.rglob('ritz-clock.json')),next(root.rglob('directional-head.json')))
    C=Coefficients(B,arcs(root));edges=np.unique(np.concatenate([nodes]+C.start))
    x,w=gauss10();x,w=[choose(a,(slice(None),slice(None),0)) for a in (x,w)]
    mu=np.where(np.arange(355),.5,1.);omega=1+9*np.arange(355)**2
    # Independent actual per-parameter costs, and signed metric/frozen
    # combinations over the true three Bernstein vertices.
    record=json.loads(next(root.rglob('joined-physical-load.json')).read_text())
    amp=np.array(record['parameter'])
    total=np.zeros(5);sector=np.zeros((3,5))
    for i,(l,r) in enumerate(zip(nodes[:-1],nodes[1:])):
        h=Ball(r)-l
        # Any literal degree-five / degree-four polynomial is admissible.
        # The exact Riesz projection is unnecessary for this squared estimate.
        A=[]
        for col,m in enumerate([5,4,4]):
            ref=np.cos(np.pi*(np.arange(m+1)+.5)/(m+1))[::-1]
            target=l+(r-l)*(ref+1)/2
            values=[C.evaluate(t,t,Ball(np.zeros((1,1))))[col].c[0] for t in target]
            a=np.linalg.solve(np.vander(ref,m+1,increasing=True),np.array(values))
            assert np.isfinite(a).all()
            A.append(a)
        pts=edges[np.searchsorted(edges,l):np.searchsorted(edges,r)+1]
        accum=np.zeros((3,2,5));wval=np.maximum(omega,(11/high(h))**2)
        for left,right in zip(pts[:-1],pts[1:]):
            seg=Ball(right)-left
            tx=((Ball(left)-l)+(Ball(right)-r)+seg*x)/h
            p,q,k=C.evaluate(left,right,x)
            p=p-poly(A[0],tx);q=q-poly(A[1],tx);k=k-poly(A[2],tx)
            missing=[(p,q),(None,k)]+[(p*amp[0,z],q*amp[0,z]+k*amp[1,z]) for z in range(3)]
            for z,(P,Q) in enumerate(missing):
                pp=np.zeros(355) if P is None else high((P*P*w).sum(axis=0)*seg/2)/mu
                qq=high((Q*Q*w).sum(axis=0)*seg/2)/(mu*wval)
                for sl,(a,b) in enumerate([(0,355),(0,47),(47,355)]):
                    accum[sl,0,z]+=np.sum(pp[a:b])*(1+4e-12)+1e-160
                    accum[sl,1,z]+=np.sum(qq[a:b])*(1+4e-12)+1e-160
        sector+=(np.sqrt(accum).sum(axis=1))**2*(1+2e-11)
    answer=np.sqrt(sector)*(1+3e-10)+1e-135
    print('R596_JOINT_BORDER_BUBBLES',json.dumps(dict(rows=answer.tolist(),reference=record['body'])),flush=True)

if __name__=='__main__':run(Path(sys.argv[1]))
