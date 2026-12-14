"""Full return-disk experiment in two unit-tangent angles; all bounds sampled."""
import argparse
import hashlib
import json
import math

import numpy as np
import torch
from scipy.interpolate import BSpline
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree
from numpy.polynomial.legendre import leggauss
from r940_close_every_spindle_latitude_with_its_original_material_arclength import clocks, smooth

torch.set_default_dtype(torch.float64)
torch.set_num_threads(2)
PI=np.pi


def array(x):
    return torch.as_tensor(np.asarray(x),dtype=torch.float64)


def spline(q,n,top):
    knots=np.r_[[0.]*3,np.linspace(0,top,n-2),[top]*3]
    return np.asarray(BSpline.design_matrix(q,knots,3).todense())


def cap_height(a,v):
    ns,ws=leggauss(26)
    result=np.zeros(np.broadcast_shapes(a.shape,v.shape))
    for left,right in ((0,1.04),(1.04,1.39),(1.39,PI/2)):
        length=np.clip(v-left,0,right-left)
        u=left+length[...,None]*(ns+1)/2
        turn=smooth((u-1.04)/.35)
        # The reference at a=1 is the round unit sphere. The later outer
        # latitudes can flatten instead of shrinking with a hard meridional rate.
        tail=np.cos(u)*((a[...,None]-.66)/.34 + (1-a[...,None])/.34*np.cos(u)**2)
        dz=(1-turn)*np.sqrt(np.maximum(0,1-a[...,None]**2*np.sin(u)**2))+turn*tail
        result+=length*(dz@ws)/2
    return result


class Model:
    def __init__(self,ns,nv,t,m,n,offset=0):
        self.s=s=np.linspace(0,PI,ns)
        self.v=v=np.linspace(0,PI/2,nv)
        self.t=np.asarray(t); self.ds=s[1];self.dv=v[1]
        a=(1-.34*self.t)[:,None]
        phase,b,_,_,_=clocks(a,v[None,:],s)
        invariant=PI/2+s+(1/b[...,None]-1)*np.sin(s)
        residual=phase-invariant
        full=np.concatenate((residual,-residual[:,:,-2:0:-1]),axis=2)
        smooth_phase=invariant+gaussian_filter(full,(0,.032/self.dv,.030/self.ds),
                                    mode=("nearest","reflect","wrap"),truncate=3)[:,:,:ns]
        sv=np.arccos(np.clip((-.157+.29*np.sin(np.minimum(v,1.025)))/
                         np.cos(np.minimum(v,1.025)),-1,1))
        outside_s=smooth((s[None,:]-sv[:,None]-.001)/.13)
        outside_v=smooth((v-1.027)/.15)
        gate=1-(1-outside_s)*(1-outside_v[:,None])
        # Extend the circular front tangent on its prescribed open set,
        # blend the smoothed full return only near the hard edge.
        blend=smooth((s[None,:]-sv[:,None]-.0005)/.035)
        blend=1-(1-blend)*(1-outside_v[:,None])
        circular=PI/2+s[None,None,:]/b[...,None]
        phi=(1-blend)*circular+blend*smooth_phase
        phi=np.where((v>1.452)[None,:,None],PI/2+s,phi)
        ends=np.flatnonzero(np.abs(self.t)<1e-12)
        if len(ends): phi[ends]=PI/2+s
        self.base=array(phi)
        self.circular=array(circular)
        self.b=array(b)
        self.cv=array(np.cos(v)[None,:,None])
        self.z=array(cap_height(a,v[None,:]))
        self.bs=array(spline(s,n,PI))
        self.bv=array(spline(v,m,PI/2))
        self.ct=array(np.column_stack(((1-self.t)**2,2*self.t*(1-self.t),self.t**2)))
        self.gate=array(gate*np.sin(s)[None,:]*(1-smooth((v-1.404)/.048))[:,None])
        self.psi_gate=array(np.sin(v)[:,None]*np.ones((1,len(s))))
        self.origin_gate=array((outside_v*(1-smooth((v-1.405)/.055)))[None,:])
        self.bump=array(smooth((s-1.82)/.15)*smooth((2.54-s)/.15))
        self.a=array(a)
        self.ss=array(s)
        self.cell=torch.ones((nv,ns),dtype=torch.float64)
        self.cell*=array(np.maximum(.15,np.cos(v))[:,None])
        self.cell=self.cell/self.cell.mean()
        self.m=m;self.n=n;self.close_pairs=None

    def gradients(self,x,axis,spacing):
        return torch.gradient(x,spacing=(spacing,),dim=(axis,),edge_order=2)[0]

    def curves(self,angular,center):
        # Temporal Bezier coefficients include the initial pose; no fixed
        # initial placement or fixed old full return tensor is assumed.
        pv=torch.einsum("tk,kcmn,vm,sn->tcvs",self.ct,angular,self.bv,self.bs)
        ph=self.base+self.gate*pv[:,0]
        be=self.gate*self.psi_gate*pv[:,1]
        cb=torch.cos(be); sb=torch.sin(be)
        si=torch.sin(self.circular); co=torch.cos(self.circular)
        def integral(z):
            avg=(z[...,1:]+z[...,:-1])*(self.ds/2)
            return torch.cat([torch.zeros_like(z[...,:1]),torch.cumsum(avg,dim=-1)],dim=-1)
        rad=self.b[...,None]
        xs=rad*torch.cos(self.ss/rad)
        ys=rad*torch.sin(self.ss/rad)
        lam=torch.zeros_like(ph[:,:,0])
        for _ in range(5):
            arg=ph+lam[...,None]*self.bump
            err=ys[:,:,-1]+torch.trapezoid(cb*torch.sin(arg)-si,dx=self.ds,dim=-1)
            adv=torch.trapezoid(cb*torch.cos(arg)*self.bump,dx=self.ds,dim=-1)
            lam=lam-err/torch.minimum(adv,-torch.ones_like(adv)*.06)
        arg=ph+lam[...,None]*self.bump
        tx,ty=cb*torch.cos(arg),cb*torch.sin(arg)
        t=torch.stack((tx,ty,sb),dim=-1)
        cx=xs+integral(tx-co);cy=ys+integral(ty-si);cz=integral(sb)
        cp=torch.einsum("tk,kcm,vm->tcv",self.ct,center,self.bv)*self.origin_gate[:,None,:]
        pos=torch.stack((self.cv*cx+cp[:,0,:,None],self.cv*cy,
                         self.z[...,None]+self.cv*cz+cp[:,1,:,None]),dim=-1)
        return pos,t,cy[:,:,-1]

    def data(self,angular,center):
        p,t,closure=self.curves(angular,center)
        v=self.gradients(p,1,self.dv)
        vs=self.gradients(t,1,self.dv)
        ss=self.gradients(t,2,self.ds)/torch.clamp(self.cv[...,None],min=.025)
        vv=self.gradients(v,1,self.dv)
        cross=torch.linalg.cross(t,v,dim=-1)
        area=torch.linalg.vector_norm(cross,dim=-1)
        n=cross/torch.clamp(area[...,None],min=1e-8)
        dot=lambda u,v:torch.sum(u*v,dim=-1)
        shear=dot(t,v); vertical=dot(v,v)
        second=[dot(n,f) for f in (ss,vs,vv)]
        return p,t,closure,area,n,shear,vertical,second

    def sample_pairs(self,p):
        # Reflection partners belong to the actual quarter-sphere map.
        pts=p.detach().numpy()
        selected=[]
        for k,pose in enumerate(pts):
            stride=2 if len(pts)<7 else 3
            idx=(np.arange(pose.shape[0]*pose.shape[1]).reshape(pose.shape[:2])
                 [1:-2:stride,1:-1:stride]).ravel()
            d=pose.reshape(-1,3)[idx]
            parts=[np.array([1,y,z]) for y,z in ((1,1),(-1,1),(1,-1),(-1,-1))]
            all_points=np.vstack([d*sign for sign in parts])
            pairs=cKDTree(all_points).query_pairs(.424,output_type="ndarray")
            a,b=pairs.T
            good=(a<len(d))&(np.sum((all_points[a]-all_points[b])**2,axis=1)>5e-7)
            a,b=a[good],b[good]
            selected.append((torch.tensor(idx[a]),torch.tensor(idx[b%len(d)]),
                            array(np.asarray(parts)[b//len(d)])))
        self.close_pairs=selected

    def loss(self,angular,center,phase,renew=False):
        data=self.data(angular,center)
        p,t,closure,area,n,shear,vert,second=data
        # The pole tip is a true circular chart. Leave the last two uniform
        # latitude samples out of second differences, and check their near tips separately.
        valid=self.cell.clone();valid[-2:]=0
        mean=lambda x:torch.mean(x*valid)
        h=torch.stack((shear,vert),dim=-1)
        common=torch.mean(h,dim=0,keepdim=True)
        diff=(h-common)/torch.clamp(torch.abs(common),min=1.0)
        energy=mean(diff[...,0]**2+diff[...,1]**2)
        energy+=.06*torch.mean(torch.topk((torch.sum(diff**2,dim=-1)*valid).ravel(),
                                           max(5,diff.numel()//95)).values)
        energy+=4*mean(torch.relu(.40-area)**2)
        f0,f1,f2=second
        for angle in np.arange(8)*PI/8:
            u,w=math.cos(angle),math.sin(angle)
            speed=torch.clamp(u*u+2*u*w*shear+w*w*vert,min=.10)
            rate=torch.abs(u*u*f0+2*u*w*f1+w*w*f2)/speed
            violation=torch.relu(.201*rate-.91)
            energy+=phase*.20*mean(violation**2)
        if renew or self.close_pairs is None:self.sample_pairs(p)
        real=torch.zeros((),dtype=p.dtype)
        for k,(i,j,sign) in enumerate(self.close_pairs):
            q=p[k].reshape(-1,3); nn=n[k].reshape(-1,3)
            delta=q[j]*sign-q[i]
            dist=torch.sum(delta*delta,dim=-1)
            maxdot=torch.maximum(torch.abs(torch.sum(nn[i]*delta,dim=-1)),
                                 torch.abs(torch.sum(nn[j]*sign*delta,dim=-1)))
            roll=torch.relu((.402*maxdot-dist)/torch.clamp(dist,min=.003))
            real+=torch.mean(roll**2)+.05*torch.mean(torch.topk(roll**2,
                                                        max(1,roll.numel()//25)).values)
        energy+=phase*.12*real/len(self.t)
        # Restrict the initial diameter by a sufficient enclosing-ball price.
        p0=torch.linalg.vector_norm(p[0],dim=-1)
        energy+=20*mean(torch.relu(p0-1.0005)**2)
        energy+=150*torch.mean(closure**2)
        energy+=.0002*(angular.square().mean()+center.square().mean())
        return energy

    @torch.no_grad()
    def audit(self,angular,center):
        p,t,closure,area,n,g,h,B=self.data(angular,center)
        a,b,c=[x.numpy()[:,:-2] for x in B];sh=g.numpy()[:,:-2];vv=h.numpy()[:,:-2]
        def matrix(xx,xy,yy):
            return np.stack((np.stack((xx,xy),axis=-1),np.stack((xy,yy),axis=-1)),axis=-2)
        G=matrix(1+0*sh,sh,vv); II=matrix(a,b,c)
        tr=[int(np.argmin(abs(self.t-q))) for q in np.linspace(0,1,5)]
        common=G[tr].mean(axis=0)
        C=np.linalg.inv(np.linalg.cholesky(common));I=np.linalg.inv(np.linalg.cholesky(G))
        rel=np.max(abs(np.linalg.eigvalsh(C@G@np.swapaxes(C,-1,-2))-1),axis=-1)
        wall=.201*np.max(abs(np.linalg.eigvalsh(I@II@np.swapaxes(I,-1,-2))),axis=-1)
        self.sample_pairs(p)
        rec=[]
        for k,(i,j,sign) in enumerate(self.close_pairs):
            q=p[k].reshape(-1,3); nn=n[k].reshape(-1,3)
            dx=q[j]*sign-q[i]; dd=torch.sum(dx*dx,dim=-1)
            tn=torch.maximum(torch.abs(torch.sum(dx*nn[i],dim=-1)),
                             torch.abs(torch.sum(dx*nn[j]*sign,dim=-1)))
            sphere=torch.min(dd/torch.clamp(2*tn,min=1e-15)).item()
            iw=np.unravel_index(np.argmax(wall[k]),wall[k].shape)
            rec.append(dict(t=float(self.t[k]),peak=float(np.max(rel[k])),
                            max_focus_ratio=float(wall[k][iw]),
                            focus_latitude=float(self.v[iw[0]]),focus_angle=float(self.s[iw[1]]),
                            sampled_rolling_radius=float(min(.201/wall[k][iw],sphere)),
                            min_normal_area=float(area[k,:-2].min()),closure=float(abs(closure[k]).max()),
                            outer_radius=float(torch.linalg.vector_norm(q,dim=-1).max())))
        return rec


def main(args):
    train=Model(args.angular,args.latitude,np.linspace(0,1,5),args.v_controls,args.s_controls)
    torch.manual_seed(args.seed)
    angular=torch.nn.Parameter(.001*torch.randn(3,2,train.m,train.n))
    center=torch.nn.Parameter(torch.zeros(3,2,train.m))
    initial=train.audit(angular,center)
    print("INITIAL",json.dumps(initial),flush=True)
    opt=torch.optim.Adam([angular,center],lr=args.rate)
    history=[]
    for it in range(args.iterations):
        if it==args.iterations//2:
            opt.param_groups[0]["lr"]*=.48
        if it==3*args.iterations//4:
            opt.param_groups[0]["lr"]*=.55
        phase=.32+min(1,it/(args.iterations*.7))
        opt.zero_grad()
        energy=train.loss(angular,center,phase,renew=(it%12==0))
        energy.backward()
        torch.nn.utils.clip_grad_norm_([angular,center],3.0)
        opt.step()
        if it%15==0 or it+1==args.iterations:
            history.append([it,float(energy.detach())])
            print("ITER",it,float(energy.detach()),flush=True)
    fit=train.audit(angular,center)
    check=Model(2*args.angular-1,2*args.latitude-1,np.linspace(0,1,9),
                args.v_controls,args.s_controls)
    report=check.audit(angular,center)
    print("UNIT_TANGENT_AUDIT",json.dumps(report),flush=True)
    np.savez_compressed("tangent-return.npz",angular=angular.detach().numpy(),
                        center=center.detach().numpy(),settings=np.array([train.m,train.n]))
    sha=hashlib.sha256(open("tangent-return.npz","rb").read()).hexdigest()
    open("tangent-return-summary.json","w").write(json.dumps(dict(options=vars(args),
        initial=initial,training=fit,independent=report,history=history,sha256=sha,
        note="Five time stations and independent nine-time doubled grid; no interval or nonintersection certificate."),indent=2))


if __name__=="__main__":
    par=argparse.ArgumentParser(description=__doc__)
    par.add_argument("--angular",type=int,default=65)
    par.add_argument("--latitude",type=int,default=33)
    par.add_argument("--v-controls",type=int,default=8)
    par.add_argument("--s-controls",type=int,default=9)
    par.add_argument("--iterations",type=int,default=100)
    par.add_argument("--rate",type=float,default=.012)
    par.add_argument("--seed",type=int,default=473)
    main(par.parse_args())
