"""Correct the 23 interior signed sections of the original H150/h=.6/K17 descending 90-degree E(C) curve."""
import argparse
import csv
import gc
import hashlib
import json
import math
import os
import re
import tempfile
import time
from itertools import islice
from pathlib import Path, PurePosixPath
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np

import amplitude_radial_equilibrium_4f20805d as v1
import amplitude_radial_refine_4f20805d as v2
from amplitude_feasible_source_spans_4f20805d import resume_zip


PLAN = 'parameters/F90_source_span_path_4f20805d.json'
PLAN_SHA = '2ca9595bdb3b022941861c3b32dde00b9252067cd8d9e83e2c686fd6dabd78c5'
FULL = 'results/free_shell_H060_K17_full90_aligned_observed_4f20805d.json'
ZERO = 'results/runs/47016983500/extension-1-radial-K17-H060-zero90/output/radial_equilibrium.json'
FULL_SHA = '68496103a26b99887c68417777dc38044d6e8e4a3924ce322e99a1d67f226482'
ZERO_SHA = '5897f2714106025ea6de82ad641eca4da4d2c7146c4434e85df497be239dedd6'
V2_SHA = 'a4e12b7f1db02282c60248d03c173e58d9e4b5fedd22fab4aa9bc559fa5928f4'
ORDINALS = tuple(range(201, 224))
SCHEMA = 'q151-h060-source-90-from-full-interior-v1'
METRICS = v2.METRICS


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def signature(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, allow_nan=False).encode()).hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def saved(out, i):
    folder = out/f'p{i}'
    return folder, folder/'radial_equilibrium.json', folder/'states'/'radial_equilibrium.npz'


def restore(a, tmp):
    arc = resume_zip(a, tmp)
    if arc is None:
        return
    with ZipFile(arc) as z:
        anchors = [PurePosixPath(s).parent for s in z.namelist() if PurePosixPath(s).name == 'profile_progress.json']
        check(len(anchors) == 1, 'Expected one signed source-profile progress directory')
        root = anchors[0]
        selected = set()
        for s in z.namelist():
            path = PurePosixPath(s)
            if not path.is_relative_to(root):
                continue
            rel = path.relative_to(root).as_posix()
            if not re.fullmatch(r'(profile_progress\.json|fine_progress\.json|states/fine_[0-9]+\.npz|p(20[1-9]|21[0-9]|22[0-3])/(radial_equilibrium\.json|states/radial_equilibrium\.npz))', rel):
                continue
            check(rel not in selected, 'Duplicate progress member')
            selected.add(rel)
            dest = a.out/rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            data = z.read(s)
            if dest.exists():
                check(dest.read_bytes() == data, 'Local progress differs from the supplied ZIP')
            else:
                dest.write_bytes(data)


def original(a, tmp):
    plan = read(a.base/PLAN)
    check(v1.sha(a.base/PLAN) == PLAN_SHA and v1.sha(Path(v2.__file__)) == V2_SHA, 'Source plan or corrector changed')
    for name, want in plan['pinned_files'].items():
        check(v1.sha(a.base/name) == want, 'Frozen source differs: '+name)
    for name, want in plan['material_files'].items():
        check(v1.sha(a.cache/name) == want, 'Original material geometry differs: '+name)
    req = SimpleNamespace(base=a.base, archive=a.archive, source=v1.DEFAULT_SOURCE, kind='amplitude')
    path, receipt_path, receipt = v1.archive_source(req, tmp)
    doc = read(path)
    check(v1.sha(path) == plan['parent_path_sha256'] and v1.sha(receipt_path) == plan['parent_receipt_sha256']
          and doc['checkpoint_signature'] == plan['parent_signature'] and receipt['source_sha'] == plan['parent_commit'],
          'Original signed source history differs')
    check([doc[k] for k in ('nr','nt','K','M','n_coeff','h_mm','scale')] == [48,128,17,5,576,.6,1.]
          and doc['stationarity_gate'] == v1.GATE, 'Source physical model differs')
    entries = v1.verified_rows(path,v1.choose_root(path.parent/'states',path,doc),doc,receipt)
    selected = entries[200:225]
    check([e['x_sha256'] for e in selected] == plan['state_x_sha256'] and all(e['group']=='from-full' and
          e['degree']==90 and e['idx']==j and abs(e['row']['target_mm']-doc['C0_mm']*(1-j/24))<1e-10
          for j,e in enumerate(selected)), 'Original 25 field identities, ordering or material targets differ')
    full, zero = read(a.base/FULL), read(a.base/ZERO)
    check(v1.sha(a.base/FULL)==FULL_SHA and v1.sha(a.base/ZERO)==ZERO_SHA and full['radial_stationarity_pass']
          and full['all_six_pass'] and zero['accepted_radial_correction']
          and full['source']['parent_x_sha256']==selected[0]['x_sha256'] and zero['source']['x_sha256']==selected[-1]['x_sha256'],
          'The two existing end results do not match these original parents')
    geom = v1.Q151Geometry.from_cache(a.cache)
    shell = v1.FreeShell(a.cache,48,128,17,5,.6,angles=doc['raw_angles_deg'],scale=1.,grid_dir=a.grid_dir)
    shell._geom = geom
    check(shell.size==576 and abs(shell.natural_C-doc['C0_mm'])<1e-10, 'Original field space or controlled material ring differs')
    solver = v1.PathSolver(shell, SimpleNamespace(maxiter=0,stationarity=v1.GATE))
    rules = [v1.RadialRule(geom,*spec) for spec in v1.RULES]
    contract = dict(schema=SCHEMA, plan_sha256=PLAN_SHA, endpoints=[FULL_SHA,ZERO_SHA], rules=[r.meta for r in rules],
        script_sha256=v1.sha(Path(__file__)), v2_sha256=V2_SHA, original_run_receipt_sha256=v1.sha(receipt_path),
        source_spans_module_sha256=v1.sha(Path(__file__).with_name('amplitude_feasible_source_spans_4f20805d.py')),
        absolute_projected_gate=v1.GATE, ring_q=shell.grid.q[shell.rings].tolist(), source_x_sha256=plan['state_x_sha256'])
    return {i:entries[i] for i in ORDINALS},shell,solver,rules,contract,full,zero


def point_identity(i, entry, contract):
    return signature([contract,i,entry['x_sha256'],entry['npz_sha256'],entry['parent'],entry['row']['target_mm']])


def load_x(path, contract):
    with np.load(path,allow_pickle=False) as z:
        x = z['x'].copy()
        check(str(z['contract'])==contract and x.shape==(576,) and np.isfinite(x).all(), 'Invalid saved interior field')
    return x


def coarse_stage(a, entries, shell, solver, rule, contract):
    bank = None
    fields = {}
    for i,e in entries.items():
        folder, result, state = saved(a.out,i)
        folder.mkdir(exist_ok=True)
        sig = point_identity(i,e,contract)
        record = read(result) if result.exists() else {}
        if record:
            check(record['contract_sha256']==sig, 'Wrong interior section contract')
        if record.get('status') == 'coarse_iteration_budget':
            check(state.is_file() and v1.sha(state)==record['checkpoint_sha256']
                  and v1.digest(load_x(state,sig))==record['latest_x_sha256'],'Partial Newton checkpoint differs')
        if record.get('coarse_complete'):
            x = load_x(state,sig)
            check(v1.sha(state)==record['checkpoint_sha256'] and v1.digest(x)==record['corrected_x_sha256'],
                  'Stored corrected field differs')
            fields[i] = x
            continue
        if record.get('status')=='coarse_failed':
            continue
        if time.monotonic() >= a.deadline:
            return fields,False
        if bank is None:
            bank = v1.SplitQuadrature(shell,rule,True)
        with np.load(e['path'],allow_pickle=False) as z:
            parent = z['x'].copy()
        row = e['row']
        source = dict(ordinal=i,branch=e['group'],degree=e['degree'],index=e['idx'],previous_parent=e['parent'],
                      parent_x_sha256=e['x_sha256'],parent_npz_sha256=e['npz_sha256'],target_C_mm=row['target_mm'])
        res = dict(schema=SCHEMA,source=source,contract_sha256=sig,profile_contract_sha256=signature(contract),
                   status='coarse_correction',iteration_history=record.get('iteration_history',[]))
        start = time.monotonic()
        try:
            res['transfer']=v1.transfer(shell,parent,row)
            res['old_native_parent']=v1.assess(shell,solver,row,parent,shell.energy_gradient(parent)[1])
            check(res['old_native_parent']['stationarity_pass'] and res['old_native_parent']['constraint_pose_pass'],
                  'Original native field failed its own stationarity or physical control')
            opt=SimpleNamespace(out=folder,resume=state if state.exists() else None,max_steps=14)
            while True:
                res['status']='coarse_correction'
                x, inner_state=v1.corrected(opt,shell,solver,bank,row,parent,res)
                if res['iteration_history'][-1]['stationarity_pass'] or res.get('stop_reason'):
                    break
                # An ordinary Newton chunk ended while actual descent remained available.
                # Keep its exact iterate and continue under the original physical gate.
                res.update(status='coarse_iteration_budget',checkpoint_sha256=v1.sha(inner_state),
                           latest_x_sha256=v1.digest(x))
                v1.save(result,res)
                if time.monotonic()>=a.deadline:
                    return fields,False
                opt.resume=inner_state
            obs,g,_=bank.evaluate(x)
            res['coarse']=dict(**obs,**v1.assess(shell,solver,row,x,g))
            res['old_native_corrected']=v1.assess(shell,solver,row,x,shell.energy_gradient(x)[1])
            res.update(coarse_complete=True,status='coarse_complete',corrected_x_sha256=v1.digest(x),
                       checkpoint_sha256=v1.sha(inner_state),coefficient_step_l2=float(np.linalg.norm(x-parent)))
            fields[i]=x
        except (OSError,MemoryError) as error:
            # A temporary resource failure never closes this point or fixes a partial G5 field list.
            res.update(status='coarse_interrupted',error_type=type(error).__name__,error=str(error),coarse_complete=False)
            v1.save(result,res)
            return fields,False
        except Exception as error:
            res.update(status='coarse_failed',error_type=type(error).__name__,error=str(error),coarse_complete=False)
        res['coarse_wall_seconds_this_invocation']=time.monotonic()-start
        v1.save(result,res)
        print(f"ordinal {i}: {res['status']}",flush=True)
    return fields,True


class RemainingRule:
    def __init__(self,rule,completed):
        self.rule,self.skip=rule,completed
    def integration(self,chart,side):
        q,w,u,wu=self.rule.integration(chart,side)
        count=max(1,2048//len(u))
        used=min(self.skip,math.ceil(len(q)/count))
        self.skip-=used
        return q[used*count:],w[used*count:],u,wu


def fine_stage(a,shell,solver,rule,fields,entries,contract):
    ids=list(fields)
    if not ids:
        return True
    sig=signature([signature(contract),[(i,v1.digest(fields[i])) for i in ids],32])
    total=sum(math.ceil(len(rule.integration(ch,s)[0])/16) for s in (1,-1) for ch in ('shoulder','cap'))
    pointer=a.out/'fine_progress.json'
    done=0
    energies=np.zeros((len(ids),3))
    peaks=np.zeros_like(energies)
    area=np.full(len(ids),np.inf)
    grad=np.zeros((len(ids),shell.size))
    if pointer.is_file():
        old=read(pointer)
        done=old['completed_blocks']
        check(old['contract']==sig and 0<=done<=total and old['file']==f'states/fine_{done}.npz',
              'Fine bank has a different rule, field list or progress position')
        path=a.out/old['file']
        check(v1.sha(path)==old['sha256'],'Fine cumulative file differs')
        with np.load(path,allow_pickle=False) as z:
            check(str(z['contract'])==sig and int(z['completed'])==done,'Restored bank identity differs')
            for name,dest in [('energies',energies),('peaks',peaks),('area',area),('gradient',grad)]:
                src=z[name]
                check(src.shape==dest.shape and src.dtype==dest.dtype and np.isfinite(src).all(),
                      'Invalid bank accumulator '+name)
                dest[:]=src
    remaining=RemainingRule(rule,done)
    reader=v1.SplitQuadrature(shell,remaining,False)
    blocks=reader.blocks()
    sub=v1.SplitQuadrature(shell,rule,False)
    state_dir=a.out/'states'
    state_dir.mkdir(exist_ok=True)
    while done<total:
        if time.monotonic()>=a.deadline:
            return False
        group=list(islice(blocks,32))
        check(bool(group),'Incomplete expected fine block sequence')
        sub.cached=group
        for j,i in enumerate(ids):
            obs,g,_=sub.evaluate(fields[i])
            energies[j]+=[obs[k] for k in METRICS[:3]]
            peaks[j]=np.maximum(peaks[j],[obs[k] for k in METRICS[3:]])
            area[j]=min(area[j],obs['min_area_ratio'])
            grad[j]+=g
        previous=done
        done+=len(group)
        path=state_dir/f'fine_{done}.npz'
        temp=path.with_suffix('.tmp')
        with temp.open('wb') as out:
            np.savez_compressed(out,energies=energies,peaks=peaks,area=area,gradient=grad,
                                contract=sig,completed=done)
            out.flush()
            os.fsync(out.fileno())
        os.replace(temp,path)
        v1.save(pointer,dict(contract=sig,completed_blocks=done,total_blocks=total,
                file='states/'+path.name,sha256=v1.sha(path),field_ordinals=ids))
        if previous:
            (state_dir/f'fine_{previous}.npz').unlink(missing_ok=True)
        sub.cached=None
        del group
    for j,i in enumerate(ids):
        _,result,_=saved(a.out,i)
        rec=read(result)
        obs=dict(zip(METRICS,list(energies[j])+list(peaks[j])))
        obs['min_area_ratio']=float(area[j])
        rec['fine']=dict(**obs,**v1.assess(shell,solver,entries[i]['row'],fields[i],grad[j]))
        metrics,passed=v2.compare_metrics(rec['coarse'],rec['fine'])
        rec.update(adjacent_2pct=metrics,all_six_quadrature_metrics_2pct=passed,
                   two_radial_stationarity_pass=v2.material_gates(rec),fine_complete=True,
                   field_changed_from_parent=rec['corrected_x_sha256']!=entries[i]['x_sha256'])
        rec['accepted_radial_section']=bool(passed is True and rec['two_radial_stationarity_pass'])
        rec['status']='radial_section_passed' if rec['accepted_radial_section'] else 'radial_section_unresolved'
        v1.save(result,rec)
    return True


def summarize(a,contract,full,zero):
    rows=[]
    holes=[]
    failed=[]
    for i in range(200,225):
        if i==200:
            levels=(full['G3'],full['G5'])
            parent=full['source']['parent_x_sha256']
            xhash=full['correction']['corrected_x_sha256']
            npzhash=full['correction']['corrected_npz_sha256']
            target=full['material']['fixed_C_mm']
            passed=True
        elif i==224:
            levels=(zero['coarse'],zero['fine'])
            parent=zero['source']['x_sha256']
            xhash=zero['corrected_x_sha256']
            npzhash=zero['checkpoint_sha256']
            target=zero['source']['fixed_target_C_mm']
            passed=True
        else:
            _,path,_=saved(a.out,i)
            rec=read(path) if path.is_file() else {}
            if not rec.get('fine_complete'):
                holes.append(i)
                if rec.get('status')=='coarse_failed':
                    failed.append(i)
                continue
            levels=(rec['coarse'],rec['fine'])
            parent=rec['source']['parent_x_sha256']
            xhash=rec['corrected_x_sha256']
            npzhash=rec['checkpoint_sha256']
            target=rec['source']['target_C_mm']
            passed=rec['accepted_radial_section']
        if not passed:
            failed.append(i)
        for name,obs in zip(('G3','G5'),levels):
            rows.append(dict(ordinal=i,rule=name,source_parent_x_sha256=parent,field_x_sha256=xhash,
                field_npz_sha256=npzhash,target_C_mm=target,target_C_over_C0=target/full['material']['fixed_C_mm'],
                radial_section_passed=passed,reused_endpoint=i in (200,224),
                **{k:obs[k] for k in (*METRICS,'projected_inf','C_reaction_N','min_area_ratio')}))
    path=a.out/'profile_90_descending.csv'
    with path.with_suffix('.tmp').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    path.with_suffix('.tmp').replace(path)
    observed={}
    if not holes:
        for name in ('G3','G5'):
            selected=[r for r in rows if r['rule']==name]
            E=np.array([r['total_J'] for r in selected])
            C=np.array([r['target_C_mm'] for r in selected])
            ratios=np.diff(E)*1000/np.diff(C)
            observed[name]=dict(sampled_max_above_full_J=float(max(E)-E[0]),
                energy_increases_on_descending_intervals=np.flatnonzero(np.diff(E)>0).tolist(),
                sampled_secant_force_range_N=[float(min(ratios)),float(max(ratios))],
                observed_endpoint_force_range_N=[min(r['C_reaction_N'] for r in selected),max(r['C_reaction_N'] for r in selected)])
    report=dict(schema=SCHEMA,contract=signature(contract),covered_original_ordinals=[r['ordinal'] for r in rows if r['rule']=='G5'],
        incomplete_ordinals=holes,failed_ordinals=failed,all_25_fixed_radial_sections_passed=not holes and not failed,
        csv_sha256=v1.sha(path),reused_accepted_endpoints=[200,224],new_interior_requested=list(ORDINALS),
        sampled_observations=observed,full_curve_physical_acceptance=False,
        scope='One descending sampled branch, with fixed two-harmonic amplitude and six body-frame constraints. '
              'A blind G5 first variation, three energies and three integration-node peaks qualify each G3 field. '
              'Complete corrected Hessians, trial-space convergence, the ascending branch, unsampled extrema and continuous barriers are separate.')
    v1.save(a.out/'profile_progress.json',report)
    return report


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    p.add_argument('--archive',type=Path,help='Original archive; defaults to the signed Actions source')
    g=p.add_mutually_exclusive_group()
    g.add_argument('--resume-archive',type=Path)
    g.add_argument('--resume-artifact-id',type=int)
    p.add_argument('--resume-archive-sha256')
    p.add_argument('--minutes',type=float,default=250.)
    a=p.parse_args()
    check(math.isfinite(a.minutes) and a.minutes>0,'A finite positive time budget is required')
    a.deadline=time.monotonic()+60*a.minutes
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
        tmp=Path(temp)
        restore(a,tmp)
        try:
            entries,shell,solver,rules,contract,full,zero=original(a,tmp)
            pointer=a.out/'profile_progress.json'
            if pointer.exists():
                check(read(pointer)['contract']==signature(contract),'Restored curve algorithm or field contract differs')
            v1.save(a.out/'profile_contract.json',contract)
            summarize(a,contract,full,zero)
            fields,coarse_finished=coarse_stage(a,entries,shell,solver,rules[0],contract)
            gc.collect()
            if coarse_finished:
                fine_stage(a,shell,solver,rules[1],fields,entries,contract)
            summary=summarize(a,contract,full,zero)
            print(json.dumps({k:summary[k] for k in ('covered_original_ordinals','incomplete_ordinals','failed_ordinals',
                'all_25_fixed_radial_sections_passed','full_curve_physical_acceptance')}),flush=True)
        except Exception as err:
            v1.save(a.out/'profile_error.json',dict(schema=SCHEMA,error_type=type(err).__name__,error=str(err)))
            raise


if __name__=='__main__':
    main()
