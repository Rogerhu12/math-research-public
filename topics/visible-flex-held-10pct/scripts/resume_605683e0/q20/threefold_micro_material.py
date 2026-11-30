"""Solve the whole fixed threefold microtail in physical height and slope with the original nonlinear far condition."""
import argparse
import functools
import json
import math
import os
from pathlib import Path
import subprocess

import numpy as np
from scipy.integrate import solve_bvp
from regular_cap_darboux import digest,write

HERE=Path(__file__).resolve().parent

class Material:
    def __init__(self,source,template,design,annulus,out):
        graph,=template.rglob("linear-graph.json");cfg=graph.parent/"config.json"
        d=json.loads(next(design.rglob("microtail-linear-design.json")).read_text())
        ar=json.loads(next(annulus.rglob("annulus-return.json")).read_text())
        self.H=np.asarray(ar["stages"][-1]["audit"]["inner_H"])
        assert ar["stages"][-1]["field_sha256"]=="771d3198ab9f97b985e91f35fe08d14b61e8b6bcb04d5440276475b0fd33dc24"
        request=out/"exact-source.json";write(request,dict(h=d["h"],gamma=d["vertical_over_h_squared"],H=self.H.tolist(),
            annulus_sha256=ar["stages"][-1]["field_sha256"],config_sha256=d["source_old_G_config"]))
        self.child=subprocess.Popen(["node","--max-old-space-size=2500",HERE/"threefold_micro_material.mjs",
            source,cfg,graph,request],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
        self.ready=json.loads(self.child.stdout.readline());assert self.ready["ready"]
        raw=self.ready.pop("nodes")
        self.t=np.asarray([row["t"] for row in raw])
        self.seed=np.stack([np.r_[row["U"],row["P"]] for row in raw],axis=1)
        assert self.t.shape==(1153,) and np.all(np.diff(self.t)>0) and self.t[0]==0 and self.t[-1]==72
        write(out/"linear-domain.json",self.ready)
        print(json.dumps({k:v for k,v in self.ready.items() if k!="far"}),flush=True)

    @functools.lru_cache(maxsize=96)
    def numeric(self,raw):
        ts=np.frombuffer(raw,dtype=np.float64)
        self.child.stdin.write(json.dumps(dict(t=ts.tolist()))+"\n");self.child.stdin.flush()
        ans=np.asarray(json.loads(self.child.stdout.readline()),float)
        if ans.shape!=(len(ts),5) or not np.isfinite(ans).all():raise ValueError("Incomplete true meridian table")
        return ans.T

    def geometry(self,t):return self.numeric(np.asarray(t,dtype=np.float64).tobytes())

    def close(self):
        self.child.stdin.write('{"stop":true}\n');self.child.stdin.flush();self.child.stdin.close()
        if self.child.wait()!=0:raise RuntimeError("Original geometry server failed")

class Direct:
    def __init__(self,material,n=512):
        self.mat=material;self.M=24;self.ms=3*np.arange(25);self.n=n
        self.ri=material.ready["innerRadius"];self.wi=material.ready["innerW"]
        self.ro=material.ready["outerRadius"];self.wo=material.ready["outerW"]
        self.far=np.array(material.ready["far"])
        th=2*np.pi*np.arange(n)/n
        self.co=np.cos(np.outer(self.ms,th));si=np.sin(np.outer(self.ms,th))
        self.dt=-self.ms[:,None]*si;self.dtt=-(self.ms**2)[:,None]*self.co
        self.pr=self.co*np.r_[1,np.full(24,2)][:,None]/n
        self.scale=1.;self.fraction=1.

    def fields(self,t,ys):
        y=self.scale*ys;U,P=y[:24].T,y[24:].T
        r,w,b,d,A=self.mat.geometry(t);b=b[:,None];d=d[:,None];w=w[:,None];E=1+w*w
        p=P@self.co;u=U@self.dt[1:];v=U@self.dtt[1:];B=P@self.dt-u;S=1+p+E*v
        # The rational formula is defined through intermediate Newton trials of either sign.
        # A returned field is independently rejected unless the physical sign remains positive everywhere sampled.
        if min(abs(S).ravel())<1e-13:raise ValueError("Singular direct Darboux chart at Newton trial")
        normal=2*p+p*p+(1+p)*v+w*w*u*u
        force=(-d*normal+b*E*B*B)/S
        return b,d,w,E,p,u,v,B,S,force,normal

    def rhs(self,t,y):
        b,d,w,E,p,u,v,B,S,force,normal=self.fields(t,y)
        return np.vstack([b.T*y[25:]-(b+d).T*y[:24],self.pr@force.T/self.scale])

    def jac(self,t,y):
        out=np.zeros((49,49,len(t)))
        for i in range(0,len(t),32):
            sl=slice(i,i+32);b,d,w,E,p,u,v,B,S,force,_=self.fields(t[sl],y[:,sl])
            I=np.eye(24)[:,:,None];out[:24,:24,sl]=-(b+d).T*I;out[:24,25:,sl]=b.T*I
            cp=(-d*(2+2*p+v)-force)/S;cv=(-d*(1+p)-E*force)/S
            cu=(-2*d*w*w*u-2*b*E*B)/S;cb=2*b*E*B/S
            def mul(x,basis):return ((self.pr[:,None,:]*x[None,:,:])@basis.T).transpose(0,2,1)
            out[24:,:24,sl]=mul(cv,self.dtt[1:])+mul(cu,self.dt[1:])
            out[24:,24:,sl]=mul(cp,self.co)+mul(cb,self.dt)
        return out

    def far_momentum(self,y):
        u,pco=self.scale*y[:24],self.scale*y[24:]
        p=pco@self.co;ut=u@self.dt[1:];utt=u@self.dtt[1:]
        w2=self.wi**2;E=1+w2;T=2*p+p*p+E*ut*ut;z=w2*T;S=1-w2*ut*ut;sd=np.sqrt(1-z)
        fc=z*(2+sd)/(2*sd*(1+sd)**2);gc=w2*(ut*ut+S*T/(1+sd))/(S*sd)
        quad=(p*p+E*ut*ut)/2+p*utt+T*fc+(1+p)*utt*gc
        correction=self.pr@quad
        result=pco.astype(correction.dtype,copy=True);result+=correction
        result[1:]-=(self.ms[1:]**2+self.far)*u
        return result/self.scale

    def bc(self,y0,y1):
        left=self.far_momentum(y0)/np.r_[1,np.maximum(1,abs(self.ms[1:]**2+self.far))]
        return np.r_[y1[:24]-self.fraction*self.mat.H/(self.ro*self.wo*self.scale),left]

    def bc_jac(self,y0,y1):
        D=np.empty((25,49))
        for i in range(49):
            v=y0.astype(complex);v[i]+=1e-25j
            D[:,i]=self.far_momentum(v).imag/1e-25
        left=D/np.r_[1,np.maximum(1,abs(self.ms[1:]**2+self.far))][:,None]
        return np.vstack([np.zeros((24,49)),left]),np.block([[np.eye(24),np.zeros((24,25))],[np.zeros((25,49))]])

    def audit(self,sol):
        t=np.unique(np.r_[sol.x,(sol.x[1:]+sol.x[:-1])/2,np.linspace(0,72,1153*3)])
        low=1.;dmin=1.;kin=proj=raw=0.
        for i in range(0,len(t),48):
            v=t[i:i+48];Y=sol.sol(v);Yp=sol.sol(v,1);r,w,rr,ell,A=self.mat.geometry(v)
            b,d,ww,E,p,u,vv,B,S,force,_=self.fields(v,Y)
            low=min(low,float(S.min()));dmin=min(dmin,float((1-ww*ww*(1+p)**2/E-ww*ww*u*u).min()))
            dif=self.scale*(Yp-self.rhs(v,Y))
            kin=max(kin,float(np.max(abs(dif[:24]))));proj=max(proj,float(np.max(abs(dif[24:]))))
            normalized=(self.scale*Yp[24:].T@self.co-force)*S/E
            raw=max(raw,float(np.max(abs(normalized))))
        return dict(original_far_moment_abs=float(abs(self.scale*self.far_momentum(sol.y[:,0])).max()),
            original_outer_height_abs=float(abs(self.ro*self.wo*self.scale*sol.y[:24,-1]-self.fraction*self.mat.H).max()),
            min_A=low,min_physical_D=dmin,complete_material_residual=raw,kinematic=kin,projected=proj,
            actual_outer_slope=(self.wo*self.scale*sol.y[24:,-1]).tolist())

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","template","design","annulus","out"):p.add_argument("--"+k,type=Path,required=True)
    args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    m=Material(args.source,args.template,args.design,args.annulus,args.out)
    try:
        e=Direct(m);Y=m.seed.copy();t=m.t
        # Choose a physically checked starting radius in amplitude continuation. Work towards the same full target.
        scale=min(1.,.15/max(.15,1-m.ready["linearA"]));threshold=max(1e-20,float(np.max(abs(Y))))
        fractions=[scale]
        while fractions[-1]<1:fractions.append(min(1.,2*fractions[-1]))
        previous=0.;records=[]
        for k,f in enumerate(fractions):
            e.scale=f*threshold;e.fraction=f
            if not previous:Y=m.seed/threshold
            else:Y=sol.y.copy()   # homogeneous normalized predictor at the new amplitude
            sol=solve_bvp(e.rhs,e.bc,t,Y,fun_jac=e.jac,bc_jac=e.bc_jac,tol=3e-7,bc_tol=2e-11,max_nodes=5000,verbose=1)
            file=args.out/("full-material-"+str(k)+".npz")
            np.savez_compressed(file,t=sol.x,states=sol.y,coeff=sol.sol.c,normalization=e.scale,fraction=f,outer_H=m.H)
            fine=Direct(m,768);fine.scale=e.scale;fine.fraction=f;audit=fine.audit(sol)
            row=dict(fraction=f,source_fraction=previous,success=bool(sol.success),nodes=len(sol.x),iterations=sol.niter,
                     rms=float(sol.rms_residuals.max()),message=sol.message,field_sha256=digest(file),audit=audit)
            records.append(row);write(args.out/"direct-return.json",records)
            print(json.dumps(dict(fraction=f,success=row["success"],nodes=len(sol.x),rms=row["rms"],field_sha256=digest(file),audit=audit)),flush=True)
            if not (sol.success and audit["min_A"]>0 and audit["min_physical_D"]>0):
                raise RuntimeError("The full physically sampled finite microtail is open at this fraction")
            t=sol.x;previous=f
    finally:m.close()

if __name__=="__main__":main()
