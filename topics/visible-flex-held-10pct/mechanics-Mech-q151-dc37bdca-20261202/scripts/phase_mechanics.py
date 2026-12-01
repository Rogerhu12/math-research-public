"""q151 exact source jets: native-span quadrature, phase and thickness mechanics.
Large arrays belong in --cache, never in the repository. mm-N-MPa internally.
"""
import argparse,csv,json,platform,time
from pathlib import Path
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import minimize_scalar
from q151_geometry import Q151Geometry
from koiter import forms,contraction,vector,moment_spectra,thickness_spectrum,evaluate_spectrum,harmonic_table,energy,surface_fields,eig_generalized
MODES=(0,2,4,6,8,12,18)

def quadrature(geo,chart,order):
    nodes,weights=roots_legendre(order)
    if chart=='shoulder':breaks=geo.data['knots']
    else:breaks=np.unique(np.r_[np.geomspace(1e-9,1e-5,17),np.linspace(1e-5,geo.R,65)])
    mids=(breaks[1:]+breaks[:-1])/2;half=np.diff(breaks)/2
    return (mids[:,None]+half[:,None]*nodes).ravel(),(half[:,None]*weights).ravel()

def scaled(geo,chart,q,u,scale,alpha=0.,reference='q151'):
    return tuple(v*scale for v in geo.jets(chart,q,u,alpha=alpha,reference=reference))

def integrate(geo,nt,order,scale,outcache):
    u=np.arange(nt)*2*np.pi/nt;mom={ref:np.zeros((2,len(MODES),nt),complex) for ref in ['q151','revolution']}
    area={ref:0. for ref in mom};err=0.
    for chart in ['shoulder','cap']:
        qs,ws=quadrature(geo,chart,order)
        for start in range(0,len(qs),48):
            q,w=qs[start:start+48],ws[start:start+48]
            a,b,jac,n=forms(scaled(geo,chart,q,u,scale));target=geo.target(chart,q)
            ag=np.zeros_like(a);ag[...,0,0]=scale**2*target[0][:,None];ag[...,1,1]=scale**2*target[1][:,None]
            err=max(err,float(np.max(abs(eig_generalized(a-ag,ag)))))
            for ref in mom:
                if ref=='q151':a0,b0,j0=a,b,jac
                else:a0,b0,j0,_=forms(scaled(geo,chart,q,u,scale,reference=ref))
                dw=2*w[:,None]*2*np.pi/nt*j0;area[ref]+=float(dw.sum());k=contraction(a0,.38)
                for idx,f,f0,pref in [(0,a,a0,1300/(8*(1-.38**2))),(1,b,b0,1300/(24*(1-.38**2)))]:
                    mom[ref][idx]+=moment_spectra(vector(f),vector(f0),k,dw*pref,MODES)
        print(json.dumps(dict(stage='integrated',chart=chart,nt=nt,order=order)),flush=True)
    outcache.parent.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(outcache,**mom,modes=MODES,nt=nt,order=order,scale=scale,area_q151=area['q151'],area_revolution=area['revolution'],metric_error=err)
    return mom,area,err

def direct(geo,nt,order,scale,phases_deg,reference='q151',report_points=False):
    u=np.arange(nt)*2*np.pi/nt
    recs=[dict(alpha_deg=float(p),Um_Nmm=0.,Ub_Nmm=0.,max_surface_strain=0.,max_vm_MPa=0.,face_max_strain=[0.,0.],hotspot=None,stress_hotspot=None) for p in phases_deg]
    for chart in ['shoulder','cap']:
        qs,ws=quadrature(geo,chart,order)
        if report_points:
            extra=geo.data['knots'] if chart=='shoulder' else np.unique(np.r_[np.geomspace(1e-9,1e-5,41),np.linspace(1e-5,geo.R,193)])
            qs=np.r_[qs,extra];ws=np.r_[ws,np.zeros_like(extra)]
        for start in range(0,len(qs),48):
            q,w=qs[start:start+48],ws[start:start+48]
            a0,b0,j0,_=forms(scaled(geo,chart,q,u,scale,reference=reference));dw=2*w[:,None]*2*np.pi/nt*j0
            for rec in recs:
                jets=scaled(geo,chart,q,u,scale,alpha=np.deg2rad(rec['alpha_deg']));a,b,_,_=forms(jets)
                em,eb=energy(a,b,a0,b0,dw);rec['Um_Nmm']+=em;rec['Ub_Nmm']+=eb
                ep,vm=surface_fields(a,b,a0,b0);v=np.max(abs(ep),axis=(-1,-2));loc=np.unravel_index(np.argmax(v),v.shape)
                for face in range(2):rec['face_max_strain'][face]=max(rec['face_max_strain'][face],float(np.max(abs(ep[...,face,:]))))
                if v[loc]>rec['max_surface_strain']:
                    rec['max_surface_strain']=float(v[loc]);rec['hotspot']=dict(chart=chart,q_model=float(q[loc[0]]),u_rad=float(u[loc[1]]),xyz_mm=jets[0][loc].tolist(),both_faces_principal=ep[loc].tolist(),lower_hemisphere_mirror_also=True)
                v=np.max(vm,axis=-1);loc=np.unravel_index(np.argmax(v),v.shape)
                if v[loc]>rec['max_vm_MPa']:
                    rec['max_vm_MPa']=float(v[loc]);rec['stress_hotspot']=dict(chart=chart,q_model=float(q[loc[0]]),u_rad=float(u[loc[1]]),xyz_mm=jets[0][loc].tolist(),both_faces_vm_MPa=vm[loc].tolist())
        print(json.dumps(dict(stage='direct',chart=chart,phases=len(recs),reference=reference)),flush=True)
    return recs

def summary_spectrum(mem,bend):
    al=np.deg2rad(np.arange(0,180.00001,.1));c=mem+bend;U=evaluate_spectrum(c,al);tau=evaluate_spectrum(c,al,1)
    i=int(np.argmax(abs(tau)));j=int(np.argmax(U))
    opt=minimize_scalar(lambda x:-abs(evaluate_spectrum(c,[x],1)[0]),bounds=(al[i]-.002,al[i]+.002),method='bounded',options={'xatol':1e-13})
    return dict(energy_max_J=float(U[j]/1000),energy_max_angle_deg=float(np.rad2deg(al[j])),torque_peak_Nm=float(-opt.fun/1000),torque_peak_angle_deg=float(np.rad2deg(opt.x)%180),bending_torque_peak_Nm=float(np.max(abs(evaluate_spectrum(bend,al,1)))/1000),membrane_torque_peak_Nm=float(np.max(abs(evaluate_spectrum(mem,al,1)))/1000),initial_stiffness_Nm_per_rad=float(evaluate_spectrum(c,[0],2)[0]/1000),phase_zero_energy_Nmm=float(U[0]),membrane_max_J=float(np.max(evaluate_spectrum(mem,al))/1000),bending_max_J=float(np.max(evaluate_spectrum(bend,al))/1000))

def outputs(mom,nt,order,scale,area,metric,results):
    results.mkdir(parents=True,exist_ok=True);tag=f'n{nt}_g{order}';al=np.deg2rad(np.arange(0,360.00001,.1))
    summary=dict(n_angle=nt,gauss_order_native=order,scale_mm_per_model=scale,area_mm2=area,max_sampled_metric_error=metric,models={})
    for ref in mom:
        cm,cb=thickness_spectrum(*mom[ref],MODES);summary['models'][ref]=summary_spectrum(cm,cb)
        um=evaluate_spectrum(cm,al)/1000;ub=evaluate_spectrum(cb,al)/1000;tau=evaluate_spectrum(cm+cb,al,1)/1000
        with (results/f'phase_{ref}_{tag}.csv').open('w') as f:
            w=csv.writer(f);w.writerow(['alpha_deg','Um_J','Ub_J','U_J','dU_dalpha_Nm','restoring_torque_Nm']);w.writerows(zip(np.rad2deg(al),um,ub,um+ub,tau,-tau))
        rows=harmonic_table(cm+cb)
        with (results/f'harmonics_{ref}_{tag}.csv').open('w') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    sensitivity=[]
    for ref in mom:
        for delta in [.02,.05,.10]:
            for mode in [2,4,6]:
                for orient in np.linspace(0,2*np.pi/mode,9)[:-1]:
                    cm,cb=thickness_spectrum(*mom[ref],MODES,h=.6,delta=delta,mode=mode,angle=orient);row=summary_spectrum(cm,cb)
                    row.update(reference=ref,delta_h_mm=delta,mode=mode,orientation_deg=float(np.rad2deg(orient)));sensitivity.append(row)
    (results/f'thickness_{tag}.json').write_text(json.dumps(sensitivity,indent=2)+'\n')
    (results/f'phase_summary_{tag}.json').write_text(json.dumps(summary,indent=2)+'\n');return summary

def main():
    p=argparse.ArgumentParser();p.add_argument('--cache',type=Path,required=True);p.add_argument('--out',type=Path,default=Path(__file__).resolve().parents[1]/'results')
    p.add_argument('--nt',type=int,default=256);p.add_argument('--order',type=int,default=2);p.add_argument('--direct',action='store_true');p.add_argument('--direct-only',action='store_true')
    p.add_argument('--phases',default='0,5,15,30,45,60,75,90,105,120,135,150,165,175,180');p.add_argument('--reference',default='q151',choices=['q151','revolution'])
    a=p.parse_args();t=time.time();geo=Q151Geometry.from_cache(a.cache);scale=150/geo.height;tag=f'n{a.nt}_g{a.order}';f=a.cache/f'mechanics_phase_{tag}.npz'
    if not a.direct_only:
        if f.exists():
            d=np.load(f);mom={r:d[r] for r in ['q151','revolution']};area={r:float(d['area_'+r]) for r in mom};err=float(d['metric_error'])
        else:mom,area,err=integrate(geo,a.nt,a.order,scale,f)
        print(json.dumps(outputs(mom,a.nt,a.order,scale,area,err,a.out)),flush=True)
    if a.direct or a.direct_only:
        r=direct(geo,a.nt,a.order,scale,[float(x) for x in a.phases.split(',')],a.reference,True);a.out.mkdir(parents=True,exist_ok=True)
        (a.out/f'direct_{a.reference}_{tag}.json').write_text(json.dumps(r,indent=2)+'\n')
        print(json.dumps(dict(max_strain=max(x['max_surface_strain'] for x in r),max_vm_MPa=max(x['max_vm_MPa'] for x in r))),flush=True)
    print(json.dumps(dict(elapsed_s=time.time()-t,numpy=np.__version__,python=platform.python_version())),flush=True)
if __name__=='__main__':main()
