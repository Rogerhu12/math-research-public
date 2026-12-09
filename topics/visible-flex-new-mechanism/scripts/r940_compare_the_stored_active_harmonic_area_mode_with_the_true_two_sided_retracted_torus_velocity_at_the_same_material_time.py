"""Identify the real active time/mode and compare the complete retracted directional derivative with the retained cone on that same phase."""
from pathlib import Path
import numpy as np
import geometry as E
from canonical_joint_normal import B,K,material,at_coeff,moment,report
from coupled_physical_world import CoupledPhysicalWorld
from return_jets import Retract,PeriodAreaReturn,invariants
from actual_target_moments import true_target


def measured_rows(p,old,sc):
    allstates=[]
    for j in range(5):
        f=np.load(p/f'actual-chosen-torus-metric-moments-and-physical-upper-and-lower-{j}.npz')
        t=f['times'];ii=np.searchsorted(t,old)
        if np.max(abs(t[ii]-old))>1e-13:raise ArithmeticError('different phase bank')
        er=abs(abs(f['physical'])-abs(f['center']))/sc
        i0,k0=np.unravel_index(np.argmax(er),er.shape)
        i1,k1=np.unravel_index(np.argmax(er[ii]),er[ii].shape)
        allstates.append(dict(step_index=j,true_112_amplitude=float(er[i0,k0]),time112=float(t[i0]),mode112=K[k0].tolist(),
                              true_93_amplitude=float(er[ii[i1],k1]),time93=float(old[i1]),mode93=K[k1].tolist(),
                              original_point=float(er[ii[0],7]),maximum_112=int(i0)))
    return allstates


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    measured=np.load(p/'actual-selected-torus-density-and-all-measured-phase-moment-responses.npz')
    old=measured['times'];sc=measured['scale']
    if (p/'actual-chosen-torus-metric-moments-and-physical-upper-and-lower-0.npz').is_file():
        ans=measured_rows(p,old,sc)
        report(out,'exact-index-of-every-observed-worst-torus-moment-on-the-stored-112-and-93-phase-banks.json',ans)
        print('actual retained active times and area modes',ans,flush=True)
        return
    full=np.load(p/'complete-forty-mode-geometric-response-at-every-actual-torus-control-time.npz')
    d=np.load(p/'new-common-density-and-returned-physical-torus-direction.npz')
    shared=np.load(p/'new-three-shared-harmonic-period-and-area-responses.npz')
    src=np.load(p/'complete-positive-chart-of-the-curvature-controlled-harmonic-torus-target.npz')
    old=measured['times'];G=full['directions'];nm=np.prod(d['xyz'].shape[1:])
    alpha=np.array([np.linalg.lstsq(G[:,j,:nm].T,a.transpose(2,0,1).ravel(),rcond=3e-13)[0] for j,a in enumerate(d['xyz'])])
    replay=max(np.max(abs(G[:,j,:nm].T@a-d['xyz'][j].transpose(2,0,1).ravel())) for j,a in enumerate(alpha))
    if replay>3e-12:raise ArithmeticError(('stored world basis',replay))
    sc=measured['scale'];sh=d['shared_period_area_increment'];dd=d['density_increment']
    Ct=measured['target'];Vt=measured['target_derivative']@dd;P0=measured['physical']
    orig=np.exp(2j*np.pi*full['phase']@K.T);rot=np.exp(2j*np.pi*d['target_harmonic_translation_base']@K.T)
    Zbase=P0*rot;dshift=d['target_harmonic_translation_increment']
    dp=[]
    for i,j in enumerate(full['knots']):
        b=full['derivative'][i];w=full['weights'][i]
        dv=w[0]*(b[:,0]@alpha[j])+w[1]*(b[:,1]@alpha[j+1])+shared['derivative'][i]@sh
        dp.append(dv*sc/orig[i])
    dp=np.array(dp)
    DR=(dp+P0*(2j*np.pi*dshift@K.T))*rot-Vt
    R0=(Zbase-Ct)/sc
    linear=float(np.max(abs(R0+DR/sc)))
    phys=CoupledPhysicalWorld(p,'verified_endpoint_compensation');z=material((77,89),0.);w=material((67,73),0.)
    e=1e-4;wi=[E.Basis(xx,*d['xyz'].shape[1:3],2) for xx in (w,z)]
    rows=[];allstates=[]
    imax=np.unravel_index(np.argmax(abs(R0)),R0.shape)[0]
    for i in np.unique([0,imax,len(old)//2,len(old)-1]):
        t=float(old[i]);W=phys.jets(t,w);Z=phys.jets(t,z);op=PeriodAreaReturn(W,np.zeros_like(W),B,1.,(67,73))
        goal=op.target.copy();a=at_coeff(t,d['times'],d['xyz']);dw,dz=[g.jets(a) for g in wi]
        br=[]
        for h in (-e,0.,e):
            op.target=goal+h*sh
            if h:
                rc,_,_=op.return_to_target(W+h*dw,B,1.);zz=Retract(Z+h*dz,B,1.).apply(rc)
            else:zz=Z
            br.append(moment(invariants(zz,(77,89))[1]))
        actual=(br[2]-br[0])/(2*e);mode=int(np.argmax(abs(R0[i])))
        delta=abs(P0[i])-abs(Ct)
        proj=lambda x,dx:np.real(x.conj()*dx)/np.maximum(abs(x),1.e-14)
        nom=(np.sign(delta)*(proj(P0[i],dp[i])-proj(Ct,Vt))/sc)
        real=(np.sign(delta)*(proj(P0[i],actual)-proj(Ct,Vt))/sc)
        rows.append(dict(t=t,true_direct_moment_replay=float(np.max(abs(br[1]-P0[i]))),
            max_world_derivative_error=float(np.max(abs(actual-dp[i]))),max_world_derivative=float(np.max(abs(actual))),
            mode=K[mode].tolist(),alpha_source_analytic=float(nom[mode]),direct_source=float(real[mode]),
            base_amplitude=float(abs(delta[mode])/sc[mode]),
            physical_derivative=[float(dp[i,mode].real),float(dp[i,mode].imag)],
            physical_centered=[float(actual[mode].real),float(actual[mode].imag)]))
    ans=dict(normalized_predicted_peak=linear/np.max(abs(R0)),world_controls_replay=replay,
             actual_amplitude_matrix=allstates,physical_directional_derivatives=rows)
    report(out,'temporal-witness-and-physical-directional-check-for-the-actual-chosen-metric-moments.json',ans)
    print('true physical torus time and actual moment derivative check',ans,flush=True)


if __name__=='__main__':main()
