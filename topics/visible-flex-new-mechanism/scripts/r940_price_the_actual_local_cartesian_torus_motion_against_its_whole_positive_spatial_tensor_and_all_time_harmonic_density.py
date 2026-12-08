"""Evaluate the nonlinear physical family and its one global material tensor after a sparse two-cone step."""
from pathlib import Path
import json
import numpy as np
import geometry as E
from canonical_joint_normal import material,at_coeff,B,K,moment,report
from coupled_physical_world import CoupledPhysicalWorld
from canonical_geometry_rays import GeometryConstraints
from return_jets import Retract,PeriodAreaReturn,invariants
from shared_covector import signed
from spatial_target import frame,matrix,exact_positive
from scaled_waves import scale_at,unit_hodge
from strip_minimax import price
from global_character_center import bank as harmonic_center


class NonlinearFamily:
    def __init__(self,path):
        self.parent=CoupledPhysicalWorld(path,'verified_endpoint_compensation')
        from endpoint_motion_transfer import build_checker
        self.endpoint_checker=build_checker(path)
        self.model=self.parent.model
        self.field_member=getattr(self,'field_member','actual-local-cartesian-shape-direction-and-entire-spatial-comparison-target.npz')
        self.field=dict(np.load(path/self.field_member))
        self.shape=tuple(self.field['shape'])
        self.cap=float(self.field['cap'])
        self.original=np.load(path/'actual-whole-compact-endpoint-corrected-torus-samples.npz')
        self.saved_path=dict(np.load(path/'one-shared-complex-center-and-continuous-shift-for-physical-bank-physical-endpoint-compensation.npz'))
        self.old_envelope=json.loads((path/'entire-harmonic-bank-one-common-center-and-time-path.json').read_text())['physical-endpoint-compensation']
        self.work=material((67,73),0.);self.held=material((77,89),0.)
        self.geom=np.vstack([material((75,87),.353),material((31,37),.751)])
        self.registered=np.vstack([self.model.sites,material((31,37),.279),material((43,53),.173)])
        self.target_basis=E.Basis(self.registered,*self.field['target_shape'],0).b[0]
        self.target_frame=frame(self.target_basis,self.field['frame'])
        self.work_basis=E.Basis(self.work,*self.shape,2)

    def target(self,h):
        C=self.field['target']+h*self.field['target_increment'];positive=exact_positive(C)
        L=self.target_frame
        return L@matrix(self.target_basis@C)@L.swapaxes(1,2),positive

    def price(self,ts,steps,out):
        sparse=self.field
        geometry=[];errors=[];worst=[];returns=[];moments=[];periods=[];marks=[];diameters=[];endpoint_returns=[]
        snapshots={};whole_return=[[] for _ in steps]
        for h in steps:
            H,pos=self.target(h)
            errors.append(np.linalg.inv(np.linalg.cholesky(H)))
            worst.append([]);geometry.append([]);returns.append([]);marks.append([])
            moments.append([]);periods.append([]);diameters.append([]);endpoint_returns.append([])
        for it,t in enumerate(ts):
            q,J=self.model.chart(t,self.registered)
            v=[q,self.geom,self.held];endpoint=it==0 or it+1==len(ts)
            if endpoint:v.append(self.model.chart(t,self.model.registered)[0])
            query=np.vstack(v);splits=np.cumsum(list(map(len,v)))[:-1]
            field=at_coeff(t,sparse['times'],sparse['xyz'])
            raw=self.parent.jets(t,query);work=self.parent.jets(t,self.work)
            draw=E.Basis(query,*self.shape,2).jets(field);dwork=self.work_basis.jets(field)
            op=PeriodAreaReturn(work,np.zeros_like(work),B,1.,(67,73))
            period_target=op.target.copy()
            phase=self.parent.model.world.get(t);outer,ret,_=self.parent.frame(t)
            arrays=dict(core=phase.c.reshape(81,89,3),chart=phase.chart.reshape(*phase.sh,2),shift=phase.shift,
                        first_mobius=phase.b,normal_field=(phase.h[:,None]*phase.n).reshape(8,10,3),
                        right_matrix=phase.matrix,outer=outer,parent_return=ret,
                        material_shear=self.model.step*at_coeff(t,self.model.ts,self.model.charts))
            for key,value in arrays.items():snapshots.setdefault(key,[]).append(np.array(value,copy=True))
            for j,h in enumerate(steps):
                cap=self.cap*(1+h*float(sparse['relative_cap']))
                if h==0.:
                    actual=raw;error=0.;a=np.zeros(6)
                else:
                    op.target=period_target+h*np.asarray(sparse.get('shared_period_area_increment',np.zeros(3)))
                    a,res,_=op.return_to_target(work+h*dwork,B,1.)
                    actual=Retract(raw+h*draw,B,1.).apply(a);error=float(np.max(abs(res)))
                whole_return[j].append(a.copy())
                parts=np.split(actual,splits);Y,check,harm=parts[:3]
                T=J.swapaxes(1,2)@Y[:,1:3]
                WT=errors[j]@T;lam=np.linalg.eigvalsh(WT@WT.swapaxes(1,2))
                err=abs(lam-1)
                ww=[]
                for group in (slice(None,len(self.model.sites)),slice(len(self.model.sites),len(self.model.sites)+31*37),slice(len(self.model.sites)+31*37,None)):
                    local=err[group];i,ih=np.unravel_index(np.argmax(local),local.shape)
                    ww.append([float(local[i,ih]),int(i),int(ih)])
                worst[j].append(ww)
                geo=GeometryConstraints(check,cap/10,cap if endpoint else None,50)
                geometry[j].append([geo.max_curvature,geo.full_sampled_chord_upper])
                if endpoint:
                    diameters[j].append(float(max(geo.diameter)*cap))
                    endpoint_returns[j].append(a.copy())
                _,harmonic=invariants(harm,(77,89));hm=unit_hodge(harmonic.H)
                periods[j].append([hm[0,0],hm[0,1],hm[1,1],float(harmonic.density.mean())])
                moments[j].append(moment(harmonic));returns[j].append(error)
                if endpoint:marks[j].append(parts[3][:,0])
            if (it+1)%12==0:
                np.savez_compressed(out/'actual-local-world-ordered-time-prefix.npz',times=ts[:it+1],steps=steps,
                                    errors=np.asarray(worst),geometry=np.asarray(geometry),moments=np.asarray(moments),
                                    periods=np.asarray(periods),returns=np.asarray(returns))
                print('true periodic Cartesian world and registered metric',it+1,len(ts),flush=True)
        np.savez_compressed(out/'complete-physical-forward-parameter-frames-at-all-newly-validated-torus-times.npz',
                            times=ts,steps=steps,physical_returns=np.asarray(whole_return),**{k:np.asarray(v) for k,v in snapshots.items()})
        base=None;records=[]
        for j,h in enumerate(steps):
            moment_table=np.array(moments[j]);H=np.array(periods[j]);hodge=lambda row:np.array([[row[0],row[1]],[row[1],row[2]]])
            sc=scale_at(K,hodge(H[0]),hodge(H[-1]),0.);ep=price(K,moment_table[-1],moment_table[0],sc)
            cap=self.cap*(1+h*float(sparse['relative_cap']));mark=np.asarray(signed(*marks[j],self.model.measures))/cap
            # One common matrix of physical phase translations and a single positive
            # measure witness for the entire complete bank, independent of the physical mark registration.
            envelope,lift,center,mix,weights=harmonic_center(moment_table,hodge(H[0]),K,np.asarray(self.old_envelope['shared_weight']))
            saved=self.saved_path;old_ids=np.searchsorted(ts,saved['time'])
            if np.max(abs(ts[old_ids]-saved['time']))>1e-14:raise ArithmeticError('parent time subset has changed')
            path=np.column_stack([np.interp(ts,saved['time'],saved['shift'][:,a]) for a in range(2)])
            normalized=moment_table/np.asarray(self.old_envelope['shared_weight'])
            positive=np.exp(2j*np.pi*(path@K.T))*normalized
            anchor=saved['probability_weights']@positive[old_ids]
            raw_bound=float(np.max(abs(positive-anchor)))
            subset_bound=float(np.max(abs(positive[old_ids]-anchor)))
            if not j and abs(subset_bound-self.old_envelope['positive_mixture_upper'])>5e-10:raise ArithmeticError(('original shared measure or physical field not reproduced',subset_bound,self.old_envelope['positive_mixture_upper']))
            if raw_bound<envelope['positive_mixture_upper']:
                lift=path;center=anchor;mix=anchor;weights=np.zeros(len(ts));weights[old_ids]=saved['probability_weights']
                envelope['upper']=raw_bound
                envelope['positive_mixture_upper']=raw_bound
            W=np.asarray(worst[j]);G=np.asarray(geometry[j])
            maxall=float(np.max(W[:,:,0]));amp=np.abs(abs(moment_table[-1])-abs(moment_table[0]))[self.model.idx3]
            row=dict(step=float(h),registered_global_target_error=maxall,
                     error_on_three_site_sets=W[:,:,0].max(axis=0),geometry=G.max(axis=0),initial_diameter=diameters[j][0],
                     terminal_diameter=diameters[j][1],cap=cap,positive_controls=self.target(h)[1],signed=mark,
                     harmonic_center_lower=envelope['lower'],harmonic_center_upper=envelope['upper'],
                     explicit_positive_measure_upper=envelope['positive_mixture_upper'],original_time_subset_fixed_mixture=subset_bound,
                     inherited_full_path_fixed_mixture=raw_bound,endpoint_wave=ep['upper'],
                     endpoint_three=amp,return_error=max(returns[j]),independent_hodge_area_ranges=np.ptp(H,axis=0))
            if self.endpoint_checker is not None:
                row['directed_motion_transfer']=self.endpoint_checker(h,sparse['xyz'][[0,-1]],endpoint_returns[j],cap)
            if base is not None:
                row['all_new_sampled_gates']=bool(maxall<base['registered_global_target_error']
                     and np.max(G)<=1 and diameters[j][0]<=cap and min(mark)>.30
                     and ep['upper']<=base['endpoint_wave']+2e-10
                     and max(amp-base['endpoint_three'])<=1e-8
                     and envelope['positive_mixture_upper']<=base['explicit_positive_measure_upper']+2e-10)
            else:base=row
            records.append(row)
            np.savez_compressed(out/f'actual-complete-local-torus-world-step-{j}.npz',time=ts,worst=W,geometry=G,
                                marks=np.asarray(marks[j]),moments=moment_table,period_area=H,shift=lift,
                                center=center,positive_center=mix,probability_weights=weights,step=h,cap=cap,
                                true_endpoint_returns=np.asarray(endpoint_returns[j]))
            print('actual corrected whole torus, shape, joint physical motion and one global tensor',row,flush=True)
        return records


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    family=NonlinearFamily(p)
    ts=np.unique(np.r_[family.original['time'],family.field['times'],(np.arange(19)+.249)/19])
    ans=family.price(ts,(0.,1./32,.125,.375,1.),out)
    report(out,'all-nonlinear-local-cartesian-world-steps-with-one-spatial-tensor-and-a-shared-harmonic-measure.json',
           dict(time_count=len(ts),true_material_points=len(family.registered),true_geometry_points=len(family.geom),rows=ans))


if __name__=='__main__':main()
