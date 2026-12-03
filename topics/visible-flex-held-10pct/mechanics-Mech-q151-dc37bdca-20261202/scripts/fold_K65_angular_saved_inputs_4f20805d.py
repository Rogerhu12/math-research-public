"""Recover the two physical K65/M5 source tangents and their original radial quadratures."""
from copy import copy
from itertools import product
import json
from pathlib import Path

import numpy as np
import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_radial_equilibrium_4f20805d as radial
import fold_source_center_4f20805d as fold
import fold_source_checkpoint_4f20805d as cp
from fold_theta256_saved_arrays_4f20805d import unpack
from q151_ritz import R

require=fold.require


def recover(a,p,tmp):
    parent=p['parent']
    run,att,case,_,_=parent['producer'].split('/')
    mp=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    require(radial.sha(mp)==parent['receipt_sha256'],'Original source-center manifest changed')
    mf=json.loads(mp.read_bytes())
    names=['rule_pair.json']
    for key,entry in p['stages'].items():
        db=key+'/states/blocks/full_section/'
        require(mf['outputs'][entry['field']]['npy_raw_payload_sha256']['x.npy']==parent['x_sha256'] and
                mf['outputs'][entry['index']]['sha256']==entry['index_sha256'] and
                mf['outputs'][key+'/progress.json']['sha256']==entry['progress_sha256'],'Different K65 source pointers')
        names.extend((key+'/progress.json',entry['field'],entry['index']))
    root,proof=spectrum.fetch_members(a,parent['producer'],names,tmp)
    pair=json.loads((root/'rule_pair.json').read_bytes())
    require(proof['receipt_sha256']==parent['receipt_sha256'] and proof['members']['rule_pair.json']==parent['rule_pair_sha256']
        and pair['critical_thickness_spatial_adjacent_2pct'] and pair['source_rule_center_qualified'],'Wrong original K65 center')
    result={}
    required=[]
    for label,entry in p['stages'].items():
        order=int(label[1:])
        doc=json.loads((root/(label+'/progress.json')).read_bytes())
        c=pair['centers'][label]
        xp=root/entry['field']
        x,m,e=cp.load_state(xp,entry['npz_sha256'],fold.SCHEMA,a.plan_sha)
        rec=json.loads((root/entry['index']).read_bytes())
        covered=m['source_block_coverage']['full_section']
        require(c['checkpoint_file']==entry['field']==label+'/'+doc['checkpoint_file'] and
            c['checkpoint_sha256']==doc['checkpoint_sha256']==entry['npz_sha256'] and
            m['x_sha256']==doc['x_sha256']==c['x_sha256']==parent['x_sha256'] and
            m['h_mm']==parent['h_mm'] and m['C_mm']==parent['C_mm'] and
            m['K']==65 and m['M']==5 and m['mode']=='fold' and m['angle_deg']==90 and m['order']==order and
            m['source_sha256']==fold.source_id(a,a.fold_plan) and len(x)==2160,'Different actual K65/M5 field')
        fold.trusted_parent(m)
        require(rec['phase']=='full_section' and rec['completed']==rec['total']==(328 if order==3 else 556) and
            covered['index_sha256']==entry['index_sha256'] and covered['contract_sha256']==rec['contract_sha256'] and
            covered['completed_blocks']==rec['completed'],'Incomplete final original physical tangent')
        for parts in rec['members'].values():
            required.extend(str(Path(entry['index']).parent/v['file']) for v in parts)
        result[order]=dict(x=x,m=m,e=e,index=root/entry['index'],receipt=dict(
            npz=entry['npz_sha256'],full_H_index=entry['index_sha256'],progress=entry['progress_sha256']))
    spectrum.fetch_members(a,parent['producer'],sorted(set(required)),tmp)
    for r in result.values():
        r['arrays']=unpack(r['index'],2160)
    return result


def nearby(z,radius=4):
    values=[float(z)]
    lo=hi=float(z)
    for _ in range(radius):
        lo=float(np.nextafter(lo,-np.inf))
        hi=float(np.nextafter(hi,np.inf))
        values.extend((lo,hi))
    return values


def polynomial(current,geom,source):
    """Identify the *signed* binary64 Gauss abscissae and weights; equality of continuous rules alone is insufficient."""
    order=source['order']
    cap=source['cap_panels']
    require(order in (3,5) and cap==(16 if order==3 else 32) and current.meta['order']==order and
        source['original_shoulder_knots_sha256']==radial.digest(geom.data['knots']) and
        source['u_sha256']==radial.digest(current.u) and source['angular_weights_sha256']==radial.digest(current.wu),
        'Source angular or radial partition changed')
    if current.meta==source:
        return current,dict(original_nodes_and_weights=True,recovered_Gauss_scalars=False)
    tq,tw=np.polynomial.legendre.leggauss(order)
    edges={'shoulder':np.asarray(geom.data['knots']),'cap':np.linspace(0.,R,cap+1)}
    def expand(edge,v,kind):
        width=np.diff(edge)[:,None]
        if kind=='q':
            return (edge[:-1,None]+width*(1+v)/2).ravel()
        return (width*v/2).ravel()
    arrays={}
    recovered={}
    for kind,vec in (('q',tq),('weights',tw)):
        stop=order//2
        v=vec[stop+1:] if kind=='q' else vec[stop:]
        capedge=edges['cap']
        for selected in product(*(nearby(value) for value in v)):
            pos=np.asarray(selected)
            candidate=np.r_[-pos[::-1],0.,pos] if kind=='q' else np.r_[pos[1:][::-1],pos]
            if radial.digest(expand(capedge,candidate,kind))==source['axes']['cap'][kind+'_sha256']:
                recovered[kind]=candidate
                break
        require(kind in recovered,'Cannot reproduce the signed cap Gauss coefficients '+kind)
    for name,edge in edges.items():
        rec=source['axes'][name]
        axes=tuple(expand(edge,recovered[k],k) for k in ('q','weights'))
        require(radial.digest(edge)==rec['edges_sha256'] and len(axes[0])==rec['nodes'] and
            radial.digest(axes[0])==rec['q_sha256'] and radial.digest(axes[1])==rec['weights_sha256'],
            'Cannot use an original Hessian on different physical nodes or weights')
        arrays[name]=axes
    exact=copy(current)
    exact.axes=arrays
    exact.meta=source
    return exact,dict(original_nodes_and_weights=True,recovered_Gauss_scalars=True,
                      Gauss_nodes=recovered['q'].tolist(),Gauss_weights=recovered['weights'].tolist())
