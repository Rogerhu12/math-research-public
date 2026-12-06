"""Reconstruct a literal C2 face, analytic queries and whole-domain bounds from a paid collar.

Each dyadic second-X control is interpolated linearly in X and by cubic splines
in Y; two exact X integrals glue to the original closed disk. No PDE is solved.
"""
import hashlib
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from flint import arb, ctx
from scipy.interpolate import BSpline, make_interp_spline

from r940_develop_four_smooth_characteristic_crescents_on_the_actual_widened_lid_saddle_and_export_their_nonanalytic_material_rim import (
    cartesian, polar, second, shape)


QUANT = 2**32
SQ3 = 3


def af(x):
    t=F(x)
    return arb(t.numerator)/t.denominator


def high(x):
    return float(np.nextafter(float(x.upper()),np.inf))


def max_norm_numer(data):
    # Squaring in int64 is safe for these explicitly checked dyadic controls.
    if np.max(abs(data))>=10**9:
        raise ValueError('squared integer vector norm may exceed the signed bound')
    return int(np.max(np.sum(data*data,axis=-1,dtype=np.int64)))


def packed(payload, cfg, level):
    u=payload['normalized_cauchy']
    l,m,_=shape(*u)
    q=float(cfg['q'])
    x=payload['local_x'][:level+1]
    y=payload['local_y']
    X,Y=np.broadcast_arrays((q+x)[None,:],y[:,None])
    if x.shape[0]!=level+1 or not np.isclose(x[-1],float(cfg['w']),rtol=1e-13,atol=1e-15):
        raise ValueError('unknown physical radial grid')
    bins=np.arange(len(y))-(len(y)-1)//2
    dy=F(cfg['w'])*int(round((y[1]-y[0])/(x[1]-x[0])))/level
    if np.max(abs(y-bins*float(dy)))>1e-13:
        raise ValueError('inconsistent transverse grid')
    arrays=[]
    for j in range(4):
        theta=-np.pi/4+j*np.pi/2
        C=2*(-1)**j
        _,Px,Py,_,scale=cartesian(X,Y,theta,float(cfg['H']))
        z=np.exp(1j*theta)*(X+1j*Y)
        pxx=second(z,np.exp(1j*theta),np.exp(1j*theta))
        rot=payload[f'sector_{j}_rotation'][:,:level+1]
        spin=C*(m[:,:level+1,None]*Px-l[:,:level+1,None]*Py)/scale[...,None]**2
        S=(np.einsum('...ij,...j->...i',rot,np.cross(spin,Px))+
           np.einsum('...ij,...j->...i',rot-np.eye(3),pxx))
        sp=make_interp_spline(bins,S,k=3,axis=0)
        knots=np.rint(sp.t).astype(np.int64)
        if not np.array_equal(sp.t,knots):
            raise ValueError('transverse knot was not an integral multiple')
        controls=np.rint(QUANT*sp.c).astype(np.int64)
        controls[:,0]=0
        arrays.append(controls)
    return np.asarray(arrays),knots,dy


class Face:
    """Numerical evaluation of the finite C2 object with exact dyadic controls."""
    def __init__(self, filename):
        d=np.load(filename)
        self.q=float(str(d['q']))
        self.w=float(str(d['w']))
        self.H=float(str(d['H']))
        dy=float(F(int(d['dy_num']),int(d['dy_den'])))
        data=d['integer_controls']/QUANT
        knots=dy*d['integer_knots']
        self.dx=self.w/(data.shape[2]-1)
        self.fields=[]
        for S in data:
            inc=self.dx*(S[:,:-1]+S[:,1:])/2
            vel=np.concatenate((np.zeros_like(S[:,:1]),np.cumsum(inc,axis=1)),axis=1)
            inc=self.dx*vel[:,:-1]+self.dx**2*(2*S[:,:-1]+S[:,1:])/6
            pos=np.concatenate((np.zeros_like(S[:,:1]),np.cumsum(inc,axis=1)),axis=1)
            self.fields.append(BSpline(knots,np.stack((pos,vel,S),axis=2),3,extrapolate=False))

    def _local(self,j,x,y):
        sp=self.fields[j]
        cell=np.minimum((x/self.dx).astype(int),sp.c.shape[1]-2)
        h=(x-cell*self.dx)[:,None]
        rows=np.arange(len(x))
        o=[]
        for ny in range(3):
            a=sp(y,nu=ny)
            p,v,S=np.moveaxis(a[rows,cell],1,0)
            grad=(a[rows,cell+1,2]-S)/self.dx
            o.append(p+h*(v+h*(S/2+h*grad/6)))
            if ny<=1:
                o.append(v+h*(S+h*grad/2))
            if ny==0:
                o.append(S+h*grad)
        # Group order is d,dx,dxx,dy,dxy,dyy.
        return o

    def jets(self, p, u):
        p,u=np.broadcast_arrays(np.asarray(p,dtype=float),np.asarray(u,dtype=float))
        original=p.shape
        p,u=p.ravel(),u.ravel()
        if np.any((p<0)|(p>self.q+self.w+2e-15)):
            raise ValueError('radial query is outside the complete material disk')
        ans=polar(p,u,self.H)
        for j in range(4):
            du=u-(-np.pi/4+j*np.pi/2)
            co,si=np.cos(du),np.sin(du)
            x=p*co-self.q
            for rows in np.array_split(np.flatnonzero(x>0),max(1,(np.count_nonzero(x>0)+127)//128)):
                if not len(rows):
                    continue
                a=p[rows]
                c,s=co[rows,None],si[rows,None]
                d,dx,dxx,dy,dxy,dyy=self._local(j,x[rows],(a*si[rows]))
                ps=(1/(1+a*a))[:,None]
                pss=-2*a[:,None]*ps**3
                a=a[:,None]
                xs,ys=ps*c,ps*s
                xu,yu=-a*s,a*c
                ans[rows,0]+=d
                ans[rows,1]+=dx*xs+dy*ys
                ans[rows,2]+=dx*xu+dy*yu
                ans[rows,3]+=dxx*xs**2+2*dxy*xs*ys+dyy*ys**2+pss*(c*dx+s*dy)
                ans[rows,4]+=dxx*xs*xu+dxy*(xs*yu+ys*xu)+dyy*ys*yu+ps*(-s*dx+c*dy)
                ans[rows,5]+=dxx*xu**2+2*dxy*xu*yu+dyy*yu**2-a*(c*dx+s*dy)
        return ans.reshape((*original,6,3))


def frame_at_center(q,j):
    # Real natural frame vectors Px/(1+q^2), Py/(1+q^2) at z=q exp(i heading).
    t=arb(2).sqrt()/2
    c=(1,1,-1,-1)[j]*t
    s=(-1,1,1,-1)[j]*t
    A=(1-q*q)/(1+q*q)
    V=2*q/(1+q*q)
    # Image of complex radial/tangential unit increments at heading using
    # exp(-3i heading)=-exp(i heading) for these four headings.
    # Px_h=e^(i heading)-q²e^(-3i heading), Py_h=i(e^(i heading)+q²e^(-3i heading)).
    return ([c,s,arb(0)],[-s*A,c*A,-((-1)**(j+1))*V])


def rigorous(cfg,cs,knots,dy,level):
    ctx.prec=100
    q,w,r=map(lambda k:af(cfg[k]),('q','w','r'))
    E=(1+q*q)
    if not (cs[:,:,0]==0).all() or not np.array_equal(knots[:4],np.repeat(knots[0],4)):
        raise ValueError('initial two-jet or knot trace')
    if not np.all(np.diff(knots[3:-3])>0):
        raise ValueError('transverse spline must be C2 on the entire support')
    if not af(int(knots[-1]))*af(dy)>(2*q*w+w*w).sqrt():
        raise ValueError('complete sector exceeds transverse field')
    maxima=max_norm_numer(cs)
    S=arb(maxima).sqrt()/QUANT
    Sy=3*arb(max_norm_numer(np.diff(cs,axis=1))).sqrt()/(QUANT*af(dy))
    Syy=4*Sy/af(dy)
    size=2**24
    tangent=arb(0)
    for j in range(4):
        tw=[]
        for vec in frame_at_center(q,j):
            nu=np.asarray([round(float(v.mid())*size) for v in vec],dtype=np.int64)
            if not all(abs(size*v-int(vn))<=1 for v,vn in zip(vec,nu)):
                raise ValueError('inexact normal frame rounding budget')
            # The absolute sum of three integer products is below 3*2^24*1e9.
            dot=cs[j]@nu
            tw.append(arb(int(np.max(abs(dot))))/(QUANT*size)+arb(3).sqrt()*S/size)
        tangent=tangent.max((tw[0]**2+tw[1]**2).sqrt())
    normal_change_over_sector=2*(2*q*w+2*w*w).sqrt()/E
    d0=w*w*S/2
    d1=w*S+w*w*Sy/2
    d2=S+2*w*Sy+w*w*Syy/2
    n0err=2*d1/(E-d1)
    projected=w*(tangent+normal_change_over_sector*S)+w*w*Sy/2
    metric=2*projected/E+(d1/E)**2
    kappa=(2+2*(1+(q+w)**2).sqrt()*n0err+d2)/(E-d1)**2
    # The unperturbed disk has a sharp half-unit normal strip. Near pairs use
    # the fixed reference labels only to produce a short path in the actual metric.
    # Away from the diagonal a direct comparison to the original ordered ball works.
    label_threshold=af('0.85')
    near=(1+(q+w)**2+d1)*label_threshold
    minimum_chord=(1-(q+w)**2)*label_threshold
    coef=4*d0+2*r*n0err
    derivative=2*(1-2*r)*minimum_chord-coef
    far=(1-2*r)*minimum_chord**2-coef*minimum_chord-4*r*d0
    # Strict inward geodesic curvature makes the compact material disk locally
    # convex at its boundary. An intrinsic length minimizer is a geodesic
    # between its endpoints in this actual corrected metric.
    rad=q+w
    lam=1+rad**2
    remove=(2*lam*d1+d1**2)/(rad*(lam-d1)**2)
    outward_error=d1+remove*rad*(lam+d1)
    Auu=2*rad**2*lam.sqrt()+lam*rad
    rim_margin=rad*lam*(1+3*rad**2)-(rad**2*d2+rad*d1)*(lam+outward_error)-Auu*outward_error
    chord_growth=(1+(q+w)**2+d1)*w
    ball_growth=(1+r*kappa)*chord_growth
    D=af('4.993516104')+2*ball_growth
    lower_gap=af('0.0020876387')-ball_growth
    return dict(level=level,S=high(S),Sy=high(Sy),Syy=high(Syy),tangent=high(tangent),
       maximum_position=high(d0),maximum_normal=high(n0err),maximum_derivative=high(d1),
       G_error=high(metric),added_kappa=high(kappa),near_length=high(near),
       min_far_original_chord=float(minimum_chord.lower()),far_defect=float(far.lower()),
       hull_D=high(D),cross_margin=float(lower_gap.lower()),
       boundary_geodesic_margin=float(rim_margin.lower()),spectral_1ppm=bool(metric<af('0.000001')),cap_and_cross=bool(
       kappa<1 and rim_margin>0 and near<arb.pi()/2 and far>0 and derivative>0 and D<10*r and lower_gap>0))


def changed_point(cs, knots, level, w):
    # Exact cubic de Boor at Y=0; exact second-X primitive at X=q+w.
    k=int(np.searchsorted(knots,0,side='right'))-1
    def center(ix):
        a=[[F(int(v),QUANT) for v in c] for c in cs[0,k-3:k+1,ix]]
        for degree in range(1,4):
            for j in range(3,degree-1,-1):
                lo=int(knots[k-3+j]);hi=int(knots[k+1+j-degree])
                t=F(-lo,hi-lo)
                a[j]=[(1-t)*b+t*c for b,c in zip(a[j-1],a[j])]
        return a[3]
    p=[F(0)]*3;v=p.copy();S=center(0)
    dx=F(w)/level
    for j in range(level):
        S1=center(j+1)
        for a in range(3):
            p[a]+=dx*v[a]+dx**2*(2*S[a]+S1[a])/6
            v[a]+=dx*(S[a]+S1[a])/2
        S=S1
    return max(abs(a) for a in p)


def run(cfg,out,paid):
    out.mkdir(exist_ok=True,parents=True)
    rows=[]
    for amp in cfg['amplitudes']:
        for level in cfg['levels']:
            name=f'four-exterior-rim-{level}-{amp}.npz'
            file=paid/name
            raw=np.load(file)
            cs,knots,dy=packed(raw,cfg,level)
            path=out/f'c2-saddle-{level}-{amp}.npz'
            np.savez_compressed(path,q=cfg['q'],w=cfg['w'],H=cfg['H'],integer_controls=cs,
                integer_knots=knots,dy_num=dy.numerator,dy_den=dy.denominator)
            cert=rigorous(cfg,cs,knots,dy,level)
            witness=changed_point(cs,knots,level,cfg['w'])
            cert['exact_nonzero_rim_coordinate']=str(witness)
            cert['actual_exact_rim_witness_lower']=float(np.nextafter(float(witness),-np.inf))
            u=raw['u'];p=float(cfg['q'])+float(cfg['w'])
            cap=Face(path)
            real=cap.jets(p,u)
            incoming=raw['changed_material_six']
            orig=polar(p,u,float(cfg['H']))
            N=np.cross(real[:,1],real[:,2])
            N/=np.linalg.norm(N,axis=-1)[:,None]
            P=p*(1+p*p)
            mean=(np.sum(N*real[:,3],axis=-1)+np.sum(N*real[:,5],axis=-1)/P**2)/2
            cert.update(amplitude=amp,source_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),
              physical_six_difference=np.linalg.norm(real-orig,axis=-1).max(axis=0).tolist(),
              interpolation_to_nominal_six=np.linalg.norm(real-incoming,axis=-1).max(axis=0).tolist(),
              actual_mean_against_reference_metric=float(abs(mean).max()))
            np.savez_compressed(out/f'exact-formula-rim-{level}-{amp}.npz',u=u,
                true_six=real,original_six=orig,nominal_six=incoming)
            rows.append(cert)
            print('WHOLE_C2_SADDLE',json.dumps(cert),flush=True)
            (out/'continuation.json').write_text(json.dumps(rows,indent=2))


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
