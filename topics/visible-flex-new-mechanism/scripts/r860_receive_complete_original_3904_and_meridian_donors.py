"""Receive the complete R860 science archive and expose original paid records for new inputs."""
import argparse
from collections import Counter, defaultdict
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import tempfile
import time
import zipfile
import numpy as np

from completed_artifact_prefetch_20261128 import REPO, receive, require, space
from r851_complete_first_closed_shell_native_metadata import f64, getmeta, plain, safe, sha
from r860_receive_original_33_meridian_cut import ORIGIN, SOURCE as R855_ID

SOURCE = dict(run_id=46245214150, job_id=141290734269, head_sha='534b969dfbf61394456b5e5e597756bf6e5f9459',
              naturally_completed_at='2026-11-29T09:07:56Z', expected_conclusion='success', artifact_id=15303872580,
              artifact_bytes=2743375076, artifact_sha256='b304cd28edbfc383ed3589c70d2823c547d94d2fdf462d2aca449f254a199d49')
REQUEST = '266b20d2dc23b39a90c8ad5c1fce041c2153c6debb684543799d1877075c94dc'
IDENT = '6455c7af60d74b807be6ce1abc6daa95d779a2e7130547a098facac5fe018dd5'
FINAL = '24d404902f32cc89ba7120e846bd0a8869d0bb644074a2139675246d3f88eecc'
FINAL_Q = '5f69bcbc68135813e291eed1e29d3ac06769d08f0e124be5ff9140ff95b74b6a'
RAY = 'r860_new_physical_meridian_height_and_two_radial_jets'
WORLD = 'r860_literal_full_world_and_complete_target'
OBS = 'r860_all_ordinary_physical_rows_and_finite_whole_shell_observation'
GEOM = 'r860_complete_two_material_meshes_and_all_geometric_queries'
COMMON = {RAY, 'r860_actual_full_odd_angle_two_jet_tensor',
          'r860_directed_full_circle_material_clock_jacobian_and_two_widths',
          'r860_one_material_C2_world_tensor_with_two_hard_spectral_caps',
          'r860_actual_second_lattice_material_projection_debit',
          'r860_true_hard_two_circle_spectral_endpoint_correction',
          'r860_both_C2_corrected_tensors_full_same_material_transfer',
          'r860_complete_true_positive_mother_cell_mass', 'r860_true_positive_raw_point_and_integral',
          'r860_joint_actual_material_and_two_cap_world_lattice',
          'r860_all_actual_cartesian_and_material_directions',
          'r860_fixed_core_marked_body_and_true_mesh_connectivity',
          'r860_complete_true_iteration_and_all_acceptance_tests'}


def check_parent(z, pre):
    root = pre + 'original-r855/'
    memo = json.loads(z.read(root + 'r860-parent.json'))
    raw = z.read(root + 'r855-original.zip')
    require(memo['official'] == ORIGIN and memo['source_identity'] == R855_ID and
            len(raw) == ORIGIN['artifact_bytes'] and sha(raw) == ORIGIN['artifact_sha256'] and
            memo['original_scientific_units'] == 33 and memo['events'] == {'start':34,'saved':33,'failed':1},
            'different original R855 run, whole archive or fee frontier')
    with zipfile.ZipFile(io.BytesIO(raw)) as parent:
        seen = set(); files = set()
        for name, pin in memo['inventory'].items():
            inf = parent.getinfo(pin['archive_name'])
            require(safe(inf) not in seen, 'duplicate original R855 member')
            seen.add(inf.filename)
            b = parent.read(inf)
            require(b == z.read(root + 'native/' + name) and
                    pin['bytes'] == len(b) and pin['CRC32'] == inf.CRC and pin['sha256'] == sha(b),
                    'R855 native copy differs from the original paid archive')
            files.add(name)
        require(len(files) == 38 and seen == {i.filename for i in parent.infolist() if not i.is_dir()},
                'incomplete original failed-run archive')
    require(memo['actual_cut']['native_pin'] == memo['inventory'][memo['actual_cut']['unit']] and
            memo['original_scientific_seconds'] == 3.711745960999991, 'different original cut or cost')
    return memo


def journal(raw):
    saved = {}; start = Counter(); finish = Counter(); fees = defaultdict(lambda:dict(count=0,seconds=0.))
    total = 0.
    for line in raw.splitlines():
        row=json.loads(line); k=row['kind']; evt=row['event']
        name=k+'-'+sha(plain([IDENT,k,row['key']]).encode())+'.npz'
        require(row['run']=='46245214150-1' and evt in ('start','saved'), 'different natural run or unexpected cost event')
        if evt=='start':
            start[name]+=1
            continue
        require(row['file']==name and name not in saved and np.isfinite(row['seconds']) and row['seconds']>=0,
                'original R860 journal does not identify a unique paid file')
        finish[name]+=1; saved[name]=row
        fees[k]['count']+=1; fees[k]['seconds']+=row['seconds']; total+=row['seconds']
    require(start==finish and len(saved)==3904 and total==204.4163267610004,
            'different original R860 paid objects or sequential science accumulation')
    return saved,dict(fees),total


def check_state(z,pre,request,config,parent):
    raw=z.read(pre+'final.json')
    require(raw.endswith(b'\n') and len(raw)==51594 and sha(raw[:-1])==FINAL,
            'native final differs from the complete natural endpoint')
    end=json.loads(raw); actual=end['actual']; hist=actual['history']; q=actual['q']
    ident=json.loads(z.read(pre+'input-identity.json'))
    require(sha(plain(ident).encode())==end['identity']==actual['identity']==IDENT and
            ident['source']==request['scope']['scientific_bindings'] and ident['config']==config and
            ident['source_R855']==R855_ID and ident['mother']==parent['actual_cut']['original_float64_hex'] and
            ident['original_archive']==ORIGIN['artifact_sha256'] and
            ident['original_cut']==parent['actual_cut']['native_pin']['sha256'], 'different original material or input')
    require(json.loads(z.read(pre+'continuation.json'))==actual and len(hist)==3 and
            end['kind']=='complete_nonrepeated_three_space_schedule' and end['error'] is None and end['next'] is None and
            actual['accepted']==14 and actual['fixed_design'] is None and end['material_selected'] is None and
            end['paid_total']==3904 and end['failed_domains']==0 and end['original_fee']==parent['original_scientific_seconds']
            and end['original_33_separate'] and not end['finite_two_lattice_goal'] and not end['certified_entire_closed_shell'],
            'different schedule, charges or shell qualification')
    require([a['q']['shape'] for a in hist]==[[81],[197],[439]] and
            [sum(r['reason']=='both_actual_fields_accepted' for r in a['records']) for a in hist]==[6,7,1] and
            hist[-1]['stop']=='actual_full_differential_verification_failed' and f64(q)==hist[-1]['q'] and
            hist[-1]['q']['sha256']==FINAL_Q, 'different final coefficients, acceptances or independent check')
    return end


def scan(z,root,request,config):
    infos=z.infolist(); names=[safe(i) for i in infos]
    require(len(names)==len(set(names)), 'ambiguous original ZIP names')
    ns=set(names)
    roots=[n[:-len('continuation.json')] for n in names if n.rsplit('/',1)[-1]=='continuation.json']
    roots=[p for p in roots if {p+'original-r855/r860-parent.json',p+'final.json',p+'cost.jsonl',p+'input-identity.json'}<=ns]
    require(len(roots)==1,'ambiguous original R860 state root')
    pre=roots[0]; parent=check_parent(z,pre); end=check_state(z,pre,request,config,parent)
    saved,fees,total=journal(z.read(pre+'cost.jsonl'))
    hist=end['actual']['history']; curr=hist[-1]; qid=curr['q']; shape=f64(end['actual']['q'][:-curr['design_count']])
    regular=curr['last']; inv={}; selected={}; got=set(); rays={}; observations=[]; count=Counter()
    for inf in sorted(infos,key=lambda k:k.header_offset):
        name=inf.filename
        if inf.is_dir():
            inv[name]=dict(bytes=0,directory=True,crc32=inf.CRC)
            continue
        rel=name[len(pre):] if name.startswith(pre) else None
        is_unit=rel is not None and rel.startswith('units/')
        row=None
        if is_unit:
            short=rel[len('units/'):]
            require('/' not in short and short in saved,'unexpected R860 native unit '+str(rel))
            row=saved[short]; got.add(short)
        kind='' if row is None else row['kind']; key=None if row is None else row['key']
        retain=(not is_unit or kind in COMMON or (kind in (WORLD,OBS) and key[-1]==qid)
                or (kind==GEOM and key[-2]==shape))
        out=root/rel if retain and rel is not None else None
        digest=hashlib.sha256(); size=0
        with tempfile.SpooledTemporaryFile(max_size=2**20,dir=root.parent) as spool:
            with z.open(inf) as stream:
                for data in iter(lambda:stream.read(2**20),b''):
                    spool.write(data);digest.update(data);size+=len(data)
            require(size==inf.file_size,'incomplete original ZIP member')
            rec=dict(bytes=size,sha256=digest.hexdigest(),crc32=inf.CRC); inv[name]=rec
            if row is not None:
                meta=getmeta(spool)
                require(meta['kind']==kind and meta['id']==IDENT and meta['key']==key and meta['run']==row['run']
                        and meta['seconds']==row['seconds'] and size==row['bytes'], 'native metadata differs from paid row '+rel)
                if retain:
                    selected[rel]=dict(kind=kind,key=key,**rec);count[kind]+=1
                    if kind==RAY:
                        r=meta['data']['record']; n=key[3]; j=key[-1]
                        require(n==config['raw_angular'] and 0<=j<n and j not in rays and np.isfinite(r['root'])
                                and key[1]==IDENT and key[-2]==[float.fromhex(h) for h in parent['actual_cut']['original_float64_hex']],
                                'different original physical ray or donor')
                        rays[j]=dict(member=rel,member_sha256=rec['sha256'],original_key=key,root=r['root'],sigma=r['sigma'])
                    if kind==OBS:
                        observations.append(meta['data']['summary'])
            if out is not None:
                out.parent.mkdir(parents=True,exist_ok=True);spool.seek(0)
                with out.open('xb') as f:shutil.copyfileobj(spool,f,2**20)
    require(got==saved.keys() and all(count[k]>0 for k in COMMON) and count[WORLD]==count[OBS]==count[GEOM]==2,
            'missing final world, geometry, raw ray or original unit')
    require({plain(r) for r in observations}=={plain(v['summary']) for v in regular} and
            sorted(rays)==list(range(config['raw_angular'])),'different actual two-grid readout or missing physical meridian')
    i=(config['raw_angular']+2)//4
    axes={'high':rays[0],'nearest_original_to_low':rays[i]}
    pin=lambda n:inv[pre+n]
    report=dict(source=SOURCE,native_root=pre,members=len(inv),expanded_bytes=sum(k['bytes'] for k in inv.values()),
                input_fingerprint=IDENT,paid_total=len(saved),original_scientific_seconds=total,
                original_archive_io_seconds=end['archive_io_this_run'],original_wall_seconds=end['wall'],cost_by_kind=fees,
                previous_33=dict(identity=R855_ID,complete_zip=ORIGIN,events=parent['events'],fee=end['original_fee'],
                                 original_cut=parent['actual_cut'],provider=pin('original-r855/r860-parent.json')),
                native_final=pin('final.json'),continuation=pin('continuation.json'),identity=pin('input-identity.json'),
                native_cost=pin('cost.jsonl'),source_rays=count[RAY],axis_donors=axes,selected_by_kind=dict(count),
                actual_q=qid,accepted_per_space=[6,7,1],material_selected=None,terminal=True,next_unit=None,
                new_scientific_units=0,prior_log_reads=0)
    return inv,selected,report


def main():
    p=argparse.ArgumentParser();p.add_argument('--request',required=True,type=Path);p.add_argument('--out',required=True,type=Path)
    args=p.parse_args();raw=args.request.read_bytes();request=json.loads(raw)
    require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REPOSITORY','').lower()==REPO.lower()
            and sha(raw)==REQUEST and len(request['source_sha256'])==51,'different original request or execution context')
    cfgpath=request['common_parameters']['config'];cfgraw=Path(cfgpath).read_bytes()
    require(sha(cfgraw)==request['source_sha256'][cfgpath], 'different source configuration')
    tmp=args.out.with_name(args.out.name+'.receiving')
    require(not args.out.exists() and not tmp.exists(), 'existing transport destination')
    tmp.mkdir(parents=True);start=time.monotonic();zpath=tmp/'original.zip';transport=receive(SOURCE,zpath)
    root=tmp/'native-input';root.mkdir()
    with zipfile.ZipFile(zpath) as z:
        space(root,2**30+sum(i.file_size for i in z.infolist()))
        inv,sel,rep=scan(z,root,request,json.loads(cfgraw))
    for filename,data in [('all-original-member-inventory.json',inv),('selected-original-units.json',sel)]:
        literal=plain(data).encode()+b'\n';(root/filename).write_bytes(literal)
        rep[filename]=dict(bytes=len(literal),sha256=sha(literal))
    rep.update(transport=transport,request_sha256=REQUEST,seconds_for_administrative_io=time.monotonic()-start)
    literal=plain(rep).encode()+b'\n';(root/'complete-r860-natural-provider.json').write_bytes(literal)
    tmp.rename(args.out)
    print('R860_NATURAL_COMPLETE_METADATA',plain(dict(provider_bytes=len(literal),provider_sha256=sha(literal),
          complete_original=SOURCE,actual_q=rep['actual_q'],original_units=rep['paid_total'],original_33=rep['previous_33']['events'],
          original_native_final=rep['native_final'],native_cost=rep['native_cost'],axis_donors=rep['axis_donors'],
          inventory=rep['all-original-member-inventory.json'],selected=len(sel),transport=transport,new_science=0)),flush=True)


if __name__=='__main__':
    main()
