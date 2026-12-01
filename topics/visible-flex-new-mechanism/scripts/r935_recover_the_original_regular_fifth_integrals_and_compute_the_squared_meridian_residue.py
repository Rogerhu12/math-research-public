"""Evaluate a new one-dimensional squared near-resonant contribution using the original regular fifth integrals."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
from time import monotonic_ns
from r935_signed_octic_fifth_work_over_the_true_ground_and_its_elliptic_cubic import Fifth,world
from r935_the_meridian_reciprocity_square_in_the_forced_thirteenth_fifth_work import coefficients,combine,intersect
from r935_normalized_ground_defect_and_parameter_derivatives_on_the_octic_rectangle import ser,signed,interval_mul


def run(cfg,location,archive,out):
    clock=monotonic_ns();excluded=0;cost={}
    doc=dict(identity=cfg['identity'],location=location,verified_stages=[],finite_qualification=False)
    def io(fn):
        nonlocal excluded
        start=monotonic_ns()
        try:return fn()
        finally:excluded+=monotonic_ns()-start
    def timed(name,fn):
        start=monotonic_ns();a=excluded
        try:return fn()
        finally:
            n,t=cost.get(name,(0,0))
            cost[name]=[n+1,t+monotonic_ns()-start-(excluded-a)]
    def save():
        fee=monotonic_ns()-clock-excluded
        doc.update(exclusive_science_ns=fee,costs={**cost,'other current scientific operations':
                   [1,fee-sum(v[1] for v in cost.values())]})
        def dump():
            tmp=out/'summary.tmp'
            tmp.write_text(json.dumps(doc,separators=(',',':'),allow_nan=False)+'\n');tmp.replace(out/'summary.json')
        io(dump)
    def say(*args):io(lambda:print(*args,flush=True))
    def emit(label,content):
        doc['verified_stages'].append(dict(action=label,**content));save()
        say('MERIDIAN_SQUARE_STAGE',location,label,content)
    io(lambda:out.mkdir(parents=True,exist_ok=True));save()
    try:
        p=cfg['parents'][location];old=io(lambda:json.loads(archive.read_text()))
        if (old['task']!=location or old['identity']!=p['identity'] or old['source']!=cfg['original_ground']
            or old['exclusive_science_ns']!=p['fee'] or old['parameter_rectangle']['frequency']!=13
            or old['profile_a']!=cfg['profile_a'] or old['sigma']!=cfg['sigma']):
            raise ValueError('old signed-node gauge, geometry, parameter, or closing cost differs')
        doc.update(source=p,original_ground=old['source'],common_odd_fee_not_added=old['common_operator_fee_not_added'],
                   original_fifth_fee_not_added=p['fee'],retained_old_status=old['status'])
        if 'b' not in old or 'd' not in old:
            doc['status']='the earlier real graph section was not available at this location';return
        B=tuple(map(Q,old['b']));D=tuple(map(Q,old['d']))
        oldnorm=old['inherited_inverse_records'];odd={(r['harmonic'],r['stage']):r for r in old['odd_inverse_records']}
        norms={(r['harmonic'],r['stage']):r for r in oldnorm}
        even_keys={(3,0),(2,4),(4,4),(6,4),(8,4)}
        odd_keys={(k,8) for k in (3,5,7,9,11,13)}
        radii=cfg['analysis']['radii']+cfg['analysis']['fifth_radii']
        if (set(norms)!=even_keys or set(odd)!=odd_keys or len(oldnorm)!=len(even_keys) or
            len(old['odd_inverse_records'])!=len(odd_keys) or odd[13,8]['border_T']!=0 or
            any(not row['proved'] or Q(row['radius'])!=Q(radii[i]) for (k,i),row in (norms|odd).items()) or
            not old['original_full_graph']['unique_normalized_ground_graph']):
            raise ValueError('missing unique true ground graph or original constant thirteenth border')
        # The same octic profile and same precisely saved normalized b/d section, including the full b uncertainty.
        data=dict(parameter_rectangle=old['parameter_rectangle'],profile_a=old['profile_a'],restored_inverse_records=oldnorm)
        f=timed('new polar algebra using the archived analytic norms',lambda:world(data,cfg))
        h=timed('same original octic b and d section for this returned job',lambda:Fifth(f,B,D,odd))
        doc.update(b=ser(B),d=ser(D),profile_a=old['profile_a'],sigma=old['sigma'],
                   reused_even_norms=[(r['harmonic'],r['stage'],r['radius']) for r in oldnorm],odd_border=odd[13,8])
        c=timed('new single 3-8-13 forcing, finite-gamma reciprocal integral and exact weighted moments',
                lambda:coefficients(h,emit))
        doc['unit_traceless_response']={k:ser(v) for k,v in c.items()}
        doc['inverse_residuals']={str(k):inv.err for k,inv in h.inv.items()};save()
        say('THIRTEENTH_SQUARED_POLE_COEFFICIENT',location,doc['unit_traceless_response'])
        qr=old.get('cubic',{}).get('positive_q')
        if not qr:
            doc['status']='new unit response returned; the earlier cubic root interval is unresolved';return
        # A subsequent old interval failure may have occurred after its independent regular contraction was saved.
        rows={Q(r['q']):r for r in old['fifth_nodes'] if 'details' in r}
        for r in old['field_progress']:
            if r.get('completed')=='regular fifth integral' and r.get('result'):
                q=Q(r['node'])
                if q not in rows:rows[q]=dict(q=r['node'],details=dict(regular_part=r['result']))
        combined=timed('recover original regular integrals and reduce both true angular works',
                       lambda:combine(list(rows.values()),c,tuple(map(Q,qr))))
        doc['combined']=combined
        if 'axes' in combined:
            actual={}
            g=tuple(map(Q,combined['gamma']))
            for name,iv in combined['axes'].items():
                a=tuple(map(Q,iv));prior=old.get('reflection_axes',{}).get(name)
                if prior:a=intersect(a,tuple(map(Q,prior['normalized_bounds'])))
                info=dict(normalized=ser(a),sign=signed(a))
                if signed(g):
                    y=interval_mul(a,(1/g[1],1/g[0]))
                    info.update(absolute_work=ser(y),absolute_sign=signed(y))
                actual[name]=info
            doc['reflection_axes']=actual
            if all(v['sign'] for v in actual.values()):
                divisor=1 if actual['positive']['sign']==actual['negative']['sign'] else 3
                lower=min(min(abs(Q(v['normalized'][0])),abs(Q(v['normalized'][1]))) for v in actual.values())/divisor
                doc['all_phase_normalized_work_lower']=str(lower)
            say('BOTH_SQUARE_RESIDUE_FIFTH_WORKS',location,actual,doc.get('all_phase_normalized_work_lower'))
        doc['status']=combined['status']
    except Exception as exc:
        doc.update(status='interrupted with partial integral rows retained',error=repr(exc));raise
    finally:
        save();say('OCTIC_SQUARE_RESIDUE_EXCLUSIVE_NS',location,doc['exclusive_science_ns'])


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('config','input','output'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--location',choices=['central','left','right'],required=True)
    a=ap.parse_args();run(json.loads(a.config.read_text()),a.location,a.input,a.output)
