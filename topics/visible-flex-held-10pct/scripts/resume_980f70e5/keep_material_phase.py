"""Verify the exact angle warp of the accepted keep shoulder and its material circle action."""
import argparse,hashlib,inspect,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from shoulder_only_dn import source_identity,install_recorded,audit
from cartesian_tensor_prefix import chart_jets


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('field','geometry','shoulder','source','tensor','fixed','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();H,sh,ids=source_identity(a.field,a.geometry,a.shoulder);port=a.shoulder.parent/'regular-port-48.json';install_recorded(port,sh['port_file_sha256'])
    _,obj,flow,_=audit.read_field(a.source.resolve(),a.shoulder);spline=flow.spline
    coeff=spline.c;assert coeff.shape==(4,2) and np.array_equal(coeff,np.broadcast_to([[0.],[0.],[0.],[1.]],coeff.shape)) and np.array_equal(spline.x,[0.,.5,1.])
    with np.load(a.tensor) as z:warp=Q(z['chart_warp'].item());end=Q(z['physical_end'].item());assert warp==Q(flow.warp_e)==Q(z['chart_E0'].item()) and end==Q(flow.end) and z['chart_Epp'].item()==0
    bind=json.loads(a.tensor.with_name('tensor-binding.json').read_bytes());assert bind['tensor_sha256']==sha(a.tensor) and bind['source_raw_sha256']==ids['state'] and bind['source_physical_sha256']==ids['physical']
    target=json.loads(a.fixed.read_bytes());assert Q(target['physical_cut']['radius'])==Q(.295)
    src=Path(inspect.getsourcefile(type(flow)));assert src.is_relative_to(a.source.resolve())
    data=dict(source=sha(Path(__file__)),field=ids['field'],geometry=ids['geometry'],global_metric=ids['annular_metric'],state=ids['state'],physical=ids['physical'],tensor=sha(a.tensor),fixed_profile=sha(a.fixed),physical_port=sha(port),chart_jet_source=sha(Path(inspect.getsourcefile(chart_jets))),native_flow_source=str(src.relative_to(a.source.resolve())),native_flow_sha256=sha(src),spline_knots_hex=[float(x).hex() for x in spline.x],spline_coefficients_exact=coeff.astype(int).tolist(),warp_exact=str(warp),end_exact=str(end),material_angular_derivative_lower_exact=str(1-abs(warp)),scope='The original flow.spline polynomial is identically one on both spans. Phi_s(theta)=theta-e(s)sin(2theta)/2, e(s)=warp*(1-B0(clip(4s/end-3,0,1))). At fixed physical angle the inverse exists on the full circle. The closed family uses space rotation after material angle translation by the opposite amount.')
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n');print(json.dumps([data['native_flow_sha256'],data['material_angular_derivative_lower_exact']]))
if __name__=='__main__':main()
