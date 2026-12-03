"""Attach five improved Dirichlet caps to the saved physical positions on one C2 metric.

The same scalar boundary at each phase is used at both cap degrees. Additional
phases share one C2 curve of zero-boundary polynomials. The whole bridge retains
the previous homogeneous displacement in the same normalized material coordinate.
"""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace
import time
import traceback
import numpy as np
from scipy.interpolate import BPoly

import r938_refine_a_positive_gnomonic_disk_in_regular_zero_boundary_jacobi_directions as refine
import r938_evaluate_one_fixed_continuous_meridian_from_the_released_positive_clock as metric
import r938_reduce_the_actual_cartesian_gram_of_the_three_recovered_caps_and_read_the_intermediate_shapes as prev

design,direct,joint,polar=prev.design,prev.direct,prev.joint,prev.polar


def curve(qs,ys):
    # A single interpolating C2 material-phase field, including both end derivatives.
    traces=[]
    for j,q in enumerate(qs):
        start=min(max(0,j-2),len(qs)-5)
        x=qs[start:start+5]-q
        a=np.linalg.solve(np.polynomial.polynomial.polyvander(x,4),ys[start:start+5])
        traces.append([ys[j],a[1],2*a[2]])
    return BPoly.from_derivatives(qs,traces)


def limits(t0,t1,L,B,ws):
    # Integrated upper bound for d·w for unit-speed B-curves with fixed endpoint tangents.
    alpha=np.arccos(np.clip(ws@t0,-1,1));beta=np.arccos(np.clip(ws@t1,-1,1))
    cuts=np.stack((np.zeros_like(alpha),alpha/B,L-beta/B,(alpha-beta+B*L)/(2*B),np.full_like(alpha,L)))
    cuts=np.sort(np.clip(cuts,0,L),axis=0);ans=np.zeros_like(alpha)
    for l,r in zip(cuts[:-1],cuts[1:],strict=True):
        m=(l+r)/2;a=alpha-B*m;b=beta-B*(L-m)
        left=(a>0)&(a>=b);right=(b>0)&~left
        ans+=np.where(left,(np.sin(alpha-B*l)-np.sin(alpha-B*r))/B,
              np.where(right,(np.sin(beta-B*(L-r))-np.sin(beta-B*(L-l)))/B,r-l))
    return ans


def placement(cm,cap,B):
    u=np.unique(np.r_[np.linspace(0.,np.pi/2,97),np.asarray(cm.wa.cuts)/joint.old.design_radius(cm.wa)])
    waist=joint.old.endpoint_tables(cm.wa,cap,'left',u,0.,cm.stem)
    rim=cap.jets(u,0.)
    x0,x1=waist[0,0],rim[0,0];t0,t1=waist[1,0],rim[1,0]
    speed=np.linalg.norm(t1,axis=1)
    if np.min(speed)<.5:raise ValueError('Degenerate radial tangent at cap rim')
    z=np.linspace(-1,1,45);a=np.arange(48)*2*np.pi/48
    co=np.sqrt(1-z*z)[:,None]
    ws=np.stack(np.broadcast_arrays(co*np.cos(a),co*np.sin(a),z[:,None]),axis=-1).reshape(-1,3)
    wp=ws[:,2]>1e-10;wm=ws[:,2]<-1e-10;w0=abs(ws[:,2])<1e-10
    lo,hi=-np.inf,np.inf;horizontal=-np.inf;bad=-np.inf
    for j in range(len(u)):
        bound=limits(t0[j]/np.linalg.norm(t0[j]),t1[j]/speed[j],cm.L,B,ws)
        avail=bound-ws@(x1[j]-x0[j])
        if (li:=float(np.max(avail[wm]/ws[wm,2])))>lo:
            lo=li;lower_tag=float(u[j])
        if (hi0:=float(np.min(avail[wp]/ws[wp,2])))<hi:
            hi=hi0;upper_tag=float(u[j])
        horizontal=max(horizontal,float(-avail[w0].min()))
        bad=max(bad,float(np.max(cm.H*ws[:,2]-avail)))
    return dict(B=B,H_lower=lo,H_upper=hi,lower_u=lower_tag,upper_u=upper_tag,
              horizontal_excess=horizontal,actual_H=cm.H,actual_H_excess=bad,
              terminal_speed_error=float(np.max(abs(speed-1))),
              scope='Sampled directions, actual cap position and normalized endpoint tangent')


def read_map(q,cap,parents,controls,clock,origclock,initial,module,ac,opt,mesh):
    wt=prev.phase_weights(q);ys=[y.copy() for y in controls]
    H=float(sum(w*(p.H+y[1]) for w,p,y in zip(wt,parents,ys,strict=True)))
    c=SimpleNamespace(wa=module.Waist(q),cap=cap,H=H,stem=initial.stem,L=clock.L,s0=0.)
    rr,t,u,p=prev.grid_data(clock,c,mesh)
    new=direct.hermite_donor(c,t,u);hom=np.zeros_like(new);mixed=np.zeros_like(new)
    direct_old=SimpleNamespace(x=t,u=u,p=p)
    for w,cm,y in zip(wt,parents,ys,strict=True):
        if not w:continue
        G=direct.PhysicalRows(cm,t,u,p,opt['radial'],opt['angular'])
        # Old derivatives in physical length acquire (L_old / L_new)^i in the new metric.
        factor=np.array([(cm.L/clock.L)**i for i,j in direct.orders])[:,None,None,None]
        hom+=w*factor*(G.state(y)-G.donor-y[1]*G.height)
        mixed+=w*factor*y[0]*G.difference
    W=new+hom;without=W-mixed
    h=prev.physical_report(W,direct_old,opt);h0=prev.physical_report(without,direct_old,opt)
    dmax=[float(np.max(np.linalg.norm(r,axis=-1))) for r in mixed]
    return dict(bridge=h,omit_old_mix=h0,old_mix_sixjet_norms=dmax,
        disk=prev.disk_data(cap,H,opt),reach_fixed_poles=placement(c,cap,10/(2*1.24)),
        relaxed_height_window=placement(c,cap,10/(2*1.03)),H=H)


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','axis-config','inputs','out'):ap.add_argument('--'+k,type=Path,required=True)
    o=ap.parse_args();cfg=json.loads(o.config.read_text());ac=json.loads(o.axis_config.read_text())
    tic=time.perf_counter_ns();out=o.out;out.mkdir(exist_ok=True,parents=True)
    doc=dict(status='entered',old_bridge_LPs=0,old_Dirichlet_fits=0,levels=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-tic
        f=out/'summary.tmp';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    save()
    try:
        for name,expected in cfg['inputs'].items():
            if design.identity(o.inputs/name)['sha256']!=expected:raise ValueError('Different parent '+name)
        cm,oldclock,initial,module,err=prev.read_material(o,ac,cfg['design'])
        opt=cfg['direct'];new=cfg['fixed'];modes=new['boundary_modes']
        with np.load(o.inputs/'level-1-independent.npz') as pa,np.load(o.inputs/'one-new-material-clock-and-all-branch-controls.npz') as pb:
            clocks=[metric.FixedMeridian(pa,pb,initial.nb,q) for q in new['clock_orders']]
        cc=clocks[-1];x=np.unique(np.r_[cc.edges,np.linspace(0,1,1201)])
        tra=cc(x);oc=oldclock(x);ic=clocks[0](x)
        v,vx,p,d,ss=tra;K=vx/(p*p*d)
        doc['material']=dict(old_replay=err,roots=[c.z for c in clocks],lengths=[c.L for c in clocks],
             end_p=float(p[-1]),residual=cc.root_residual,old_delta=[float(np.max(abs(a-b))) for a,b in zip(tra,oc)],
             orders_delta=[float(np.max(abs(a-b))) for a,b in zip(tra,ic)],
             K_range=[float(K.min()),float(K.max())],clock_sites=len(cc.x),
             mathematical_definition='single exact normalization, p and s integrals, both orders evaluate the same reference')
        np.savez_compressed(out/'fixed-material-evaluations.npz',x=x,v=v,vx=vx,p=p,d=d,s=ss,
                            stored_clock_nodes=cc.x,log_d=cc.logd,quadrature_root=cc.z)
        controls=[]
        for i in range(3):
            with np.load(o.inputs/f'phase-{i}-final-direct-physical-controls.npz') as f:controls.append(f['y'].copy())
        bs=np.array([c.cap.coef[:len(modes)] for c in cm])
        qs=np.asarray(new['phase_stations']);desired=np.asarray(new['physical_phases']);save()
        prior={}
        for lev in new['levels']:
            degree=lev['degree'];rows=[];coeff=[];br=[]
            rep=dict(degree=degree,stations=rows,intermediate_checks=[],maps=br);doc['levels'].append(rep);save()
            for q in qs:
                w=prev.phase_weights(q);sp=design.Spindle(initial.cap_radius,initial.rim,ac['design']['spindle_intercept']+q*ac['design']['spindle_slope'])
                operator=refine.RefinedDisk(sp,modes,degree)
                history=operator.fit(w@bs,lev['work']);held=operator.check(*lev['hold'])
                rows.append(dict(phase=float(q),data=(w@bs).tolist(),history=history,held=held))
                coeff.append(operator.c.copy());save()
            cc0=curve(qs,np.array(coeff)[:,len(modes):])
            fp=out/f'degree-{degree}-continuous-phase-Dirichlet-family.npz'
            np.savez_compressed(fp,q=qs,coefficients=np.array(coeff),zero_q_spline=cc0.c,q_breaks=cc0.x,boundary=bs,
                                boundary_modes=np.array(modes),degree=degree)
            rep['family']=design.identity(fp);save()
            for q in (qs[:-1]+qs[1:])/2:
                w=prev.phase_weights(q);sp=design.Spindle(initial.cap_radius,initial.rim,ac['design']['spindle_intercept']+q*ac['design']['spindle_slope'])
                op=refine.RefinedDisk(sp,modes,degree);op.set_control(np.r_[w@bs,cc0(q)])
                rep['intermediate_checks'].append(dict(phase=float(q),**op.check(*lev['hold'])))
            save()
            for j,q in enumerate(desired):
                w=prev.phase_weights(q);sp=design.Spindle(initial.cap_radius,initial.rim,ac['design']['spindle_intercept']+q*ac['design']['spindle_slope'])
                op=refine.RefinedDisk(sp,modes,degree);op.set_control(np.r_[w@bs,cc0(q)])
                cap=polar.PhysicalDisk(op,op.c,lev['rings'],lev['angles'])
                fp=out/f'degree-{degree}-phase-{j}-clamped-physical-disk.npz'
                snap=cap.snapshot();np.savez_compressed(fp,**snap,phase=q,boundary_modes=modes,zero_basis_degree=degree)
                row=dict(phase=float(q),definition=design.identity(fp));br.append(row);save()
                R=np.linspace(0,cap.r,51);u=np.arange(192)*2*np.pi/192
                W=cap.six(R,u)
                if j in prior:row['same_material_sixjet_delta']=np.max(np.linalg.norm(W-prior[j],axis=-1),axis=(1,2)).tolist()
                prior[j]=W
                row.update(read_map(q,cap,cm,controls,cc,oldclock,initial,module,ac,opt,opt['independent'][-1]))
                save()
        doc['status']='complete';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
