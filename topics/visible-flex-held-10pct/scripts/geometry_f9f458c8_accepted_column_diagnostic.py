"""Finite geometry diagnostics on the genuine accepted .256 prefix, without tail closure."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
from pathlib import Path
from types import SimpleNamespace
import json,sys
import numpy as np
from scipy.interpolate import PPoly
from hashlib import sha256
topic=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(topic/'scripts/resume_m3'))
import actual_m3_metric_model as model
receipt=json.loads((topic/'notes/2026-11-29-design-lambda256-M48-strict-accepted.json').read_bytes())
for key in ('run','physical'):
    if sha256(Path(receipt[key]['path']).read_bytes()).hexdigest()!=receipt[key]['sha256']:
        raise RuntimeError(f'Dated accepted {key} changed')
obj=model.load_model({'source_run':receipt['run']['path']})
pp=np.load(receipt['physical']['path'])
P=pp['p']
poly=PPoly.construct_fast(pp['c'],pp['x'],axis=1)
obj.initial(P)
f=obj.flow(P[0])
if f.end!=pp['x'][-1]:
    raise ValueError('Wrong physical chart')
rows=[]
for intervals,angular in ((96,384),(192,768)):
    s=np.unique(np.r_[np.linspace(0,f.end,intervals+1),f.prefix_end])
    p=SimpleNamespace(x=s,sol=poly,p=P)
    mean=f.height_integral(p,s,angular,6)
    B=f.basis(angular)[0]
    upper=[]
    for i in range(0,len(s),16):
        ss=s[i:i+16]
        positions=f.geo(ss,angular)['pos']+obj.q*f.values(poly(ss),B)
        positions[:,:,2]+=mean[i:i+len(ss),None]
        upper.append(positions)
    upper=np.concatenate(upper)
    rr=np.linalg.norm(upper[:,:,:2],axis=2);z=upper[:,:,2]
    xi=np.arange(13)*np.pi/36
    lo=np.linspace(0,np.pi/2,49)
    probes=[]
    for L in (0.,.30,.43,.54,.568):
        maximum=np.sqrt(rr*rr+(z+L/2)**2)
        ix=np.unravel_index(np.argmax(maximum),maximum.shape)
        width=0.
        for phi in xi:
            hor=upper[:,:,0]*np.cos(phi)+upper[:,:,1]*np.sin(phi)
            for t in lo:
                a,b=np.cos(t),np.sin(t)
                # Include both reflected halves. z may be outward only on sampled domains.
                hi=np.max(hor*a+np.abs(z+L/2)*b)
                low=np.min(hor*a-np.abs(z+L/2)*b)
                width=max(width,float(hi-low))
        probes.append(dict(total_length=L,max_sampled_centered_norm_twice=float(2*maximum[ix]),
                      radius_max_at_s=float(s[ix[0]]),finite_sampled_width_lower=width))
    # R59 reference at the same physical inlet. Use the actual binary profile;
    # differences from the exact-integral R59 reparametrization are unpaid.
    idx=s.tolist().index(f.prefix_end)
    bs=s[idx:]
    nodes,weight=np.polynomial.legendre.leggauss(6)
    hh=np.diff(bs)
    qr=(bs[:-1,None]+bs[1:,None]+hh[:,None]*nodes)/2
    ap=f.profile(qr.ravel())[1].reshape(qr.shape)
    br_h=mean[idx]+np.r_[0,np.cumsum(hh/2*(np.sqrt(1-ap**2)@weight))]
    posb=upper[idx:]
    bg=f.geo(bs,angular)['pos'].copy()
    bg[:,:,2]=br_h[:,None]
    err=np.linalg.norm(posb-bg,axis=2)
    zones={}
    for lo,hi in ((0,.20),(.20,.44),(.44,2.)):
        take=(bs-f.prefix_end>=lo)&(bs-f.prefix_end<=hi)
        nr=np.hypot(np.linalg.norm(posb[take,:,:2],axis=2),posb[take,:,2]+.284)
        zones[f'{lo:g}..{hi:g}']={'sampled_vector_perturbation_max':float(err[take].max()),
                                  'sampled_boosted_diameter_via_radius':float(2*nr.max())}
    first_sphere=np.hypot(rr[:idx+1],z[:idx+1]+.284)
    rows.append(dict(bridge_entrance_max_xy=float(rr[idx].max()),
          first_cycle_sampled_boosted_twice_radius=float(2*first_sphere.max()),
          bridge_zones=zones,radial_count=len(s),angular=angular,mean_method='source GL6 at specified radial partition; original all-knot mean not asserted identical',
          min_z=float(z.min()),max_z=float(z.max()),largest_horizontal_radius=float(rr.max()),
          bridge_inlet_mean=float(mean[s.tolist().index(f.prefix_end)]),cut_mean=float(mean[-1]),
          intrinsic_mesh_or_continuous_source_error_certified=False,probes=probes))
print(json.dumps(dict(run_sha256=receipt['run']['sha256'],physical_sha256=receipt['physical']['sha256'],
       source_frozen_delta=json.loads(Path(receipt['run']['path']).read_bytes())['frozen_profile']['delta'],
       scope='actual .256 source PPoly prefix only, finite GL and grid geometry; no design or reach certificate',rows=rows),indent=2))

