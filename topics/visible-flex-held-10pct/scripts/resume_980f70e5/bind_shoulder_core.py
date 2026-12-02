"""Bind the net raw-to-material chart variation, independent full endpoint jets and analytic core response."""
import argparse,inspect,json
from pathlib import Path
import numpy as np
from cartesian_band_domain import read,sha
from shoulder_only_dn import audit,install_recorded,W


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('source','shoulder','tensor','interior','joint','directions','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();s=read(a.shoulder/'summary.json');install_recorded(a.shoulder.parent/'regular-port-48.json',s['port_file_sha256']);_,obj,flow,sol=audit.read_field(a.source.resolve(),a.shoulder)
    receipt=read(a.directions.with_suffix('.json'));ii=read(a.interior.parent/'interior-return.json');assert sha(a.interior)==receipt['directions']==ii['directions'] and sha(a.directions)==receipt['arrays'];jrec=read(a.joint.with_suffix('.json'));assert sha(a.joint)==jrec['packet']==ii['original_bound_packet']
    with np.load(a.interior) as z:params=z['parameters_dH'];assert np.array_equal(z['physical_s'],sol.x) and np.array_equal(z['base_parameters'],sol.p);x=z['x']
    obj.initial(sol.p);c=obj._core.coefficients;k=obj._core.frequencies
    with np.load(a.tensor) as z:assert np.array_equal(c,z['core_coefficients']) and np.array_equal(k,z['core_frequencies']) and z['chart_Epp'].item()==0
    with np.load(a.directions) as z:d=z['cartesian_jets'][:,:,:,-1];ids=z['indices'];iz=2*len(z['odd']);m=len(z['even'])
    # In the actual fixed profile the raw x-to-s chart depends on parameters only through this constant flow.
    assert flow is obj.flow(sol.p[0]+.1) and flow is obj.flow(sol.p[0]-.1) and np.array_equal(obj.chart(x,sol.p[0]+.1)[0],sol.x)
    assert np.array_equal(obj.chart(x,sol.p[0]-.1)[0],sol.x)
    scales=np.r_[c[0],obj.pscale];dc=scales[:,None]*params[:,ids]
    with np.load(a.joint) as z:original=z['J'][:,ids].T;G=z['support_gap_height_jacobian'][ids]
    # The true row has c*Z_s, -c²*Z_ss for all 32 cos modes and the mean, then -Z at the Dirichlet boundary.
    with np.load(a.tensor) as z:rs=z['radius_jets'][1,0,-1];assert z['radius_jets'][2,0,-1]==0
    fac=np.hypot(1.,W)
    assert abs(-1/rs-fac)<3*np.spacing(fac)
    endpoint=np.c_[fac*d[:,1,iz+1:],-fac**2*d[:,2,iz+1:],fac*d[:,1,iz],-fac**2*d[:,2,iz],-d[:,0,iz+1:]];err=np.max(abs(endpoint-original),axis=1)
    dg=2*np.sum(dc[np.asarray(k)%4==2],axis=0);assert np.max(abs(dg-G))<1e-10 and np.max(err)<1e-7
    init=obj._initial_jac@params[:,ids]
    with np.load(a.interior) as z:initdiff=float(np.max(abs(init-z['node_state_dH'][0][:,ids])))
    assert initdiff<1e-8
    raw=a.out.with_suffix('.npz');a.out.parent.mkdir(parents=True,exist_ok=True);np.savez_compressed(raw,frequencies=k,coefficients=c,coefficient_dH=dc,indices=ids)
    result=dict(source=sha(Path(__file__)),arrays=sha(raw),interior=sha(a.interior),returned_tensor=sha(a.directions),tensor=sha(a.tensor),bound=sha(a.joint),raw_chart_source=sha(Path(inspect.getsourcefile(obj.chart))),actual_start_bc_max=initdiff,physical_endpoint_twojet_max_per_column=err.tolist(),material_gap_jacobian_max=float(np.max(abs(dg-G))),support_gap_derivative=dg.tolist(),source_true_atlas_rs=float(rs),old_port_c=float(fac),chart_scope='The accepted fixed metric uses one flow object; x-to-s calls depend only on its constant profile, so ds/dp=0. Core parameters enter via dc=diag(primary,pscale)*dp and the full raw initial Jacobian agrees with the QR nodes.');a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
