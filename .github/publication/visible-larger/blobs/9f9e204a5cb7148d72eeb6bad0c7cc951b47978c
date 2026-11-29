"""Finite §15 selection for the natural R930 closed-sphere scientific return."""
import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path

FAMILIES=('balanced-scalar','true-rim-transfer','transported-gram')
EXTREMA=('whole_gram','principal','inverse_normal_chord','tangent_intrusion','scalar',
        'signed_area_error','raw_cap_position','actual_cap_repair','held_support',
        'quotient_diameter','min_area')


def identity(p):
    h=sha256(); count=0
    with p.open('rb') as src:
        while True:
            block=src.read(1<<20)
            if not block:break
            h.update(block);count+=len(block)
    return dict(bytes=count,sha256=h.hexdigest())


def read(p):
    try:return json.loads(p.read_text()),None
    except (OSError,ValueError) as exc:return None,dict(type=type(exc).__name__,message=str(exc)[:280])


def select(row,keys):
    if not isinstance(row,dict):return None
    return {k:row[k] for k in keys if k in row}


def errors(rows):
    if rows is None:return None
    counts={};first={}
    for row in rows:
        if not isinstance(row,dict):continue
        if 'error' in row:
            v=row['error'];name=row.get('where','scientific_stage')
            text=str(v.get('message','') if isinstance(v,dict) else v);kind=v.get('type') if isinstance(v,dict) else None
            key=name+'/'+str(kind);counts[key]=counts.get(key,0)+1
            first.setdefault(key,dict(phase=row.get('phase'),message=text[:260]))
        elif isinstance(row.get('errors'),dict):
            for name,v in row['errors'].items():
                key=name+'/'+str(v).split(':',1)[0];counts[key]=counts.get(key,0)+1
                first.setdefault(key,dict(phase=row.get('phase'),message=str(v)[:260]))
    return dict(count=len(rows),by_failure=counts,first=first)


def physical(data):
    out=select(data,('requested','real_phases','driver_error','spatial_sixjet_max','temporal_sixjet_max'))
    if out is None:return None
    if 'extrema' in data:out['extrema']=select(data['extrema'],EXTREMA)
    if 'regions' in data:
        out['regions']=None if data['regions'] is None else {
            name:{k:(None if v is None else v[:2]) for k,v in row.items() if k in ('gram','principal')}
            for name,row in data['regions'].items() if isinstance(row,dict)}
    for key in ('phase_errors','independent_measurement_errors'):
        if key in data:out[key]=errors(data[key])
    if 'raw_phase_identities' in data:
        val=data['raw_phase_identities'];out['natural_whole_phase_reports']=None if val is None else len(val)
    for key in ('frozen_word','source_stage','spatial_comparisons','fixed_field_levels'):
        if key in data:out[key]=data[key]
    return out


def stage(p):
    out=dict(path=p.name,whole=identity(p))
    data,err=read(p)
    if err:return dict(**out,read_error=err)
    out.update(select(data,('stage','level','family','seed','point','finite_status')) or {})
    if 'validation' in data:out['validation']=physical(data['validation'])
    branches=data.get('branches')
    if 'branches' in data and branches is None:out['branch_returns']=None
    if isinstance(branches,list):
        ok=[v for v in branches if v.get('full_residual') is not None]
        bad=[(v.get('branch'),v['error']) for v in branches if 'error' in v]
        out['branch_returns']=dict(count=len(branches),returned=len(ok),
                complete_columns=sum(v.get('complete_columns',0) for v in ok),
                accepted_steps=sum(v.get('accepted',0) for v in ok),
                finite_line_rejections=sum(v.get('line_rejections',0) for v in ok),failures=bad)
        for key in ('scalar','rim','transported_gram','min_density'):
            vals=[(v['full_residual'][key],v['branch']) for v in ok if key in v['full_residual']]
            if vals:out['branch_returns'][key]=list((min if key=='min_density' else max)(vals))
    return out


def freeze(p):
    out=dict(path=p.name,whole=identity(p));d,e=read(p)
    if e:return dict(**out,read_error=e)
    out['physical']=physical(d);return out


def complete_ply(p):
    with gzip.open(p,'rb') as f:
        n=faces=None
        for _ in range(32):
            line=f.readline()
            if line.startswith(b'element vertex '):n=int(line.split()[-1])
            if line.startswith(b'element face '):faces=int(line.split()[-1])
            if line==b'end_header\n':break
        else:return False
        if n is None or faces is None:return False
        count=0
        while True:
            block=f.read(1<<20)
            if not block:break
            count+=len(block)
        return count==24*n+13*faces


def terminal_receipt(folder,terminated):
    p=folder/'closed-geometry-index.json'
    out={}
    if p.is_file():
        out['closed_geometry_index']=identity(p);d,e=read(p)
        if e:out['read_error']=e
        else:
            out['physical']=physical(d)
            for key in ('family','requested_mesh_times'):
                if key in d:out[key]=d[key]
    # A complete natural mesh remains real even when a later scalar/hull
    # postprocessor or an interleaved final index never returns.
    meshes=[]
    for f in sorted(folder.glob('closed-sphere-*.ply.gz')):
        name=f.name;clock=name[len('closed-sphere-'):-len('.ply.gz')]
        m=dict(file=name,phase=float(clock),whole=identity(f))
        rec=folder/('phase-'+clock+'.json')
        if rec.is_file():
            d,e=read(rec)
            if not e and 'mesh' in d:
                m['scientific_record']=select(d['mesh'],('bytes','sha256','vertices','faces','single_full_binary_ply'))
        record=m.get('scientific_record')
        confirmed=isinstance(record,dict) and record.get('sha256')==m['whole']['sha256'] and record.get('bytes')==m['whole']['bytes']
        if not confirmed and terminated:
            try:confirmed=complete_ply(f)
            except (ValueError,OSError,EOFError):confirmed=False
        if confirmed:meshes.append(m)
    if meshes or p.is_file():out['natural_meshes']=meshes
    phases=sorted(folder.glob('phase-*.json'))
    if phases:
        out['real_phase_files']=len(phases)
        # The complete index pins every natural whole phase report. If the
        # index has not returned, pin ordered file identities with one digest.
        seq=sha256()
        for f in phases:
            i=identity(f)
            seq.update(f'{f.name} {i["bytes"]} {i["sha256"]}\n'.encode())
        out['ordered_phase_identity_sha256']=seq.hexdigest()
    return out


def summarize(out_dir,terminal=False):
    out=Path(out_dir)
    result=dict(scope='R930 finite whole Cartesian and physical normal observations',
                families={})
    for family in FAMILIES:
        folder=out/family
        if not folder.is_dir():continue
        group=dict(stages={})
        for p in sorted(folder.glob('*-level-*-seed-*/stage.json')):
            group['stages'][p.parent.name]=stage(p)
        for p in sorted(folder.glob('fixed-level-*.json')):
            group.setdefault('independent_frozen_levels',{})[p.stem]=freeze(p)
        word=folder/'frozen-word.npy'
        if word.is_file():group['actual_frozen_word']=identity(word)
        ret=folder/'family-return.json'
        if ret.is_file():group['family_return']=identity(ret)
        if (folder/'terminal').is_dir():
            group['terminal']=terminal_receipt(folder/'terminal',terminal)
        if not terminal and len(group['stages'])>1:
            # Retain every natural stage identity on live receipts. The full
            # latest row exposes current extrema; the final table expands all.
            keys=list(group['stages'])
            for k in keys[:-1]:
                row=group['stages'][k]
                short=select(row,('whole','stage','level','seed','finite_status','point','read_error'))
                if isinstance(row.get('validation'),dict):
                    short['validation']=select(row['validation'],('requested','real_phases','extrema','phase_errors'))
                group['stages'][k]=short
        result['families'][family]=group
    final=out/'run116-return.json'
    if final.is_file():
        result['scientific_return']=identity(final);d,e=read(final)
        if e:result['return_read_error']=e
        elif isinstance(d,dict):
            result['family_failures']=[select(q,('family','scientific_failure')) for q in d.get('families',[])
                                       if isinstance(q,dict) and 'scientific_failure'in q]
    return result


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--out',required=True);ap.add_argument('--dest',required=True)
    ap.add_argument('--terminal',action='store_true');a=ap.parse_args()
    Path(a.dest).write_text(json.dumps(summarize(a.out,a.terminal),allow_nan=False,
                                      sort_keys=True,separators=(',',':'))+'\n')
