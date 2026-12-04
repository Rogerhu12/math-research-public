"""Recover seven original polar-control rows independently from twelve saved phase tangent columns."""
import argparse
from io import BytesIO
import json
from pathlib import Path
import sys
import tempfile
from zipfile import ZipFile
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_resume_4f20805d import freeze
from contact_common_phase_carrier_fields_4f20805d import TiledGeometry,shared_shell
from contact_H080_sync_M20_phase_chart_4f20805d import build


def array(z,ref):
    from hashlib import sha256
    value=z.read(ref['path'])
    check(sha256(value).hexdigest()==ref['npz_sha256'],'Different archived array')
    with np.load(BytesIO(value),allow_pickle=False) as f:v=f['values'].copy()
    check(raw(v)==ref['raw_sha256'],'Changed coefficients')
    return v


def measure(a):
    check(digest(a.plan)==a.plan_sha256,'Different measured M20 phase plan')
    anchor=json.loads(a.plan.read_bytes())['anchor'];file=BASE/anchor['producer_plan']
    check(digest(file)==anchor['producer_plan_sha256'],'Different direct phase chart')
    bulk=json.loads(file.read_bytes())['anchor']
    for path,ref in ((a.bulk_zip,bulk),(a.phase_zip,anchor)):
        check(path.stat().st_size==ref['zip_bytes'] and digest(path)==ref['zip_sha256'],'Wrong physical source ZIP')
    with ZipFile(a.bulk_zip) as z:
        rec=json.loads(z.read('ritz_summary.json'));rows0=array(z,rec['terminal_arrays']['files']['A'])
    with ZipFile(a.phase_zip) as z:
        fr=json.loads(z.read('phase_frame.json'));sig=fr['owner'];Wn=array(z,fr['arrays']['phase_allowed_columns'])
    check(rows0.shape==(7,2967) and raw(rows0)==sig['A'] and Wn.shape==(2979,12),'Different synchronous conditions')
    block=Wn[-12:];inferred=np.linalg.solve(block.T,-(rows0@Wn[:2967]).T).T
    reg=json.loads(DEFAULT.read_bytes());mf=BASE/reg['frozen_model_manifest']
    check(digest(mf)==reg['frozen_model_manifest_sha256'],'Different original model registration')
    model=json.loads(mf.read_bytes());check(model['source_fields_sha256']==sig['material_geometry'],'Different material sources')
    for name,h in model['source_fields_sha256'].items():check(digest(a.cache/name)==h,'Different source '+name)
    a.grid_dir.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory() as temp:
        frozen,_=freeze(Path(temp),model);sys.path.insert(0,str(frozen))
        from contact_cycle_4f20805d import FreeShell
        from q151_geometry import Q151Geometry
        from q151_ritz import D
        geo=TiledGeometry(Q151Geometry.from_cache(a.cache));old=FreeShell(a.cache,16,128,24,20,.8,grid_dir=a.grid_dir)
        old._geom=geo;fine=shared_shell(old);chart=build(old,fine,geo);g=fine.grid
        grid={k:raw(getattr(g,k)) for k in sig['grid']}
        co={k:raw(fine.enrichment_coeff[k]) for k in chart['appended_order']}
        top,bottom=(fine.frame(((g.d<=.1*D)&(g.side==side))[:,None]) for side in (1,-1))
        rows=np.vstack((top,bottom[-1]));A=np.column_stack((rows0,rows[:,2967:]));norms=np.linalg.norm(A,axis=1)
        out=dict(parent_bulk_run=bulk['run'],parent_bulk_zip_sha256=bulk['zip_sha256'],parent_phase_run=anchor['run'],
            parent_phase_zip_sha256=anchor['zip_sha256'],original_A_sha256=fr['A'],reconstructed_A_sha256=raw(A),
            original_grid=sig['grid'],current_grid=grid,grid_keys_with_difference=[k for k in grid if grid[k]!=sig['grid'][k]],
            changed_phase_native_columns=sum(co[k]!=sig['coefficients'][k] for k in co),
            independent_phase_rank=int(np.linalg.matrix_rank(block)),retained_row_error=float(max(np.linalg.norm(rows[:,:2967]-rows0,axis=1)/norms)),
            phase_row_error=float(max(np.linalg.norm(rows[:,2967:]-inferred,axis=1)/norms)),
            projected_phase_row_inf=float(abs((A/norms[:,None])@Wn).max()))
        check(out['independent_phase_rank']==12 and max(out['retained_row_error'],out['phase_row_error'])<2e-10 and
              out['projected_phase_row_inf']<1e-7,'Inconsistent physical polar data')
        return out


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','bulk-zip','phase-zip','cache','grid-dir','out'):p.add_argument('--'+k,required=True,type=Path)
    p.add_argument('--plan-sha256',required=True);a=p.parse_args();a.out.parent.mkdir(exist_ok=True,parents=True);save(a.out,measure(a))
