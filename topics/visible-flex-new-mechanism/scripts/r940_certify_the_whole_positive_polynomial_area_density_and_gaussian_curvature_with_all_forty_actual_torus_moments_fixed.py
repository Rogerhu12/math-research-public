"""Certify the entire curvature, positivity and positive curvature mass of the actual fixed-moment polynomial area densities."""
from fractions import Fraction
from pathlib import Path
import numpy as np
from canonical_joint_normal import report
from entire_intrinsic_density import (FourierTorus,enclose,add,mul,divide,neg,exp_bound,
    down,up,sum_interval,absolute_bound,PI,TAU)


def sq(x):
    m=absolute_bound(x)
    lower=np.where((x[0]<=0)&(x[1]>=0),0.,np.minimum(x[0]*x[0],x[1]*x[1]))
    return np.maximum(0.,down(lower)),up(m*m)


class Proof:
    def __init__(self,d):
        self.d=d
        self.k=d['k'];c=d['c'];self.m=len(d['fixed_k'])
        if not np.array_equal(self.k[:self.m],d['fixed_k']):raise ArithmeticError('low mode order')
        cc,ss=np.split(c,2)
        if not np.array_equal(np.r_[cc[:self.m],ss[:self.m]],2*d['target']):raise ArithmeticError('prescribed moment mismatch')
        if len(set(map(tuple,np.vstack([self.k,-self.k]))))!=2*len(self.k):raise ArithmeticError('duplicate mode')
        self.h00,self.h01=map(float,d['H'][0]);self.h11=divide(add(enclose(1.),sq(enclose(self.h01))),enclose(self.h00))
        self.mdl=FourierTorus(self.k,cc,ss,(self.h00,self.h01),float(d['area']))
        self.fac=divide(sq(enclose(float(d['r']))),enclose(2*float(d['area'])))
        # Hessian row sums bound each first derivative even when the value gradient changes sign.
        H3=0.
        for (i,j),a,b in zip(self.k,cc,ss):
            freq=mul(TAU,enclose(float(abs(i)+abs(j))))[1]
            H3=add(enclose(H3),mul(mul(sq(enclose(freq)),enclose(freq)),add(enclose(abs(a)),enclose(abs(b)))))[1]
        self.third=H3

    def fields(self,x,y,n):
        v,P,gx,gy,px,py=self.mdl.values(2*x+1,2*y+1,2*n,True)
        one=add(v,enclose(1.));h=up(.5/n)
        def full(c,ax,ay,H):
            rad=up(up(h*up(absolute_bound(ax)+absolute_bound(ay)))+up(up(.5*up(h*h))*H))
            return add(c,(-rad,rad))
        w=full(one,gx,gy,self.mdl.hess[0]);p=full(P,px,py,self.mdl.hess[1])
        # Compute actual Hessian row sums at these centers for a much sharper gradient enclosure.
        si,co=self.mdl.trig(2*n);zero=np.zeros_like(x,dtype=float)
        hess=[enclose(zero) for unused in range(3)]
        for (i,j),a,b in zip(self.k,self.mdl.cc,self.mdl.ss):
            z=(i*(2*x+1)+j*(2*y+1))%(2*n)
            term=add(mul(enclose(a),(co[0][z],co[1][z])),mul(enclose(b),(si[0][z],si[1][z])))
            term=mul(neg(sq(TAU)),term)
            for k,hq in enumerate((i*i,i*j,j*j)):
                hess[k]=add(hess[k],mul(enclose(float(hq)),term))
        def gradbox(g,ha,hb):
            rad=up(up(h*up(absolute_bound(ha)+absolute_bound(hb)))+up(up(.5*up(h*h))*self.third))
            return add(g,(-rad,rad))
        xx=gradbox(gx,hess[0],hess[1]);yy=gradbox(gy,hess[1],hess[2])
        return (w,p,xx,yy),(one,P,gx,gy)

    def forms(self,w,p,x,y):
        a=enclose(self.h00);b=enclose(self.h01)
        e=add(mul(a,sq(add(x,mul(divide(b,a),y)))),divide(sq(y),a))
        num=add(mul(w,p),e)
        if min(w[0])<=0:raise ArithmeticError('curvature form at nonpositive enclosure')
        mass=divide(num,sq(w));curv=mul(self.fac,divide(mass,w))
        return curv,mass

    def solve(self):
        n=32;ix,iy=np.indices((n,n)).reshape(2,-1);trace=[];Kmax=0.;small=np.inf
        active_mass=[];counter=None;radius_defect=False;unresolved=0
        while len(ix):
            rem=[];good=0;localmin=np.inf
            for j in range(0,len(ix),2500):
                x,y=ix[j:j+2500],iy[j:j+2500]
                b,pt=self.fields(x,y,n);w=b[0]
                nonpos=pt[0][1]<=0
                if np.any(nonpos):
                    i=np.flatnonzero(nonpos)[0]
                    counter=dict(failure='positivity',numerators=[int(2*x[i]+1),int(2*y[i]+1)],denominator=2*n)
                    return dict(positive=False,counter=counter,levels=trace)
                pos=w[0]>0;done=np.zeros(len(x),bool)
                if np.any(pos):
                    posidx=np.flatnonzero(pos)
                    crop=lambda data: [(v[0][pos],v[1][pos]) for v in data]
                    K,M=self.forms(*crop(b));Kpt,_=self.forms(*crop(pt))
                    bad=np.maximum(Kpt[0],-Kpt[1])
                    if np.max(bad)>1 and counter is None:
                        i=int(np.argmax(bad));j0=posidx[i];counter=dict(failure='curvature',
                            numerators=[int(2*x[j0]+1),int(2*y[j0]+1)],denominator=2*n,
                            scaled_curvature=[float(Kpt[0][i]),float(Kpt[1][i])]);radius_defect=True
                    k=absolute_bound(K)
                    # Continue mass/positivity localization after a curvature counterexample.
                    # Acceptance at n>=256 then means positivity/mass only in that case.
                    ok=(k<1.) if not radius_defect else np.zeros_like(k,dtype=bool)
                    # Follow enough levels to certify the integral even if curvature passed coarsely.
                    ok=ok & ((n>=64)|(M[0]>0.)|(M[1]<0.))
                    if radius_defect and n>=128:ok[:]=True
                    if n>=2048:ok[:]=True;unresolved+=int(np.sum(k>=1.))
                    done[posidx[ok]]=True
                    if np.any(ok):
                        Kmax=max(Kmax,float(max(k[ok])));small=min(small,float(min(w[0][posidx[ok]])))
                        p=np.maximum(M[0][ok],0.)
                        active_mass.append(divide(sum_interval(enclose(p)),enclose(float(2*n*n)))[0])
                good+=int(done.sum());localmin=min(localmin,float(np.min(w[0])))
                if np.any(~done):
                    if n>=2048:return dict(positive='unresolved',remaining_box=[int(x[~done][0]),int(y[~done][0]),n],levels=trace)
                    rem.append(np.c_[x[~done],y[~done]])
            trace.append([n,len(ix),good,localmin])
            if not rem:break
            m=np.vstack(rem);x,y=m.T
            ix=(2*x[:,None]+np.array((0,0,1,1))).ravel();iy=(2*y[:,None]+np.array((0,1,0,1))).ravel();n*=2
        mass_lower=sum_interval(enclose(np.array(active_mass)))[0]
        return dict(positive=True,minimum_density_lower=small,curvature_pass=not radius_defect and not unresolved,
            unresolved_curvature_boxes=unresolved,maximum_curvature_box_bound=Kmax,point_counter=counter,
            positive_curvature_mass_lower=mass_lower,mass_pass=mass_lower>4*PI[1],levels=trace)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);ans=[]
    for i in (1,3,4):
        q=np.load(p/f'positive-linear-density-with-all-forty-harmonic-moments-{i}.npz');f=Proof(q);a=f.solve()
        ans.append(dict(label=i,certificate=a))
        print('entire torus polynomial area density with exactly prescribed forty complex physical moments',i,a,flush=True)
        report(out,'directed-continuum-certificates-of-prescribed-harmonic-area-measures-and-physical-torus-tensors.json',ans)


if __name__=='__main__':main()
