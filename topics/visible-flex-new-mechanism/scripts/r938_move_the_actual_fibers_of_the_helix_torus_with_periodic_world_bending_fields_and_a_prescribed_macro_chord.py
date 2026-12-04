"""Two-period physical displacement solves and nonlinear positions on the actual R1273 torus."""
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.linalg import solve
from scipy.spatial import ConvexHull, cKDTree, distance


def trig(angle,order,d=0):
    columns=[np.ones_like(angle) if d==0 else np.zeros_like(angle)]
    for k in range(1,order+1):
        arg=k*angle+d*np.pi/2
        columns.extend([k**d*np.cos(arg),k**d*np.sin(arg)])
    return np.stack(columns,axis=-1)


def frame(q):
    b=.25;c=np.cos(2*q);s=np.sin(2*q)
    speed=np.stack((-2*b*s,1+b*c,2*b*c),axis=-1)
    acc=np.stack((-1-5*b*c,-4*b*s,-4*b*s),axis=-1)
    jerk=np.stack((14*b*s,-1-13*b*c,-8*b*c),axis=-1)
    cr=np.cross(speed,acc);cr1=np.cross(speed,jerk)
    w=np.linalg.norm(speed,axis=-1);u=np.linalg.norm(cr,axis=-1)
    T=speed/w[:,None];B=cr/u[:,None];N=np.cross(B,T)
    det=-6*b*(8*b+(1-16*b*b)*c-6*b*c*c+b*b*c**3)
    det1=12*b*s*((1-16*b*b)-12*b*c+3*b*b*c*c)
    w1=np.sum(speed*acc,axis=-1)/w
    du=np.sum(cr*cr1,axis=-1)/u**2
    k=u/w**2;k1=k*(du-2*w1/w)
    spin=w*det/u**2;spin1=(w1*det+w*det1-2*w*det*du)/u**2
    def world(x):
        return np.stack((x[:,0]*np.cos(q)-x[:,1]*np.sin(q),x[:,0]*np.sin(q)+x[:,1]*np.cos(q),x[:,2]),axis=-1)
    center=world(np.stack((1+b*c,np.zeros_like(q),b*s),axis=-1))
    return center,world(T),world(N),world(B),w,w1,k,k1,spin,spin1


class Model:
    def __init__(self,n,m,rho):
        self.n=n;self.m=m;self.rho=rho

    def operators(self,q,v):
        q0,v0=np.meshgrid(q,v,indexing="ij");q0=q0.ravel();v0=v0.ravel()
        _,_,_,_,W,_,K,_,spin,_=frame(q0)
        def bank(dq,dv):
            return (trig(q0,self.n,dq)[:,:,None]*trig(v0,self.m,dv)[:,None,:]).reshape(len(q0),-1)
        b,bq,bv=bank(0,0),bank(1,0),bank(0,1)
        true=W-self.rho*K*np.cos(v0)
        adv=(bq-spin[:,None]*bv)/true[:,None]
        lk=(-K*np.sin(v0)[:,None].ravel())[:,None]*b-K[:,None]*np.cos(v0)[:,None]*bv
        eq1=np.concatenate((adv,-lk/true[:,None]),axis=1)
        eq2=np.concatenate(((lk+(W/self.rho)[:,None]*bv)/true[:,None],adv),axis=1)
        # First row and second (mixed) row are the true orthonormal half-metric
        # diagonal and twice its shear, respectively. vv is identically zero.
        weights=np.sqrt(true/np.sum(true))[:,None]
        return np.vstack((weights*eq1,weights*eq2/np.sqrt(2)))

    def constraints(self):
        low=trig(np.array([0.]),self.n)[0]
        qa=trig(np.array([0.,np.pi]),self.n).mean(axis=0)
        dv=trig(np.array([np.pi]),self.m,1)[0]
        size=(2*self.n+1)*(2*self.m+1)
        matrix=np.zeros((7,2*size));rhs=np.zeros(7)
        for side in range(2):
            for j in range(3):
                z=np.zeros((2*self.n+1,2*self.m+1))
                z[:,j]=low
                matrix[3*side+j,side*size:(side+1)*size]=z.ravel()
        matrix[6,size:]=np.outer(qa,dv).ravel();rhs[6]=1
        return matrix,rhs

    def coefficients(self):
        q=2*np.pi*(np.arange(4*self.n+5)+.21)/(4*self.n+5)
        v=2*np.pi*(np.arange(4*self.m+9)+.09)/(4*self.m+9)
        op=self.operators(q,v);A=op.T@op
        constraints,values=self.constraints()
        regularizer=2.e-12
        A.flat[::len(A)+1]+=regularizer
        kkt=np.block([[A,constraints.T],[constraints,np.zeros((7,7))]])
        answer=solve(kkt,np.r_[np.zeros(len(A)),values],assume_a="sym")
        coeff=answer[:len(A)]
        return coeff.reshape(2,2*self.n+1,2*self.m+1),dict(
            linear_work_rms=float(np.linalg.norm(op@coeff)),constraint_error=float(np.max(abs(constraints@coeff-values))),
            ridge=regularizer,controls=len(coeff))

    def jets(self,q,v,coeff):
        # q and v here are paired points, including complete shifted check grids.
        A,C=coeff
        def f(bank,dq,dv):
            return np.einsum("ij,jk,ik->i",trig(q,self.n,dq),bank,trig(v,self.m,dv),optimize=True)
        def column(dq,dv):
            return np.stack((f(A,dq,dv),-f(C,dq,dv+1),f(C,dq,dv)),axis=1)
        center,T,N,B,W,Wq,K,Kq,spin,spin1=frame(q)
        cv=np.cos(v);sv=np.sin(v);z=np.zeros_like(q)
        e=cv[:,None]*N+sv[:,None]*B
        d=-sv[:,None]*N+cv[:,None]*B
        def world(x):
            return T*x[:,0,None]+e*x[:,1,None]+d*x[:,2,None]
        def vec(x,y,z):
            return np.stack(np.broadcast_arrays(x,y,z),axis=1)
        omega=vec(spin,K*sv,K*cv);omq=vec(spin1,Kq*sv,Kq*cv)
        omv=vec(z,K*cv,-K*sv);unit=vec(1+z,z,z)
        b,bq,bv=column(0,0),column(1,0),column(0,1)
        Dq=bq+np.cross(omega,b);Dv=bv+np.cross(unit,b)
        Dqq=column(2,0)+2*np.cross(omega,bq)+np.cross(omq,b)+np.cross(omega,np.cross(omega,b))
        Dqv=column(1,1)+np.cross(omv,b)+np.cross(omega,bv)+np.cross(unit,Dq)
        Dvv=column(0,2)+2*np.cross(unit,bv)+np.cross(unit,np.cross(unit,b))
        rho=self.rho;L=W-rho*K*cv
        xq=vec(L,z,rho*spin);xv=vec(z,z,rho+z)
        xqq=vec(Wq-rho*Kq*cv,z,rho*spin1)+np.cross(omega,xq)
        xqv=vec(rho*K*sv,z,z)+np.cross(unit,xq)
        xvv=np.cross(unit,xv)
        X=[center+rho*e,*map(world,[xq,xv,xqq,xqv,xvv])]
        V=list(map(world,[b,Dq,Dv,Dqq,Dqv,Dvv]))
        return X,V,L,spin

    def check(self,grid,coeff,amplitudes):
        nq,nv,shift=grid
        q,v=np.meshgrid(2*np.pi*(np.arange(nq)+shift)/nq,2*np.pi*(np.arange(nv)+.7*shift)/nv,indexing="ij")
        X,V,L,spin=self.jets(q.ravel(),v.ravel(),coeff)
        pe,pv=(V[1]-spin[:,None]*V[2])/L[:,None],V[2]/self.rho
        te,tv=(X[1]-spin[:,None]*X[2])/L[:,None],X[2]/self.rho
        dot=lambda a,b:np.sum(a*b,axis=-1)
        diag=dot(te,pe);mix=.5*(dot(te,pv)+dot(tv,pe))
        eigen=.5*(abs(diag)+np.sqrt(diag**2+4*mix**2))
        hi=np.fft.rfft(V[0].reshape(nq,nv,3),axis=1)/nv
        macroq=np.array([0.,np.pi]);xx,vv,_,_=self.jets(macroq,np.full(2,np.pi),coeff)
        baseline=np.linalg.norm(xx[0][0]-xx[0][1])/2
        report=dict(shape=[nq,nv],linear_max=float(eigen.max()),linear_rms=float(np.sqrt(np.average(diag**2+2*mix**2,weights=L))),
            linear_vv_max=float(abs(dot(tv,pv)).max()),world_velocity_max=float(np.linalg.norm(V[0],axis=-1).max()),
            world_velocity_first_degree_rms=float(np.sqrt(np.mean(np.sum(abs(hi[:,0])**2+2*abs(hi[:,1])**2,axis=-1)))),
            amplitudes=[])
        for x in amplitudes:
            P,Pq,Pv,Pqq,Pqv,Pvv=[h+x*t for h,t in zip(X,V)]
            t=(Pq-spin[:,None]*Pv)/L[:,None];u=Pv/self.rho
            E=dot(t,t);G=dot(u,u);F1=dot(t,u);discr=np.sqrt((E-G)**2+4*F1**2)
            hi=.5*(E+G+discr);lo=.5*(E+G-discr)
            normal=np.cross(u,t);area=np.linalg.norm(normal,axis=-1);normal/=area[:,None]
            den=E*G-F1*F1
            aa=dot(Pqq-2*spin[:,None]*Pqv+(spin**2)[:,None]*Pvv,normal)/L**2
            cc=dot(Pvv,normal)/self.rho**2
            bb=dot(Pqv-spin[:,None]*Pvv,normal)/(L*self.rho)
            trace=(aa*G+cc*E-2*F1*bb)/den
            determinant=(aa*cc-bb*bb)/den
            abs_curve=.5*(abs(trace)+np.sqrt(np.maximum(0,trace**2-4*determinant)))
            point=xx[0]+x*vv[0];newhalf=np.linalg.norm(point[0]-point[1])/2
            hull=P[ConvexHull(P).vertices]
            D=distance.pdist(hull).max()
            r=.1*(2*(1.25+self.rho))
            tree=cKDTree(P)
            penetrations=[]
            for sign in (-1,1):
                distances,indices=tree.query(P+sign*r*normal,k=2)
                nearest=np.where(indices[:,0]==np.arange(len(P)),distances[:,1],distances[:,0])
                penetrations.append(float(np.max(r-nearest)))
            report["amplitudes"].append(dict(amplitude=x,metric_residual=float(max((hi-1).max(),(1-lo).max())),
                minimum_gram=float(lo.min()),jacobian_min=float(area.min()),max_abs_curvature=float(abs_curve.max()),
                diameter_lower=float(D),tested_radius=float(r),normal_ball_penetrations=penetrations,
                material_witness_from_half_chord=float(abs(baseline-newhalf))))
        return report


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);start=time.perf_counter_ns()
    report={"worlds":[], "repeated_science_evaluations":0}
    for n,m in cfg["orders"]:
        for r in cfg["radii"]:
            model=Model(n,m,r);coeff,stats=model.coefficients()
            fn=out/("world-%d-%d-%s.npz"%(n,m,str(r)))
            np.savez_compressed(fn,coeff=coeff,n=n,m=m,rho=r)
            checks=[model.check(grid,coeff,cfg["amplitudes"]) for grid in cfg["held_grids"]]
            row=dict(n=n,m=m,rho=r,coefficients=fn.name,work=stats,checks=checks)
            report["worlds"].append(row);report["elapsed_ns"]=time.perf_counter_ns()-start
            (out/"summary.json").write_text(json.dumps(report,indent=2)+"\n")
            print("HELIX_ACTUAL_BENDING_FIELD",n,m,r,stats["linear_work_rms"],[c["linear_max"] for c in checks],
                  [round(b["metric_residual"],6) for b in checks[-1]["amplitudes"]],flush=True)
    print("HELIX_ACTUAL_WORLD_SUMMARY",json.dumps(report),flush=True)


if __name__=="__main__":
    main()
