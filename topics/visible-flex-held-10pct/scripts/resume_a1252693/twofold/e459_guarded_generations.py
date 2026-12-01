"""Advance a frozen metric by verified high-order nonlinear native, full shoulder, and constrained-height steps."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import numpy as np

from e459_high_feedback import HERE,TAIL,read,write,sha,bits,require,ring_paths,packet,gate
from shoulder_dirichlet import read_tail
from shoulder_rim import read_rim,measure


def invoke(script,args):
    cmd=[sys.executable,'-u',str(script),*map(str,args)]
    print('GUARDED_CHAIN_COMMAND',cmd,flush=True)
    return subprocess.run(cmd).returncode


def actual_pair(home):
    handoff=read(home/'handoff.json');sel=handoff['selected']
    ring=home/sel['ring'];shoulder=home/sel['packet'];row,field,geom=ring_paths(ring);sm=packet(shoulder)
    require(sha(field)==sel['field_sha256']==sm['angular_source_field'] and sha(geom)==sel['geometry_sha256']
            and sha(ring/'history.json')==sel['history_sha256'] and sm['raw_sha256']==sel['raw_sha256']
            and sm['quintic_sha256']==sel['physical_sha256'] and sm['modes']==row['modes']==handoff['order']
            and row['metric']==sm['annular_metric']==handoff['metric']
            and row['target_height_hex']==sel['target_height_hex']==list(map(float.hex,map(float,sm['imposed_height']))),
            'Incorrect actual shoulder/ring pair')
    jp=shoulder.parent/'angular-joint.json'
    require(sel['joint_sha256']==sha(jp) and read(jp)['raw']==sm['raw_sha256'] and read(jp)['field']==sha(field),
            'Missing independent physical seam readback')
    return handoff,sel,ring,shoulder,row,field,geom,sm


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('generation','native','source','port','prefix','original-field','reference-binding','chord','factory','template','out','scratch'):
        p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--generations',type=int,default=4)
    p.add_argument('--tolerance',type=float,default=2e-9)
    p.add_argument('--initial-trust',type=float,default=.5)
    p.add_argument('--max-trust',type=float,default=1.)
    p.add_argument('--workers',type=int,default=3)
    p.add_argument('--span',type=int,default=12)
    args=p.parse_args()
    for key in vars(args):
        if isinstance(getattr(args,key),Path):setattr(args,key,getattr(args,key).resolve())
    require(1<=args.generations<=12 and 0<args.initial_trust<=args.max_trust<=1 and 0<args.tolerance<=5e-8,'Bad continuation configuration')
    out=args.out;scratch=args.scratch;out.mkdir(parents=True,exist_ok=True);scratch.mkdir(parents=True,exist_ok=True)
    pair=args.generation;native=args.native
    signature=dict(pair=sha(pair/'handoff.json'),native_binding=sha(native/'binding.json'),native_status=sha(native/'status.json'),
                   tolerance=args.tolerance,initial_trust=args.initial_trust,max_trust=args.max_trust,
                   port=sha(args.port),graph=sha(args.port.with_name('graph.json.gz')),prefix=sha(args.prefix),
                   original_germ=sha(args.original_field),reference_binding=sha(args.reference_binding),
                   scientific_source={p.name:sha(p) for p in [Path(__file__),HERE/'e459_next_angular_native.py',HERE/'e459_guarded_return.py',
                           HERE/'e459_guarded_trace.py',HERE/'annulus_offset_resume.py',HERE/'shoulder_dn_jac.py',HERE/'e459_high_feedback.py',TAIL/'q151_affine_deep_warm.py']})
    request=out/'request.json'
    if request.exists():require(read(request)==signature,'Different scientific input or rules for this stored chain')
    else:write(request,signature)
    ledger={'request':sha(request),'rungs':[],'status':'running'}
    def save(status,**extra):
        ledger.update(status=status,**extra);write(out/'progress.json',ledger)
    trust=args.initial_trust
    frozen=None
    for n in range(args.generations):
        rec={};ledger['rungs'].append(rec)
        run=out/('rung-%02d'%n);run.mkdir(exist_ok=True);work=scratch/('rung-%02d'%n);work.mkdir(exist_ok=True)
        h,sel,ring,shoulder,row,field,geom,sm=actual_pair(pair)
        now=(row['modes'],row['metric'],sha(geom),sm['peak'],tuple(sm['turn_caps']),sm['meridian_length'])
        if frozen is None:frozen=now
        require(now==frozen and now[0]==40,'Changed fixed whole physical metric or angular order during continuation')
        nr=read(native/'status.json')
        require(nr['root_verified'] and nr['modes']==row['modes'] and nr['annulus']==sha(field) and nr['physical_metric']==row['metric']
                and nr['original_output']==sha(native/'original-wire/final.output') and nr['saved_root']==sha(native/'verified/verified-state.npz')
                and nr['actual_native_boundary']==sha(native/'jets/boundary.npz'),'Different genuine current original F/J or cut')
        ga=gate(ring,native,args.port);rf=run/'reentry.json'
        if rf.exists():require(read(rf)==ga,'Changed existing original-row re-entry')
        else:write(rf,ga)
        rec.update(index=n,field=sha(field),shoulder=sm['raw_sha256'],physical=sm['quintic_sha256'],native_state=nr['saved_root'],
                   native_FJ=nr['original_output'],cut=nr['actual_native_boundary'],reentry=sha(rf),original_rows=ga['original_annular_rows'],
                   domain=ga['min_domain'],reentry_passed=ga['passed'],G=sm['axis_support_gap'],actual_node_sample_K=row['sampled_local_principal'],
                   actual_node_sample_S=row['minS'],trust=trust)
        save('original current-stage re-entry evaluated')
        if not ga['passed']:
            kind='same-H-repair';next_pair=run/kind
            if not (next_pair/'handoff.json').is_file():
                code=invoke(HERE/'e459_high_feedback.py',['--source',args.source,'--ring',ring,'--seed',shoulder,'--native',native,'--port',args.port,
                    '--out',next_pair,'--scratch',work/'repair','--fractions','.25','--shoulder-tol','2e-8','--finite-tol',args.tolerance])
                if code:
                    save('same-H original-row repair interrupted',returncode=code);return
            fixed=read(next_pair/'handoff.json')
            require(fixed['reentry']==ga,'Repair did not use the same failed genuine original-row input')
            if 'selected' in fixed:
                require(fixed['status'].startswith('same-height corrected field') and
                        fixed['selected']['target_height_hex']==row['target_height_hex'],'Repair changed the fixed physical H')
        else:
            kind='guarded';next_pair=run/kind
            if not nr['new_outer_dn_verified']:
                # A valid original annulus can have a missing expensive exterior solve from a wall clock interruption.
                # Its portable true root and all native tangents stay intact.
                fresh=run/'reentry-outer';op=fresh/'outer-dn.json'
                if not op.is_file():
                    code=invoke(TAIL/'q151_outer_implicit_dn.py',['--field',field,'--history',ring/'history.json','--geometry',geom,
                            '--boundary',native/'jets/boundary.npz','--affine-native-binding',native/'binding.json',
                            '--angles',row['angles'],'--node-nullspace','--dn-batch',8,'--out',fresh])
                    if code:
                        save('original re-entry passed but the all-height derivative returned no verified exterior',returncode=code);return
                extra=read(op)
                require(extra['verified_nonlinear_deep'] and extra['packet']==sha(fresh/'outer-dn.npz')
                        and extra['source_field']==sha(field) and extra['endpoint_source']==nr['actual_native_boundary']
                        and extra['affine_native_binding']==sha(native/'binding.json') and extra['relative_backward_error']<1e-11,
                        'Unbound recovered full exterior')
                nr=dict(nr,new_outer_dn_verified=True,outer_packet=extra['packet'],outer_row_residual=extra['root_original_determinant_max'],
                        outer_backward=extra['relative_backward_error'])
                write(run/'augmented-native-status.json',nr)
                view=work/'native-with-recovered-outer';view.mkdir(exist_ok=True)
                for fn in native.iterdir():
                    if fn.name not in ('outer','status.json') and not (view/fn.name).exists():(view/fn.name).symlink_to(fn.resolve(),target_is_directory=fn.is_dir())
                if not (view/'outer').exists():(view/'outer').symlink_to(fresh.resolve(),target_is_directory=True)
                if not (view/'status.json').exists():(view/'status.json').symlink_to((run/'augmented-native-status.json').resolve())
                native=view
            exterior=native/'outer/outer-dn.npz';tail=read_tail(exterior);qr=read(exterior.with_suffix('.json'))
            require(sha(exterior)==nr['outer_packet']==qr['packet'] and tail['verified_deep'] and qr['source_field']==sha(field)
                    and qr['endpoint_source']==nr['actual_native_boundary'] and bits(tail['physical_H'])==bits(sm['imposed_height'])
                    and qr['J_shape']==[3*row['modes']+2,row['modes']] and qr['relative_backward_error']<1e-11,'Different current true exterior')
            raw=run/'current-physical.json'
            if not raw.exists():
                _,rim=read_rim(args.source,shoulder,tail,4096);measured=measure(tail,rim)
                ds=np.asarray(sm['physical_slope'])-tail['slope'];d2=np.asarray(sm['physical_second'])-tail['second']
                measured.update(nonconstant_slope_max=float(np.max(abs(ds[1:]))),full_fourier_slope=ds.tolist(),full_fourier_second=d2.tolist(),
                                G=sm['axis_support_gap'],physical=sm['quintic_sha256'],field=sha(field),true_outer=sha(exterior),
                                inner_native=nr['saved_root'],true_cut=nr['actual_native_boundary'])
                write(raw,measured)
            measured=read(raw);score=measured['nonconstant_slope_max']
            require(measured['true_outer']==sha(exterior) and measured['physical']==sm['quintic_sha256'] and measured['field']==sha(field),
                    'Changed same-H actual physical readback')
            rec.update(physical_readback=sha(raw),nonconstant_slope_max=score,full_slope=measured['slope_gap'],second=measured['second_gap'])
            save('actual fresh two-sided rim on the fixed metric')
            if score<=args.tolerance:
                save('finite nonconstant residual met tolerance; full mean/seam and angular refinement are separate');return
            candidates=sorted(run.glob('shoulder-jac-*/shoulder-dn.json'))
            if candidates:
                j=candidates[-1];Jp=j.with_suffix('.npz')
            else:
                jf=run/('shoulder-jac-%02d'%len(list(run.glob('shoulder-jac-*'))))
                code=invoke(HERE/'shoulder_dn_jac.py',['--source',args.source,'--packet',shoulder,'--tail',exterior,
                         '--out',jf,'--workspace',work/'shoulder-tangent','--stream-boundary'])
                if code:
                    save('current all-height shoulder differentiation interrupted',returncode=code);return
                Jp=jf/'shoulder-dn.npz';j=Jp.with_suffix('.json')
            js=read(j)
            require(js['packet']==sha(Jp) and js['state']==sm['raw_sha256'] and js['physical']==sm['quintic_sha256'] and js['tail']==sha(exterior)
                    and js['columns']==row['modes'] and js['tangent_backward']<2e-12 and js['verified_nonlinear_deep'],'Different actual shoulder derivative')
            rec.update(shoulder_J=sha(Jp),all_original_rows=js['rows'],tangent_backward=js['tangent_backward']);save('all physical shoulder columns returned')
            if not (next_pair/'handoff.json').is_file():
                code=invoke(HERE/'e459_guarded_return.py',['--source',args.source,'--ring',ring,'--native',native,'--seed',shoulder,
                         '--one-sided',Jp,'--port',args.port,'--out',next_pair,'--scratch',work/'real-step','--trust',trust])
                if code:
                    save('constrained actual nonlinear trial interrupted',returncode=code);return
        hh=read(next_pair/'handoff.json')
        rec.update(step_kind=kind,actual_handoff=sha(next_pair/'handoff.json'),step_status=hh['status'])
        if 'selected' not in hh:
            save('No new physical pair accepted at this center',terminal_status=hh['status']);return
        new,accepted,nring,nsh,nrrow,nfield,ngeo,nsm=actual_pair(next_pair)
        require(nrrow['source_field_sha256']==sha(field) and nrrow['anchor_field_sha256']==sha(field)
                and nrrow['native_boundary_sha256']==nr['actual_native_boundary'] and nsm['peak']==sm['peak']
                and nsm['turn_caps']==sm['turn_caps'] and nsm['meridian_length']==sm['meridian_length'] and sha(ngeo)==sha(geom),
                'Accepted pair is not descended from this original same-metric native')
        rec.update(next_field=sha(nfield),next_shoulder=nsm['raw_sha256'],next_physical=nsm['quintic_sha256'],
                   next_G=nsm['axis_support_gap'],next_nonconstant=accepted['nonconstant_slope_max'],next_joint=accepted['joint_sha256'])
        if kind=='guarded':
            design=read(next_pair/'guard/guarded-direction.json')
            require(hh['trial']['strict_decrease'] and accepted['nonconstant_slope_max']<score and design['scaled_relative_transverse_component']>.025,
                    'A nondecreasing or repeated direction is not a new guarded rung')
            predicted=1-design['predicted_ratio'];observed=1-accepted['nonconstant_slope_max']/score
            rec.update(predicted_minimax_reduction=predicted,actual_nonconstant_reduction=observed)
            # Expand the bounded componentwise search after measured progress. Every new plan is reoptimized at a fresh genuine center.
            if observed>=.75*predicted:trust=min(args.max_trust,1.5*trust)
        save('actual selected physical pair requires binding at its corresponding U')
        nn=run/'next-native';src=HERE/'e459_next_angular_native.py'
        call=['--generation',next_pair,'--anchor-ring',ring,'--prior-native',native,'--original-field',args.original_field,
              '--reference-binding',args.reference_binding,'--port',args.port,'--prefix',args.prefix,'--chord',args.chord,'--factory',args.factory,
              '--template',args.template,'--out',nn,'--scratch',work/'native','--warm-script',TAIL/'q151_affine_deep_warm.py',
              '--expected-prior-output',nr['original_output'],'--workers',args.workers,'--span',args.span]
        if not (nn/'status.json').is_file() or not read(nn/'status.json').get('root_verified'):
            code=invoke(src,call)
            if code:
                save('new original nonlinear native is incomplete; resume its bound stages',returncode=code);return
        next_status=read(nn/'status.json')
        require(next_status['root_verified'] and next_status['annulus']==sha(nfield) and next_status['physical_metric']==row['metric']
                and next_status['original_output']==sha(nn/'original-wire/final.output'),'Different newly verified kernel')
        rec.update(next_native_state=next_status['saved_root'],next_native_FJ=next_status['original_output'],
                   next_cut=next_status['actual_native_boundary'],next_outer=next_status.get('outer_packet'))
        save('new original node state and all native tangent directions authenticated')
        pair,native=next_pair,nn
        if work.is_dir():shutil.rmtree(work)
    save('bounded generation count reached with all available actual stages',last_pair=str(pair.relative_to(out)),
         last_native=str(native.relative_to(out)))
    print('ACTUAL_GUARDED_CHAIN',json.dumps(ledger),flush=True)


if __name__=='__main__':main()
