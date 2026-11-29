#!/usr/bin/env python3
"""Make genuine smooth, zero-two-jet Cartesian normal-correction fields on one frozen bridge."""
from pathlib import Path
import numpy as np

KEYS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


class Atoms:
    def __init__(self,proj,stage,x,work,spans=36,n=512):
        if stage.frozen is None or n%2 or n//2<stage.space[1]+16:
            raise ValueError("A sufficiently resolved actual frozen bridge is required")
        self.spans,self.L=spans,proj.D[3]
        knots=np.r_[[0.]*5,np.linspace(0,1,spans+1),[1.]*5]
        full=np.array([knots[i+1:i+6].mean() for i in range(len(knots)-6)])
        t=full[3:-3];u=np.arange(n//2+1)*2*np.pi/(3*n)
        target=proj.design.target_frozen(stage.ports,proj.D,t,*stage.frozen)
        parts=[];self.proposal_sizes=[]
        parity=np.array([1.,-1.,1.]);freq=np.arange(n//2+1)
        floor=stage.space[1]
        # A smooth high-pass and several true physical angular bands.
        rise=1-np.exp(-(np.maximum(freq-floor,0)/7.)**2)
        filters=np.stack((rise*np.exp(-(freq/52.)**4),rise*np.exp(-(freq/114.)**4),
                          rise*np.exp(-(freq/175.)**4),rise*np.exp(-(freq/175.)**4)),axis=0)
        dot=lambda a,b:np.einsum("...k,...k->...",a,b)
        caches=[];seen=set();port=stage.ports;family=getattr(port,"family",None)
        for obj in (port,getattr(port,"raw",None),family,getattr(family,"goal",None)):
            for name in ("_full_lift","_full_left","left_fields","tables","native_tables"):
                d=getattr(obj,name,None)
                if isinstance(d,dict) and id(d) not in seen:seen.add(id(d));caches.append(d)
        for start in range(0,len(t),4):
            keys=[set(d) for d in caches]
            native=proj.design.Field(port,proj.D,t[start:start+4],u,*stage.space)
            V,U,A,B,C=[v.reshape(*native.shape,3) for v in native.jets(x,KEYS[1:])]
            g=target[start:start+4];e,w=g[:,0,None],g[:,1,None];r=np.sqrt(e*w)
            N=np.cross(V,U);area=np.linalg.norm(N,axis=-1)
            if area.min()<1e-7:raise ArithmeticError("Singular actual initial frame")
            normal=N/area[...,None]
            res=np.empty((*area.shape,2,2));second=np.empty_like(res)
            res[...,0,0]=dot(V,V)/e-1;res[...,1,1]=dot(U,U)/w-1
            res[...,0,1]=res[...,1,0]=dot(V,U)/r
            second[...,0,0]=dot(normal,A)/e;second[...,1,1]=dot(normal,C)/w
            second[...,0,1]=second[...,1,0]=dot(normal,B)/r
            ls=np.sum(res*second,axis=(-2,-1))/(2*(np.sum(second*second,axis=(-2,-1))+.16))
            eig,vec=np.linalg.eigh(res)
            def principal(branch):
                q=vec[...,branch]
                b=np.einsum("...i,...ij,...j->...",q,second,q)
                return eig[...,branch]*b/(2*(b*b+.64))
            scalars=np.stack((ls,ls,principal(0),principal(1)),axis=1)
            field=(.002*np.tanh(scalars/.002))[...,None]*normal[:,None,:,:]
            field[:,:,0,1]=0.;field[:,:,-1,1]=0.
            fullfield=np.concatenate((field,field[:,:,-2:0:-1,:]*parity[None,None,None,:]),axis=2)
            coeff=np.fft.rfft(fullfield,axis=2)/n
            coeff[:,:,1:-1,:]*=2
            real=coeff.real.copy();real[:,:,:,1]=-coeff.imag[:,:,:,1]
            parts.append(real*filters[None,:,:,None])
            for d,old in zip(caches,keys):
                for key in tuple(d):
                    if key not in old:del d[key]
        cubes=np.concatenate(parts)
        self.modes=[(axis,3*int(k)) for k in freq[freq>floor] for axis in range(3)]
        self.coeff=np.stack([cubes[:,:,k//3,axis] for axis,k in self.modes],axis=2)
        self.source=proj.arc.hashfile(Path(__file__))
        packet=proj.design.save_field(work,"normal-bank",x_source=x,exact_binary_radial_fourier=self.coeff,
            cylindrical_modes=self.modes,radial_spans=spans,greville=t,angular_count=n,physical=proj.D,
            donor=port.payload_sha,target_sha=proj.metric_id(port,*stage.frozen,"frozen"),
            source_space=stage.space,source_sha=self.source)
        self.archive=packet["sha"]
        self.amplitudes=np.max(abs(self.coeff),axis=(0,2)).tolist()

    def tables(self,model,base):
        # Each jet differentiates the same stored spline/Fourier vector
        # field, including the rotating Cartesian frame in angular().
        R=[base.radial(model.t,self.spans,a)/self.L**a for a in range(3)]
        A=[base.angular(self.modes,model.u,b) for b in range(3)]
        out=[]
        for a,b in KEYS:
            temp=np.einsum("ir,rpk->ipk",R[a],self.coeff,optimize=True)
            field=np.einsum("ipk,uck->iucp",temp,A[b],optimize=True)
            out.append(field)
        return out
