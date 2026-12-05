"""Exact Cartesian Fourier/polynomial packet of the accepted quarter-normal world and its vector descendants."""
import argparse
import json
from fractions import Fraction as Q
from math import factorial, lcm
from pathlib import Path

import numpy as np
from c9e73f4a_cartesian_packet import modes, packet
from c9e73f4a_curvature_packet import powers
from c9e73f4a_mobile_embedding import Spline
from c9e73f4a_normal_fit import AXIAL,CAP,METRIC,PHYSICAL,XYZ,digest

NORMAL='e13b74b83d58ed2ae11649369daf79a07f874239bd73e5f7eaacdc2b23393dac'
WIDE='2396da47dba8eba60c2ab6ca752fd7c8f18b5a159e8d1d80b24c203e0463334f'


def rational(array):
    return np.vectorize(Q,otypes=[object])(array)


def numerator_array(array):
    """One exact denominator per slab permits integer convolutions in degree and frequency."""
    den=lcm(*(v.denominator for v in array.flat))
    return np.array([v.numerator*(den//v.denominator) for v in array.flat],dtype=object).reshape(array.shape),den


class Additions:
    def __init__(self,normal,vector=None):
        if digest(normal)!=NORMAL:raise ValueError('wrong normal ancestor')
        with np.load(normal,allow_pickle=False) as s:
            if tuple(str(s[k]) for k in ('parent','geometry','material','metric','cap_metric'))!=(XYZ,PHYSICAL,AXIAL,METRIC,CAP):
                raise ValueError('normal world identity')
            self.scalar=Spline(s['scalar_knots'],rational(s['scalar_coefficients']))
            self.carrier=Spline(s['carrier_knots'],rational(s['carrier_coefficients']))
        t=self.scalar.tables[0][0];self.normal_domain=t[3],t[-4]
        if any(np.any(self.scalar.tables[0][1][i]) for i in (0,1,2,-1,-2,-3)):
            raise ArithmeticError('scalar extension lacks zero two-jets')
        self.edges=set(t)|{v for v in self.carrier.tables[0][0] if t[3]<v<t[-4]}
        self.vectors=[]
        paths=[] if vector is None else ([vector] if isinstance(vector,Path) else vector)
        for path_index,path in enumerate(paths):
            with np.load(path,allow_pickle=False) as v:
                if 'interior_state' in v and str(v['interior_state']) != (digest(paths[path_index-1]) if path_index else ''):
                    raise ValueError('mismatched interior and cap corrections')
                if not (str(v['ancestor'])==NORMAL and Q(v['ancestor_step'].item())==Q(1,4) and
                        tuple(str(v[k]) for k in ('material','metric','cap_metric'))==(AXIAL,METRIC,CAP)):
                    raise ValueError('vector world identity')
                k=list(map(Q,v['knots']));c=rational(v['coefficients']).transpose(1,0,2)
                if c.shape[0]+10!=len(k) or c.shape[1]!=3:raise ValueError('wrong spline dimensions')
                controls=np.full((len(k)-4,3,c.shape[2]),Q(0),dtype=object);controls[3:-3]=c
                self.vectors.append((Spline(k,controls),k[3],k[-4]));self.edges.update(k)

    def polynomial(self,l,r):
        # Each axis uses its natural mirror sine/cosine (sin on y only). Two cubic
        # polynomials give degree at most six. All angular products use exact identities.
        ns=self.scalar.tables[0][1].shape[-1];nc=self.carrier.tables[0][1].shape[-1]
        nv=max((s.tables[0][1].shape[-1] for s,_,_ in self.vectors),default=0)
        n=max(2*nv,2*(ns+nc-1));poly=np.full((3,7,n),Q(0),dtype=object)
        if l<self.normal_domain[1] and r>self.normal_domain[0]:
            if not self.normal_domain[0]<=l<r<=self.normal_domain[1]:raise ArithmeticError('normal support cut missing')
            q,qd=numerator_array(powers(self.scalar,l,r));y,yd=numerator_array(powers(self.carrier,l,r));total=np.zeros((3,7,n),dtype=object)
            for axis in range(3):
                for i in range(ns):
                    for j in range(nc):
                        p=np.convolve(q[:,i],y[:,axis,j]);a=2*i;b=2*j+(axis!=0)
                        total[axis,:,a+b]+=p
                        sign=-1 if (axis==1 and b<a) else 1
                        total[axis,:,abs(b-a)]+=sign*p
            # product-to-sum contributes 1/2 and the accepted step contributes 1/4.
            den=8*qd*yd
            for ix in np.ndindex(total.shape):poly[ix]=Q(total[ix],den)
        for spline,lo,hi in self.vectors:
            if l>=hi or r<=lo:continue
            if not lo<=l<r<=hi:raise ArithmeticError('vector support cut missing')
            v=powers(spline,l,r);nm=v.shape[-1]
            for axis in range(3):poly[axis,:4,int(axis!=0):2*nm:2]+=v[:,axis]
        return poly

    def check_six_jets(self):
        from scipy.interpolate import BSpline
        from c9e73f4a_native_cartesian import ORDER
        from c9e73f4a_normal_schur import Carrier,apply_q
        def floating(s):
            k,c,_=s.tables[0]
            return BSpline(np.array(k,float),np.array(c,float),3,extrapolate=False)
        scalar=floating(self.scalar);carrier=floating(self.carrier);Y=Carrier(carrier.t,carrier.c)
        vectors=[(floating(s),lo,hi) for s,lo,hi in self.vectors]
        u=np.array([.027,.31,.53,1.256,np.pi/2]);err=np.zeros(6);edges=sorted(self.edges|{Q(0),Q(1)})
        for station in (.004,.015,.071,.114643,.1714286,.2128071,.282,.555,.954,.981,.99831,.99911):
            k=max(0,np.searchsorted(edges,Q(station),side='right')-1);l,r=edges[k:k+2];s=Q(17,41);t=float(l+s*(r-l))
            co=self.polynomial(l,r);ks=2*np.arange(scalar.c.shape[1]);q=[]
            for ds,du in ORDER:
                v=scalar(t,ds)@(np.cos(u[:,None]*ks+du*np.pi/2)*ks**du).T if self.normal_domain[0]<=t<=self.normal_domain[1] else np.zeros_like(u)
                q.append(v)
            y=np.stack([Y.on_tensor_grid(np.array([t]),u,*d)[0] for d in ORDER]);expected=apply_q(np.zeros_like(y),y,q,.25)
            for index,(ds,du) in enumerate(ORDER):
                pp=sum(co[:,h]*((factorial(h)//factorial(h-ds))*s**(h-ds)/(r-l)**ds) for h in range(ds,7))
                for axis in range(3):
                    k=np.arange(co.shape[2]);trig=np.sin if axis==1 else np.cos
                    pred=(trig(u[:,None]*k+du*np.pi/2)*k**du)@np.array(pp[axis],float)
                    for vector,lo,hi in vectors:
                        if not lo<=t<=hi:continue
                        k=2*np.arange(vector.c.shape[-1])+(axis!=0)
                        expected[index,:,axis]+=(trig(u[:,None]*k+du*np.pi/2)*k**du)@vector(t,ds)[axis]
                    err[index]=max(err[index],float(np.max(abs(pred-expected[index,:,axis]))))
        if max(err)>4e-10:raise ArithmeticError(('exact Cartesian addition replay',err))
        print(json.dumps(dict(stage='exact_piece_addition_against_six_product_jets',errors=err.tolist())),flush=True)

    def tail(self,out,grid,bands,coeff,scale):
        self.grid=grid
        out.write('CARTESIAN3\n')
        for l,r in zip(grid,grid[1:]):
            p=self.polynomial(l,r);nm=coeff.shape[-1]
            if p.shape[-1]<2*nm:p=np.pad(p,((0,0),(0,0),(0,2*nm-p.shape[-1])),constant_values=Q(0))
            for j,(a,b) in enumerate(bands):
                if r<=a or l>=b:continue
                if l<a or r>b:raise ArithmeticError('old physical band cut missing')
                x=(2*l-a-b)/(b-a);d=2*(r-l)/(b-a);v=np.array([1-x*x,-2*x*d,-d*d],dtype=object)
                bump=scale*np.convolve(np.convolve(v,v),v)
                for axis in range(3):p[axis,:,int(axis!=0):2*nm:2]+=bump[:,None]*coeff[axis,j]
            for axis in p:modes(out,axis)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('directory',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--vector',action='append',type=Path);p.add_argument('--partition',type=Path)
    for name,value in {'lower-diameter':'2.56921','diameter':'2.56925','curvature':'3.89207','reach':'.256926',
                       'witness-t':'.375418427508','witness-cell':'12.02'}.items():p.add_argument('--'+name,default=value)
    args=p.parse_args();d=args.directory;phys=d/'physics-2.npz';norm=d/'normal'/'model'/'direction.npz';cap=Path(__file__).with_name('c9e73f4a_cap_profile.json')
    if any(digest(path)!=value for path,value in ((phys,PHYSICAL),(d/'axial-local.npz',AXIAL),(d/'frozen-reference.json',METRIC),(cap,CAP))):
        raise ValueError('full parent and target identity')
    record=Additions(norm,args.vector);record.check_six_jets();args.state_sha=WIDE
    packet(d/'step3.json',d/'shape4.json',d/'collar.json',d/'wide-final.json',args.output,args,phys,
           extra_edges=sorted(record.edges),cartesian_tail=record.tail)
    if args.partition:args.partition.write_text(json.dumps([str(q) for q in record.grid])+'\n')
    print(json.dumps(dict(stage='complete_physical_packet',physical_parent=PHYSICAL,normal=NORMAL,normal_step='1/4',
        vectors=[digest(p) for p in args.vector or []],material=AXIAL,metric=METRIC,cap_metric=CAP,
        packet=digest(args.output),partition_sha256=digest(args.partition) if args.partition else None,
        pieces=len(record.grid)-1)),flush=True)


if __name__=='__main__':main()
