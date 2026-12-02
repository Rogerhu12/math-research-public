"""Validate a scaled complete 45-column design plus a small direction along the preceding actual continuation."""
import argparse
import json
import hashlib
from pathlib import Path
import zipfile

import numpy as np
from numpy.lib import format

from spectral_trace_step import Annulus, Q, ANGLE_COUNT, install_background, fl, samples, sample, collar
from radial977_joint_return import actual_shape
from rim_trace_objective import RimObjective
from fresh_joint_return import center


def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def packed(path):return json.loads(path.read_text())


def raw_spectrum(model,x,y,v):
    rms=hessian=0.
    for at,Y,V in samples(x,y,v):
        for j in range(0,len(at),32):
            sl=slice(j,j+32);res=sample(model,at[sl],Y[sl],V[sl],model.M,ANGLE_COUNT)
            rms=max(rms,float(np.max(res['root_mean_square_high'])))
            hessian=max(hessian,float(np.max(res['high8_radial_hessian'])))
    return np.array([rms,hessian])


def contract(path, key, directions):
    with zipfile.ZipFile(path) as archive,archive.open(key+'.npy') as source:
        assert format.read_magic(source)==(1,0);dims,order,dtype=format.read_array_header_1_0(source)
        assert dims==(977,65,45) and not order and dtype==np.float64
        out=np.empty((dims[0],dims[1],directions.shape[1]));stride=dims[1]*dims[2]*8
        for i in range(0,dims[0],32):
            n=min(32,dims[0]-i);v=source.read(n*stride);assert len(v)==n*stride
            out[i:i+n]=np.frombuffer(v,dtype=dtype).reshape(n,*dims[1:])@directions
        assert not source.read(1)
    return out


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('center','old-field','first','out'):p.add_argument('--'+k,type=Path,required=True)
    args=p.parse_args();first=args.first/'target.json';old,receipt,cut,sh=center(args.center,first)
    info=packed(args.first/'design.json');spec=packed(first);assert info['target_sha256']==sha(first)
    predecessor=args.old_field;assert sha(predecessor)=='bce4e536628f2ff41c58597ec440ff1f3730e57ab071a7ae18ff3cb602604f1a'
    mesh=packed(old.geometry);fl.RO=Q(1,100000)
    model_grid=fl.numerical([(Q(l),Q(h),list(map(Q,b))) for l,h,b in mesh['log_bernstein']]);
    with np.load(old.field) as z,np.load(predecessor) as z0:
        H,C,x,y,v=z['Hphysical'],z['coefficients'],z['x'],z['y'].T,z['dy'].T
        O=np.r_[C,H];Oprior=np.r_[z0['coefficients'],z0['Hphysical']]
    M=len(H);target0=np.array([float.fromhex(u) for u in spec['coefficients_hex']+spec['target_height_hex']])
    D1=(target0-O)/info['accepted_predictor_fraction'];D2=O-Oprior
    tangent=old.columns/'all-node-tangents.npz';assert sha(tangent)==receipt['nodal_tangent_file']
    d=np.stack((D1,D2),axis=1);dy=contract(tangent,'y_tangent',d);dv=contract(tangent,'dy_tangent',d)
    def model(c,h,n):
        md=Annulus(model_grid,h.copy(),np.zeros(M),n);install_background(md,c);return md
    base_spec=raw_spectrum(model(C,H,ANGLE_COUNT),x,y,v);print('verified-center-spectrum',base_spec,flush=True)
    assert np.max(abs(base_spec-np.array([info['initial']['offband_rms_max'],info['initial']['top8_radial_max']])))<2e-12
    packet=old.columns/'macro-columns.npz';assert sha(packet)==receipt['guard_and_column_packet']
    budget=info['independent_rim_budget_source']['upper'];assert info['independent_rim_budget_source']['annulus_field']==receipt['field']
    args.out.mkdir(parents=True,exist_ok=True)
    with np.load(packet) as z:
        rim=RimObjective(z,True,independent_budget=budget); g=np.r_[np.zeros(13),z['support_gap_height_jacobian']]
        col=collar(json.loads(z['windows'].item()))
    tried=[];result=dict(field=receipt['field'],metric=receipt['metric'],cut=receipt['true_cut'],
                        predictor=sha(first),prior=sha(predecessor),center_columns=sha(packet),
                        source_full_design=sha(args.first/'design.json'),center_spectra=base_spec.tolist(),trials=tried)
    for amplitude in (1.,.95,.85,.7):
        for shift in (.001,.004,.015,-.001,-.004,-.015):
            pars=np.array([amplitude,shift]);step=d@pars;Onew=O+step;step=Onew-O
            rg=rim.probe(step); G=receipt['actual_G']+g@step
            scores={key:float(np.max(abs(base+derivative@step))/np.max(abs(base))) for key,base,derivative in rim.groups}
            center_rows=min(float(np.min((np.asarray(w0,float)+np.asarray(A,float)@Onew[:13]) / np.asarray(w0,float))) for _,_,w0,A in col)
            row=dict(amplitude=amplitude,old_direction_weight=shift,**scores,predicted_G=float(G),collar_ratio_lower=center_rows,**rg)
            tried.append(row)
            if rg['linear_trace_independent']>budget*(1+1e-12) or G<.2990 or center_rows<.2 or max(scores.values())>.8:continue
            # Contract both stored original directions without allocating a 4-D sampled shape matrix.
            # Check the target's rounding discrepancy and contract it separately when nonzero.
            rounding=step-d@pars
            Y=y+dy@pars;V=v+dv@pars
            if np.any(rounding):
                Y+=contract(tangent,'y_tangent',rounding[:,None])[:,:,0];V+=contract(tangent,'dy_tangent',rounding[:,None])[:,:,0]
            sa=raw_spectrum(model(Onew[:13],Onew[13:],ANGLE_COUNT),x,Y,V)/base_spec
            row['direct_original_affine_ratio']=sa.tolist();print(amplitude,shift,'raw',sa,'rim',scores,flush=True)
            if np.max(sa)>1-1e-6:continue
            shape=actual_shape(model(Onew[:13],Onew[13:],528),x,Y,V);row['affine_state_shape']=shape
            if shape['minD']<=0 or shape['minS']<info['minimum_sampled_S_guard'] or shape['maxK'] is None or shape['maxK']>3.335:continue
            target={**spec,'coefficients_hex':[float(v).hex() for v in Onew[:13]],'target_height_hex':[float(v).hex() for v in Onew[13:]]}
            f=args.out/'target.json'; f.write_text(json.dumps(target,indent=2)+'\n');result['target_sha256']=sha(f);result['chosen']=row
            break
        if 'chosen' in result:break
    result['scope']='Two-direction affine state from two contractions of all 45 physical columns of one center. Raw original spectra and positive domain/curvature sampled on the displaced tangent field, linear physical rim/witness guards. Nonlinear recorrection and physical shoulder remain distinct.'
    (args.out/'design.json').write_text(json.dumps(result,indent=2)+'\n'); print('selected',result.get('target_sha256'),flush=True)


if __name__=='__main__':main()
