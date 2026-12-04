"""Search real angular tests for the coupled right-rim transfer and enclose selected fixed tests."""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import minimize
from flint import arb,ctx
import r938_propagate_the_true_two_ended_mean_shape_of_the_spindle_through_each_material_gauss_hull as radial

sel=radial.sel
ar=sel.ar


def read_ball(q):return arb(q['lower']).union(arb(q['upper']))


def numerical(M,knobs,flux,b,B,modes,o):
    end=M.L;us=np.linspace(0,np.pi/2,o['work_angles'],endpoint=False)+np.pi/(4*o['work_angles'])
    edge=np.unique(np.r_[b,M.t[M.t>b],end*M.shape[end*M.shape>b],
                         [v for v in (M.width,end-M.width) if v>b],np.linspace(b,end,o['work_intervals']+1)])
    t=(edge[:-1]+edge[1:])/2;dt=np.diff(edge);P,pt,acc=M.values(t);lam,lp=M.speed(t,knobs)
    K=(pt*lp-acc*lam)/(P*lam**3);I=dt*lam/P**2;mid=np.cumsum(I)-I/2;last=sum(I)
    n=len(modes);j=len(us)
    C=np.column_stack([np.cos(k*us) for k in modes]);S=np.column_stack([np.sin(k*us) for k in modes[1:]])
    F0=np.r_[flux[0]+last*modes*flux[1],-flux[1][1:]]
    wh=np.where(K>0,-(B+K/B)/2,0);wd=np.where(K>0,(B-K/B)/2,B)
    F0[0]-=sum(dt*wh*pt)
    raw=np.concatenate(((pt[:,None,None]+(lam*P*mid)[:,None,None]*modes**2)*C,
                    -(lam*P)[:,None,None]*modes[1:]*C[:,1:]),axis=2)
    A=raw.reshape(-1,2*n-1);weight=np.repeat(dt*wd/j,j)
    pb,vb,accb=(row[0] for row in M.values(np.array([b])));lb,l1=M.speed(np.array([b]),knobs)
    k0=float(((vb*l1-accb*lb)/(pb*lb**3))[0]);h=(B+k0/B)/2;d=(B-k0/B)/2
    if k0>0:F0[0]+=h*pb
    VD=np.c_[np.zeros((j,n)),pb**2*S];ZD=np.c_[pb*C,np.zeros((j,n-1))]
    # Move the signed centers to the left side. The remaining cost is a sum
    # of nonnegative norms, so every possible violating test has F0*x>0.
    seed=F0/(F0@F0);N=null_space(F0[None])
    sig=o['smoothing']
    def objective(x,full=False):
        a=A@x;e=ZD@x;w=VD@x;eps=0 if full else sig
        av=np.sqrt(a*a+eps**2);q=np.sqrt(e*e+w*w+eps**2)
        value=weight@av+d*np.mean(q)
        if k0<=0:value+=h*np.mean(np.sqrt(e*e+eps**2))
        if full:return value
        grad=A.T@(weight*a/av)+d/j*(ZD.T@(e/q)+VD.T@(w/q))
        if k0<=0:grad+=h/j*(ZD.T@(e/np.sqrt(e*e+eps**2)))
        return value,grad
    def f(y):
        val,g=objective(seed+N@y);return val,N.T@g
    res=minimize(f,np.zeros(len(seed)-1),jac=True,method='L-BFGS-B',options={'maxiter':o['maxiter'],'ftol':1e-12,'gtol':2e-8})
    test=seed+N@res.x;test/=max(abs(test))
    return dict(gap=float(F0@test-objective(test,True)),shape_K=k0,coefficients=test.tolist(),steps=int(res.nit),converged=bool(res.success))


def angular(modes,x,count):
    co=list(map(lambda z:ar(F(float(z))),x));n=len(modes)
    W=[];WW=[];Z=[];ZZ=[]
    for j in range(count):
        u=arb.pi()*ar(F(j,2*count)).lower().union(ar(F(j+1,2*count)).upper())
        cs=[(int(k)*u).cos() for k in modes];sn=[(int(k)*u).sin() for k in modes[1:]]
        W.append(sum(c*q for c,q in zip(co[:n],cs,strict=True)))
        WW.append(-sum(int(k*k)*c*q for c,q,k in zip(co[:n],cs,modes,strict=True)))
        Z.append(sum(c*q for c,q in zip(co[n:],sn,strict=True)))
        ZZ.append(sum(int(k)*c*q for c,q,k in zip(co[n:],cs[1:],modes[1:],strict=True)))
    return co,W,WW,Z,ZZ


def cells(M,knobs,parts,b):
    edges=[M.edges[-1]*F(k) for k in M.operator['clock_knots']]
    vals=[F(0),F(0),*map(lambda q:F(str(q)),knobs),F(0),F(0)]
    j=0;out=[]
    for lo,hi,P,V,K in radial.material_cells(M,knobs,parts):
        if hi<=b:continue
        lo=max(lo,b)
        while j+1<len(edges)-1 and edges[j+1]<=lo:j+=1
        if hi>edges[j+1]:raise ArithmeticError('Unsplit speed interval')
        width=edges[j+1]-edges[j];a=(lo-edges[j])/width;c=(hi-edges[j])/width
        l0=1+vals[j]+(vals[j+1]-vals[j])*sel.smooth(a)[0];l1=1+vals[j]+(vals[j+1]-vals[j])*sel.smooth(c)[0]
        lam=ar(l0).union(ar(l1))
        out.append((lo,hi,P,V,K,lam))
    if out[0][0]!=b or out[-1][1]!=M.edges[-1]:raise ArithmeticError('Incomplete material span')
    return out


def certificate(M,knobs,flux,b,B,modes,x,parts,count):
    seq=cells(M,knobs,parts,b);co,W,WW,Z,ZZ=angular(modes,x,count)
    q=arb(0);I=arb(0)
    # Even if the actual sign on one cell is unresolved, |n|<=B holds. P,
    # P_t, K and the positive clock enclose the entire cell, including b.
    for l,r,p,pt,K,lam in seq:
        dt=ar(r-l);last=I+dt*lam/p**2;span=I.lower().union(last.upper())
        if K>0:a=-(B+K/B)/2;d=(B-K/B)/2
        else:a=arb(0);d=B
        if not d>=0:raise ArithmeticError('A supplied intrinsic box exceeds the curvature bound')
        norm=sum(abs(pt*w-lam*p*(v+span*ww)).upper() for w,v,ww in zip(W,ZZ,WW,strict=True))/count
        q+=dt*(a*pt*co[0]+d*norm)
        I=last
    _,_,pb,_,K,_=seq[0]
    h=(B+K/B)/2;d=(B-K/B)/2
    if not d>=0:raise ArithmeticError('Station support has negative radius')
    c=sum((abs(pb*w).upper()**2+abs(pb**2*z).upper()**2).sqrt().upper() for w,z in zip(W,Z,strict=True))/count
    # A ball crossing zero can give a negative lower edge for an even
    # power with outward rounding, so use abs on inputs before squaring.
    center=(-h*pb*co[0] if K>0 else h*sum(abs(pb*w).upper() for w in W)/count)
    support=q+center+d*c
    n=len(modes)
    boundary=sum(co[i]*(flux[0][i]+I*int(k)*flux[1][i]) for i,k in enumerate(modes))-sum(co[n+i]*v for i,v in enumerate(flux[1][1:]))
    gap=(boundary-support).lower()
    return dict(start=str(b),B=str(B),cells=len(seq),angles=count,I=str(I),pb=str(pb),K_b=str(K),
                boundary=str(boundary),support_upper=str(support.upper()),strict_gap_lower=str(gap),excluded=bool(gap>0))


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);ctx.prec=o['bits']
    start=time.perf_counter_ns();doc=dict(status='restore',search=[],directed=[],old_shape_steps=0,old_rim_quadratures=0)
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp'
        p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    try:
        files=[];save()
        for pin in cfg['files']:
            p=a.parent/pin.get('as_name',pin['name']);files.append(p)
            with p.open('rb') as fd:
                if p.stat().st_size!=pin['bytes'] or hashlib.file_digest(fd,'sha256').hexdigest()!=pin['sha256']:raise ValueError('Changed input')
        exact,paid,R=(json.loads(p.read_bytes()) for p in files)
        if cfg['files'][0]['sha256']!='62777038c4accc6a25a8f57e6adb60521aff23dea62c9709b198e964ed26ed77' or R['status']!='true_ruled_spindle_fluxes_enclosed' or F(R['P'])!=F(exact['P']):raise ValueError('Wrong true rim or frozen clock')
        ref=exact['original_radius'];clk=exact['metric'];knobs=paid['selected']['knobs'];modes=np.asarray(R['modes'],int)
        left=list(map(arb,paid['true_initial_metric_jets']));right=sel.ar(F(ref['v1']))+arb(paid['endpoint_corrections'][1][1])
        M=sel.Material(ref,left,right,dict(clock_knots=clk['clock_knots'],endpoint_fraction=clk['collar_fraction']))
        M.delta=[[arb(v) for v in w] for w in paid['endpoint_corrections']];M.center=np.array([[float(v.mid()) for v in row] for row in M.delta])
        flux=[list(map(read_ball,R['certificates'][-1][k])) for k in ('Z_real','V_imag')]
        avg=[np.array([float(v.mid()) for v in q]) for q in flux]
        starts={F(z,o['stations'])*M.edges[-1] for z in range(o['stations'])}|{e for e in M.edges if e<M.edges[-1]}
        tests=[]
        for b in sorted(starts):
            r=numerical(M,knobs,avg,float(b),float(F(5)/F('1.22')),modes,o);r['start']=str(b);tests.append(r)
        tests.sort(key=lambda r:-r['gap'])
        doc['search']=tests[:o['retain']];doc.update(test_stations=len(tests),fixed_metric=cfg['files'][0]['sha256'],status='directed');save()
        for h in ('1.22','1.205'):
            for r in tests[:o['verify']]:
                for parts,n in o['certification']:
                    v=certificate(M,knobs,flux,F(r['start']),ar(F(5)/F(h)),modes,r['coefficients'],parts,n)
                    v.update(assumed_pole_height_lower=h,work_gap=r['gap']);doc['directed'].append(v);save()
                    if v['excluded']:break
        doc.update(status='complete_registered_station_flux_transfer',scope='A positive directed excess excludes the stated diameter or curvature budget with this reference and true cap, independently of its proper pose and angular phase. The finite search alone cannot exclude a pose or establish feasibility.');save()
    except Exception as err:
        doc.update(status='failed',error=str(err),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
