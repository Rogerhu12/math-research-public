"""Full closed-domain R1180 interval tube job, single scientific worker.

Usage: python r1180_run149_signed_tube_interval.py --parameters SPEC --out DIR
Three nested mathematical enclosures carry every undecided full box forward.
Scratch coordinates never enter the stage or final receipts.
"""
import argparse
from collections import deque
from hashlib import sha256
import json
from pathlib import Path
import struct
import time

import numpy as np

from r1180_run149_interval import I, interval as c
from r1180_run149_primitives import Moments as Table
from r1180_run149_geometry import KINDS, RADII, grades


GOALS=tuple((r,k) for r in RADII for k in ('support','curvature'))
ALL=(1<<len(GOALS))-1
BOX=struct.Struct('>BBH6d')
LABELS=tuple(f'{r:.3f}-{k}' for r,k in GOALS)


def write(path,data):
    raw=(json.dumps(data,ensure_ascii=False,allow_nan=False,sort_keys=True,
                    separators=(',',':'))+'\n').encode()
    tmp=path.with_suffix('.pending')
    tmp.write_bytes(raw);tmp.replace(path)
    return {'path':path.name,'bytes':len(raw),'sha256':sha256(raw).hexdigest()}


def box_digest(boxes):
    h=sha256();count=0;items=[0]*len(GOALS);max_width=[0.,0.,0.]
    for k,mask,depth,*limits in boxes:
        h.update(BOX.pack(k,mask,depth,*limits));count+=1
        for i in range(len(GOALS)): items[i]+=bool(mask&(1<<i))
        for i in range(3): max_width[i]=max(max_width[i],limits[2*i+1]-limits[2*i])
    return {'count':count,'bytes':count*BOX.size,'sha256':h.hexdigest(),
            'undecided_by_goal':dict(zip(LABELS,items)),
            'max_width_tau_z_centimeters_and_label':max_width,
            'format':'FIFO records, big endian >BBH6d: kind, active-mask, depth, tau lo/hi, 100z lo/hi, label lo/hi'}


def initial(spec):
    edges=sorted(set(spec['z_breaks_centimeters']))
    answer=deque()
    for k,name in enumerate(KINDS):
        par=(spec['rounded_normal_bins'] if name.startswith('round') else
             ([-1.,1.] if name.startswith('flat-Y') else spec['flat_coordinate_bins']))
        for left,right in zip(edges,edges[1:]):
            for ta,tb in zip(spec['tau_bins'],spec['tau_bins'][1:]):
                for a,b in zip(par,par[1:]):
                    answer.append((k,ALL,0,ta,tb,left,right,a,b))
    return answer


def location(box):
    k,_,depth,ta,tb,za,zb,aa,ab=box
    return {'kind':KINDS[k],'depth':depth,'tau_t_squared':[ta,tb],
            'material_100_abs_z':[za,zb],
            'n_y_magnitude_or_signed_facet_coordinate':[aa,ab],
            'covered_reflections':'both z halves by (Y,z)->(-Y,-z), both X signs by X reflection'}


def split(box):
    k,mask,depth,*lim=box
    scales=(3.,1./22.,0. if KINDS[k].startswith('flat-Y') else 3.5)
    scores=[s*(lim[2*i+1]-lim[2*i]) for i,s in enumerate(scales)]
    order=sorted(range(3),key=lambda i:-scores[i])
    for i in order:
        lo,hi=lim[2*i:2*i+2];mid=(lo+hi)*.5
        if lo<mid<hi and scales[i]>0:
            a=lim.copy();b=lim.copy();a[2*i+1]=mid;b[2*i]=mid
            return ((k,mask,depth+1,*a),(k,mask,depth+1,*b))
    return ()


def cap_proof():
    # Both polar disks and both overlapping shoulder tails |z| >= 3.89.
    # All marks and all phases, incl. flat top rectangles. See R1182.
    norm_max=c('1.40')
    axial=c('3.89')*c('.942')
    lhs=c('.985')*axial-c('1.40')*c('1.30')
    gap=lhs-c('.93')*norm_max
    curvature_gap=c('.995')-c('.93')
    if not (gap.lo>0 and curvature_gap.lo>0): raise ArithmeticError('analytic cap bound')
    return {'domains':['lower full graph cap','upper full graph cap',
                       'both actual shoulder overlaps 3.89 <= abs(z) <= 3.91'],
            'all_t':[0,1],'support_unnormalized_lower_margin_at_r_093':float(gap.lo),
            'local_focal_radius_lower':.995,
            'all_three_radii_all_six_goals':'certified analytically',
            'reason':'G′X+J′Y>=0, M′>=.985, axial displacement from center>=3.89*.942, lateral <=1.30, normal covector norm<=1.4; translated convex graphs Hess<=1'}


def blank():
    return {name:{'certified_positive_leaves':0,'certified_negative_leaves':0,
                  'least_positive_lower':None,'negative_witness':None,
                  'largest_positive_depth':0} for name in LABELS}


def counts(archive,queue_state):
    ans={}
    for goal in LABELS:
        s=archive[goal];n=queue_state['undecided_by_goal'][goal]
        ans[goal]={'certified_positive_leaves':s['certified_positive_leaves'],
                   'certified_negative_leaves':s['certified_negative_leaves'],
                   'remaining_full_boxes':n,
                   'classification':('has_strict_negative_box' if s['certified_negative_leaves']
                                     else ('strict_positive_on_whole_domain' if n==0
                                           else 'unresolved')),
                   'least_strict_positive_bound':s['least_positive_lower'],
                   'negative_witness':s['negative_witness'],
                   'largest_positive_depth':s['largest_positive_depth']}
    return ans


def result_semantics(data):
    out={}
    for r in RADII:
        ps=data[f'{r:.3f}-support']['classification']
        kc=data[f'{r:.3f}-curvature']['classification']
        out[f'{r:.3f}']=('strict_whole_normal_tube_on_eta_zero_baseline'
                          if ps==kc=='strict_positive_on_whole_domain'
                          else ('strict_physical_focal_violation_at_this_radius'
                                if kc=='has_strict_negative_box' else
                                ('chosen_star_center_insufficient' if ps=='has_strict_negative_box'
                                 else 'unresolved')))
    return out


def run(spec,out,digest):
    np.seterr(over='raise',invalid='raise',divide='raise',under='ignore')
    start=time.monotonic(); wall=spec['wall_seconds']
    todo=initial(spec); roots=len(todo); archive=blank(); stage_ids=[]
    total_split=0;total_eval=0;caps=cap_proof()
    print(json.dumps({'event':'real_domain_started','initial_boxes':roots,
                      'stages':len(spec['stages']),'wall_seconds':wall,
                      'physical_time':'t in [0,1], tau=t^2 ranges over [0,1]'}),flush=True)
    for stage_index,config in enumerate(spec['stages']):
        stage_start=time.monotonic()
        budget=config['split_budget']; split_count=0; eval_count=0
        incoming=box_digest(todo);tab=Table(config['primitive_cells_per_centimeter'])
        # For each finite stage even an unsplittable or budget-ended leaf is
        # retained with every undecided bit. No corner or phase gets dropped.
        parked=deque();last_log=stage_start; reason='domain_resolved'
        while todo:
            if time.monotonic()-start>=wall:
                reason='scientific_wall_budget';break
            if time.monotonic()-stage_start>=config['wall_budget_seconds']:
                reason='nested_stage_wall_budget';break
            if split_count>=budget:
                reason='nested_stage_split_budget';break
            batch=[todo.popleft() for _ in range(min(spec['batch'],len(todo)))]
            masks=np.array([b[1] for b in batch],dtype=np.int32)
            for k,kind in enumerate(KINDS):
                ix=np.array([i for i,b in enumerate(batch) if b[0]==k],dtype=int)
                if len(ix)==0: continue
                v=np.array([batch[i][3:] for i in ix],dtype=float)
                rs=grades(kind,I(v[:,0],v[:,1]),I(v[:,2],v[:,3]),I(v[:,4],v[:,5]),tab)
                for j,row in enumerate(rs):
                    _,badcurv,badstar,sl,sh,cl,ch,goodcurv,goodstar=row
                    for g,good,bad,lb,ub in ((2*j,goodstar,badstar,sl,sh),
                                              (2*j+1,goodcurv,badcurv,cl,ch)):
                        if np.any(np.isnan(lb)|np.isnan(ub)):
                            raise ArithmeticError('non-finite enclosure bound')
                        active=(masks[ix]&(1<<g))!=0
                        yes=np.flatnonzero(active & good); no=np.flatnonzero(active & bad)
                        entry=archive[LABELS[g]]
                        entry['certified_positive_leaves']+=len(yes)
                        entry['certified_negative_leaves']+=len(no)
                        if len(yes):
                            z=int(yes[np.argmin(lb[yes])]);bound=float(lb[z])
                            old=entry['least_positive_lower']
                            if old is None or bound<old['value']:
                                entry['least_positive_lower']={'value':bound,'box':location(batch[ix[z]])}
                            entry['largest_positive_depth']=max(
                                entry['largest_positive_depth'],max(batch[ix[i]][2] for i in yes))
                        if len(no):
                            z=int(no[np.argmin(ub[no])]);bound=float(ub[z])
                            old=entry['negative_witness']
                            if old is None or bound<old['upper_bound']:
                                entry['negative_witness']={'upper_bound':bound,'box':location(batch[ix[z]])}
                        masks[ix[yes]] &= ~(1<<g); masks[ix[no]] &= ~(1<<g)
            for box,mask in zip(batch,masks):
                if mask==0: continue
                current=(box[0],int(mask),*box[2:])
                children=split(current) if split_count<budget else ()
                if len(children)==2: todo.extend(children);split_count+=1
                else: parked.append(current)
            eval_count+=len(batch)
            if time.monotonic()-last_log>=spec['progress_seconds']:
                print(json.dumps({'event':'real_subdivision','stage':stage_index,'evaluated':eval_count,
                                  'splits':split_count,'undecided_queue':len(todo)+len(parked),
                                  'negative_by_goal':{k:v['certified_negative_leaves'] for k,v in archive.items()},
                                  'elapsed_seconds':time.monotonic()-start}),flush=True)
                last_log=time.monotonic()
        todo.extend(parked); total_split+=split_count;total_eval+=eval_count
        if todo and reason=='domain_resolved': reason='binary_resolution_or_budget'
        remaining=box_digest(todo); conclusions=counts(archive,remaining)
        record={'stage':stage_index,'original_parameter_sha256':digest,
                'source_representation':'R1180 eta=0 continuum interval model',
                'wall_s':time.monotonic()-stage_start,'stop':reason,'split_budget':budget,
                'table_cells_per_centimeter':config['primitive_cells_per_centimeter'],
                'incoming_ledger':incoming,'outgoing_ledger':remaining,'evaluated_boxes':eval_count,
                'actual_splits':split_count,'cumulative_splits':total_split,'cumulative_evaluations':total_eval,
                'physical_cap_proof':caps,'full_domain_by_goal':conclusions,
                'whole_tube_classifications':result_semantics(conclusions)}
        identity=write(out/f'stage-{stage_index}.json',record);stage_ids.append(identity)
        print(json.dumps({'event':'natural_stage_return','stage':stage_index,'identity':identity,
                          'evaluations':eval_count,'splits':split_count,
                          'remaining':remaining['count'],'classifications':record['whole_tube_classifications']}),flush=True)
    remaining=box_digest(todo);conclusions=counts(archive,remaining)
    final={'natural_exit':0,'original_parameter_sha256':digest,'original_root_boxes':roots,
           'all_physical_material':'two caps; lower shoulder; waist; upper shoulder including every flat facet and both quadratic seams',
           'full_t':[0,1],'scientific_elapsed_s':time.monotonic()-start,
           'original_split_budget':sum(s['split_budget'] for s in spec['stages']),
           'all_actual_splits':total_split,'all_actual_evaluations':total_eval,'stages':stage_ids,
           'final_ledger':remaining,'physical_cap_proof':caps,'full_domain_by_goal':conclusions,
           'whole_tube_classifications':result_semantics(conclusions),
           'logic':'star failure alone is not a reach counterexample. .93 or .917 positive certifies the strong baseline threshold. Strict curvature failure at .877 rules out .1 D0 since D0>=8.77. A positive eta follows only in a sufficiently small fixed neighborhood with a strict margin. The mixed Gram is still unpaid.'}
    ident=write(out/'final-tube-certificate.json',final)
    print(json.dumps({'event':'natural_interval_terminal','identity':ident,
                      'classifications':final['whole_tube_classifications']}),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--parameters',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args()
    payload=args.parameters.read_bytes()
    spec=json.loads(payload);args.out.mkdir(parents=True,exist_ok=True)
    run(spec,args.out,sha256(payload).hexdigest())
