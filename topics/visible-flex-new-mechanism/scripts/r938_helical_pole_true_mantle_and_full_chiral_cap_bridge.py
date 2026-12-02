#!/usr/bin/env python3
"""R938 helical spherical pole, actual cone/outer turn, full physical cap BVP.

Default published geometry is unchanged. With --geometry short-wide the complete
fixed reference has R_f=.85, ring L=.105 and B=.001. This is a DIFFERENT metric.
Its circle radius remains 1, straight cone length (1-.85)(1-sin .551)/cos .551
before smoothing, and h+d+L=.1155. The ideal turning arc lies on a radius-.85
circle about (.15,.1155), hence has norm<1.040. The spherical arc's center
height is <.033; the joining line stays between its endpoints in norm. The
prescribed arclength smoothing moves the meridian by <.0004, giving D<2.081.
The ring support has rho>=.765-.35*.001*96>.731 and positive Hzz<1.254<1/(2R);
the original signed-support tube proof gives initial reach >=.235. The convex
mantle has principal curvature radii at least min(.85,sin .55)>.235.

The true pole has k=1+1.5s, tau=1.2s. The 3-Gram and sampled curvature at the
pole/shoulder and the earlier real waist and ring checkpoints are independent
diagnostics. Only compare a previous ring cut when the fixed metric agrees.
Training starts from the actual prior 90 coefficients; new chiral degrees
are initially zero. All 170 coefficients freeze across refinements.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import time

import numpy as np
from numpy.polynomial.legendre import leggauss

import r938_true_rotational_mantle_rulings_and_full_material_bridge as base


Q45=leggauss(45)
Q83=leggauss(83)
TRAIN=[0.,.25,.5,.75,1.]
TIMES=sorted(TRAIN+[.02,.125,.375,.625,.875])


def geometry(choice):
    if choice=='short-wide':
        base.RF=base.two.RF=.85
        base.old.LENGTH=base.two.an.L=.105
        base.old.BULGE=base.two.an.B=.001


def helical(r,u,s,phase,pole,quad=Q45):
    k=1+1.5*s; tau=1.2*s
    omega=np.hypot(k,tau); h=tau/omega
    p,c=np.sin(r),np.cos(r); w=u+phase
    y=np.arcsin(p*np.sin(w)); x=np.arctan2(p*np.cos(w),c)
    def profile(y):
        cy=np.cos(y); A=np.sqrt(cy*cy-h*h); a=A/omega
        ap=-cy*np.sin(y)/(omega*A); W=np.sqrt(1-ap*ap)
        bp=A*W/cy; psip=-h*bp/(omega*a*a)
        return cy,A,a,ap,W,bp,psip
    ab,weights=quad
    yy=y[:,None]*(ab+1)/2
    _,_,_,_,_,db,df=profile(yy)
    b=y*(db@weights)/2; psi=y*(df@weights)/2
    cy,A,a,ap,W,_,_=profile(y)
    az=omega*x+psi
    er=np.stack((np.cos(az),np.sin(az),np.zeros(len(u))),axis=1)
    et=np.stack((-np.sin(az),np.cos(az),np.zeros(len(u))),axis=1)
    z=np.zeros_like(er); z[:,2]=1
    E=(A[:,None]*et+h*z)/cy[:,None]
    H=(-h*et+A[:,None]*z)/cy[:,None]
    Y=a[:,None]*er+(b+h*x)[:,None]*z
    Xx=cy[:,None]*E; Xy=ap[:,None]*er+W[:,None]*H; N=W[:,None]*er-ap[:,None]*H
    xr=np.cos(w)/cy**2; yr=c*np.sin(w)/cy
    xt=-c*p*np.sin(w)/cy**2; yt=p*np.cos(w)/cy
    V=xr[:,None]*Xx+yr[:,None]*Xy
    T=xt[:,None]*Xx+yt[:,None]*Xy
    ell=omega*A*W/cy**2; m=tau/cy**2; other=(1+m*m)/ell
    def II(a,b,c,d): return -ell*a*c+m*(a*d+b*c)-other*b*d
    l=II(cy*xt,yt,cy*xt,yt); mix=II(cy*xt,yt,cy*xr,yr); nn=II(cy*xr,yr,cy*xr,yr)
    def world(v):
        mat=np.array([[np.cos(phase),-np.sin(phase)],[np.sin(phase),np.cos(phase)]])
        return np.column_stack((v[:,[1,2]]@mat,v[:,0]))
    P=world(Y); P[:,2]+=pole-k/omega**2
    return np.stack((P,world(V))),world(T),world(N),np.stack((l,mix,nn))


def interface(r,u,parameter,phase,pole):
    # The parent trace calls its reference with parameter=1 and compares actual
    # positions/derivatives pointwise. Here parameter is a path index, not eta.
    return helical(r,u,1-parameter,phase,pole)[0]


def check_pole(r,u,s,profile):
    xva,T,N,ii=helical(r,u,s,base.PHASE,profile.pole)
    fine,_,_,_=helical(r,u,s,base.PHASE,profile.pole,Q83)
    X,V=xva; p=np.sin(r); Xtheta=base.deriv(X); Xtt=base.deriv(X,2)
    Vtheta=base.deriv(V)
    e=base.dot(Xtheta,Xtheta)/p**2-1; f=base.dot(Xtheta,V)/p; g=base.dot(V,V)-1
    L,M,kn=ii
    k=(1+1.5*s); tau=1.2*s
    return dict(quadrature45_83=[base.maxnorm(fine[i]-xva[i]) for i in (0,1)],
                actual_spatial_derivative_T=base.maxnorm(Xtheta-T),
                gram_fft=float(np.max((abs(e+g)+np.hypot(e-g,2*f))/2)),
                second_form_fft_errors=[float(np.max(abs(base.dot(N,Xtt)-L))),
                                        float(np.max(abs(base.dot(N,Vtheta)-M)))],
                gauss_exact_samples=float(np.max(abs((L*kn-M**2)/p**2-1))),
                half_diameter=float(np.linalg.norm(X[len(u)//4]-X[3*len(u)//4])/2),
                diameter_curvature=k,diameter_torsion=tau,diameter_transverse_curvature=(1+tau*tau)/k)


def rotate(values,angle):
    mat=np.array([[np.cos(angle),-np.sin(angle),0.],[np.sin(angle),np.cos(angle),0.],[0.,0.,1.]])
    return values@mat.T


def registered_pose(cone,waist):
    C=cone[0][:,:2]; B=waist[:,:2]
    cross=float(np.sum(C[:,0]*B[:,1]-C[:,1]*B[:,0])); prod=float(np.sum(C*B))
    if np.hypot(prod,cross)<1e-10: raise ValueError('undetermined rigid azimuth')
    angle=np.arctan2(cross,prod)
    return rotate(cone,angle),float(angle),float(np.hypot(prod,cross)/len(C))


def chart_pair(profile,u,nt):
    symmetric=base.base_grid(profile,u,nt)
    full=dict(symmetric)
    radial=np.column_stack((np.cos(u),np.sin(u),np.zeros(len(u))))
    tangent=np.column_stack((-np.sin(u),np.cos(u),np.zeros(len(u))))
    up=np.zeros_like(radial); up[:,2]=1
    extra=[]; labels=[]
    for tag,v,ks,fn in [('radial_sin',radial,(2,4,6),np.sin),('tangent_cos',tangent,(0,2,4,6),np.cos),
                        ('vertical_sin',up,(2,4,6),np.sin)]:
        for k in ks:
            extra.append(v*fn(k*u)[:,None]); labels.append(tag+str(k))
    full['fields']=np.concatenate((symmetric['fields'],extra))
    full['df']=np.stack([base.deriv(f) for f in full['fields']])
    full['names']=symmetric['names']+labels
    return symmetric,full


def seed_from_previous(path):
    summary=json.loads(Path(path).read_text())
    row=next((r for r in summary['levels'] if r.get('coefficients') is not None),None)
    old=(np.array(row['coefficients']).reshape(2,45) if row is not None else base.guess_coeffs().reshape(2,45))
    split=old[:,:-1].reshape(2,4,11)
    extra=np.zeros((2,4,10))
    full=np.concatenate((split,extra),axis=2).reshape(2,84)
    return np.column_stack((full,old[:,-1])).ravel(),dict(source_level=row['n'] if row is not None else None,coefficient_origin=('previous full 90' if row is not None else 'actual two-sided 8+1; previous full 90 unavailable'),sha256=hashlib.sha256(Path(path).read_bytes()).hexdigest())


def validation(symmetric,full,base_field,space,s,vec):
    weights=vec.reshape(2,85); tensors=weights[:,:-1].reshape(2,4,21)
    sym=np.column_stack((tensors[:,:,:11].reshape(2,-1),weights[:,-1])).ravel()
    ext=s*tensors[0,:,11:]+s*(1-s)*tensors[1,:,11:]
    B,dt,dtt=full['B'],full['dt'],full['dtt']
    fs,dfs=full['fields'][11:],full['df'][11:]
    field=lambda v,w: np.einsum('rx,rh,huc->xuc',v,ext,w,optimize=True)
    X,U,T,TT=base_field
    extended=X+field(B,fs),U+field(B,dfs),T+field(dt,fs),TT+field(dtt,fs)
    return base.bridge_metrics(symmetric,extended,space,s,sym,pairs=s in TRAIN)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--geometry',choices=['published','short-wide'],required=True)
    ap.add_argument('--previous-summary',required=True,help='r938_ruled_pole.json containing actual fitted 90')
    ap.add_argument('--checkpoint',help='physical_r938_n320_m1152_x49.npz (published metric only)')
    ap.add_argument('--levels',type=base.levels,default=base.levels('128:10:120:35,192:16:240:49,256:22:360:65'))
    ap.add_argument('--iterations',type=int,default=12)
    ap.add_argument('--output',default='r938_helical_mantle.json')
    ap.add_argument('--state-dir',default='r938_helical_mantle_states')
    args=ap.parse_args()
    if args.geometry=='short-wide' and args.checkpoint:
        ap.error('earlier physical ring checkpoints use another initial metric')
    if any(n%4 or n<64 or m<4 or m>n//3 or st<16 or nt<9 for n,m,st,nt in args.levels):
        ap.error('levels are angular:retained_frequency:bend_steps:bridge_radial_nodes')
    geometry(args.geometry); base.disk=interface
    prev=np.load(args.checkpoint) if args.checkpoint else None
    seed,origin=seed_from_previous(args.previous_summary)
    dest=Path(args.state_dir); dest.mkdir(parents=True,exist_ok=True)
    result=dict(geometry=args.geometry,ring=[base.old.LENGTH,base.old.BULGE],turn_radius=base.RF,
                seed=origin,pole='k=1+1.5s,tau=1.2s',training=TRAIN,all_times=TIMES,
                source_hash=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),levels=[])
    t0=time.perf_counter_ns(); fitted=None
    for n,m,steps,nt in args.levels:
        tic=time.perf_counter_ns(); u=np.arange(n)*2*np.pi/n
        profile=base.Profile(max(384,2*steps)); phi,re=base.ring_labels(u)
        info=dict(n=n,modes=m,bend_steps=steps,radial_nodes=nt,source_profile=base.profile_checks(profile),
                  straight_length=profile.S,trace=[],bridge=[])
        poses={}; saved=dict(u=u,theta_ring=phi,r_ring=re); recorded={}
        for s in TIMES:
            rec=dict(s=s,polar_boundary=check_pole(base.D,u,s,profile),
                     spherical_shoulder_start=check_pole(base.DS-base.EPS,u,s,profile))
            try:
                trace,cone,far=base.trace(profile,u,1-s,m,steps)
            except (ValueError,FloatingPointError) as exc:
                trace,cone,far=dict(guard=str(exc)),None,None
            trace.pop('eta',None); rec['trace']=trace
            waist=base.old.oval(s,n)[0]
            key='s'+str(round(1000*s))
            if cone is not None:
                pose,angle,rate=registered_pose(cone,waist)
                poses[s]=pose
                saved[key+'_cone_XVA']=pose; saved[key+'_pose_angle']=angle
                rec['rigid_azimuth']=angle; rec['pose_nondegeneracy']=rate
                if far is not None:
                    xf=base.trig(rotate(far[0],angle),phi)
                    saved[key+'_far_XV']=rotate(np.stack(far),angle)
                    rec['waist_chords']=base.physical_necessity(xf,waist,re,'physical waist')
                    if prev is not None and key+'_cut_XVA' in prev:
                        c=base.trig(prev[key+'_cut_XVA'][0],u)
                        rec['prior_cut_chords']=base.physical_necessity(xf,c,re-base.two.CUT,'published real r=.14')
            recorded[s]=rec; info['trace'].append(rec)
        if len(poses)==len(TIMES):
            sym,full=chart_pair(profile,u,nt); sspace=base.workspace(sym); space=base.workspace(full)
            X,V,N,_,_,_,beta_prime,*_=profile.source(profile.outer,u)
            ref=np.stack((X,V,-beta_prime*N))
            fields={s:base.boundary(full,ref,poses[s],s) for s in TIMES}
            if fitted is None:
                iu=np.arange(0,n,math.gcd(n,max(1,n//40)))
                ix=np.unique([np.argmin(abs(full['t']-x)) for x in np.linspace(0,full['end'],min(31,nt))])
                groups=[base.design_sample(full,fields[s],space,s,ix,iu) for s in TRAIN[1:]]
                fitted,hist=base.fit(groups,seed,args.iterations)
                info['train_squared_residual_history']=hist
            info['coefficients']=fitted.tolist()
            for s in TIMES:
                rep=validation(sym,full,fields[s],sspace,s,fitted)
                rep['gram_previous_seed']=validation(sym,full,fields[s],sspace,s,seed)['gram_op']
                info['bridge'].append(rep)
        else: info['bridge_unavailable_times']=[s for s in TIMES if s not in poses]
        file=dest/f'helical_{args.geometry}_n{n}_m{m}.npz'
        np.savez_compressed(file,**saved)
        info['state_file']=dict(name=file.name,bytes=file.stat().st_size,sha256=hashlib.sha256(file.read_bytes()).hexdigest())
        info['elapsed_ns']=time.perf_counter_ns()-tic
        result['levels'].append(info); result['total_elapsed_ns']=time.perf_counter_ns()-t0
        Path(args.output).write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
        print(json.dumps({'geometry':args.geometry,'n':n,'source_real_profile':info['source_profile']['whole']['max_abs'],
                          'cone_states':len(poses),'far_states':sum('waist_chords' in c for c in info['trace']),
                          's1_bridge':info['bridge'][-1]['gram_op'] if info['bridge'] else None}),flush=True)


if __name__=='__main__':
    main()
