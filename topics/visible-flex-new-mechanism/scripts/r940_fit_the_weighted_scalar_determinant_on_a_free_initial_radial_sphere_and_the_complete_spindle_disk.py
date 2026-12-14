"""Fit the full squared-radius equation on one actual radial initial metric.

The quadrature integrates the determinant residual on the whole sphere.
All controls, including the common initial radial field, change positions or the
scalar used to recover them. These finite quadrature values are diagnostic.
"""
import argparse
import hashlib
import json
import numpy as np
import torch
from scipy.interpolate import BSpline
from numpy.polynomial.legendre import leggauss
import r940_free_actual_spindle_return_positions_in_both_latitudes_and_on_the_complete_polar_cap as cart
from r940_fit_one_actual_spherical_direction_map_and_a_radial_field_on_the_full_moving_spindle_return import physical_seed
from r940_solve_the_two_remaining_spindle_metric_entries_with_nonplanar_unit_tangents import array

PI=np.pi
class Price:
    def __init__(self,nt,nv,ns,m,n,amp,hard,bulge):
        self.t=np.linspace(0,amp,nt)
        self.tem=array(BSpline.design_matrix(self.t/amp,np.r_[[0.]*3,[0,.5,1],[1.]*3],3).toarray())
        roots,wt=leggauss(nv);v=np.arcsin((roots+1)/2)
        s=(np.arange(ns)+.5)*PI/ns
        S,V=np.meshgrid(s,v);cart.HARD=hard;dd=.000095
        self.weights=array(np.broadcast_to(wt[:,None]/(2*ns),S.shape).copy())[None]
        c=np.cos(V);slope=-np.tan(V)
        def vals(v,s):
            R,D=physical_seed(v,s,self.t,hard)
            a=(1-.34*self.t)[:,None,None]
            u=1.735;t=np.clip((s-u)/(PI-u),0,1)
            z=np.clip((abs(v)-1.14)/.22,0,1)
            scale=t**3*(10+t*(-15+6*t))*(1-z**3*(10+z*(-15+6*z)))
            R=R+(bulge-1.02)*(1-a)/.34*np.cos(v)**2*scale
            B=cart.basis(v,s,m,n)[:,:,0]
            return np.concatenate([np.moveaxis(np.log(R),0,-1),B],axis=-1)
        Q=vals(V,S); Sp=vals(V,S+dd);Sm=vals(V,S-dd)
        Vp=vals(V+dd,S);Vm=vals(V-dd,S)
        dc=c[...,None]; sc=slope[...,None]
        qs=(Sp-Sm)/(2*dd*dc);qv=(Vp-Vm)/(2*dd)
        qss=(Sp-2*Q+Sm)/(dd**2*dc**2)+sc*qv
        qsv=(vals(V+dd,S+dd)-vals(V+dd,S-dd)-vals(V-dd,S+dd)+vals(V-dd,S-dd))/(4*dd**2*dc)-sc*qs
        qvv=(Vp-2*Q+Vm)/dd**2
        self.base=[];self.bs=[]
        for q in (Q,qs,qv,qss,qsv,qvv):
            self.base.append(array(np.moveaxis(q[...,:nt],-1,0)))
            self.bs.append(array(q[...,nt:].reshape(-1,m*n)))
        self.nv=nv;self.ns=ns;self.v=v;self.s=s
        self.tm=array(self.t)[:,None,None]

    def fields(self,initial,phase):
        c=self.tem@phase
        fj=[(initial@b.T).reshape(1,self.nv,self.ns) for b in self.bs]
        zj=[x+y+self.tm*(c@b.T).reshape(len(self.t),self.nv,self.ns) for x,y,b in zip(self.base,fj,self.bs)]
        f,fx,fy,fxx,fxy,fyy=fj
        z,zx,zy,zxx,zxy,zyy=zj
        rr=(2*f).exp();uv=.5*(2*z).exp();r=z.exp()
        u,v=2*uv*zx,2*uv*zy
        uxx=2*uv*(zxx+2*zx.square());uxy=2*uv*(zxy+2*zx*zy);uyy=2*uv*(zyy+2*zy.square())
        A=1+fx.square();B=fx*fy;C=1+fy.square();D=1+fx.square()+fy.square()
        d0=rr.square()*D
        K=((A-fxx)*(C-fyy)-(B-fxy).square())/(rr*D.square())
        dot=(fx*u+fy*v)/D
        p2=2*uv-(u.square()+v.square()-D*dot.square())/rr
        # Below the support barrier this signed loss still gives a finite
        # derivative. A valid angular metric requires genuine p2>0 everywhere.
        p=torch.sqrt(p2.clamp(min=.055))
        h11=uxx-2*fx*u+dot*(A-fxx)-rr*A
        h12=uxy-fx*v-fy*u+dot*(B-fxy)-rr*B
        h22=uyy-2*fy*v+dot*(C-fyy)-rr*C
        disc=h11*h22-h12.square()
        resid=disc/d0-K*p2
        tr=(C*h11-2*B*h12+A*h22)/(rr*D)
        gap=torch.sqrt((.25*tr.square()-disc/d0).clamp(min=1.e-14))
        focus=.207*(.5*tr.abs()+gap)/p
        W=(r**5/p**7)*rr*D.sqrt()
        # Cube-root taper in the first iterations is used only as an optimizer
        # weight; the audit performs the stated untapered full RMS quadrature.
        return resid,focus,p2,W,r,rr,K,uv

    def loss(self,ini,var,step):
        q,k,b,W,r,rr,K,U=self.fields(ini,var)
        def avg(v):return (v*self.weights).sum((1,2))
        defect=q*W.sqrt()
        t=2.0 if step>.6 else 1.+step/.6
        robust=(1.+defect.square()).pow(t/2)-1.
        e=avg(robust)
        loss=.5*(e.mean()+e.max())
        loss+=.65*avg(torch.relu(k-.94).square()).mean()
        loss+=12*avg(torch.relu(.14-b).square()).mean()+3*torch.relu(.05-b.min()).square()
        loss+=25*avg(torch.relu(r[:1]-1.055).square()).mean()
        loss+=.0002*(ini.square().mean()+var.square().mean())
        return loss

    @torch.no_grad()
    def audit(self,ini,var):
        q,k,p2,w,r,rr,K,U=self.fields(ini,var)
        price=(self.weights*q.square()*w).sum((1,2)).sqrt()
        out=[]
        for j,t in enumerate(self.t):
            i=np.unravel_index(int(abs(q[j]*w[j].sqrt()).argmax()),q[j].shape)
            valid=bool(p2[j].min()>0)
            exact=float((self.weights[0]*q[j].square()*w[j]*(p2[j].clamp(min=.055)/p2[j]).pow(3.5)).sum().sqrt()) if valid else None
            out.append(dict(t=float(t),rms_quadrature=exact,clipped_score=float(price[j]),minimum_support_square=float(p2[j].min()),
                 formal_focus=float(k[j].max()),max_radius=float(r[j].max()),at=[float(self.v[i[0]]),float(self.s[i[1]])],
                 initial_K_min=float(K.min()),initial_K_max=float(K.max())))
        return out

def main(a):
    torch.set_num_threads(2)
    ini=torch.zeros(a.radial*a.angle);var=torch.zeros(5,a.radial*a.angle)
    log=[]
    for amp in (.12,.35,.65,1.):
        models=[Price(4*k+1,k*a.nv,k*a.ns,a.radial,a.angle,amp,a.hard,a.bulge) for k in (1,2)]
        ini=torch.nn.Parameter(ini.detach());var=torch.nn.Parameter(var.detach())
        opt=torch.optim.Adam([ini,var],lr=.0014)
        for it in range(a.steps+1):
            if it in (0,a.steps):
                out=models[1].audit(ini,var);log.append(dict(amp=amp,step=it,rows=out));print("RMS_CAP",json.dumps(log[-1]),flush=True)
            if it==a.steps:break
            if it in (a.steps//2,3*a.steps//4):opt.param_groups[0]["lr"]*=.65
            opt.zero_grad();l=models[0].loss(ini,var,it/a.steps);l.backward()
            torch.nn.utils.clip_grad_norm_([ini,var],18.);opt.step()
    np.savez_compressed("radial-scalar.npz",initial=ini.detach().numpy(),motion=var.detach().numpy())
    code=hashlib.sha256(open("radial-scalar.npz","rb").read()).hexdigest()
    open("radial-scalar.json","w").write(json.dumps(dict(args=vars(a),runs=log,sha=code),indent=2))
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("nv","ns","radial","angle","steps"):p.add_argument("--"+k,type=int,required=True)
    for k in ("hard","bulge"):p.add_argument("--"+k,type=float,required=True)
    main(p.parse_args())
