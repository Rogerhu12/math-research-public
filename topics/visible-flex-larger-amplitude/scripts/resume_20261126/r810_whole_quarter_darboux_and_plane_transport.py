#!/usr/bin/env python3
"""Both full signed R810 annuli, scalar Darboux equation and spatially anchored plane transfer."""
import numpy as np
from numpy.polynomial import Polynomial
from r742_tilted_disk_two_jets import J,gather
from r808_balanced_two_caps_and_whole_graph import material,ref,cast,XR
from r809_prebent_polynomial_waist_cap_guide_and_cauchy_coefficients import angles

OFF=np.array([-.55,-.50,-.45,0.,.45,.50,.55]); MID=3

def dot(a,b):return np.sum(a*b,axis=-1)
def norm(a):return np.linalg.norm(a,axis=-1)
def unit(a):return a/np.maximum(norm(a),1e-12)[...,None]
def matvec(a,b):return np.einsum('...ij,...j->...i',a,b)

def meridians(n):
    e=material.E;l=material.L0;t=material.T
    knots=np.sort(np.r_[np.linspace(0,t,n+1),[0,.25*e,.5*e,e,l-e,l-.5*e,l-.25*e,l,l+.003,t]])
    return knots[np.r_[True,np.diff(knots)>1e-12]]

def atlas(nt,nu,o):
    period=4*material.quarter(o);ds=period/nt;u=meridians(nu)
    s=np.mod(ds*(np.arange(nt)[:,None]+OFF[None,:]),period)
    return np.broadcast_to(s[:,:,None],s.shape+(len(u),)).copy(),np.broadcast_to(u,s.shape+(len(u),)).copy(),ds

def gram_data(ch,s,u,o,prebent):
    shape=s.shape;s=s.ravel();u=u.ravel();js=J(s,s=1.);ju=J(u,a=1.)
    x,y,z=[cast(v,s.shape) for v in ref(ch,js,ju,o)]
    orig=gather((x,y,z),len(s)); f=orig.copy()
    if prebent:
        b,k=angles(XR-x.v,1,0.,0.);c,si=np.cos(b),np.sin(b)
        for j in range(1,6):
            f[:,j,0]=c*orig[:,j,0];f[:,j,1]=orig[:,j,1]-si*orig[:,j,0]
        for j,(i,h) in enumerate(((1,1),(1,2),(2,2)),3):
            d=orig[:,i,0]*orig[:,h,0]*k;f[:,j,0]+=si*d;f[:,j,1]+=c*d
    t=f[:,1:3];sec=f[:,3:];g=t@t.transpose(0,2,1);gi=np.linalg.inv(g);nn=unit(np.cross(t[:,0],t[:,1]));ii=(sec@nn[...,None])[...,0]
    gamma=(sec@t.transpose(0,2,1))@gi; det=np.linalg.det(g);D=ii[:,0]*ii[:,2]-ii[:,1]**2
    gs=np.stack((2*dot(t[:,0],sec[:,0]),dot(t[:,1],sec[:,0])+dot(t[:,0],sec[:,1]),2*dot(t[:,1],sec[:,1])),axis=1)
    gu=np.stack((2*dot(t[:,0],sec[:,1]),dot(t[:,1],sec[:,1])+dot(t[:,0],sec[:,2]),2*dot(t[:,1],sec[:,2])),axis=1)
    return tuple(a.reshape(shape+a.shape[1:]) for a in (g,gi,gamma,gs,gu,det,D))

def primitive_from_cap(f,u):
    inc=.5*(f[...,1:]+f[...,:-1])*np.diff(u)
    return np.concatenate((-np.cumsum(inc[...,::-1],axis=-1)[...,::-1],np.zeros_like(f[...,:1])),axis=-1)

def modes(n,height,ds):
    t=height/material.T;local=OFF/.55;row=[];b=Polynomial([0,1])**3*Polynomial([1,-1])**3*64
    for k in range(n):
        m=k//3;j=k%3;poly=b*Polynomial([-1,2])**m;a=Polynomial([0,1])**j
        q=[a.deriv(h)(local)/(.55*ds)**h for h in range(3)];w=[poly.deriv(h)(t)/material.T**h for h in range(3)]
        row.append(np.stack([q[i][:,None]*w[h][None,:] for i,h in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=-1))
    return np.stack(row,axis=-1)

def frame(a,b):
    t=unit(a);n=unit(np.cross(a,b));return np.stack((t,np.cross(n,t),n),axis=-1)

def periods(F):
    A=frame(F[:,1,:,1],F[:,1,:,2]);B=frame(F[:,5,:,1],F[:,5,:,2]);R=B@A.swapaxes(-1,-2)
    d=F[:,5,:,0]-matvec(R,F[:,1,:,0]);n=F.shape[2];Ro=np.broadcast_to(np.eye(3),(n,3,3)).copy();v=np.zeros((n,3))
    for ri,di in zip(R,d):v=matvec(ri,v)+di;Ro=ri@Ro
    return Ro-np.eye(3),v

def recover(F,metric,local_modes,alpha,u):
    """Independent scalar heights and spatial lift. Finite transfer jets are formal until the PDE closes."""
    g,gi,C,gs,gu,det,D=metric
    nc=unit(np.cross(F[:,MID,0,1],F[:,MID,0,2]));nb=unit(np.cross(F[:,MID,-1,1],F[:,MID,-1,2]));total=nc+nb
    strength=norm(total);v=unit(np.where((strength>1e-10)[:,None],total,nb))
    axis=v[:,None,None,:];cap=F[:,:,-1];t0=F[:,MID,-1,1];ex=unit(t0-dot(t0,v)[:,None]*v);ey=unit(np.cross(v,ex))
    ill=norm(ex)<.5
    if np.any(ill):
        axis0=np.eye(3)[np.argmin(abs(v[ill]),axis=1)];ex[ill]=unit(np.cross(axis0,v[ill]));ey[ill]=np.cross(v[ill],ex[ill])
    wheight=np.einsum('tabjk,tk->tabj',F,v)+np.einsum('abjk,tk->tabj',local_modes,alpha)
    w,ws,wu,wss,wsu,wuu=np.moveaxis(wheight,-1,0);grad=wheight[...,1:3]
    B=wheight[...,3:]-matvec(C,grad);q=1-dot(grad,matvec(gi,grad));resD=(B[...,0]*B[...,2]-B[...,1]**2-D*q)/det
    E=g[...,0,0]-ws*ws;Fmix=g[...,0,1]-ws*wu;G=g[...,1,1]-wu*wu
    # Floors permit finite infeasible trials; the unclipped geometric inequalities remain in the objective.
    floor=1.e-4;r=np.sqrt(np.maximum(E,floor));b=Fmix/r;c2=G-b*b;c=np.sqrt(np.maximum(c2,floor))
    rs=(gs[...,0]-2*ws*wss)/(2*r);ru=(gu[...,0]-2*ws*wsu)/(2*r)
    bs=(gs[...,1]-wss*wu-ws*wsu-b*rs)/r;bu=(gu[...,1]-wsu*wu-ws*wuu-b*ru)/r
    cs=(gs[...,2]-2*wu*wsu-2*b*bs)/(2*c);cu=(gu[...,2]-2*wu*wuu-2*b*bu)/(2*c)
    os=(bs-ru)/c;ou=(b*os+cs)/r
    def project(A,which):return np.einsum('ta...j,tj->ta...',A,which)
    cap_angle=np.arctan2(project(cap[:,:,1],ey),project(cap[:,:,1],ex));psi=cap_angle[...,None]+primitive_from_cap(ou,u)
    co,si=np.cos(psi),np.sin(psi);M=co[...,None]*ex[:,None,None,:]+si[...,None]*ey[:,None,None,:];N=-si[...,None]*ex[:,None,None,:]+co[...,None]*ey[:,None,None,:]
    def combine(x,y,z):return x[...,None]*M+y[...,None]*N+z[...,None]*axis
    dx=primitive_from_cap(b*co-c*si,u)+project(cap[:,:,0],ex)[...,None];dy=primitive_from_cap(b*si+c*co,u)+project(cap[:,:,0],ey)[...,None]
    pos=dx[...,None]*ex[:,None,None,:]+dy[...,None]*ey[:,None,None,:]+w[...,None]*axis
    dev=np.stack((pos,combine(r,0*r,ws),combine(b,c,wu),combine(rs,r*os,wss),combine(ru,r*ou,wsu),combine(bu-c*ou,b*ou+cu,wuu)),axis=-2)
    normal=unit(np.cross(F[...,1,:],F[...,2,:]));projection=dot(normal,axis);Rper,dper=periods(dev)
    cross=dev[:,[4,5,6]]-np.roll(dev[:,[0,1,2]],-1,axis=0)
    return {'scalar':resD,'q':q,'Ehat':E,'c2':c2,'normal_axis':projection,'axis_sum':strength,'developed':dev,'field_gap':dev-F,
        'overlap':cross,'period_rotation':Rper,'period_translation':dper,'axes':v,'height':wheight,'true_D':D,'det_g':det,'omega_s':os,'omega_u':ou}
