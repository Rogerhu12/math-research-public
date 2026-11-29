"""Follow the genuine two-source R932 result through full-shape trials, then one frozen material family."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
from time import monotonic_ns
import numpy as np
from r885_complete_named_scientific_operands import Pause,put,raw,sha,aid
from r932_receive_the_two_complete_original_archives_and_costs import MaterialBook
from r932_released_two_hard_ports_and_whole_geometry import IDENT,labels
from r932_two_cauchy_routes_full_port_columns_and_angular_metric import Reader
from r932_joint_two_grid_trials_and_actual_physical_gates import FAIL,model,signed,proposal,scores,better,qualified
from r932_full_continuous_work_flow_on_original_and_released_worlds import field_nodes,coefficient_table,audit
from r894_certified_mass_energy_on_registered_tangent_boxes import PI
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import IDENT as OLD


def continuous(book,candidate,receipt):
    # Every quantity bounding the undeformed shell holds uniformly on the registered port rectangle.
    # The reserved post-fit test uses a sufficient near-pair cut, not a restriction on q in the search.
    selected=receipt['selected'];q=candidate['q'][3:]
    d=Q(7,100)*sum(abs(Q(x)) for x in q)
    base_r=Q(selected['reference_normal_radius']);D=Q(selected['diameter_upper'])+2*d
    r=3*D/100;k=Q(111,10);lam=Q(501,500);Rc=Q(94,1000)
    setup=(base_r>Rc and r*k<1 and r+d<Q(99,100)*Rc and
           Q(145,100)*2*Rc*lam*k<PI.lo)
    # arcsin(.99)<1.45 from the alternating degree-seven lower sine polynomial.
    a=Q(145,100)
    setup=setup and a-a**3/6+a**5/120-a**7/5040>Q(99,100)
    # For d<=.0005, integrate the complete unmarked two-sided normal tube. For each
    # closed sphere Gauss--Bonnet gives volume=2h*area+8πh³/3. Old surface area<105
    # follows inside B(1.55+.09); the known marked separation is handled independently.
    volume_ball=4*PI.hi*Q(164,100)**3/3
    area=volume_ball/(2*Q(9,100))
    volume_debit=2*d*area+8*PI.hi*d**3/3
    mx=Q(selected['unmarked_mx_lower'])-Q(155,100)*volume_debit
    mu=4*PI.hi*Q(2,1000)**2*Q(1,10**15)
    moment=mx*Q(selected['added_cap_horizontal_x_moment_lower'])-(32+Q(155,100)*volume_debit)*mu
    inertia=4*moment/(16+volume_debit)
    volume_slope=2*area+8*PI.hi*Q(1,10000)**2/3
    rigid=min(Q(1,10000),inertia/(9*volume_slope))
    rolling=setup and candidate['proof']['whole_all_time_gram_and_curvature']
    rigid_good=rolling and d<=Q(1,2000) and area<105 and rigid>0 and D+Q(2,10000)<3
    held=Q(selected['opposing_waist_lower'])-d
    return dict(rolling_radius=str(r),diameter=str(D),corrected_displacement=str(d),
        tube_area_bound=str(area),rigid_minimum=str(rigid) if rigid_good else None,
        corrected_x_moment=str(mx),held_frame_lower=str(held),hard_grip=selected['grip'],
        whole_domain_and_all_time_certificate=bool(rigid_good and held>3*D/10 and Q(selected['grip'])>D/5),
        curvature_and_length_for_complete_free_annulus=bool(rolling),
        reference_body_and_cap_source=receipt['original_input'],
        comparison_applies_to_corrected_marked_and_unmarked_closed_spheres=bool(rolling))


def solve(book,root,config,receipt,cert,old,st):
    cp=root/'checkpoint.json'
    def save():put(cp,st)
    def append(where,row):
        if row not in st[where]:st[where].append(row)
        save()
    def old_diagnostic(level):
        if level in st['inherited_diagnostic_completed']:return
        document=st['parent_diagnostics'].setdefault(str(level),{})
        try:
            nodes=field_nodes(book,None,None,config['old_levels'][level])
            table=coefficient_table(book,nodes,Q(1))
            audit(book,nodes,table,document,save,config['parent_box_quota'],config['depth'])
        except FAIL as e:document['unresolved_input_or_enclosure']=str(e)
        st['inherited_diagnostic_completed'].append(level);save()
    for n in range(st['level'],len(config['levels'])):
        c=config['levels'][n];fixed=st['frozen']
        if c.get('requires_frozen') and fixed is None:
            append('levels',dict(level=n,requires_prior_joint_qualification=True))
            st.update(level=n+1,active=None);save();continue
        labs=labels(*c['modes']) if fixed is None else list(map(tuple,fixed['labels']))
        if st['active']!=n:
            previous=dict(zip(map(tuple,st['labels']),st['q'],strict=True))
            q=np.array([previous.get(lab,0.) for lab in labs]) if fixed is None else np.asarray(fixed['q'])
            st.update(active=n,it=0,q=q.tolist(),labels=list(map(list,labs)),factor=st['factor'] if fixed is None else fixed['factor'])
            save()
        q=np.asarray(st['q'],float)
        grids=[Reader(book,labs,*c['work'],False),Reader(book,labs,*c['independent'],True)]
        ref=grids[0] if fixed is None else Reader(book,labs,*config['levels'][fixed['source_level']]['work'],False)
        phase=np.linspace(0.,np.pi,c['phase_count']).tolist();steps=c['phase_steps'];factor=st['factor']
        for it in range(st['it'],c['iterations']+1):
            # Complete the full true Jacobian and two independent seeds before any slower phase sweep.
            checked=True;maps=None
            if fixed is None and it<c['iterations']:
                maps=[model(r,q) for r in grids];tests=[]
                for r,m in zip(grids,maps,strict=True):
                    for seed in config['seeds']:tests.append(signed(r,q,m,seed,config['signed_scales']))
                checked=all(z['analytic']<config['direction_tol'] and min(a['error'] for a in z['signed'])<config['direction_tol'] for z in tests)
                append('operators',dict(level=n,it=it,readers=[r.key(q) for r in grids],spectra=[m['s'].tolist() for m in maps],
                                      signed_checks=tests,passed=checked,all_rows_and_columns_retained=True))
            if n<len(config['old_levels']):old_diagnostic(n)
            before=scores(grids,q,phase,steps,ref,factor,config['rk_tolerance'])
            st['current_observations']=before;save()
            if checked and qualified(before,config['target']):
                if fixed is None:
                    fixed=dict(source_level=n,source=ref.key(q),labels=list(map(list,labs)),
                          q=q.tolist(),factor=factor,proof={},metric='phase-zero induced complete g, including the two fixed caps',
                          verified_finite_levels=[],fixed_velocity='canonical tensor through these stored work values and the marked material registration')
                    st['frozen']=fixed;save()
                if n not in fixed['verified_finite_levels']:fixed['verified_finite_levels'].append(n)
                save()
                nodes=field_nodes(book,ref,q);table=coefficient_table(book,nodes,Q(factor))
                audit(book,nodes,table,fixed['proof'],save,config['frozen_box_quota'],config['depth'])
                fixed['whole_result']=continuous(book,fixed,cert);save();break
            if fixed is not None or maps is None or not checked:break
            accepted=False
            for kind in config['proposals']:
                try:d=proposal(grids,q,maps,kind,c['width'],c['port_width'])
                except FAIL as e:
                    append('trials',dict(level=n,it=it,kind=kind,error=str(e)));continue
                for step in config['steps']:
                    v=q+step*d
                    if np.any(abs(v[:3])>4):continue
                    for strength in [factor,*[z for z in config['velocity_factors'] if z!=factor]]:
                        after=scores(grids,v,phase,steps,grids[0],strength,config['rk_tolerance'])
                        ok=better(after,before)
                        row=dict(level=n,it=it,kind=kind,step=step,factor=strength,q=v.tolist(),scores=after,accepted=ok)
                        append('trials',row)
                        if ok:
                            q=v;factor=strength;st.update(q=q.tolist(),factor=factor,it=it+1)
                            if row not in st['accepted']:st['accepted'].append(row)
                            save();accepted=True;break
                    if accepted:break
                if accepted:break
            if n<len(config['old_levels']):old_diagnostic(n)
            if not accepted:break
        if n<len(config['old_levels']):old_diagnostic(n)
        append('levels',dict(level=n,mode='fixed material and fixed work velocity' if fixed else 'joint design',
            input=q.tolist(),current=st['current_observations'],factor=factor))
        st.update(level=n+1,active=None);save()
    st['complete']=True;save()


def main():
    p=argparse.ArgumentParser();p.add_argument('--config',required=True,type=Path)
    p.add_argument('--request-path',required=True,type=Path);a=p.parse_args()
    req=json.loads(a.request_path.read_bytes());config=json.loads(a.config.read_bytes())
    if sha(a.config.read_bytes())!=req['source_sha256'][str(a.config)]:raise ValueError('different R932 config')
    root=Path('r932-complete-state');original=root/'originals'
    receipt=json.loads((original/'r925-receipt.json').read_bytes())
    cert=json.loads((original/'r932-source-certificate-receipt.json').read_bytes())
    old=json.loads((original/'r925-final.json').read_bytes())['current']
    if receipt['pins']!=req['scope']['r925_complete'] or cert['pins']!=req['scope']['r932_source_certificate']:
        raise ValueError('missing two actual predecessor allocations')
    if receipt['original_q']!=old['q'] or any(old['q']) or old['frozen'] is not None or old['accepted']:
        raise ValueError('different actual completed R925 endpoint')
    ident=sha(raw([IDENT,config,req['source_sha256'],receipt['pins'],cert['pins']]))
    cp=root/'checkpoint.json'
    if not cp.exists():put(cp,dict(identity=ident,level=0,active=None,it=0,q=[],labels=[],factor=0.,
                  current_observations=None,levels=[],operators=[],trials=[],accepted=[],frozen=None,
                  parent_diagnostics={},inherited_diagnostic_completed=[],complete=False))
    st=json.loads(cp.read_bytes())
    if st['identity']!=ident:raise ValueError('different R932 checkpoint')
    book=MaterialBook(root,ident,config['seconds'],receipt);start=monotonic_ns();error=None
    try:solve(book,root,config,receipt,cert,old,st)
    except Pause:pass
    except Exception as e:error=type(e).__name__+': '+str(e)
    finally:
        book.close();st=json.loads(cp.read_bytes())
        out=dict(identity=ident,complete=st['complete'],error=error,exact_next=book.next,current=st,
                 parent=receipt['pins'],exact_certificate=cert['pins'],new_paid=book.new,saved_reads=book.old,
                 ancestor_reads=book.borrowed,exclusive_ns=book.ns,partial_ns=book.partial_ns,
                 io_ns=book.io,wall_ns=monotonic_ns()-start,
                 whole_continuous_verified=bool(st['frozen'] and st['frozen'].get('whole_result',{}).get('whole_domain_and_all_time_certificate') and all(n in st['frozen']['verified_finite_levels'] for n in range(st['frozen']['source_level'],len(config['levels']))) and st['complete']))
        put(root/'final.json',out)
        compact=dict(out);compact['current']={k:v for k,v in st.items() if k not in
                        ('operators','trials','accepted','parent_diagnostics','current_observations','levels','frozen')}
        compact['accepted_count']=len(st['accepted']);compact['prior_world_diagnostics']=list(st['parent_diagnostics'])
        compact['frozen']=None if st['frozen'] is None else {k:v for k,v in st['frozen'].items() if k!='proof'}
        print('R932_FULL '+raw(compact).decode(),flush=True)
    if error:raise RuntimeError(error)


if __name__=='__main__':main()
