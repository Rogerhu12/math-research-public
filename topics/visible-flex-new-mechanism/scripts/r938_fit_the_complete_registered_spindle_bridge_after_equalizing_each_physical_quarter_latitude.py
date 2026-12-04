"""Restore the closed two-mirror solution and solve the latitude-length equation on its full material bridge."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
import r938_join_the_corrected_frozen_radius_mirrors_to_both_full_spindle_and_shoulder_rims as prior
import r938_bound_the_center_and_ray_of_each_closed_mirror_latitude_before_angular_registration as proto
import r938_register_a_full_quarter_latitude_by_its_signed_convex_length_root_and_one_monotone_angular_primitive as arc

Q=proto.Q


class Ports:
    def __init__(self,body):
        self.body=body
        self.cache={}
    def __call__(self,u):
        key=u.tobytes()
        if key not in self.cache:
            # Use the actual complete parents on all reflected material labels, then
            # project the base model. The small omitted full-rim part is restored below.
            src=self.body.ends(np.concatenate((u,np.pi-u,np.pi+u,2*np.pi-u))%(2*np.pi))
            out=[]
            for A in src:
                a,b,c,d=np.split(A,4,axis=2);e=np.array([1,-1,1])[None,:,None,None]
                out.append((a+b*e*[-1,1,1]+c*[-1,-1,1]+d*e*[1,-1,1])/4)
            self.cache[key]=out
        return self.cache[key]


class Full(prior.Complete):
    def __init__(self,portbody,model,pair,n,knobs,parts):
        super().__init__(model.axis,portbody.cf,portbody.wa,portbody.c,portbody.R,parts,knobs,portbody.memo)
        self.model=model;self.width,self.bulge=pair
        self.t=np.linspace(0.,1.,n+1);self.prims=model.rims(self.t)
        self.reports=[];self.invs=[]
    def position(self,s,u):
        uv=u%(2*np.pi);g=np.minimum((uv/Q).astype(int),3);r=np.where(g%2==0,uv-g*Q,(g+1)*Q-uv)
        t=np.clip(r/Q,0.,1.)
        flip=np.stack((np.where((g==0)|(g==3),1,-1),np.where(g<2,1,-1),np.ones_like(g)),axis=-1)
        direction=np.where(g%2==0,1,-1)
        coat=np.stack([flip*direction[:,None]**b for a,b in prior.parent.orders])
        # Two radial traces of the original minus the four-mirror projection. Its
        # entire physical norm is recorded separately, and it is generally nonzero for a saved float input.
        original=self.ends(uv)
        avg=self.model.ends(r)
        dif=[raw-inner*flip[None,None,:,:]*np.array([direction**b for b in range(3)])[None,:,:,None]
             for raw,inner in zip(original,avg,strict=True)]
        ans=[];self.parity=np.max([np.max(np.linalg.norm(x,axis=-1),axis=-1) for x in dif],axis=0)
        for x in s:
            st=arc.Station(self.model,float(x),self.t,self.width,self.bulge,self.prims)
            W,read=st.evaluate(t)
            self.reports.append(st.report);self.invs.append(read);W*=coat
            for h,D in enumerate(dif):
                z=x-h*self.f.L
                if abs(z)>=self.op['port_width']:continue
                for ind,(a,b) in enumerate(prior.parent.orders):
                    for j in range(3):
                        W[ind]+=proto.radial_card(x,self.f.L,h,self.op['port_width'],j)[a]*D[j,b]
            ans.append(W)
        return np.stack(ans,axis=1)
    def full_read(self,spec):
        physical,fields=self.read(spec,True)
        def extremes(rows,key):return [float(min(x[key] for x in rows)),float(max(x[key] for x in rows))]
        physical.update(center_margin=extremes(self.reports,'center_margin'),amplitude=extremes(self.reports,'root'),
            convex_root_derivative=extremes(self.reports,'root_derivative'),minimum_velocity_coefficient=extremes(self.reports,'velocity_Bernstein_minimum')[0],
            preliminary_longitude_projection=extremes(self.reports,'physical_velocity_projection'),
            true_speed_interpolation_disagreement=extremes(self.invs,'physical_to_interpolated_speed_error')[1],
            inverse_integrated_error=extremes(self.invs,'inverse_integrated_gap')[1],
            maximum_register_velocity_variation=float(max(x['material_positive_lower'] for x in self.invs)),
            full_parent_minus_projected_rim_nine=self.parity.tolist())
        return physical,fields


def main():
    ap=argparse.ArgumentParser()
    for n in ('config','out','parent'):ap.add_argument('--'+n,required=True,type=Path)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',seeds=[],independent=[],old_LP_repeated=0,old_shoulder_or_disk_solves=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        q=out/'summary.tmp';q.write_text(json.dumps(doc,allow_nan=False)+'\n');q.replace(out/'summary.json')
    save()
    try:
        for q in cfg['files']:
            f=args.parent/q['name']
            with f.open('rb') as fd:
                if f.stat().st_size!=q['bytes'] or hashlib.file_digest(fd,'sha256').hexdigest()!=q['sha256']:raise ValueError('Paid input changed')
        path=lambda i:args.parent/cfg['files'][i]['name']
        cert=json.loads(path(3).read_bytes())
        if not cert['quarter'][-1]['all_quarter_chords_strictly_shorter']:raise ValueError('The true quarter chord has not passed')
        with np.load(path(2),allow_pickle=False) as z:d={k:z[k].copy() for k in z}
        with np.load(path(0),allow_pickle=False) as z:
            cf=z['shoulder_primary_coefficients'][-1].copy();lower=z['six_at_labels'].transpose(1,0,2,3).copy()
        with np.load(path(1),allow_pickle=False) as z:
            c,R=prior.receiver(z);cap=z['physical_covered_cap_six'].copy()
            k=int(np.flatnonzero(z['selected_p']==.55)[0]);X=z['all_nine_at_selected_radii'][k].copy()
        keep=np.linspace(c.P,.75,19)<.55
        cap=np.concatenate((cap[:,:28],cap[:,28:][:,keep],prior.parent.six(X)[:,None,::2]),axis=1)
        wa=prior.parent.prev.relief.Waist(cfg['design'],160);op=cfg['operator']
        raw=prior.Complete(proto.lift.MirrorLift(d),cf,wa,c,R,(lower,cap),op,{})
        curves=proto.Curves(d,Ports(raw),op)
        doc['paid_chord_gap']=cert['quarter'][-1]['minimum_gap_lower_float']
        doc['actual_axis_transverse_approximation']=dict(heat_modes=op['heat_modes'],maximum_source_norm=curves.acceleration_bound,
            maximum_Fejer_endpoint_error_on_shared_nodes=curves.fejer_error)
        best=None;bestval=np.inf;save()
        for pair in op['candidates']:
            B=Full(raw,curves,pair,op['work_order'],op,(lower[:,:,::4],cap[:,:,::2]))
            try:
                r,_=B.full_read(op['work']);r['case']=pair;doc['seeds'].append(r)
                if r['regular']:
                    score=r['fixed_metric'][0]+max(0.,r['axis_aware_curvature_times_diameter']/10-1)+sum(max(0.,-w['margin']/.25) for w in r['signed_balls'])
                    if score<bestval:bestval=score;best=pair
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:doc['seeds'].append(dict(case=pair,rejection=repr(e)))
            save()
        if best is None:
            doc['status']='no_regular_accepted_candidate';save();return
        doc['selection']=best;save()
        for j,(n,spec) in enumerate(op['held']):
            # Fixed finite chart on both held grids. Changing n would define a different
            # root and a different finite arclength inverse, so keep it invariant.
            if n!=op['work_order']:raise ValueError('The two holdouts changed the finite chart')
            B=Full(raw,curves,best,n,op,(lower,cap));r,F=B.full_read(spec)
            r['archive']=prior.archive(out/f'registered-full-quarter-frozen-bridge-{j}.npz',**F)
            doc['independent'].append(r);save()
        doc.update(status='complete',scope='One fixed radius and the real registered donors. The scalar root uses a fixed positive trapezoid rule and the material inverse uses its corresponding C2 cumulative spline. The actual Gram, signed curvature and physical chord margins use derivatives of that same finite map. The continuum arclength construction would set the true entire circumferential speed. The numerical difference is reported directly.');save()
    except Exception as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
