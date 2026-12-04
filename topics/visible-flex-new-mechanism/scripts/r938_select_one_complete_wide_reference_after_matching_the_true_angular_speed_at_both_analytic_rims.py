"""Select one complete two-ended wide metric from a returned world, with an independent finer material grid."""
import argparse,hashlib,json,time,traceback
from bisect import bisect_right
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r938_fit_a_curvature_certified_rotational_metric_with_two_exact_donor_jets_to_one_complete_returned_wide_world as fit
from r938_clamp_the_rotational_radius_to_both_exact_wide_donor_jets_and_certify_the_complete_gauss_budget import ar,hull
core=fit.core
bounds=core.rim.bounds


def point_delta(x,L,correction,frac):
    width=L*ar(frac)
    if x<=frac:i=0;t=ar(x)*L
    elif x>=1-frac:i=1;t=ar(x-1)*L
    else:return ar(0)
    y=abs(t)/width
    a,b,c=correction[i]
    return (1-y**3*(10+y*(-15+6*y)))*(a+t*b+t*t*c/2)


def prove_sampled_local_read(state,edge,terminal,raw,cor,L,fraction):
    grid=sorted({F(i,6144) for i in range(6145)}|{F(float(v)) for v in edge['source_knots']}|
                {F(float(v)) for v in edge['gate'] if 0<v<1})
    if len(grid)!=len(raw['radius'])+1 or grid[0]!=0 or grid[-1]!=1:
        raise ValueError('The saved directed profile grid has different structural breaks')
    depth=[];lower=[];upper=[];weak=[]
    for x,p0 in zip(state['x'],np.asarray(state['p']).reshape(-1),strict=True):
        v=F(float(x));j=max(0,min(len(grid)-2,bisect_right(grid,v)-1))
        if not grid[j]<=v<=grid[j+1]:raise ArithmeticError('Material site is not in its old cell')
        r=core.interval_from_pair(raw['radius'][j])
        if v==0:r=core.interval_from_pair(raw['end_radius'][0])
        if v==1:r=core.interval_from_pair(terminal['terminal_radius'])
        d=point_delta(v,L,cor,fraction)
        r+=d
        if not r>0:raise ArithmeticError('Updated radius interval lost positivity')
        iv=bounds(r);depth.append(iv[1]-iv[0]);lower.append(iv[0]);upper.append(iv[1])
        weak.append(float(p0)+float(d.mid()))
    form=fit.first_form(state['material'])
    return dict(estimated_from_previous_working_samples=fit.read_metric(form,np.ones(len(weak)),np.asarray(weak)**2),
        greatest_enclosing_cell_width=max(depth),
        sampled_interval_from_old_cells=dict(lower_radius=lower,upper_radius=upper,
           scope='These are guaranteed radii from the existing full cells and the new end correction. Floating tangent data are diagnostics.'))


def main():
    ap=argparse.ArgumentParser()
    for k in ('input','out','config'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['operator'];ctx.prec=op['bits']
    folder=args.out;folder.mkdir(exist_ok=True);started=time.perf_counter_ns()
    doc=dict(status='start',old_terminal_integrals=0,old_profile_cells=0,old_world_and_contact_solves=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-started
        tmp=folder/'current.tmp';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(folder/'summary.json')
    def read(group,key):
        pin=cfg[group][key];file=args.input/group/pin['name'];raw=file.read_bytes()
        if len(raw)!=pin['bytes'] or hashlib.sha256(raw).hexdigest()!=pin['sha256']:raise ValueError('Changed '+key)
        if file.suffix=='.json':return json.loads(raw)
        with np.load(file,allow_pickle=False) as q:return {k:q[k] for k in q.files}
    def write(name,obj):
        f=folder/name;f.write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n');b=f.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    try:
        save();term=read('terminal','summary');old=read('fine','summary');raw=read('fine','clock')
        edge=read('chart','definition');field=read('reference','field');bank=read('origin','field')
        target=read('world','summary');source=target['source'];coarse=read('world','coarse');fine=read('world','held')
        read('world','selected')
        if (term['input_metric']!=cfg['reference']['field'] or term['registered_rims']!=cfg['chart']['definition']
          or term['source']['origin']!=cfg['origin']['field'] or not term['analytical_disk_on_selected_metric']['outside']
          or old['levels'][0]['directed_cell_archive']!=cfg['fine']['clock']
          or old['source']['chart']['definition']!=cfg['chart']['definition']
          or target['selected']!=cfg['world']['selected'] or source['reference']!=cfg['reference']['field']
          or target['held'][0]['file']!=cfg['world']['coarse'] or target['held'][1]['file']!=cfg['world']['held']):
            raise ValueError('A directed input archive or one complete world is different')
        for k,h in [('meridians','controls'),('source_knots','knots'),('W','W'),('Q','Q'),('gate','gate'),('length','length')]:
            if not np.array_equal(edge[k],field[h]):raise ValueError('Changed '+k)
        if int(bank['angle_sign'])!=1:raise ValueError('Wrong angular orientation')
        Lq=F(float(edge['length']));L=ar(Lq);left=core.shoulder();right,rim=core.disk(bank,op)
        B=ar(F(5)/F(source['exact_radius']));Jr=right[0]*ar(F(float(bank['c'])))/core.exact('.37')
        chord=fit.boundary_distance(edge)
        doc.update(status='endpoint_jets',exact_donor_jets=[list(map(bounds,left)),list(map(bounds,right))],
             intrinsic_K_working_budget=bounds(B**2),proper_length_parameter=str(Lq),
             true_disk=rim,all_angles_same_label_finite_rim_chord=chord,world=cfg['world']['selected'])
        finite=[]
        for ring,p in zip(('original_left','original_right'),(left[0],right[0]),strict=True):
            mean2,g2,info=core.rim.circle(edge[ring]);ratio=bounds(g2/(p*p))
            finite.append(dict(ring=ring,angular_speed_squared_ratio=ratio,inside_1ppm=ratio[0]>=.999999 and ratio[1]<=1.000001,
                mean_metric=bounds(mean2),continuous_metric=bounds(g2)))
        doc['registered_angular_fields']=finite;save()
        if not all(x['inside_1ppm'] for x in finite):raise ArithmeticError('One complete Fourier hard rim fails the new exact target at one part per million')
        cor,local=core.local_repair(left,right,L,field,edge,term,raw,op)
        frac=F(op['repair_fraction'])
        for level_id,state in enumerate((coarse,fine)):
            local['grid_'+str(level_id)]=prove_sampled_local_read(state,edge,term,raw,cor,L,frac)
        doc.update(local_repair=dict(fraction=str(frac),end_correctors=[list(map(bounds,c)) for c in cor],**local));save()
        profiles,rows,log=fit.certified_candidates(left,right,L,coarse,op)
        doc.update(new_linear_programs=len(log),linear_programs=log,profile_trials=rows);save()
        selected=[]
        for i,((a,q),r) in enumerate(zip(profiles,rows,strict=True)):
            if 'coarse' not in r:continue
            r['two_ended']=fit.scalar_window(a,q,L,left,Jr,B,chord[1],op['mean_depth'])
            m=r['two_ended']
            r['all_filters']=m['registered_length_room_lower']>=0 and m['whole_positive_mean_envelope_excess_upper']<=0
            if r['all_filters']:selected.append((r['coarse']['worst'],i))
            save()
        mode='additive'
        state=dict(schema='analytic-wide-donor-Bernstein-v1',origin=cfg['origin']['field'],original_radius_input=cfg['reference']['field'],
            Fourier_rims=cfg['chart']['definition'],parent_world=cfg['world']['selected'],length=str(Lq),
            cut_station=op['right_station'],pole_station=op['pole_station'],P='.37',W=str(F(float(bank['w'][0]))),c=str(F(float(bank['c']))),
            outside='Original material shoulder on the left and analytic Smyth radial law on the right, continued across the regular poles and reflected waist',
            angular_period='2*pi',exact_endpoint_definitions='Use the real original donor functions and their true two jets as specified by the pinned analytic source; interval midpoints only for numeric evaluation.',
            defining_sources=cfg['sources'][:3],finite_rims=finite)
        if selected:
            _,i=min(selected);r=rows[i];a,q=profiles[i];M=fit.basis(fine['x'],op['bernstein_degree'])
            fine_read=fit.read_metric(fit.first_form(fine['material']),M@fit.mid(a),M@fit.mid(q))
            state.update(degree=op['bernstein_degree'],coefficient_increments=[str(F(float(v))) for v in r['work_coefficients']],
              free_indices=[3,op['bernstein_degree']-3],base='lapse squared one; radius squared from elevated quintic Hermite of the exact squared donor radii, with first two derivatives in physical t',winning_index=i)
            mode='polynomial';doc.update(selected_coarse=r['coarse'],independent_fine=fine_read,selected_index=i)
        else:
            state.update(repair_fraction=str(frac),original_acceleration_scales=[str(F(float(op[k]))) for k in ('sign_scale','negative_curvature_blend')],
                formula='Original two-mirror radius plus (donor minus original value, slope and second derivative Taylor polynomial) times 1-smoothstep5(abs(distance)/width) at each end, width=repair_fraction*L. Lapse one.')
            if local['whole_middle_absolute_K_upper']>=float(B.lower())**2:raise ArithmeticError('Neither form meets the intrinsic curvature budget')
        state['mode']=mode;doc['metric']=write('selected-complete-wide-rotational-metric.json',state)
        doc['unchanged_physics']=[dict(phase=h['ordered_phase'],peak_principal_curvature=h['independent_pair']['world']['kappa'],
             fixed_source_violations=[r['penetration'] for r in h['independent_pair']['hard_sources']],
             moving_source_violations=[r['penetration'] for r in h['independent_pair']['world']['spatial_balls']]) for h in target['held']]
        doc.update(status='complete',mode=mode,scope='The selected metric is a new complete analytic-donor reference. The curvature and two individual rim circumference tests are continuous. The two-sided positive-K mean envelope and same-label chord test concern the polynomial candidates only. The chord certificate uses the stored full Fourier rim positions. Common-label Gram and ordered phase are finite reads of the retained spatial object; its curvature and ball failures survive a change of reference. The returned Fourier surface and exact donor through the original dyadic Smyth parameters remain distinct objects.');save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
