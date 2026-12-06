"""A compact tilt at one chord endpoint and a two-ended midpoint quadratic."""
from fractions import Fraction
import numpy as np
import r940_retain_the_exact_normal_ball_endpoint_motion_of_a_compact_directional_curvature_field_with_two_flat_inner_slabs as flat
import r940_form_strong_signed_curvature_and_both_short_chord_rows_for_two_width_directional_spindle_fields as asymmetric
import r940_transport_the_two_signed_normal_chord_tests_through_arbitrary_overlapping_compact_quadratics_by_integrated_directional_hessians as stable


class Tilt:
    def __init__(self,C,N,v,r):
        self.C=np.asarray(C);self.e=np.asarray(N);self.v=np.asarray(v)/np.linalg.norm(v);self.r=float(r)
        self.source=self.C;self.height_extent=self.r
        if self.r<=0:raise ValueError("Positive support radius required")

    def read(self,X,order=2):
        x=X-self.C;a=x@self.v;q=np.maximum(0.,1.-np.einsum('ni,ni->n',x,x)/self.r**2)
        n=x/self.r**2;f=a*q**5
        if not order:return f,
        g=q[:,None]**5*self.v-(10*a*q**4)[:,None]*n
        if order==1:return f,g
        H=(-10*q**4)[:,None,None]*(self.v[None,:,None]*n[:,None,:]+n[:,:,None]*self.v[None,None,:])
        H+=a[:,None,None]*((80*q**3)[:,None,None]*n[:,:,None]*n[:,None,:]-(10*q**4/self.r**2)[:,None,None]*np.eye(3))
        return f,g,H

    def bounds(self):
        return dict(gradient_squared=Fraction(1),displacement=Fraction(self.r))


def integral(F,P,D,U):
    return stable_original(F,P,D,U) if isinstance(F,Tilt) else asymmetric.directional(F,P,D,U)


stable_original=stable.directional_integrals


def fixture():
    P=np.array([.06,-.71,.24]);N=np.array([0.,0.,1.]);v=np.array([.8,.6,0.]);h=.033;D=v*h+.0013*N;Q=P+D
    d=np.linalg.norm(D);sg=-1.;base=2*sg*(N@D)/d**2
    T=Tilt(P,N,v,.76*d);M=flat.CoreStrip((P+Q)/2,N,v,h/.98,.070,.026,.55,.32)
    c=.114;errors=[]
    for f in (T,M):
        x=np.vstack((P,Q,P+.56*T.r*v+.2*T.r*N));val,g,H=f.read(x);Y=x+c*val[:,None]*N
        J=np.eye(3)+c*np.outer(N,g[0]);n=np.linalg.solve(J.T,N);n/=np.linalg.norm(n);dd=Y[1]-Y[0]
        real=2*sg*(n@dd)/(dd@dd)
        expected=(base-2*sg*c*h/d**2)/np.sqrt(1+c*c) if f is T else (base+sg*c*h**2/d**2)/np.sqrt(1+(c*h/2)**2)
        gr,hh=integral(f,P[None,:],D[None,:],(D/d)[None,:])
        finite=(base+2*sg*(np.linalg.solve(J.T,N)@N)*hh[0]*c)/(np.linalg.norm(np.linalg.solve(J.T,N))*(dd@dd)/d**2)
        errors.extend([abs(real-expected),abs(finite-real),np.linalg.norm(dd-D)])
        for uv in np.eye(3):
            _,gp=f.read(x+1.e-7*uv,1);_,gm=f.read(x-1.e-7*uv,1)
            errors.append(np.max(abs((gp-gm)/2.e-7-H@uv)))
    if max(errors)>3.e-6:raise ArithmeticError(("The full fixed chord, normal rotation or Hessian failed",errors))
    return list(map(float,errors))


def candidates(patch,hard,record,r,target):
    fs=[];data=[];cover=asymmetric.Cover(hard)
    P,Q,N,sg,names=stable.witness_arrays(record)
    tests=[w for row in record['near'] for w in row['signed'] if w is not None]+[row['witness'] for row in record['far'] if row['witness'] is not None]
    vals=2*sg*np.einsum('ni,ni->n',N,Q-P)/np.sum((Q-P)**2,axis=1)
    def add(f,kind,i):
        vertical=f.C[2]-f.height_extent
        clearance=cover.lower(f.C,f.r+.004)-f.r
        if vertical<=.052 or clearance<=.001:return
        fs.append(f);data.append(dict(kind=kind,index=int(i),label=names[i],curvature=float(vals[i]),radius=f.r,
                                      bottom=float(vertical),cap_clearance=float(clearance)))
    for i in np.argsort(-vals):
        if vals[i]<1/r-.12:break
        pp=P[i].copy();qq=Q[i].copy();nn=N[i].copy();w=tests[i]
        if w['source'][2]!=w['target'][2]:continue
        if pp[2]<0:pp*=stable.FLIP;qq*=stable.FLIP;nn*=stable.FLIP
        D=qq-pp;d=np.linalg.norm(D)
        if d<.0014 or d>.060:continue
        nn/=np.linalg.norm(nn);v=D-(nn@D)*nn;h=np.linalg.norm(v)
        if h<.0007:continue
        v/=h
        if w['source'][0]>=0:
            for radius in (.51*d,.78*d,.97*d):add(Tilt(pp,nn,v,radius),'source_tilt',i)
        if w['source'][0]<0 or w['target'][0]<0:continue
        C=(pp+qq)/2;lam=.65;tau=.4;a=1.03*h/(2*lam)
        for br,fr in ((1.55,.30),(2.2,.53),(3.4,.29),(2.6,.85)):
            R=max(.004,fr*d,abs(nn@D)/(2*tau)*1.02)
            f=flat.CoreStrip(C,nn,v,a,br*a,R,lam,tau)
            if f.chord_in_core(pp,qq):add(f,'midpoint',i)
    # Curvature rows cover the actual thin neighborhoods of the measured endpoints.
    more,why=asymmetric.fields(patch,hard,record,r,target)
    for f,w in zip(more,why):
        if w[0]=='curvature':
            fs.append(f);data.append(dict(kind='ring_bend',address=w))
    return fs,data
