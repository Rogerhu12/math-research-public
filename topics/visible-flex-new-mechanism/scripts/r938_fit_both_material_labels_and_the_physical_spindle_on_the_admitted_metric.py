"""Restore the selected free-mirror image and vary its physical shape and its two material labels."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from scipy.linalg import lstsq
import r938_vary_the_full_spindle_position_and_two_inverse_material_coordinates_on_one_fixed_metric as gauge
import r938_read_the_two_saved_mirror_layers_and_fit_a_complete_spindle_surface_with_both_interior_mirrors_free as parent

release=gauge.rel
prev=release.prev
Q=release.Q

def warm_labels(grid):
    lab=grid.labels;t,u=grid.s,grid.u
    # Mid-cell weights give physical area-independent meridian/angle integration on this nonuniform grid.
    R,A=grid.fact
    wt=np.r_[np.diff(t)[0],t[2:]-t[:-2],np.diff(t)[-1]]/2
    wa=(np.roll(u,-1)-np.roll(u,1))%(2*np.pi)/2
    W=np.sqrt(wt[:,None]*wa[None,:])
    ii,jj=np.indices(W.shape);ii=ii.ravel();jj=jj.ravel()
    def col(a,b):
        return R[a][ii,:,None,None]*A[b][jj,None,:,:]
    V,Vs,Vu=(col(i,j) for i,j in ((0,0),(1,0),(0,1)))
    s=grid.s[ii];p,dp=grid.radius(s);n=len(p)
    rad=lambda x,dim:x[:,None,None] if dim==3 else x
    D=np.zeros((3,n,*lab.shape))
    D[0,...,0]=2*Vs[...,0]
    D[1,...,0]=Vu[...,0]/rad(p,3);D[1,...,1]=rad(p,3)*Vs[...,1]
    D[2,...,0]=2*rad(dp/p,3)*V[...,0];D[2,...,1]=2*Vu[...,1]
    t0=grid.shape.base[1].reshape(-1,3);v0=grid.shape.base[2].reshape(-1,3)/p[:,None]
    rhs=np.stack((np.sum(t0**2,axis=1)-1,np.sum(t0*v0,axis=1),np.sum(v0**2,axis=1)-1))
    w=np.stack((W,np.sqrt(2)*W,W)).reshape(3,n)
    mat=(D.reshape(3,n,lab.n)*w[...,None]).reshape(-1,lab.n);rhs=(rhs*w).ravel()
    co,_,_,_=lstsq(np.vstack((mat,.02*np.eye(lab.n))),np.r_[rhs,np.zeros(lab.n)],lapack_driver='gelsd')
    size=lab.bound(co)
    return co,dict(unscaled_derivative_bound=float(size),linear_residual=float(np.max(abs(mat@co-rhs))))

def new_sites(spec,op,old,detail):
    s,u=parent.sites(spec,op,old,detail)
    return np.unique(np.r_[s,op['world_targets_s']]),np.unique(np.r_[u,op['world_targets_u']])

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['operator'];out=args.out
    out.mkdir(exist_ok=True,parents=True);start=time.perf_counter_ns()
    doc=dict(status='enter',old_axis_solves=0,repeated_old_LP=0,repeated_old_amplitudes=0,new_donor_solves=0,seeds=[],steps=[],held=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,allow_nan=False,default=prev.jsonvalue)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        loc=lambda i:args.parent/cfg['files'][i].get('as_name',cfg['files'][i]['name'])
        for i,pin in enumerate(cfg['files']):
            with loc(i).open('rb') as f:
                if loc(i).stat().st_size!=pin['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=pin['sha256']:
                    raise ValueError('Stored input identity changed: '+pin['name'])
        with np.load(loc(2),allow_pickle=False) as z:axes={k:z[k].copy() for k in z.files}
        radius=prev.FixedRadius(json.loads(str(axes['rational_radius_definition'])))
        L=float(axes['L']);H=float(axes['height'])
        if radius.knots[-1]!=Fraction.from_float(L):raise ValueError('Different rational and physical endpoint')
        summary=json.loads(loc(3).read_bytes());rec=summary['fixed_input'];P=rec['final_radius'];R=rec['working_ball']
        oldrep=json.loads(loc(8).read_bytes())
        if (oldrep['fixed_input']!=rec or oldrep['status']!='complete_two_independent_world_reads'
                or oldrep['fixed_length_ray']!=op['frozen_ray'] or rec['length']!=L or rec['pole_height']!=H):
            raise ValueError('Different previous complete position or metric')
        with np.load(loc(5),allow_pickle=False) as z:
            coeff=z['control'].copy()
        old=[]
        for i in (6,7):
            with np.load(loc(i),allow_pickle=False) as z:row={k:z[k].copy() for k in z.files}
            if not np.array_equal(row['control'],coeff):raise ValueError('Mismatched physical holding state')
            old.append(row)
        doc.update(fixed_input=rec,spindle_trace_interval_read=oldrep['true_spindle_six'],
            previous_source_saved=True);save()
        with np.load(loc(0),allow_pickle=False) as z:
            cf=z['shoulder_primary_coefficients'][-1].copy();lower=z['six_at_labels'].transpose(1,0,2,3).copy()
        with np.load(loc(1),allow_pickle=False) as z:
            cap,ruled=prev.root.prior.receiver(z);upper=z['physical_covered_cap_six'].copy();labels=z['material_u'].copy()
        end=ruled.jet((P-cap.P)/cap.v,labels,arrival=True)[0]
        with np.load(loc(4),allow_pickle=False) as z:
            E=end.copy();E[0,0,:,2]+=H-cap.H
            if np.max(abs(E-z['nine']))>1e-10 or not np.array_equal(z['u'],labels):raise ValueError('Changed frozen receiving rim')
        keep=np.linspace(cap.P,.75,19)<P
        upper=np.concatenate((upper[:,:28],upper[:,28:][:,keep],prev.root.prior.parent.six(end)[:,None,::2]),axis=1)
        waist=prev.root.prior.parent.prev.relief.Waist(cfg['design'],160)
        body=prev.SelectedRim(P,prev.carrier.geom.lift.MirrorLift(axes),cf,waist,cap,ruled,(lower,upper),op,{})
        with np.load(loc(9),allow_pickle=False) as file:
            orig_control=file['control'].copy();pair=file['profile'].copy()
        saved=json.loads(loc(10).read_bytes())
        if saved['fixed_input']!=rec or saved['profile']!=pair.tolist() or saved['status']!='complete_two_independent_world_reads':
            raise ValueError('Different released shape')
        rims=release.TwoRims(body,L,op)
        restored_options=dict(op,radial_scales=[float(pair[1])])
        src=release.Return(old[1],rims,restored_options)
        old_spline=release.radial_space(L,op['release_breaks']);new_spline=release.radial_space(L,op['world_breaks'])
        lab=gauge.Labels(L,op['label_breaks'],op['label_modes'])
        fast=gauge.Radius(radius)
        if max(abs(float(fast(np.array([t]))[0][0])-radius(float(t))) for t in old[1]['s'])>3e-13:
            raise ValueError('Changed fixed meridian in coordinate reader')
        donors=[(lower,0.),(upper,H-cap.H)]
        short=release.real.FixedMaterial.donor_cloud([(w[:,::2,::3],a) for w,a in donors],H)
        full=release.real.FixedMaterial.donor_cloud(donors,H)
        def shape_at(s,u,hard):
            source=release.Released(s,u,fast(s)[0],src.position(s,u,*pair),old_spline,op['release_modes'],hard,H)
            return release.Released(s,u,fast(s)[0],source.surface(orig_control),new_spline,op['world_modes'],hard,H)
        def build(spec,detail,hard):
            a,b=new_sites(spec,op,old[1]['s'],detail)
            return gauge.Coupled(shape_at(a,b,hard),lab,fast)
        with np.load(loc(11),allow_pickle=False) as file:
            if not np.array_equal(file['profile'],pair) or not np.array_equal(file['control'],orig_control):
                raise ValueError('Previous full six-jet and control differ')
            jj=np.unique(np.r_[np.arange(0,len(file['u']),11),len(file['u'])-1])
            ii=np.unique(np.r_[np.arange(0,len(file['s']),9),len(file['s'])-1])
            original=shape_at(file['s'][ii],file['u'][jj],short)
            diff=np.max(abs(original.base-file['six'][:,ii][:,:,jj]),axis=(1,2,3))
            if np.max(diff)>2e-7:raise ValueError('Stored physical surface did not replay')
        work=build(op['work'],op['work_detail'],short);check=build(op['selection'],op['selection_detail'],short)
        merit=lambda v:float(np.asarray(op['weights'])@np.log1p(v/np.array(op['peak_offsets'])))
        dw=work.shape.n;z=np.zeros(work.n);ug,linear=warm_labels(work)
        scale=min(1.,op['warm_bound']/max(lab.bound(ug),1e-15))
        score=np.inf
        for step in op['warm_factors']:
            y=np.r_[np.zeros(dw),step*scale*ug]
            stats=[g.inspect(y,R,False,op)[0] for g in (work,check)]
            peak=np.max([release.peaks(a) for a in stats],axis=0);val=merit(peak)
            doc['seeds'].append(dict(factor=step,linear=linear,physical=stats,merit=val))
            if val<score:score,z,budgets=val,y,peak
        doc.update(profile=pair.tolist(),fixed_input=rec,replay_six=diff.tolist(),initial_peaks=budgets.tolist(),
            physical_columns=int(dw),label_columns=int(lab.n),working_radius=R);save()
        for a,b in op['world_label_trust']:
            tr=np.r_[np.full(dw,a),np.full(lab.n,b)]
            dy,step=release.direction([('world',work),('guard',check)],z,op,R,tr)
            step.update(center=z.tolist(),direction=None if dy is None else dy.tolist(),trials=[],accepted=0.)
            doc['steps'].append(step);save()
            if dy is None:continue
            best=(score,z.copy(),budgets.copy(),0.)
            for frac in op['fractions']:
                y=z+frac*dy;der=float(lab.bound(y[dw:]))
                if der>=op['inverse_limit']:
                    step['trials'].append(dict(factor=frac,register_bound=der,merit=None,acceptable_family_drift=False));save();continue
                phys=[g.inspect(y,R,False,op)[0] for g in (work,check)]
                peak=np.max([release.peaks(v) for v in phys],axis=0);val=merit(peak)
                safe=bool(np.all(peak<=budgets+op['pareto_step']*np.array(op['peak_offsets'])))
                step['trials'].append(dict(factor=frac,merit=val if np.isfinite(val) else None,acceptable_family_drift=safe,physical=phys))
                if safe and val<best[0]-1e-9:best=val,y,peak,frac
                save()
            score,z,budgets,step['accepted']=best;step.update(merit=score,selected=z.tolist());save()
            prev.root.prior.archive(out/'inverse-label-shape-controls.npz',control=z,shape_columns=dw,profile=pair,length=L,height=H)
        exact=lab.bound(z[dw:],exact=True)
        if exact>=1:raise ValueError('Final finite coordinate map fails global injectivity')
        # One set of original labels chosen independently of the optimized coordinates.
        fixed=np.array(op['fixed_material_points']);xt,xa,V=lab.invert(fixed[:,0],fixed[:,1],z[dw:])
        point=[]
        for i in range(len(fixed)):
            G=shape_at(xt[i:i+1],xa[i:i+1],short)
            point.append(G.surface(z[:dw])[:,0,0])
        fixedW=gauge.material_six(np.stack(point,axis=1),V)
        doc.update(exact_global_register_derivative_bound=str(exact),fixed_material_read=[
            dict(s=float(s),u=float(u),physical_t=float(t),physical_alpha=float(a),six=W.tolist())
            for (s,u),t,a,W in zip(fixed,xt,xa,fixedW.transpose(1,0,2),strict=True)]);save()
        for i,spec in enumerate(op['held']):
            g=build(spec,op['held_detail'][i],full);stat,_,W=g.inspect(z,R,False,op)
            V=lab.jet(g.s,g.u,z[dw:]);MW=gauge.material_six(W,V)
            end_diff=[np.max(np.linalg.norm(MW[:,idx]-prev.root.prior.parent.six(d),axis=-1),axis=1).tolist()
                      for idx,d in zip((0,-1),body.ends(g.u),strict=True)]
            err=float(max(map(max,end_diff)))
            if err>1e-7:raise ValueError('Full calculated material jets at a seam changed')
            reg=dict(seams=end_diff,radial=len(g.s),angles=len(g.u),maximum_seam_error=err)
            obj=prev.root.prior.archive(out/('new-spindle-world-and-material-%d.npz'%i),t=g.s,alpha=g.u,material_s=V[0,...,0],
                material_u=V[0,...,1],physical_six=W,material_six=MW,control=z,shape_columns=dw,length=L,height=H)
            doc['held'].append(dict(registered=reg,physical=stat,archive=obj));save()
        doc.update(status='complete_inverse_label_and_world_position',scope='One fixed meridian metric and two globally single-valued degree-one coordinate functions with exact identity boundary two-jets. World and material six-jets are derived from the same position. The two holding grids consist of registered material points. An additional set of prespecified original labels is inverted explicitly. Whole shape, rolling and metric scores are numerical partial samples.');save()
    except Exception as e:
        doc.update(status='failed',error=repr(e),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
