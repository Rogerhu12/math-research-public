"""Select a common step using actual Cartesian seam vectors on both sides.

Frames and norms in this finite objective are frozen at the bound primal point.
They are weights for selecting trial words, not bridge or metric certificates.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from joint_full_shape_axis_model import fit


def load(path):
    return json.loads(path.read_bytes())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build(cap,cap_space,shoulder,shoulder_space,manifest):
    raw=cap['identity']['canonical_curve']
    assert raw==cap_space['identity']['canonical_curve']==shoulder['binding']['raw']==manifest['identity']['binding']['raw']
    assert cap['identity']['field_file']==cap_space['identity']['field_file']
    assert shoulder['field_sha256']==manifest['identity']['field_sha256']
    columns=cap['columns'];units=np.asarray(cap['units']);nshape=len(columns);nvar=nshape+6
    assert columns==manifest['identity']['columns']==shoulder['columns']
    assert np.array_equal(units,shoulder_space['units']) and np.array_equal(units,shoulder['units'])
    assert cap_space['columns']==[['polar',i] for i in range(6)]+columns
    assert cap_space['units']==cap['polar_units']+cap['units']
    groups=[]

    def add(name,base,matrix,scale):
        b=np.asarray(base).reshape(-1);A=np.asarray(matrix).reshape(len(b),nvar)
        assert np.isfinite(b).all() and np.isfinite(A).all() and scale>0
        groups.append(dict(name=name,base=b,matrix=A,scale=float(scale)))

    def extended(matrix):
        A=np.asarray(matrix)*units
        return np.concatenate((np.zeros(A.shape[:-1]+(6,)),A),axis=-1)

    def spatial(name,base,matrix,reference,scales,quarter=False):
        # Arrays are [jet, ray, xyz] and [jet, ray, xyz, column].
        base=np.asarray(base);matrix=np.asarray(matrix);reference=np.asarray(reference)
        count=base.shape[1]
        a=reference[1];b=reference[2]
        an=np.linalg.norm(a,axis=1);bn=np.linalg.norm(b,axis=1)
        a=a/an[:,None];b=b/bn[:,None];normal=np.cross(a,b);normal/=np.linalg.norm(normal,axis=1)[:,None]
        tangent=np.stack((a,b),axis=1)
        weights=np.ones(count)
        if quarter:weights[[0,-1]]=.5
        weights=np.sqrt(weights/weights.sum())
        factors=[np.ones(count),an,bn,an**2,an*bn,bn**2]
        for jet in range(6):
            value=base[jet]/factors[jet][:,None]
            variation=matrix[jet]/factors[jet][:,None,None]
            tb=np.einsum('nac,nc->na',tangent,value)
            tA=np.einsum('nac,nck->nak',tangent,variation)
            nb=np.einsum('nc,nc->n',normal,value)
            nA=np.einsum('nc,nck->nk',normal,variation)
            add(name+'_jet'+str(jet)+'_tangent',tb*weights[:,None],tA*weights[:,None,None],scales[jet][0])
            add(name+'_jet'+str(jet)+'_normal',nb*weights,nA*weights[:,None],scales[jet][1])

    for side in ['inner','outer']:
        a=cap['actual'];b=np.asarray(a[side]['signed']);A=np.array([v[side]['signed'] for v in a['variations']]).T
        weight=np.ones(len(b))/np.sqrt(2);weight[0]=1
        add('cap_'+side+'_dn',b*weight,A*weight[:,None],1e-10 if side=='inner' else 1e-8)
        v=cap_space['sides'][side]
        baseline=np.asarray(v['baseline']).transpose(1,0,2)
        jac=np.asarray([q['rows'] for q in v['columns']]).transpose(2,1,3,0)
        reference=np.asarray(v['reference']).transpose(1,0,2)
        # The FD cap angular holonomy has a separately observed continuous
        # discretization defect. These position weights do not force it to zero.
        scales=([(1e-12,1e-12),(1e-9,1e-9),(1e-10,1e-10),(1e-6,1e-4),(1e-6,1e-4),(1e-6,1e-4)] if side=='inner' else
                [(1e-11,1e-11),(1e-9,1e-7),(1e-10,1e-10),(1e-6,1e-4),(1e-6,1e-4),(1e-6,1e-4)])
        spatial('cap_'+side,baseline,jac,reference,scales,quarter=True)

    # The shoulder matrix already carries its physical column units.
    shjac=np.concatenate((np.zeros(shoulder_space['jacobian'].shape[:-1]+(6,)),shoulder_space['jacobian']),axis=-1)
    spatial('shoulder',shoulder_space['base'],shjac,shoulder_space['target'],
            [(1e-12,1e-10),(1e-10,1e-6),(1e-9,1e-8),(1e-7,1e-4),(1e-7,1e-4),(1e-7,1e-4)])
    s=shoulder['endpoint']
    add('shoulder_original_endpoint',s['base'],extended(s['J']),1e-5)
    for name in ['M','N']:
        lo=32 if name=='M' else 33
        add('shoulder_cone_tail_'+name,np.asarray(shoulder['cone']['base'][name])[lo:],
            extended(np.asarray(shoulder['cone'][name])[:,lo:].T),1e-5 if name=='M' else 1e-6)
    add('material_gap_change',[0],extended([s['gapJac']]),1e-6)
    return groups,units


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ['cap','cap_space','shoulder','shoulder_space','out']:
        p.add_argument('--'+name.replace('_','-'),dest=name,type=Path,required=True)
    a=p.parse_args()
    cap=load(a.cap);capspace=load(a.cap_space);shoulder=load(a.shoulder)
    manifest=load(a.shoulder_space.with_suffix('.json'));space=np.load(a.shoulder_space)
    assert sha(a.cap)==capspace['response']
    assert sha(a.shoulder_space)==manifest['response_sha256']
    groups,units=build(cap,capspace,shoulder,space,manifest)
    candidates=[]
    for pressure in [1.,4.,16.]:
        weights={g['name']:pressure for g in groups if g['name'].startswith('shoulder_jet0_')}
        for radius in [16.,64.,256.,1024.]:
            row=fit(groups,weights,radius)
            row['position_pressure']=pressure
            x=np.asarray(row['coordinates'])
            row['observed_cap_turn_prediction']=float(cap['outer_turn_baseline']+np.asarray(cap['outer_turn_polar']+cap['outer_turn_shape'])@x)
            row['observed_cap_axes_prediction']=(np.asarray(cap['axis_baseline'])+np.asarray(cap['axis_polar']+cap['axis_shape']).T@x).tolist()
            row['observed_shoulder_axes_prediction']=(np.asarray(shoulder['axis6']['at_zero'])+np.asarray(shoulder['axis6']['scaled_jacobian'])@x[6:]).tolist()
            candidates.append(row)
            print(json.dumps(dict(index=len(candidates)-1,radius=radius,pressure=pressure,norm=row['norm'],
                  selected={k:v['after'] for k,v in row['groups'].items() if k in ['cap_inner_dn','cap_outer_dn','shoulder_jet0_tangent','shoulder_jet0_normal','shoulder_jet1_tangent','shoulder_jet1_normal','shoulder_jet2_tangent','shoulder_jet2_normal','material_gap_change']})),flush=True)
    result=dict(raw=shoulder['binding']['raw'],mode_order=shoulder['endpoint']['columns'],units=units.tolist(),
                polar_units=cap['polar_units'],sources={k:sha(getattr(a,k)) for k in ['cap','cap_space','shoulder','shoulder_space']},
                source=sha(Path(__file__)),method='finite frozen-frame Cartesian seam weighted least squares, all signed components',
                warning='trial selection only; FD cap angular position defect is not a physical zero target; true nonlinear and continuous returns still required',
                candidates=candidates)
    a.out.write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':main()
