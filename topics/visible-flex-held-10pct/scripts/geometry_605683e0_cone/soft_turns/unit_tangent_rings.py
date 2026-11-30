"""Use unit tangent angles to represent each entire closed physical material ring at its exact prescribed speed."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import lu_factor,lu_solve

from metric_ring_test import geometry
from solve import write


def primitive(v):
    """Unique zero-mean periodic primitive on the sampled physical circle."""
    n=v.shape[-2]
    k=np.arange(n//2+1);mult=np.zeros(len(k),complex)
    mult[1:-1]=1/(1j*k[1:-1])
    return np.fft.irfft(np.fft.rfft(v,axis=-2)*mult[:,None],n=n,axis=-2)


def correction(s,flow):
    x=np.clip((s-.5*flow.prefix_end)/(.4*flow.prefix_end),0.,1.)
    return 1-x**3*(10-15*x+6*x*x),-30*x*x*(1-x)**2/(.4*flow.prefix_end)


class TangentRing:
    def __init__(self,m,n):
        self.m=m;self.n=n
        self.u=2*np.pi*np.arange(n)/n
        omega=2*np.arange(1,m+1)
        self.sine=np.sin(omega[:,None]*self.u)
        self.pc=np.r_[np.ones((1,n))/n,2*np.cos(omega[:,None]*self.u)/n]
        self.ps=2*self.sine/n
        self.vertical=np.broadcast_to([0.,0.,1.],(1,n,3))

    def geometry(self,g,h):
        b=self.u+g;c=np.cos(h);v=np.sin(h);cb=np.cos(b);sb=np.sin(b)
        T=np.column_stack((-c*sb,c*cb,v))
        Tg=np.column_stack((-c*cb,-c*sb,np.zeros_like(c)))
        Th=np.column_stack((v*sb,-v*cb,c))
        B=primitive(T)
        return T,Tg,Th,B

    def ring(self,r,rp,chi,chip,core,y,old_velocity,differentiate=False):
        m=self.m;ss=self.sine
        g,h=chi*core+y[:m]@ss,y[m:]@ss
        T,Tg,Th,B=self.geometry(g,h)
        field=np.concatenate((ss[:,:,None]*Tg,ss[:,:,None]*Th))
        C=np.concatenate((r*primitive(field),self.vertical))
        U0=rp*B+r*chip*primitive(Tg*core[:,None])
        if old_velocity is None:
            old_velocity=np.tile([0.,0.,np.sqrt(max(0.,1-rp*rp))],(self.n,1))+rp*B
        a=C.reshape(len(C),-1);b=(old_velocity-U0).ravel()
        z=np.linalg.solve(a@a.T,a@b)
        F=self.ps@np.einsum("uA,kuA->uk",T,C)
        for it in range(9):
            U=U0+np.einsum("k,kuA->uA",z,C)
            E=np.einsum("uA,uA->u",U,U)-1.
            cross=np.einsum("uA,uA->u",T,U)
            v=np.r_[self.pc@E,self.ps@cross]
            J=np.r_[2*self.pc@np.einsum("uA,kuA->uk",U,C),F]
            if np.max(abs(v))<7e-13:break
            dz=np.linalg.solve(J,-v);z+=dz
            if not np.isfinite(z).all():raise FloatingPointError("Unit tangent ring left the finite domain")
        else:raise FloatingPointError("The full positive ring velocity did not converge")
        if np.min(np.einsum("uA,uA->u",U,old_velocity))<=0:
            raise FloatingPointError("The physical meridian direction flipped")
        detail=dict(T=T,Tg=Tg,Th=Th,B=B,U=U,C=C,J=J,g=g,h=h,E=E,F=cross,newton=it)
        return z,detail


def phase(T,u):
    angle=np.arctan2(-T[:,0],T[:,1])-u
    return (angle+np.pi)%(2*np.pi)-np.pi


def main(a):
    a.out.mkdir(parents=True,exist_ok=True)
    row,obj,flow,knots,poly=geometry(a.source,a.seed)
    ss=np.unique(np.r_[np.linspace(0,flow.end,171),knots,flow.actual_turns.breaks,(knots[:-1]+knots[1:])/2])
    n=384;ns=1536;B0,B1,B2=flow.basis(ns);u=2*np.pi*np.arange(n)/n
    core=phase(obj._core.evaluate(u)["Ft"].real,u)
    levels=sorted(set([obj.M,18,24,32]));solver={m:TangentRing(m,n) for m in levels}
    result={m:[] for m in levels};states={m:[] for m in levels};cut={}
    for k in range(0,len(ss),4):
        s=ss[k:k+4];Y=poly(s)
        frame=flow.frame(s,obj.q*Y,B1,B2);oldgeo=frame["geo"]
        R,Rp,_=flow.profile(s)
        for i,x in enumerate(s):
            d=frame["d"][i].real;th=oldgeo["theta"][i].real;rho=oldgeo["rho"][i].real
            raw=np.c_[d/rho[:,None],frame["Vnormal"][i].real,
                      (oldgeo["pos"]+obj.q*flow.values(Y,B0))[i].real]
            data=CubicSpline(np.r_[th,2*np.pi],np.vstack((raw,raw[0])),axis=0,bc_type="periodic")(u)
            t=data[:,:3];vold=data[:,3:6];po=data[:,6:];po=po-po.mean(axis=0)
            tt=t/np.linalg.norm(t,axis=1)[:,None];gg=phase(tt,u);hh=np.arcsin(tt[:,2])
            chi,chip=correction(x,flow);r=float(R[i]);rp=float(Rp[i])
            for m,q in solver.items():
                y=np.r_[q.ps@(gg-chi*core),q.ps@hh]
                if x==0:y*=0.
                z,dg=q.ring(r,rp,chi,chip,core,y,vold)
                unit=np.linalg.norm(dg["T"],axis=1)**2-1.
                err=np.linalg.norm(r*dg["B"]-po,axis=1)
                cond=np.linalg.cond(dg["J"])
                proj=np.r_[q.pc@dg["E"],q.ps@dg["F"]]
                result[m].append([np.max(abs(dg["E"])),np.max(abs(dg["F"])),np.max(abs(unit)),float(err.max()),
                                  np.max(abs(proj)),cond,np.min(np.einsum("uA,uA->u",dg["U"],vold)),
                                  np.max(abs(dg["T"].mean(axis=0))),int(dg["newton"])])
                states[m].append(np.r_[y,z])
                if x==ss[-1]:
                    h=-r*dg["B"][:,2];hr=-dg["U"][:,2]/rp
                    cut[m]=dict(H=(q.pc@h)[1:].tolist(),outward_slope=(q.pc@hr).tolist(),R=r,rp=rp)
    arrays={};answers={}
    for m in levels:
        v=np.asarray(result[m]);arrays["diagnostic"+str(m)]=v;arrays["states"+str(m)]=np.array(states[m])
        answers[str(m)]=dict(max_E=float(v[:,0].max()),max_F=float(v[:,1].max()),max_unit_speed=float(v[:,2].max()),
          maximal_image_displacement=float(v[:,3].max()),max_projected=float(v[:,4].max()),
          max_condition=float(v[:,5].max()),min_branch_product=float(v[:,6].min()),max_closure=float(v[:,7].max()),
          max_iterations=int(v[:,8].max()),worst_s_EF=[float(ss[v[:,j].argmax()]) for j in (0,1)],
          cut= cut[m])
    out=dict(seed=row["raw_sha256"],meridian_peak=row["peak"],discretizations=answers,samples=len(ss),
             material_angular_samples=n,source_angular_samples=ns,lambda_core=row["protection_homotopy"],
             scope="Actual unit-tangent material rings with changed images and original meridian. Velocities solved independently. Global BVP, full cap join and refinement remain open.")
    write(a.out/"unit-tangent-rings.json",out)
    np.savez_compressed(a.out/"unit-tangent-fields.npz",s=ss,source=row["raw_sha256"],**arrays)
    print(json.dumps({"actual_unit_tangent_rings":out}),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("source","seed","out"):p.add_argument("--"+k,type=Path,required=True)
    main(p.parse_args())
