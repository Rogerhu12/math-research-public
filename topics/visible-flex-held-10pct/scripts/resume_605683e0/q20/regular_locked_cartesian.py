"""Develop a frozen R295 high-q regular disk and join its exact Fourier two-jet to the matching shoulder tensor."""
import argparse,json,subprocess,sys
from pathlib import Path
import numpy as np
from regular_cap_certify import certificate
from regular_cap_factory import RegularDiskMetric
from regular_cap_darboux import METRIC,digest,write
from regular_flat_poles import estimates
from fractions import Fraction as Q
from regular_tensor_cap import polynomials

HERE=Path(__file__).resolve().parent
SOURCE='212635810ca0e5bf33497abdbf85fbca2cb4d95ac25c0121473acba2f47ac6e5';PEAK=.5571009564979819
def one(folder,name):
    fn,=folder.rglob(name)
    return fn

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('joint','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--representation',type=Path);ap.add_argument('--developed',type=Path)
    a=ap.parse_args();out=a.out.resolve();out.mkdir(exist_ok=True,parents=True)
    fn=one(a.joint,'summary.json');src=fn.parent;disk=src/'cap-field.npz';res=src/'response.json'
    s=json.loads(fn.read_bytes());z=json.loads(res.read_bytes());spec=RegularDiskMetric.read(HERE/'regular_cap_config.json',METRIC)
    assert s['solver_success'] and s['fixed'] and s['peak']==PEAK and s['raw_sha256']==digest(src/'state.npz')==SOURCE
    assert s['modes']==20 and s['quintic_sha256']==digest(src/'physical.npz') and s['cap_response_sha256']==digest(res)
    assert z['metric_sha256']==s['cap_metric_sha256']==METRIC and z['cap_field_sha256']==digest(disk) and s['axis_support_gap']>.3016
    with np.load(disk) as v:
        b=v['b'];H=v['H'];assert v['cut'].item()==s['quintic_sha256'] and v['metric'].item()==METRIC and b.shape==(65,32)
    record=dict(physical=s['quintic_sha256'],raw=SOURCE,cap=digest(disk),metric=METRIC,peak=PEAK,primary=s['actual_primary'],gap=s['axis_support_gap'])
    if a.representation is None:
        cert=certificate(disk,out/'continuous-height.json',expected_field=digest(disk))
        obs=[];old=None
        for nr in [513,1025]:
            row,ring,X=spec.cartesian(b,H,nr,1024);obs.append(row)
            if old is not None:row['independent_grid_position_gap']=float(np.max(np.linalg.norm(X[::2]-old,axis=2)))
            else:old=X;continue
        modes=np.arange(1,192,2);xy=2*np.fft.rfft(X[:,:,:2],axis=1)[:,modes,:]/X.shape[1]
        compact=np.stack([xy[:,:,0].real,-xy[:,:,1].imag])
        f=out/'unjoined-fit-data.npz';np.savez_compressed(f,r=np.linspace(0,spec.radius,nr),xy_modes=modes,xy_projected=compact,
            cut=s['quintic_sha256'],cap=digest(disk),raw=SOURCE,metric=METRIC)
        np.savez_compressed(out/'unjoined-six-jets.npz',**ring)
        record.update(continuous_unjoined=cert['continuous_developed_metric_operator_error'],A=cert['minimum_A'],D=cert['minimum_D'],
            formal_K=cert['formal_principal_curvature_ceiling'],fit_source=digest(f),unjoined_grid=obs)
        write(out/'unjoined.json',record);print('R295-DEVELOPMENT',json.dumps(record),flush=True)
        return
    if a.developed is None:raise ValueError('Use the complete stored physical development')
    f=one(a.developed,'unjoined-fit-data.npz');origin=json.loads((f.parent/'unjoined.json').read_bytes())
    assert origin['fit_source']==digest(f) and origin['raw']==SOURCE and origin['cap']==digest(disk) and origin['physical']==s['quintic_sha256']
    tensor=one(a.representation,'tensor.npz')
    with np.load(tensor) as t:
        assert np.max(t['odd'])<=191 and len(t['even'])>=20 and t['radius_jets'][2,0,-1]==0
    # Numeric source binding must be checked by the caller against the actual conversion receipt.
    if not a.representation.joinpath('binding.json').exists():
        candidates=[p for p in a.representation.rglob('*.json') if p.stat().st_size<=500000]
    else:candidates=[a.representation/'binding.json']
    binds=[p for p in candidates if SOURCE in p.read_text() and s['quintic_sha256'] in p.read_text()]
    if not binds:raise ValueError('No matching raw and physical input hashes in tensor-source receipt')
    subprocess.run([sys.executable,HERE/'regular_tensor_cap.py','--tensor',tensor,'--capstate',disk,'--disk',f,
        '--angular','127','--radial','24','--order','8','--out',out],check=True)
    base=out/'cartesian-cap-basis.npz'
    subprocess.run([sys.executable,HERE/'regular_tensor_certificate.py','--tensor',tensor,'--capstate',disk,'--base',base,'--out',out],check=True)
    cert=out/'continuous-cartesian-cap.json';params=json.loads(cert.read_bytes())
    subprocess.run([sys.executable,HERE/'regular_tensor_position.py','--config',spec.config_path,'--tensor',tensor,'--field',disk,
        '--basis',base,'--certificate',cert,'--out',out/'complete-radius.json'],check=True)
    pol,definition=polynomials(tensor,disk,base);pole=estimates(pol,spec.radius,spec.slope,Q(1,10**9),Q(1,10**5))
    record.update(source_binding=[digest(p) for p in binds],tensor=digest(tensor),basis=digest(base),pole=pole,
        common_twojet=definition['exact_common_cartesian_twojet'],cap_metric=params['continuous_relative_metric_operator_error'],
        max_curvature=params['actual_principal_curvature_max'],support=params['outward_support_lower'],
        radius=json.loads((out/'complete-radius.json').read_bytes())['all_point_radius_upper'])
    write(out/'regular-flat-complete.json',record);print('R295-M20-JOIN',json.dumps(record),flush=True)
if __name__=='__main__':main()
