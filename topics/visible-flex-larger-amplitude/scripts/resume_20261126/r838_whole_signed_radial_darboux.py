#!/usr/bin/env python3
"""Two independently originated full-length physical transfers out of one common moving middle, plus angular periods."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial.transform import Rotation
from r838_moving_clock_and_material_axis import B,T,S,EZ,marks,paths,axis_window,time_mix,unit,period_delta,length
from r808_balanced_two_caps_and_whole_graph import material
from r838_actual_prebent_cap_cauchy_collars import cov
import r813_signed_band_metric_and_material_frames as geo
from r813_signed_gauss_weingarten_transfer import exp,mv,hat,periodic_derivative
from r742_tilted_disk_two_jets import J

def unique(x,tol):
    a=np.sort(x);return a[np.r_[True,np.diff(a)>tol]]
def smooth(x):return material.smooth(x)

class Grid:
    def __init__(self,o,ns,nw,na,nv):
        self.o=o;self.P=4*material.quarter(o);self.na=na;self.nv=nv
        s0=marks(o);nodes=[np.linspace(0.,self.P,ns+1),geo.cap_clock_rays(o,True)]
        for j,s in enumerate(s0):
            nodes.extend((np.linspace(s-.026,s+.026,na),np.array([v[0] for v in paths(o)[j]])))
        self.s=unique(np.concatenate(nodes),2e-11)[:-1];self.ds=np.diff(np.r_[self.s,self.P])
        radial=np.r_[np.linspace(0,B,nw+1),B+np.linspace(0,material.L0,nw+1),
            geo.R+np.linspace(0,T-material.L0,6),geo.R-.08*material.E*np.linspace(0,1,nv+1),
            S-np.array([.0005,.0003,.0001]),abs(geo.radial_breaks())]
        self.w=unique(np.r_[-radial,radial],2e-13);self.mid=int(np.argmin(abs(self.w)))
        self.S,self.W=np.meshgrid(self.s,self.w,indexing='ij')
        self.F=geo.full_jets(self.S,self.W,o,True);self.a,self.b,self.c,self.U=geo.frame(self.F);self.I=geo.second(self.F);self.initII=self.I
        self.K=self.I[...,0]*self.I[...,2]-self.I[...,1]**2;self.cov0=cov(self.F)[...,0]
        self.aux=np.abs(self.W)>=geo.R-1e-13;self.strict_lip=np.abs(self.W)>=geo.R+1e-13
        self.x,self.j=material.section(J(self.s,s=1.),o)[0]
        self.active=smooth((1.37-abs(self.x.v))/.20)
        self.focus=[axis_window(self.s,s,self.P) for s in s0]
        self.g0=geo.full_jets(self.s,np.zeros_like(self.s),o,True)
    def prepare(self,g,clocks):
        G=geo.full_jets(self.S,self.W,self.o,True,g);baseII=self.I.copy()
        n=len(self.s);center=G[:,self.mid,0].copy();Rg=geo.frame(G[:,self.mid])[3]@self.U[:,self.mid].swapaxes(-1,-2)
        # Correct all cap/lip data using the actual material frame of the prescribed flat metric.
        Hg=cov(G)[...,0];IIg=geo.ortho(Hg,self.a,self.b,self.c);mix=time_mix(g.phase)
        for i,(clk,fall) in enumerate(zip(clocks,self.focus)):
            weight=mix*fall;ids=np.flatnonzero(weight>0)
            if not len(ids):continue
            # The exact central developing coordinate is arclength in (X0(x),z), affine chi=y+h0(x).
            s0=clk.s;w=material.rule(self.o);ds=period_delta(self.s[ids]-s0,self.P)
            q=s0+ds[:,None]*(1+w[0])/2
            F=geo.full_jets(q,np.zeros_like(q),self.o,True)
            X=ds*(np.hypot(F[...,1,0],F[...,1,2])@w[1])/2
            f0=geo.full_jets(np.array([s0]),np.array([0.]),self.o,True)[0]
            chi=self.g0[ids,0,1]-f0[0,1]
            bdir=clk.b*np.sign(f0[1,0]); # angular tangent has the actual original longitudinal sign
            if np.dot(bdir,f0[1])<0:bdir=-bdir
            proposal=clk.curve(chi)+X[:,None]*bdir
            ang,k=clk.angles(chi);t=np.cos(ang)[:,None]*clk.D-(np.sign(chi)*clk.h*np.sin(ang))[:,None]*EZ
            frame=np.stack((np.broadcast_to(bdir,t.shape),t,np.cross(bdir,t)),axis=-1)
            # Convert the developed basis to the true slightly sheared (s,w) material frame.
            sy=self.g0[ids,1,1];sx=np.hypot(self.g0[ids,1,0],self.g0[ids,1,2])
            E=unit(sx[:,None]*bdir+sy[:,None]*t);N=unit(np.cross(E,t));target=np.stack((E,np.cross(N,E),N),axis=-1)
            rel=target@self.U[ids,self.mid].swapaxes(-1,-2)@Rg[ids].swapaxes(-1,-2)
            frac=weight[ids,None];Rg[ids]=exp(frac*Rotation.from_matrix(rel).as_rotvec())@Rg[ids]
            center[ids]=(1-frac)*center[ids]+frac*proposal
            # Actual arclength-curvature sign on this oriented radial frame. Transfer the new radial
            # curvature into the covariant rows, preserving the initial Christoffel symbols.
            shift=self.W[ids]+chi[:,None];A,K=clk.angles(shift)
            N=unit(np.cross(np.broadcast_to(bdir,shift.shape+(3,)),np.cos(A)[...,None]*clk.D-
                (np.sign(shift)*clk.h*np.sin(A))[...,None]*EZ))
            curveN=-(np.sign(shift)*np.sin(A))[...,None]*clk.D-(clk.h*np.cos(A))[...,None]*EZ
            nr=K*np.sum(curveN*N,axis=-1);centerband=abs(self.W[ids])<=B
            # On the full-width central product b_ij=normal curvature * dchi_i dchi_j;
            # in the shoulders retain the true source angular K and the unshifted seed off the marked arcs.
            ww=np.maximum(abs(nr),.22);angII=np.where(abs(nr)>.22,self.K[ids]/np.where(abs(nr)>.22,nr,1),self.I[ids,:,0])
            radial_guess=np.stack((angII,0*nr,nr),axis=-1)
            cs=np.broadcast_to(sy[:,None],shift.shape)
            exact=geo.ortho(np.stack((nr*cs*cs,nr*cs,nr),axis=-1),self.a[ids],self.b[ids],self.c[ids])
            proposalII=np.where(centerband[...,None],exact,radial_guess)
            baseII[ids]+=frac[:,None,:]*(proposalII-self.I[ids])
        baseII[self.aux]=IIg[self.aux]
        return G,baseII,center,Rg
    def shoot(self,II,center,Rmid,G):
        delta=II-self.I;l,m,n=np.moveaxis(delta,-1,0);zero=np.zeros_like(l)
        vs=mv(self.U,np.stack((self.a*m,-self.a*l,zero),axis=-1))
        vw=mv(self.U,np.stack((self.b*m+self.c*n,-self.b*l-self.c*m,zero),axis=-1))
        Ri=np.empty_like(self.U);extra=np.empty_like(self.F[...,0,:]);base=self.F[...,0,:];k0=self.mid
        Ri[:,k0]=Rmid;extra[:,k0]=center-base[:,k0]
        for direction in (-1,1):
            k=k0
            while 0<=k+direction<len(self.w):
                j=k+direction;dw=self.w[j]-self.w[k];v=.5*dw*(vw[:,k]+vw[:,j]);half=Ri[:,k]@exp(v/2)
                Ri[:,j]=Ri[:,k]@exp(v);extra[:,j]=extra[:,k]+mv(half-np.eye(3),base[:,j]-base[:,k]);k=j
        fs=mv(Ri,self.F[...,1,:]);fw=mv(Ri,self.F[...,2,:]);normal=mv(Ri,self.U[...,2])
        cs=geo.coordinate(delta,self.a,self.b,self.c)
        sec=np.einsum('...ij,...kj->...ki',Ri,self.F[...,3:,:])+cs[...,None]*normal[...,None,:]
        raw=np.concatenate(((base+extra)[...,None,:],fs[...,None,:],fw[...,None,:],sec),axis=-2)
        Rp=np.broadcast_to(np.eye(3),(len(self.w),3,3)).copy();dp=np.zeros((len(self.w),3))
        for i,ds in enumerate(self.ds):
            j=(i+1)%len(self.s);v=.5*ds*(vs[i]+vs[j]);half=Rp@exp(v/2)
            dp+=mv(half-np.eye(3),base[j]-base[i]);Rp=Rp@exp(v)
        pr=Rp-np.eye(3);pt=dp-mv(pr,base[0])
        angularP=periodic_derivative(self.s,extra,self.P)-(fs-self.F[...,1,:])
        angularR=periodic_derivative(self.s,Ri-np.eye(3),self.P)-Ri@hat(vs)
        return dict(raw=raw,II=II,gauss=II[...,0]*II[...,2]-II[...,1]**2-self.K,period_R=pr,period_p=pt,
            angular_p=angularP,angular_R=angularR,edges=raw[:,[0,-1]]-G[:,[0,-1]],cov=self.cov0+cs)
