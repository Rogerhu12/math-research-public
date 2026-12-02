"""Solve signed Gauss without division by either normal curvature, with integrated linear Codazzi."""
import argparse
import importlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from scipy.sparse.linalg import LinearOperator

import joined
import march


class Signed(joined.Joined):
    def __init__(self,family,a):
        super().__init__(family,a)
        q=self.n;C=a.central_cells;E=a.outer_cells
        N=1+2*(C+2*E);self.N=N
        self.nodes=[];self.legids=[];self.obs=[];self.weights=[]
        F=np.zeros((N,N));I=np.zeros(N);M=np.zeros((N,N));R=np.zeros((N,N))
        seed=np.zeros((N,3,q));seen=np.zeros(N)
        fobs=[];Kobs=[];cursor=1
        g,w=np.polynomial.legendre.leggauss(5);g=(1+g)/2;w=w/2
        for leg,(side,part,chart,l,r) in enumerate(self.meta):
            count=C if part==0 else E
            new=np.r_[0 if part==0 else cursor-1,np.arange(cursor,cursor+count)]
            cursor+=count
            tt=np.linspace(0,1,count+1);self.nodes.append(tt);self.legids.append(new)
            raw=self.seed[leg](tt);mt=self.metric[leg]
            for j,t in enumerate(tt):
                f,sp,fs,K,spp=mt(t);u=new[j];S=self.four.S
                B,Z=np.split(raw[j],2)
                h=np.sqrt(np.maximum(1-fs**2+2*(S@Z),3*a.floor))/f
                L=(K+(S@B)**2/f**4)/h
                seed[u]+=np.stack((self.four.P@L,B,self.four.P@(f*h)));seen[u]+=1
                if j==0 and not (side==0 and part==0):continue
                self.obs.append((u,u,1.));fobs.append(f);Kobs.append(K)
            for j in range(count):
                u,v=new[j:j+2];lo,hi=tt[j:j+2]
                f,sp,fs,K,_=mt(lo+(hi-lo)*g).T
                sigma=2*side-1
                ds=w*(hi-lo)*(r-l)*sigma*sp
                def the(a):return np.array([np.sum(a*(1-g)),np.sum(a*g)])
                FL,FR=the(ds*f);IL,IR=the(ds/f**2);ML,MR=the(ds*sigma*fs)
                F[v]=F[u];F[v,u]+=FL;F[v,v]+=FR
                I[v]=I[u]+IL+IR
                M[v]=M[u];M[v,u]+=ML;M[v,v]+=MR
                R[v]=R[u]+IL*F[u]+IR*F[v]
                self.obs.append((u,v,.5))
                f,sp,fs,K,_=mt((lo+hi)/2);fobs.append(f);Kobs.append(K)
        self.F,self.Int,self.M,self.R=F,I,M,R
        self.G=np.zeros((len(self.obs),N))
        for i,(u,v,t) in enumerate(self.obs):
            self.G[i,u]+=t;self.G[i,v]+=1-t
        self.f=np.array(fobs)[:,None];self.K=np.array(Kobs)[:,None]
        self.D=self.four.ud;self.D2=self.D@self.D
        self.scale=np.sqrt(len(fobs)*len(self.four.S))
        self.start=self.start_fit(seed/seen[:,None,None])
        self.amp=a.A;self.mu=1.

    def start_fit(self,s):
        n,m=self.N,self.a.modes
        out=np.zeros((n+2,self.n))
        for i in range(m+1):
            k=3*i
            z=s[:,:,i].copy().astype(complex)
            if i:z-=1j*s[:,:,m+i]
            A=np.block([[self.a.fit*np.eye(n),np.zeros((n,2))],
                        [1j*k*self.F,np.ones((n,1)),np.zeros((n,1))],
                        [self.M-k*k*self.R,(1j*k*self.Int)[:,None],np.ones((n,1))]])
            goal=np.r_[self.a.fit*z[:,0],z[:,1],z[:,2]]
            sol=np.linalg.lstsq(A,goal,rcond=1e-12)[0]
            out[:,i]=sol.real
            if i:out[:,i+m]=-sol.imag
        return out.ravel()

    def fields(self,x):
        z=x.reshape(self.N+2,self.n);L=z[:-2];b,h=z[-2:]
        B=b+self.F@(L@self.D.T)
        H=h+self.Int[:,None]*(self.D@b)+self.M@L+self.R@(L@self.D2.T)
        return L,B,H

    def angular_shape(self,ys,S,side,p):
        f=self.central[0];b,h=np.split(ys,2)
        return S@b/f**2,S@h/f

    def center_res(self,z):
        v=self.center(z,self.a.hol,True,True)
        v[2]=v[2]/self.central[0]-(1+3*self.a.A/8)
        return v

    def quantities(self,x):
        return [(self.G@q)@self.four.S.T for q in self.fields(x)]

    def residual(self,x):
        L,B,H=self.quantities(x)
        gauss=L*H/self.f-B**2/self.f**4-self.K
        return np.r_[gauss.ravel()/self.scale,self.a.closure*self.center_res(x[-2*self.n:])]

    def jac(self,x):
        S=self.four.S;n=self.n;N=self.N
        L,B,H=self.quantities(x)
        coeff=(H/self.f,-2*B/self.f**4,L/self.f)
        central=x[-2*n:];J=np.zeros((3,2*n));dt=1e-6
        for j in range(2*n):
            eye=np.zeros(2*n);eye[j]=dt
            J[:,j]=self.a.closure*(self.center_res(central+eye)-self.center_res(central-eye))/(2*dt)
        def forward(v):
            v=v.ravel()
            a,b,h=self.quantities(v)
            term=coeff[0]*a+coeff[1]*b+coeff[2]*h
            return np.r_[term.ravel()/self.scale,J@v[-2*n:]]
        def reverse(v):
            v=v.ravel();w=v[:-3].reshape(L.shape)/self.scale
            pL,pB,pH=[self.G.T@((w*c)@S) for c in coeff]
            l=pL+(self.F.T@pB)@self.D+self.M.T@pH+(self.R.T@pH)@self.D2
            b=pB.sum(0)+(self.Int@pH)@self.D;h=pH.sum(0)
            last=np.r_[b,h]+J.T@v[-3:]
            return np.r_[l.ravel(),last]
        return LinearOperator((L.size+3,x.size),matvec=forward,rmatvec=reverse,dtype=float)

    def radial_form(self,sol,leg,t,S):
        L,B,H=sol.at(leg,t);f=self.metric[leg](t)[0]
        return S@L,(S@B)/f**2

    def bundle(self,x):
        parent=self;values=self.fields(x)
        class Solution:
            def at(self,leg,t):
                ids=parent.legids[leg]
                raw=float(t)*(len(ids)-1);j=min(int(raw),len(ids)-2);a=raw-j
                return [(1-a)*z[ids[j]]+a*z[ids[j+1]] for z in values]
            def sol(self,t):
                return np.concatenate([np.r_[Y[1],Y[2]] for Y in (self.at(leg,t) for leg in range(6))])
        return Solution()


def main():
    c=argparse.ArgumentParser(description=__doc__)
    for nm in ("reference","rim","out"):c.add_argument(nm,type=Path)
    c.add_argument("--target",choices=march.REFERENCES,required=True);c.add_argument("--modes",type=int,default=3)
    c.add_argument("--central-cells",type=int,default=24);c.add_argument("--outer-cells",type=int,default=12)
    c.add_argument("--metric",type=int,default=512);c.add_argument("--join",type=float,default=.95);c.add_argument("--flat",type=float,default=.1)
    c.add_argument("--angular",type=int,default=360);c.add_argument("--radial",type=int,default=144);c.add_argument("--edge-cells",type=int,default=48)
    c.add_argument("--hol",type=int,default=64);c.add_argument("--held",type=int,default=557);c.add_argument("--offset",type=float,default=.3827)
    c.add_argument("--steps",type=int,default=50);c.add_argument("--lsmr",type=int,default=180)
    c.add_argument("--closure",type=float,default=4.);c.add_argument("--fit",type=float,default=.03);c.add_argument("--A",type=float,default=.02)
    a=c.parse_args();a.center_order=4;a.floor=1e-6;a.eta=1.;a.out.mkdir(parents=True,exist_ok=True)
    fam=importlib.import_module("3f95_short_waist_complete_metric_jets").Waist(reference=a.reference)
    ident,archive=march.REFERENCES[a.target]
    if fam.metric_id!=ident or march.sha(a.reference)!=archive:raise ValueError("foreign fixed metric")
    if json.loads((a.rim/"receipt.json").read_text())["metric"]!=ident:raise ValueError("foreign rim")
    S=Signed(fam,a);x=S.start
    # If a near-rotation state is chosen, still preserve the genuine externally seeded nonplanarity.
    fun=S.residual(x);J=S.jac(x);rng=np.random.default_rng(438)
    v=rng.normal(size=len(x));w=rng.normal(size=len(fun));eps=2e-7
    gd=J@v;fd=(S.residual(x+eps*v)-S.residual(x-eps*v))/(2*eps)
    check=[float(np.max(abs(fd-gd))),float(abs(w@gd-v@(J.T@w)))]
    print(json.dumps(dict(finite_difference=check[0],adjoint=check[1],unknowns=len(x),residuals=len(fun))),flush=True)
    if check[0]>2e-5 or check[1]>1e-7:raise ValueError("Gauss action/adjoint check failed")
    def report(z,tag):
        val=S.residual(z);b=val[:-3]*S.scale
        L,B,H=S.quantities(z)
        item=dict(stage=tag,Gauss_peak=float(np.max(abs(b))),Gauss_rms=float(np.sqrt(np.mean(b*b))),
                  center_closure=(val[-3:]/a.closure).tolist(),signed_H=[float(H.min()),float(H.max())],
                  parameters_sha=__import__("hashlib").sha256(z.tobytes()).hexdigest())
        print(json.dumps(item),flush=True);return item
    rows=[report(x,"seed")]
    data=[S.positions(S.bundle(x),0)]
    weights=np.r_[np.ones(len(x)-2*S.n),np.ones(2*S.n)]
    for cycle in range(2):
        sol=least_squares(S.residual,x,jac=S.jac,tr_solver="lsmr",tr_options={"maxiter":a.lsmr,"atol":1e-7,"btol":1e-7},
            max_nfev=a.steps,x_scale=weights,ftol=2e-10,gtol=2e-10,xtol=2e-10)
        x=sol.x;rows.append(report(x,"solve-"+str(cycle+1)))
        state=a.out/f"controls-{cycle+1}.npz";np.savez_compressed(state,c=x,metric=ident)
        data.append(S.positions(S.bundle(x),cycle+1))
    final=dict(metric=ident,source=march.sha(Path(__file__)),rows=rows,physical=data,action_checks=check)
    tmp=a.out/"receipt.tmp";tmp.write_text(json.dumps(final,allow_nan=False)+"\n");tmp.replace(a.out/"receipt.json")


if __name__=="__main__":main()
