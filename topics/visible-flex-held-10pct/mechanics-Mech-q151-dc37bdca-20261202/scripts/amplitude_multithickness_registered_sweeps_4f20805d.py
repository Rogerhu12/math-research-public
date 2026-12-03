"""Stream a common physical rule once for all signed fields. Preserve per-h source Kabsch moments."""
from copy import copy
import json
from pathlib import Path
import time

import numpy as np

import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_source_B_registration_4f20805d as registration
import amplitude_source_field_bank_4f20805d as bank
from amplitude_multithickness_source_geometry_4f20805d import require


def write_npz(path,**values):
    tmp=path.with_suffix('.pending')
    with tmp.open('wb') as stream:
        np.savez_compressed(stream,**values)
    tmp.replace(path)


def save_cursor(out,contract,k,arrays,mom,previous):
    path=out/f'source_block_{k}.npz'
    write_npz(path,**arrays,moments=np.stack([registration.packed(v) for v in mom]))
    record=dict(contract=contract,blocks=k,file=path.name,sha256=radial.sha(path))
    radial.save(out/'cursor.json',record)
    if previous and previous['file']!=path.name:
        (out/previous['file']).unlink(missing_ok=True)
    return record


def raw_read(out,contract,q,points,deadline):
    out.mkdir(parents=True,exist_ok=True)
    names=sorted(points)
    keys=sorted({(radial.digest(points[n]['x']),points[n]['h']) for n in names})
    lookup={k:i for i,k in enumerate(keys)}
    fields={radial.digest(points[n]['x']):points[n]['x'] for n in names}
    by_x={k:[h for digest,h in keys if k==digest] for k in fields}
    arrays=dict(energy=np.zeros((len(keys),2)),peak=np.zeros((len(keys),3)),area=np.full(len(keys),np.inf),
                gradient=np.zeros((len(keys),q.shell.size)))
    moms=[registration.new_moments() for _ in keys]
    start=0
    previous=None
    cursor=out/'cursor.json'
    if cursor.exists():
        previous=json.loads(cursor.read_bytes())
        file=out/previous['file']
        require(previous['contract']==contract and file.name==f"source_block_{previous['blocks']}.npz" and
                radial.sha(file)==previous['sha256'],'Different signed partial physical sweep')
        with np.load(file,allow_pickle=False) as z:
            for key,target in arrays.items():
                value=z[key]
                require(value.shape==target.shape and value.dtype==target.dtype and np.isfinite(value).all(),
                        'Invalid restored source moment or gradient')
                target[:]=value
            require(z['moments'].shape==(len(keys),27),'Invalid registration count')
            moms=[registration.restored(v) for v in z['moments']]
        start=previous['blocks']
    total=328 if q.rule.meta['order']==3 else 556
    require(0<=start<=total,'Wrong source block range')
    validation,_=bank.calibrate(out,q.shell,q.rule,contract,fields,by_x)
    if start<total:
        if q.cached is None:
            seq=radial.SplitQuadrature(q.shell,bank.RemainingRule(q.rule,start),False).blocks()
        else:
            import itertools
            seq=itertools.islice(q.blocks(),start,None)
        count=start
        for count,(block,jac,sign) in enumerate(seq,start+1):
            reference=registration.reference_B(block,verify=count in (1,total))
            for digest,x in fields.items():
                y=block.jets(x)
                view=copy(block)
                view.jets=lambda _,j=y:j
                for h,E,peaks,area,g in bank.coefficients(view,x,by_x[digest],jac,sign):
                    i=lookup[digest,h]
                    arrays['energy'][i]+=E
                    arrays['peak'][i]=np.maximum(arrays['peak'][i],peaks)
                    arrays['area'][i]=min(arrays['area'][i],area)
                    arrays['gradient'][i]+=g
                    registration.update(moms[i],reference,y[0],block.s.weights)
            if count%8==0 or count==total or time.monotonic()>=deadline:
                previous=save_cursor(out,contract,count,arrays,moms,previous)
                if count<total and time.monotonic()>=deadline:
                    raise TimeoutError('Saved multi-field source and registration moments at block '+str(count))
        require(count==total,'Incomplete signed radial source sweep')
    rows={}
    for name in names:
        e=points[name]
        key=radial.digest(e['x']),e['h']
        i=lookup[key]
        em,eb=arrays['energy'][i]
        mid,ex,inside=arrays['peak'][i]
        rows[name]=dict(identity=key[0],gradient=arrays['gradient'][i],observables=dict(
            membrane_J=float(em),bending_J=float(eb),total_J=float(em+eb),quadrature_mid_abs=float(mid),
            quadrature_exterior_abs=float(ex),quadrature_interior_abs=float(inside),
            maximum_surface_abs=float(max(ex,inside)),min_area_ratio=float(arrays['area'][i]),
            **moms[i].result()))
    radial.save(out/'sweep.json',dict(contract=contract,rule=q.rule.meta,blocks=total,resumed_from=start,
        number_physical_fields=len(fields),distinct_field_thickness_pairs=len(keys),
        first_block_validation=validation,stage_equilibrium_solves=0))
    return rows


class MaterialRule(radial.SplitQuadrature):
    """Reuse one source bank and change only the exact material moduli and signed thickness."""
    def __init__(self,shared,model):
        self.shared,self.shell,self.rule=shared,model,shared.rule
        self.good_registration=None
        self.tracking=None

    def blocks(self):
        for block,jac,sign in self.shared.blocks():
            b=copy(block)
            b.h,b.Cm,b.Cb=self.shell.h,self.shell.Cm,self.shell.Cb
            if self.tracking is not None:
                x,m=self.tracking
                y=b.jets(x)
                b.jets=lambda _,j=y:j
                ref=registration.reference_B(b,verify=(m.blocks==0))
                registration.update(m,ref,y[0],b.s.weights)
            yield b,jac,sign

    def evaluate(self,x,probes=()):
        self.tracking=(x,registration.new_moments())
        try:
            obs,g,hv=super().evaluate(x,probes)
            require(self.tracking[1].blocks==328,'Incomplete G3 B-registration source sweep')
            self.good_registration=(radial.digest(x),self.tracking[1].result())
            return obs,g,hv
        finally:
            self.tracking=None
