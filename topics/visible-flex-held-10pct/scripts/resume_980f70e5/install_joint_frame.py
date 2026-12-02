"""Install the actual nonlinear Taylor port together with the Cartesian spline, retaining both endpoint bindings."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from smallcut_c2_representative import SharedJetQuintic
from variable_cap_edge import axes,basis,words,Q,SCALES

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cap','correction','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--inner',type=Path,required=True);p.add_argument('--fraction',type=float,default=1.);p.add_argument('--inner-max',type=float,default=1e-11)
    a=p.parse_args();assert 0<a.fraction<=1;meta=json.loads(a.cap.with_suffix('.json').read_bytes());assert sha(a.cap)==meta['arrays']
    with np.load(a.cap) as z:data={key:z[key] for key in z.files}
    with np.load(a.correction) as z:
        assert z['cap'].item()==meta['arrays'] and z['inner'].item()==meta['inner_port']==sha(a.inner);sp=z['knots'];co=z['cartesian']*a.fraction;port_step=z['port_step']*a.fraction
    inner=json.loads(a.inner.read_bytes());oo,ee=data['odd'],data['even']
    trial_lambda=Q(inner['lambda_ratio'])+Q(float(port_step[0]))*SCALES[0]
    if not Q(4,5)<=trial_lambda<=Q(19,20):raise SystemExit(75)
    new_doc,shift,delta=axes(inner,meta,oo,ee,port_step)
    if new_doc['marked_cuff_to_edge']>a.inner_max:raise SystemExit(75)
    b=float(Q(inner['radius']));ends=np.array([float.fromhex(h) for h in meta['initialization_ends_hex']]);target=words(new_doc['port'],oo,ee);target[0][2*len(oo)]+=shift
    old=data['knots'];J=data['jets'];kn=np.unique(np.r_[old,sp]);lo,hi=sp[0],sp[-1];assert old[0]<=lo<hi<=old[-1] and np.all(np.diff(old)>0)
    S=BSpline(sp,np.eye(len(sp)-6),5,extrapolate=False);assert co.shape==(len(sp)-12,J.shape[1])
    rep=SharedJetQuintic(old,J);at=np.searchsorted(kn,old);new=np.empty((3,J.shape[1],len(kn)));end=[]
    for d in range(3):
        prior=np.concatenate([rep(kn[j:j+48],d) for j in range(0,len(kn),48)],axis=1);prior[:,at]=J[d]
        B=S(kn,d)[:,3:-3];B[(kn<lo)|(kn>hi)]=0.
        # All correction splines have zero value, first and second derivatives at both fit endpoints.
        assert np.all(B[(kn==lo)|(kn==hi)]==0)
        dz=B@co+basis(delta,kn,ends,b,d);new[d]=prior+dz.T
        new[d,:,0]=np.array(target[d],dtype=float);assert np.array_equal(new[d,:,-1],J[d,:,-1])
        end.append(float(np.max(abs(dz))))
    data['knots']=kn;data['jets']=new
    out=a.out.with_suffix('.npz');tmp=out.with_suffix('.partial')
    with tmp.open('wb') as f:np.savez_compressed(f,**data)
    tmp.replace(out);inner_out=a.out.with_name(a.out.stem+'-inner.json');inner_out.write_text(json.dumps(new_doc,indent=2)+'\n');meta.update(inner_port=sha(inner_out),inner_height_shift=str(shift),accepted_parameter_trial=port_step.tolist(),fraction=a.fraction,arrays=sha(out),prior=sha(a.cap),fixed_cartesian_control=sha(a.correction),install_source=sha(Path(__file__)),spans=len(kn)-1,maximum_jet_changes=end)
    a.out.write_text(json.dumps(meta,indent=2)+'\n');print(meta['arrays'],len(kn)-1,end)

if __name__=='__main__':main()
