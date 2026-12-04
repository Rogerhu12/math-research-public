"""Select a different metric once and carry both already-paid whole world charts onto it."""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r938_bound_the_gaussian_curvature_and_tilted_geodesic_gates_of_a_new_exact_spindle_clock as gates
sel,mer,ar=gates.sel,gates.mer,gates.ar


def arc(t,M,knobs):
    t=np.asarray(t);q=np.array([0,0,*knobs,0,0],dtype=float);e=M.shape*M.L;h=np.diff(e)
    if np.any(t < -1e-12) or np.any(t>M.L+1e-12):raise ValueError('Outside the original annulus')
    i=np.searchsorted(e[1:],t,side='right').clip(0,len(h)-1);z=(t-e[i])/h[i]
    prefix=np.r_[0,np.cumsum(h*(1+(q[1:]+q[:-1])/2))]
    return prefix[i]+h[i]*((1+q[i])*z+(q[i+1]-q[i])*z**4*(2.5-3*z+z*z))


def principal(W):
    X,T,U,A,M,C=W
    n=np.cross(U,T);area=np.linalg.norm(n,axis=-1)
    if area.min()<=0:raise ValueError('The registered chart loses rank')
    n=n/area[...,None]
    dot=lambda x,y:np.sum(x*y,axis=-1)
    E,F0,G=dot(T,T),dot(T,U),dot(U,U)
    a,b,c=dot(A,n),dot(M,n),dot(C,n)
    det=area*area
    mid=(G*a+E*c-2*F0*b)/(2*det)
    K=(a*c-b*b)/det
    rad=np.sqrt(np.maximum(0,mid*mid-K))
    return np.stack((mid-rad,mid+rad))


def archive_field(out,i,path,M,k):
    with np.load(path,allow_pickle=False) as z:
        row={n:z[n] for n in z.files}
    t=row['material_s'];W=row['material_six'];lam,d=M.speed(t,k)
    outW=W.copy();outW[1]=W[1]/lam[...,None]
    outW[3]=W[3]/lam[...,None]**2-W[1]*(d/lam**3)[...,None];outW[4]=W[4]/lam[...,None]
    old_k=principal(W);new_k=principal(outW)
    row.update(physical_radial_coordinate=arc(t,M,k),physical_radial_six=outW,
               evaluation_target_radius=M.values(t)[0],evaluation_target_speed=lam)
    name=out/('retained-complete-world-on-new-meridian-%d.npz'%i)
    np.savez_compressed(name,**row)
    return dict(file=name.name,bytes=name.stat().st_size,curvature_peak=float(abs(new_k).max()),
        maximum_reparametrized_curvature_difference=float(abs(old_k-new_k).max()),
        world_positions_identical=bool(np.array_equal(W[0],outW[0])),
        all_angles=int(W[0].shape[1]),all_radial_stations=int(W[0].shape[0]))


def main():
    ap=argparse.ArgumentParser()
    for key in ('config','parent','out'):ap.add_argument('--'+key,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['operator'];ctx.prec=op['precision']
    out=args.out;out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='enter',old_shape_LP=0,old_geodesic_roots=0,old_shoulder_PDE=0,old_disk_solves=0,strict_checks=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        temp=out/'summary.tmp';temp.write_text(json.dumps(doc,allow_nan=False)+'\n');temp.replace(out/'summary.json')
    save()
    try:
        paths=[]
        for pin in cfg['files']:
            f=args.parent/pin.get('as_name',pin['name']);paths.append(f)
            with f.open('rb') as h:
                if f.stat().st_size!=pin['bytes'] or hashlib.file_digest(h,'sha256').hexdigest()!=pin['sha256']:
                    raise ValueError('Different immutable object '+pin['name'])
        with np.load(paths[0],allow_pickle=False) as z:
            u=z['material_u'];first=mer.asarrays(z['full_shoulder_nine'])
        with np.load(paths[1],allow_pickle=False) as z:
            ref=json.loads(str(z['rational_radius_definition']));H=F.from_float(float(z['height']))
        with np.load(paths[2],allow_pickle=False) as z:
            last=mer.asarrays(z['nine'])
            if not np.array_equal(z['u'],u):raise ValueError('Rim label mismatch')
        if len(u)!=512 or np.max(abs(u-np.arange(512)*2*np.pi/512))>2e-12:raise ValueError('Unexpected angular register')
        bends=json.loads(paths[3].read_bytes());whole=json.loads(paths[4].read_bytes())
        transfer=json.loads(paths[5].read_bytes());hard=whole['true_spindle_six']
        old={int(row['offset']):row['witnesses']['both_ends'] for row in bends['tests'] if row.get('both_ends_exclude')}
        if set(old)!={80,-112} or not all(row['excludes_exact_hard_geometries'] for row in transfer['tests']):
            raise ValueError('Previously certified obstructions differ')
        if hard['labels']!=512 or not arb(hard['radius']).contains(ar(F(ref['p1']))):
            raise ValueError('Wrong analytic spindle')
        if not arb(hard['exact_donor_minus_saved_euclidean_uppers'][0])<ar(F('1.733e-11')) or not 2*(arb(hard['normalized_frame_operator_upper'])/2).asin()<ar(F('5.084e-11')):raise ValueError('The paid donor error exceeds the adopted transfer')
        fields=[];control=None
        for f in paths[6:8]:
            with np.load(f,allow_pickle=False) as z:
                if F.from_float(float(z['height']))!=H or abs(float(z['length'])-float(F(ref['physical_knots'][-1])))>2e-14:
                    raise ValueError('Mismatch of whole chart and radial metric')
                if control is not None and not np.array_equal(control,z['control']):raise ValueError('Different complete functions in the two holds')
                control=z['control'];fields.append((z['material_s'],z['material_u'],z['material_six']))
        left=sel.shoulder_boundary(op['transition_cells'])
        M=sel.Material(ref,left,arb(hard['true_incoming_radius_slope']),op)
        pv=[(F(ref['p0']),F(ref['v0'])),(F(ref['p1']),F(ref['v1']))];B=5/ar(H)
        # For continuity of the lifted frames the stored slopes in pv are only used under
        # the broad strict angular speed test. Enlarge their magnitudes to include true slopes.
        pv=[(p,F(1)) for p,v in pv]
        ports=mer.prepare([first,last],u)
        doc.update(original_radius_hash=hashlib.sha256(json.dumps(ref,sort_keys=True).encode()).hexdigest(),
            H=str(H),B=str(B),true_initial_metric_jets=[str(q) for q in left],
            endpoint_corrections=[[str(q) for q in v] for v in M.delta],original_material_labels=len(u),
            old_world_parameters=int(control.size))
        pool=sel.select(M,sel.float_ports([first,last]),fields,op,float(B.mid()))
        doc['candidates']=pool;doc['eligible_count']=sum(r['eligible'] for r in pool);save()
        if any(r['eligible'] for r in pool):
            shortlist=[r for r in pool if r['eligible']][:op['strict_limit']]
        else:
            shortlist=pool[:op['strict_limit']]
        selected=None;mu=arb(transfer['waist_mean']);A=arb(transfer['normalized_long_axis_coefficient'])
        for row in shortlist:
            checks=gates.directed(M,row['knobs'],ports,pv,B,op,old,mu,A,left[0])
            doc['strict_checks'].append(dict(knobs=row['knobs'],returns=checks));save()
            if checks['usable'] and row['eligible']:
                selected=row;break
        if selected is not None:
            k=selected['knobs'];defn=dict(original_radius=ref,original_radius_sha256=doc['original_radius_hash'],
                metric=M.original_metric(k),H=str(H),P=str(F(ref['p1'])),original_radius_secants_and_all_old_world_labels_retained=True)
            name=out/'fixed-new-meridian-metric.json';name.write_text(json.dumps(defn,sort_keys=True,indent=2)+'\n')
            doc.update(definition_sha256=hashlib.sha256(name.read_bytes()).hexdigest(),selected=selected,
                       registered_complete_surfaces=[archive_field(out,i,path,M,k) for i,path in enumerate(paths[6:8])])
        doc.update(status='new_metric_frozen_with_old_whole_world' if selected else 'no_new_metric_admitted',
            scope='True endpoint radius and two arc derivatives match the two donors. Interval tests certify intrinsic curvature and clearing the two original support directions. Additional all-label proposed supports, frame and Spin tests are necessary comparisons and can leave branches unresolved. Geometry and metric error on the complete world charts are sampled.');save()
    except Exception as e:
        doc.update(status='failed',error=str(e),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
