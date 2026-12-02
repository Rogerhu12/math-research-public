#!/usr/bin/env python3
"""Tune a real regular k=2 cap root against its independent cubic Wronskian.

Input is an actual flat-rate continuation receipt; geometry is fixed for every
reported set of jets. The k=4 correction is the physical waist acceleration.
Releasing that acceleration preserves the marked oval endpoint by a time cutoff.
No diagnostic is presented as a finite isometric path.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import r938_continue_actual_pole_roots_with_flat_angular_rates as flat

D=flat.D
RHO=np.tan(D/2)
G=2*np.pi


def shape(p,pd,sy,n,y):
    a,f,b,g,c,j=y[:6]
    l0=sy/p
    l=a/(p*sy); m=f/(2*p*p); nn=-n*l/l0
    l20=((pd*l+m)**2-(pd*l-m)**2/3)/(8*l0) # A20/σp = p/σ times the bracket
    n20=-n*l20/l0+(m*m-l*nn)/(2*l0)
    E4=(-m*m-l*nn)/(2*l0)
    l4=b/(p*sy); m4=g/(4*p*p); n4=-n*l4/l0+E4
    lh=c/(p*sy); mh=j/(4*p*p); nh=-n*lh/l0
    ep=(m*m4-l*(n20+n4/2)-nn*(l20+l4/2))/l0
    eh=(m*mh-(l*nh+nn*lh)/2)/l0
    return E4,ep,eh,l,m,nn,l20,n20,l4,m4,n4,lh,mh,nh


def deriv(p,beta,n,y):
    sy=np.sin(beta); pd=-np.cos(beta)
    a,f,b,g,c,j,a6,f6,ip,ih=y
    e4,ep,eh=shape(p,pd,sy,n,y)[:3]
    w=4*p*a+sy*pd*f
    U=sy/p**2; V=p*n/sy**2
    return np.stack((U*f,4*V*a,U*g+sy*pd*e4,16*V*b-16*p*e4,
                     U*j,16*V*c,U*f6,36*V*a6,w*ep,w*eh))


def disk(ad,bd,order):
    # Regular k2 and k4 power laws on the actual disk. Angular derivatives
    # remain regular and this quadrature does not project through the pole.
    nodes,weights=np.polynomial.legendre.leggauss(order)
    rr=(D*(nodes+1)/2)[:,None]; p=np.sin(rr); pd=-np.cos(rr); rho=np.tan(rr/2)/RHO
    a=rho**2*ad; f=-2*a; b=rho**4*bd; g=-4*b; zero=0*b
    y=np.stack((a,f,b,g,zero,zero))
    e4,ep,_=shape(p,pd,p,1.,y)[:3]; value=(4*p*a+p*pd*f)*ep
    return D/2*np.sum(weights[:,None]*value,axis=0)


def finish(y):
    a,f,b,g,c,j,a6,f6,ip,ih=y
    R2=f+2*a; R4h=j+4*c; R4p=g+4*b
    with np.errstate(divide='ignore',invalid='ignore'):
        a4=-R4p/R4h; end4=b+a4*c
        ringI=ip+a4*ih
        dI=disk(a,end4,32)
    return dict(regular2=R2,homogeneous4=R4h,particular4=R4p,waist4=a4,
                homogeneous6=f6+6*a6,A2=a,A4=end4,annulus_cubic=ringI,
                disk_cubic=dI,cubic=ringI+dI)


def batch(profile,P,v,N):
    pc=float(profile.p(profile.outer)); T,h,shelf=flat.lengths(pc,P,v,1.)
    p=np.ones(len(v)); y=np.zeros((10,len(v))); y[[0,4,6]]=1
    def advance(t0,t1,sections,angles):
        nonlocal y,p
        dt=(t1-t0)/sections
        for i in range(sections):
            t=t0+i*dt
            b,n=angles(t); k1=deriv(p,b,n,y); p1=-np.cos(b)
            b,n=angles(t+dt/2); k2=deriv(p+dt*p1/2,b,n,y+dt*k1/2); p2=-np.cos(b)
            k3=deriv(p+dt*p2/2,b,n,y+dt*k2/2)
            b,n=angles(t+dt); k4=deriv(p+dt*p2,b,n,y+dt*k3); p4=-np.cos(b)
            y+=dt*(k1+2*k2+2*k3+k4)/6
            p+=dt*(p1+4*p2+p4)/6
    # Shared normalized intervals physically differ between candidates.
    for name,width in (('positive',T),('shelf',shelf),('negative',h)):
        edges=(np.zeros(len(v)),P[:,3],1-P[:,4],np.ones(len(v))) if name=='positive' else (np.zeros(len(v)),np.ones(len(v)))
        for la,lb in zip(edges[:-1],edges[1:]):
            def bet(t):
                x=np.divide(t,width,out=np.zeros_like(t),where=width>0)
                return flat.segment(x,P,v,T,h,1.,name)
            advance(la*width,lb*width,max(6,N//(3 if name=='positive' else (2 if name=='negative' else 12))),bet)
    p_err=p-pc
    edges=np.unique(np.r_[D,profile.outer,profile.edges[(profile.edges>D)&(profile.edges<profile.outer)]])[::-1]
    for hi,lo in zip(edges[:-1],edges[1:]):
        def just(t):
            return profile.angle(float(hi-t))
        advance(0.,hi-lo,max(6,N//6),just)
    ans=finish(y); ans['radius_transfer_error']=p_err
    return ans


def exact(profile,row,v,rtol=8e-11,keep=False):
    pc=float(profile.p(profile.outer)); wi=flat.lengths(pc,row[None],np.array([v]),1.)
    y=np.zeros(11); y[0]=1.; y[[1,5,7]]=1.
    trajectory=[]
    def step(lo,hi,bn,length):
        nonlocal y
        if hi<=lo or length==0: return
        def rhs(t,z):
            b,n=bn(t)
            return length*np.r_[-np.cos(b),deriv(z[0],b,n,z[1:])]
        ode=solve_ivp(rhs,(lo,hi),y,method='DOP853',rtol=rtol,atol=rtol*1e-2,max_step=(hi-lo)/6,dense_output=keep)
        if not ode.success: raise ValueError(ode.message)
        if keep: trajectory.append((lo,hi,length,bn,ode.sol))
        y=ode.y[:,-1]
    for name,w in zip(('positive','shelf','negative'),(wi[0],wi[2],wi[1])):
        w=float(w[0]); knots=[0.,row[3],1-row[4],1.] if name=='positive' else [0.,1.]
        def bn(t,name=name,w=w):
            b,rate=flat.scalar_geom(row,v,t,name)
            return b,rate/w if w else 0.
        for a,b in zip(knots[:-1],knots[1:]): step(a,b,bn,w)
    radius_err=y[0]-pc
    edges=np.unique(np.r_[D,profile.outer,profile.edges[(profile.edges>D)&(profile.edges<profile.outer)]])[::-1]
    for hi,lo in zip(edges[:-1],edges[1:]):
        step(0.,hi-lo,lambda t,hi=hi:profile.angle(hi-t),1.)
    rr=finish(y[1:,None]); out={k:float(val[0]) for k,val in rr.items()}
    out['disk_quadrature_32_64_difference']=float(disk(out['A2'],out['A4'],64)[0]-out['disk_cubic'])
    out['radius_transfer_error']=float(radius_err)
    return (out,trajectory) if keep else out


def spatial(profile,row,v):
    sc,path=exact(profile,row,v,rtol=1e-11,keep=True)
    c4=sc['waist4']; u=G*np.arange(17)/17; cs=np.cos(u); sn=np.sin(u)
    er=np.column_stack((cs,sn,0*cs)); e=np.column_stack((-sn,cs,0*cs)); ez=0*er; ez[:,2]=1
    wk=np.fft.fftfreq(len(u),d=1/len(u)); wk[0]=1
    def primitive(f):
        fhat=np.fft.fft(f,axis=0); fhat[0]=0
        return np.fft.ifft(fhat/(1j*wk[:,None]),axis=0).real
    w1=.5*np.sin(2*u)[:,None]*ez; w2=c4*.25*np.sin(4*u)[:,None]*ez
    x1=primitive(np.cross(w1,e)); x2=primitive(np.cross(w2,e)+np.cross(w1,np.cross(w1,e))/2)
    state=np.stack((w1,w2,x1,x2)).ravel(); audits=[]
    def velocity(b,n,p,z,s):
        w1,w2,x1,x2=s.reshape(4,-1,3); sy=np.sin(b); pd=-np.cos(b); T=pd*er+sy*ez
        E4,ep,eh,l,m,nn,l20,n20,l4,m4,n4,lh,mh,nh=shape(p,pd,sy,n,z)
        m4+=c4*mh; n4+=c4*nh
        wt1=-nn*np.cos(2*u)[:,None]*e+m*np.sin(2*u)[:,None]*T
        wt2=-(n20+n4*np.cos(4*u))[:,None]*e+m4*np.sin(4*u)[:,None]*T+.5*np.cross(w1,wt1)
        return np.stack((wt1,wt2,np.cross(w1,T),np.cross(w2,T)+.5*np.cross(w1,np.cross(w1,T)))).ravel()
    def audit(state,p,b,t):
        w1,w2,x1,x2=state.reshape(4,-1,3); T=-np.cos(b)*er+np.sin(b)*ez
        du1=flat.base.deriv(x1,1)/p; du2=flat.base.deriv(x2,1)/p
        dt1=np.cross(w1,T); dt2=np.cross(w2,T)+.5*np.cross(w1,dt1)
        dot=lambda x,y:np.einsum('ij,ij->i',x,y)
        g1=[2*dot(du1,e),dot(du1,T)+dot(e,dt1),2*dot(dt1,T)]
        g2=[2*dot(du2,e)+dot(du1,du1),dot(du2,T)+dot(du1,dt1)+dot(e,dt2),2*dot(dt2,T)+dot(dt1,dt1)]
        audits.append(dict(where=t,first=[float(np.max(abs(z))) for z in g1],
                           second=[float(np.max(abs(z))) for z in g2]))
    for i,(lo,hi,length,bn,sol) in enumerate(path):
        def rhs(t,s):
            b,n=bn(t); f=sol(t)
            return length*velocity(b,n,f[0],f[1:],s)
        ode=solve_ivp(rhs,(lo,hi),state,rtol=3e-10,atol=3e-12,method='DOP853',max_step=(hi-lo)/8)
        if not ode.success: raise ValueError(ode.message)
        state=ode.y[:,-1]; audit(state,sol(hi)[0],bn(hi)[0],f'interval {i}')
    def ds(t,s):
        r=D-t; p=np.sin(r); pd=-np.cos(r); C=1+np.cos(r)
        l=sc['A2']/(RHO**2*C**2); m=-l; nn=-l
        l20=((pd*l+m)**2-(pd*l-m)**2/3)/8; n20=-l20+l*l
        l4=sc['A4']*np.tan(r/2)**2/(RHO**4*C**2); m4=-l4; n4=-l4
        w1,w2,_,_=s.reshape(4,-1,3); T=pd*er+p*ez
        wt1=-nn*np.cos(2*u)[:,None]*e+m*np.sin(2*u)[:,None]*T
        wt2=-(n20+n4*np.cos(4*u))[:,None]*e+m4*np.sin(4*u)[:,None]*T+.5*np.cross(w1,wt1)
        return np.stack((wt1,wt2,np.cross(w1,T),np.cross(w2,T)+.5*np.cross(w1,np.cross(w1,T)))).ravel()
    ode=solve_ivp(ds,(0.,D),state,rtol=4e-11,atol=4e-13,method='DOP853',max_step=D/20,dense_output=True)
    if not ode.success: raise ValueError(ode.message)
    for r in (.35,.15,.05,.01,.002): audit(ode.sol(D-r),np.sin(r),r,f'sphere r={r}')
    _,_,x1,x2=ode.y[:,-1].reshape(4,-1,3)
    spread=lambda x:float(np.max(np.linalg.norm(x-x.mean(axis=0),axis=1)))
    return dict(normalization='unit derivative of waist curvature cos(2u)',pole_first_spread=spread(x1),
                pole_second_spread=spread(x2),independent_Xu_gram_coefficients=audits)



def third_spatial(profile,row,v):
    sc,path=exact(profile,row,v,rtol=5e-12,keep=True)
    c4=sc['waist4']; ad=sc['A2']; bd=sc['A4']
    def terms(p,b,n,low):
        _,_,_,l,m,nn,l0,n0,l4,m4,n4,lh,mh,nh=shape(p,-np.cos(b),np.sin(b),n,low)
        l4+=c4*lh; m4+=c4*mh; n4+=c4*nh
        lref=np.sin(b)/p
        e2=(m*m4-l*(n0+n4/2)-nn*(l0+l4/2))/lref
        e6=(-m*m4-l*n4/2-nn*l4/2)/lref
        return m,nn,n0,m4,n4,e2,e6
    high=np.zeros(4); thirdpath=[]
    for lo,hi,length,bn,xsol in path:
        def field(t,y):
            b,n=bn(t); lower=xsol(t); p=lower[0]; sy=np.sin(b); pd=-np.cos(b)
            e2,e6=terms(p,b,n,lower[1:])[-2:]
            A,F,C,J=y
            return length*np.array([sy*F/p**2+sy*pd*e2,4*p*(n*A/sy**2-e2),
                                    sy*J/p**2+sy*pd*e6,36*p*(n*C/sy**2-e6)])
        eq=solve_ivp(field,(lo,hi),high,method='DOP853',rtol=1e-11,atol=1e-12,max_step=(hi-lo)/8,dense_output=True)
        if not eq.success: raise ValueError(eq.message)
        thirdpath.append(eq.sol); high=eq.y[:,-1]
    aa,ff,a6,f6=high; c6=-(f6+6*a6)/sc['homogeneous6']
    low=xsol(hi)[1:]; a6+=c6*low[6]; f6+=c6*low[7]
    c0=(ad*bd/8-ad**3/32)/RHO**6; c1=-ad**3/(48*RHO**6)
    poly=lambda a,b:np.polynomial.polynomial.polymul(np.polynomial.polynomial.polymul([1,1],[a,b]),[c0,c1])
    plus=poly(3,1); minus=poly(1,3)
    def polar(r):
        x=np.tan(r/2); x2=x*x; g=(1+x2)**2/4
        l=ad*g/RHO**2; m=-l; nn=-l; pd=-np.cos(r)
        l0=((pd*l+m)**2-(pd*l-m)**2/3)/8; n0=-l0+l*l
        l4=bd*x2*g/RHO**4; m4=-l4; n4=-l4
        # D+ = F+2A and D- = F-2A; D+/x^2 and D-/x^2 extend explicitly to x=0.
        dp=8*x2*sum(a*x2**i/(6+2*i) for i,a in enumerate(plus))
        dm=(ff-2*aa)/RHO**2-8*sum(a*(RHO**(2+2*i)-x**(2+2*i))/(2+2*i) for i,a in enumerate(minus))
        l32=g*(dp-dm)/4; m32=g*(dp+dm)/4; e32=x2*(1+x2)**4*(c0+c1*x2); n32=e32-l32
        l36=a6*x**4*g/RHO**6
        return (m,nn,n0,m4,n4,m32,n32,-l36,-l36),dp*x2
    robin_pole=polar(D)[1]; defect=ff+2*aa-robin_pole
    u=G*np.arange(21)/21; er=np.column_stack((np.cos(u),np.sin(u),0*u))
    e=np.column_stack((-np.sin(u),np.cos(u),0*u)); ez=0*er; ez[:,2]=1
    cc=[np.cos(k*u)[:,None] for k in (2,4,6)]; ss=[np.sin(k*u)[:,None] for k in (2,4,6)]
    w1=ss[0]*ez/2; w2=c4*ss[1]*ez/4; w3=c6*ss[2]*ez/6; cross=np.cross
    def vectors(w1,w2,w3,T):
        q1=cross(w1,T); q2=cross(w2,T)+.5*cross(w1,q1)
        q3=cross(w3,T)+(cross(w1,q2)+2*cross(w2,q1))/3
        return q1,q2,q3
    ku=np.fft.fftfreq(len(u),d=1/len(u)); ku[0]=1
    def prim(x):
        fh=np.fft.fft(x,axis=0); fh[0]=0
        return np.fft.ifft(fh/(1j*ku[:,None]),axis=0).real
    x1,x2,x3=map(prim,vectors(w1,w2,w3,e)); y=np.stack((w1,w2,w3,x1,x2,x3)).ravel(); audit=[]
    def velocity(y,b,tp):
        w1,w2,w3,x1,x2,x3=y.reshape(6,-1,3); T=-np.cos(b)*er+np.sin(b)*ez
        m,nn,n0,m4,n4,m32,n32,m36,n36=tp
        B1=-nn*cc[0]*e+m*ss[0]*T; B2=-(n0+n4*cc[1])*e+m4*ss[1]*T
        B3=-(n32*cc[0]+n36*cc[2])*e+(m32*ss[0]+m36*ss[2])*T
        o2=B2+.5*cross(w1,B1)
        o3=B3+2*cross(w1,B2)/3+cross(w2,B1)/3+cross(w1,cross(w1,B1))/6
        return np.stack((B1,o2,o3,*vectors(w1,w2,w3,T))).ravel()
    def check(y,p,b,tag):
        w1,w2,w3,x1,x2,x3=y.reshape(6,-1,3); T=-np.cos(b)*er+np.sin(b)*ez
        t=[T,*vectors(w1,w2,w3,T)]; du=[e]+[flat.base.deriv(x,1)/p for x in (x1,x2,x3)]
        vals=[]
        for deg in (1,2,3):
            def gr(a,b): return sum(np.einsum('ij,ij->i',a[i],b[deg-i]) for i in range(deg+1))
            vals.append([float(np.max(abs(g))) for g in (gr(du,du),gr(du,t),gr(t,t))])
        audit.append(dict(where=tag,linear_quadratic_cubic_grams=vals))
    for i,((lo,hi,ln,bn,xs),hs) in enumerate(zip(path,thirdpath)):
        def rhs(t,y):
            b,n=bn(t); src=xs(t); p=src[0]; sy=np.sin(b); lref=sy/p
            m,nn,n0,m4,n4,e2,e6=terms(p,b,n,src[1:])
            a,f,k,j=hs(t); k+=c6*src[7]; j+=c6*src[8]
            m32=f/(2*p*p); n32=e2-n*a/(sy*p*lref)
            m36=j/(6*p*p); n36=e6-n*k/(sy*p*lref)
            return ln*velocity(y,b,(m,nn,n0,m4,n4,m32,n32,m36,n36))
        eq=solve_ivp(rhs,(lo,hi),y,method='DOP853',rtol=3e-10,atol=3e-12,max_step=(hi-lo)/8)
        if not eq.success: raise ValueError(eq.message)
        y=eq.y[:,-1]; check(y,xs(hi)[0],bn(hi)[0],f'interval {i}')
    def sphere(t,y):
        r=D-t
        return velocity(y,r,polar(r)[0])
    eq=solve_ivp(sphere,(0.,D),y,method='DOP853',rtol=4e-11,atol=4e-13,max_step=D/20,dense_output=True)
    if not eq.success: raise ValueError(eq.message)
    for r in (.35,.15,.05,.01,.002): check(eq.sol(D-r),np.sin(r),r,f'sphere r={r}')
    end=eq.y[:,-1].reshape(6,-1,3)[3:]
    return dict(cubic_waist6=float(c6),cubic_waist2=0.,true_disk_Robin2_defect=float(defect),
        equivalent_cubic_Wronskian=float(ad*defect+sc['cubic']),true_disk_Robin6_defect=float(f6+6*a6),
        pole_spreads=[float(np.max(np.linalg.norm(x-x.mean(axis=0),axis=1))) for x in end],
        independent_spatial_Gram_coefficients=audit)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--flat-summary',required=True); ap.add_argument('--expected-flat-sha',required=True)
    ap.add_argument('--output',default='r938_quadratic_cubic_joint.json')
    ap.add_argument('--state-dir',default='r938_quadratic_cubic_states'); ap.add_argument('--refine',type=int,default=3)
    args=ap.parse_args(); start=time.perf_counter_ns(); data=Path(args.flat_summary).read_bytes()
    sha=hashlib.sha256(data).hexdigest()
    if sha!=args.expected_flat_sha or len(sha)!=64: raise ValueError('previous actual checksum mismatch')
    origin=json.loads(data); seeds=[r for r in origin['validated'] if 'refined_roots' in r]
    if not seeds: raise ValueError('no previous independent physical root to continue')
    dest=Path(args.state_dir); dest.mkdir(exist_ok=True,parents=True)
    flat.old.he.geometry('short-wide'); profile=flat.old.he.IntegratedProfile(720); pc=float(profile.p(profile.outer))
    inner,_=flat.old.fixed_inner(profile,2)
    out=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),input_sha256=sha,
             input_seed_count=len(seeds),actual_seed_measurements=[],joint_candidates=[],
             interpretation='normalized formal coefficients and floating ODE measurements; no finite isometry')
    flat.save(args.output,out); fam={}
    for rr in seeds:
        oldgeo=rr['geometry']['parameters']; x=np.array([oldgeo[k] for k in flat.NAMES])
        beta=rr['fixed_refined_source']['beta']; y=exact(profile,x,beta)
        record=dict(input_index=rr['index'],geometry=oldgeo,beta=beta,quadratic_and_cubic=y)
        if abs(y['homogeneous4'])>1e-8:
            record['real_spatial_second_jet']=spatial(profile,x,beta)
            if len(out['actual_seed_measurements'])==0 and abs(y['homogeneous6'])>1e-8:
                record['third_interface_diagnostic_at_unretuned_first_root']=third_spatial(profile,x,beta)
        out['actual_seed_measurements'].append(record); flat.save(args.output,out)
        key=tuple(x[j] for j in (2,4,5,6)); fam.setdefault(key,(x,beta))
    # Each family is new. h and rise vary jointly with beta; fall, power, shelf, j stay fixed.
    # End a little before zero-angle degeneracy and before pc+h could reach one.
    P=[]; starts=[]; groups=[]
    for x,beta in fam.values():
        for rise in sorted(set((.48,.58,.68,.76,.84,.90,round(float(x[3]),4)))):
            if rise+x[4]>=.99: continue
            hh=sorted(set([.105,.12,.135,.15,.165,.18,.195,.21,.23,.25,round(float(x[1]),4)]))
            ix=[]
            for h in hh:
                y=x.copy(); y[1]=h; y[3]=rise; ix.append(len(P)); P.append(y); starts.append(beta)
            groups.append(ix)
    P=np.array(P); starts=np.array(starts); nrow=len(P)
    offsets=np.array([-.16,-.10,-.06,-.035,-.016,0.,.016,.035,.06,.10,.16,.24])
    ang=np.clip(starts[:,None]+offsets,.025,.545)
    ev=flat.shoot(pc,np.repeat(P,len(offsets),axis=0),ang.ravel(),1.,72,inner)[0].reshape(ang.shape)
    ids=[]; lo=[]; hi=[]; rlo=[]
    for i in range(len(P)):
        jj=np.flatnonzero((ev[i,1:]*ev[i,:-1]<=0)&(ang[i,1:]>ang[i,:-1]))
        if len(jj):
            j=jj[np.argmin(abs(.5*(ang[i,jj]+ang[i,jj+1])-starts[i]))]
            ids.append(i); lo.append(ang[i,j]); hi.append(ang[i,j+1]); rlo.append(ev[i,j])
    ids=np.array(ids,int); lo=np.array(lo); hi=np.array(hi); rlo=np.asarray(rlo)
    out['attempted_joint_rows']=nrow; out['physical_first_brackets']=len(ids); flat.save(args.output,out)
    if not len(ids):
        out['elapsed_ns']=time.perf_counter_ns()-start; flat.save(args.output,out); return
    # RK4 root consistency (the old 72-point propagation was used for finding intervals only).
    ll=batch(profile,P[ids],lo,64)['regular2']; hr=batch(profile,P[ids],hi,64)['regular2']
    good=ll*hr<=0; ids=ids[good]; lo=lo[good]; hi=hi[good]; rlo=ll[good]
    if not len(ids):
        out['elapsed_ns']=time.perf_counter_ns()-start; flat.save(args.output,out); return
    for j in range(15):
        mid=(lo+hi)/2; rv=batch(profile,P[ids],mid,64)['regular2']; left=rv*rlo<=0
        hi=np.where(left,mid,hi); lo=np.where(left,lo,mid); rlo=np.where(left,rlo,rv)
    beta=(lo+hi)/2; scan=batch(profile,P[ids],beta,128)
    weak=flat.envelope(pc,P[ids],beta,512); dmax=2*weak[2]; cur=np.maximum(weak[3],1/pc); score=.1*dmax*cur
    inp=dest/'frozen_grid.npz'; np.savez_compressed(inp,names=flat.NAMES,ids=ids,parameters=P[ids],beta=beta,
            diameter_upper=dmax,curvature_upper=cur,window=weak[4],**scan)
    out['coarse_archive']=dict(name=inp.name,sha256=hashlib.sha256(inp.read_bytes()).hexdigest())
    out['retained_grid']=len(ids); out['curvature_thick_macro_count']=int(np.sum((score<1)&(.718175/dmax>=.3)))
    out['cubic_range']=[float(np.min(scan['cubic'])),float(np.max(scan['cubic']))]
    lookup={int(oid):i for i,oid in enumerate(ids)}; crossings=[]
    for group in groups:
        for ia,ib in zip(group[:-1],group[1:]):
            if ia not in lookup or ib not in lookup: continue
            a,b=lookup[ia],lookup[ib]
            if scan['cubic'][a]*scan['cubic'][b]>0 or scan['homogeneous4'][a]*scan['homogeneous4'][b]<=0: continue
            crossings.append((max(score[a],score[b]),a,b))
    out['cubic_sign_cells_without_observed_k4_resonance']=len(crossings)
    # If no crossing is present, report the physically closest measured root as well.
    def ranked_pair(i):
        return (max(0.,score[i]-1)+max(0.,.3-.718175/dmax[i]),abs(scan['cubic'][i]))
    best=sorted(range(len(ids)),key=ranked_pair)[:3]
    out['closest_sampled']=[dict(row=int(ids[i]),p=P[ids[i]].tolist(),beta=float(beta[i]),cubic=float(scan['cubic'][i]),
            R4=float(scan['homogeneous4'][i]),c4=float(scan['waist4'][i]),scaled_curvature=float(score[i])) for i in best]
    flat.save(args.output,out)
    print(json.dumps(dict(rows=len(ids),crossings=len(crossings),best=out['closest_sampled'])),flush=True)
    for _,i,j in sorted(crossings)[:max(args.refine,0)]:
        u=P[ids[i]].copy(); l,r=u[1],P[ids[j],1]
        memo={}
        def cont(h,tol=2e-9):
            key=(float(h),tol)
            if key in memo: return memo[key]
            x=u.copy(); x[1]=h; c=float(beta[i]+(beta[j]-beta[i])*(h-l)/(r-l))
            fun=lambda v:flat.adaptive(profile,inner,x,v,tol)[0]
            for span in (.004,.014,.035):
                a=max(.014,c-span); b=min(.548,c+span)
                if fun(a)*fun(b)<=0: break
            else: raise ValueError('lost independent continuation of the first pole mode')
            v=brentq(fun,a,b,xtol=5e-13)
            state=exact(profile,x,v,rtol=tol)
            memo[key]=(v,state); return v,state
        rec=dict(base_row=u.tolist(),h_bracket=[float(l),float(r)]); out['joint_candidates'].append(rec)
        try:
            m0=cont(l)[1]; m1=cont(r)[1]; rec['adaptive_bracket_C']=[m0['cubic'],m1['cubic']]
            if m0['cubic']*m1['cubic']>0 or m0['homogeneous4']*m1['homogeneous4']<=0:
                rec['status']='independent cubic bracket failed'; flat.save(args.output,out); continue
            seq=[]
            for tol in (2e-8,3e-10):
                h=brentq(lambda h:cont(h,tol)[1]['cubic'],l,r,xtol=5e-12)
                v,y=cont(h,tol); seq.append(dict(h=float(h),beta=float(v),**y))
            u[1]=h; rec['joint_roots']=seq; rec['same_fixed_inputs']=[exact(profile,u,v,t) for t in (2e-8,3e-10,6e-12)]
            w=flat.envelope(pc,u[None],np.array([v]),4096); d=2*float(w[2][0]); kap=max(1/pc,float(w[3][0]))
            rec['geometry']=dict(parameters=dict(zip(flat.NAMES,map(float,u))),beta=float(v),D_upper=d,curvature_upper=kap,
                    scaled_curvature=.1*d*kap,macro_lower=.718175/d,window=float(w[4][0]))
            derivative={}
            for idx,step in (('beta',2e-5),('h',2e-5)):
                plus=u.copy(); minus=u.copy(); vlo=v; vhi=v
                if idx=='h': plus[1]+=step; minus[1]-=step
                else: vlo-=step; vhi+=step
                yp=exact(profile,plus,vhi); ym=exact(profile,minus,vlo)
                derivative[idx]=[(yp[k]-ym[k])/(2*step) for k in ('regular2','cubic')]
            rec['joint_jacobian_centered']=derivative
            rec['real_second_jet']=spatial(profile,u,v)
            if abs(rec['same_fixed_inputs'][-1]['homogeneous6'])>1e-8:
                rec['real_third_jet']=third_spatial(profile,u,v)
            rec['status']='actual two-scalar numerical root'
        except ValueError as exc:
            rec['status']=str(exc)
        out['elapsed_ns']=time.perf_counter_ns()-start; flat.save(args.output,out)
        print(json.dumps(dict(status=rec['status'],geometry=rec.get('geometry'),bracket=rec.get('adaptive_bracket_C'))),flush=True)
    out['elapsed_ns']=time.perf_counter_ns()-start; flat.save(args.output,out)


if __name__=='__main__':
    main()
