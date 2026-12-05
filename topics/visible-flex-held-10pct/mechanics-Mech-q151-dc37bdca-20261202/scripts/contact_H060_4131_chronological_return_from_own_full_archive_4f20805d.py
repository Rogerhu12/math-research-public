"""Continue the 4131-coordinate H060 history from its complete uploaded numerical archive."""
import inspect
import json
from pathlib import Path
from unittest.mock import patch

import contact_H060_4131_first_return_with_retained_cross_adjoint_4f20805d as retained
import contact_H060_4131_source_index_from_its_actual_archive_4f20805d as source
import contact_H060_measured_chronological_chord_4f20805d as chronological

HERE=Path(__file__).resolve()
SOURCE='f0f967a3db418324ac89872cc7213355817376e24c70f340008c66ad679985ee'
BASE='190113d581a6e5cf340b4560d7964b937ad2e9161342708ac0a50e853da01cbd'
CHORD='a4e3f197f402a10e1dc5d0282658c397854f2d00f43358cd23fef0392ddc9b19'
READER='593e9ea1b2ff8c34362da277bddc71b0ee4568c3bea64606b1f2553171000491'
check,digest=retained.check,retained.digest


def single(text,old,new):
    check(text.count(old)==1,'Different original numerical interface: '+old)
    return text.replace(old,new)


def archive_input(body):
    # All source checks outside the old publisher-manifest read stay in the original solver.
    # This source has a verified whole ZIP. Its compact index is expressly derived from that ZIP.
    begin="        rr=json.loads((BASE/req['receipt_path']).read_bytes())"
    end='        recover(a.out,a.grid_dir,req[\'artifact_id\'],req[\'zip_sha256\'],req[\'pointer_sha256\'])'
    check(body.count(begin)==body.count(end)==1,'Different original archive recovery')
    n,m=body.index(begin),body.index(end)
    check(n<m and 'Different signed partial history' in body[n:m],'Unexpected original receipt logic')
    body=body[:n]+'        rr=read_verified_source(a,req)\n'+body[m:]
    return single(body,"dict(parent=req['receipt_sha256'],parent_pointer=req['pointer_sha256']",
                  "dict(parent_archive_sha256=req['zip_sha256'],parent_pointer=req['pointer_sha256']")


def main():
    check(digest(retained.__file__)==BASE and digest(source.__file__)==SOURCE and
          digest(chronological.__file__)==CHORD and digest(source.archive.__file__)==READER,
          'Different measured archive, Cartesian tangent, or chronological search')
    received={}
    def read_verified_source(a,req):
        check(req['entry_name']==HERE.name and req['successor_implementations'][HERE.name]==digest(HERE),
              'Different complete-archive continuation')
        outputs=source.from_archive(a,req)
        received.update(req)
        return outputs

    previous=chronological.advance
    def advance(control,predictor,fine,prior,native,theta_deg,index,flags,known,save,guard,
                restored=None,finish=None,*,stability_events,gradient_trials=8):
        pending=received.get('pending_chronological_candidate')
        edge=received.get('matrix_source')
        material=received.get('pending_material')
        # At later controls or without an eligible, complete same-control matrix the original order applies.
        if (pending and edge and material and index==pending['index']==received['last_completed_index']+1
                and restored and 'source_predecessor' in restored):
            x,d,state=restored['source_predecessor']
            history=save.__self__
            check(state==pending and not state['completed'] and control.W.shape==(4131,4125) and
                  history.model==received['physical_model'] and fine.name==state['rule']=='g5t512' and
                  control.operator_identity==state['operator_identity']==edge['operator'] and
                  retained.producer.raw(x)==edge['held_candidate_x']==state['x_sha256'] and
                  retained.producer.raw(d)==state['d_sha256'] and not d.any() and
                  retained.producer.raw(prior[0])==state['seed_x']==received['actual_parent']['x_sha256'] and
                  retained.producer.raw(prior[1])==state['seed_d'],
                  'Different advanced coefficient state, same-control tangent or actual predecessor')
            bank=history.out/'previous_material_H'
            ptr,selected=bank/'last_shell_H.json',bank/'selected_endpoint.json'
            if ptr.is_file() and selected.is_file():
                hashes=received['optional_material_search']
                check(digest(ptr)==hashes['pointer_sha256'] and digest(selected)==hashes['endpoint_sha256'],
                      'Different original loaded search matrix')
                member=history.doc['same_field_material'][fine.name][state['x_sha256']]
                check(material['member']=='path_objects/'+member,'Different current G5 field member')
                before=fine.traversals
                _,g,_=fine(x)
                _,full,obs=control.read(fine,x,d)
                check(fine.traversals==before and retained.producer.raw(g)==material['raw_gradient'] and
                      obs['x_sha256']==state['x_sha256'] and obs['d_sha256']==state['d_sha256']
                      and obs['operator_identity']==control.operator_identity and len(full)==4125,
                      'Different current material gradient or projected force')
                retained.producer.save(history.out/'advanced_actual_material_search_order.json',
                    dict(index=index,theta_deg=theta_deg,x=state['x_sha256'],d=state['d_sha256'],
                         material_linearization=edge['linearization_x'],matrix_raw=edge['complete_matrix_sha256'],
                         current_material_g=material['raw_gradient'],projected_inf=obs['projected_inf'],
                         extra_shell_traversals=fine.traversals-before,original_gradient_predictor_limit=gradient_trials,
                         predictor_trials_before_original_matrix=0))
                gradient_trials=0
        return previous(control,predictor,fine,prior,native,theta_deg,index,flags,known,save,guard,
                        restored,finish,stability_events=stability_events,gradient_trials=gradient_trials)

    def counted_install(stack,out,sh,W,A,model):
        retained.install(stack,out,sh,W,A,model)
        import contact_639_measured_material_search_call_times_4f20805d as timing
        check(digest(timing.__file__)=='e7ad76c7eaf861ab6eb4c26ef91fa7b7bea15e036660dfa7d68cc0a553c44be5',
              'Different actual material call timing')
        code=inspect.getsource(timing.install)
        for before,after in (
            ('from contact_639_chronological_chord_and_halfturn_4f20805d import ChronologicalSearch',
             'import contact_H060_measured_chronological_chord_4f20805d as actual_path'),
            ('LoadedControl.read,ChronologicalSearch.advance','LoadedControl.read,actual_path.advance'),
            ('def timed_advance(search,control,','def timed_advance(control,'),
            ('return advance(search,control,','return advance(control,'),
            ("patch.object(ChronologicalSearch,'advance'","patch.object(actual_path,'advance'")):
            code=single(code,before,after)
        scope=dict(timing.install.__globals__)
        exec(compile(code,str(HERE)+'::measure_4131_actual_calls','exec'),scope)
        scope['install'](stack,out)

    body=inspect.getsource(retained.main)
    init='        env=dict(producer.run.__globals__,'
    body=single(body,init,"        body=archive_input(body)\n"+init+"read_verified_source=read_verified_source,")
    env=dict(retained.main.__globals__,HERE=HERE,install=counted_install,archive_input=archive_input,read_verified_source=read_verified_source)
    exec(compile(body,str(HERE)+'::original_4131_physical_solver','exec'),env)
    with patch.object(chronological,'advance',advance):
        return env['main']()


if __name__=='__main__':
    main()
