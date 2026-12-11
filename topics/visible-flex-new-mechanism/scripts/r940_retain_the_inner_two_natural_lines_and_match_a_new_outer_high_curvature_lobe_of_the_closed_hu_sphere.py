"""Two real slope lobes with the unchanged inner modes and a newly matched outer flat port."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import quad,solve_ivp


def mod(name,path):
    import importlib.util
    s=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


def changed_geometry(rad,P):
    x=-.75
    r,v=rad._basis(x)@rad.coeff;q,c=rad.core_normal(x)
    base=P.normal(P.BASE);s=3.4;d=.001;p=.815
    peak=p-s*d*(.5-2*P.primitive(.5));early=base+s*d/2
    # Increasing local length points from the outer weak line toward the retained core.
    late=q+d*(s+c)/2
    lengths=np.array([d,(peak-early)/s,d,(peak-late)/s,d])
    start=float(r+sum(lengths));st=start-np.r_[0.,np.cumsum(lengths)[:-1]]
    def normal(i,t):
        if i==0:w=base+s*d*P.primitive(t);der=s*P.smooth(t)
        elif i==1:w=early+s*lengths[i]*t;der=s
        elif i==2:w=peak+s*d*(t-2*P.primitive(t));der=s*(1-2*P.smooth(t))
        elif i==3:w=peak-s*lengths[i]*t;der=-s
        else:w=late+d*(-s*t+(s-c)*P.primitive(t));der=-s+(s-c)*P.smooth(t)
        return w,-der
    return float(r),float(v),x,(st,-lengths,normal)


def strong_outer(P,start,x,r,v,mode,tol,collect=False):
    positions,widths,Q=start
    _,_,state=P.core(x,r,v,mode);samples=[]
    for i in reversed(range(len(widths))):
        small=P.BASE**.25 if i==0 else 1.
        span=math.log1p(1/small)
        def body(y,z,raw=False):
            t=small*math.expm1(y);dt=small*math.exp(y)
            q,q1=Q(i,t);rr=positions[i]+widths[i]*t;dr=widths[i]*dt
            w=q/math.sqrt(1-q*q);wp=q1/(1-q*q)**1.5
            f,p=z
            if raw:return [rr,q,q1,w*(p-mode*f)/(mode-1),f,p/rr,-w*p/rr,wp/w*(mode*f-p)/rr,-wp*mode*f/rr]
            dy=dr/rr;dl=dr*q1/(q*(1-q*q))
            return [dy*p,dy*p+dl*(mode*f-p)]
        sol=solve_ivp(body,(span,0),state,method='DOP853',rtol=tol,atol=tol*1e-3,
                      max_step=span/36,dense_output=collect)
        if not sol.success:raise RuntimeError(sol.message)
        if collect:
            for y in np.linspace(0,span,141):samples.append(body(y,sol.sol(y),True))
        state=sol.y[:,-1]
    return state,samples


def price(rad,P,outer,rc):
    breaks=sorted(set([0.,P.A,rad.a,rad.l,rc,P.R,*rad.g[0][0],*outer[0]]))
    def slope(r):
        if r<rad.a:return rad.weak_slope(r,0)[0]
        if r<rad.l:return rad.slope(r)[0]
        if r<=rc:return rad.core_at(float(r))[1]
        if r>outer[0][0]:return 0. # Below 1e-49 absolute on the new weak connector.
        starts,widths,n=outer;i=np.searchsorted(-starts,-r,side='right')-1;i=max(0,min(i,len(widths)-1))
        # starts are descending; the active segment satisfies start[i+1]<r<=start[i].
        q,_=n(i,(r-starts[i])/widths[i]);return q/math.sqrt(1-q*q)
    def piece(fn,a,b):
        if b<=a:return 0.
        x=[a]+[p for p in breaks if a<p<b]+[b]
        return sum(quad(fn,s,t,epsabs=3e-12,epsrel=1e-10)[0] for s,t in zip(x,x[1:]))
    E=piece(lambda r:math.hypot(1,slope(r))-1,0,P.R)
    H=piece(slope,0,P.R)
    def lens(r):
        s=r+piece(lambda a:math.hypot(1,slope(a))-1,0,r)
        def integrand(t):
            b=math.sqrt(max(0,1-(r/t)**2));w=slope(t)
            return w*w*b/(math.hypot(1,w*b)+1)
        d=math.sqrt(P.R**2-r*r);ex=piece(integrand,r,P.R)
        return s,math.sqrt(2*d*ex+ex*ex+1e-6*(d+ex)**2)
    # A lower value of the old necessary-test upper bound is diagnostic only.
    r=np.linspace(.20,.49,71);sk=np.array([lens(float(t)) for t in r])
    tests=[]
    for t in np.linspace(0,1,61):
        s,k=sk.T
        u=np.maximum(0,np.minimum(np.minimum(2*s+2*(1-t)*E,2*k+2*t*E),2*t*s+2*(1-t)*k))
        tests.append((float(np.max(u)),float(t),float(r[np.argmax(u)])))
    return dict(truncated_core_radius=rc,new_strong_end=float(outer[0][0]),
                reference_graph_height=H,full_meridian_excess=E,old_tangent_lens_price=min(tests),
                reference_depth=.72,reference_diameter_cap=.58+math.hypot(2.122,.72),
                new_outer_weak_numerical_allowance=1e-49)


def match_outer(P,outer,x,r,v,out):
    from scipy.optimize import least_squares
    import itertools
    c=np.array([6.67064907105616,6.586050836904425,-9.263213215883358,
                8.248024084133396,-1.1341947704328765,8.302071714362421])
    length=math.log(outer[0][0]/P.RIGHT);width=-2**-42
    targets=[];natural=[];core={}
    for m in [4,9]:
        st,rows=strong_outer(P,outer,x,r,v,m,3e-13,True)
        b=st/np.linalg.norm(st);targets.append(np.array([-b[1],b[0]]));natural.append(P.tail(m,1,5))
        tab=np.asarray(rows);core[str(m)]=dict(target=b.tolist(),
            second_peak=float(np.max(abs(tab[:,7:9]))),position_peak=float(np.max(abs(tab[:,3:5]))))
        np.savez_compressed(out/('new-outer-high-lobe-j%d.npz'%math.isqrt(m)),samples=tab,target=st)
    def calc(c,grad=False):
        obs=[]
        for m,a,b in zip([4,9],natural,targets):
            if grad:obs.append(b@P.flow(c,length,a,m,width,True)[1])
            else:obs.append(b@P.flow(c,length,a,m,width))
        return np.asarray(obs)
    j=calc(c,True)
    cols=list(max(itertools.combinations(range(6),2),key=lambda z:abs(np.linalg.det(j[:,list(z)]))))
    def complete(z):
        p=c.copy();p[cols]=z;return p
    z=least_squares(lambda z:calc(complete(z)),c[cols],
                    jac=lambda z:calc(complete(z),True)[:,cols],xtol=2e-15,ftol=2e-15,gtol=2e-15)
    c[cols]=z.x
    def direct(c,steps):
        return np.array([b@P.true_flow(c,length,a,m,width,steps) for m,a,b in zip([4,9],natural,targets)])
    j=calc(c,True)[:,cols]
    for _ in range(4):
        dy=direct(c,5)
        if np.max(abs(dy))<3e-13:break
        c[cols]-=np.linalg.solve(j,dy)
    err=direct(c,13)
    jfd=np.stack([(direct(c+np.eye(6)[i]*2e-7,4)-direct(c-np.eye(6)[i]*2e-7,4))/4e-7 for i in cols],axis=1)
    rec=dict(profiles=c.tolist(),normalized_true_residual=err.tolist(),controlled_columns=cols,
             singular_values=np.linalg.svd(jfd,compute_uv=False).tolist(),core=core,
             full_smooth_finite_difference=jfd.tolist(),analytic_jacobian=j.tolist(),log_length=length,
             signed_actual_transition=width)
    (out/'new-high-lobe-complete-mode-matches.json').write_text(json.dumps(rec,indent=2))
    if np.max(abs(err))>1e-9 or rec['singular_values'][-1]<1e-5:
        raise ArithmeticError('The new actual smooth outer pair failed its independent solve.')
    return rec

def main(fpath,ppath,primitive_path,out):
    F=mod('finite_cap_base',fpath);P=mod('mode_base',ppath);C=mod('position_primitive',primitive_path)
    rad=C.consistent_radial(F,P);rc,vc,x,outer=changed_geometry(rad,P)
    result=price(rad,P,outer,rc)
    print('NEW COMMON DOUBLE LOBE',json.dumps(result),flush=True)
    (out/'two-lobe-physical-reference.json').write_text(json.dumps(result,indent=2))
    if not (result['reference_graph_height']<.71 and outer[0][0]<P.RIGHT):
        raise ValueError('A complete shell/port could not be installed at this depth.')
    pair=match_outer(P,outer,x,rc,vc,out)
    print('NEW OUTER TWO LINE RETURN',json.dumps(dict(c=pair['profiles'],residual=pair['normalized_true_residual'],
          sv=pair['singular_values'],columns=pair['controlled_columns'],core=pair['core'])),flush=True)


if __name__=='__main__':
    f,p,c,o=map(Path,sys.argv[1:]);o.mkdir(parents=True,exist_ok=True);main(f,p,c,o)
