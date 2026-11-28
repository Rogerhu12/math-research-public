"""Recover exact R766 scalar rows from its naturally completed ZIP; compute no old material field."""
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import scipy
from r748_nested_true_material_height import grid_edges
from r766_gauss_codazzi_material_frame import knots,stepnodes
from r767_integrated_material_rows import digest


GC_ID='517ecfb0febef2ce8af9af0a2ab57634aca60c4fecaa39774ba70a311470440d'
GC_HEAD='f7a6fc2e465e67683cfdffbc7a2f9800b9d5f6ed'
GC_ZIP='fb0b482345f7c0ab6d3ebe7a4a387b0be81690926d891b134798a50cc83c4fe7'
GC_BYTES=1082406475
GC_KEYS=('m','mr','E','Ep','kap','kr','quot')


def original_grids(config):
    for stage in config['stages']:
        add=[*knots(stage['spans']),.085-.0045,.085,.085+.0045,.21-.0045,.21,.21+.0045,.083,.212,.1475]
        for detail in range(3):
            edges=grid_edges(config,stage,detail,add)
            order=config['radial_orders'][detail]
            x,_=np.polynomial.legendre.leggauss(order);points=[]
            for lo,hi in zip(edges,edges[1:]):
                y=(lo+hi)/2+(hi-lo)*x/2;points.extend((lo,*y))
            r=np.r_[points,edges[-1]]
            for rr in (r,np.sort(np.r_[r,(r[1:]+r[:-1])/2])) if detail==2 else (r,):
                yield rr
                yield from stepnodes(rr)[0]


def scalar_archive(root,book):
    def reopen():
        path=Path(root)/'r766-original.zip'
        if path.stat().st_size!=GC_BYTES:raise ValueError('Wrong full completed R766 archive size.')
        with path.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
        if actual!=GC_ZIP:raise ValueError('Wrong full completed R766 original ZIP.')
        tables={};read={};count=0
        with ZipFile(path) as z:
            files=z.namelist()
            if len(files)!=len(set(files)):raise ValueError('Duplicate member in the completed R766 archive.')
            matches=[n for n in files if Path(n).name=='ledger.json']
            if len(matches)!=1:raise ValueError('Original R766 paid ledger is ambiguous.')
            led=matches[0];raw=z.read(led);ledger=json.loads(raw);prefix=led[:-len('ledger.json')]
            if ledger['fingerprint']!=GC_ID or not any(str(x['id'])=='46185355810' and x['source']==GC_HEAD
                                                        for x in ledger['runs']):
                raise ValueError('Wrong run/head/fingerprint in original paid R766 ledger.')
            original=Path(__file__).resolve().parent.parent/'computations'/'r766-true-positive-curvature-GC-fixed-material-20261128.json'
            config=original.read_bytes()
            if hashlib.sha256(config).hexdigest()!='affbae44c4423a8d64264cb1f1e4278894c2eb7bcdbbb12376148eb8c7101367' or json.loads(config)!=ledger['semantic']['geometry']:
                raise ValueError('Different original completed scientific configuration.')
            if ledger['semantic']['runtime']!=[np.__version__,scipy.__version__]:
                raise ValueError('The original coordinate reconstruction must use its authenticated runtime.')
            units={k:v for k,v in ledger['kept'].items() if k.startswith('gc_material_')}
            if not units:raise ValueError('No original scalar material units.')
            for r in original_grids(ledger['semantic']['geometry']):
                key='gc_material_'+digest(r)
                if key in read:continue
                if key not in units:raise ValueError('Coordinates do not match an original R766 paid material key.')
                mem=prefix+key+'.npz';data=z.read(mem);size=len(data);sha=hashlib.sha256(data).hexdigest()
                if [size,sha]!=units[key]:raise ValueError('Corrupt original scalar member '+key)
                with np.load(io.BytesIO(data),allow_pickle=False) as obj:
                    desc=json.loads(obj['meta'].tobytes())
                    vals=[obj[desc[k]['@array']] for k in GC_KEYS]
                    if any(arr.shape!=r.shape for arr in vals):raise ValueError('Original scalar row dimension mismatch.')
                    for rr,v in zip(r,zip(*vals)):
                        t=tuple(float(z) for z in v)
                        if tables.setdefault(float(rr),t)!=t:raise ValueError('Two original scalar rows disagree.')
                read[key]=[mem,size,sha,len(r)];count+=len(r)
            if set(read)!=set(units):raise ValueError('Some original R766 coordinates have not been recovered.')
        book.counts['original_input_grid_reconstruction_operations']+=1
        book.counts['original_input_grid_coordinate_rows']+=count
        radii=np.asarray(sorted(tables));out=np.asarray([tables[t] for t in radii])
        return dict(r=radii,values=out,names=GC_KEYS,original_members=read,
                    original_ledger_bytes=len(raw),original_ledger_sha256=hashlib.sha256(raw).hexdigest(),
                    original_R766_run=46185355810,job=141103925234,head=GC_HEAD,
                    full_original_zip_sha256=GC_ZIP,original_coordinate_rows_reconstructed=count,
                    old_material_J_ODE_or_trial_replayed=0,
                    coordinate_description='Original coordinate-only grid arithmetic; every full float64 vector was hash-checked before use.')
    paid=book.once('r772_original_R766_whole_zip_scalar_table','source',reopen)
    if paid['full_original_zip_sha256']!=GC_ZIP:raise ValueError('Incorrect resumed source table.')
    return {float(r):tuple(v) for r,v in zip(paid['r'],paid['values'])}
