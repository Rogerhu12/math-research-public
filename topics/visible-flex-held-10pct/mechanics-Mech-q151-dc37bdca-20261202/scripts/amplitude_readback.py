"""Stream fixed Ritz shapes on original q151 spans; never reoptimize a state.

The same natural A metric, chart normals and Koiter material are used. Every
source shoulder knot is additionally searched with zero integration weight.
"""
import json,time
from pathlib import Path
import numpy as np
from q151_geometry import Q151Geometry
from phase_mechanics import quadrature
from koiter import forms,contraction,vector,eig_generalized,surface_fields

def _sha(path):
    import hashlib
    with Path(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def _metrics(natural,current,weights,h):
    # Input order: [point,jet,Cartesian]. Fix chart orientation for all states.
    p0,u0,r0,s0,t0=natural[:,1:].transpose(1,0,2)
    cross0=np.cross(p0,u0);jac0=np.sqrt(np.einsum('ij,ij->i',cross0,cross0))
    n0=cross0/jac0[:,None]
    dot=lambda a,b:np.einsum('ij,ij->i',a,b)
    a0=np.array([dot(p0,p0),dot(u0,u0),dot(p0,u0)]).T
    b0=np.array([dot(n0,r0),dot(n0,t0),dot(n0,s0)]).T
    p,u,r,s,t=current[:,1:].transpose(1,0,2)
    cr=np.cross(p,u);jac=np.sqrt(dot(cr,cr));normal=cr/jac[:,None]
    aa=np.array([dot(p,p),dot(u,u),dot(p,u)]).T
    bb=np.array([dot(normal,r),dot(normal,t),dot(normal,s)]).T
    def matrix(v):
        x=np.empty((len(v),2,2))
        x[:,0,0]=v[:,0];x[:,1,1]=v[:,1];x[:,0,1]=x[:,1,0]=v[:,2]
        return x
    a0m=matrix(a0);k=contraction(a0m,.38)
    strain=(aa-a0)/2;bend=bb-b0;w=weights*jac0
    cm=1300*h/(2*(1-.38**2));cb=1300*h**3/(24*(1-.38**2))
    sm=cm*w[:,None]*np.einsum('nij,nj->ni',k,strain)
    sb=cb*w[:,None]*np.einsum('nij,nj->ni',k,bend)
    um=float(np.sum(sm*strain));ub=float(np.sum(sb*bend))
    sm*=2;sb*=2
    gn=sb[:,:1]*r+sb[:,1:2]*t+sb[:,2:]*s
    gc=(gn-dot(gn,normal)[:,None]*normal)/jac[:,None]
    fy=np.stack([sm[:,:1]*p+.5*sm[:,2:]*u+np.cross(u,gc),
                 sm[:,1:2]*u+.5*sm[:,2:]*p+np.cross(gc,p),
                 sb[:,:1]*normal,sb[:,2:]*normal,sb[:,1:2]*normal],axis=1)
    orient=np.where(dot(natural[:,0],n0)>=0,1.,-1.)
    eps=eig_generalized(matrix(strain),a0m)
    fields=[('mid',eps)]
    for label,sign in [('outer',-1.),('inner',1.)]:
        fields.append((label,eig_generalized(matrix(strain+sign*.5*h*orient[:,None]*bend),a0m)))
    record=dict(U_J=(um+ub)/1000,Um_J=um/1000,Ub_J=ub/1000,min_area_ratio=float(np.min(jac/jac0)))
    for label,ep in fields:
        stress=1300/(1-.38**2)*(ep+.38*ep[:,::-1])
        vm=np.sqrt(stress[:,0]**2-stress[:,0]*stress[:,1]+stress[:,1]**2)
        record.update({label+'_min_pct':float(ep.min()*100),label+'_max_pct':float(ep.max()*100),
                       label+'_peak_pct':float(np.max(np.abs(ep))*100),label+'_vm_MPa':float(vm.max())})
    return record,fy

def readback_many(model,states,cache,order=4,n_angle=256,checkpoint=None):
    start=time.time();geo=Q151Geometry.from_cache(Path(cache))
    u=np.arange(n_angle)*2*np.pi/n_angle
    records=[dict(U_J=0.,Um_J=0.,Ub_J=0.,min_area_ratio=float('inf')) for _ in states]
    gradients=[np.zeros(model.n) for _ in states]
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            qs,ws=quadrature(geo,chart,order)
            # Source knots plus spline-cell knots are part of the peak search.
            if chart=='shoulder':
                extra=geo.data['knots']
            else:
                extra=np.r_[np.geomspace(1e-9,1e-5,17),np.linspace(1e-5,geo.R,97)]
            qs=np.r_[qs,extra];ws=np.r_[ws,np.zeros(len(extra))]
            for begin in range(0,len(qs),24):
                q,w=qs[begin:begin+24],ws[begin:begin+24]
                natural,mats=model.evaluation_design(chart,side,q,u)
                natural=natural.reshape(-1,6,3)
                weights=np.repeat(w,n_angle)*2*np.pi/n_angle
                for index,x in enumerate(states):
                    current=natural+np.stack([(mat@x).reshape(-1,3) for mat in mats],axis=1)
                    r,fy=_metrics(natural,current,weights,model.h_mm)
                    dest=records[index]
                    for key,val in r.items():
                        if key in ('U_J','Um_J','Ub_J'):dest[key]+=val
                        elif key=='min_area_ratio' or key.endswith('_min_pct'):dest[key]=min(dest.get(key,float('inf')),val)
                        else:dest[key]=max(dest.get(key,-float('inf')),val)
                    for j in range(5):gradients[index]+=mats[j+1].T@fy[:,j].ravel()
                if begin%480==0:
                    print(json.dumps(dict(event='native_readback',side=side,chart=chart,completed=begin,
                          total=len(qs),states=len(states),elapsed_s=time.time()-start)),flush=True)
            if checkpoint:
                # A progress receipt, not a completed integration certificate.
                Path(checkpoint).write_text(json.dumps(dict(status='incomplete',completed_side=side,
                    completed_chart=chart,states=len(states),elapsed_s=time.time()-start))+'\n')
    for r,g in zip(records,gradients):
        residual,multipliers=model._residual(g)
        r.update(face_peak_pct=max(r['outer_peak_pct'],r['inner_peak_pct']),
            face_vm_MPa=max(r['outer_vm_MPa'],r['inner_vm_MPa']),
            projected_gradient_dual_norm=float(residual),
            dU_dqx_N=float(multipliers[-2]),dU_dqy_N=float(multipliers[-1]),
            native_gauss_order=order,n_angle=n_angle,
            max_strain_scope='source quadrature plus original shoulder knots and cap sampling',
            status='completed_independent_readback',
            source_script_sha256=_sha(__file__))
    if checkpoint:
        Path(checkpoint).write_text(json.dumps(dict(status='complete',states=len(states),
            native_gauss_order=order,n_angle=n_angle,elapsed_s=time.time()-start))+'\n')
    return records
