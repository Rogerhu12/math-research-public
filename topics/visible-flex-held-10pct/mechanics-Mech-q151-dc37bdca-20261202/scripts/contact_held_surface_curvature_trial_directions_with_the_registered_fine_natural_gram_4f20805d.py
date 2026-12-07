"""Resume a saved held-field search and use its fine natural Gram only for new shell proposals."""
import argparse
from copy import copy
from hashlib import sha256
import importlib
import inspect
import json
from pathlib import Path
import traceback
from unittest.mock import patch

BASE = Path(__file__).resolve().parents[1]


def check(value, message):
    if not value:
        raise ValueError(message)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def signed(pair):
    path = BASE / pair[0]
    check(digest(path) == pair[1], 'Different registered input ' + pair[0])
    return json.loads(path.read_bytes())


def replace_once(text, old, new):
    check(text.count(old) == 1, 'Different registered material search at ' + old)
    return text.replace(old, new)


MARKER='held_curvature_fine_gram_source_origin.json'


def origin(plan):
    settings={k:v for k,v in plan.items() if k not in ('continued_archive','continued_receipt','continued_restore')}
    checksum=sha256(json.dumps(settings,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
    return dict(worker=digest(__file__),base_request=checksum,original_entry=plan['original_entry'],
                original_plan=plan['original_plan'],base_archive=plan['archive'],base_field=plan['actual_field'],
                base_restore=plan['actual_restore'],frame=plan['frame'],operator=plan['operator'])


class Continuation:
    def __init__(self, a, p):
        self.a, self.p = a, p
        self.archive = p['archive']
        check(self.archive and p['actual_field'] and p['actual_restore'], 'Bind the actual completed physical archive and field first')
        r = signed(p['actual_field'])
        reg = signed(p['actual_restore'])
        self.marker=origin(p)
        self.later=p.get('continued_archive')
        self.field_ref,self.restore_ref=p['actual_field'],p['actual_restore']
        job = signed(p['original_job'])
        arc = self.archive
        self.h8 = p['primary'] == 'g5t512_rect8'
        check((self.h8 or p['primary'] == 'g5t4096') and
              [arc['run_id'], arc['job_id'], arc['source_commit']] == p['expected_execution'] and
              job['script'] == Path(p['original_entry'][0]).name and
              job['args'][:4] == ['--plan', '{task}/'+p['original_plan'][0], '--plan-sha256', p['original_plan'][1]] and
              arc['archive_name'] == 'q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and
              reg['archive'] == r['archive'] == arc and reg['entry'] == p['original_entry'][1] and
              reg['plan'] == p['original_plan'][1], 'Different restored physical execution')
        base_ref = r['restore_registration' if self.h8 else 'restore_receipt']
        check(base_ref and base_ref['sha256']==self.restore_ref[1] and
              Path(self.restore_ref[0]).name==base_ref['file'], 'Different starting archive recovery registration')
        if self.later:
            self.field_ref,self.restore_ref=p['continued_receipt'],p['continued_restore']
            before=r
            r,reg = signed(self.field_ref),signed(self.restore_ref)
            producer=r['fine_gram_producer']
            body=signed(producer['physical_request'])
            ownjob=signed(producer['physical_job'])
            check(r['fine_gram_origin']==self.marker==origin(body) and
                  producer['execution']==[self.later[k] for k in ('run_id','job_id','source_commit')] and
                  ownjob['script']==Path(__file__).name and ownjob['args'][:4]==['--request',
                  '{task}/'+producer['physical_request'][0],'--request-sha256',producer['physical_request'][1]] and
                  self.later['archive_name']=='q151-extension-'+str(self.later['run_id'])+'-1-'+ownjob['name'] and
                  r['archive']==reg['archive']==self.later and reg['entry']==p['original_entry'][1] and
                  reg['plan']==p['original_plan'][1] and producer['original_source_members_verified'] is True and r.get('restorable') is True and
                  r['accepted_updates'][:len(before['accepted_updates'])]==before['accepted_updates'],
                  'Different subsequent archive, producer, source or accepted history')
            self.archive=self.later
        else:
            check(not p.get('continued_receipt') and not p.get('continued_restore'),'Missing continued archive')
        self.receipt,self.reg=r,reg
        receipt_ref = r['restore_registration' if self.h8 else 'restore_receipt']
        check(receipt_ref and receipt_ref['sha256'] == self.restore_ref[1] and
              Path(self.restore_ref[0]).name == receipt_ref['file'] and
              signed(p['original_plan'])['endpoint'] == reg['endpoint'], 'Different recovery registration')
        old = signed(p['registered_frame_and_work'])
        self.tag = p['uniform_rule']
        self.work = Path('new_material_work')/self.tag
        self.frame = Path('new_natural_frame')
        expected = {k:v for k,v in old['members'].items()
                    if Path(k).parent == self.work or self.work in Path(k).parents or self.frame in Path(k).parents}
        check(len(expected) == 9 and all(reg['members'].get(k) == v for k,v in expected.items()),
              'Missing original material work or signed natural frame; do not rebuild the basis')
        self.history = r['accepted_updates']
        self.i = len(self.history)
        self.point = r['current_point']
        self.response = r['current_sources'][p['primary']]
        obs = self.response['actual']
        check([obs['x_sha256'],obs['d_sha256']] == list(self.point) and obs['operator_identity'] == p['operator']
              and (not self.history or [self.history[-1]['x'],self.history[-1]['d']] == list(self.point))
              and [step['i'] for step in self.history] == list(range(self.i)), 'Different most recent accepted field')
        if self.h8:
            check(r['frame'] == p['frame'] and r['operator'] == p['operator'] and
                  old['embedded_rectangles'] == reg['embedded_rectangles'], 'Different frozen positive material field')
            self.force_sha = self.response['force_members'][1][-1]
            self.active = r['active_direction']
            ptr = (r['accepted_state'] or {}).get('source')
        else:
            check(r['entry'] == reg['entry'] and r['plan'] == reg['plan'] and r['endpoint'] == reg['endpoint'],
                  'Different six-column continuation')
            self.force_sha = self.response['projected'][-1]
            self.active = next((d for d in r['directions'] if d['i'] == self.i),None)
            ptr = (r['accepted_member'] or {}).get('member')
        def included(ref):
            check(reg['members'].get(ref[0]) == dict(bytes=ref[1],sha256=ref[2]), 'Missing original checkpoint '+ref[0])
        check(bool(ptr) == bool(self.history), 'Missing committed material secants')
        if ptr:
            included(ptr)
        key = 'source' if self.h8 else 'member'
        self.prior_material = set()
        self.invalid_original = set()
        if self.active:
            check(self.active['i'] == self.i and self.active['parent'] == list(self.point) and
                  self.active['g' if self.h8 else 'gradient'] == self.force_sha, 'Different active direction')
            included(self.active[key])
            for trial in self.active['trials']:
                included(trial[key])
            pending_points = {tuple(t['point']) for t in self.active['trials']}
            for row in r['current_material_cursors']:
                at = tuple(row['point']) if self.h8 else (row['x'],row['d'])
                if at not in pending_points:
                    continue
                rule = row['rule']
                if rule == self.tag:
                    self.prior_material.add(at)
                if self.h8:
                    for name in ('uniform','rectangles'):
                        if name in row:
                            included(row[name]['source'])
                else:
                    included(row['member'])
        self.repeat = None
        self.recovered_fine_direction=False
        self.model = None

    def model_matrix(self, ctrl, native_projected):
        import numpy as np
        from contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d import raw
        reg, p = self.reg, self.p
        W, A, H0 = ctrl.W, ctrl.A, ctrl.shell._reference
        n, k, add = p['shape']
        frame = dict(W=raw(W),A=raw(A),H0=raw(H0))
        check(frame == p['frame'] and ctrl.operator_identity == p['operator'] and W.shape == (n,k)
              and ctrl.stiffness == 1. and not np.any(W[-add:,:-add]) and not np.any(W[:-add,-add:]),
              'Different signed displacement map or original natural Hessian')
        def registered_array(folder, key):
            name = (folder/'identity.json').as_posix()
            check(digest(self.a.out/name) == reg['members'][name]['sha256'], 'Different registered array owner')
            doc = json.loads((self.a.out/name).read_bytes())
            ref = doc['arrays'][key]
            path = (folder/ref['path']).as_posix()
            check(digest(self.a.out/path) == ref['npz_sha256'] == reg['members'][path]['sha256'], 'Different '+path)
            with np.load(self.a.out/path,allow_pickle=False) as saved:
                arr = saved['values'].copy()
            check(raw(arr) == ref['raw_sha256'] and list(arr.shape) == ref['shape'] and arr.shape == (add,add),
                  'Different numerical '+key)
            return arr,dict(path=path,npz=ref['npz_sha256'],raw=ref['raw_sha256'],owner=reg['members'][name]['sha256'])
        gram, grecord = registered_array(self.work,'gram')
        local, lrecord = registered_array(self.frame,'local')
        check(np.array_equal(local,W[-add:,-add:]), 'Different signed new shell coordinates')
        H = np.zeros_like(native_projected)
        H[:-add,:-add] = native_projected[:-add,:-add]
        H[-add:,-add:] = local.T @ gram @ local
        self.model = dict(physical_frame=frame,operator=p['operator'],original_projected_H0=raw(native_projected),
                          shell_direction_model=raw((H+H.T)/2),retained_shell_block=raw(H[:-add,:-add]),
                          fine_new_block=raw(H[-add:,-add:]),gram=grecord,local=lrecord,
                          original_plan=reg['plan'],starting_field=self.point,
                          source_archive=reg['archive']['archive_id'],fixed_spring_stiffness=ctrl.stiffness,
                          primary_rule=p['primary'],shell_only_secants=True)
        self.write(self.a.out/'fine_natural_gram_direction_model.json',self.model)
        return H

    def write(self, path, data):
        path.parent.mkdir(parents=True,exist_ok=True)
        tmp = path.with_suffix('.tmp')
        tmp.write_text(json.dumps(data,separators=(',',':'),allow_nan=False)+'\n')
        tmp.replace(path)

    def verify_current(self, x, d, v, updates):
        from contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d import raw
        check([raw(x),raw(d)] == list(self.point) and updates == self.history and raw(v[1]) == self.force_sha and
              v[2] == self.response['actual'], 'Different restored true primary field, force or accepted history')
        direction = self.a.out/'surface_search'/str(self.i)/'direction.npz'
        check(direction.exists() == bool(self.active), 'Different current material search')
        if self.active:
            import numpy as np
            with np.load(direction,allow_pickle=False) as data:
                model=json.loads(data['metadata'].item()).get('proposal_model')
            self.recovered_fine_direction=model is not None
            if model is not None:
                check(self.later and model['shell_initial']==self.model['shell_direction_model'] and
                      model['frame']==self.p['frame'] and model['i']==self.i,'Different restored fine proposal model')

    def iterations(self, start, stop):
        check(start == self.i, 'Different accepted iteration count')
        for it in range(start,stop):
            yield it
            if it == self.repeat:
                yield it

    def archived_alpha(self, i, j, alpha, delta):
        # All earlier trials stay in their original order. Reuse the recorded floating-point
        # alpha of a partially integrated trial instead of recomputing it from distant points.
        if i == self.i and self.active and self.repeat is None and j < len(self.active['trials']):
            from contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d import raw
            check(raw(delta) == self.active['delta'], 'Different original direction before the saved trial')
            return self.active['trials'][j]['alpha']
        return alpha

    def material_invalid(self,it,alpha,x,d,exc):
        # This is the original evaluator's existing, caught rejection at the actual saved point.
        if it==self.i and self.active and self.repeat is None:
            from contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d import raw
            self.invalid_original.add((raw(x),raw(d)))

    def original_work_complete(self, it):
        if it != self.i or not self.active or self.repeat is not None:
            return
        for x,d in self.prior_material-self.invalid_original:
            folder = self.a.out/('material_fields' if self.h8 else 'fields')/(x+'_'+d)
            file = folder/(self.tag+'_measured.json') if self.h8 else folder/self.tag/'observed.json'
            check(file.is_file(),'Original candidate still has unfinished material work at '+x)
            data = json.loads(file.read_bytes())
            obs = data['orders']['8']['actual'] if self.h8 else data['actual']
            check((obs['x_sha256'],obs['d_sha256'],obs['operator_identity'],obs['source_rule']) ==
                  (x,d,self.p['operator'],self.p['primary']), 'Different completed original candidate')

    def exhausted(self, it):
        # Called only by the original "if not accepted" after lengths() has returned.
        if it != self.i or not self.active or self.recovered_fine_direction or self.repeat is not None:
            return False
        self.original_work_complete(it)
        source = self.a.out/'surface_search'/str(it)
        dest = source.parent/('exhausted_original_'+str(it)+'_'+self.active['delta'])
        check(not dest.exists(), 'Original exhausted direction already preserved')
        self.write(source/'original_search_exhausted.json',dict(i=it,parent=self.point,direction=self.active['delta'],
                        source_archive=self.reg['archive']['archive_id'],scope='Original search ended without acceptance'))
        # New and exhausted directions use the same accepted iteration number. Keep the original
        # decisions with their direction so that the active trial log retains a single owner.
        log=self.a.out/'surface_source_trials.jsonl'
        if log.is_file():
            log.rename(source/'original_surface_source_trials.jsonl')
        source.rename(dest)
        self.repeat = it
        return True

    def direction_meta(self, i, total_model):
        from contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d import raw
        return dict(i=i,shell_initial=self.model['shell_direction_model'],loaded_model=raw(total_model),
                    preconditioner='retained shell plus registered fine natural Gram',frame=self.p['frame'])

    def transform(self, body):
        edits = [
            ("'Invalid material shell evaluation','Invalid original material rectangle'):raise\n                    continue",
             "'Invalid material shell evaluation','Invalid original material rectangle'):raise\n                    gram_model.material_invalid(it,alpha,nx,nd,exc)\n                    continue"),
            ('baseHs=ctrl.W.T@ctrl.shell._reference@ctrl.W',
             'baseHs=gram_model.model_matrix(ctrl,ctrl.W.T@ctrl.shell._reference@ctrl.W)'),
            ('    data,v=measure(x,d,5)\n    result.update(',
             "    data,v=measure(x,d,5)\n    gram_model.verify_current(x,d,v,result['accepted_updates'])\n    result.update("),
            ('                dx=alpha*delta[:n];yg=ctrl.W.T@(other[3]-v[3])',
             '                gram_model.original_work_complete(it)\n                dx=alpha*delta[:n];yg=ctrl.W.T@(other[3]-v[3])'),
            ("range(len(result['accepted_updates']),80)", "gram_model.iterations(len(result['accepted_updates']),80)"),
            ("            if not accepted:\n                result['step_stop']",
             "            if not accepted:\n                if gram_model.exhausted(it):continue\n                result['step_stop']")
        ]
        for before,after in edits:
            body=replace_once(body,before,after)
        return body

    def solver_edits(self):
        return [
            ('        for _ in range(13):\n            nx,nd=trial(i,x,d,delta,alpha)',
             '        for j in range(13):\n            alpha=gram_model.archived_alpha(i,j,alpha,delta)\n            nx,nd=trial(i,x,d,delta,alpha)'),
            ('    env=dict(common.after.__globals__,assemble_loaded=assemble_loaded,saved_direction=saved_direction,',
             '    body=gram_model.transform(body)\n    env=dict(common.after.__globals__,gram_model=gram_model,assemble_loaded=assemble_loaded,saved_direction=saved_direction,'),
            ('journal.write_arrays(path,dict(owner,shift=float(shift)),x=x,d=d,g=v[1],delta=delta)',
             'journal.write_arrays(path,dict(owner,shift=float(shift),proposal_model=gram_model.direction_meta(i,h)),x=x,d=d,g=v[1],delta=delta)')
        ]


def run(a):
    p = signed([str(a.request),a.request_sha256])
    module_path, sig = p['original_entry']
    check(digest(BASE/module_path) == sig, 'Changed original physical worker')
    continuation = Continuation(a,p)
    if continuation.response['stationary']:
        continuation.write(a.out/'fine_gram_direction_not_required.json',
                           dict(source=continuation.field_ref,point=continuation.point,
                                stage='Primary field already stationary; retain its original source and face readback'))
        return
    physical = importlib.import_module(Path(module_path).stem)
    child = copy(a)
    child.plan,child.plan_sha256 = BASE/p['original_plan'][0],p['original_plan'][1]
    child.resume,child.resume_sha256 = BASE/continuation.restore_ref[0],continuation.restore_ref[1]
    child.out.mkdir(parents=True,exist_ok=True);child.grid_dir.mkdir(parents=True,exist_ok=True)
    continuation.write(a.out/MARKER,continuation.marker)
    original_zip=physical.ZipFile
    def checked_zip(path,*args,**kwargs):
        opened=original_zip(path,*args,**kwargs)
        if continuation.later and Path(path).resolve()==(child.grid_dir/'continued_space.zip').resolve():
            try:
                check(json.loads(opened.read(MARKER))==continuation.marker,'Different restored archive origin')
            except BaseException:
                opened.close()
                raise
        return opened
    if continuation.h8:
        original = physical.native_method
        def adapted(path,name,edits,scope):
            if name == 'solve':
                check(digest(path) == p['search_method'][1] and path.resolve() == (BASE/p['search_method'][0]).resolve(),
                      'Different original search')
                return original(path,name,edits+continuation.solver_edits(),dict(scope,gram_model=continuation))
            return original(path,name,edits,scope)
        embedded = physical.restore_embedded_source
        def embedded_from_same_archive(args, request, reg, z):
            ref = reg['initial_source_report']
            if (BASE/ref[0]).is_file():
                return embedded(args,request,reg,z)
            original_signed = physical.physical.signed
            body = z.read(physical.OUT)
            check(sha256(body).hexdigest() == ref[1], 'Different archived embedded work report')
            def signed_report(pair):
                return json.loads(body) if pair == ref else original_signed(pair)
            with patch.object(physical.physical,'signed',signed_report):
                return embedded(args,request,reg,z)
        with patch.object(physical,'ZipFile',checked_zip),patch.object(physical,'native_method',adapted),patch.object(physical,'restore_embedded_source',embedded_from_same_archive):
            return physical.run(child)
    source = inspect.getsource(physical.solve)
    for before,after in continuation.solver_edits():
        source = replace_once(source,before,after)
    env = dict(physical.solve.__globals__,gram_model=continuation)
    exec(compile(source,str(BASE/module_path)+'::fine_gram_direction','exec'),env)
    with patch.object(physical,'ZipFile',checked_zip),patch.object(physical,'solve',env['solve']):
        return physical.run(child)


if __name__ == '__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('request','cache','grid-dir','out'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--request-sha256',required=True)
    cli.add_argument('--tile-rings',type=int,default=4);cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=cli.parse_args()
    try:
        run(args)
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        (args.out/'fine_gram_material_search_stop.json').write_text(json.dumps(dict(type=type(exc).__name__,
                error=str(exc),trace=traceback.format_exc()[-6000:]),separators=(',',':'))+'\n')
        raise
