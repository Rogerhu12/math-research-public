"""Signed original 48-ring parents and thickness-separated natural Koiter metric for the L2 space."""
from copy import copy
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
import time

import numpy as np

import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_real_L1_to_L2_three_anchors_4f20805d as local
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent
from q151_ritz import E, NU


require = local.require


def load_signed(base, name, checksum):
    p = base / name
    require(radial.sha(p) == checksum, 'Different signed input: '+name)
    return json.loads(p.read_bytes())


def original_rows(a, case, tmp):
    native = case['original']
    summary = load_signed(a.base,case['summary'],case['summary_sha256'])
    archive = summary['artifact']
    require(str(summary['run']) == native[0] and summary['case'] == native[1] and
            archive['id'] == native[2] and archive.get('sha256',archive.get('advertised_sha256')) == native[3]
            and summary['source_revision'] == radial.REVISION and summary['h_mm'] == case['h_mm'] and
            summary['grid'] == [48,128,17,5] and summary['n_coeff'] == 576,
            'Wrong original geometry, material, space or producer')
    states = {}
    for kind, ordinal, group, degree, control in (
            ('amplitude',224,'from-full',90.,'zero90'),('cycle',6,'forward',30.,'well30')):
        spec = SimpleNamespace(base=a.base,archive=None,source=native,kind=kind)
        path,receipt,manifest = radial.archive_source(spec,tmp)
        doc = json.loads(path.read_bytes())
        info = doc['provenance']
        provenance = [info[k] for k in ('input_sha256','script_sha256','parameter_sha256','settings','numpy')]
        score = hashlib.sha256(json.dumps(provenance,sort_keys=True).encode()).hexdigest()
        require(radial.sha(receipt) == case['run_receipt_sha256'] and manifest['source_sha'] == radial.REVISION and
                radial.sha(path) == summary['source_sha256'][path.name] and
                score == doc['checkpoint_signature'] and doc['size'] == case['size'] and
                doc['h_mm'] == case['h_mm'] and doc['scale'] == case['scale'] and doc['kind'] == kind and
                doc['raw_angles_deg'] == list(np.arange(15.,180.,15.)) and doc['stationarity_gate'] == radial.GATE and
                [doc[k] for k in ('nr','nt','K','M')] == [48,128,17,5] and
                abs(doc['C0_mm']-summary['C0_mm']) < 1.e-10,'Signed original solution header differs')
        rows = radial.verified_rows(path,radial.choose_root(path.parent/'states',path,doc),doc,manifest)
        entry = rows[ordinal]
        row = entry['row']
        require(len(rows) == (250 if kind == 'amplitude' else 74) and
                entry['group'] == group and entry['degree'] == degree and row['stationary'] and
                (abs(row['target_mm']) < 1.e-12 if kind == 'amplitude' else row['target_mm'] is None),
                'Original selection or controls differ')
        with np.load(entry['path'],allow_pickle=False) as z:
            x = z['x'].copy()
        require(radial.digest(x) == entry['x_sha256'] and x.shape == (576,),
                'Original numeric payload differs')
        states[control] = (row,x,dict(original=case['original'],receipt_sha256=case['run_receipt_sha256'],
            path_sha256=radial.sha(path),history=group,ordinal=ordinal,kind=kind,index=entry['idx'],
            npz_sha256=entry['npz_sha256'],x_sha256=entry['x_sha256'],parent_x_sha256=entry['parent'],
            checkpoint_signature=score))
    return states


def hierarchy(a,p):
    shape = load_signed(a.base,p['basis_plan'],p['basis_plan_sha256'])
    material = load_signed(a.base,p['geometry_parameters'],p['geometry_parameters_sha256'])
    for f,checksum in shape['material'].items():
        require(radial.sha(a.cache/f)==checksum,'Wrong geometric material '+f)
    first = p['cases'][0]
    scale = 1. if first['size']=='H150' else material['D150_over_H150']
    for case in p['cases']:
        require(case['scale']==scale and case['size']==first['size'],
                'Only identical geometric size and scale can share the source traversal')
    old = radial.FreeShell(a.cache,48,128,17,5,first['h_mm'],scale=scale,
                           angles=np.arange(15.,180.,15.),grid_dir=a.grid_dir)
    old._geom = radial.Q151Geometry.from_cache(a.cache)
    standard = nested.nested_shell(old,57)
    lower = local.mer.build(standard,shape['parent_knots'])
    model,basis = local.deeper.build(lower,np.asarray(shape['target_extra_positive_q']))
    require(old.size==576 and model.size==2985 and
            old.grid.q[old.rings].tolist()==shape['original_control_ring_q'] and
            model.grid.q[model.rings].tolist()==shape['original_control_ring_q'],
            'Different genuine native material positions or nested space')
    return old,lower,model,basis


def material(shell,h,*,membrane=True,bending=True):
    require(np.isfinite(h) and h>0,'Positive physical thickness required')
    new=copy(shell)
    new.s=copy(shell.s)
    new.h=float(h)
    new.Cm=new.s.Cm=E*h/(2*(1-NU**2)) if membrane else 0.
    new.Cb=new.s.Cb=E*h**3/(24*(1-NU**2)) if bending else 0.
    new.s._last=new._reference=None
    # A sampled LocalShell recursively asks its parent for geometry/carriers.
    # Its correct material is required even by direct physical trace readers.
    if hasattr(shell,'parent'):
        new.parent=material(shell.parent,h,membrane=membrane,bending=bending)
    return new


def natural_components(a,model,q,thicknesses,signature):
    """Integrate the two constitutive parts once on each natural source block."""
    t0=time.monotonic()
    n=model.size
    x=np.zeros(n)
    probe=np.sin(.63*np.arange(1,n+1))
    probe/=np.linalg.norm(probe)
    gm=np.zeros((n,n))
    gb=np.zeros_like(gm)
    worst={h:0. for h in thicknesses}
    skew={}
    blocks=0
    for block,_,_ in q.blocks():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Natural reference construction paused before new equilibria')
        # Set coefficients on a block copy. Its s supplies the reference
        # forms and quadrature weights independently of thickness.
        bm=copy(block)
        bb=copy(block)
        bm.Cm,bm.Cb=E/(2*(1-NU**2)),0.
        bb.Cm,bb.Cb=0.,E/(24*(1-NU**2))
        hm=cartesian_tangent(bm,x)
        hb=cartesian_tangent(bb,x)
        mv,bv=hm@probe,hb@probe
        for h in thicknesses:
            physical=copy(block)
            physical.h=h
            physical.Cm,physical.Cb=h*bm.Cm,h**3*bb.Cb
            direct=physical.hessian_action(x)(probe)
            err=np.linalg.norm(h*mv+h**3*bv-direct)/max(1.,np.linalg.norm(direct))
            require(np.isfinite(err) and err<=2.e-8,'Separate material tangents failed the original physical HVP')
            worst[h]=max(worst[h],float(err))
        gm+=hm
        gb+=hb
        blocks+=1
    require(blocks==328,'Incomplete original G3 source natural metric')
    for label,H in (('membrane',gm),('bending',gb)):
        skew[label]=float(np.linalg.norm(H-H.T)/np.linalg.norm(H))
        require(skew[label]<=1.e-7,'Asymmetric '+label+' natural metric')
        H[:]=(H+H.T)*.5
    return gm,gb,dict(contract=signature,source_rule=q.rule.meta,source_blocks=blocks,n_coeff=n,
        components=['membrane_per_h','bending_per_h3'],component_skew=skew,
        component_sha256=[radial.digest(gm),radial.digest(gb)],maximum_natural_block_HVP_relative=worst,
        elapsed_s=time.monotonic()-t0,used_as_metric_only=True)
