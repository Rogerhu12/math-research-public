"""Extend the same fixed R199 collar by genuine unchanged quintic shoulder spans for metric design."""
import argparse
import json
from pathlib import Path
import numpy as np
from cartesian_band_domain import sha, read
from true_profile import TrueTurns, v as mp_exact


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for x in ('band','tensor','physical','fixed','out'):p.add_argument('--'+x,type=Path,required=True)
    p.add_argument('--spans',type=int,default=650);a=p.parse_args();parent=read(a.band.with_suffix('.json'))
    assert parent['arrays']==sha(a.band) and parent['tensor']==sha(a.tensor) and parent['physical_transfer']==sha(a.physical) and parent['fixed_target']==sha(a.fixed)
    assert parent['frozen_parameter_source'] and read(a.physical)['fixed_target_independent_of_auxiliary_mesh']
    with np.load(a.band) as zz:d={key:zz[key] for key in zz.files}
    theta=d['theta'];tail=d['knots'];ks=len(tail)-1;assert a.spans>ks
    with np.load(a.tensor) as z:
        k=z['knots'][-a.spans-1:-ks];width=float(z['lift_width']);core=z['core_coefficients'];core_k=z['core_frequencies'];e0=z['chart_E0'].item();assert (k[0]>width or k[0]==0) and k[-1]==tail[0] and z['chart_Epp'].item()==0
        jj=z['jets'][:,:,-a.spans-1:-ks];odd=z['odd'];even=z['even'];m=len(odd);W=z['chart_warp'].item();end=z['physical_end'].item()
        model=TrueTurns(read(a.fixed),z);hp=np.array([float(model.coordinate(mp_exact(float(x)))[1].mid) for x in k]);radius=np.array([float(model.jets(mp_exact(float(x)))[0].mid) for x in k])
    def field(i,j):
        chunks=[]
        for kind,sel,fr in ((0,slice(0,m),odd),(1,slice(m,2*m),odd),(0,slice(2*m,None),np.r_[0,even])):
            az=np.outer(theta,fr);harm=np.cos(az+(j-kind)*np.pi/2)*fr**j
            chunks.append(harm@jj[i,sel])
        return np.stack(chunks,-1)
    u=np.clip(4*k/end-3,0,1);ee=W*(1-u**3*(10-15*u+6*u**2));ep=-W*30*u**2*(1-u)**2*4/end
    us=-.5*np.outer(np.sin(2*theta),ep);ut=1-np.outer(np.cos(2*theta),ee)
    G=np.stack((hp**2+radius**2*us**2,radius**2*us*ut,radius**2*ut**2),axis=-1)
    order=[('source_position',0,0),('source_s',1,0),('source_theta',0,1),('source_ss',2,0),('source_st',1,1),('source_tt',0,2)]
    raw={(i,j):field(i,j) for name,i,j in order}
    if k[0]==0:
        from physical_center_jet import lift
        lift(k,width,raw,lambda i,j:field(i,j)[:,0],core_k,core,e0,theta)
    prefix={name:raw[i,j] for name,i,j in order};prefix['target_Gram']=G
    for name in ('displacement','ds','dtheta','dss','dst','dtt'):prefix[name]=np.zeros_like(G)
    for name,value in prefix.items():
        assert np.max(np.abs(value[:,-1]-d[name][:,0]))<1e-11
        d[name]=np.concatenate((value[:,:-1],d[name]),axis=1)
    d['knots']=np.r_[k[:-1],tail];a.out.parent.mkdir(parents=True,exist_ok=True);raw=a.out.with_suffix('.npz');np.savez_compressed(raw,**d)
    out={**parent,'source':sha(Path(__file__)),'parent_arrays':parent['arrays'],'retained_band_spans':ks,'fit_spans':a.spans,'arrays':sha(raw),'scope':'Floating true-metric design on the fixed R199 band extended by actual unchanged shoulder spans. Original fixed cutoff and all pre-existing shoulder and cap data remain independent inputs.'}
    a.out.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n');print(json.dumps({k:out[k] for k in ('arrays','retained_band_spans','fit_spans')}))
if __name__=='__main__':main()
