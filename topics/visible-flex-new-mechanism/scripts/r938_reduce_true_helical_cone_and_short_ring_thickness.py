#!/usr/bin/env python3
"""Reduce saved short-wide physical states. No pole, cone, ring or bend marching.

For a rotating reference dv²+p(v)² dtheta² put L=II_tt,M=II_vt,N=II_vv.
Codazzi yields L_v=M_theta+(p'/p)L+pp'N. Across the 2epsilon outer
shoulder, |S|<=B implies |int_I (L+ - L-)|<=B Delta pmax(2+2|I|).
At the positive end K+, |L+|>=p+² K+/B, of one sign all around. Thus
a negatively reported slack is a sampled incompatibility at this input.
The rho=.235 criterion and diameter-upper sufficient bound are reported
separately from the genuine necessary curvature B=10/2.060. The latter
uses the proven ideal initial pole height >1.0305 with <.00013 smoothing.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np

import r938_helical_pole_true_mantle_and_full_chiral_cap_bridge as he
import r938_true_rotational_mantle_rulings_and_full_material_bridge as base


def info_hash(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def windows(L,pmax,required,span,B):
    n=len(L); du=2*np.pi/n; records=[]
    for sigma in (.05,.1,.2,.4,.8,1.6,3.14,2*np.pi):
        k=max(1,min(n,round(sigma/du))); w=k*du
        integral=sum(np.roll(L,-j) for j in range(1,k)) if k>1 else np.zeros(n)
        mean=(.5*(L+np.roll(L,-k))+integral)/k
        err=B*span*pmax*((0 if k==n else 2/w)+2)
        slack=np.abs(mean)+err-required
        i=int(np.argmin(slack))
        records.append(dict(width=w,angle_start=i*du,mean_L=float(mean[i]),
                       shoulder_bound=float(err),required=float(required),slack=float(slack[i])))
    return records


def cone_test(state,profile,B):
    X,V,_=state; u=np.arange(len(X))*2*np.pi/len(X)
    p=float(profile.p(profile.outer)); vplus=profile.switch[1]+base.EPS
    pplus=float(profile.p(vplus)); beta,db=profile.angle(vplus)
    K=db*np.sin(beta)/pplus
    T=base.deriv(X); T2=base.deriv(X,2)
    raw=np.cross(V,T); area=np.linalg.norm(raw,axis=1)
    N=raw/area[:,None]
    L=base.dot(N,T2); M=base.dot(N,base.deriv(V))
    ell=-L/p**2; mixed=-M/p
    gerr=max(np.max(abs(base.dot(T,T)/p**2-1)),np.max(abs(base.dot(V,T)/p)),np.max(abs(base.dot(V,V)-1)))
    rec=dict(gram_three_max=float(gerr),min_signed_ell=float(ell.min()),max_signed_ell=float(ell.max()),
             max_abs_mixed=float(np.max(abs(mixed))),K_positive_edge=float(K),B=B)
    if np.min(ell)>0 and np.max(ell)<B:
        lo=-B*ell-B*mixed*mixed/(B+ell); hi=B*ell-B*mixed*mixed/(B-ell)
        im=int(np.argmin(hi)); jm=int(np.argmax(lo))
        rec['admissible_common_K_at_cone']=dict(lower=float(lo[jm]),upper=float(hi[im]),
               lower_u=float(u[jm]),upper_u=float(u[im]),contains_zero=bool(lo[jm]<=0<=hi[im]))
    rec['weak_intervals']=windows(L,max(p,pplus),pplus**2*K/B,vplus-profile.outer,B)
    rec['worst_slack']=min(a['slack'] for a in rec['weak_intervals'])
    return rec


def distance(X):
    return np.linalg.norm(X[:,None]-X[None,:],axis=2)


def far_test(xv,u,phi,re,s,B):
    f=base.trig(xv[0],phi); v=-base.trig(xv[1],phi)
    v/=np.linalg.norm(v,axis=1)[:,None]
    target=base.old.oval(s,len(u))[0].copy(); target[:,2]+=re
    # |int(V-e_z)| <= 4(1-cos(Br/2))/B. The sine-squared form is stable.
    err=8*np.sin(B*re/4)**2/B
    dd=np.abs(distance(f)-distance(target))-err[:,None]-err[None,:]
    i,j=np.unravel_index(np.argmax(dd),dd.shape)
    ff=f-f.mean(axis=0); tt=target-target.mean(axis=0)
    U,_,VT=np.linalg.svd(ff.T@tt); opt=U@VT
    res=np.linalg.norm(ff@opt-tt,axis=1)
    angles=np.arccos(np.clip(v@v.T,-1,1))-B*(re[:,None]+re[None,:])-2*np.arcsin(.00019)
    return dict(max_pair_excess=float(dd[i,j]),pair_angles=[float(u[i]),float(u[j])],
                kabsch_O3_rms=float(np.sqrt(np.mean(res**2))),necessary_rms=float(np.sqrt(np.mean(err**2))),
                max_point_after_rms_fit=float(res.max()),label_window_max=float(err.max()),
                max_tangent_pair_angle_excess=float(angles.max()),
                tangent_note='at radius one |c|<.00019 accounts for source oblique ray at far rim')


def cone_axis_envelope(state,profile,u,re,s,B):
    C,V,_=state; W=base.old.oval(s,len(u))[0]
    out=[]; x,w=np.polynomial.legendre.leggauss(96)
    for i in (0,len(u)//4):
        j=i+len(u)//2; vec=C[i]-C[j]; axis=vec/np.linalg.norm(vec)
        # Reflection symmetry of the SOURCE makes these radial geodesics exact
        # and their two lengths equal; no symmetry of the trial is presumed.
        t0=float(re[i]+profile.far-profile.outer)
        end=[np.arcsin(np.clip(side,-1,1)) for side in [-V[i]@axis,V[j]@axis]]
        def upper(t):
            f=np.sin(np.minimum(np.pi/2,B*t))
            b=np.mean([np.sin(np.minimum(np.pi/2,e+B*(t0-t))) for e in end],axis=0)
            return np.minimum(f,b)
        # Rigorous upper bound on the quadrature error through a simple
        # Lipschitz midpoint estimate; each summand and their minimum are B-Lipschitz.
        count=2048; mid=(np.arange(count)+.5)*t0/count
        upper_bound=t0*np.mean(upper(mid))+B*t0*t0/(4*count)
        approx=t0*.5*np.dot(w,upper(t0*(x+1)/2))
        actual=np.linalg.norm(vec)/2; start=np.linalg.norm(W[i]-W[j])/2
        out.append(dict(axis=float(u[i]),radius=actual,waist_half_chord=start,material_length=t0,
                   terminal_projected_angles=[float(x) for x in end],gain_upper=float(upper_bound),
                   quadrature_gain=float(approx),excess=float(actual-start-upper_bound)))
    return out


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--summary',required=True); ap.add_argument('--states-dir',required=True)
    ap.add_argument('--output',default='r938_short_wide_weak_shoulder.json')
    args=ap.parse_args(); tic=time.perf_counter_ns()
    summary=json.loads(Path(args.summary).read_text())
    if summary['geometry']!='short-wide': raise ValueError('wrong physical source')
    he.geometry('short-wide')
    data=dict(summary_sha256=info_hash(args.summary),source_sha256=info_hash(__file__),levels=[])
    bounds={'necessary_Dlower':10/2.060,'sufficient_Dupper':10/2.081,'strong_R':1/.235}
    for row in summary['levels']:
        file=Path(args.states_dir)/row['state_file']['name']
        if info_hash(file)!=row['state_file']['sha256']: raise ValueError('physical NPZ hash mismatch')
        st=np.load(file); p=he.IntegratedProfile(max(384,2*row['bend_steps']))
        u,phi,re=[st[k] for k in ('u','theta_ring','r_ring')]
        if row['n']!=len(u): raise ValueError('grid mismatch')
        level=dict(n=len(u),state_sha256=info_hash(file),times=[])
        for tr in row['trace']:
            s=tr['s']; k='s'+str(round(s*1000))
            rec=dict(s=s,cone={},far={},axis={})
            for name,B in bounds.items():
                if k+'_cone_XVA' in st:
                    rec['cone'][name]=cone_test(st[k+'_cone_XVA'],p,B)
                    rec['axis'][name]=cone_axis_envelope(st[k+'_cone_XVA'],p,u,re,s,B)
                if k+'_far_XV' in st:
                    rec['far'][name]=far_test(st[k+'_far_XV'],u,phi,re,s,B)
            level['times'].append(rec)
        data['levels'].append(level)
        brief=[dict(s=r['s'],weak=r['cone'].get('necessary_Dlower',{}).get('worst_slack'),
                    upper_K=r['cone'].get('necessary_Dlower',{}).get('admissible_common_K_at_cone',{}).get('upper'),
                    far_pair=r['far'].get('necessary_Dlower',{}).get('max_pair_excess')) for r in level['times']]
        print(json.dumps(dict(n=level['n'],values=brief)),flush=True)
    data['elapsed_ns']=time.perf_counter_ns()-tic
    Path(args.output).write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')


if __name__=='__main__': main()
