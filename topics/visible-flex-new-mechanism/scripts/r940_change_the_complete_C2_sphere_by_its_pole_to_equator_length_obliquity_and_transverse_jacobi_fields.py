"""Change one actual closed sphere using geodesic loads through both seams and the equator."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import solve
from scipy.integrate import cumulative_trapezoid

from forced_jacobi_disk import local,sample_view,rms
from geodesic_step import sphere_controls,physical_report
from whole_ray_connector import Ring,trace
from joined_material import member


def cap_response(W,fields,levels):
    arr=fields['geodesic_state'];radii=fields['r'];n=arr.shape[1];nv=W.count*3
    r0=.8e-4*512/768;u=fields['angle']
    initial_l=r0*np.linalg.norm(W.jets(r0,u)[0],axis=1)
    init=np.stack([u,u,initial_l,initial_l,np.ones(n)],axis=1)
    st=init
    old=local(W,r0,st)
    a=np.zeros((n,nv));b=a.copy();bp=a.copy()
    an=np.zeros((len(levels),n,nv));bn=an.copy();hn=an.copy();ok=np.zeros((len(levels),n),bool)
    for r,new in zip(radii,arr):
        current=local(W,r,new)
        h=(new[:,2]-st[:,2])[:,None]
        aa=a+h*(old[0]+current[0])/2
        bb=((1-h*h*old[3]/4)*b+h*bp+h*h*(old[1]+current[1])/4)/(1+h*h*current[3]/4)
        bpp=bp+h*(old[1]+current[1]-old[3]*b-current[3]*bb)/2
        valid=(st[None,:,2] < levels[:,None]) & (new[None,:,2]>=levels[:,None])
        ii,jj=np.nonzero(valid)
        if len(ii):
            f=((levels[ii]-st[jj,2])/h[jj,0])[:,None]
            an[ii,jj]=(1-f)*a[jj]+f*aa[jj];bn[ii,jj]=(1-f)*b[jj]+f*bb[jj]
            hn[ii,jj]=(1-f)*old[2][jj]+f*current[2][jj];ok[ii,jj]=True
        a,b,bp,st,old=aa,bb,bpp,new,current
    if not ok.all():raise ArithmeticError('a common Jacobi evaluation radius left the actual disk')
    base=sample_view(W,fields,levels)
    # This Fourier derivative uses a fixed intrinsic arclength level on every ray.
    freq=np.fft.rfftfreq(n,1/n)
    db=np.fft.irfft(1j*freq[None,:,None]*np.fft.rfft(bn,axis=1),n=n,axis=1)
    dj=2*(hn+(db+an*base['jp'][:,:,None])/base['j'][:,:,None])
    dl=(-a-old[4][:,None]*b)/W.target_length
    phase=old[5][:,None]*b
    return base,dj,a,b,bp



def angular(v):
    n=v.shape[0]
    k=np.arange(n//2+1).reshape((-1,)+(1,)*(v.ndim-1))
    return np.fft.irfft(1j*k*np.fft.rfft(v,axis=0),axis=0,n=n)


def whole_view(R,cap,ann,levels,later):
    ci=sample_view(R.W,cap,levels)
    s=ann['states'];sf=s[-1];u,p,L,j,jp=sf.T;origin=ann['origin']
    beta=u-origin;beta-=beta.mean()
    gg=R.W.target_length+R.w+R.h
    c=np.sqrt(1-(p/R.R)**2)
    J=np.array([R.R*(R.j(R.w-(ell-R.W.target_length))[0] if ell<R.W.target_length+R.w else 1.) for ell in later])
    vals=np.array([np.interp(later,s[:,i,2],s[:,i,3]) for i in range(len(p))]).T
    if later[0]<s[0,:,2].max() or later[-1]>L.min():raise ValueError('shared geodesic levels leave the new world')
    return dict(cap=ci['d'],external=2*np.log(vals/J[:,None]),equator=2*np.log(j/R.R),
                beta=beta,oblique=p/R.R,length=L/gg-1)


def whole_response(R,cap,ann,levels,later):
    base=whole_view(R,cap,ann,levels,later)
    _,D,ax,b0,bp0=cap_response(R.W,cap,levels)
    s=ann['states'];org=ann['origin'];n=len(org);sf=s[-1]
    j0=s[0,:,3,None];jp0=s[0,:,4,None]
    H=j0*bp0-jp0*b0
    # Wronskian on the unchanged annulus and cylinder. The fixed-length
    # variation continues homogeneously after it exits the cap.
    ell=s[:,:,2];j=s[:,:,3];jp=s[:,:,4]
    integ=cumulative_trapezoid(1/j**2,x=ell,axis=0,initial=0)
    jE=j[-1,:,None];jpE=jp[-1,:,None]
    b_over_j=b0/j0+H*integ[-1,:,None]
    bE=jE*b_over_j;bpE=jpE*b_over_j+H/jE
    si=sf[:,1]/R.R;co=np.sqrt(1-si**2)
    beta=bE/(R.R*co[:,None]);ob=co[:,None]*bpE
    L=(-ax+si[:,None]*bE/co[:,None])/(R.W.target_length+R.w+R.h)
    bprime=1+angular(sf[:,0]-org)
    logj=2*(angular(beta)/bprime[:,None]-si[:,None]*ob/co[:,None]**2)
    ext=[]
    for e in later:
        jj,jpp,ii=[np.array([np.interp(e,ell[:,k],a[:,k]) for k in range(n)])[:,None] for a in (j,jp,integ)]
        b=jj*(b0/j0+H*ii)
        ext.append(2*(angular(b)+ax*jpp)/jj)
    return base,dict(cap=D,external=np.array(ext),equator=logj,beta=beta-beta.mean(axis=0),
                     oblique=ob,length=L)


def metrics(z):
    return {k:[rms(x),float(np.max(np.abs(x)))] for k,x in z.items()}


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    def read(a,name):
        with np.load(member(root/str(a),name)) as f:return {k:f[k] for k in f}
    data=read(cfg['parent_archive'],cfg['parent_member'])
    cap=read(cfg['parent_archive'],'new-physical-disk-complete-geodesic-jacobi-fields.npz')
    ann=read(cfg['whole_archive'],'complete-polar-to-equatorial-rays-in-the-actual-annulus-192.npz')
    R=Ring(data,root,4096);R.initialize_chart(root);W=R.W;z0=W.delta.copy()
    levels=W.target_length*np.r_[np.linspace(.055,.85,14),.895,.925,.95]
    later=np.linspace(5.75,6.87,14)
    base,J=whole_response(R,cap,ann,levels,later)
    geo0=physical_report(W,data,4096)
    A,v,sc=sphere_controls(W,data)
    rep0=metrics(base)
    print('BASE_ACTUAL_WHOLE_SPHERE_RAY_AND_FULL_FOCAL',json.dumps(dict(measures=rep0,world=geo0)),flush=True)
    def obtain(n,k,st):
        report,cc=W.trace(n,k)
        if report['complete']!=n:raise ArithmeticError('incomplete real cap geodesics')
        whole,aa=trace(R,cc,st,1)
        return whole_view(R,cc,aa,levels,later),cc,aa,whole,report
    direction=np.random.default_rng(944).normal(size=len(sc))*sc
    direction/=np.linalg.norm(direction)
    fd=[]
    for sign in (1,-1):
        W.delta=z0+sign*.0003*direction.reshape(-1,3)
        vals,*_=obtain(192,768,256);fd.append(vals)
    W.delta=z0.copy()
    for k in J:
        pred=J[k]@direction;obs=(fd[0][k]-fd[1][k])/.0006
        print('WHOLE_EQUATOR_SIGNED_GEODESIC_DIFFERENTIAL',k,json.dumps(dict(observed=rms(obs),predicted=rms(pred),difference=rms(obs-pred))),flush=True)
    weights=dict(cap=.50,external=.75,equator=1.,beta=1.7,oblique=2.,length=3.)
    def target(z):
        return sum(weights[k]**2*np.mean(z[k]**2) for k in weights)**.5
    target0=float(target(base))
    best=None;tested=[]
    for focal in (1.1,3.6,10.):
        ms=[];vs=[]
        for k,w in weights.items():
            M=J[k].reshape(-1,len(sc));z=base[k].reshape(-1)
            if len(z)>1000:
                take=np.unique(np.r_[np.arange(0,len(z),3),np.argsort(abs(z))[-250:]])
                M=M[take];z=z[take]
            ms.append(w/np.sqrt(len(z))*M*sc);vs.extend(w/np.sqrt(len(z))*z)
        for k,w in (('k',focal),('g',.18)):
            ms.append(w/np.sqrt(len(v[k]))*A[k]*sc);vs.extend(w/np.sqrt(len(v[k]))*v[k])
        M=np.vstack(ms);delta=(sc*solve(M.T@M+1.5e-7*np.eye(len(sc)),-M.T@vs,assume_a='pos')).reshape(-1,3)
        for factor in (.66,.33,.165,.0825):
            W.delta=z0+factor*delta
            g=physical_report(W,data,256)
            if g['twice_radius']>9.58 or g['area_min']<.35:continue
            try:z,cc,aa,wr,cr=obtain(96,384,96)
            except (ValueError,ArithmeticError):continue
            score=float(target(z))
            row=dict(focal_weight=focal,factor=factor,objective=score,peak_J=wr['equatorial_radial_log_peak'],world=g,measures=metrics(z))
            tested.append(row)
            if score>=target0 or row['peak_J']>=rep0['equator'][1] or g['curvature']>=geo0['curvature']+.015:continue
            key=score/target0+.65*(g['curvature']-1/.955)/(geo0['curvature']-1/.955)
            if best is None or key<best[0]:best=key,W.delta.copy(),row
    print('NONLINEAR_WHOLE_HEMISPHERE_TRIALS',json.dumps(tested),flush=True)
    if best:
        W.delta=best[1]
        ph=physical_report(W,data,4096);z,cc,aa,wr,cr=obtain(192,768,256);scored=float(target(z))
        passed=bool(scored<target0 and wr['equatorial_radial_log_peak']<rep0['equator'][1] and ph['curvature']<geo0['curvature'] and ph['twice_radius']<9.58)
        result=dict(accepted=passed,objective=scored,previous=target0,world=ph,equator=wr,cap=cr,measures=metrics(z),trial=best[2])
        print('ACTUAL_CHANGED_COMPLETE_C2_SPHERE_WITH_EQUATORIAL_AND_FOCAL_REPRICE',json.dumps(result),flush=True)
        data['new_ray_world_coefficients']=W.delta
        prefix='' if passed else 'trial-'
        np.savez_compressed(out/(prefix+cfg['parent_member']),**data)
        np.savez_compressed(out/(prefix+'new-physical-disk-complete-geodesic-jacobi-fields.npz'),**cc)
        np.savez_compressed(out/(prefix+'complete-polar-to-equatorial-rays-in-the-actual-annulus-192.npz'),**aa)
    else:print('NO_FULL_SPHERE_TRIAL_SELECTED',flush=True)
    (out/'world-through-two-seams-trial-metrics.json').write_text(json.dumps(tested))


if __name__=='__main__':main()
