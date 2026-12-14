"""Fit the complete spindle free disk to one congruent marked cap across all poses.

The five-pose fit uses free initial and intermediate material data. Verification here
is a doubled-grid diagnostic; the input does not provide a tube or metric certificate.
"""
import argparse
import math
import numpy as np
import torch
from numpy.polynomial.legendre import leggauss
from scipy.ndimage import gaussian_filter
import r940_solve_the_two_remaining_spindle_metric_entries_with_nonplanar_unit_tangents as fit
from r940_close_every_spindle_latitude_with_its_original_material_arclength import clocks, smooth

PI=np.pi
START=1.030
FLAT=1.365
LOGSPAN=4.0
COMMON_RADIUS=.178
SHARED_SHAPE=.82


def closed_height(a,v):
    nodes,weights=leggauss(40)
    result=np.zeros(np.broadcast_shapes(a.shape,v.shape))
    for left,right in ((0,START),(START,FLAT)):
        length=np.clip(v-left,0,right-left)
        u=left+length[...,None]*(nodes+1)/2
        zprime=np.sqrt(np.maximum(0,1-a[...,None]**2*np.sin(u)**2))
        result+=length*((zprime*(1-smooth((u-START)/(FLAT-START))))@weights)/2
    return result


class PolarDisk(fit.Model):
    def __init__(self,ns,nv,t,m,n,offset=0):
        super().__init__(ns,nv,t,m,n,offset)
        s,v=self.s,self.v
        a=(1-.34*self.t)[:,None]
        cv=np.cos(v)
        # Shape variation in the flat physical part occurs gradually on logarithmic
        # radius; for each fixed input an actual open neighborhood of the pole is round.
        outer=np.cos(START)
        toward=smooth((outer-cv)/(outer-COMMON_RADIUS))
        shared=SHARED_SHAPE+(1-SHARED_SHAPE)*smooth(
            np.log(COMMON_RADIUS/np.maximum(cv,1e-16))/LOGSPAN)
        b=(1-toward[None,:])*a+toward[None,:]*shared[None,:]
        vr=np.minimum(v,1.025)
        phase,_,_,_,_=clocks(b,vr[None,:],s)
        inv=PI/2+s+(1/b[...,None]-1)*np.sin(s)
        residual=phase-inv
        # Smooth only along the angle on the polar flat. Mixing radial values across
        # the circle threshold would change the material derivative at the pole.
        full=np.concatenate((residual,-residual[:,:,-2:0:-1]),axis=2)
        angular=gaussian_filter(full,(0,0,.04/self.ds),
                               mode=("nearest","nearest","wrap"),truncate=3)
        both=gaussian_filter(angular,(0,.032/self.dv,0),
                            mode=("nearest","reflect","wrap"),truncate=3)
        transition=smooth((v-1.12)/.14)[None,:,None]
        phi=inv+(both*(1-transition)+angular*transition)[:,:,:ns]
        sv=np.arccos(np.clip((-.157+.29*np.sin(vr))/np.cos(vr),-1,1))
        edge=smooth((s[None,:]-sv[:,None]-.001)/.035)
        freer=smooth((v-1.027)/.15)
        blend=1-(1-edge)*(1-freer[:,None])
        circular=PI/2+s[None,None,:]/b[...,None]
        phi=circular*(1-blend)+phi*blend
        zeros=(abs(b-1)<1e-12)
        phi=np.where(zeros[...,None],PI/2+s,phi)
        self.base=fit.array(phi)
        self.circular=fit.array(circular)
        self.b=fit.array(b)
        self.z=fit.array(closed_height(a,v[None,:]))
        # Put the complete last latitude collars and their two-jets outside
        # the support of both nonplanar directions and of the origin controls.
        lock=1-smooth((v-1.19)/(.11))
        self.gate*=fit.array(lock[:,None])
        self.origin_gate=fit.array((freer*lock)[None,:])
        self.pair_shape=np.broadcast_to(b,phi.shape[:2])
        self.cap_mask=(cv<min(COMMON_RADIUS,np.cos(FLAT)))&(v<PI/2-.00001)

    def loss(self,angular,center,phase,renew=False):
        p,t,closure,area,n,shear,vert,B=self.data(angular,center)
        # The first normalized metric entry is 1. In the orthonormal frame
        # obtained from T and (Y_v-shear*T)/height, the controls price each
        # transverse speed against the same freely fitted comparison over time.
        valid=self.cell.clone()
        valid[-2:]=0
        H=torch.clamp(area,min=.06)
        targetH=H.log().mean(axis=0).exp()
        targetM=shear.mean(axis=0)
        sh=(shear-targetM)/targetH
        scale=H.log()-targetH.log()
        error=sh.square()+scale.square()
        def cost(field,risk):
            weighted=(field*valid).ravel()
            return weighted.mean()+risk*torch.topk(weighted,max(4,weighted.numel()//80)).values.mean()
        energy=cost(error,.24)
        u,g,w=B
        v=(g-shear*u)/H
        z=(w-2*shear*g+shear.square()*u)/H.square()
        principal=.5*abs(u+z)+torch.sqrt(.25*(u-z).square()+v.square()+1e-12)
        energy+=phase*.38*cost(torch.relu(.201*principal-.93).square(),.24)
        energy+=2*cost(torch.relu(.38-area).square(),.20)
        if renew or self.close_pairs is None:
            self.sample_pairs(p)
        remote=0
        for j,(ind,other,sign) in enumerate(self.close_pairs):
            Y=p[j].reshape(-1,3)
            NN=n[j].reshape(-1,3)
            d=Y[other]*sign-Y[ind]
            ds=d.square().sum(-1)
            dot=torch.maximum(abs((NN[ind]*d).sum(-1)),abs((NN[other]*sign*d).sum(-1)))
            violation=torch.relu((.402*dot-ds)/torch.clamp(ds,min=.003)).square()
            remote+=violation.mean()+.15*torch.topk(violation,max(1,violation.numel()//60)).values.mean()
        energy+=phase*.18*remote/len(self.t)
        energy+=18*cost(torch.relu(torch.linalg.vector_norm(p[0],dim=-1)-1.0008).square(),.20)
        energy+=120*closure.square().mean()
        energy+=.00008*(angular.square().mean()+center.square().mean())
        return energy

    @torch.no_grad()
    def audit(self,angular,center):
        report=super().audit(angular,center)
        p,t,closure,area,n,shear,vertical,second=self.data(angular,center)
        ax=p.numpy();unit=t.numpy()
        horizontal_support=ax[...,0]*unit[...,1]-ax[...,1]*unit[...,0]
        mask=(self.v>=FLAT)&(self.v<PI/2-1e-8)
        hdata=area.numpy()[:,mask]
        gdata=horizontal_support[:,mask]/np.cos(self.v[mask])[None,:,None]
        for j,row in enumerate(report):
            row["least_flat_normal_area"]=float(np.min(hdata[j]))
            row["least_flat_support_over_radius"]=float(np.min(gdata[j]))
            row["polar_round_radius"]=float(COMMON_RADIUS*np.exp(-LOGSPAN))
            cp=ax[j,self.cap_mask]-ax[0,self.cap_mask]
            row["shared_cap_position_error_mod_translation"]=float(np.max(abs(cp-cp[0,0])))
        return report


if __name__=="__main__":
    fit.Model=PolarDisk
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--angular",type=int,default=77)
    parser.add_argument("--latitude",type=int,default=47)
    parser.add_argument("--v-controls",type=int,default=9)
    parser.add_argument("--s-controls",type=int,default=11)
    parser.add_argument("--iterations",type=int,default=108)
    parser.add_argument("--rate",type=float,default=.005)
    parser.add_argument("--seed",type=int,default=474)
    parser.add_argument("--flat-start",type=float,default=1.365)
    parser.add_argument("--log-span",type=float,default=4.0)
    parser.add_argument("--shared-radius",type=float,default=.178)
    parser.add_argument("--shared-shape",type=float,default=.82)
    args=parser.parse_args()
    COMMON_RADIUS=args.shared_radius
    SHARED_SHAPE=args.shared_shape
    FLAT=args.flat_start
    LOGSPAN=args.log_span
    fit.main(args)
