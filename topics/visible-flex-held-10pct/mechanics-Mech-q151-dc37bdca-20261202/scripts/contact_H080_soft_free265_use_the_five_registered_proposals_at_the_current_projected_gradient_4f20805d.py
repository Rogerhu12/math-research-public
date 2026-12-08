"""Use five authenticated H080 free-265 proposal vectors under the measured current gradient."""
import argparse
from copy import copy
from hashlib import sha256
import importlib
import inspect
import json
import os
from pathlib import Path
import sys
import traceback
from unittest.mock import patch
from zipfile import ZipFile

BASE = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve()
DISPATCH = {'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1',
            'MKL_NUM_THREADS':'1','BLIS_NUM_THREADS':'1',
            'NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
SCHEMA = 'q151-h080-free265-donor-proposal-epoch-v1'
FOLDER = 'signed_265_proposal_epoch'
ORIGIN = 'H080_free265_donor_proposal_epoch_origin.json'
RESTORED = 'H080_free265_donor_proposal_epoch_inputs.json'
STOP = 'H080_free265_donor_proposal_epoch_stop.json'
PROOF = 'original_bank_and_current_gradient.json'
POINTS = 'candidate_points.json'
READER = 'scripts/read_H080_free265_authenticated_donor_proposals_and_current_material_field_4f20805d.py'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def sha(value):
    return sha256(value).hexdigest()


def encoded(value):
    return (json.dumps(value, separators=(',', ':'), sort_keys=True, allow_nan=False) + '\n').encode()


def put(path, value, immutable=False):
    data = encoded(value)
    check(len(data) < 100000, 'Oversize epoch registration')
    path.parent.mkdir(parents=True, exist_ok=True)
    if immutable and path.exists():
        check(path.read_bytes() == data, 'Changed epoch record ' + path.name)
        return
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_bytes(data)
    tmp.replace(path)


def signed(ref):
    path = BASE / ref[0]
    check(not Path(ref[0]).is_absolute() and '..' not in Path(ref[0]).parts, 'Invalid registered path')
    data = path.read_bytes()
    check(sha(data) == ref[1], 'Different registered input ' + ref[0])
    return data


def document(ref):
    return json.loads(signed(ref))


def ref_for(path, prefix):
    return [path.relative_to(prefix).as_posix(), path.stat().st_size, sha(path.read_bytes())]


def work(name):
    parts = Path(name).parts
    return (bool(parts) and not Path(name).is_absolute() and '..' not in parts and
            parts[0] in ('peak_field','terminal_face_grids','new_natural_frame','new_material_work') and
            Path(name).suffix in ('.json','.npz') and Path(name).as_posix() == name)


def inventory(z):
    names=z.namelist()
    check(len(names)==len(set(names)),'Duplicate epoch archive member')
    result={}
    for n in sorted(n for n in names if work(n)):
        data=z.read(n)
        result[n]=[len(data),sha(data)]
    return result


def origin(ref):
    q = document(ref)
    check(q['schema'] == SCHEMA and (BASE / q['entry'][0]).resolve() == HERE and
          sha(HERE.read_bytes()) == q['entry'][1], 'Different epoch producer')
    return dict(schema=SCHEMA, request=ref, entry=q['entry'], original_entry=q['original_entry'],
                original_plan=q['original_plan'], original_job=q['original_job'],
                original_restore=q['original_restore'], original_readback=q['original_readback'],
                actual_diagnostic=q['actual_diagnostic'], candidate_helper=q['candidate_helper'],
                epoch_folder=FOLDER, continued=q['continued'])


def verify_origin(mark, arc, ref, job):
    check(mark['registration'] == origin(ref) and job['script'] == HERE.name and
          job['args'] == ['--plan','{task}/'+ref[0],'--plan-sha256',ref[1],'--cache','{cache}',
                           '--grid-dir','{grid}','--out','{out}'], 'Different epoch producer job')
    exe = mark['execution']
    check(exe['run_id'] == arc['run_id'] and exe['source_sha'] == arc['source_commit'] and
          exe['case'] == job['name'] and arc['archive_name'] ==
          'q151-extension-'+str(arc['run_id'])+'-'+str(exe['attempt'])+'-'+exe['case'],
          'Different physical archive execution')


class Epoch:
    def __init__(self, a, ref):
        self.a, self.ref, self.q = a, ref, document(ref)
        q = self.q
        self.reg = origin(ref)
        for key in ('candidate_helper','material_solver','restart','source_kernel','source_reader'):
            signed(q[key])
        self.orig = document(q['original_readback'])
        self.diag = document(q['actual_diagnostic'])
        p, job = document(q['original_plan']), document(q['original_job'])
        proof, old = self.diag, self.orig
        legacy = document(q['original_restore'])
        check(p['target_degree'] == old['degree'] == 265 and legacy['receipt_path'] == q['original_readback'][0] and
              legacy['receipt_sha256'] == q['original_readback'][1] and old['archive']['archive_id'] == legacy['artifact_id'] and
              old['archive']['archive_sha256'] == legacy['zip_sha256'] and old['archive']['archive_bytes'] == legacy['zip_bytes'],
              'Different original 265-degree recovery')
        check(proof['diagnostic_complete'] and proof['candidate_file_verified'] and proof['prior_progress_bytes_match'] and
              proof['original_identity_check']=='failed' and proof['original_payload_check']=='unobserved' and
              proof['original_plan']==q['original_plan'] and proof['original_physical_entry']==q['original_entry'] and
              proof['original_resume']==q['original_restore'] and proof['original_job']==q['original_job'] and
              proof['original_shared_source']==q['candidate_helper'] and proof['signed_prior_readback']==q['original_readback'],
              'Different original replay diagnostic')
        self.oldid, self.live = proof['saved_identity'], proof['runtime_identity']
        check(self.oldid != self.live and self.live == dict(self.oldid,g=self.live['g']) and
              self.oldid['helper']==q['candidate_helper'][1] and self.oldid['source']=='g5t4096' and
              self.oldid['search']=='g5t512', 'Unexpected donor identity change')
        self.group0 = old['current_joint_trial_group']
        g = self.group0
        check(proof['original_candidate']==g['candidates'] and proof['original_progress']==old['current']['pointer'] and
              g['parent']==old['current']['point']==[self.live['progress_parent'],self.live['d']] and
              g['projected_gradient_sha256']==self.oldid['g'] and g['trial_parents']==[-1,-1,-1,0,0] and
              g['trial_count']==5 and g['done'] is None and 'cursor' not in g and
              job['script']==Path(q['original_entry'][0]).name and
              job['args']==['--plan','{task}/'+q['original_plan'][0],'--plan-sha256',q['original_plan'][1],
                            '--cache','{cache}','--grid-dir','{grid}','--out','{out}','--minutes','270',
                            '--tile-rings','2','--kernel-cache-mib','14000','--resume','{task}/'+q['original_restore'][0],
                            '--resume-sha256',q['original_restore'][1]], 'Different original physical trial or controls')
        self.stable = sha(encoded(dict(schema=SCHEMA,entry=q['entry'],original=q['original_plan'],
                                       diagnostic=q['actual_diagnostic'],donor=g['candidates'])))
        self.output = a.out

    def group(self, folder, key, unpack, packed):
        group = folder / FOLDER / ('joint_trials_'+key['progress_parent'])
        group.mkdir(parents=True, exist_ok=True)
        new = dict(key, optimizer_epoch=self.stable)
        if key['progress_parent'] != self.live['progress_parent'] or key['d'] != self.live['d']:
            return new, group
        check(key == self.live, 'The live parent no longer reproduces the registered current gradient')
        oldref = self.group0['candidates']
        old = self.output / oldref[0]
        check(ref_for(old,self.output)==oldref and not (old.parent/'actual_tiles.npz').exists(),
              'Different immutable donor or unexpected original material cursor')
        values, meta = unpack(old, self.oldid)
        check(meta['payload'] == self.group0['payload'] and set(values)=={'vectors','parents'} and
              values['vectors'].shape==(5,3023) and values['parents'].tolist()==[-1,-1,-1,0,0],
              'Different measured donor proposals')
        bank = group/'candidates.npz'
        if not bank.exists():
            packed(bank,new,values,original_candidate=oldref,original_identity=self.oldid)
        _, created = unpack(bank,new)
        check(created.get('original_candidate')==oldref and created.get('original_identity')==self.oldid and
              created['payload']==meta['payload'], 'Different authenticated proposal payload')
        put(group/PROOF,dict(optimizer_epoch=self.stable,original_candidate=oldref,
            original_identity=self.oldid,actual_identity=key,new_candidate=ref_for(bank,self.output),
            original_unpack_passed=True,original_payload=meta['payload'],
            historical_actual_tiles=None), immutable=True)
        return new, group

    def points(self, key, group, points, raw, state, d):
        tags = [[raw(x),raw(d)] for x,d in points]
        if key['progress_parent']==self.live['progress_parent'] and key['d']==self.live['d']:
            check([t[1] for t in tags]==self.group0['trial_travel_sha256'],
                  'Different independently registered donor travels')
        put(group/POINTS, dict(identity=key,points=tags,base_actual=state[2],base_travel=d.tolist()), immutable=True)

    def decision(self,group,j,parent,base,point,v,energy,ob,slope,accepted,raw,g,finite):
        record = dict(candidate=j,parent=int(parent),point=[raw(point[0]),raw(point[1])],
                      from_point=[base[2]['x_sha256'],base[2]['d_sha256']],parent_gradient=raw(base[1]),
                      vector=raw(v),base_Nmm=float(base[0]),trial_Nmm=float(energy),slope_Nmm=slope,
                      actual_projected_inf=ob['projected_inf'],trial_gradient=raw(g),finite_gradient=bool(finite),
                      proper_pose=bool(ob['proper_pose']),constraint_residual=ob['constraint_residual'],accepted=accepted)
        put(group/('decision_'+str(j)+'.json'),record)

    def rewrite(self, fn):
        check(Path(inspect.getsourcefile(fn)).resolve()==(BASE/self.q['candidate_helper'][0]).resolve(),
              'Different shared-search source')
        src=inspect.getsource(fn)
        for before,after in (
            ("group=folder/('joint_trials_'+key['progress_parent'])",
             "key,group=epoch.group(folder,key,unpack,packed)"),
            ('                started=perf_counter()',
             '                epoch.points(key,group,points,raw,state,d)\n                started=perf_counter()'),
            ('                    if accepted:\n                        x,d=points[j]',
             '                    epoch.decision(group,j,parent,state,points[j],v,energy,ob,slope,accepted,raw,g,np.isfinite(g).all())\n'
             '                    if accepted:\n                        x,d=points[j]')):
            check(src.count(before)==1,'Different shared-search insertion')
            src=src.replace(before,after)
        return src

    def restore(self, a, p):
        from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download
        r = document(self.q['continued'])
        check(r['schema']==SCHEMA+'/restore' and r['optimizer_epoch']==self.stable and
              r['receipt_generator'][0]==READER and sha(signed(r['receipt_generator']))==r['receipt_generator'][1],
              'Different current epoch restore receipt')
        arc, prior = r['archive'], document(r['producer_job'])
        directory = a.grid_dir/'donor_epoch_restore'
        directory.mkdir(parents=True,exist_ok=True)
        zpath=directory/'current.zip'
        archive_download(arc,zpath)
        check(zpath.stat().st_size==arc['archive_bytes'] and sha(zpath.read_bytes())==arc['archive_sha256'],
              'Different official epoch ZIP')
        with ZipFile(zpath) as z:
            names=z.namelist()
            check(len(names)==len(set(names)), 'Duplicate restoration member')
            verify_origin(json.loads(z.read(ORIGIN)),arc,r['producer_plan'],prior)
            items=inventory(z)
            check(r['inventory']==dict(count=len(items),sha256=sha(encoded(items))),
                  'Different complete epoch work registration')
            for n,spec in items.items():
                b=z.read(n)
                check([len(b),sha(b)]==spec,'Different restored member '+n)
                path=a.out/n
                path.parent.mkdir(parents=True,exist_ok=True)
                path.write_bytes(b)
        put(a.out/RESTORED,dict(continued=self.q['continued'],archive=arc,verified_count=len(items)))

    def run(self):
        q,a=self.q,self.a
        signed(q['original_entry'])
        native=importlib.import_module(Path(q['original_entry'][0]).stem)
        check(Path(native.__file__).resolve()==(BASE/q['original_entry'][0]).resolve() and
              native.DISPATCH==DISPATCH and all(os.environ.get(k)==v for k,v in DISPATCH.items()),
              'Different original numeric dispatch')
        child=copy(a)
        child.plan,child.plan_sha256=BASE/q['original_plan'][0],q['original_plan'][1]
        rr=q['continued'] or q['original_restore']
        child.resume,child.resume_sha256=BASE/rr[0],rr[1]
        child.minutes,child.tile_rings,child.kernel_cache_mib=270.,2,14000.
        original=native.TRANSLATE
        def translated(fn,edits,**scope):
            if fn is native.parent.SOLVER:
                check(Path(inspect.getsourcefile(fn)).resolve()==(BASE/q['material_solver'][0]).resolve(),
                      'Different 265-degree retained solver')
                return original(fn,[*edits,('return bind(fn,inspect.getsource(fn),[',
                                            'return bind(fn,epoch.rewrite(fn),['),
                                   ('],correct_measured_space=inner)','],correct_measured_space=inner,epoch=epoch)')],
                                **scope,epoch=self)
            if fn.__name__=='restore' and Path(inspect.getsourcefile(fn)).resolve()==(BASE/q['restart'][0]).resolve():
                if q['continued']:
                    return self.restore
                before=original(fn,edits,**scope)
                def from_original(args,p):
                    before(args,p)
                    for n,spec in self.orig['outputs'].items():
                        check(ref_for(args.out/n,args.out)==[n,spec['bytes'],spec['sha256']],
                              'Different original 470 recovery member')
                    put(args.out/RESTORED,dict(continued=None,source=q['original_restore'],
                                              archive=self.orig['archive'],verified_count=len(self.orig['outputs'])))
                return from_original
            return original(fn,edits,**scope)
        put(a.out/ORIGIN,dict(registration=self.reg,execution=dict(run_id=int(os.environ['GITHUB_RUN_ID']),
            attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),source_sha=os.environ['GITHUB_SHA'],case=os.environ['CASE'])))
        with patch.object(native,'TRANSLATE',translated):
            return native.run(child)


if __name__=='__main__':
    if any(os.environ.get(k)!=v for k,v in DISPATCH.items()):
        env=dict(os.environ,**DISPATCH)
        os.execve(sys.executable,[sys.executable,str(HERE),*sys.argv[1:]],env)
    argument=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        argument.add_argument('--'+key,type=Path,required=True)
    argument.add_argument('--plan-sha256',required=True)
    args=argument.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    try:
        request=[args.plan.resolve().relative_to(BASE).as_posix(),args.plan_sha256]
        raise SystemExit(Epoch(args,request).run())
    except Exception as error:
        put(args.out/STOP,dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-6000:]))
        raise
