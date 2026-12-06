"""Keep the outer edge width as a domain choice and define the actual tube bend in physical arclength."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from wing import Jet,trig,dot,data,edge,radii,hard,reach
from conormals import angles,nodes,weights,step,prim
class FixedDistance:
    def __init__(self,t,u):
        self.t=t;self.u=u;self.p=p=radii(u);g=1+p*p
        self.F,self.N,_,_,_,aw=edge(t,u);self.d=.4999*aw
        raw=[f.deriv() for f in self.F];self.speed=dot(raw,raw).sqrt()
        self.T=[v/self.speed for v in raw]
        from wing import cross
        self.E=cross(self.T,self.N)
        one=Jet([u,0*u+1,0*u,0*u,0*u]);s,c=trig(2*one+2*t);b=p.deriv()
        L2=p*p+b*b
        DD=b*b-p*p;M=2*b*p
        self.h=-2*(DD*c-M*s)/(g*g*L2);self.m=2*(DD*s+M*c)/(g*g*L2)
        # Exact covariant derivative of II(eta,eta) along a hard material geodesic.
        # The conformal geodesic equation is z_ss=-2 conj(z) z_s^2/g.
        A=p;B=-b;x3=A*A*A-3*A*B*B;y3=3*A*A*B-B*B*B
        self.hs=-8*p*(x3*c-y3*s)/(g*g*g*g*L2*L2.sqrt())
    def direction(self,s,turn,osculating):
        # s is held fixed in every angular derivative, even if the evaluation locations vary with u.
        W=.11
        d=self.h*s+(self.h*(-1)-1.70)*(turn*W*prim(s/W))
        dp=self.h+(-1.70-self.h)*(turn*step(s/W))
        add=s*s/(2*(1+s/W));addp=s*(1+s/(2*W))/(1+s/W)**2
        if osculating:
            d+=self.hs*add;dp+=self.hs*addp
            a=-self.h*self.m*add;ap=-self.h*self.m*addp
        else:a=self.h*0;ap=a
        st,ct=trig(d);sa,ca=trig(a)
        X=[e*ca+T*sa for e,T in zip(self.E,self.T)]
        V=[aa*ct+n*st for aa,n in zip(X,self.N)]
        Vp=[dp*(-st*aa+ct*n)+ct*ap*(-sa*e+ca*T) for aa,n,e,T in zip(X,self.N,self.E,self.T)]
        return V,Vp
    def eval(self,v,turn,osc):
        s=v*self.d.f[0];P=list(self.F)
        # Only two polynomial clock pieces; split each physical ray at its own crossing.
        for start,end in [(s*0,np.minimum(.11,s)),(np.minimum(.11,s),s)]:
            if np.max(end-start)<=0:continue
            for x,w in zip(nodes,weights):
                V,_=self.direction((start+end)/2+(end-start)*x/2,turn,osc)
                P=[a+b*(w*(end-start)/2) for a,b in zip(P,V)]
        V,Vs=self.direction(s,turn,osc);d,du,duu=(self.d.data(i) for i in range(3))
        ys,yu,yss,ysu,yuu=data(V,0),data(P,1),data(Vs,0),data(V,1),data(P,2)
        physical=np.stack([data(P,0),ys,yu,yss,ysu,yuu],axis=1)
        su=v*du;suu=v*duu
        j=np.stack([data(P,0),d[:,None]*ys,yu+su[:,None]*ys,(d*d)[:,None]*yss,d[:,None]*ysu+du[:,None]*ys+(d*su)[:,None]*yss,
                    yuu+(2*su)[:,None]*ysu+suu[:,None]*ys+(su*su)[:,None]*yss],axis=1)
        return j,physical
def physical_forms(j,rate):
    P=np.stack([j[:,1],j[:,2]/rate[:,None]],axis=1);G=P@P.swapaxes(1,2)
    N=np.cross(P[:,0],P[:,1]);ar=np.linalg.norm(N,axis=1);N/=ar[:,None]
    H=np.einsum('ki,kji->kj',N,j[:,3:]);H[:,1]/=rate;H[:,2]/=rate**2
    b=np.linalg.inv(np.linalg.cholesky(G));Q=H[:,[0,1,1,2]].reshape(-1,2,2)
    return G,N,np.linalg.eigvalsh(b@Q@b.swapaxes(1,2)),ar
def main(out):
    out.mkdir(exist_ok=True,parents=True);u=angles(181,87);v=np.array([0.,.071,.214,.399,.54,.73,.92,1.]);rows=[];refs={}
    for i,t in enumerate(np.linspace(0,np.pi/2,9)):
        source=FixedDistance(t,u)
        for tag,turn,osc in [('physical-distance',1.,False),('covariant-third-jet',1.,True),('zero-turn',0.,True)]:
            js=[];native=[];gs=[];ns=[];ks=[];areas=[]
            for val in v:
                j,b=source.eval(val,turn,osc);g,n,k,a=physical_forms(b,source.speed.f[0])
                js.append(j);native.append(b);gs.append(g);ns.append(n);ks.append(k);areas.append(a)
            js,native,gs,ns,ks,areas=map(np.array,(js,native,gs,ns,ks,areas))
            if i==0:refs[tag]=np.linalg.inv(np.linalg.cholesky(gs))
            Q=refs[tag];eig=np.linalg.eigvalsh(Q@gs@Q.swapaxes(-2,-1))
            p=js[:,:,0].reshape(-1,3);n=ns.reshape(-1,3);raw,_=hard(t);tree=cKDTree(np.r_[p,raw]);balls=[]
            for z in [-1,1]:
                d,ix=tree.query(p+z*reach*n);nn=np.argmin(d);balls.append([float(d[nn]-reach),int(nn),int(ix[nn])])
            idx=np.unravel_index(abs(ks).argmax(),ks.shape)
            row=dict(phase=i,test=tag,g=float(abs(eig-1).max()),k=float(abs(ks).max()),minimum_area=float(areas.min()),
                     peak=[float(v[idx[0]]),float(u[idx[1]])],gaps=balls)
            rows.append(row);print('PHYSICAL_ARCLENGTH_WING',json.dumps(row),flush=True)
            np.savez_compressed(out/(tag+f'-{i}.npz'),u=u,v=v,t=t,true_material_jets=js,true_fixed_arclength_jets=native,
                                     actual_normals=ns,actual_curvatures=ks,g=gs,spectrum=eig)
        (out/'true-covariant-wing-bends.json').write_text(json.dumps(rows,allow_nan=False))
if __name__=='__main__':main(Path(sys.argv[1]))
