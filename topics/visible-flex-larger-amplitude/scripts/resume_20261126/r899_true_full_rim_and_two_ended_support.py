#!/usr/bin/env python3
"""R894: actual complete signed marked-rim tangent and material length support."""
from functools import lru_cache
import numpy as np
from scipy.optimize import brentq
import r899_fixed_initial_geometry_and_cartesian_profiles as ref
from r899_free_disk_frames_and_real_cap_words import Words
from r899_joint_nonparallel_middle_and_full_shoulders import jac,metrics,flat_ref,center

FREQ=4*np.pi/6
HORIZ=np.array([1.,0.,0.])
AXIAL=np.array([0.,1.,0.])
VERT=np.array([0.,0.,1.])
RADIUS=.03*67.1


def unit(v):
    return v/np.maximum(np.linalg.norm(v,axis=-1)[...,None],1e-100)


def path_bounds(length,k,theta0,theta1):
    """Integral of the two ended pointwise upper support for unit tangent fields."""
    mid=np.clip((theta0-theta1+k*length)/(2*k),0.,length)
    def one(a,h):
        rem=np.maximum(a-k*h,0.)
        return (np.sin(a)-np.sin(rem))/k+np.maximum(h-a/k,0.)
    return one(theta0,mid)+one(theta1,length-mid)


class Rim:
    def __init__(self,s,u,sg,phase,n):
        self.s=np.asarray(s);self.sg=sg
        q,qs,qss,j,js,jss,_,_=ref.section_jet(s,0.)
        self.j=j
        self.source=q+ref.profile(ref.ROLL)[0]*j
        c=center(s,np.zeros_like(s)+sg*ref.B,phase,n)
        self.center=c[:,0]
        self.initial_tangent=sg*unit(c[:,2])
        p,v,a=ref.profile_jet(u)
        speed=np.linalg.norm(v,axis=1)
        # True material meridians lie in a fixed plane; their tangential
        # acceleration is projected on the actual initial surface tangent
        # plane, using its complete finite second jet at every station.
        jj=j[:,None,:];q1=qs[:,None,:]+p[None,:,0,None]*js[:,None,:]
        Xu=ref.xyz(v[None,:,0,None]*jj,sg*v[None,:,1])
        Xs=ref.xyz(q1,0.)
        Xuu=ref.xyz(a[None,:,0,None]*jj,sg*a[None,:,1])
        n0=unit(np.cross(Xs,Xu));vhat=unit(Xu);side=unit(np.cross(n0,vhat))
        kg=np.abs(np.einsum('sui,sui->su',Xuu,side))/speed[None,:]**2
        self.kg=np.max(kg,axis=1)
        self.length=float(np.trapezoid(speed,u))
        self.k=np.sqrt((1/RADIUS)**2+self.kg**2)
        self.sectors=np.searchsorted([ref.LONG,ref.LONG+ref.dimensions()[2],2*ref.LONG+ref.dimensions()[2]],s,side='right')

    def measure(self,sf,report=False):
        sg=self.sg
        cap=sf.capjet(self.source[:,0],self.source[:,1],sg)
        pos=cap[:,0];t0=self.initial_tangent;t1=unit(jac(cap,self.j))
        chord=pos-self.center
        length=np.linalg.norm(chord,axis=1)
        static=np.broadcast_to(np.eye(3)[None,:,:],(len(chord),3,3))
        dynamic=np.stack((unit(chord),t0,t1,unit(t0+t1),unit(t0-t1),
                          unit(np.cross(t0,t1)),unit(np.cross(cap[:,1],cap[:,2]))),axis=1)
        direc=np.concatenate((static,dynamic),axis=1)
        direc=np.concatenate((direc,-direc),axis=1)
        valid=np.linalg.norm(direc,axis=-1)>.5
        c0=np.clip(np.einsum('svi,si->sv',direc,t0),-1.,1.)
        c1=np.clip(np.einsum('svi,si->sv',direc,t1),-1.,1.)
        bounds=path_bounds(self.length,self.k[:,None],np.arccos(c0),np.arccos(c1))
        difference=np.einsum('svi,si->sv',direc,chord)-bounds
        difference=np.where(valid,difference,-2*self.length)
        turn=np.arccos(np.clip(np.einsum('si,si->s',t0,t1),-1.,1.))-self.k*self.length
        basic=length-self.length
        if not report:
            return basic,difference,turn
        def one(mask):
            idx=np.flatnonzero(mask)
            if not len(idx):raise ValueError('real material sector has no stations')
            a=idx[np.argmax(basic[idx])]
            i,j=np.unravel_index(np.argmax(difference[idx]),difference[idx].shape);b=idx[i]
            c=idx[np.argmax(turn[idx])]
            return dict(count=len(idx),chord_excess=float(basic[a]),chord_site=float(self.s[a]),
                        support_excess=float(difference[b,j]),support_site=float(self.s[b]),
                        support_axis=int(j),axis_vector=direc[b,j],
                        turn_excess=float(turn[c]),turn_site=float(self.s[c]))
        ans=one(np.ones(len(self.s),dtype=bool))
        ans.update(material_length=self.length,geodesic_curvature_mesh_bound=float(max(self.kg)),
                   target_radius=RADIUS,axes_per_station=direc.shape[1],
                   marked_sectors={name:one(self.sectors==i) for i,name in enumerate(('top','right','bottom','left'))})
        return ans
