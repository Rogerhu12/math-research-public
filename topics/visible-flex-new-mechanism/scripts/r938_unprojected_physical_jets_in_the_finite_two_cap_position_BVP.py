#!/usr/bin/env python3
"""Enrich the measured full cap with its actual physical first three spatial jets.

Input is the completed finite run, including its frozen physical parameters,
certified numerical entry receipt and actual checkpoint. No two-parameter
root search or old entry decision is repeated. The raw physical radial IVP
is reconstructed once to evaluate the missing non-spline basis functions.
"""
import argparse
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
import time
import numpy as np
from scipy.integrate import solve_ivp, OdeSolution
from scipy.integrate._ivp.rk import Dop853DenseOutput
from scipy.interpolate import CubicSpline, BSpline

import r938_nonlinear_two_cap_XYZ_with_the_true_developable_middle_belt as core
pair=core.pair; flat=core.flat
PI=np.pi
SOURCE='396a558473573b3a6d1503b5504311c0e6f9554d433392457caea367a1abc14b'
STATE='91b6e0946c5766bb5b6fd61d2db7de12764532c40e49349fc802bef67b8e6265'


class DenseCache:
    """Lossless numeric storage for the actual DOP853 dense polynomials."""
    def __init__(self,path,source,identity,prior=None,sha=None):
        self.path=path; self.identity=np.asarray(identity,dtype=np.float64)
        self.data=dict(identity=self.identity,receipt=np.array(SOURCE),controls=np.array(STATE),
                       edges=source.all_edges.copy(),format_version=np.array(1))
        self.restored=prior is not None
        if self.restored:
            if not sha or hashlib.sha256(Path(prior).read_bytes()).hexdigest()!=sha:
                raise ValueError('wrong dense physical field artifact')
            with np.load(prior,allow_pickle=False) as ar:
                if str(ar['receipt'])!=SOURCE or str(ar['controls'])!=STATE or int(ar['format_version'])!=1:
                    raise ValueError('different physical-field source identity')
                if not np.array_equal(ar['identity'],self.identity):
                    raise ValueError('different exact finite material or bending coefficients')
                if ar['edges'].shape!=source.all_edges.shape or max(abs(ar['edges']-source.all_edges))>4e-14:
                    raise ValueError('different physical segments for archived dense polynomials')
                self.data={k:ar[k].copy() for k in ar.files}
    def put(self,key,sol):
        self.data[key+'_ts']=np.asarray(sol.ts)
        self.data[key+'_y']=np.stack([s.y_old for s in sol.interpolants])
        self.data[key+'_F']=np.stack([s.F for s in sol.interpolants])
    def get(self,key):
        ts=self.data[key+'_ts']; ys=self.data[key+'_y']; coeff=self.data[key+'_F']
        return OdeSolution(ts,[Dop853DenseOutput(l,r,y,f) for l,r,y,f in zip(ts[:-1],ts[1:],ys,coeff)])
    def save(self):
        tmp=self.path.with_name(self.path.stem+'.tmp.npz')
        np.savez_compressed(tmp,**self.data); tmp.replace(self.path)
        return dict(name=self.path.name,sha256=hashlib.sha256(self.path.read_bytes()).hexdigest(),
                    restored=self.restored,dense_segments=sum(key.endswith('_ts') for key in self.data),
                    scipy_interpolant='Dop853DenseOutput(t_old,t,y_old,F), scalar Fourier fields available everywhere')


def raw_model(src,profile,sign,a,c4,f4,c6,f6,f3,cache):
    u=2*PI*np.arange(21)/21
    ac=c4+sign*a*f4; fc=sign*f4
    if cache.restored:
        path=[(st,w,angle,cache.get('shape'+str(i))) for i,(st,w,angle,_) in enumerate(src.parts)]
        d=src.disk; last=cache.data['shape_last']; info=json.loads(str(cache.data['shape_report']))
    else:
        info,path,last,d=pair.third(src.label,profile,src.q,src.v,6e-13,ac,fc,sign*a*f3,sign*f3,c6+sign*a*f6,sign*f6,keep=True)
        for i,(_,_,_,sol) in enumerate(path): cache.put('shape'+str(i),sol)
        cache.data['shape_report']=np.array(json.dumps(info)); cache.data['shape_last']=last.copy()
    y,xx,vv=core.initial_jets(u,sign*a,c4,f4,c6,f6,f3)
    er=np.column_stack((np.cos(u),np.sin(u),0*u)); e=np.column_stack((-np.sin(u),np.cos(u),0*u)); ez=0*e; ez[:,2]=1
    co=[np.cos(k*u)[:,None] for k in (2,4,6)]; sn=[np.sin(k*u)[:,None] for k in (2,4,6)]; cross=np.cross
    def frames(s,T):
        w1,w2,w3,x1,x2,x3=s.reshape(6,-1,3)
        u1=cross(w1,T); u2=cross(w2,T)+cross(w1,u1)/2
        return [u1,u2,cross(w3,T)+(cross(w1,u2)+2*cross(w2,u1))/3]
    def evolve(s,b,F):
        m,nn,n0,m4,n4,m32,n32,m36,n36=F; w1,w2=s.reshape(6,-1,3)[:2]
        T=-np.cos(b)*er+np.sin(b)*ez
        B1=-nn*co[0]*e+m*sn[0]*T; B2=-(n0+n4*co[1])*e+m4*sn[1]*T
        B3=-(n32*co[0]+n36*co[2])*e+(m32*sn[0]+m36*sn[2])*T
        return np.stack([B1,B2+cross(w1,B1)/2,B3+2*cross(w1,B2)/3+cross(w2,B1)/3+cross(w1,cross(w1,B1))/6,
                         *frames(s,T)]).ravel()
    seg=[]
    for i,(start,w,angle,sol) in enumerate(path):
        def geometry(x,angle=angle,sol=sol):
            b,n=angle(x); b=b[0]; n=n[0]; data=sol(x); p=data[0]; sy=np.sin(b); z=data[1:16]
            _,e2,_,l,m,nn,l0,n0,l4,m4,n4,*_=pair.jet.shape(p,-np.cos(b),sy,n,z[:10])
            e6=(-m*m4-l*n4/2-nn*l4/2)*p/sy; aa,ff,c,j=data[16:]
            return b,n,(m,nn,n0,m4,n4,ff/(2*p*p),e2-n*aa/sy**2,j/(6*p*p),e6-n*c/sy**2)
        def rhs(x,s):
            b,n,F=geometry(x); return w*evolve(s,b,F)
        key='physical'+str(i)
        if cache.restored: dense=cache.get(key); final_state=cache.data[key+'_terminal']
        else:
            eq=solve_ivp(rhs,(0.,1.),y,method='DOP853',rtol=1.5e-12,atol=3e-13,max_step=1/8,dense_output=True)
            if not eq.success: raise ValueError(eq.message)
            dense=eq.sol; cache.put(key,dense); final_state=eq.y[:,-1].copy(); cache.data[key+'_terminal']=final_state
        seg.append((start,start+w,lambda t,st=start,w=w,f=dense,g=geometry:(f((t-st)/w),*g((t-st)/w)))); y=final_state
    ad=last[1]; bd=last[3]; aa,ff,aa6,ff6=last[16:]; R=np.tan(d/2)
    c0=(ad*bd/8-ad**3/32)/R**6; c1=-ad**3/(48*R**6)
    make=lambda A,B:np.polynomial.polynomial.polymul(np.polynomial.polynomial.polymul([1,1],[A,B]),[c0,c1])
    plus=make(3,1); minus=make(1,3)
    def polargeom(x):
        r=d-x; rho=np.tan(r/2); r2=rho*rho; g=(1+r2)**2/4; pd=-np.cos(r)
        l=ad*g/R**2; m=-l; n0=-((pd*l+m)**2-(pd*l-m)**2/3)/8+l*l
        l4=bd*r2*g/R**4; l6=aa6*rho**4*g/R**6
        dp=8*r2*sum(c*r2**i/(6+2*i) for i,c in enumerate(plus))
        dm=(ff-2*aa)/R**2-8*sum(c*(R**(2+2*i)-rho**(2+2*i))/(2+2*i) for i,c in enumerate(minus))
        l32=g*(dp-dm)/4; m32=g*(dp+dm)/4; n32=r2*(1+r2)**4*(c0+c1*r2)-l32
        return r,1.,(m,-l,n0,-l4,-l4,m32,n32,-l6,-l6)
    def sphere(x,s):
        b,n,F=polargeom(x); return evolve(s,b,F)
    if cache.restored: diskdense=cache.get('disk')
    else:
        eq=solve_ivp(sphere,(0.,d),y,method='DOP853',rtol=1.5e-12,atol=3e-13,max_step=d/22,dense_output=True)
        if not eq.success: raise ValueError(eq.message)
        diskdense=eq.sol; cache.put('disk',diskdense)
    seg.append((src.polar,src.end,lambda t:(diskdense(t-src.polar),*polargeom(t-src.polar)))); ends=[s[1] for s in seg]
    trace=[]
    for Xb,Vb in zip(xx,vv):
        traces=[]
        for z in (Xb,Vb,0*Vb):
            cf=np.fft.rfft(z,axis=0)/len(u); cf[1:]*=2; traces.append(cf)
        trace.append(traces)
    def eval_point(t,side=None):
        i=min(np.searchsorted(ends,t),len(seg)-1) if side is None else side; s,b,n,F=seg[i][2](t)
        m,nn,n0,m4,n4,m32,n32,m36,n36=F
        T=-np.cos(b)*er+np.sin(b)*ez; N=-np.sin(b)*er-np.cos(b)*ez
        Ns=[N,*frames(s,N)]; numbers=[n,nn*co[0],n0+n4*co[1],n32*co[0]+n36*co[2]]
        TT=[sum(numbers[b]*Ns[k-b] for b in range(k+1)) for k in (1,2,3)]
        X=s.reshape(6,-1,3)[3:]
        # axis 0: X, Xt, Xtt; axis 1: first, second and third time coefficient.
        out=np.stack([X,frames(s,T),TT]); coeff=np.fft.rfft(out,axis=2)/len(u); coeff[:,:,1:]*=2
        return coeff
    return eval_point,trace,info,len(seg)


class PhysicalFields:
    def __init__(self,src,profile,sign,a,c4,f4,c6,f6,f3,cache):
        self.src=src; self.evaluate,self.trace,self.ode,nseg=raw_model(src,profile,sign,a,c4,f4,c6,f6,f3,cache)
        self.at_pole=self.evaluate(src.end); self.cache={}
        self.seam_difference=self.evaluate(src.polar,nseg-2)-self.evaluate(src.polar,nseg-1)
        self.seam_jet_mismatch=np.max(abs(self.seam_difference),axis=(2,3)).tolist()
        modes=np.arange(self.at_pole.shape[2])
        self.forbidden=self.at_pole.copy()
        self.forbidden[0,:,modes==0]=0
        self.forbidden[1,:,modes==1]=0
        self.forbidden[2,:,(modes==0)|(modes==2)]=0
        self.forbidden[1]*=-1; self.forbidden[2]*=.5
        self.pole_corrections=np.max(abs(self.forbidden),axis=(2,3)).tolist()
    def coefficients(self,t):
        arr=np.asarray(t,float); key=arr.tobytes()
        if key in self.cache: return self.cache[key]
        tab=np.stack([self.evaluate(float(x)) for x in arr])
        # A C2 polar Fourier field permits only k=0 in its constant term,
        # k=1 in the linear term and k=0,2 in its quadratic term.
        r=self.src.end-arr; q=np.clip((r-.03)/.03,0,1)
        f=1-q**3*(10-15*q+6*q*q); fd=-30*q*q*(1-q)**2/.03
        fdd=-60*q*(1-q)*(1-2*q)/.03**2
        r=r[:,None,None,None]; f=f[:,None,None,None]; fd=fd[:,None,None,None]; fdd=fdd[:,None,None,None]
        a,b,c=self.forbidden; poly=a+r*b+r*r*c; deriv=b+2*r*c
        corr=np.stack((f*poly,-fd*poly-f*deriv,fdd*poly+2*fd*deriv+2*f*c),axis=1)
        fixed=tab-corr
        # Match the one-sided physical Cartesian jets at the approximate Robin root.
        l=arr-self.src.polar; q=np.clip((l-.01)/.03,0,1)
        phi=(1-q**3*(10-15*q+6*q*q))*(l>0); dphi=-30*q*q*(1-q)**2/.03
        ddphi=-60*q*(1-q)*(1-2*q)/.03**2
        t=l[:,None,None,None]; phi=phi[:,None,None,None]; dphi=dphi[:,None,None,None]; ddphi=ddphi[:,None,None,None]
        x,v,acc=self.seam_difference; y=x+t*v+.5*t*t*acc; yd=v+t*acc
        fixed+=np.stack((phi*y,dphi*y+phi*yd,ddphi*y+2*dphi*yd+phi*acc),axis=1)
        # Every angular input is a trigonometric polynomial of degree at most 7;
        # discard the measured numerical tail and report it independently.
        tail=float(np.max(abs(fixed[:,:,:,8:])))
        result=(fixed[:,:,:,:8],np.max(abs(corr),axis=(0,3,4)).tolist(),tail)
        if len(self.cache)<100: self.cache[key]=result
        return result
    def derivative_fields(self,t,u):
        c,correction,tail=self.coefficients(t); modes=np.arange(c.shape[3]); phase=np.exp(1j*modes[:,None]*u)
        p=self.src.values(t)[0][:,None,None,None]
        def evaluate(z):
            return np.einsum('tjkc,ku->tjuc',z,phase,optimize=True).real
        X,T,TT=c[:,0],c[:,1],c[:,2]; ik=1j*modes[None,None,:,None]
        return [evaluate(X),evaluate(X*ik)/p,evaluate(T),evaluate(X*ik**2)/p**2,
                evaluate(T*ik)/p,evaluate(TT)],correction,tail
    def enrichments(self,t,u):
        fields,correction,tail=self.derivative_fields(t,u); ref=core.reference(self.src,t,u)
        g=SimpleNamespace(t=t,u=u,src=self.src,ref=ref)
        for j,tr in enumerate(self.trace):
            lifted=core.baseline(g,tr)
            for i,out in enumerate(fields): out[:,j]-=lifted[i].reshape(ref[i].shape)-ref[i]
        return fields,correction,tail


class Enriched:
    def __init__(self,original,templates,scales):
        self.base=original; self.src=original.src; self.templates=templates; self.scales=np.asarray(scales)
        self.extra=6; self.widths=[x+self.extra for x in original.widths]; self.total=sum(self.widths)
        self.knots=original.knots
    def matrices(self,t,u):
        mats=self.base.matrices(t,u); F,_,_=self.templates.enrichments(t,u)
        x=(self.src.end-t)/self.src.end; w=x*x; dt=-2*x/self.src.end; ddt=2/self.src.end**2
        w=w[:,None,None,None]; dt=dt[:,None,None,None]; scale=self.scales[None,:,None,None]
        # The first copy is exactly the full measured spatial jet. The second
        # allows an even radial modulation without changing seam jets or polar regularity.
        M=[w*F[0],w*F[1],w*F[2]+dt*F[0],w*F[3],w*F[4]+dt*F[1],w*F[5]+2*dt*F[2]+ddt*F[0]]
        for axis in range(3):
            for i in range(6):
                def columns(y): return np.moveaxis((y/scale)[:,:,:,axis],1,2).reshape(len(t)*len(u),3)
                mats[axis][i]=np.column_stack((mats[axis][i],columns(F[i]),columns(M[i])))
        return mats
    def expand(self,old):
        out=[]; at=0
        for w in self.base.widths: out.extend((old[at:at+w],np.zeros(self.extra))); at+=w
        return np.concatenate(out)
    def fractions(self):
        out=np.zeros((3,self.total)); start=0
        for orig,extra in zip(self.base.widths,self.widths):
            out[:,start+orig:start+orig+3]=np.diag(self.scales); start+=extra
        return out
    def positions(self,t,u,tr,c):
        old=[]; new=[]; ix=0
        for w in self.base.widths:
            old.append(c[ix:ix+w]); new.append(c[ix+w:ix+w+6]); ix+=w+6
        X=core.direct_positions(self.base,t,u,tr,np.concatenate(old)); F,_,_=self.templates.enrichments(t,u)
        x=((self.src.end-t)/self.src.end)**2
        for ax,a in enumerate(new):
            coeff=np.stack([a[:3]+v*a[3:] for v in x])/self.scales
            X[:,:,ax]+=np.einsum('tj,tju->tu',coeff,F[0][:,:,:,ax])
        return X


def audit(basis,sun):
    src=basis.src; t=core.sampling(src,81,True); u=2*PI*np.arange(29)/29; g=core.Grid(basis,t,u)
    fractions=basis.fractions()
    physical,change,tail=basis.templates.derivative_fields(t,u); unit=[]
    for j,c in enumerate(fractions):
        baseline=core.baseline(g,basis.templates.trace[j]); calc=g.values(baseline,c)
        errs=[]
        for i in range(6):
            actual=calc[i].reshape(g.ref[i].shape)-g.ref[i]
            errs.append(float(np.max(abs(actual-physical[i][:,j]))))
        unit.append(errs)
    # Independently differentiate the actual position template at interior,
    # spherical and both physical C2 interface types. Report the errors for each order.
    t=np.unique(np.r_[np.linspace(.015,src.end-.01,15),src.all_edges[1:-1],src.end-.002]); u=2*PI*np.arange(13)/13
    corefields,_,_=basis.templates.derivative_fields(t,u); refin=[]
    for eps in (1.2e-5,4e-6,1.4e-6):
        p=src.values(t)[0][:,None,None,None]
        Ph=lambda t,u:basis.templates.derivative_fields(t,u)[0][0]
        du=(Ph(t,u+eps)-Ph(t,u-eps))/(2*eps*p)
        dt=(Ph(t+eps,u)-Ph(t-eps,u))/(2*eps)
        dif=[]
        for j in range(3):
            dif.append([float(np.max(abs(du[:,j]-corefields[1][:,j]))),
                        float(np.max(abs(dt[:,j]-corefields[2][:,j])))])
        refin.append(dict(step=eps,raw_Xu_Xt_errors=dif))
    return dict(max_reconstruction_error_X_U_T_UU_UT_TT=unit,max_polar_X_T_TT_corrections=change,
                max_residual_harmonic_above_seven=tail,raw_forbidden_pole_coefficients=basis.templates.pole_corrections,
                independent_raw_position_derivatives=refin)


def finite_differences(basis,trace,c):
    src=basis.src; t=np.unique(np.r_[np.linspace(.01,src.end-.01,16),src.all_edges[1:-1],src.end-.002])
    u=2*PI*np.arange(15)/15; p=src.values(t)[0]; exact=core.Grid(basis,t,u)
    values=exact.values(core.baseline(exact,trace),c); stats=[]
    for step in (2e-5,6e-6,2e-6):
        du=(basis.positions(t,u+step,trace,c)-basis.positions(t,u-step,trace,c))/(2*step*p[:,None,None])
        dt=(basis.positions(t+step,u,trace,c)-basis.positions(t-step,u,trace,c))/(2*step)
        U=values[1].reshape(du.shape); T=values[2].reshape(dt.shape)
        stats.append(dict(step=step,independent_Gram=[float(np.max(abs(core.dot(z,w)-v))) for z,w,v in
                    ((du,du,1),(du,dt,0),(dt,dt,1))],Xu_Xt_agreement=[float(np.max(abs(du-U))),float(np.max(abs(dt-T)))]))
    return stats



def aligned_rms(P,X,weights):
    w=weights/np.sum(weights); P=P-np.sum(w[:,None]*P,axis=0); X=X-np.sum(w[:,None]*X,axis=0)
    C=(P*w[:,None]).T@X; U,sigma,Vt=np.linalg.svd(C)
    # O(3) includes reflections, so there is no determinant correction.
    diag=np.maximum(0.,np.sum(w*(core.dot(P,P)+core.dot(X,X)))-2*sum(sigma))
    qr=U@Vt; resid=P@qr-X
    stable=float(np.sqrt(np.sum(w*core.dot(resid,resid))))
    # The rank-one triangle bound for the off-diagonal covariance is independent
    # of the numerical singular vectors and is sharp in the D2-registered axes.
    signs=np.where(np.diag(C)>=0,1.,-1.)
    ds=P*signs-X; off=C-np.diag(np.diag(C))
    lower2=np.sum(w*core.dot(ds,ds))-2*np.sum(abs(off))
    round_margin=64*np.finfo(float).eps*len(w)*(1+max(np.max(abs(P)),np.max(abs(X)))**2)
    return dict(singular_values=sigma.tolist(),orthogonal_determinant=float(np.linalg.det(qr)),
        rms_svd_trace=float(np.sqrt(diag)),rms_from_aligned_residual=stable,
        diagonal_triangle_lower=float(np.sqrt(max(0.,lower2-round_margin))))


def measured(grids,belt,s,x,chords,Dmax):
    n,m=[g.basis.total for g in grids]; cs=[x[:n],x[n:n+m]]
    data,stats=belt.data(s,x[-4:],chords); ans=dict(belt=stats,caps=[])
    actual=[]; original=[]; weights=[]; ids=[]; Psel=[]; Xsel=[]; cloud=[]; normals=[]
    for name,sgn,g,tr,coeff in zip(('upper','lower'),(1,-1),grids,data,cs):
        vals=g.values(core.baseline(g,tr),coeff); X,U,T,H,J,L=vals
        a,b,c,N,ar,l,k,nn=core.fields(vals); det=np.maximum(a*c-b*b,1e-20)
        trace=(c*l-2*b*k+a*nn)/det; K=(l*nn-k*k)/det
        cur=(abs(trace)+np.sqrt(np.maximum(0.,trace**2-4*K)))/2; it=int(np.argmax(cur))
        gr=np.stack((abs(a-1),abs(b),abs(c-1)))
        ans['caps'].append(dict(Gram=list(map(float,gr.max(axis=1))),max_metric=float(gr.max()),
            actual_principal_abs_max=float(cur[it]),curvature_location=[float(g.t[it//len(g.u)]),float(g.u[it%len(g.u)])],
            signed_area_min=float(ar.min()),min_upper_height=float(X[:,2].min()),max_surface_height=float(X[:,2].max())))
        Q=np.array([1.,1.,sgn]); shape=g.ref[0].shape
        A=X.reshape(shape)*Q; P=g.ref[0]*Q; actual.append(A.reshape(-1,3)); original.append(P.reshape(-1,3))
        delta=np.r_[np.diff(g.t)[:1]/2,(g.t[2:]-g.t[:-2])/2,np.diff(g.t)[-1:]/2]
        weights.extend(np.repeat(g.src.values(g.t)[0]*delta,len(g.u)))
        ti=np.unique(np.linspace(0,len(g.t)-1,min(len(g.t),19),dtype=int))
        ui=np.unique(np.linspace(0,len(g.u)-1,min(len(g.u),24),dtype=int))
        Psel.append(P[ti][:,ui].reshape(-1,3)); Xsel.append(A[ti][:,ui].reshape(-1,3))
        ids.extend([[name,float(g.t[i]),float(g.u[j])] for i in ti for j in ui])
        if chords:
            ri=np.unique(np.linspace(0,len(g.t)-1,min(len(g.t),32),dtype=int))
            ai=np.unique(np.linspace(0,len(g.u)-1,min(len(g.u),44),dtype=int))
            cloud.append(A[ri][:,ai].reshape(-1,3)); normals.append((N.reshape(shape)[ri][:,ai]*Q).reshape(-1,3))
    ans['max_Gram']=max(q['max_metric'] for q in ans['caps'])
    ans['actual_principal_abs_max']=max(stats['max_belt_principal'],*(q['actual_principal_abs_max'] for q in ans['caps']))
    P=np.vstack(original); A=np.vstack(actual); w=np.asarray(weights)
    rms=[aligned_rms(P,A,np.ones(len(P))),aligned_rms(P,A,w)]
    P=np.vstack(Psel); A=np.vstack(Xsel); change=0.; diam=0.; cp=[0,0]; dp=[0,0]
    for off in range(0,len(P),96):
        Pdist=core.norm(P[off:off+96,None]-P[None]); Adist=core.norm(A[off:off+96,None]-A[None])
        spread=abs(Adist-Pdist); i,j=np.unravel_index(np.argmax(spread),spread.shape)
        if spread[i,j]>change: change=float(spread[i,j]); cp=[off+i,j]
        i,j=np.unravel_index(np.argmax(Adist),Adist.shape)
        if Adist[i,j]>diam: diam=float(Adist[i,j]); dp=[off+i,j]
    mat=max(change/2,*(v['rms_svd_trace'] for v in rms))
    ans['marked_amplitude']=dict(fixed_cap_labels=len(actual[0])+len(actual[1]),exact_formula='min squared RMS=sum centered variances minus twice sum of all three singular values',
       uniform_and_reference_area_weights=rms,largest_selected_chord_change=change,chord_labels=[ids[i] for i in cp],
       selected_chord_half_lower=change/2,combined_lower=mat,combined_lower_over_Dupper=mat/Dmax,
       selected_image_diameter=diam,diameter_labels=[ids[i] for i in dp],
       image_Hausdorff_lower_from_diameter=max(0.,diam-Dmax)/2,image_Hausdorff_lower_over_Dupper=max(0.,diam-Dmax)/(2*Dmax))
    if chords:
        cloud.append(belt.last_cloud[0]); normals.append(belt.last_cloud[1]); A=np.vstack(cloud); N=np.vstack(normals); best=np.inf
        for i in range(0,len(A),96):
            d=A[None]-A[i:i+96,None]; ss=np.einsum('ijk,ijk->ij',d,d); dn=2*abs(np.einsum('ijk,ik->ij',d,N[i:i+96]))
            ok=(ss>1e-12)&(dn>1e-12)
            if np.any(ok): best=min(best,float(np.min(ss[ok]/dn[ok])))
        ans['sampled_whole_surface_normal_chord']=best
    return ans

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--finite-summary',required=True); ap.add_argument('--finite-state',required=True)
    ap.add_argument('--output',default='r938_actual_jet_enriched_positions.json')
    ap.add_argument('--state-dir',default='r938_actual_jet_enriched_states')
    ap.add_argument('--iterations',type=int,default=11)
    ap.add_argument('--physical-cache'); ap.add_argument('--physical-cache-sha256')
    args=ap.parse_args(); start=time.perf_counter_ns()
    raw=Path(args.finite_summary).read_bytes(); fr=Path(args.finite_state).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=SOURCE or hashlib.sha256(fr).hexdigest()!=STATE:
        raise ValueError('frozen physical cap receipt or state mismatch')
    prev=json.loads(raw)
    if prev['checkpoint']['sha256']!=STATE or prev.get('status')!='finite position BVP completed':
        raise ValueError('original finite checkpoint incomplete')
    accepted=next(e for e in prev['entry_trials'] if e.get('accepted'))
    rows=[np.array(v) for v in accepted['rows']]; betas=accepted['beta']; tags=accepted['labels']
    a=accepted['half_width']; c4,f4,c6,f6,f3=accepted['centre_coefficients']; Dmax=accepted['D_upper']; bound=10/Dmax
    if not np.array_equal(rows[0],rows[1]) or betas[0]!=betas[1] or tags!=['two','two'] or f4 or f6 or f3:
        raise ValueError('receipt is not the accepted symmetric physical cap pair')
    dest=Path(args.state_dir); dest.mkdir(exist_ok=True,parents=True); out=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  original_summary=SOURCE,original_controls=STATE,new_entry_searches=0,parameters=rows[0].tolist(),beta=betas[0],
                  waist_coefficients=[c4,f4,c6,f6,f3],D_upper=Dmax,training=[],fixed_evaluation=[],independent=[])
    flat.save(args.output,out)
    flat.old.he.geometry('short-wide'); pr=flat.old.he.IntegratedProfile(720)
    src=core.Source(tags[0],pr,rows[0],betas[0],a); original=core.Basis(src,7,7)
    if any(accepted[k]!=prev[k] for k in ('rows','labels','beta','half_width','centre_coefficients','D_upper')):
        raise ValueError('frozen accepted material does not equal the completed finite run')
    with np.load(args.finite_state,allow_pickle=False) as saved:
        oldtime=saved['time'].copy(); oldCO=saved['coefficients'].copy(); oldJ=saved['projected_jets'].copy()
        kuz=saved['upper_knots'].copy(); klz=saved['lower_knots'].copy()
    identity=[*rows[0],betas[0],a,c4,f4,c6,f6,f3]
    cache=DenseCache(dest/'physical_shape_and_XYZ_dense.npz',src,identity,args.physical_cache,args.physical_cache_sha256)
    gen=original.knots.copy()
    have_same_shape=(kuz.shape==gen.shape)
    out['restored_basis_identity']=dict(input_knots_hex=[float(v).hex() for v in kuz],
        lower_input_knots_hex=[float(v).hex() for v in klz],regenerated_knots_hex=[float(v).hex() for v in gen],lower_equals_upper=np.array_equal(kuz,klz),
        radial=7,angular_order=7,coefficient_shape=list(oldCO.shape),projected_jet_shape=list(oldJ.shape),
        maximum_knot_difference=float(np.max(abs(kuz-gen))) if have_same_shape else None,
        maximum_knot_ULPs=int(np.max(abs(kuz.view(np.int64)-gen.view(np.int64)))) if have_same_shape else None,
        source_edges=src.all_edges.tolist(),source_seam_radius_error=src.seam_error,
        saved_source_seam_radius_error=accepted['source_seam_errors'],physical_coefficients_input=identity)
    flat.save(args.output,out)
    field=PhysicalFields(src,pr,1.,a,c4,f4,c6,f6,f3,cache)
    out['physical_field_archive']=cache.save(); flat.save(args.output,out)
    report=out['restored_basis_identity']
    if not have_same_shape or not np.array_equal(kuz,klz) or not np.all(np.isfinite(kuz)) or not np.all(np.diff(kuz)>=0):
        raise ValueError('archived radial structure or symmetric material differs; inspect restored_basis_identity')
    gridknots=set(np.linspace(0.,1.,8)); structural=np.array([x in gridknots for x in gen])
    if (not np.array_equal(gen[structural],kuz[structural]) or max(abs(gen-kuz))>4e-14
            or max(abs(src.seam_error-np.asarray(accepted['source_seam_errors'])))>4e-14
            or oldCO.shape!=(len(oldtime),2*original.total+4) or oldJ.shape!=(3,2*original.total+4)):
        raise ValueError('fixed material, radial B-spline layout or coefficient dimensions differ; see restored_basis_identity')
    # B-spline breakpoints are numerical basis data. Rebuild the two original coefficient
    # maps with every stored binary64 knot, including source-dependent internal knots.
    original.knots=kuz
    original.spline=BSpline(kuz,np.eye(len(kuz)-4),3)
    out['restored_basis_identity']['active_knots_bitwise_equal_checkpoint']=np.array_equal(original.spline.t,kuz)
    belt=core.Belt(a,c4,f4,c6,f6,f3)
    if not np.array_equal(rows[0],rows[1]): raise ValueError('signed reflection assumption')
    t=core.sampling(src,96,True); un=2*PI*np.arange(23)/23
    F,_,_=field.enrichments(t,un)
    scales=np.array([max(1.,*(float(np.max(abs(v[:,j]))) for v in F[:3])) for j in range(3)])
    basis=Enriched(original,field,scales); out.update(unprojected_field_scales=scales.tolist(),
           forbidden_pole_shape=field.pole_corrections,spherical_C2_seam_correction=field.seam_jet_mismatch,
           physical_enrichment_audit=audit(basis,pr))
    flat.save(args.output,out)
    n=original.total; nn=basis.total
    def expand(y):
        return np.r_[basis.expand(y[:n]),basis.expand(y[n:2*n]),y[-4:]]
    spl=CubicSpline(oldtime,oldCO,axis=0,bc_type=((1,belt.c*oldJ[0]),(2,oldJ[0]*0)))
    def restore(s):
        if s>=oldtime[1]: return spl(s)
        t=s/oldtime[1]; w=t**4*(35-84*t+70*t*t-20*t**3); aa=belt.c*s
        jet=aa*oldJ[0]+aa**2*oldJ[1]+aa**3*oldJ[2]
        return jet+w*(spl(s)-jet)
    one=basis.fractions(); J=np.column_stack((one,one,np.zeros((3,4))))
    def anchor(s,lim=1.):
        # The first three derivatives at the origin are identical for every positive limit.
        b=belt.c*s; scale=max(scales[i]**(1/(i+1)) for i in range(3))
        q=b/(1+(b*scale/lim)**4)**.25
        return q*J[0]+q**2*J[1]+q**3*J[2],np.array([q,q*q,q**3])
    def grids(nu,rad,extra=False):
        gg=core.Grid(basis,core.sampling(src,rad,extra),2*PI*np.arange(nu)/nu); return [gg,gg]
    coarse=grids(28,25); medium=grids(40,40)
    gg=medium[0]; og=core.Grid(original,gg.t,gg.u)
    # Exact embedding of the complete previous finite checkpoint into the enlarged space.
    rec=[]
    for s in (0.,.125,.5,1.):
        v=restore(s); z=expand(v); views,_=belt.data(s,v[-4:]); dif=[]; rel=[]
        for i,(b0,b1) in enumerate(zip((v[:n],v[n:2*n]),(z[:nn],z[nn:2*nn]))):
            b=core.baseline(gg,views[i]); values=gg.values(b,b1); prior=og.values(b,b0)
            dif.append([float(np.max(abs(x-y))) for x,y in zip(values,prior)])
            rel.append([float(np.max(abs(x-y))/(1+np.max(abs(y)))) for x,y in zip(values,prior)])
        rec.append(dict(s=s,upper_lower_X_U_T_UU_UT_TT=dif,relative=rel))
    out['old_state_reproduction']=rec; flat.save(args.output,out)
    if max(np.max(r['relative']) for r in rec)>5e-11:
        raise ValueError('full six-derivative original checkpoint embedding did not reproduce')
    core.outer_system.bound=bound; times=np.unique(np.r_[oldtime,.00005,.00015,.0004,.0008,.0015,.003,.0075,.022,.05,.095])
    coeff=[]; micro=[]
    for j,s in enumerate(times):
        s=float(s); prior=restore(s); inherited=expand(prior)
        if j==0: x=np.zeros(2*nn+4); hist=[]; hist2=[]; origin='actual reference'
        else:
            candidates=[('entire restored solution',inherited),('previous enriched state',coeff[-1])]
            for lim in (.4,1.,2.):
                raw,ww=anchor(s,lim); candidates.append(('raw three-jet '+str(lim),raw))
                candidates.append(('replace projected part '+str(lim),inherited+raw-expand(ww@oldJ)))
            step=s-times[j-1]; rawprev=anchor(times[j-1])[0]
            candidates.append(('raw plus previous corrections',coeff[-1]+anchor(s)[0]-rawprev))
            if j>=2: candidates.append(('previous secant',coeff[-1]+min(1.45,step/(times[j-1]-times[j-2]))*(coeff[-1]-coeff[-2])))
            chosen=None; minsc=np.inf
            for name,val in candidates:
                val=val.copy()
                if s==1.: val[-4:]=0.
                try: r=core.outer_system(coarse,belt,s,[val[:nn],val[nn:2*nn]],val[-4:],False)[0]
                except ValueError: continue
                sc=float(r@r)
                if sc<minsc: minsc=sc; chosen=val; origin=name
            if chosen is None: raise ValueError('no eligible retained finite state')
            # Micro-amplitude validation explicitly distinguishes exact physical predictor and optimized continuation.
            if s<=.0126:
                raw,ww=anchor(s,2.); det=core.physical_checks(medium,belt,s,raw,False)
                micro.append(dict(s=s,raw_three_field=det,normalized_time_coefficients=ww.tolist()))
            x,hist=core.optimize(coarse,belt,s,chosen,bound,args.iterations)
            x,hist2=core.optimize(medium,belt,s,x,bound,max(4,args.iterations//2))
        coeff.append(x); rec=dict(s=s,seed=origin,outer=hist,inner=hist2,actual=core.physical_checks(medium,belt,s,x,False))
        out['training'].append(rec); out['raw_microscopic_trials']=micro
        file=dest/'fixed_true_jet_enriched_controls.npz'
        np.savez_compressed(file,time=times[:len(coeff)],coefficients=np.stack(coeff),exact_enrichment=J,scales=scales,
                            knots=basis.knots,parameters=rows[0],beta=betas[0])
        out['checkpoint']=dict(name=file.name,sha256=hashlib.sha256(file.read_bytes()).hexdigest())
        out['elapsed_ns']=time.perf_counter_ns()-start; flat.save(args.output,out)
        print(json.dumps(dict(s=s,seed=origin,gram=rec['actual']['max_Gram'],curvature=rec['actual']['actual_principal_abs_max'])),flush=True)
    sp=CubicSpline(times,np.stack(coeff),axis=0,bc_type=((1,belt.c*J[0]),(2,J[0]*0)))
    def clock(s):
        if s>=times[1]: return sp(s)
        t=s/times[1]; w=t**4*(35-84*t+70*t*t-20*t**3); a=belt.c*s
        pj=a*J[0]+a*a*J[1]+a**3*J[2]
        return pj+w*(sp(s)-pj)
    ts=np.unique(np.r_[times,(times[:-1]+times[1:])/2])
    for n0,nr in ((48,49),(72,73),(96,97)):
        check=grids(n0,nr,True); rec=dict(angle=n0,radial=len(check[0].t),rows=[])
        for s in ts:
            rec['rows'].append(dict(s=float(s),**measured(check,belt,float(s),clock(s),s in (0.,.125,.5,1.),Dmax)))
        out['fixed_evaluation'].append(rec); out['elapsed_ns']=time.perf_counter_ns()-start; flat.save(args.output,out)
    for s in (0.,.00015,.0008,.003,.0125,.125,.5,1.):
        x=clock(s); trace,_=belt.data(s,x[-4:])
        out['independent'].append(dict(s=s,caps=[finite_differences(basis,tr,c) for tr,c in zip(trace,(x[:nn],x[nn:2*nn]))]))
    out['status']='completed genuine spatial-jet-enriched finite fit'; out['elapsed_ns']=time.perf_counter_ns()-start; flat.save(args.output,out)


if __name__=='__main__':
    main()
