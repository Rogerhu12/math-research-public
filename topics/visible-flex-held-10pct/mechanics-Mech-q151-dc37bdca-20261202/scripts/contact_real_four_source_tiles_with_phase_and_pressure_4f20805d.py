"""Read four native source tiles at the measured H080 pressure-localized field and compare both adjoints."""
import argparse
import numpy as np,json,resource,sys
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,raw,digest
from contact_resume_4f20805d import freeze
from contact_common_phase_carrier_fields_4f20805d import shared_shell,TiledGeometry
from contact_H080_sync_M20_phase_chart_4f20805d import build
from contact_material_phase_on_pressure_footprints_4f20805d import PhasePressureStream,measure_phase_tile
from contact_material_footprint_ritz_4f20805d import Footprints
p0=argparse.ArgumentParser(description=__doc__)
for key in ('cache','archive','grid-dir','out'):p0.add_argument('--'+key,type=Path,required=True)
args=p0.parse_args();D0=args.grid_dir;cache=args.cache
D0.mkdir(parents=True,exist_ok=True)
if digest(args.archive)!='110f47cec2317dcf86467b7327ee9960e4afde036cbb7411cb1f26b1385230e3':
 raise ValueError('Different actual #104 pressure field archive')
with ZipFile(args.archive) as z:
 p=json.loads(z.read('progress.json'));shellmd=p['model_contract']['parent']['parent'];s=json.loads(z.read('angular_summary.json'))
 with np.load(BytesIO(z.read(p['file'])),allow_pickle=False) as d:x=d['x'].copy();finger=d['d'].copy()
 if not (raw(x)==p['x_sha256']==s['final']['x_sha256'] and x.shape==(3003,) and raw(finger)==p['d_sha256'] and np.array_equal(finger,s['final']['finger_travel_mm'])):
  raise ValueError('Different saved physical shell or two independent fingers')
foot=Footprints(shellmd['local_basis']);print('old columns',len(x),'local',foot.size,flush=True)
m=json.loads((BASE/json.loads(DEFAULT.read_bytes())['frozen_model_manifest']).read_bytes())
with TemporaryDirectory() as t:
 frozen,_=freeze(Path(t),m);sys.path.insert(0,str(frozen))
 from contact_cycle_4f20805d import FreeShell
 from q151_geometry import Q151Geometry
 from q151_ritz import D
 geometry=Q151Geometry.from_cache(cache);g=TiledGeometry(geometry);o=FreeShell(cache,16,128,24,20,.8,grid_dir=D0/'nativegrid')
 o._geom=g;f=shared_shell(o);chart=build(o,f,g);direc=np.sin(.827*(1+np.arange(len(x))));direc/=np.linalg.norm(direc)
 st=PhasePressureStream(f,foot,lambda _:None,SimpleNamespace(geometry=geometry),None,'source',2048,None,32,5,D0,0,1,lambda:None)
 data=[]
 for side in (1,-1):
  for chartname in ('shoulder','cap'):
   q0=abs(foot.patches[0]['sigma0']) if chartname=='shoulder' else .017
   ii=min((i for i,v in enumerate(st.schedule) if v[0]==chartname and v[1]==side),key=lambda i:abs(st.schedule[i][2][0]-q0))
   block,_=st.block(ii);v,c=measure_phase_tile(block,x,foot.size,direc,True)
   data.append(dict(chart=chartname,side=side,source_q=float(st.schedule[ii][2][0]),material_source_tile=ii,measured=v.tolist(),**c))
   print(chartname,side,ii,c,flush=True)
 st.close()
 out=dict(source_archive_sha256=digest(args.archive),state_sha256=p['state_sha256'],x_sha256=raw(x),finger_travel_mm=finger.tolist(),
    source_angular_points=2048,original_physical_shape=3003,original_spring_count=2,enriched_physical_shape=3015,
    local_columns=36,new_phase_columns=12,independent_tiles=data,rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
    scope='Four real registered source lattice tiles only; no whole-grid equilibrium, projected gradient, Hessian or adjacent-space classification.')
 args.out.write_text(json.dumps(out,indent=2)+'\n');print(out['rss_kib'],flush=True)
