"""Recover actual same-material path parents and verified saved natural reference matrices."""
from copy import copy
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
import time

import numpy as np

import amplitude_multithickness_source_geometry_4f20805d as geometry
import amplitude_multithickness_registered_sweeps_4f20805d as sweeps
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_radial_equilibrium_4f20805d as radial
from fold_source_checkpoint_4f20805d import reference_probes
from q151_ritz import E, NU

require=geometry.require


def original(a,c,old,target,routes,tmp):
    archive=c['original']
    summary=geometry.load_signed(a.base,c['summary'],c['summary_sha256'])
    dataset=summary['artifact']
    require(str(summary['run'])==archive[0] and summary['case']==archive[1] and
        dataset['id']==archive[2] and dataset.get('sha256',dataset.get('advertised_sha256'))==archive[3]
        and summary['source_revision']==radial.REVISION and summary['h_mm']==c['h_mm']
        and summary['grid']==[48,128,17,5] and summary['n_coeff']==576,'Wrong original physical path')
    req=SimpleNamespace(base=a.base,archive=None,source=archive,kind='amplitude')
    document,receipt,manifest=radial.archive_source(req,tmp)
    doc=json.loads(document.read_bytes())
    info=doc['provenance']
    meta=[info[k] for k in ('input_sha256','script_sha256','parameter_sha256','settings','numpy')]
    signature=hashlib.sha256(json.dumps(meta,sort_keys=True).encode()).hexdigest()
    require(radial.sha(receipt)==c['run_receipt_sha256'] and manifest['source_sha']==radial.REVISION and
        radial.sha(document)==summary['source_sha256'][document.name] and signature==doc['checkpoint_signature'] and
        doc['size']==c['size'] and doc['scale']==c['scale']==target.scale and doc['h_mm']==c['h_mm'] and
        doc['kind']=='amplitude' and doc['raw_angles_deg']==list(old.angles) and doc['stationarity_gate']==radial.GATE
        and [doc[k] for k in ('nr','nt','K','M')]==[48,128,17,5] and abs(doc['C0_mm']-target.natural_C)<1e-10,
        'Original size, controls, material, quadrature or phase family differs')
    rows=radial.verified_rows(document,radial.choose_root(document.parent/'states',document,doc),doc,manifest)
    require(len(rows)==250,'Original five two-history paths are incomplete')
    selected={}
    native=geometry.material(old,c['h_mm'])
    for route in routes:
        degree=route['degree']
        history=route['history']
        indices=route['indices']
        require(history=='from-full' and degree in (30,45,60,90) and indices and
            indices==list(range(indices[0],indices[-1]+1)) and 0<=indices[0]<=indices[-1]<=23,
            'Expected consecutive signed nonzero amplitudes on a nontrivial from-full path')
        for i in indices:
            ordinal=50*[0,30,45,60,90].index(degree)+i
            item=rows[ordinal]
            measured=item['row']
            mm=target.natural_C*(24-i)/24
            require(item['group']==history and item['idx']==i and item['degree']==degree and measured['stationary']
                and abs(measured['target_mm']-mm)<1e-12,'Different actual fixed-amplitude datum')
            with np.load(item['path'],allow_pickle=False) as f:
                x=f['x'].copy()
            name=str(item['path'].relative_to(document.parent))
            official=manifest['outputs'][name]
            require(official['npy_raw_payload_sha256']['x.npy']==radial.digest(x)==item['x_sha256'] and
                official['sha256']==item['npz_sha256'],'Wrong physical source coefficient payload')
            row=dict(degree=float(degree),target_mm=measured['target_mm'])
            y,transport=nested.transfer(native,target,x,row)
            key=f"{c['case_label']}-a{degree}-i{i:02d}"
            require(key not in selected,'Duplicate requested amplitude')
            selected[key]=dict(x=y,h=c['h_mm'],row=row,case=c['case_label'],index=i,degree=degree,
                transfer=transport,source=dict(archive=archive,manifest_sha256=c['run_receipt_sha256'],
                history=history,index=i,ordinal=ordinal,angle_deg=degree,parent_x_sha256=item['parent'],
                x_sha256=item['x_sha256'],npz_sha256=item['npz_sha256'],member=name,
                path_sha256=radial.sha(document),checkpoint_signature=signature))
    return selected


def incoming(a,plan,c,route,tmp,model):
    """A nonzero first index has to follow its own already accepted signed previous L2 field."""
    i=route['indices'][0]
    if i==0:
        return None
    name=f"{c['case_label']}-a{route['degree']}-i{i-1:02d}"
    spec=plan['incoming'][name]
    members=[spec['document'],spec['field']['member']]
    folder,proof=spectrum.fetch_members(a,spec['producer'],members,tmp)
    require(proof['receipt_sha256']==spec['manifest_sha256'] and
        proof['members'][members[0]]==spec['document_sha256'] and
        proof['members'][members[1]]==spec['field']['npz_sha256'],'Different amplitude predecessor')
    v=json.loads((folder/members[0]).read_bytes())
    require(v['label']==name and v['field']==spec['field'] and v['source_stationarity_both'] and
        v['chain_source_qualified'] and v['degree']==route['degree'] and v['index']==i-1 and
        v['h_mm']==c['h_mm'] and v['scale']==c['scale'] and v['material_ring_q']==model.grid.q[model.rings].tolist()
        and v['n_coeff']==model.size and abs(v['control']['target_mm']-model.natural_C*(25-i)/24)<1e-12,
        'The recorded parent is not the true preceding amplitude, body or material')
    x=nested.checked_x(folder/members[1],v['field']['x_sha256'],v['node_contract'])
    return dict(x=x,field=v['field'],source_result_sha256=spec['document_sha256'],own_case=name)


def saved_metric(a,plan,oldcase,model,shared,numeric,structure,hs,tmp):
    s=plan['actual_natural_metric']
    run,attempt,case,_,_=s['producer'].split('/')
    rp=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json'
    require(radial.sha(rp)==s['manifest_sha256'],'Different official natural-matrix archive')
    manifest=json.loads(rp.read_bytes())
    prefix='reference_matrices/'+s['identity']+'/'
    names=[n for n in manifest['outputs'] if n.startswith(prefix)]
    docs=['source.json','natural_metric.json']
    folder,proof=spectrum.fetch_members(a,s['producer'],docs+names,tmp)
    require(all(proof['members'][n]==h for n,h in s['documents'].items()) and
            all(proof['members'][n]==manifest['outputs'][n]['sha256'] for n in names),
            'Wrong signed source metric documents or matrix shards')
    source=json.loads((folder/'source.json').read_bytes())
    require(source['physical_rule_structure']==structure and source['scale']==model.scale and
        source['material_ring_q']==model.grid.q[model.rings].tolist() and source['plan_sha256']==oldcase and
        all(radial.sha(Path(__file__).with_name(n))==digest for n,digest in source['operators'].items()),
        'The original rule, material ring, basis implementation or natural metric producer differs')
    packed=sweeps.take_metric(folder,s['identity'],model.size)
    require(packed is not None,'Source matrix shards are missing')
    matrices,audit=packed
    require(audit==json.loads((folder/'natural_metric.json').read_bytes()) and audit['source_blocks']==328,
            'A complete source natural matrix is required')
    if len(hs)==1:
        cm,cb=matrices['direct'],None
        require(audit['one_direct_thickness_mm']==hs[0] and audit['physical_matrix_sha256']==radial.digest(cm),
                'Different scale or thickness of the direct source metric')
    else:
        cm,cb=matrices['membrane'],matrices['bending']
        require(audit['component_sha256']==[radial.digest(cm),radial.digest(cb)],
                'Wrong actual membrane or bending reference operator')
    exact=numeric[0]==source['numerical_axes'][0]
    errors={}
    if not exact:
        # Cross-runner float axes may differ while the physical G3 rule agrees.
        # Check actual complete actions on three independent vectors. No source
        # matrix is assembled again. Preconditioning never replaces a physical residual gate.
        probes=reference_probes(model.size)
        choices=[(hs[0],cm)] if cb is None else [(h,h*cm+h**3*cb) for h in (min(hs),max(hs))]
        sums={h:np.zeros_like(probes) for h,_ in choices}
        zero=np.zeros(model.size)
        count=0
        for block,_,_ in shared.blocks():
            if time.monotonic()>=a.deadline:
                raise TimeoutError('Time limit during matrix portability actions')
            for h,_ in choices:
                physical=copy(block)
                physical.h=h
                physical.Cm,physical.Cb=E*h/(2*(1-NU**2)),E*h**3/(24*(1-NU**2))
                action=physical.hessian_action(zero)
                for j,v in enumerate(probes.T):
                    sums[h][:,j]+=action(v)
            count+=1
        require(count==328,'Incomplete physical natural HVP comparison')
        for h,H in choices:
            direct=sums[h]
            rel=np.linalg.norm(H@probes-direct,axis=0)/np.maximum(1.,np.linalg.norm(direct,axis=0))
            require(np.isfinite(rel).all() and max(rel)<=2e-8,'Saved source natural metric does not transfer')
            errors[str(h)]=rel.tolist()
    return cm,cb,dict(producer=s['producer'],manifest_sha256=s['manifest_sha256'],document_sha256=s['documents'],
        identity=s['identity'],square_matrix_sha256={k:radial.digest(v) for k,v in matrices.items()},
        original_numerical_axes=source['numerical_axes'],current_numerical_axes=numeric,
        exact_original_G3_layout=exact,portable_complete_natural_HVP_relative=errors,
        recovered_source_blocks=328,new_complete_natural_matrices_assembled=0,only_used_as_coordinate_metric=True)
