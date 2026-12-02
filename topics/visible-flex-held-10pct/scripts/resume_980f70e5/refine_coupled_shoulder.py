"""Freeze a second, exactly shared-jet Fourier shoulder from the real coupled map and its nonlinear central support."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline,BPoly
from cartesian_collar_family import end_data
from cartesian_band_domain import sha,read
from physical_center_jet import center
from readback_closed_step import true_band,coeff_field
from smallcut_c2_representative import SharedJetQuintic


def radial_weights(s,L):
    t=s/L
    return 1-t**3*(10-15*t+6*t*t), -30*t*t*(1-t)**2/L, -60*t*(1-t)*(1-2*t)/L**2


def cartesian_modes(theta,M):
    c=np.cos(theta)[:,None];s=np.sin(theta)[:,None]
    er=np.c_[c,s,0*theta];et=np.c_[-s,c,0*theta];ez=np.tile([0.,0.,1.],(len(theta),1))
    rows=[]
    for j in range(M+1):
        C=np.cos(2*j*theta)[:,None];S=np.sin(2*j*theta)[:,None]
        rows.extend([C*er,C*ez])
        if j:rows.append(S*et)
    return np.stack(rows,axis=1)


def coefficients(samples,angles,odd,even):
    # Trapezoidal quarter-circle DCT/DST for reflection-symmetric Cartesian components.
    # The resulting real binary coefficients define the new field irrespective of quadrature error.
    w=np.ones(len(angles));w[[0,-1]]=.5;w*=2/(len(angles)-1)
    c=np.cos(np.outer(odd,angles))*w;s=np.sin(np.outer(odd,angles))*w
    z=np.cos(np.outer(even,angles))*w;z[0]*=.5
    return np.concatenate([c@samples[:,:,0].T.T,s@samples[:,:,1],z@samples[:,:,2]],axis=0)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('trial','tensor','field','geometry','parameter','out'):
        ap.add_argument('--'+key,type=Path,required=True)
    ap.add_argument('--quarter',type=int,default=128);ap.add_argument('--batch',type=int,default=8)
    a=ap.parse_args();rec=read(a.trial.with_suffix('.json'));par=read(a.parameter)
    assert sha(a.trial)==rec['arrays'] and sha(a.tensor)==rec['original_shoulder']==par['tensor'] and sha(a.field)==par['field']==rec['base_field']
    with np.load(a.tensor) as z:
        data={name:z[name] for name in z.files};old=z['jets'];k=z['knots'];oldodd=z['odd'];oldeven=z['even'];L=k[-1];mean=old[0,2*len(oldodd),-1];war=z['chart_E0'].item()
    with np.load(a.trial) as z:
        add=z['shoulder_jets'];sk=z['spline_knots'];Q=z['spline_coefficients'];M=z['spline_modes'].item()
        rs=z['shoulder_atlas_rs'].item();pole=z['pole_vertical'].item();c0=z['core0'];dc=z['core_direction'];ck=z['core_frequencies']
        co=z['cap_odd'];ce=z['cap_even'];edge=z['cap_jets'][:,:,-1:]
    assert np.array_equal(k[-241],sk[0]);assert a.quarter>len(oldodd)
    nt=a.quarter+1;theta=np.linspace(0,np.pi/2,nt);odd=oldodd;even=np.arange(0,2*len(odd)+1,2)
    cut=k[-241];mask=k>=cut;nr=mask.sum();weights=radial_weights(k,L);rep=SharedJetQuintic(k,old)
    poly=BPoly.from_derivatives([cut,k[-1]],[np.zeros((3,3)),np.eye(3)])
    spline=BSpline(sk,np.eye(len(sk)-6),5)
    increments=np.zeros((3,len(odd)*2+len(even),len(k)))
    # Subtract the linearized center error through the entire shoulder. The exact new center is
    # imposed by the original width-.04 analytic Hermite lift after the finite collocation.
    nonlinear_c=c0+dc
    for b in range(3):
        increments[b,:2*len(odd)+1+len(oldeven)]=old[b]+add[b]
    angular_batches=[]
    for start in range(0,len(theta),a.batch):
        t=theta[start:start+a.batch]
        target=[v.real for v in end_data(a.field,a.geometry,t,8,mean,rs)[:3]]
        x,v,aa=true_band(k,t.astype(complex),rep,oldodd,oldeven,cut,par,target,rs,8)
        base=center(ck,c0,war,t)[0];direction=center(ck,c0,war,t,dc)[0]
        new=center(ck,nonlinear_c,war,t)[0] - base-direction
        slots=np.empty((3,len(t),len(k),3))
        A=cartesian_modes(t,M)
        ends=np.stack([coeff_field(edge[b],t,co,ce,True,0)[:,0]*rs**b for b in range(3)],axis=1)
        ends[:,0,2]+=pole
        shell=np.stack([coeff_field(add[b,:,-1:],t,oldodd,oldeven,False,0)[:,0] for b in range(3)],axis=1)
        for b,shift in enumerate([x.real,v.real,aa.real]):
            slots[b]=new[:,None,:]*weights[b][None,:,None]
            coupled=np.einsum('rj,tjc->trc',poly(k[mask],b),ends-shell)
            free=np.einsum('rb,bm,tmc->trc',spline(k[mask],b)[:,3:-3],Q,A,optimize=True)
            slots[b,:,mask,:] += np.swapaxes(shift+coupled+free,0,1)
        angular_batches.append(slots)
    vals=np.concatenate(angular_batches,axis=1)
    for b in range(3): increments[b]+=coefficients(vals[b],theta,odd,even)
    data['jets']=increments;data['core_coefficients']=nonlinear_c;data['even']=even[1:]
    a.out.parent.mkdir(parents=True,exist_ok=True);raw=a.out.with_suffix('.npz')
    np.savez_compressed(raw,**data)
    result=dict(source=sha(Path(__file__)),arrays=sha(raw),prior=sha(a.trial),original=sha(a.tensor),field=sha(a.field),
                metric=rec['same_global_metric'],fixed_target=rec['same_fixed_profile'],parameters=sha(a.parameter),
                angular_quadrature=a.quarter,radial_spans=len(k)-1,angular_orders=[int(odd[-1]),int(even[-1])],
                center='Exact support with the recorded new binary coefficients; the canonical analytic lift enforces its arclength parameter.',
                scope='New whole finite shoulder. Its cap endpoint must be compared and joined to the actual R193 cap in one placement; that error is separately measured.')
    a.out.write_text(json.dumps(result,indent=2)+'\n')
    print(result['arrays'])


if __name__=='__main__':main()
