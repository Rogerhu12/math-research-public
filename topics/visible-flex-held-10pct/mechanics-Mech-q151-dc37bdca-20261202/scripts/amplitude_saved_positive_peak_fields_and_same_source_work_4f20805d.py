"""Recover only selected, same-field positive controls from the original fixed-amplitude paths."""
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import hashlib
import inspect
import json
from types import SimpleNamespace

import numpy as np

import amplitude_H020_fixed30_preserved_curve_fields_4f20805d as inputs
import amplitude_H010_H020_registered_wall_shared_material_sources_4f20805d as sweep

shared=inputs.shared
require,radial=shared.require,shared.radial


def content(z,name,stamp):
    data=z.read(name)
    require(len(data)==stamp['bytes'] and hashlib.sha256(data).hexdigest()==stamp['sha256'],
            'Different preserved original member '+name)
    return data


def recover(a,p,tmp):
    source=inputs.document(a,p['preservation_summary'])
    require(source['complete'] and source['actual_fields']==source['original_routes']==625 and
            source['new_equilibria']==source['new_integrations']==0,'Different preserved source fields')
    target={(r['degree'],r['i']):r for r in p['controls']}
    require(len(target)==len(p['controls']),'Duplicate requested peak control')
    archive=tmp/'selected_original_peak_fields.zip'
    shared.received.source.archive_download(p['preserved_archive'],archive)
    fields,records={},{}
    try:
        with ZipFile(archive) as z:
            for group in source['archives']:
                shard=group['shard']
                chosen=[s for s in shard['source_indices'] if any(
                    r['index']==s and r['archive']==group['archive'] for r in target.values())]
                if not chosen:continue
                raw=content(z,shard['numerical'],shard)
                with np.load(BytesIO(raw),allow_pickle=False) as saved:
                    for spec in chosen:
                        owner_rows=json.loads(content(z,spec['path'],spec))
                        for row in owner_rows:
                            key=(row['degree'],row['i'])
                            if key not in target or row['body']!=p['body']:continue
                            reg=target[key]
                            if reg['index']!=spec:continue
                            j=row['shard_row']
                            seq=100*key[0]+key[1]
                            x=saved['x'][j].copy()
                            require(seq not in fields and str(saved['body'][j])==p['body'] and
                                    int(saved['degree'][j])==key[0] and int(saved['control_index'][j])==key[1]
                                    and x.shape==(2985,) and np.isfinite(x).all() and
                                    radial.digest(x)==reg['x']==row['x_sha256']==str(saved['field_sha256'][j]),
                                    'Different original peak field')
                            doc=inputs.document(a,reg['doc'])
                            require(reg['doc']['sha256']==row['point_sha256'] and doc['size']==p['size'] and
                                    doc['degree']==key[0] and doc['index']==key[1] and doc['scale']==p['scale'] and
                                    doc['h_mm']==p['h_mm'] and doc['n_coeff']==2985 and doc['G3_status']=='G3_assessed'
                                    and doc['control']['degree']==key[0] and doc['field']['x_sha256']==reg['x']
                                    and doc['field']['member']==row['state_member'] and doc['field']['npz_sha256']==row['state_member_sha256']
                                    and doc['source_stationarity_both'] and doc['chain_source_qualified'] and
                                    abs(doc['control']['target_mm']-p['C0_mm']*(1-key[1]/24.))<1e-10 and
                                    abs(doc['control']['target_mm']-row['C_mm'])<1e-8,'Different source, dimension or amplitude')
                            parent=doc['actual_previous_parent']
                            require((key[1]==0 and parent['kind']=='own_actual_from_full_native' and
                                     parent['field']['angle_deg']==key[0]) or
                                    (key[1]>0 and parent['field']['x_sha256']==row['preceding_csv_x_sha256']==reg['ancestor']),
                                    'Different branch parent')
                            grads={}
                            obs={}
                            for tag,count in (('G3',328),('G5',556)):
                                ids=np.flatnonzero(saved[tag+'_indices']==j)
                                owner=row[tag]
                                require(len(ids)==int(owner is not None),'Different original gradient coverage')
                                if owner is not None:
                                    g=saved[tag+'_gradients'][ids[0]].copy()
                                    require(owner['blocks']==count and g.shape==(2985,) and np.isfinite(g).all() and
                                            radial.digest(g)==owner['gradient_sha256'],'Different full source gradient')
                                    grads[tag]=g
                                values=dict(doc[tag])
                                values['maximum_surface_abs']=max(values['quadrature_exterior_abs'],values['quadrature_interior_abs'])
                                obs[tag]=values
                            require('G5' in grads,'Missing preserved G5 array')
                            fields[seq]=dict(x=x,gradients=grads,controls=doc['control'],source=obs)
                            records[seq]=dict(**row,original_document=reg['doc'],original_parent=parent)
        require(len(fields)==len(target),'Missing requested original control')
    finally:
        archive.unlink(missing_ok=True)
    return fields,records


def evaluate(a,p,old,frame,rule,fields,records,contract):
    source=inspect.getsource(sweep.evaluate)
    anchor="p['h_mm'] in (.1,.2)"
    require(source.count(anchor)==1,'Different original sweep')
    code=source.replace(anchor,"(p['body'],p['size'],old.scale,p['h_mm']) in allowed")
    namespace=dict(sweep.evaluate.__globals__,inputs=SimpleNamespace(TARGETS=tuple(sorted(fields))),
                   allowed=(('H040','H150',1.,.4),('H080','H150',1.,.8),('D060','D150',.8268001397202,.6),
                            ('H060','H150',1.,.6)))
    exec(compile(code,sweep.__file__,'exec'),namespace)
    return namespace['evaluate'](a,p,old,frame,rule,fields,records,contract)
