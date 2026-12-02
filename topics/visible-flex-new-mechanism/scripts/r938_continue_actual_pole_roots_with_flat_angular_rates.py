#!/usr/bin/env python3
"""Continue only the five actual 46890132095 sphere-mode roots into new physical shoulders.

The prior 3150-proposal scan is not repeated. The angular velocity of each
turn changes, with actual tail length recomputed from the radial closing
moment. The target may extend the saddle and its true minimum angle may go
below .11. Independent adaptive high-accuracy transfer and full infinitesimal
XYZ are run only on qualified new final choices. None is a finite flex.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import r938_poisson_waist_search_for_a_regular_true_spherical_first_mode as old

base=old.base; B=1/.235; DS=old.DSTAR; D=old.D
ACTUAL='56003f76c77a5bd6f369ff73bdeb44eacb929e1e6b478a85e9d4997f7e8b55f6'
NAMES=('degree','h','shelf','rise','fall','power','j')
DQ,DW=np.polynomial.legendre.leggauss(32); DQ=(DQ+1)/2; DW=DW/2


def pos(x,deg,a,b,d,L):
    C=1/(1-a*d/(d+1)-b/2)
    y=np.clip(x/a,0,1); z=np.clip((1-x)/b,0,1)
    mid=C*(a/(d+1)+x-a)
    s=np.where(x<a,C*a*y**(d+1)/(d+1),np.where(x>1-b,1-C*b*z*z/2,mid))
    f=np.where(x<a,C*y**d,np.where(x>1-b,C*z,C))
    return (1-L)*old.beta_cdf(x,deg)+L*s,(1-L)*old.beta_pdf(x,deg)+L*f


def neg(x,j,L):
    c=1+1/(2*j); y=2*x-1; d=c*(1-y**(2*j))
    s=c*(x-(y**(2*j+1)+1)/(2*(2*j+1)))
    return (1-L)*old.signed_angle(x)+L*s,(1-L)*6*x*(1-x)+L*d


def lengths(pc,par,v,L):
    deg,h,shelf,a,b,d,j=par.T; h=.125+L*(h-.125); shelf=L*shelf
    v1=v[:,None]; A=v1+(DS-v1)*neg(DQ,j[:,None],L)[0]
    ps=pc+h*(np.cos(A)@DW)+shelf*np.cos(v); mean=np.zeros(len(v))
    for lo,hi in ((0*a,a),(a,1-b),(1-b,1+0*b)):
        width=hi-lo; x=lo[:,None]+width[:,None]*DQ
        S,_=pos(x,deg[:,None],a[:,None],b[:,None],d[:,None],L)
        mean+=width*(np.sin((np.pi/2-v1)*S)@DW)
    T=(1-ps)/mean
    if np.any(T<=0): raise ValueError('proposed source has no positive turning length')
    return T,h,shelf


def segment(x,par,v,T,h,L,name):
    deg,_,_,a,b,d,j=par.T
    if name=='positive':
        S,f=pos(x,deg,a,b,d,L); return np.pi/2-(np.pi/2-v)*S,(np.pi/2-v)*f/T
    if name=='negative':
        S,f=neg(x,j,L); return v+(DS-v)*S,-(DS-v)*f/h
    return v,np.zeros_like(v)


def shoot(pc,P,v,L,steps,inner):
    T,h,shelf=lengths(pc,P,v,L); p=np.ones(len(v)); z=np.full(len(v),.1175)
    a=np.ones(len(v)); f=np.zeros(len(v)); bounds=np.hypot(p,z)
    for name,width,N in (('positive',T,steps),('shelf',shelf,8),('negative',h,max(12,steps//2))):
        dt=width/N
        for i in range(N):
            ang,cur=segment((i+.5)/N,P,v,T,h,L,name)
            q=np.cos(ang); sy=np.sin(ang); pm=p-.5*dt*q
            A=sy/pm**2; F=4*pm*cur/sy**2; K=A*F
            theta=np.sqrt(abs(K))*dt
            co=np.where(K>=0,np.cosh(theta),np.cos(theta))
            si=np.where(K>=0,np.sinh(theta),np.sin(theta))/np.maximum(theta,1e-24); si=np.where(theta<1e-12,1,si)
            a,f=co*a+dt*si*A*f,co*f+dt*si*F*a
            z+=dt*sy; p-=dt*q; bounds=np.maximum(bounds,np.hypot(p,z))
    y=inner@np.stack((a,f)); R=y[1]+2*y[0]
    deg,_,_,rise,fall,d,j=P.T
    C=1/(1-rise*d/(d+1)-fall/2)
    arg=(deg-1)/(deg+1)
    upper=np.maximum((np.pi/2-v)*((1-L)*old.beta_pdf(arg,deg)+L*C)/T,
                     (DS-v)*((1-L)*1.5+L*(1+1/(2*j)))/h)
    upperball=np.maximum(bounds,1.040+np.maximum(0,z-.8385))
    return R,y,T,upper,upperball


def envelope(pc,P,v,sub=1024):
    # Riemann enclosures use monotonicity of each true direction, including
    # an interval for the radial-closure definition of T. Elementary trig
    # evaluated in floating point is not a directed-rounding existence proof.
    T,h,shelf=lengths(pc,P,v,1.)
    x=np.linspace(0,1,sub+1); vals=[]
    for name in ('positive','negative'):
        q=[]; sz=[]
        for t in x:
            b,_=segment(t,P,v,T,h,1.,name); q.append(np.cos(b)); sz.append(np.sin(b))
        vals.append((np.stack(q),np.stack(sz)))
    Qp,Zp=vals[0]; Qn,Zn=vals[1]
    lower=lambda a:np.minimum(a[:-1],a[1:]); upper=lambda a:np.maximum(a[:-1],a[1:])
    sslo=pc+h*np.mean(lower(Qn),axis=0)+shelf*np.cos(v)
    sshi=pc+h*np.mean(upper(Qn),axis=0)+shelf*np.cos(v)
    tlo=(1-sshi)/np.mean(upper(Qp),axis=0); thi=(1-sslo)/np.mean(lower(Qp),axis=0)
    pp=np.ones(len(v)); zz=np.full(len(v),.1175); rad=np.hypot(pp,zz)
    for q,sy,mn,mx in ((Qp,Zp,tlo,thi),(np.stack((np.cos(v),np.cos(v))),np.stack((np.sin(v),np.sin(v))),shelf,shelf),
                         (Qn,Zn,h,h)):
        for ql,zu in zip(lower(q),upper(sy)):
            zz+=mx*zu/(len(q)-1); rad=np.maximum(rad,np.hypot(pp,zz)); pp-=mn*ql/(len(q)-1)
    rad=np.maximum(rad,1.040+np.maximum(0,zz-.8385))
    deg,_,_,r,f,d,j=P.T; C=1/(1-r*d/(d+1)-f/2)
    cur=np.maximum((np.pi/2-v)*C/tlo,(DS-v)*(1+1/(2*j))/h)
    weak=B/(2*.938)-(np.pi/2-v)*C/(B*r**2*tlo**3)
    return tlo,thi,rad,cur,weak


def scalar_geom(row,v,x,name):
    deg,h,shelf,a,b,d,j=row
    if name=='positive':
        s,f=pos(x,deg,a,b,d,1.); return np.pi/2-(np.pi/2-v)*s,(np.pi/2-v)*f
    if name=='negative':
        s,f=neg(x,j,1.); return v+(DS-v)*s,-(DS-v)*f
    return v,0.


def adaptive(profile,inner,row,v,rtol=2e-11,k=2,want_field=False):
    pc=float(profile.p(profile.outer)); T,h,shelf=lengths(pc,row[None],np.array([v]),1.)
    T=float(T[0]); h=float(h[0]); shelf=float(shelf[0])
    if want_field:
        u=2*np.pi*np.arange(17)/17; c=np.cos(u); su=np.sin(u)
        er=np.column_stack((c,su,0*c)); e=np.column_stack((-su,c,0*c)); ez=0*er; ez[:,2]=1
        wo=base.old.oval(1.,1025); uu=2*np.pi*np.arange(1025)/1025
        C=float(2*np.mean(-np.sum(wo[3]*wo[2],axis=1)*np.cos(2*uu)))
        ww=C*np.sin(2*u)[:,None]*ez/2; xp=C*np.column_stack((np.cos(3*u)/3+c,-su+np.sin(3*u)/3,0*c))/4
        y=np.r_[1.,.1175,1.,0.,ww.ravel(),xp.ravel()]
    else:
        y=np.array([1.,.1175,1.,0.])
    def velocity(y,b,n):
        p,z,a,f=y[:4]; sy=np.sin(b); co=np.cos(b)
        dy=[-co,sy,sy*f/p**2,k*k*p*n*a/sy**2]
        if not want_field: return np.array(dy)
        T=-co*er+sy*ez
        dl=a/(p*sy); dm=f/(2*p*p); dn=-n*p*dl/sy
        wt=C*(-dn*np.cos(2*u)[:,None]*e+dm*np.sin(2*u)[:,None]*T)
        w=y[4:4+3*len(u)].reshape(-1,3)
        return np.r_[dy,wt.ravel(),np.cross(w,T).ravel()]
    def advance(f,x0,x1,dt):
        nonlocal y
        if x1<=x0: return
        iv=solve_ivp(f,(x0,x1),y,method='DOP853',rtol=rtol,atol=rtol*1e-2,
                     max_step=(x1-x0)/max(2,dt),dense_output=False)
        if not iv.success: raise ValueError(iv.message)
        y=iv.y[:,-1]
    for name,L,knots in (('positive',T,[0.,row[3],1-row[4],1.]),('shelf',shelf,[0.,1.]),('negative',h,[0.,1.])):
        if L==0: continue
        def rhs(x,y):
            beta,count=scalar_geom(row,v,x,name)
            return L*velocity(y,beta,count/L)
        for x0,x1 in zip(knots[:-1],knots[1:]): advance(rhs,x0,x1,6)
    if not want_field:
        y1=inner@y[2:4]
        return float(y1[1]+k*y1[0]),float(y1[0]),float(y[0]-pc)
    # The actual old sphere shoulder is crossed in its own physical intervals.
    edges=np.unique(np.r_[D,profile.outer,profile.edges[(profile.edges>D)&(profile.edges<profile.outer)]])[::-1]
    for high,low in zip(edges[:-1],edges[1:]):
        def deep(x,y):
            beta,n=profile.angle(high-x)
            return velocity(y,beta,n)
        advance(deep,0.,high-low,6)
    a0,f0=y[2:4]; seam=f0+2*a0; rho=np.tan(D/2)
    def regular(x,y):
        r=D-x; b=np.sin(r); co=np.cos(r); T=-co*er+b*ez
        dl=a0/(rho*rho*(1+co)**2); dm=-dl; dn=-dl
        wt=C*(-dn*np.cos(2*u)[:,None]*e+dm*np.sin(2*u)[:,None]*T)
        w=y[4:4+3*len(u)].reshape(-1,3); aa=a0*(np.tan(r/2)/rho)**2
        # Exact regular disk derivatives also have finite limits at r=0.
        ad=-2*aa/b if abs(b)>1e-15 else 0.
        return np.r_[[-co,b,ad,-2*ad],wt.ravel(),np.cross(w,T).ravel()]
    y[3]=-2*y[2]
    ys=solve_ivp(regular,(0.,D),y,method='DOP853',rtol=rtol,atol=rtol*1e-2,
                 dense_output=True,max_step=D/20)
    if not ys.success: raise ValueError(ys.message)
    pole=ys.y[:,-1][4+3*len(u):].reshape(-1,3)
    checks=[]
    for r in (.35,.15,.05,.01,.002):
        zz=ys.sol(D-r); w=zz[4:4+3*len(u)].reshape(-1,3); dx=zz[4+3*len(u):].reshape(-1,3)
        T=-np.cos(r)*er+np.sin(r)*ez; dT=np.cross(w,T)
        U=base.deriv(dx,1)/np.sin(r); mismatch=U-np.cross(w,e)
        gram=[np.max(abs(2*np.sum(U*e,axis=1))),np.max(abs(np.sum(U*T,axis=1)+np.sum(e*dT,axis=1))),
              np.max(abs(2*np.sum(T*dT,axis=1)))]
        checks.append(dict(r=r,linear_gram=list(map(float,gram)),angular_field=float(np.max(np.linalg.norm(mismatch,axis=1)))))
    return dict(sphere_A=float(a0),sphere_flux=float(f0),regular_seam_residual=float(seam),
                pole_position_spread=float(np.max(np.linalg.norm(pole-pole.mean(axis=0),axis=1))),
                exact_waist_cos2=C,independent_positive_sphere_radii=checks)


def save(path,data):
    path=Path(path); tmp=path.with_suffix(path.suffix+'.tmp')
    tmp.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
    tmp.replace(path)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--previous-summary',required=True)
    ap.add_argument('--output',default='r938_flat_rate_mode_continuation.json')
    ap.add_argument('--state-dir',default='r938_flat_rate_mode_states')
    ap.add_argument('--validate',type=int,default=5)
    args=ap.parse_args(); now=time.perf_counter_ns()
    inp=Path(args.previous_summary); raw=inp.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=ACTUAL: raise ValueError('actual root summary checksum differs')
    source=json.loads(raw); roots=[r for r in source['refined'] if r['root_refinement'][-1]['root'] is not None]
    if len(roots)!=5: raise ValueError('expected five actual continued roots')
    old.he.geometry('short-wide'); prof=old.he.IntegratedProfile(720); pc=float(prof.p(prof.outer))
    inner,_=old.fixed_inner(prof,2); one,_=old.fixed_inner(prof,1)
    dest=Path(args.state_dir); dest.mkdir(exist_ok=True,parents=True)
    rows=[]; beta=[]; ancestry=[]
    for r in roots:
        if r['h']!=.125 or r['shelf']!=0: raise ValueError('unexpected parent geometry')
        for h in (.125,.145,.17,.2):
            for rise,fall,d in ((.72,.08,2),(.82,.06,2),(.90,.04,2),(.82,.05,3)):
                for sh in ((0.,.02) if rise==.82 and d==2 else (0.,)):
                    for j in (2,4):
                        rows.append([r['degree'],h,sh,rise,fall,d,j])
                        beta.append(r['root_refinement'][-1]['root']); ancestry.append(r['degree'])
    P=np.asarray(rows,float); center=np.asarray(beta,float); ids=np.arange(len(P))
    report=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),previous_summary_sha256=ACTUAL,
                inherited_roots=[dict(degree=r['degree'],beta=r['root_refinement'][-1]['root']) for r in roots],
                names=list(NAMES),route_count=len(P),cone_seam_radius=pc,stages=[],validated=[],
                classification='floating source enclosures and true linear compatibility; no finite motion or rigorous ODE root claimed')
    save(args.output,report)
    offsets=np.array([-.105,-.062,-.033,-.016,0,.016,.033,.062,.105])
    for L in (.25,.50,.75,1.):
        ang=np.clip(center[:,None]+offsets,.018,.546); trial=np.repeat(P,len(offsets),axis=0)
        R=shoot(pc,trial,ang.ravel(),L,72,inner)[0].reshape(ang.shape)
        lo=[]; hi=[]; rlo=[]; keep=[]
        for i in range(len(P)):
            jj=np.flatnonzero((R[i,1:]*R[i,:-1]<=0)&(ang[i,1:]>ang[i,:-1]))
            if len(jj):
                j=jj[np.argmin(abs(.5*(ang[i,jj]+ang[i,jj+1])-center[i]))]
                keep.append(i); lo.append(ang[i,j]); hi.append(ang[i,j+1]); rlo.append(R[i,j])
        keep=np.asarray(keep,dtype=int); dropped=np.setdiff1d(np.arange(len(P)),keep)
        rec=dict(homotopy=L,enter=len(P),reached=len(keep),lost_ids=ids[dropped].tolist())
        P=P[keep]; ids=ids[keep]; lo=np.array(lo); hi=np.array(hi); rlo=np.array(rlo)
        if len(keep):
            for _ in range(13):
                mid=.5*(lo+hi); rr=shoot(pc,P,mid,L,72,inner)[0]; left=rr*rlo<=0
                hi=np.where(left,mid,hi); lo=np.where(left,lo,mid); rlo=np.where(left,rlo,rr)
        center=.5*(lo+hi); state=dest/('stage_%02d.npz'%int(100*L))
        np.savez_compressed(state,ids=ids,parameters=P,root=center,bracket=np.stack((lo,hi)))
        rec.update(state=state.name,sha256=hashlib.sha256(state.read_bytes()).hexdigest())
        if len(center): rec['beta_range']=[float(center.min()),float(center.max())]
        report['stages'].append(rec); save(args.output,report)
        print(json.dumps(rec),flush=True)
        if not len(keep): break
    if not len(center):
        report['elapsed_ns']=time.perf_counter_ns()-now; save(args.output,report); return
    # The degree is an ancestral homotopy coordinate. At L=1 it drops out of the actual geometry.
    groups={}
    for i,(rr,c) in enumerate(zip(P,center)):
        key=tuple(rr[1:])+(round(float(c),4),)
        groups.setdefault(key,[]).append(i)
    chosen=[vv[0] for vv in groups.values()]; lineages=[[int(ancestry[ids[j]]) for j in vv] for vv in groups.values()]
    P=P[chosen]; center=center[chosen]
    tlo,thi,rad,cur,weak=envelope(pc,P,center); cur=np.maximum(cur,max(1.,1/pc))
    diam=2*rad; relative=.1*diam*cur; macro=.718175/diam
    strong=(cur<B)&(diam<2.35)&(macro>=.3); actual=(relative<1)&(macro>=.3)
    recs=[]
    for i,row in enumerate(P):
        recs.append(dict(parameters=dict(zip(NAMES,map(float,row))),ancestors=lineages[i],beta=float(center[i]),
                         T_range=[float(tlo[i]),float(thi[i])],D_upper=float(diam[i]),curvature_upper=float(cur[i]),
                         source_curvature_times_tenth_D=float(relative[i]),macro_lower=float(macro[i]),
                         positive_window_sufficient_margin_at_B=float(weak[i]),strong_R235=bool(strong[i]),
                         target_scale_bounds=bool(actual[i])))
    report.update(distinct_final_inputs=len(P),below_previous_min_beta=int(np.sum(center<.11)),
                  strong_initial_bounds=int(sum(strong)),target_initial_bounds=int(sum(actual)),final_choices=recs)
    save(args.output,report)
    ranking=sorted(range(len(P)),key=lambda i:(not actual[i],not strong[i],weak[i]<0,
                   max(0.,relative[i]-1)+max(0.,.3-macro[i]),relative[i],-weak[i]))
    for i in ranking[:max(0,args.validate)]:
        row=P[i]; cc=float(center[i]); result=dict(index=i,geometry=recs[i]); report['validated'].append(result)
        def ev(x,tol=3e-10): return adaptive(prof,inner,row,float(x),tol)[0]
        pair=None
        for delta in (.003,.009,.025,.06):
            l=max(.012,cc-delta); r=min(.549,cc+delta); rl=ev(l); rr=ev(r)
            if rl*rr<=0:
                pair=(l,r); result['adaptive_signs']=[l,rl,r,rr]; break
        if pair is None:
            result['status']='adaptive sign bracket lost'; save(args.output,report); continue
        sequence=[]
        for tol in (2e-8,3e-10,5e-12):
            x=brentq(lambda a:ev(a,tol),*pair,xtol=5e-14)
            sequence.append(dict(rtol=tol,beta=float(x),residual=ev(x,tol)))
        result['refined_roots']=sequence; result['same_fixed_beta']=[]
        for tol in (2e-8,3e-10,5e-12):
            rr,aa,pp=adaptive(prof,inner,row,x,tol)
            result['same_fixed_beta'].append(dict(rtol=tol,residual=rr,sphere_A=aa,radial_closure_error=pp))
        r1,a1,_=adaptive(prof,one,row,x,5e-12,k=1)
        result['k1_exact_control_errors']=[float(a1-1/np.sin(D)),float(r1-a1-1/np.tan(D))]
        w=envelope(pc,row[None],np.array([x]),sub=4096)
        dc=2*float(w[2][0]); kap=max(float(w[3][0]),1/pc,1.); mod=.718175/dc
        result['fixed_refined_source']=dict(beta=float(x),T_range=[float(w[0][0]),float(w[1][0])],
                   D_upper=dc,curvature_upper=kap,macro_lower=mod,source_curvature_times_tenth_D=.1*dc*kap,
                   positive_window_sufficient_margin_at_B=float(w[4][0]),strong_R235=bool(kap<B and dc<2.35),
                   target_scale_bounds=bool(.1*dc*kap<1 and mod>=.3))
        result['full_spatial_fields']=[dict(rtol=tol,**adaptive(prof,inner,row,x,tol,want_field=True)) for tol in (2e-8,7e-11)]
        data=result['full_spatial_fields'][-1]
        result['polar_holomorphic_first_derivative']=-data['exact_waist_cos2']*data['sphere_A']/np.tan(D/2)**2
        result['status']='real full infinitesimal primitive tested'
        report['elapsed_ns']=time.perf_counter_ns()-now; save(args.output,report)
        print(json.dumps(dict(index=i,refined=result['fixed_refined_source'],q1=result['polar_holomorphic_first_derivative'],
                              pole_spread=data['pole_position_spread'],source_error=result['k1_exact_control_errors'])),flush=True)
    report['elapsed_ns']=time.perf_counter_ns()-now; save(args.output,report)


if __name__=='__main__':
    main()
