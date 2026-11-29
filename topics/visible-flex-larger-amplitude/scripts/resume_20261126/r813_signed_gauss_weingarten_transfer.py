#!/usr/bin/env python3
"""Full signed-band Gauss--Weingarten transfers, real cap placements, and two Euclidean periods."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial.transform import Rotation
from r808_balanced_two_caps_and_whole_graph import material
import r813_signed_band_metric_and_material_frames as geo

def mv(A,x):return np.einsum('...ij,...j->...i',A,x)
def exp(z):return Rotation.from_rotvec(z.reshape(-1,3)).as_matrix().reshape(z.shape[:-1]+(3,3))
def hat(v):
    x,y,z=np.moveaxis(v,-1,0);o=np.zeros_like(x)
    return np.stack((o,-z,y,z,o,-x,-y,x,o),axis=-1).reshape(v.shape[:-1]+(3,3))

def linear_table(x,known,periodic=False,period=None):
    if periodic:
        k=np.searchsorted(known,x,side='right')-1;lo=known[k%len(known)];hi=known[(k+1)%len(known)]
        lo=np.where(k<0,lo-period,lo);hi=np.where(k+1>=len(known),hi+period,hi)
        return k%len(known),(k+1)%len(known),(x-lo)/(hi-lo)
    k=np.clip(np.searchsorted(known,x,side='right')-1,0,len(known)-2)
    return k,k+1,np.clip((x-known[k])/(known[k+1]-known[k]),0,1)

def periodic_derivative(x,f,P):
    full=np.r_[x,P];rows=np.concatenate((f,f[:1]),axis=0)
    return CubicSpline(full,rows,axis=0,bc_type='periodic')(x,1)

class Transfer:
    def __init__(self,band,nt,nw):
        self.band=band;self.o=band.o;self.pre=band.pre
        sn,wn,_=geo.axes(self.o,nt,nw);sn=np.sort(np.r_[sn,geo.cap_clock_rays(self.o,self.pre)]);sn=sn[np.r_[True,np.diff(sn)>2e-9]]
        self.s=sn[:-1];self.P=sn[-1];self.w=np.unique(np.r_[wn,geo.radial_breaks()])
        self.S,self.W=np.meshgrid(self.s,self.w,indexing='ij');self.ds=np.diff(sn);self.dw=np.diff(self.w)
        self.F=geo.full_jets(self.S,self.W,self.o,self.pre);self.a,self.b,self.c,self.U=geo.frame(self.F)
        self.initII=geo.second(self.F);self.K=self.initII[...,0]*self.initII[...,2]-self.initII[...,1]**2
        self.si=linear_table(self.s,band.x,True,self.P);self.wi=linear_table(self.w,band.y)
    def interpolate(self,delta):
        i,j,t=self.si;p,q,v=self.wi
        a=delta[i]*(1-t[:,None,None])+delta[j]*t[:,None,None]
        return a[:,p]*(1-v[None,:,None])+a[:,q]*v[None,:,None]
    def prepare(self,g):
        return geo.full_jets(self.S,self.W,self.o,self.pre,g)
    def evaluate(self,y,guidefield):
        b=self.band;delta=self.interpolate(geo.curv_from_stress(y.reshape(b.sig0.shape)/b.sd[...,None]));II=self.initII+delta
        l,m,n=np.moveaxis(delta,-1,0);z=np.zeros_like(l)
        vs=mv(self.U,np.stack((self.a*m,-self.a*l,z),axis=-1))
        vw=mv(self.U,np.stack((self.b*m+self.c*n,-self.b*l-self.c*m,z),axis=-1))
        R0=geo.frame(guidefield[:,0])[3]@self.U[:,0].swapaxes(-1,-2)
        if not np.any(delta) and np.max(abs(guidefield[:,0]-self.F[:,0]))<1e-12:R0=np.broadcast_to(np.eye(3),R0.shape)
        Ri=np.empty(self.S.shape+(3,3));Ri[:,0]=R0
        extra=np.empty(self.S.shape+(3,));extra[:,0]=guidefield[:,0,0]-self.F[:,0,0]
        base=self.F[...,0,:]
        for k,step in enumerate(self.dw):
            v=(vw[:,k]+vw[:,k+1])*(.5*step);half=Ri[:,k]@exp(v/2);Ri[:,k+1]=Ri[:,k]@exp(v)
            extra[:,k+1]=extra[:,k]+mv(half-np.eye(3),base[:,k+1]-base[:,k])
        pos=base+extra;Fs=mv(Ri,self.F[...,1,:]);Fw=mv(Ri,self.F[...,2,:])
        normal=mv(Ri,self.U[...,2]);cs=geo.coordinate(delta,self.a,self.b,self.c)
        sec=np.einsum('...ij,...kj->...ki',Ri,self.F[...,3:,:])+cs[...,None]*normal[...,None,:]
        Rp=np.broadcast_to(np.eye(3),(len(self.w),3,3)).copy();dp=np.zeros((len(self.w),3))
        for i,step in enumerate(self.ds):
            j=(i+1)%len(self.s);v=(vs[i]+vs[j])*(.5*step);mid=Rp@exp(v/2)
            dp+=mv(mid-np.eye(3),base[j]-base[i]);Rp=Rp@exp(v)
        perR=Rp-np.eye(3);perd=dp-mv(perR,base[0])
        dpos=periodic_derivative(self.s,extra,self.P)-(Fs-self.F[...,1,:])
        dframe=periodic_derivative(self.s,Ri-np.eye(3),self.P)-Ri@hat(vs)
        alljet=np.concatenate((pos[...,None,:],Fs[...,None,:],Fw[...,None,:],sec),axis=-2)
        edges=alljet[:,[0,-1]]-guidefield[:,[0,-1]]
        det=II[...,0]*II[...,2]-II[...,1]**2
        return {'jet':alljet,'II':II,'gauss':det-self.K,'cap_gap':edges,'period_rotation':perR,'period_translation':perd,
                'angular_position':dpos,'angular_frame':dframe}

def summary(t,z):
    e=z['cap_gap'];out={'max_absolute_gauss':float(np.max(abs(z['gauss']))),
        'max_spatial_angular_position':float(np.max(np.linalg.norm(z['angular_position'],axis=-1))),
        'max_spatial_angular_frame':float(np.max(np.linalg.norm(z['angular_frame'],axis=(-1,-2)))),
        'true_positive_gauss_sites':int(np.sum(t.K>0)),'true_negative_gauss_sites':int(np.sum(t.K<0))}
    periods=[]
    for side,use in (('lower',t.w<=-material.B),('upper',t.w>=material.B)):
        p=np.linalg.norm(z['period_translation'][use],axis=1);r=np.linalg.norm(z['period_rotation'][use],axis=(1,2))
        out[side+'_period_rotation']=float(np.max(r));out[side+'_period_translation']=float(np.max(p))
        periods.append(np.column_stack((t.w[use],r,p)))
    for i,side in enumerate(('lower','upper')):
        out[side+'_position']=float(np.max(np.linalg.norm(e[:,i,0],axis=-1)))
        out[side+'_frame']=float(np.max(np.linalg.norm(e[:,i,1:3],axis=-1)))
        out[side+'_second_jet']=float(np.max(np.linalg.norm(e[:,i,3:],axis=-1)))
        out[side+'_transverse_second']=float(np.max(np.linalg.norm(e[:,i,5],axis=-1)))
    return out,periods
