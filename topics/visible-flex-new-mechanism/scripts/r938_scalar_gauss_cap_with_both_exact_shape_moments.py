#!/usr/bin/env python3
"""Solve the scalar Gauss and marked SO(3)/position cap boundary problem.

The .105 anisotropic ring is REPLACED by a straight cylinder of the same
length. Its true terminal oval is W(u) at z=.1155, with inward T=e_z.
The new .135 saddle and longer beta(5,3) positive tail have two exact
radial moments, global initial reach .235, D<2.35 and pass every positive
waist-window test on the full tail even at B=1/.235. Actual helical cone fields can be used unchanged because this ring
replacement leaves the whole material inner cap identical. A slower pole
clock uses min(t,.125) by default. No stored pole or cone is re-shot.
The trace lift eliminates both Codazzi moments at every represented Fourier
mode. All fitted quantities are scalar meridian second-form fields.
"""
import argparse
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import least_squares

import r938_signed_curvature_cone_budget_and_full_cap_fit as saddle

he=saddle.he
base=saddle.base
B=1/.235
TRAIN=(.25,.5,.75,1.)


def cum(q,t):
    h=np.diff(t).reshape((-1,)+(1,)*(q.ndim-1))
    return np.concatenate((np.zeros_like(q[:1]),np.cumsum((q[1:]+q[:-1])*h/2,axis=0)))


def transfer(n,p,pt,t):
    sh=(-1,)+(1,)*(n.ndim-1)
    I=cum(p.reshape(sh)*n,t)
    return I,cum(pt.reshape(sh)*n,t),cum(I/p.reshape(sh)**2,t)


def fft(x):
    return np.fft.rfft(x,axis=1)/x.shape[1]


def dot(a,b):
    return np.sum(a*b,axis=-1)


def norm(a):
    return np.linalg.norm(a,axis=-1)


def bump(x):
    z=np.clip(x,0,1); return 64*(z*(1-z))**3



class LongSaddle:
    """A new fixed metric. Its signed layer, polynomial tail and arclength
    are actual source geometry; the signed three-parameter tuning is absent."""
    def __init__(self,p):
        self.old=p; self.lo=p.outer
        self.pc=float(p.p(p.outer)); self.a=float(p.p(p.outer,1))
        self.h=.135; self.gain=.04; self.flat=.002
        self.A=self.a+self.gain; self.ps=self.pc+self.h*(self.a+self.gain/2)
        self.tail=8*(1-self.ps)/(3*self.A)
        self.length=self.h+self.tail+self.flat; self.hi=self.lo+self.length

    def constants(self,c):
        return self.h,self.gain,0.,self.A,self.ps,self.tail

    def values(self,v,c):
        y=np.asarray(v)-self.lo
        w=np.clip(y/self.h,0,1); r=np.clip((self.h+self.tail-y)/self.tail,0,1)
        A=self.A; g=self.gain; S=r**5*(21-35*r+15*r*r)
        F=r**6*(3.5-5*r+1.875*r*r)
        p0=self.pc+self.h*(self.a*w+g*(w**3-.5*w**4))
        q0=self.a+g*w*w*(3-2*w); pp0=6*g*w*(1-w)/self.h
        active=y<self.h+self.tail
        get=lambda x,a,b:np.where(y<=self.h,x,np.where(active,a,b))
        return np.stack((get(p0,1-A*self.tail*F,1.),get(q0,A*S,0.),
                         get(pp0,-105*A*r**4*(1-r)**2/self.tail,0.)))

    def z(self,v,c,order=24):
        h,g,b,A,ps,T=self.constants(c); v=np.asarray(v); a,w=saddle.rule(order)
        z=np.full(v.shape,base.old.H+base.old.D_STRAIGHT+base.old.LENGTH)
        edges=[self.lo,self.lo+h,self.lo+h+T,self.hi]
        for lo,hi in zip(edges[:-1],edges[1:]):
            start=np.clip(v,lo,hi); width=hi-start
            loc=start[...,None]+width[...,None]*(a+1)/2
            q=self.values(loc,c)[1]
            z+=width/2*np.einsum('...j,j->...',np.sqrt(1-q*q),w)
        return z


def reference_certificate():
    from fractions import Fraction as R
    # On the waist-to-cone tail both rational envelopes are monotone. Bound
    # each rectangle by its left radial / right vertical upper coordinates.
    def bounds(r):
        S2=R(441,11)*r**11-R(1470,12)*r**12+R(1855,13)*r**13-R(1050,14)*r**14+15*r**15
        F=r**6*(R(7,2)-5*r+R(15,8)*r*r)
        return 1-R(759,1000)*F,R(1175,10000)+R(866,1000)*r-R(338,1000)*S2
    points=[bounds(R(j,256)) for j in range(257)]
    maxsq=max(points[j][0]**2+points[j+1][1]**2 for j in range(256))
    if maxsq>=R(47,40)**2: raise ValueError('initial tail ball certificate failed')
    return dict(exact_rational_rectangles=256,max_squared_upper=float(maxsq),
          radius_limit=1.175,h=.135,g=.04,flat=.002,tail_range=[.851,.866],
          weak_all_positive_windows='for B=1/.235, 2*.938*105*.893 < 16*B^2*.851^3; pK/B<1')


def weak_window(g,s):
    # The analytic test uses positive bend time measured from its true flat
    # edge. The old anisotropic incidences do not enter this new metric.
    ix=np.flatnonzero((g.t>=g.flat-1e-14)&(g.t<=g.t[-1]-g.metric.h+1e-14))
    t=g.t[ix]-g.flat; p=g.p[ix]; source=g.K[ix]
    counts=1024; W=base.old.oval(s,counts); kc=-dot(W[3],W[2]); u=2*np.pi*np.arange(counts)/counts
    G=cum(cum(p,t)/p**2,t)
    worst=(-1e6,0.,0.,0.)
    for center in np.linspace(0,np.pi/2,17):
        angle=abs(np.angle(np.exp(1j*(u-center))))
        for w in np.linspace(.20,1.51,18):
            weights=np.maximum(0,1-angle/w); mean=weights@kc/weights.sum()
            excess=p*source/(1/.235)-mean-2*(1/.235)*G/w**2
            j=int(np.argmax(excess)); candidate=(float(excess[j]),float(t[j]),float(center),float(w))
            if candidate[0]>worst[0]: worst=candidate
    return dict(B=1/.235,actual_max_necessary_excess=worst[0],at_t_center_width=list(worst[1:]))


def position_radial(X,g):
    # Independent derivatives of the actual saved/integrated Cartesian
    # positions, including both one-sided stencils at the physical joins.
    edges=[0.,g.flat,g.t[-1]-g.metric.h,g.t[-1]]; computed={}
    d1=np.empty_like(X); d2=np.empty_like(X); jump=[0.,0.]
    for lo,hi in zip(edges[:-1],edges[1:]):
        ids=np.flatnonzero((g.t>=lo-1e-12)&(g.t<=hi+1e-12))
        if len(ids)<5: raise ValueError('insufficient radial data at a physical join')
        for i,k in enumerate(ids):
            start=min(max(i-2,0),len(ids)-5); selected=ids[start:start+5]
            dist=g.t[selected]-g.t[k]; scale=np.max(abs(dist))
            V=np.stack([(dist/scale)**j for j in range(5)])
            w=np.linalg.solve(V,np.eye(5)[:,[1,2]])
            increments=X[selected]-X[k]
            a=np.einsum('j,juc->uc',w[:,0],increments)/scale
            b=2*np.einsum('j,juc->uc',w[:,1],increments)/scale**2
            if k in computed:
                jump[0]=max(jump[0],float(np.max(norm(d1[k]-a))))
                jump[1]=max(jump[1],float(np.max(norm(d2[k]-b))))
            d1[k],d2[k]=a,b; computed[k]=True
    return d1,d2,jump

class Chart:
    def __init__(self,metric,choice,n,r):
        self.metric=metric; self.n=n; self.u=2*np.pi*np.arange(n)/n
        H=metric.length; h,g,c,A,ps,T=metric.constants(choice)
        self.flat=H-h-T
        # Fixed physical knots of the new initial reference are always represented.
        t=np.concatenate((np.linspace(0,self.flat,5),
                 np.linspace(self.flat,H-h,max(21,round(r*T/H)))[1:],
                 np.linspace(H-h,H,max(13,round(r*h/H)))[1:]))
        self.t=t; self.p,self.pv,self.pp=metric.values(metric.hi-t,choice)
        p=self.p; self.pt=-self.pv; self.K=-self.pp/p
        self.sy=np.sqrt(1-self.pv**2)
        self.form0=np.stack((self.sy/p,np.zeros_like(p),-self.pp/self.sy))
        self.z=metric.z(metric.hi-t,choice,48)
        self.k=np.arange(n//2+1); self.nf=len(self.k)
        self.x=np.clip((t-self.flat)/(H-self.flat),0,1)
        self.unit=t/H; x=self.x; b=bump(x)
        self.pair=np.stack(((1-x)*b,x*b),axis=1)
        v=(t-(H-h))/h
        self.pair1=np.column_stack((bump((v-.10)/.32),bump((v-.58)/.32)))
        self.end_lift=x*x*(3-2*x)
        self.transforms=[transfer(a,p,self.pt,t) for a in (self.pair,self.pair1)]
        self.condition={}; pc=p[-1]
        for k in self.k[1:]:
            I,D,F=self.transforms[int(k==1)]
            mat=np.stack((I[-1],D[-1]-k*k*F[-1]))
            if np.linalg.matrix_rank(mat)<2: raise ValueError('two moment bubbles lost rank')
            self.condition[int(k)]=float(np.linalg.cond(mat))
        self.fds=build_directions(self)

    def integrate(self,shape,start,end_l,end_m):
        """shape is a delta meridian curvature; last two inputs are delta II."""
        nh=fft(shape); f0=np.fft.rfft(start)/self.n
        fL=np.fft.rfft(end_l)/self.n; fM=np.fft.rfft(end_m)/self.n
        I,D,F=transfer(nh,self.p,self.pt,self.t); k=self.k
        pc=self.p[-1]; shapel=pc*fL-f0-(D[-1]-k*k*F[-1])
        shapei=np.zeros_like(fL); shapei[1:]=pc*pc*fM[1:]/(1j*k[1:])-I[-1,1:]
        for mode in k:
            if mode==0:
                _,d0,_=self.transforms[0]
                nh[:,0]+=self.pair[:,0]*(shapel[0]/d0[-1,0])
            else:
                B0=self.pair1 if mode==1 else self.pair
                A0,D0,F0=self.transforms[int(mode==1)]
                mat=np.stack((A0[-1],D0[-1]-mode**2*F0[-1]))
                pars=np.linalg.solve(mat,[shapei[mode],shapel[mode]])
                nh[:,mode]+=B0@pars
        I,D,F=transfer(nh,self.p,self.pt,self.t)
        lh=(f0[None,:]+D-k[None,:]**2*F)/self.p[:,None]
        mh=1j*k[None,:]*I/self.p[:,None]**2
        return np.stack([np.fft.irfft(a,n=self.n,axis=1)*self.n for a in (lh,mh,nh)])


def build_directions(g):
    y=2*g.x-1; z=np.zeros(g.n); dirs=[]
    # Projection removes two moment directions; quasilinear fields of alternating
    # angular phase retain chirality. Their scale is a curvature, not a displacement.
    waves=[np.ones(g.n)]
    for k in (1,2,4,6):
        waves.extend((np.cos(k*g.u),np.sin(k*g.u)))
    for fn in (np.polynomial.legendre.legval(y,[0,0,1]),
               np.polynomial.legendre.legval(y,[0,0,0,1])):
        for index,w in enumerate(waves):
            scale=.015 if index in (1,2) else .25
            dirs.append(g.integrate(scale*(bump(g.x)*fn)[:,None]*w,z,z,z))
    return np.stack(dirs,axis=-1)


def cone_target(pose,g,phase,sign):
    X,V,A=pose; t=sign*g.u+phase; pc=g.p[-1]
    mirror=np.array([1.,float(sign),1.])
    interp=lambda v:base.trig(v,t)*mirror
    Xc=interp(X); T=-interp(V); U=sign*interp(base.deriv(X)); Tu=-sign*interp(base.deriv(V))
    UU=interp(base.deriv(X,2)); TT=interp(A)
    N=np.cross(U,T); N/=norm(N)[:,None]; e=U/pc
    vals=np.stack((-dot(N,UU)/pc**2,-dot(N,Tu)/pc,-dot(N,TT)))
    return dict(X=Xc,e=e,T=T,N=N,shape=vals,
                frame_gram=float(max(np.max(abs(dot(e,e)-1)),np.max(abs(dot(e,T))),np.max(abs(dot(T,T)-1)))))


def material(g,pose,s,phase,sign):
    X,e,UU,N,_=base.old.oval(s,g.n); X=X.copy(); X[:,2]=g.z[0]
    T=np.zeros_like(X); T[:,2]=1
    curvature=-dot(N,UU)
    end=cone_target(pose,g,phase,sign)
    dl,dm,dn=end['shape']-g.form0[:,-1,None]
    nz=g.end_lift[:,None]*dn
    corrected=g.integrate(nz,curvature-1,dl,dm)
    ref=corrected+g.form0[:,:,None]
    return dict(X=X,e=e,T=T,N=N,UU=UU,form=ref,cone=end)


def rodrigues(v,k,cs,sn):
    return cs[...,None]*v+sn[...,None]*np.cross(k,v)+(1-cs)[...,None]*dot(k,v)[...,None]*k


def trace(g,fields,d,save=False,calibrated=True):
    # fields axes are batch, shape entry (l,m,n), radius, angle.
    m=fields[:,1]; kn=fields[:,2]; batch=fields.shape[0]
    sz=(batch,g.n,3)
    X=np.broadcast_to(d['X'],sz).copy(); E=np.broadcast_to(d['e'],sz).copy()
    T=np.broadcast_to(d['T'],sz).copy()
    previous=(X.copy(),E.copy(),T.copy()) if save else None
    rows=[previous] if save else None
    for j,h in enumerate(np.diff(g.t)):
        mm=(m[:,j]+m[:,j+1])/2; nn=(kn[:,j]+kn[:,j+1])/2
        # Integrate the known reference normal angle exactly and independently
        # retain the unadjusted midpoint calculation for the source check.
        delta=np.arccos(g.pv[j])-np.arccos(g.pv[j+1])
        if calibrated: nn=nn-(g.form0[2,j]+g.form0[2,j+1])/2+delta/h
        speed=np.hypot(mm,nn)
        axis=(mm[...,None]*T-nn[...,None]*E)/np.maximum(speed,1e-30)[...,None]
        ang=h*speed
        mid=rodrigues(T,axis,np.cos(ang/2),np.sin(ang/2))
        if calibrated:
            dp=g.p[j+1]-g.p[j]; dz=g.z[j+1]-g.z[j]
            along=-g.pv[j]*dp+g.sy[j]*dz-h*np.cos(delta/2)
            radial=g.sy[j]*dp+g.pv[j]*dz+h*np.sin(delta/2)
            X=X+h*mid+along*T+radial*np.cross(E,T)
        else:
            X=X+h*mid
        cs=np.cos(ang); sn=np.sin(ang)
        E,T=rodrigues(E,axis,cs,sn),rodrigues(T,axis,cs,sn)
        if save: rows.append((X.copy(),E.copy(),T.copy()))
    return (X,E,T,rows)


def rigid(X,E,T,target):
    # All three sets use the SAME proper rotation. Position translation is free.
    y=target['X']; yc=y-y.mean(axis=0)
    xc=X-X.mean(axis=1,keepdims=True)
    data=np.concatenate((np.broadcast_to(yc,X.shape),.35*np.broadcast_to(target['e'],E.shape),
                         .35*np.broadcast_to(target['T'],T.shape)),axis=1)
    obs=np.concatenate((xc,.35*E,.35*T),axis=1)
    cross=np.swapaxes(data,1,2)@obs
    a,sv,bh=np.linalg.svd(cross); sg=np.where(np.linalg.det(a@bh)>=0,1.,-1.)
    a[:,:,-1]*=sg[:,None]
    rot=a@bh
    return obs-data@rot,rot,X.mean(axis=1)-y.mean(axis=0)@rot


def all_forms(d,g,s,bundle):
    half=g.fds.shape[-1]
    pars=s*bundle[:,:half]+s*(1-s)*bundle[:,half:]
    return d['form'][None]+np.einsum('jruk,bk->bjru',g.fds,pars,optimize=True)

def active_patch(g,rows):
    rid=np.unique(np.linspace(0,len(rows)-1,6).round().astype(int))
    uid=np.arange(0,g.n,max(1,g.n//14))
    X=np.stack([rows[i][0][:,uid] for i in rid],axis=1)
    N=np.stack([np.cross(rows[i][1][:,uid],rows[i][2][:,uid]) for i in rid],axis=1)
    return X,N


def training_result(g,data,vec):
    chunks=[]
    for s,d in data.items():
        f=all_forms(d,g,s,vec); l,m,n=f[:,0],f[:,1],f[:,2]
        gauss=(l*n-m*m-g.K[None,:,None])/3
        curvature=np.abs((l+n)/2)+np.hypot((l-n)/2,m)
        excess=np.maximum(0,curvature/B-1)
        X,E,T,rows=trace(g,f,d,save=True)
        probe,normal=active_patch(g,rows)
        if 'active' not in d:
            _,d['active']=saddle.prior.ordered_pairs(probe[0],normal[0],maximum=40)
        chords=np.stack([saddle.prior.ordered_pairs(x,nm,d['active'])[0] for x,nm in zip(probe,normal)])
        chord_error=np.maximum(0,chords/B-1)
        alignment,_,_=rigid(X,E,T,d['cone'])
        # Give each physical annulus and the terminal boundary finite weight
        # independently of the number of radius samples.
        chunks.extend((gauss.reshape(len(vec),-1)/np.sqrt(gauss[0].size),
                       1.7*excess.reshape(len(vec),-1)/np.sqrt(excess[0].size),
                       1.8*chord_error/np.sqrt(chord_error.shape[1]),
                       3.5*alignment.reshape(len(vec),-1)/np.sqrt(alignment[0].size)))
    return np.concatenate(chunks,axis=1)


def fit(g,data,iters,out,dest,path,start):
    size=g.fds.shape[-1]*2; x=np.zeros(size); best=np.inf; last=None
    def retained(v,score,tag):
        tmp=dest/'retained_circle_moment.tmp.npz'; final=dest/'retained_circle_moment.npz'
        np.savez_compressed(tmp,scalar_controls=v,objective=score,kind=tag); tmp.replace(final)
        out['retained_fit']=dict(scalar_controls=v.tolist(),objective=float(score),kind=tag,
                   file=final.name,sha256=saddle.digest(final),elapsed_ns=time.perf_counter_ns()-start)
        saddle.write_json(path,out)
    def value(v):
        nonlocal best,last
        if last is not None and np.array_equal(v,last[0]): return last[1]
        res=training_result(g,data,v[None,:])[0]
        score=float(res@res)
        if np.isfinite(score) and score<best*(1-2e-5):
            best=score; retained(v,score,'evaluated real scalar field')
        last=(v.copy(),res)
        return res
    def jac(v):
        old=value(v); steps=2e-6*(1+abs(v))
        # Batch the full rigid frame solves. Every numerical derivative includes
        # the changing optimal SO(3) pose and translation for each true cone.
        mats=[]
        for ix in np.array_split(np.arange(size),max(1,(size+7)//8)):
            bundle=np.broadcast_to(v,(len(ix),size)).copy()
            bundle[np.arange(len(ix)),ix]+=steps[ix]
            vals=training_result(g,data,bundle)
            mats.append((vals-old)/steps[ix,None])
        return np.concatenate(mats).T
    initial=float(np.linalg.norm(value(x)))
    res=least_squares(value,x,jac=jac,bounds=(-5.,5.),max_nfev=iters,tr_solver='lsmr',
                      x_scale='jac',ftol=1e-7,gtol=1e-7,xtol=1e-7)
    retained(res.x,res.fun@res.fun,'accepted scalar field')
    return res.x,dict(nfev=res.nfev,njev=res.njev,initial_norm=initial,end_norm=float(np.linalg.norm(res.fun)),
                      optimality=float(res.optimality),message=res.message)


def validation(g,d,s,vec):
    field=all_forms(d,g,s,vec[None,:])
    l,m,n=field[0]
    X,E,T,rr=trace(g,field,d,save=True)
    gap,rot,tr=rigid(X,E,T,d['cone'])
    xp,ee,vt=[np.stack([row[i][0] for row in rr]) for i in range(3)]
    normal=np.cross(ee,vt)
    # For the very sharp final oval, differentiate the actual boundary
    # analytically and differentiate only the physical displacement by Fourier.
    disp=xp-d['X'][None]
    U=base.along(disp,1)+d['e'][None]; UU=base.along(disp,2)+d['UU'][None]
    exactT=vt; formalTT=-n[:,:,None]*normal
    vt,TT,join=position_radial(xp,g); UT=base.along(vt,1)
    jets=np.stack((xp,U,vt,UU,UT,TT)); metric=np.stack((np.broadcast_to(g.p[:,None],l.shape),
                      np.zeros_like(l),np.ones_like(l)))
    e,k1,k2,area,N=saddle.prior.spatial(jets,metric)
    frame_g=saddle.prior.spatial(np.stack((xp,U,exactT,UU,base.along(exactT,1),formalTT)),metric)[0]
    frame_op=(abs(frame_g[0]+frame_g[2])+np.hypot(frame_g[0]-frame_g[2],2*frame_g[1]))/2
    gram=(abs(e[0]+e[2])+np.hypot(e[0]-e[2],2*e[1]))/2
    chords,ids=saddle.prior.ordered_pairs(xp,N)
    cg=d['cone']; r=rot[0]; shift=tr[0]
    strain=dict(three_gram_max=[float(abs(z).max()) for z in e],gram=float(gram.max()),
          actual_Xu_vs_p_e=float(np.max(norm(U-g.p[:,None,None]*ee))),
          curvature_from_position=float(np.max(np.maximum(abs(k1),abs(k2)))),
          curvature_from_prescribed_shape=float(np.max(abs((l+n)/2)+np.hypot((l-n)/2,m))),
          sampled_normal_chord_radius=float(1/np.max(chords)),min_area=float(area.min()))
    trace_err=field[0,:,-1]-cg['shape']
    strain.update(s=s,frame_tangent_gram=float(frame_op.max()),independent_radial_jet_discrepancies=[float(np.max(norm(vt-exactT))),float(np.max(norm(TT-formalTT)))],one_sided_radial_join_differences=join,gauss=float(np.max(abs(l*n-m*m-g.K[:,None]))),
          source_cone_frame_gram=cg['frame_gram'],mean_cone_m=float(np.mean(cg['shape'][1])),
          end_three_shape_max=np.max(abs(trace_err),axis=1).tolist(),
          end_X_max=float(np.max(norm(X[0]-(cg['X']@r+shift)))),
          end_e_max=float(np.max(norm(E[0]-cg['e']@r))),end_T_max=float(np.max(norm(T[0]-cg['T']@r))),
          pose_rotation=r.tolist(),pose_translation=shift.tolist(),
          end_fit_rms=float(np.sqrt(np.mean(gap**2))),
          reference_centerline_radius_min=float(g.p.min()),
          sampled_circle_J=(g.p**2*np.mean(l,axis=1)**2+g.pt**2).tolist())
    if s==0:
        ref=np.stack((g.p[:,None]*np.cos(g.u),g.p[:,None]*np.sin(g.u),np.broadcast_to(g.z[:,None],l.shape)),axis=-1)
        yr=trace(g,field,d,save=True,calibrated=False)[-1]
        plain=np.stack([row[0][0] for row in yr]); plainT=np.stack([row[2][0] for row in yr])
        targetT=np.stack((-g.pv[:,None]*np.cos(g.u),-g.pv[:,None]*np.sin(g.u),np.broadcast_to(g.sy[:,None],l.shape)),axis=-1)
        strain['source_X_max']=float(np.max(norm(xp-ref)))
        strain['independent_unadjusted_midpoint_xyz']=float(np.max(norm(plain-ref)))
        strain['independent_unadjusted_midpoint_tangent']=float(np.max(norm(plainT-targetT)))
    keep=np.unique(np.linspace(0,len(g.t)-1,8).round().astype(int))
    return strain,np.stack((xp[keep],N[keep]))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--summary',required=True); ap.add_argument('--states-dir',required=True)
    ap.add_argument('--phase-summary'); ap.add_argument('--stop',type=float,default=.125)
    ap.add_argument('--phase',type=float); ap.add_argument('--sign',type=int,choices=(1,-1),default=1)
    ap.add_argument('--fit-evals',type=int,default=14)
    ap.add_argument('--output',default='r938_circle_moments_gauss.json')
    ap.add_argument('--state-dir',default='r938_circle_moments_states')
    args=ap.parse_args(); start=time.perf_counter_ns()
    if saddle.digest(args.summary)!=saddle.SOURCE_HASH:
        raise ValueError('expected frozen physical helical receipt')
    if args.stop not in he.TIMES or args.stop<=0: raise ValueError('choose a nonzero real stored pole endpoint')
    c=()  # all new geometry controls are the declared exact constants
    src=json.loads(Path(args.summary).read_text()); he.geometry('short-wide')
    phase=args.phase if args.phase is not None else 0.; sign=args.sign; phase_hash=None
    if args.phase_summary and args.phase is None:
        phase_hash=saddle.digest(args.phase_summary); tester=json.loads(Path(args.phase_summary).read_text())
        if tester.get('parent_sha256')!=saddle.SOURCE_HASH: raise ValueError('incorrect phase screen input')
        choices=[r for r in tester['levels'][-1]['choices'] if r['stop']==args.stop]
        best=min(choices,key=lambda r:r['min_worst']); phase=best['best_phase']; sign=best['sign']
    dest=Path(args.state_dir); dest.mkdir(parents=True,exist_ok=True)
    out=dict(initial_metric='straight .105 cylinder, .135 saddle, .002 flat and a longer beta(5,3) closing turn',
             source_sha256=saddle.digest(__file__),sources=[saddle.SOURCE_HASH,phase_hash],
             initial_proof=reference_certificate(),pole_clock_stop=args.stop,material_phase=phase,material_sign=sign,
             design_curvature=B,physical_times=he.TIMES,levels=[])
    vec=None
    for i,row in enumerate(src['levels']):
        begin=time.perf_counter_ns(); profile=he.IntegratedProfile(max(384,2*row['bend_steps']))
        metric=LongSaddle(profile)
        path=Path(args.states_dir)/row['state_file']['name']
        if saddle.digest(path)!=row['state_file']['sha256']: raise ValueError('cone NPZ mismatch')
        # Use odd material grids so there is no self-conjugate Nyquist harmonic
        # with a missing real sine channel in either moment.
        n=(65,97,129)[i]; radial=(43,79,149)[i]; g=Chart(metric,c,n,radial)
        with np.load(path) as st:
            poses={s:st['s'+str(round(1000*min(s,args.stop)))+'_cone_XVA'] for s in he.TIMES}
        data={s:material(g,pose,s,phase,sign) for s,pose in poses.items()}
        info=dict(n=n,parent_n=row['n'],radial_nodes=len(g.t),times=[],source_physical_controls=metric.constants(c)[:3],
                  condition_k1=g.condition[1],max_unscaled_matrix_condition=max(g.condition.values()))
        info['real_waist_windows']=weak_window(g,1.)
        vgrid=metric.hi-g.t
        zz=[metric.z(vgrid,c,o) for o in (12,24,48)]
        info['independent_source_z_12_24_vs48']=[float(np.max(abs(z-zz[-1]))) for z in zz[:-1]]
        print(json.dumps(dict(preflight_n=n,windows=info['real_waist_windows'],source=out['initial_proof'])),flush=True)
        if vec is None:
            vec,info['fit']=fit(g,{s:data[s] for s in TRAIN},args.fit_evals,out,dest,args.output,start)
        info['scalar_controls']=vec.tolist()
        state=dict(u=g.u,t=g.t,scalar_controls=vec,physical_controls=info['source_physical_controls'])
        for s,d in data.items():
            obs,subset=validation(g,d,s,vec); info['times'].append(obs)
            state['s'+str(round(1000*s))+'_rows_XN']=subset
        f=dest/f'circle_moment_cap_n{n}.npz'; np.savez_compressed(f,**state)
        info['state_file']=dict(name=f.name,sha256=saddle.digest(f)); info['elapsed_ns']=time.perf_counter_ns()-begin
        out['levels'].append(info); out['elapsed_ns']=time.perf_counter_ns()-start; saddle.write_json(args.output,out)
        end=info['times'][-1]; orig=info['times'][0]
        print(json.dumps(dict(n=n,s0_gram=orig['gram'],initial_plain_X=orig['independent_unadjusted_midpoint_xyz'],
             end={k:end[k] for k in ('gram','gauss','end_three_shape_max','end_X_max','end_e_max',
                                        'end_T_max','curvature_from_position','sampled_normal_chord_radius')})),flush=True)


if __name__=='__main__':
    main()
