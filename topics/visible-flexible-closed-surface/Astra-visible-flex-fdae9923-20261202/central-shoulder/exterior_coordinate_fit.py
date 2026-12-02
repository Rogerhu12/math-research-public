"""Outer material-coordinate fit of a fixed R9009 body, preserving both genuine cuffs."""
import argparse
from hashlib import sha256
from fractions import Fraction
from pathlib import Path
import sys

import numpy as np
from scipy.interpolate import CubicSpline, RectBivariateSpline
from scipy.linalg import solve

from matched_center import original


def design(y,theta,descriptors):
    y,theta=np.broadcast_arrays(y,theta)
    B=np.zeros((y.size,len(descriptors),3))
    for j,(center,frequency,polarization) in enumerate(descriptors):
        t=(y.ravel()-center)/.055
        u=theta.ravel();v=np.maximum(0.,1-t*t)
        shape=v**3
        slope=-6*t*v*v/.055
        cs=np.cos(frequency*u);sn=np.sin(frequency*u)
        if polarization:
            B[:,j]=np.column_stack((shape*sn,slope*sn,shape*frequency*cs))
        else:
            B[:,j]=np.column_stack((shape*cs,slope*cs,-shape*frequency*sn))
    return B


def material_map(B,coeff,is_angle):
    def terms(select):
        return np.einsum("njk,j->nk",B[:,select,:],coeff[select])
    delta=terms(~is_angle);angle=terms(is_angle)
    return (delta[:,0],angle[:,0],1+delta[:,1],delta[:,2],angle[:,1],1+angle[:,2])


def pullback(form,jac,target):
    e,g=target
    A,B,C=form.T
    fy,fu,gy,gu=jac
    E=A*fy*fy+2*B*fy*gy+C*gy*gy
    F=A*fy*fu+B*(fy*gu+fu*gy)+C*gy*gu
    G=A*fu*fu+2*B*fu*gu+C*gu*gu
    residual=np.stack((E/e-1,np.sqrt(2)*F/np.sqrt(e*g),G/g-1),axis=1)
    x,b,z=residual.T
    peak=abs(x+z)/2+np.hypot((x-z)/2,b/np.sqrt(2))
    return residual,peak


class Metric:
    def __init__(self,field,reference_order,ny=321,nt=96):
        self.field=field;self.u=2*np.pi*np.arange(reference_order)/reference_order
        ys=np.linspace(.55,1,ny);theta=2*np.pi/3*np.arange(nt)/nt
        forms=[];target=[]
        for y in ys:
            jets,moments=original(field,y,theta,self.u)
            Y,T=jets[1:3]
            forms.append(np.column_stack(((Y*Y).sum(1),(Y*T).sum(1),(T*T).sum(1))))
            target.append((moments[0],moments[1]**2))
        samples=np.asarray(forms)
        periodic=np.concatenate((samples,samples,samples[:,:1]),axis=1)
        angles=np.r_[theta-2*np.pi/3,theta,[2*np.pi/3]]
        self.spline=[RectBivariateSpline(ys,angles,periodic[:,:,k]) for k in range(3)]
        self.target=CubicSpline(ys,target)

    def form(self,y,theta,dy=0,du=0):
        wrap=(theta+np.pi/3)%(2*np.pi/3)-np.pi/3
        return np.stack([p.ev(y,wrap,dx=dy,dy=du) for p in self.spline],axis=-1)

    def literal(self,ys,thetas):
        from reference_audit import primitive
        result=[]
        for start in range(0,len(ys),24):
            y=ys[start:start+24];a=thetas[start:start+24]%(2*np.pi)
            jets=self.field.jets(y,self.u);V,W,B=jets[1],jets[2],jets[4]
            speed=np.linalg.norm(W,axis=-1)
            sy=(W*B).sum(-1)/speed
            radius=speed.mean(axis=1,keepdims=True)
            uu=speed/radius
            uy=primitive((sy-sy.mean(axis=1,keepdims=True)*uu)/radius)
            U=self.u[None,:]+primitive(uu-1)
            P=V-W*(uy/uu)[...,None]
            E=(P*P).sum(-1);F=(P*W).sum(-1)/uu
            for k,theta in enumerate(a):
                raw=np.column_stack((E[k],F[k]))
                ef=CubicSpline(np.r_[U[k],2*np.pi],np.vstack((raw,raw[0])),bc_type="periodic")(theta)
                result.append((ef[0],ef[1],radius[k,0]**2))
        return np.asarray(result)


class Grid:
    def __init__(self,model,desc,ny,nt,radial_phase,angle_phase):
        ys=.5501+.4499*(np.arange(ny)+radial_phase)/ny
        ts=(2*np.pi/3)*(np.arange(nt)+angle_phase)/nt
        y,t=np.meshgrid(ys,ts,indexing="ij")
        self.y=y.ravel();self.t=t.ravel();self.B=design(y,t,desc)
        self.angle=np.asarray([bool(row[2]) for row in desc])
        self.target=model.target(self.y).T
        self.model=model

    def evaluate(self,coeff,linear=False,literal=False):
        f,g,fy,fu,gy,gu=material_map(self.B,coeff,self.angle)
        ys=self.y+f;ts=self.t+g
        method=self.model.literal if literal else self.model.form
        form=method(ys,ts)
        target=self.target
        if literal:
            # Independent original-metric evaluation at the material coordinates.
            unique,inverse=np.unique(self.y,return_inverse=True)
            moments=[original(self.model.field,q,np.array([0.]),self.model.u)[1] for q in unique]
            moments=np.asarray(moments)
            target=(moments[inverse,0],moments[inverse,1]**2)
        rr,peak=pullback(form,(fy,fu,gy,gu),target)
        if not linear:
            index=int(peak.argmax())
            return float(peak[index]),float(self.y[index]),float(self.t[index])
        metric_y=self.model.form(ys,ts,dy=1)
        metric_t=self.model.form(ys,ts,du=1)
        deriv=np.where(self.angle[None,:,None],metric_t[:,None,:],metric_y[:,None,:])
        basis,by,bt=self.B.transpose(2,0,1)
        dA,dB,dC=(deriv*basis[:,:,None]).transpose(2,0,1)
        e,g=target
        left=np.where(self.angle[None,:],(form[:,1]*fy+form[:,2]*gy)[:,None],
                      (form[:,0]*fy+form[:,1]*gy)[:,None])
        right=np.where(self.angle[None,:],(form[:,1]*fu+form[:,2]*gu)[:,None],
                       (form[:,0]*fu+form[:,1]*gu)[:,None])
        fy,fu,gy,gu=[x[:,None] for x in (fy,fu,gy,gu)]
        j0=(dA*fy**2+2*dB*fy*gy+dC*gy**2+2*left*by)/e[:,None]
        j1=np.sqrt(2)*(dA*fy*fu+dB*(fy*gu+fu*gy)+dC*gy*gu+left*bt+right*by)/np.sqrt(e*g)[:,None]
        j2=(dA*fu**2+2*dB*fu*gu+dC*gu**2+2*right*bt)/g[:,None]
        J=np.stack((j0,j1,j2),axis=1)
        return rr,peak,J


def diffeomorphism_bound(coeff,descriptors):
    # The derivative supports and all stored binary coefficients are exact rational inputs.
    f=Fraction
    rows=[(f(float(center)),int(m),int(t),abs(f(float(a))))
          for (center,m,t),a in zip(descriptors,coeff)]
    width=f(float(.055))
    breaks=sorted({x+sign*width for x,_,_,_ in rows for sign in (-1,1)})
    assert breaks[0]>f(55,100) and breaks[-1]<=1
    worst=f(0)
    for x,z in zip(breaks,breaks[1:]):
        s=(x+z)/2
        sums=[[f(0),f(0)],[f(0),f(0)]]
        for center,m,t,amp in rows:
            if abs(s-center)<width:
                sums[t][0]+=6*amp/width
                sums[t][1]+=m*amp
        worst=max(worst,sum(v*v for pair in sums for v in pair))
    assert worst<1
    return float(worst)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source",type=Path,default=Path(__file__).resolve().parent.parent/"resonant-torus")
    p.add_argument("--reference-order",type=int,default=768);p.add_argument("--modes",type=int,default=4)
    p.add_argument("--steps",type=int,default=6)
    args=p.parse_args();sys.path.insert(0,str(args.source))
    from meridian_piecewise_evaluator import activate
    from window_fixed_fit import WindowField
    activate();field=WindowField(args.source)
    model=Metric(field,args.reference_order)
    desc=[(float(.615+.030*j),3*k,pol) for j in range(12) for k in range(args.modes+1)
          for pol in ((0,) if k==0 else (0,1))]
    c=np.zeros(len(desc))
    train=Grid(model,desc,98,20,.4,.21);held=Grid(model,desc,175,32,.27,.37)
    fine=Grid(model,desc,251,48,.43,.19)
    records=[c.copy()]
    print("initial coordinate metrics",train.evaluate(c),held.evaluate(c),flush=True)
    for i in range(args.steps):
        rr,peaks,J=train.evaluate(c,linear=True)
        root=np.sqrt(.05+(peaks/.0117)**(1+i/2))
        mat=(J*root[:,None,None]).reshape(-1,len(c))
        rhs=-(rr*root[:,None]).ravel()
        d=solve(mat.T@mat+1e-7*np.eye(len(c)),mat.T@rhs,assume_a="pos")
        old=held.evaluate(c)[0]
        for j in range(8):
            trial=c+d/(2**j)
            p1=train.evaluate(trial);p2=held.evaluate(trial)
            if p1[0]<peaks.max() and p2[0]<old:
                c=trial;records.append(c.copy())
                print("step",i+1,"scale",1/2**j,"train",p1,"held",p2,flush=True)
                break
        else:
            break
    for i,coeff in enumerate(records):
        norm_bound=diffeomorphism_bound(coeff,desc)
        # The frozen metric and pullback tensors are evaluated directly from the
        # original controls and their angular integrals at the new coordinates.
        fingerprint=sha256(coeff.astype("<f8").tobytes()).hexdigest()
        print("literal full exterior",i,fine.evaluate(coeff,literal=True),"coefficient_sha",fingerprint,
              "squared diffeomorphism derivative upper",norm_bound,flush=True)


if __name__=="__main__":
    main()
