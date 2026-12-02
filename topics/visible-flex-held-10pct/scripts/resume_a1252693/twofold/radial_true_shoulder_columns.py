"""Differentiate the already returned same-H physical shoulder independently of all annular Jacobian columns."""
import argparse,hashlib,json,math
from pathlib import Path
import numpy as np
from scipy.integrate import _bvp
from shoulder_dn_jac import local_jets
from shoulder_dirichlet import attach,R,W,regular_joint
from physical_port import audit,install_recorded
from boundary_qr import blocks,solve_columns

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_bytes())
def put(p,z):p.write_text(json.dumps(z,indent=2,allow_nan=False)+'\n')
def peak(x):return float(np.max(np.abs(x)))
def word(x):return hashlib.sha256(np.ascontiguousarray(x,dtype='<f8').tobytes()).hexdigest()

def main(a):
    a.out.mkdir(parents=True,exist_ok=False);a.workspace.mkdir(parents=True,exist_ok=True)
    packet=a.shoulder/'dirichlet-001';meta=read(packet/'summary.json');actual=read(a.shoulder/'angular-joint.json')
    unit=read(a.ring/'final.json');joined=read(a.native/'annular-joint/joint-native-annulus.json');deep=read(a.native/'complete.json')
    assert unit['accepted'] and joined['original_annulus_and_nonlinear_native_accepted'] and deep['actual_native_at_annular_U']
    assert sha(a.native/'complete.json')==joined['native_complete']
    f=a.ring/unit['field'];assert sha(f)==unit['field_sha256']==joined['field']==deep['field']==actual['annular_value_field']==meta['angular_source_field']
    assert actual['annular_unit_replay']==sha(a.shoulder.parent/'unit-replay.json')
    assert actual['raw']==sha(packet/'state.npz')==meta['raw_sha256'] and actual['physical']==sha(packet/'physical.npz')==meta['quintic_sha256']
    assert meta['annular_metric']==unit['metric']==joined['metric']==actual['metric'] and meta['solver_success'] and meta['fixed']
    assert meta['terminal_kind']=='prescribed-physical-Dirichlet-height' and meta['peak'].hex()==unit['peak_hex'] and [float(q).hex() for q in meta['turn_caps']]==unit['turn_caps_hex']
    assert meta['parent']==unit['source_shoulder'] and actual['G']==meta['axis_support_gap']
    with np.load(f) as z:
        H=z['Hphysical'];sl=z['slope'];ss=z['second'];assert z['geometry'].item()==meta['annular_metric']
    m=len(H);assert m==meta['modes']==actual['order']==deep['order'] and word(H)==word(meta['imposed_height'])==deep['imposed_H']
    assert word(np.asarray(meta['physical_slope'])-sl)==word(actual['actual_slope_coefficients'])
    assert word(np.asarray(meta['physical_second'])-ss)==word(actual['actual_second_coefficients'])
    install_recorded(a.shoulder/'regular-port-48.json',meta['port_file_sha256'])
    _,obj,flow,physical=audit.read_field(a.source.resolve(),packet);attach(obj,H)
    with np.load(packet/'state.npz') as z:x=z['x'];y=z['y'];pars=z['p']
    assert flow is obj.flow(pars[0]) and flow is obj.flow(pars[0]+1e-6)
    def fun(s,u,p):return np.column_stack([obj.fun(s[j:j+16],u[:,j:j+16],p) for j in range(0,len(s),16)])
    residual,mid,_,_=_bvp.collocation_fun(fun,y,pars,x,np.diff(x));bc=obj.bc(y[:,0],y[:,-1],pars)
    bcjac=obj.bc_jac(y[:,0],y[:,-1],pars)
    rhs=np.zeros((obj.n+m,m));rhs[-m:]=np.diag(1/obj.bcweights);distributed=np.empty((len(x)-1,obj.n,0))
    center=dict(source=sha(Path(__file__)),field=sha(f),metric=unit['metric'],native=sha(a.native/'complete.json'),
                joined=sha(a.native/'annular-joint/joint-native-annulus.json'),actual_shoulder=meta['raw_sha256'],actual_physical=meta['quintic_sha256'],
                same_height_joint=sha(a.shoulder/'angular-joint.json'),H=word(H),old_G=float(meta['axis_support_gap']),nodes=len(x),
                rows=obj.n*len(x)+m,nonlinear_collocation=peak(residual),nonlinear_boundary=peak(bc))
    put(a.out/'center.json',center)
    if a.preflight:return
    endpoint,controls,defects,backward,signature=solve_columns(lambda:blocks(obj,x,y,pars,mid,bcjac),bcjac,rhs,distributed,a.workspace)
    if max(backward)>2e-12 or peak(-obj.q*endpoint[obj.iz:]-np.eye(m))>2e-6:raise ArithmeticError('Original physical shoulder tangent replay failed')
    J=np.empty((3*m+2,m));base=local_jets(obj,flow,y[:,-1],pars)
    for j,direction in enumerate(endpoint.T):
        eps=1e-22/max(1.,peak(direction));J[:,j]=np.imag(local_jets(obj,flow,y[:,-1].astype(complex)+1j*eps*direction,pars))/eps
    df,_=flow.fun_jac(np.array([flow.end]),y[:,-1:],pars)
    direct=math.hypot(1.,W)*obj.q*df[obj.iz:,:,0]@endpoint
    val=np.r_[meta['physical_slope'][1:],meta['physical_second'][1:],meta['physical_slope'][0],meta['physical_second'][0],meta['H']]
    assert peak(J[-m:]-np.eye(m))<2e-6 and peak(J[:m]-direct)<1e-7*max(1.,peak(direct)) and peak(base-val)<2e-8
    Ggradient=np.zeros(m);Ggradient[0]=2*meta['actual_primary'];Ggradient[2::2]=2*obj.pscale[1::2]
    out=a.out/'shoulder-dn.npz'
    np.savez_compressed(out,H=H,value=base,J=J,endpoint=endpoint,controls=controls,original_absolute=defects,original_backward=backward,
                        support_gap_height_jacobian=Ggradient@controls,source=sha(a.out/'center.json'),metric=unit['metric'],field=sha(f))
    put(out.with_suffix('.json'),dict(packet=sha(out),center=sha(a.out/'center.json'),original_interval_rows_sha256=signature,
        actual_rows=center['rows'],all_columns=m,original_absolute=defects.tolist(),original_backward=backward.tolist(),
        physical_output_backward=peak(J[:m]-direct),height_identity=peak(J[-m:]-np.eye(m)),base_readback=peak(base-val)))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('source','shoulder','ring','native','out','workspace'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--preflight',action='store_true');main(p.parse_args())
