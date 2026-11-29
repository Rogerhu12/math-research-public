"""Finite full-prefix six-jet geometry on an actual accepted narrow-window field."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import argparse
from hashlib import sha256
import json
from pathlib import Path
from types import SimpleNamespace
import sys

import numpy as np
from scipy.interpolate import PPoly

from resume_f9f458c8_newton import make_model
sys.path.insert(0,str(Path(__file__).resolve().parent/'resume_m3'))
from audit_r59_bridge_perturbation import ExactBridgeReference
sys.path.insert(0,str(Path(__file__).resolve().parent/'resume_20261126'))
from material_design_continue import complete_initializer, original_finite_checks


def sampled(model,f,poly,knots,order_sep,angular):
    ids=np.linspace(0,len(knots)-1,order_sep+1,dtype=int)
    ss=np.unique(np.r_[knots[ids],np.linspace(0,f.end,order_sep+1),f.prefix_end])
    heights=f.height_integral(SimpleNamespace(x=ss,sol=poly),ss,angular,6)
    z0=heights[ss.tolist().index(f.prefix_end)]
    B,B1,B2=f.basis(angular)
    ref=ExactBridgeReference(f.port_data['cut'])
    scale=f.bridge.L/ref.L
    accum={}
    def update(name,data,s,kind='max'):
        aa=np.asarray(data)
        i,j=np.unravel_index(np.argmax(aa) if kind=='max' else np.argmin(aa),aa.shape)
        v=float(aa[i,j]); old=accum.get(name)
        if old is None or (v>old['value'] if kind=='max' else v<old['value']):
            accum[name]=dict(value=v,s=float(s[i]),psi_index=int(j))
    def norm(v):return np.linalg.norm(v,axis=-1)
    for start in range(0,len(ss),4):
        s=ss[start:start+4]; Y,Yp,Ypp=(poly(s,d) for d in range(3))
        fr,sp,dw=f.velocity_s(s,Y,Yp,B1,B2)
        g=fr['geo'];rho,v,d,dd=g['rho'],g['v'],fr['d'],fr['dd']
        col=lambda t: t[...,None]
        pos=g['pos']+model.q*f.values(Y,B)
        pos[:,:,2]+=heights[start:start+len(s),None]
        Fsc=g['s1']+model.q*f.values(Yp,B)
        Fssc=g['s2']+model.q*f.values(Ypp,B)
        Fsc[:,:,2]+=np.mean(fr['V'][:,:,2],axis=1)[:,None]
        Fssc[:,:,2]+=np.mean(dw[:,:,2],axis=1)[:,None]
        Fs=Fsc-col(v)*d;Fu=d/col(rho)
        Fuu=dd/col(rho)**2-d*col(g['rhop'])/col(rho)**3
        Fsu=(sp-col(g['vp'])*d-col(v)*dd)/col(rho)
        Fss=Fssc-2*col(v)*sp+col(v)**2*dd+col(v*g['vp']-g['vs'])*d
        a,ap,_=f.profile(s);aa=a[:,None,None];av=ap[:,None,None]
        H=(Fss,(Fsu-av/aa*Fu)/aa,(Fuu+aa*av*Fs)/aa**2)
        hn=np.sqrt(norm(H[0])**2+2*norm(H[1])**2+norm(H[2])**2)
        E=np.sum(Fs*Fs,-1); FF=np.sum(Fs*Fu,-1); G=np.sum(Fu*Fu,-1)
        det=E*G-FF**2
        normal=np.cross(Fu,Fs);normal/=col(norm(normal))
        L,M,N=[np.sum(x*normal,-1) for x in (Fss,Fsu,Fuu)]
        tr=(L*G-2*M*FF+N*E)/det
        K=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*(L*N-M*M)/det)))/2
        e=E-1;gerr=G/a[:,None]**2-1;cross=FF/a[:,None]
        metric=(abs(e+gerr)+np.sqrt((e-gerr)**2+4*cross**2))/2
        r_boost=2*np.sqrt(np.sum(pos[:,:,:2]**2,-1)+(pos[:,:,2]+.284)**2)
        suppt=np.sum(pos*normal,-1)
        for label, subset in [('cycle',s<=f.prefix_end),('bridge',s>=f.prefix_end)]:
            if subset.any():
                for name,dat,kind in [('hessian',hn,'max'),('K',K,'max'),
                        ('metric',metric,'max'),('boosted_D_via_radius',r_boost,'max'),('support',suppt,'min')]:
                    update(label+'_'+name,dat[subset],s[subset],kind)
        take=s>=f.prefix_end
        if take.any():
            t=s[take];xi=(t-f.prefix_end)/scale
            bg=ref.jets(xi,g['theta'][take],float(z0))
            R,RP=bg['a'][:,None,None],bg['ap'][:,None,None]
            V=pos[take]-bg['pos']; Vx=scale*Fs[take]-bg['sx']; Vt=Fu[take]-bg['st']
            Vxx=scale**2*Fss[take]-bg['sxx'];Vxt=scale*Fsu[take]-bg['sxt'];Vtt=Fuu[take]-bg['stt']
            h1=(Vxt-RP/R*Vt)/R;h2=(Vtt+R*RP*Vx)/R**2
            update('bridge_reference_e1',np.sqrt(norm(Vx)**2+norm(Vt/R)**2),t)
            update('bridge_reference_e2',np.sqrt(norm(Vxx)**2+2*norm(h1)**2+norm(h2)**2),t)
            for lab,lo,hi in [('left',0,.2),('middle',.2,.44),('right',.44,2)]:
                zone=(xi>=lo)&(xi<=hi)
                if zone.any():update('bridge_V_'+lab,norm(V[zone]),t[zone])
    return dict(radial=len(ss),angular=angular,mean_rule='GL6 on stated hybrid partition, finite angular mean',inlet_z=float(z0),cut_z=float(heights[-1]),maxima_and_minima=accum)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source_run',type=Path)
    args=parser.parse_args()
    run=json.loads(args.source_run.read_bytes())
    physical=args.source_run.parent/'physical.npz'
    checks=original_finite_checks(run)
    metric=run.get('prefix_audit',{}).get('metric_l1')
    if (not checks['solver_and_boundary_pass'] or not complete_initializer(args.source_run,run)
            or type(metric) not in (int,float) or not np.isfinite(metric) or not 0<=metric<=1e-6):
        raise ValueError('Require original RMS, physical boundary, finite metric, raw and physical gates')
    if run.get('fixed_metric_refinement') or run.get('actual_tail_requested'):
        raise ValueError('This probe expects a design-stage prefix')
    if run['core_settings']['halfwidth']!=.36:
        raise ValueError('This diagnostic evaluates the fixed narrow-window design')
    data=np.load(physical,allow_pickle=False)
    model=make_model(run['command']);p=data['p'];model.initial(p);f=model.flow(p[0])
    poly=PPoly.construct_fast(data['c'],data['x'],axis=1)
    if f.end!=data['x'][-1]:raise ValueError('Different physical radial coordinate')
    rows=[sampled(model,f,poly,data['x'],rad,n) for rad,n in [(96,192),(192,384)]]
    print(json.dumps(dict(source_run_sha256=sha256(args.source_run.read_bytes()).hexdigest(),
        physical_sha256=run['physical_sha256'],raw_sha256=run['raw_return']['sha256'],
        original_finite_checks=checks,original_finite_metric=metric,lambda_design=run['core_settings']['homotopy'],
        frozen_delta=run['frozen_profile']['delta'],stage='accepted design prefix before DN/own or Cartesian cut repair',
        continuous_bounds=False,rows=rows),indent=2))


if __name__=='__main__':
    main()
