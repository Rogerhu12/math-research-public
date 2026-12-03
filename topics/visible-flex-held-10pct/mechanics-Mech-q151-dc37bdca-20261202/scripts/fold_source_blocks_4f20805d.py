"""Resume a source-rule fold integral from independently hashed radial-block sums."""
import hashlib
import json
import os
from pathlib import Path
import tempfile
import time

import numpy as np

from amplitude_radial_equilibrium_4f20805d import SplitQuadrature,digest,sha
from amplitude_radial_finish_4f20805d import ChartBlock
from fold_source_checkpoint_4f20805d import atomic_json,check,sync_dir


def shard(folder,row):
    checksum=row['sha256']
    name=checksum+'.npz'
    check(len(checksum)==64 and all(c in '0123456789abcdef' for c in checksum) and row['file']==name,
          'Unexpected block shard name')
    path=folder/name
    check(not path.is_symlink(),'Source-block shard must be a regular artifact file')
    return path


def spans(rule):
    result=[]
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            size=len(rule.axes[chart][0])
            for i in range(0,size,16):
                result.append((chart,side,slice(i,min(i+16,size))))
    return result


def tiles(q,phase,x,vectors,acc,guard,update):
    """At most 32 completed blocks are repeated after a hard interruption."""
    begun=time.monotonic()
    geometry_seconds=operator_seconds=checkpoint_seconds=0.
    terms=spans(q.rule)
    contract=dict(source=q.fold_source_contract,material=q.rule.meta,h_mm=q.shell.h,x_sha256=digest(x),
                  directions=[digest(v) for v in vectors],phase=phase,blocks=len(terms))
    sig=hashlib.sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
    folder=q.fold_output/'states'/'blocks'/phase
    folder.mkdir(parents=True,exist_ok=True)
    pointer=folder/'index.json'
    records=[]
    if phase in q.fold_external:
        external,expected=q.fold_external[phase]
        check(sha(external)==expected,'Source-block index differs from the supplied SHA')
        records.append(external)
    if pointer.is_file():
        records.append(pointer)
    first=0
    origin=None
    for record in records:
        saved=json.loads(record.read_bytes())
        if saved.get('contract_sha256')!=sig:
            q.fold_skipped_indices.append(dict(phase=phase,available_contract=saved.get('contract_sha256'),
                   requested_contract=sig,requested_field=digest(x),processed=saved.get('completed')))
            continue
        index=int(saved['completed'])
        check(0<=index<=len(terms),'Invalid completed tile count')
        if index<=first:
            continue
        recovered={}
        for key,parts in saved['members'].items():
            check(key in acc,'Unknown block accumulator')
            arr=np.zeros_like(acc[key])
            flat=arr.ravel()
            last=0
            for p in parts:
                member=shard(record.parent,p)
                check(sha(member)==p['sha256'] and p['start']==last and p['stop']<=len(flat),'Block shard failed its digest or layout')
                with np.load(member,allow_pickle=False) as z:
                    chunk=z['values']
                    check(chunk.shape==(p['stop']-p['start'],) and chunk.dtype==flat.dtype,'Block shard payload shape differs')
                    flat[p['start']:p['stop']]=chunk
                last=p['stop']
            check(last==flat.size,'Missing block accumulator slice')
            recovered[key]=arr
        check(set(recovered)==set(acc),'Incomplete source-block accumulator')
        acc.update(recovered)
        first=index
        origin=record
    restored_seconds=time.monotonic()-begun
    def timing(done,status):
        return dict(phase=phase,field_sha256=contract['x_sha256'],contract_sha256=sig,status=status,
            total_blocks=len(terms),restored_blocks=first,new_completed_blocks=done-first,
            elapsed_wall_seconds=time.monotonic()-begun,restore_and_setup_seconds=restored_seconds,
            new_block_geometry_seconds=geometry_seconds,new_block_operator_seconds=operator_seconds,
            checkpoint_seconds=checkpoint_seconds)
    def save_timing(done,status):
        sample=timing(done,status)
        if status=='in_progress':
            active=sample
        else:
            q.fold_cost_log.append(sample)
            active=None
        atomic_json(q.fold_output/'source_phase_times.json',dict(completed=q.fold_cost_log,active=active))
    def persist(done):
        nonlocal checkpoint_seconds
        checkpoint_start=time.monotonic()
        members={}
        # Shards remain private numerical artifacts. Every shard is below
        # 1.3 MB before compression at K25, K33 and K49.
        for key,arr in acc.items():
            parts=[]
            flat=np.ascontiguousarray(arr).ravel()
            stride=max(1,1_200_000//flat.dtype.itemsize)
            for i in range(0,flat.size,stride):
                z=flat[i:i+stride]
                with tempfile.NamedTemporaryFile(dir=folder,suffix='.tmp',delete=False) as f:
                    path=Path(f.name)
                    np.savez_compressed(f,values=z)
                    f.flush()
                    os.fsync(f.fileno())
                hashed=sha(path)
                target=folder/(hashed+'.npz')
                if target.is_file():
                    check(sha(target)==hashed,'Immutable block shard name has different contents')
                    path.unlink()
                else:
                    os.replace(path,target)
                parts.append(dict(file=target.name,sha256=hashed,start=i,stop=i+len(z)))
            members[key]=parts
        sync_dir(folder)
        prior=json.loads(pointer.read_bytes()) if pointer.is_file() else None
        previous_members=(prior or {}).get('members',{})
        atomic_json(pointer,dict(schema='q151-source-fold-blocks-v1',contract_sha256=sig,phase=phase,
                    completed=done,total=len(terms),members=members,previous_members=previous_members))
        save_block_manifest(q.fold_output)
        # Only files owned by the prior two decoded manifests are eligible.
        # The immediately prior complete generation is kept after each switch.
        older=(prior or {}).get('previous_members',{})
        keep={r['file'] for group in (members,previous_members) for parts in group.values() for r in parts}
        for parts in older.values():
            for row in parts:
                candidate=shard(folder,row)
                if candidate.name not in keep and candidate.is_file() and sha(candidate)==row['sha256']:
                    candidate.unlink()
        checkpoint_seconds+=time.monotonic()-checkpoint_start
        save_timing(done,'in_progress')
    if first and origin is not None and origin.resolve()!=pointer.resolve():
        persist(first)
    for i in range(first,len(terms)):
        try:
            guard()
        except TimeoutError:
            if i>first:
                persist(i)
            save_timing(i,'time_budget')
            raise
        chart,side,part=terms[i]
        started=time.monotonic()
        q1=SplitQuadrature(q.shell,ChartBlock(q.rule,chart,side,part),False)
        (block,j0,sign),=list(q1.blocks())
        geometry_seconds+=time.monotonic()-started
        started=time.monotonic()
        update(acc,block,j0,sign,i)
        operator_seconds+=time.monotonic()-started
        if (i+1)%32==0 or i+1==len(terms):
            persist(i+1)
    save_timing(len(terms),'complete')
    q.fold_coverage[phase]=dict(contract_sha256=sig,resumed_blocks=first,completed_blocks=len(terms),
                                index_sha256=sha(pointer) if pointer.is_file() else None)
    return acc,len(terms)


def section_line(q,x,dx,steps,guard):
    acc=dict(energies=np.zeros(len(steps)),minarea=np.full(len(steps),np.inf))
    def update(saved,s,j0,_,i):
        y=s.jets(x)
        dy=s.basis.apply(dx)
        for j,step in enumerate(steps):
            _,jac,e,k=s.forms_at(y+step*dy)
            saved['energies'][j]+=s.s.invariant(e,s.Cm)[0].sum()+s.s.invariant(k,s.Cb)[0].sum()
            saved['minarea'][j]=min(saved['minarea'][j],float(np.min(jac/j0)))
    data,_=tiles(q,'line',x,(dx,steps),acc,guard,update)
    return data['energies'],data['minarea']


def source_gradient(q,x,guard):
    acc=dict(g=np.zeros_like(x))
    def update(saved,s,j0,sign,i):
        saved['g']+=s.energy_gradient(x)[1]
    data,_=tiles(q,'roundoff_gradient',x,(),acc,guard,update)
    return data['g']

def save_block_manifest(out):
    entries={}
    for name in ('full_section','line','directional_derivatives','roundoff_gradient','lowest_mode'):
        index=out/'states'/'blocks'/name/'index.json'
        if index.is_file():
            info=json.loads(index.read_bytes())
            entries[name]=dict(path=str(index.relative_to(out)),sha256=sha(index),
                contract_sha256=info['contract_sha256'],completed=info['completed'],total=info['total'])
    atomic_json(out/'source_block_receipts.json',dict(schema='q151-fold-block-bank-v1',indexes=entries))


def external_blocks(index,checksum):
    if index is None:
        return {}
    check(sha(index)==checksum,'External block receipt SHA differs')
    info=json.loads(index.read_bytes())
    if info.get('schema')=='q151-source-fold-blocks-v1':
        return {info['phase']:(index,checksum)}
    check(info.get('schema')=='q151-fold-block-bank-v1','Unknown block bank')
    out={}
    for phase,rec in info['indexes'].items():
        check(phase in ('full_section','line','directional_derivatives','roundoff_gradient','lowest_mode')
              and rec['path']==f'states/blocks/{phase}/index.json','Unexpected block-bank path')
        p=index.parent/rec['path']
        check(sha(p)==rec['sha256'],'External phase index SHA differs')
        out[phase]=(p,rec['sha256'])
    return out
