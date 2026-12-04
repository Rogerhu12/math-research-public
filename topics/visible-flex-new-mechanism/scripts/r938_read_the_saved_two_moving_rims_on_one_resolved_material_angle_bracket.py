"""Resolve the finite material angle of two already stored Gauss frames without refitting their waves."""
from pathlib import Path
import json
import sys
import time
import traceback
import numpy as np
from r938_propagate_two_moving_angular_traces_from_both_registered_gauss_rims_and_restore_their_common_terminal_moment import Waves, TAU
from r938_fit_the_spatial_gauss_density_through_every_return_of_the_fixed_small_core_metric_with_coupled_matrix_cones import file_info, physical_read


class MaterialWaves(Waves):
    def bracket(self):
        if hasattr(self,'material_table'):return self.material_table
        x=self.base.h.x;add=np.linspace(0,TAU,max(513,8*len(self.k)+1))
        pos=np.clip(np.searchsorted(x,add),1,len(x)-1)
        keep=(add-x[pos-1]>2e-10)&(x[pos]-add>2e-10)
        self.material_table=np.sort(np.r_[x,add[keep]])
        # Keep every original hard break and only discard redundant auxiliary brackets.
        if np.min(np.diff(self.material_table))<=1e-11:raise ArithmeticError('Unresolved gaps in the original source angular chart')
        return self.material_table

    def inverse(self,co,u):
        if not hasattr(self,'audit'):
            self.audit=dict(calls=0,minimum_rate=1e200,minimum_secant=1e200,maximum_root_residual=0.,maximum_degree_error=0.)
        self.audit['calls']+=1
        x=self.bracket();mass,j=self.eval_point(co,x,False);gap=np.diff(x);sec=np.diff(mass)/gap
        rate=float(j.min());secmin=float(sec.min());err=float(max(abs(mass[0]),abs(mass[-1]-TAU)))
        self.audit['minimum_rate']=min(self.audit['minimum_rate'],rate)
        self.audit['minimum_secant']=min(self.audit['minimum_secant'],secmin)
        self.audit['maximum_degree_error']=max(self.audit['maximum_degree_error'],err)
        if rate<=0 or secmin<=0 or err>1e-9:
            k=int(np.argmin(sec));raise ValueError(str(dict(rate=rate,secant=secmin,degree_error=err,t=co[1],x0=x[k],x1=x[k+1],q0=mass[k],q1=mass[k+1])))
        target=np.asarray(u)-co[6];turn=np.floor(target/TAU);target-=turn*TAU
        i=np.clip(np.searchsorted(mass,target)-1,0,len(x)-2);a=x[i].copy();b=x[i+1].copy()
        th=a+(b-a)*(target-mass[i])/(mass[i+1]-mass[i])
        for _ in range(40):
            q,j=self.eval_point(co,th,False);res=q-target
            if np.max(abs(res),initial=0)<5e-13:break
            a=np.where(res<0,th,a);b=np.where(res>=0,th,b);test=th-res/j
            th=np.where(abs(res)<2e-14,th,np.where((a<test)&(test<b),test,(a+b)/2))
        residual=float(np.max(abs(self.eval_point(co,th,False)[0]-target),initial=0))
        self.audit['maximum_root_residual']=max(self.audit['maximum_root_residual'],residual)
        if residual>2e-11:raise ArithmeticError('Failed material longitude '+str(residual))
        return th,turn


def previous_bracket(G):
    comparison=np.unique(np.r_[G.base.h.x,np.linspace(0,TAU,max(129,4*len(G.k)+1))])
    co=G.coefficients(np.array([0.]))[0];q,j=G.eval_point(co,comparison,False)
    dq=np.diff(q);dx=np.diff(comparison);k=int(np.argmin(dq));new=G.bracket()
    return dict(previous_dx_min=float(dx.min()),previous_mass_increment_min=float(dq[k]),
                previous_min_rate=float(j.min()),previous_degree_error=float(abs(q[-1]-TAU)),
                x_pair=comparison[k:k+2].tolist(),mass_pair=q[k:k+2].tolist(),
                genuine_source_knots=len(G.base.h.x),new_total_knots=len(new),new_minimum_gap=float(np.diff(new).min()))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    o=cfg['saved_wave_material'];start=time.perf_counter_ns()
    doc=dict(status='enter',old_wave_fits=0,old_wave_amplitudes=0,old_world_angle_scans=0,old_cone_LP=0,results=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;f=out/'partial.tmp';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    try:
        files={k:inp/v['name'] for k,v in cfg['input_objects'].items()}
        for k,v in files.items():
            if file_info(v)!=cfg['input_objects'][k]:raise ValueError('Different frozen data '+k)
        prior=json.loads(files['moving_summary'].read_text())
        if prior['status']!='complete_without_admitted_moving_trace' or len(prior['waves'])!=10 or sum(len(i['actual']) for i in prior['waves'])!=40:
            raise ValueError('Expected ten completed wave banks and forty saved amplitude tests')
        with np.load(files['rims'],allow_pickle=False) as r:
            ends=[r['independent_left'],r['independent_right']];uend=r['independent_u']
            off=r['left'][0].mean(axis=0)-r['right'][0].mean(axis=0)+np.array(json.loads(files['summary'].read_text())['pose']['pole'])
        for i in o['indices']:
            key='wave'+str(i);src=next(x for x in prior['physical_tests'] if x['index']==i)
            if src['definition']!=cfg['input_objects'][key] or src['error']!='Nonmonotone or unregistered moving trace':raise ValueError('The chosen physical read differs')
            W=MaterialWaves.load(files['frame'],files[key]);row=dict(index=i,definition=src['definition'],
                old_failure_diagnostic=previous_bracket(W),old_azimuth_maximum=src['independent_azimuth']['normal']);doc['results'].append(row);save()
            cuts=np.unique(np.r_[W.breaks,cfg['stored_intrinsic_turns'],.02147873,.02167627,.02666667,.02959932,.51382446])
            try:
                row['material']=physical_read(W,cuts,o,ends,uend,off,out,'held-moving-rims-'+str(i));row['status']='both_registered_grids_returned'
            except (ValueError,ArithmeticError) as err:
                row.update(status='material_read_failed',error=str(err))
            row['bracket_audit']=getattr(W,'audit',None);save()
        doc.update(status='complete',scope='Only the root bracket changes. Both original mathematical frames, amplitudes, endpoint data and Fourier projections stay fixed. Replacing numerically coincident table entries cannot certify a positive derivative throughout a two-dimensional region.');save()
    except BaseException as err:doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise
    finally:print('SAVED_MOVING_RIM_MATERIAL',json.dumps(doc,allow_nan=False),flush=True)


if __name__=='__main__':main()
