"""Independent whole-surface search at every 0.1 degree, q151 natural shape A.

Searches 0..90 degrees. The 90..180 degree envelopes follow from reflection
u -> -u. Half-turn periodicity then covers 180..360 degrees. Fields at each
winning point are reevaluated using the actual, unresampled R152 jets. Upper
and lower hemispheres give the same scalar extrema, with z mirrored.
"""
import argparse
import csv
import ctypes
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

import numpy as np
from scipy.optimize import minimize
from scipy.signal import resample

from koiter import forms,surface_fields
from q151_geometry import Q151Geometry,INNER,OUTER

NF=1800
NP=NF//2+1
PHASE_STEP=180/NF
FIELDS=('strain','vm')
CHARTS=('shoulder','cap')
KERNEL=r'''
#include <math.h>
#include <stddef.h>
/* Per material ring: two symmetric tensors P_f = a/2 +/- h*b/2,
   expressed in the target orthonormal frame, and the inverse natural
   metric at u. Differences of P are the two face Green strains. */
static inline void response(const double *at, const double *to, double *strain, double *vm2) {
    const double i=at[6], j=at[7], k=at[8], invdet=i*k-j*j;
    const double hydro=1300.0/(1.0-0.38), dev=1300.0/(1.0+0.38);
    *strain=0.0;
    *vm2=0.0;
    for (int f=0; f<2; f++) {
        const int o=3*f;
        const double x=to[o]-at[o], y=to[o+1]-at[o+1], z=to[o+2]-at[o+2];
        const double tr=i*x+2*j*y+k*z;
        const double gap2=fmax(0.0,tr*tr-4*invdet*(x*z-y*y));
        *strain=fmax(*strain,0.5*(fabs(tr)+sqrt(gap2)));
        *vm2=fmax(*vm2,0.25*(hydro*hydro*tr*tr+3*dev*dev*gap2));
    }
}
void sweep(const double *table, int nr, int n, int step, int np,
           double *best, int *best_r, int *best_u) {
    for (int p=0; p<np; p++) {
        double peak[2]={-1,-1}; int ir[2]={0,0}, iu[2]={0,0};
        for (int r=0; r<nr; r++) {
            const double *base=table+9*(size_t)r*n;
            for (int u=0; u<n; u+=step) {
                int v=u-p; if (v<0) v+=n;
                double strain,vm2;
                response(base+9*u,base+9*v,&strain,&vm2);
                if (strain>peak[0]) {peak[0]=strain; ir[0]=r; iu[0]=u;}
                if (vm2>peak[1]) {peak[1]=vm2; ir[1]=r; iu[1]=u;}
            }
        }
        /* Each radial block nominates two candidates. Check adjacent stored
           rings and every output angular step around BOTH nominations. */
        int initial_r[2]={ir[0],ir[1]}, initial_u[2]={iu[0],iu[1]};
        for (int field=0; field<2; field++) {
            for (int shift=-1; shift<=1; shift++) {
                int r=initial_r[field]+shift; if (r<0 || r>=nr) continue;
                const double *base=table+9*(size_t)r*n;
                for (int du=-step; du<=step; du++) {
                    int u=(initial_u[field]+du+n)%n, v=(u-p+n)%n;
                    double strain,vm2; response(base+9*u,base+9*v,&strain,&vm2);
                    if (strain>peak[0]) {peak[0]=strain; ir[0]=r; iu[0]=u;}
                    if (vm2>peak[1]) {peak[1]=vm2; ir[1]=r; iu[1]=u;}
                }
            }
        }
        best[2*p]=peak[0]; best[2*p+1]=sqrt(peak[1]);
        best_r[2*p]=ir[0]; best_r[2*p+1]=ir[1];
        best_u[2*p]=iu[0]; best_u[2*p+1]=iu[1];
    }
}
'''


def compile_kernel(work):
    digest=hashlib.sha256(KERNEL.encode()).hexdigest()[:12]
    work.mkdir(parents=True,exist_ok=True)
    lib=work/f'envelope-{digest}.so'
    if not lib.exists():
        with tempfile.TemporaryDirectory(dir=work) as tmp:
            src=Path(tmp)/'sweep.c'
            out=Path(tmp)/'sweep.so'
            src.write_text(KERNEL)
            subprocess.run([shutil.which('cc') or 'cc','-std=c11','-O3','-shared','-fPIC',
                            str(src),'-lm','-o',str(out)],check=True)
            out.replace(lib)
    fn=ctypes.CDLL(str(lib.resolve())).sweep
    dbl=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
    ids=np.ctypeslib.ndpointer(dtype=np.int32,flags='C_CONTIGUOUS')
    fn.argtypes=[dbl]+[ctypes.c_int]*4+[dbl,ids,ids]
    fn.restype=None
    return fn


def stations(geom,quarters):
    knots=geom.rep.x
    q=np.r_[(knots[:-1,None]+np.diff(knots)[:,None]*np.arange(quarters)/quarters).ravel(),
            knots[-1]]
    cap=np.unique(np.r_[np.geomspace(INNER,OUTER,32*quarters+1),
                        np.linspace(OUTER,geom.R,64*quarters+1)])
    return (q,cap)


def source_forms(geom,chart,q,u):
    return forms(tuple(v*(150/geom.height) for v in geom.jets(chart,q,u)))[:2]


def angular_table(geom,chart,q,nb):
    u=np.arange(nb)*np.pi/nb
    a,b=source_forms(geom,chart,q,u)
    E,G=geom.target(chart,q)
    factors=(150/geom.height)*np.sqrt(np.column_stack((E,G)))
    scale=factors[:,:,None]*factors[:,None,:]
    a/=scale[:,None,:,:]
    b/=scale[:,None,:,:]
    inv=np.linalg.inv(a)
    # Differences across a material ring cancel its angle-independent offset.
    parts=[a/2-.3*b,a/2+.3*b,inv]
    packs=[]
    for i,x in enumerate(parts):
        x=x[:,:,[0,0,1],[0,1,1]]
        if i<2:
            x=x-x.mean(axis=1,keepdims=True)
        packs.append(x)
    return np.ascontiguousarray(resample(np.concatenate(packs,axis=-1),NF,axis=1))


def independent_interpolation_check(geom,nb):
    rng=np.random.default_rng(151)
    checks={}
    for chart,rad in [('shoulder',np.r_[.012,.0323899,.285644178474,.318,.85,1.72,geom.L]),
                      ('cap',np.r_[2e-9,3.5e-7,.021,.15,geom.R])]:
        tab=angular_table(geom,chart,rad,nb)
        ui=rng.integers(0,NF,size=48)
        vi=(ui-rng.integers(1,NF//2+1,size=len(ui)))%NF
        u=np.pi*np.r_[ui,vi]/NF
        a,b=source_forms(geom,chart,rad,u)
        ep,vm=surface_fields(a[:,len(ui):],b[:,len(ui):],a[:,:len(ui)],b[:,:len(ui)])
        exact=(np.max(abs(ep),axis=(-1,-2)),np.max(vm,axis=-1))
        cur=tab[:,ui]
        mov=tab[:,vi]
        diff=(mov[...,:6]-cur[...,:6]).reshape(len(rad),len(ui),2,3)
        inv=cur[...,6:]
        tr=inv[...,0,None]*diff[...,0]+2*inv[...,1,None]*diff[...,1]+inv[...,2,None]*diff[...,2]
        dt=(inv[...,0]*inv[...,2]-inv[...,1]**2)[...,None]*(diff[...,0]*diff[...,2]-diff[...,1]**2)
        gap=np.sqrt(np.maximum(0,tr**2-4*dt))
        strain=np.max((abs(tr)+gap)/2,axis=-1)
        stress=np.max(.5*np.hypot((1300/.62)*tr,np.sqrt(3)*(1300/1.38)*gap),axis=-1)
        checks[chart]=dict(points=len(rad)*len(ui),max_abs_strain_difference=float(np.max(abs(strain-exact[0]))),
                           max_abs_VM_difference_MPa=float(np.max(abs(stress-exact[1]))))
    return checks


def scan(geom,charts,nb,step,ckpt,kernel,level):
    ckpt.mkdir(parents=True,exist_ok=True)
    data=ckpt/(level+'-scan.npz')
    version=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    best=np.full((2,NP,2),-1.)
    rid=np.zeros((2,NP,2),np.int32)
    uid=np.zeros_like(rid)
    done=np.zeros(2,int)
    if data.exists():
        with np.load(data,allow_pickle=False) as z:
            if z['version'].item()==version:
                best,rid,uid,done=(z[k].copy() for k in ('best','rid','uid','done'))
    started=time.monotonic()
    for ci,(chart,rad) in enumerate(zip(CHARTS,charts)):
        for i in range(int(done[ci]),len(rad),24):
            q=rad[i:i+24]
            table=angular_table(geom,chart,q,nb)
            mx=np.zeros((NP,2))
            r=np.zeros((NP,2),np.int32)
            u=np.zeros_like(r)
            kernel(table,len(q),NF,step,NP,mx,r,u)
            take=mx>best[ci]
            best[ci][take]=mx[take]
            rid[ci][take]=i+r[take]
            uid[ci][take]=u[take]
            done[ci]=i+len(q)
            if (i//24)%8==0 or done[ci]==len(rad):
                tmp=data.with_suffix('.tmp.npz')
                np.savez_compressed(tmp,best=best,rid=rid,uid=uid,done=done,version=version)
                tmp.replace(data)
                print(level,chart,done[ci],'of',len(rad),f'{time.monotonic()-started:.1f}s',flush=True)
    return best,rid,uid


def point_responses(geom,chart,r,material,shifted,alpha_deg):
    u=np.deg2rad(np.r_[material,shifted])
    X=tuple(x*(150/geom.height) for x in geom.jets(chart,[r],u))
    a,b,_,_=forms(X)
    n=len(material)
    ep,vm=surface_fields(a[0,n:],b[0,n:],a[0,:n],b[0,:n])
    xyz=X[0][0,n:].copy()
    c,s=np.cos(np.deg2rad(alpha_deg)),np.sin(np.deg2rad(alpha_deg))
    x,y=xyz[:,0].copy(),xyz[:,1].copy()
    xyz[:,0]=c*x-s*y
    xyz[:,1]=s*x+c*y
    return ep,vm,xyz


def direct_batch(geom,charts,best,rid,uid,start,stop):
    recs=[{} for _ in range(start,stop)]
    keys={}
    for p in range(start,stop):
        if p==0:
            continue
        for f in range(2):
            ci=int(np.argmax(best[:,p,f]))
            k=int(rid[ci,p,f])
            keys.setdefault((ci,k),[]).append((f,p,int(uid[ci,p,f])))
    for (ci,k),items in keys.items():
        chart=CHARTS[ci]
        r=charts[ci][k]
        fields,p,ui=np.array(items).T
        alpha=p*PHASE_STEP
        mat=ui*PHASE_STEP
        ep,vm,xyz=point_responses(geom,chart,r,mat,mat-alpha,alpha)
        for j,f in enumerate(fields):
            if f==0:
                face,principal=np.unravel_index(np.argmax(abs(ep[j])),ep[j].shape)
                val=abs(ep[j,face,principal])
                tagged=float(ep[j,face,principal])
            else:
                face=np.argmax(vm[j])
                val=vm[j,face]
                tagged=float(val)
            recs[p[j]-start][FIELDS[f]]=dict(value=float(val),chart=chart,q=float(r),u=float(mat[j]),
                       face=('outer','inner')[face],signed=tagged,xyz=xyz[j].tolist(),
                       resampling_error=abs(float(val)-best[ci,p[j],f]))
    return recs


def direct_all(geom,charts,best,rid,uid,ckpt,level):
    ledger=ckpt/(level+'-direct.jsonl')
    # Write through as the phase blocks complete, preserving partial source readback.
    rows=[]
    with ledger.open('w') as stream:
        for start in range(0,NP,75):
            new=direct_batch(geom,charts,best,rid,uid,start,min(start+75,NP))
            for p,row in enumerate(new,start):
                stream.write(json.dumps(dict(phase_index=p,fields=row),separators=(',',':'))+'\n')
            stream.flush()
            rows.extend(new)
    return rows


def output_rows(rows):
    for p in range(2*NF+1):
        phase=p%NF
        mirror=phase>NF//2
        idx=(NF-phase) if mirror else phase
        record={'alpha_deg':f'{p*PHASE_STEP:.1f}'}
        for name,key in (('strain','max_abs_principal_strain'),('vm','max_von_mises_MPa')):
            row=rows[idx].get(name)
            record[key]=f"{row['value']:.11g}" if row else '0'
            for col in ['chart','q_model','u_deg','hemisphere','face','x_mm','y_mm','z_mm']:
                record[name+'_'+col]=''
            if row:
                u=(-row['u'])%360 if mirror else row['u']
                x,y,z=row['xyz']
                values=(row['chart'],f"{row['q']:.12g}",f'{u:.4f}','upper',row['face'],
                        f'{x:.8f}',f'{-y if mirror else y:.8f}',f'{z:.8f}')
                for col,v in zip(['chart','q_model','u_deg','hemisphere','face','x_mm','y_mm','z_mm'],values):
                    record[name+'_'+col]=v
            if name=='strain':
                record['signed_extremal_principal_strain']=f"{row['signed']:.11g}" if row else '0'
        yield record


def local_checks(geom,rows):
    reports=[]
    for angle in (5.,15.,30.,45.,60.,75.,81.7,90.):
        for name in FIELDS:
            row=rows[round(angle/PHASE_STEP)][name]
            q,u=row['q'],np.deg2rad(row['u'])
            chart=row['chart']
            rad=geom.rep.x if chart=='shoulder' else np.linspace(INNER,geom.R,258)
            k=np.searchsorted(rad,q)
            lo,hi=rad[max(0,k-2)],rad[min(len(rad)-1,k+2)]
            def value(x):
                d=np.rad2deg(x[1])
                ep,vm,_=point_responses(geom,chart,x[0],np.array([d]),np.array([d-angle]),np.array([angle]))
                return float(np.max(abs(ep)) if name=='strain' else np.max(vm))
            # Powell independently explores both material directions within nearby
            # intervals. Retain the original point if a one-sided knot cusp wins.
            res=minimize(lambda x:-value(x),[q,u],method='Powell',
                         bounds=[(lo,hi),(u-.025,u+.025)],
                         options=dict(xtol=1e-9,ftol=1e-11,maxiter=35))
            x,val=(res.x,-res.fun) if -res.fun>row['value'] else ([q,u],row['value'])
            reports.append(dict(alpha_deg=angle,field=name,raw=row['value'],polished=float(val),
                                q=float(x[0]),u_deg=float(np.rad2deg(x[1])%180),
                                delta=float(val-row['value'])))
    return reports

def save_table(rows,path):
    data=output_rows(rows)
    first=next(data)
    tmp=path.with_suffix('.tmp.csv')
    with tmp.open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(first))
        writer.writeheader()
        writer.writerow(first)
        writer.writerows(data)
    tmp.replace(path)


def execute(args):
    geo=Q151Geometry.from_cache(args.cache)
    fn=compile_kernel(args.cache/'mechanics-envelope-build')
    args.out.mkdir(exist_ok=True,parents=True)
    args.checkpoint.mkdir(exist_ok=True,parents=True)
    audit={'geometry':'R152 marked q151, natural shape A, 150 mm pole separation, 0.6 mm wall',
           'law':'Koiter face strains, plane stress, E 1300 MPa, nu 0.38',
           'phase_step_deg':PHASE_STEP,
           'independent_phases':'901 phases 0..90 deg, including endpoints; no interpolation between phases',
           'extension':'reflection alpha -> -alpha, u -> -u and y -> -y; exact 180 deg period',
           'location':'upper representative, lower counterpart reflects z; half-turn partner also exists. The two faces may be tied to source metric tolerance. Blank coordinates mean every point ties at zero.',
           'scope':'numerical whole-surface extrema; radial and material-angle grids refined. No continuous upper certificate.',
           'levels':{}}
    all_rows={}
    for level,divisions,nb,step in (('coarse',2,180,10),('fine',4,360,5)):
        qi=stations(geo,divisions)
        best,rid,uid=scan(geo,qi,nb,step,args.checkpoint,fn,level)
        interpolation=independent_interpolation_check(geo,nb)
        rows=direct_all(geo,qi,best,rid,uid,args.checkpoint,level)
        all_rows[level]=rows
        peaks={}
        for field in FIELDS:
            p=max(range(1,NP),key=lambda p:rows[p][field]['value'])
            peaks[field]=dict(alpha_deg=p*PHASE_STEP,**rows[p][field])
        ratios=np.max(best[1,1:,:]/best[0,1:,:],axis=0)
        info=dict(real_radial_subdivisions_per_original_shoulder_span=divisions,
                  shoulder_radial_rows=len(qi[0]),cap_radial_rows=len(qi[1]),
                  source_angular_nodes_per_half_turn=nb,independent_full_ring_search_step_deg=step*PHASE_STEP,
                  fine_angular_search_step_deg=PHASE_STEP,
                  method='In each block of 24 meridian stations independently sweep all material angles for each phase. Refine both nominated rings and their neighbors in angle. Fourier resample orthonormalized face tensors and inverse metric, then use original jets at each winner.',
                  cap_treatment='Original log-flattened cap scanned for both invariants, including seam. r<=1e-9 is exactly phase independent, giving zero face response.',
                  cap_max_over_phases=dict(strain=float(best[1,:,0].max()),vm_MPa=float(best[1,:,1].max())),
                  max_cap_to_shoulder_ratio_over_nonzero_phases=dict(strain=float(ratios[0]),vm=float(ratios[1])),
                  Fourier_vs_original_jet_checks=interpolation,
                  max_recomputed_winner_discrepancies={f:max(r[f]['resampling_error'] for r in rows[1:]) for f in FIELDS},
                  phase_grid_peaks=peaks)
        audit['levels'][level]=info
        (args.checkpoint/(level+'-audit.json')).write_text(json.dumps(info,indent=2)+'\n')
        if level=='fine':
            save_table(rows,args.out/'phase_surface_envelope_A.csv')
        print(level,'sweep and readback complete',json.dumps(peaks),flush=True)
    comparisons={}
    for field in FIELDS:
        coarse=np.array([0.]+[r[field]['value'] for r in all_rows['coarse'][1:]])
        fine=np.array([0.]+[r[field]['value'] for r in all_rows['fine'][1:]])
        err=abs(fine-coarse)
        k=int(np.argmax(err))
        comparisons[field]=dict(max_absolute=float(err[k]),phase_deg_at_max_absolute=k*PHASE_STEP,
                                max_relative_excluding_zero=float(np.max(err[1:]/fine[1:])),
                                sample_phases=[dict(deg=i*PHASE_STEP,coarse=float(coarse[i]),fine=float(fine[i]))
                                               for i in (1,10,50,150,300,450,600,750,817,900)])
    audit['coarse_fine_comparison']=comparisons
    audit['local_polishing_selected_phases']=local_checks(geo,all_rows['fine'])
    audit['CSV']='3601 regularly spaced phase rows. Coordinates xyz_mm of the current material point in laboratory frame. The CSV contains the source-evaluated fine-grid winners. Separately polished extrema at selected phases appear only in this audit.'
    (args.out/'phase_surface_envelope_audit.json').write_text(json.dumps(audit,indent=2,allow_nan=False)+'\n')
    print('finished',flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--checkpoint',type=Path,required=True,
                   help='Small durable scan and direct-readback checkpoints outside the Git repository')
    execute(p.parse_args())
