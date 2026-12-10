"""Bind a matching historical M28 metric for the residual only.

Keep the search coordinates, work sums, physical state and contact direction
unchanged. Reject a different natural matrix even if only its last row differs.
"""
from io import BytesIO
from zipfile import ZipFile
import numpy as np
from scipy.linalg import qr
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

STORAGE=["scripts/assemble_missing_H080_M24_and_36_natural_reference_inputs_4f20805d.py","c108b4ea3036a13426e6498afbe529e1f9388a0896fcf1c0b8042f6897ce6183"]
MEASURE=["scripts/restore_H060_M28_reference_stiffness_at_the_observed_six_control_rows_4f20805d.py","a47b32b28957a538e3a873b32be752689447f53962c1b4bf0dd3ed9bee9f8872"]
ORACLE=["scripts/H060_original_F51_force_bounds_with_computed_pose_rows_4f20805d.py","c357c4a707b4bc6724f9a9b6d05f09a51400d6041b3b01fcb4a95f8e62d920ae"]
require=io.require


def original_inputs(binding,grid):
    storage=io.module(STORAGE)
    calc=io.module(MEASURE)
    estimate=io.module(ORACLE)
    a=binding['archive']
    r=io.doc(binding['report'])
    require(r['reference_ready'] is True and r['complete'] and r['owner']['entry']==MEASURE and
            r['owner']['source']==a['source_commit'] and r['owner']['run']==a['run_id'] and
            r['owner']['case']==calc.CASE and a['archive_name']=='q151-extension-%d-1-%s'%(a['run_id'],calc.CASE)
            and r['material_integrations']==r['equilibria']==0 and r['H0_assemblies']==1,
            'Missing matching M28 reference')
    x=r['input']
    require(x['rows']==estimate.A_SHA and x['H0']['raw']==estimate.H_SHA and
            x['H0']['shape']==[4119,4119] and len(x['H0']['parts'])==33,'Different original metric')
    with ZipFile(storage.archive_to(binding,grid/'registered_M28')) as z:
        require(len(set(z.namelist()))==len(z.namelist()) and
                z.getinfo(calc.RESULT).file_size<100000 and
                z.read(calc.RESULT)==io.signed(binding['report']).read_bytes(),
                'Different M28 observation')
        def read(item,shape,expected):
            n,b,h=item
            data=storage.read_member(z,dict(member=n,bytes=b,sha256=h))
            with np.load(BytesIO(data),allow_pickle=False) as f:
                v=f['values']
                require(f.files==['values'] and v.shape==shape and v.dtype.str=='<f8' and
                        np.isfinite(v).all() and estimate.raw(v)==expected,
                        'Different M28 array contents')
            return v
        A=read(x['A'],(6,4119),estimate.A_SHA)
        H=np.empty((4119,4119))
        for i,r in enumerate(x['H0']['parts']):
            start=128*i
            rows=min(128,len(H)-start)
            require(r['first']==start and r['count']==rows,'Missing or reordered M28 rows')
            H[start:start+rows]=read(r['member'],(rows,4119),r['raw'])
    require(estimate.raw(H)==estimate.H_SHA and np.array_equal(H,H.T),'Different M28 raw metric')
    return A,H


def independent_estimate(inputs,known108,proof):
    A,H=inputs
    estimate=io.module(ORACLE)
    q,r=qr((A/np.linalg.norm(A,axis=1)[:,None]).T,mode='full')
    require(np.min(np.abs(np.diag(r)))>1e-10,'Degenerate six control rows')
    pose=dict(original_high_columns_recovered=True,normalized_row_difference_operator_upper=0.)
    return estimate.OriginalScale(A,H,q[:,6:],known108,dict(proof,pose_evidence=pose))
