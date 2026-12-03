"""Potential on the affine chord connecting the two saved 30-degree F15 branch states."""
import argparse
import io
import json
import resource
from functools import lru_cache
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import contact_dense_space_correction_4f20805d as model
import numpy as np
from scipy.optimize import brentq
from contact_waist_4f20805d import Band,SIGNS,skin,rotate_z
from q151_ritz import D,dot,forms


def build_band(ref,a,b,chart,side,q,u,weights,centers,radius,h):
    # The offset surface lies no more than h/2 from the midsurface. Its
    # affine midsurface position traces a line segment throughout 0<=s<=1.
    p=ref[0]+a[0]; v=b[0]
    vv=dot(v,v)
    near=np.zeros(vv.shape,dtype=bool)
    for ctr in centers:
        numer=dot(ctr-p,v)
        t=np.clip(np.divide(numer,vv,out=np.zeros_like(vv),where=vv>0),0.,1.)
        delta=p+t[...,None]*v-ctr
        near|=dot(delta,delta)<=(radius+h/2+1.e-8)**2
    mask=near[0]
    if not np.any(mask):
        return None,0
    grid=SimpleNamespace(q=q,u=u[mask],y0=ref[:3,:,mask,:],side=np.full_like(q,side),
                         dq=np.full_like(q,-1 if chart=='shoulder' else 1))
    basis=SimpleNamespace(shape=(1,1,3),size=3,B=[np.zeros((1,1,1)) for _ in range(2)],
        H=[np.ones((mask.sum(),1)) for _ in range(2)],extra=[a[:3,:,mask,:],b[:3,:,mask,:]])
    view=SimpleNamespace(grid=grid,basis=basis,size=5)
    return Band(view,(-side if chart=='shoulder' else side),weights[:,mask]),int(mask.sum())


class Chord:
    def __init__(self,shell,x0,x1,theta,p):
        self.shell=shell; self.p=p; self.rotation=rotate_z(np.eye(3),theta).T
        eq=shell.sample('shoulder',[0.],[np.pi/2,3*np.pi/2],1)
        self.centers=skin(eq.grid.y0,-1,shell.h)[0][0].copy()
        self.centers[:,1]+=SIGNS*p.radius
        body_centers=self.centers@self.rotation
        self.modes=[shell.basis.apply(x0),shell.basis.apply(x1-x0)]
        self.initial=shell.grid.y0+self.modes[0]
        self.bands=[]; self.selected=0; self.count=0
        def add(ref,a,b,chart,side,q,u,w):
            band,n=build_band(ref,a,b,chart,side,q,u,w,body_centers,p.radius,shell.h)
            self.count+=w.size;self.selected+=n
            if band is not None:
                self.bands.append(band)
        g=shell.grid
        qmax=min(model.L,np.ceil(.30*g.nr/model.L)*model.L/g.nr)
        for chart,side,rows in model.groups(shell):
            for i in rows:
                if chart=='shoulder' and g.q[i]<qmax:
                    continue
                add(g.y0[:,i:i+1],self.modes[0][:,i:i+1],self.modes[1][:,i:i+1],
                    chart,side,g.q[[i]],g.u,shell.weights[i:i+1])
        nodes,gauss=np.polynomial.legendre.leggauss(3)
        edges=np.linspace(0.,qmax,p.contact_radial+1)
        near_q=((edges[:-1,None]+edges[1:,None])/2+np.diff(edges)[:,None]*nodes/2).ravel()
        near_w=(np.diff(edges)[:,None]*gauss/2).ravel()
        us=np.arange(p.contact_angular)*2*np.pi/p.contact_angular
        for side in (-1,1):
            for qi,wi in zip(near_q,near_w):
                view=shell.sample('shoulder',[qi],us,side)
                ref=view.grid.y0
                w=np.linalg.norm(np.cross(ref[1],ref[2]),axis=-1)*(wi*2*np.pi/len(us))
                add(ref,view.basis.apply(x0),view.basis.apply(x1-x0),'shoulder',side,np.array([qi]),us,w)

    @lru_cache(maxsize=1024)
    def value(self,s):
        sh=self.shell
        y=self.initial+s*self.modes[1]
        n,jac,e,k=sh.forms_at(y)
        um,S=sh.s.invariant(e,sh.Cm);ub,B=sh.s.invariant(k,sh.Cb)
        sv,bv=([a[...,None] for a in t] for t in (S,B))
        _,p,u,r,ss,t=y
        gn=bv[0]*r+2*bv[1]*ss+bv[2]*t
        gc=(gn-dot(gn,n)[...,None]*n)/np.maximum(jac,1.e-18)[...,None]
        force=np.stack((sv[0]*p+sv[1]*u+np.cross(u,gc),sv[1]*p+sv[2]*u+np.cross(gc,p),
                        bv[0]*n,2*bv[1]*n,bv[2]*n))
        deriv=float(np.vdot(force,self.modes[1][1:]))
        ec=moment=0.; fingers=np.zeros(2)
        stats=dict(h_mm=sh.h,fingers=[dict(active_area_mm2=0.,active_nodes=0,peak_overlap_mm=0.,pressure_normal_force_N=0.) for _ in range(2)])
        x=np.array([0.,0.,0.,1.,s])
        for band in self.bands:
            val,grad,gd,m,_=band.contribution(x,self.rotation,np.zeros(3),self.centers,self.p.radius,self.p.penalty,stats)
            ec+=val;deriv+=grad[-1];fingers-=gd;moment+=m[2]
        return dict(s=float(s),potential_J=float((um.sum()+ub.sum()+ec)/1000),derivative_J_per_s=deriv/1000,
            membrane_J=float(um.sum()/1000),bending_J=float(ub.sum()/1000),contact_J=ec/1000,
            drive_torque_Nm=moment/1000,force_N=fingers.tolist(),active_nodes=[v['active_nodes'] for v in stats['fingers']],
            native_min_area_ratio=float(np.min(jac*np.sqrt(sh.s.detai))))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','archive','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--source-curve',type=Path,default=model.BASE/'results/contact_fixed_free_resume_curve_4f20805d.json')
    parser.add_argument('--frozen-model-dir',type=Path,default=model.HERE)
    a=parser.parse_args()
    source=json.loads(a.source_curve.read_text())
    model.check(model.sha(a.archive)==source['child_zip_sha256'] and source['child_artifact_id']==15670344876,'Expected the full 145-state F15 archive')
    with ZipFile(a.archive) as z:
        for name in ('cycle.json','states.npz'):
            model.check(__import__('hashlib').sha256(z.read(name)).hexdigest()==source['child_outputs_sha256'][name],name+' digest differs')
        dataset=json.loads(z.read('cycle.json'))
        p=SimpleNamespace(**dataset['parameters'])
        rows=[dataset['states'][i] for i in (6,138)]
        with np.load(io.BytesIO(z.read('states.npz')),allow_pickle=False) as saved:
            model.check(json.loads(saved['metadata'].item())==dataset and np.all(saved['d'][[6,138]]==0.),'Changed source metadata or finger positions')
            x0,x1=saved['x'][[6,138]]
    model.check(all(r['stationary'] and r['proper_pose'] and np.isclose(r['theta_deg'],30.) for r in rows)
        and [r['direction'] for r in rows]==['increasing','decreasing'],'Unexpected branch')
    for k,v in dataset['model_source_sha256'].items():
        model.check(model.sha(a.frozen_model_dir/k)==v,'Changed archived producer file '+k)
        if k!='contact_cycle_4f20805d.py':
            model.check(model.sha(model.HERE/k)==v,'Imported shell/contact kernel differs '+k)
    geometry=json.loads((model.BASE/'parameters/contact_phase_halfstep_plan_4f20805d.json').read_text())['input_sha256']
    for k,v in geometry.items():
        model.check(model.sha(a.cache/k)==v,'Changed geometry input '+k)
    shell=model.FreeShell(a.cache,p.nr,p.nt,p.K,p.M,p.h,grid_dir=a.grid_dir)
    A=shell.frame(((shell.grid.d<=.1*D)&(shell.grid.side>0))[:,None])
    A/=np.linalg.norm(A,axis=1)[:,None]
    curve=Chord(shell,x0,x1,np.deg2rad(30.),p)
    ends=[curve.value(0.),curve.value(1.)]
    for stored,replay in zip(rows,ends):
        model.check(np.isclose(stored['total_potential_J'],replay['potential_J'],rtol=2.e-7,atol=2.e-10)
           and np.isclose(stored['drive_torque_Nm'],replay['drive_torque_Nm'],rtol=2.e-7,atol=2.e-10)
           and np.allclose([v['outward_center_force_N'] for v in stored['fingers']],replay['force_N'],rtol=2.e-7,atol=2.e-8),
           'Endpoint scalar physical replay differs')
    result=dict(source_run=source['child_run'],source_commit=source['child_source'],source_parent_run=source['parent_run'],
        source_parent_commit=source['parent_source'],source_artifact=source['child_artifact_id'],archive_sha256=model.sha(a.archive),
        states_sha256=source['child_outputs_sha256']['states.npz'],geometry_inputs=geometry,model_sources=dataset['model_source_sha256'],
        script_sha256=model.sha(__file__),endpoint_indices=[6,138],endpoint_x_sha256=[model.rawsha(x0),model.rawsha(x1)],
        archived_endpoint_spectra=[r['stability_status'] for r in rows],endpoint_mean_pose_resid_inf=[float(max(abs(A@x))) for x in (x0,x1)],
        entire_chord_upper_pose_eigenvalue_lower_bound=min(r['upper_pose_min_correlation'] for r in rows),
        upper_pose_reason='The upper-patch moment matrix is affine in the displacement. The smallest generalized eigenvalue is concave along the straight segment in these coefficients.',
        parameters=dataset['parameters'],native_nodes_scanned=curve.count,retained_contact_candidate_nodes=curve.selected,
        physical_states_optimized=0,endpoints=ends,profile=[],grid_checks=[])
    for n in (16,32,64):
        grid=np.linspace(0.,1.,n+1)
        vals=[curve.value(float(s)) for s in grid]
        roots=[]
        for l,r,lo,hi in zip(grid,grid[1:],vals,vals[1:]):
            if lo['derivative_J_per_s']*hi['derivative_J_per_s']<0:
                root=brentq(lambda s:curve.value(s)['derivative_J_per_s'],l,r,xtol=1.e-11)
                roots.append(curve.value(float(root)))
        maxrow=max(vals+roots,key=lambda v:v['potential_J'])
        result['grid_checks'].append(dict(interval_count=n,interior_derivative_roots=[r['s'] for r in roots],
            peak_s=maxrow['s'],peak_potential_J=maxrow['potential_J'],max_uniform_sample_J=max(t['potential_J'] for t in vals)))
        if n==64:
            result['profile']=vals
            result['interior_critical_points']=roots
            result['estimated_chord_peak']=maxrow
            result['chord_peak_above_endpoint_J']=[maxrow['potential_J']-r['potential_J'] for r in ends]
    h=1.e-5
    result['slope_audit']=[dict(s=s,analytic_J=curve.value(s)['derivative_J_per_s'],
        centered_J=(curve.value(s+h)['potential_J']-curve.value(s-h)['potential_J'])/(2*h)) for s in (.25,.5,.75)]
    result['peak_rss_kib_linux']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result['interpretation']='The sampled and derivative-bracketed maximum is an estimate on one native affine chord. The exact maximum of this chord would bound the minimum-path barrier from above in this finite model. No continuum barrier, physical hysteresis, or full-space saddle has been certified.'
    model.save(a.out,result)


if __name__=='__main__':
    main()

