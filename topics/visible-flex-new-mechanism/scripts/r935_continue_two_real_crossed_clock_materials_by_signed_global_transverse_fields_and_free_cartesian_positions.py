"""Change all returned crossed-clock paths using signed transverse displacements and independent Cartesian corrections."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.linalg import solve
from scipy.spatial.distance import pdist
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_restore_one_frozen_projective_material_and_its_actual_cartesian_polynomials import ProjectiveWorld
from r935_continue_the_two_returned_octic_states_by_free_positive_temporal_numerators import OcticWorld
from r935_a_bounded_circular_residue_seed_on_the_projective_material import extend
from r935_directed_endpoints_of_both_full_material_time_numerators import FullEndpoint
from r935_directed_full_rational_time_endpoints_on_the_octic_closed_sphere import OcticEndpoint
from r935_nonparallel_clock_contacts_and_the_whole_initial_diameter import Endpoint
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import edges
from r935_continue_real_rational_endpoint_fields_with_two_transverse_material_clocks import pick_columns
from r935_two_crossed_material_clocks_and_their_actual_cartesian_position_jets import full_numerator
from r935_globally_regular_transverse_fields_from_six_rotated_positions_of_the_actual_octic_sphere import prepare,Stage
from r935_retained_crossed_clock_material_labels_and_actual_ordered_partners import history_chart
from r935_two_signed_tube_radii_and_the_complete_physical_position_after_a_transverse_change import proposals,observe
from r935_interval_endpoints_of_an_affine_position_and_its_six_rotated_material_neighbors import strict
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def main(cfg,family,folder,out):
    costs={};io=0;out.mkdir(parents=True,exist_ok=True);begin=time.monotonic_ns()
    doc=dict(status='opening',family=family,source=cfg['families'][family],branches=[],qualification=False)
    def pay(k,f):
        now=time.monotonic_ns()
        try:return f()
        finally:
            a=costs.setdefault(k,[0,0]);a[0]+=1;a[1]+=time.monotonic_ns()-now
    def save():
        nonlocal io
        tot=time.monotonic_ns()-begin-io;rest=tot-sum(v[1] for v in costs.values())
        doc.update(exclusive_science_ns=tot,costs={**costs,'remaining new construction and selection':[1,rest]})
        now=time.monotonic_ns()
        try:
            p=out/'new.tmp';p.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n')
            p.replace(out/'summary.json')
        finally:io+=time.monotonic_ns()-now
    def load(name):
        nonlocal io
        now=time.monotonic_ns()
        try:return json.loads((folder/(name+'.json')).read_text())
        finally:io+=time.monotonic_ns()-now
    save()
    try:
        sources=cfg['families'][family];rec=sources['source'];old=load('source');admin=load('recovery');og=load('original')
        expected=rec['updates']
        if (old['status']!='completed' or old['fixed_metric_sha256']!=rec['metric'] or
            old['source']['artifact']!=rec['source_artifact'] or old['extra_inputs']['original']['artifact']!=sources['original']['artifact'] or
            [b['accepted'] for b in old['branches']]!=expected or any(b['status']!='returned' for b in old['branches'])):
            raise ValueError('incorrect crossed-clock archive or missing measured branch')
        fee=old['exclusive_science_ns'];prep=admin['preparation_ns']
        if (fee!=sum(v[1] for v in old['costs'].values()) or any(v[1]<0 for v in old['costs'].values())
            or fee<rec['last_printed_fee_ns'] or prep!=rec['preparation_ns'] or og['exclusive_science_ns']!=sources['original']['cost_ns']):
            raise ValueError('incorrect source costs')
        doc.update(inherited_independent_preparation_ns=prep,inherited_exclusive_science_ns=fee,
                   inherited_closing_difference_ns=fee-rec['last_printed_fee_ns'],inherited_records=admin['records'],
                   physical_clock=old['physical_clock'],descriptor=old['descriptor'],fixed_metric_sha256=rec['metric'])
        print('PARENT_CROSSED_CLOCK_EXACT_CLOSING_FEES',family,prep,fee,fee-rec['last_printed_fee_ns'],flush=True);save()
        if family=='projective':
            world=pay('restore projective polar fields and true two poses',lambda:ProjectiveWorld(og))
            endpoint_type=FullEndpoint
        else:
            donor=load('donor')
            if (donor['exclusive_science_ns']!=sources['donor']['cost_ns'] or
                og['source']['artifact']!=sources['donor']['artifact'] or og['source_cost_ns']!=donor['exclusive_science_ns']):
                raise ValueError('wrong octic donor fields')
            world=pay('restore octic material and its three genuine donor displacements',lambda:OcticWorld(og,donor))
            def endpoint_type(w,A,B):return OcticEndpoint(w,A,B,world.transfer)
        original_grids=[pay('same frozen material at new quadrature labels',lambda q=q:world.chart(q)) for q in cfg['grids']]
        w,grids=pay('extend genuine material scalar and projective special modes',lambda:extend(world,original_grids))
        if (w.digest!=rec['metric'] or w.descriptor!=old['descriptor'] or
            [tuple(v) for v in old['mode_labels']]!=w.modes):raise ValueError('incompatible mode list or material')
        parents=[]
        for b in old['branches']:
            p=w.powers(b['native_parent_index'])*b['parent_polynomial_multiplier'];x=np.asarray(b['controls'],dtype=float)
            if x.shape!=(5,10,w.dimension) or not np.isfinite(x).all() or np.any(x[:,0]):
                raise ValueError('incomplete ten-power Cartesian data')
            parents.append((p,x,b['spec']))
        h=float(Q(cfg['rational_half_tan']));eps=float(Q(cfg['regularizer']))
        ts=cfg['loads'];th=cfg['held_loads']
        # Save a separate true tape for every leg, phase and source, sharing the six input charts.
        tapes=[pay('six rotated and one central parent two-jets on each new regular grid',
                   lambda g=g,ss=ss:prepare(world,g,parents,ss,h)) for g,ss in zip(grids,(ts,ts,th),strict=True)]
        doc.update(status='restored',mode_labels=w.modes,grids=cfg['grids'],regularizer=cfg['regularizer'],
                   rational_half_tan=cfg['rational_half_tan']);save()
        for ib,(p,parent,spec) in enumerate(parents):
            b=old['branches'][ib];live=parent.copy();mat=np.zeros((2,10,7));protected=b['first_order_fixed']
            record=dict(source_branch=ib,kind=b['kind'],inherited_accepted=b['accepted'],native_parent_index=b['native_parent_index'],
                        parent_polynomial_multiplier=b['parent_polynomial_multiplier'],spec=spec,first_order_fixed=protected,
                        accepted=0,steps=[],controls=live,affine_offset=mat)
            doc['branches'].append(record);save()
            hg,history=pay('restore each old physical source, order, partner and meridian load',
                           lambda:history_chart(world,b,cfg['source_feature_loads']))
            ht=sorted({t for i,t in history});hist=pay('seven actual parent positions at all paid bad labels and loads',
                         lambda:prepare(world,hg,[(p,parent,spec)],ht,h))[0]
            record['historical_material_labels']=hg[0].labels
            record['requests']=[dict(leg=i,load=t,original=rr) for (i,t),rr in sorted(history.items())]
            inputs=[(g,tape[ib],ts,None) for g,tape in zip(grids[:2],tapes[:2],strict=True)]+[(hg,hist,ht,history)]
            def read(x,m,linear=None,stage=inputs,whole=None,detail=False):
                kw={} if linear is None else dict(zip(('role','order','ix'),linear,strict=True))
                return [pay('both material spectra and signs, historical partners and registered material endpoints',
                            lambda g=g,tape=tape,times=times,oldrows=oldrows:
                            observe(g,tape,times,p,x,spec,m,cfg,whole=whole,history=oldrows,detail=detail,**kw))
                        for g,tape,times,oldrows in stage]
            def score(v):
                values=[q['score'] for q in v]
                return max(values)+.2*np.mean(values)
            def brief(v):return [q['metrics'] for q in v]
            def setstate():record.update(controls=live,affine_offset=mat,accepted=record['accepted']+1)
            current=read(live,mat);record['initial']=brief(current);save()
            pp,signed=pay('one-sided curvature and ordered-parent chord budgets for a signed shift',
                         lambda:proposals(tapes[0][ib],ts,cfg['offset_limit'],protected))
            record['signed_parent_observations']=signed;record['signed_proposals']=[]
            for name,m in pp:
                try:
                    val=read(live,m);cand=dict(kind=name,metric_reads=brief(val),score=score(val))
                    if score(val)<score(current)-1e-10:
                        mat=m.copy();current=val;record['starting_displacement']=name
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:cand=dict(kind=name,error=repr(e))
                record['signed_proposals'].append(cand)
            if np.any(mat):setstate()
            save()
            for j,(role,k) in enumerate(cfg['movements']):
                if protected and k==1:continue
                ix=pick_columns(w,cfg['moving_columns'],j);trip=read(live,mat,(role,k,ix))
                H=sum(v[1] for v in trip);rhs=sum(v[2] for v in trip)
                sc=np.maximum(.015,np.sqrt(np.maximum(np.diag(H),0.)))
                dx=solve(H/sc[:,None]/sc[None,:]+cfg['ridge']**2*np.eye(len(sc)),rhs/sc,assume_a='pos')/sc
                dx*=min(1.,cfg['trust']/max(1e-12,max(abs(dx[:len(ix)]))),
                       cfg['affine_trust']/max(1e-12,max(abs(dx[len(ix):]))))
                step=dict(role=role,power=k,columns=ix,actual_trials=[]);best=None
                for z in cfg['scales']:
                    x=live.copy();m=mat.copy();x[role,k,ix]+=z*dx[:len(ix)]
                    m[:,k]+=z*dx[len(ix):].reshape(2,7)
                    try:
                        v=read(x,m);s=score(v);r=dict(scale=z,score=s,metrics=brief(v))
                        if s<score(current)-1.e-10 and (best is None or s<best[0]):best=s,x,m,v,r
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:r=dict(scale=z,error=repr(e))
                    step['actual_trials'].append(r)
                if best:
                    _,live,mat,current,step['selected']=best;setstate()
                record['steps'].append(step);save()
            C,B,R=grids[-1];held_tape=tapes[-1][ib]
            yn=[Stage(c,i,1.,p,live,spec,held_tape,mat,eps,full_numerator(c,p,live,spec)).X[:,0]
                for i,c in enumerate((C,B))]
            reg=pay('two independent actual endpoint material registrations',lambda:registration(*yn,rounds=cfg['rounds']))
            ids=edges(np.argmax(pdist(yn[1])),len(yn[1]))
            cert=pay('whole corrected initial image, actual terminal chord and both directed registrations',
                 lambda:strict(Endpoint(w,endpoint_type,p,parent,spec),Endpoint(w,endpoint_type,p,live,spec),
                               mat,C,reg,cfg,B.labels[ids]))
            checked=[(grids[-1],held_tape,th,None),(hg,hist,ht,history)]
            ordinary=read(live,mat,stage=checked[:1])[0];D=Q(cert['diameter_upper'])
            full,historical=read(live,mat,stage=checked,whole=D,detail=True)
            inherited_moment=bool(b['noncongruent_near_middle_from_exact_initial_speed'] and
                  np.array_equal(live[:,1],parent[:,1]) and not np.any(mat[:,1]))
            record.update(status='returned',held=ordinary,endpoint=cert,at_whole_radius=full,historical_whole=historical,
                          preserved_actual_first_image_witness=inherited_moment,
                          positive_image_by_terminal_diameter=Q(cert['unregistered_image_distance_lower'])>0)
            save()
            print('SIGNED_TRANSVERSE_RETURN',family,ib,record['accepted'],b['accepted'],ordinary['metrics'],
                  full['metrics'],historical['metrics'],float(Q(cert['lower_ratio'])),inherited_moment,
                  cert['unregistered_image_distance_lower'],doc['exclusive_science_ns'],flush=True)
        doc['status']='completed';save()
        print('SIGNED_TRANSVERSE_FINAL_FEE',family,doc['exclusive_science_ns'],flush=True)
    except Exception as e:doc.update(status='interrupted',error=repr(e));save();raise


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--family',choices=('projective','octic'),required=True)
    for key in ('config','input','output'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();main(json.loads(a.config.read_text()),a.family,a.input,a.output)
