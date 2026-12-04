"""Restore both paid closed pairs, verify their four moment weights and fit a common physical radius only."""
import json,sys,time,traceback
from pathlib import Path
import numpy as np
import r938_choose_one_radius_from_both_actual_polar_curvature_rates_and_the_registered_quarter_frames as s
m=s.m
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True);o=cfg['fixed_curves']
    t0=time.perf_counter_ns();doc=dict(status='entered',new_certificates=0,new_linear_radii=0,new_frame_directions=0,
        real_direction_amplitudes=0,old_cone_searches=0,old_speed_closures=0,old_clock_fits=0,models=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-t0;p=out/'summary.tmp';p.write_text(json.dumps(m.d.old.spatial.plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(tag,rec):print(tag,json.dumps(m.d.old.spatial.plain(rec),allow_nan=False),flush=True)
    try:
        save()
        for idx,x in enumerate(cfg['input_objects'].values()):
            path=tmp/x['name']
            if m.paid.info(path)!=x:raise ValueError('Changed shared physical meridian')
            with np.load(path) as z:
                geo=s.restore(z);a,b=map(float,z['lens_edges']);basek=float(z['lens_K'])
            axes,R,H,B,Pj,vj,ell=geo;rec=dict(source=x,proofs=[],programs=[],directions=[],held=[])
            doc['models'].append(rec);q=s.prev.arc.exact;cuts=[q(ax['theta'])-q(ax['start'])-q(ax['rate'])*(q(ax['C'])-q(ax['A'])) for ax in axes]
            ratio=s.prev.boundary_ratio(cuts[1]*q(ell[1]),cuts[0]*q(ell[0]));end=[(q(1.4),q(1.4)),tuple(q(1.4)*t for t in ratio)]
            exact={}
            for i,ax in enumerate(axes):
                records=[];ok=False
                for sub in o['enclosure_steps']:
                    box,rr=s.weighted_closures(ax,end[i],sub);doc['new_certificates']+=1;records.append(rr)
                    if box:
                        exact['weight_intervals'+str(i)]=np.array([[str(l),str(r)] for l,r in box]);ok=True;break
                rec['proofs'].append(dict(axis=i,success=ok,reads=records));emit('FIXED_AXIS_CERTIFICATE',dict(model=idx,**rec['proofs'][-1]));save()
            fixed=out/('centered-interval-endpoint-corrections-%d.npz'%idx);np.savez_compressed(fixed,**exact,source=x['name'])
            rec['proof_object']=m.paid.info(fixed)
            # Radial control widths follow actual physical axis curvature and the central window.
            coords=np.unique(np.r_[0,1/4096,np.linspace(.001,.999,o['radial_nodes']),1-1/4096,1.])*R
            knots=np.unique(np.r_[coords,np.linspace(a,b,17),axes[0]['A'],axes[0]['C'],R-.00025,R-.0013])
            work=s.Source(geo,knots,np.unique(np.r_[np.linspace(0,R,o['work_stations']),np.linspace(a-.02,b+.02,69)]),o['work_order'])
            seeds=[]
            for column in (False,True):
                w,rr=work.program(column);doc['new_linear_radii']+=1;rr.update(first_normal_column=column);rec['programs'].append(rr)
                if w is not None:seeds.append((rr['actual']['working_actual_max'],w.copy()))
                emit('BOTH_AXIS_METRIC_PROGRAM',dict(model=idx,**rr));save()
            if not seeds:continue
            _,w=min(seeds,key=lambda p:p[0]);step=o['trust'];initial=work.report(w)['working_actual_max']
            for j in range(o['directions']):
                dw,proposal=work.direction(w,step);doc['new_frame_directions']+=1
                if dw is None:rec['directions'].append(dict(iteration=j,failed=proposal,trust=step));break
                cr=work.report(w);old=cr['working_actual_max'];trials=[]
                for factor in o['factors']:
                    trial=w+factor*dw;read=work.report(trial);doc['real_direction_amplitudes']+=1
                    trials.append([factor,read['working_actual_max'],read['shape_peaks'],read['four_quarter_peaks']])
                selected=min(trials,key=lambda z:z[1]);gain=old-selected[1];taken=gain>o['minimum_gain']
                state=out/('common-curvature-coordinate-step-%d-%d.npz'%(idx,j));np.savez_compressed(state,controls=knots,base=w,direction=dw,
                    source=x['name'],factor=(selected[0] if taken else 0.))
                record=dict(iteration=j,old=old,proposal=proposal,trust=step,trials=trials,accepted=taken,object=m.paid.info(state))
                rec['directions'].append(record);emit('BOTH_AXIS_FRAME_STEP',dict(model=idx,**record));save()
                if taken:w=w+selected[0]*dw
                else:
                    step*=.35
                    if step<o['smallest_trust']:break
            sol=out/('selected-physical-clock-from-the-two-actual-mirror-rates-%d.npz'%idx)
            np.savez_compressed(sol,source=x['name'],controls=knots,coefficients=w,B=B,R=R,H=H,Pj=Pj,vj=vj,ell=ell)
            rec.update(selected=m.paid.info(sol),original_seed_score=initial)
            for j,(ns,off,order) in enumerate(o['held']):
                p=np.r_[0.,((np.arange(ns)+off)/ns)*R,R];measure=s.Source(geo,knots,p,order)
                # For each quadrature rule independently enforce the two interior integral identities
                # with the same fixed pivot columns. Record the unmodified-rule error as well.
                error=measure.eq@w-measure.target
                if j==0:
                    from scipy.linalg import qr
                    pivots=np.sort(qr(measure.eq[:,2:-2],pivoting=True,mode='economic')[2][:2]+2)
                ww=w.copy();corr=np.linalg.solve(measure.eq[:,pivots],-error)
                # Primary readings evaluate the same stored coefficients on both independent layouts.
                audit=measure.report(w);ww[pivots]+=corr
                audit.update(quadrature_order=order,stations=len(p),unmodified_two_moment_error=error,local_pivot_indices=pivots,
                    correction_for_this_integrator=corr,corrected_integral_end=measure.report(ww)['radius_end'])
                PP,v,K,e=measure.field(w);pos=measure.pos;theta=measure.turn;rr=pos[:,:,0];height=H-pos[:,:,1]-o['origin_z'];support=rr*np.sin(theta)+height*np.cos(theta)
                fr=rr*np.cos(theta)-height*np.sin(theta)
                name=out/('both-real-meridians-and-one-physical-radius-on-held-stations-%d-%d.npz'%(idx,j))
                np.savez_compressed(name,s=measure.s,P=PP,P_rho=v,K=K,ell=e,n=measure.n,theta=theta,curves=pos,
                    f=(rr**2+height**2)/2,f_rho=fr,f_rhorho=1-support*measure.n,f_uu=PP[:,None]**2*(1-support*e)-PP[:,None]*v[:,None]*fr,
                    quarter=measure.quarter(PP,v,K),controls=knots,w=w,source=x['name']);audit['object']=m.paid.info(name)
                rec['held'].append(audit);emit('PHYSICAL_CLOCK_HELD',dict(model=idx,**audit));save()
        doc['status']='complete';doc['scope']='Each radius uses the exact same two paid physical curves and a single integrated acceleration based on their pointwise minimum curvature. The inhomogeneous upper half-column cap is necessary on a positive polar metric. Working LP and quarter cutbacks are finite proposals; no conclusion is drawn for every possible radius from their failure. The centered interval certificates concern exact real speed corrections to the finite adopted hard endpoints. All physical arc and frame readings are numerical.';save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:emit('FIXED_POLAR_FINAL',{k:doc[k] for k in ('status','inner_ns','new_certificates','new_linear_radii','new_frame_directions','real_direction_amplitudes','error') if k in doc})
if __name__=='__main__':main()
