"""Certify the uniformizing factor of the actual marked reference and the resulting one-ppm harmonic-chart displacement."""
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import math
import subprocess
import numpy as np
from flint import arb,ctx
import actual_harmonic_shape_loads as actual
from harm_world import Periods
import physical_product_coframe_update as law
from selected_harmonic_and_unfinished_matrix_runs import HARM_RUN,HARM_ZIP
from true_product_reference_curvature import piece
from verified_cardinal_second_differences import OLD,NEW,TEST,digest

OUT='certified_material_residual_flat_factor_and_registered_world_displacement_of_the_actual_fixed_metric.json'
FIELDS='dyadic_periodic_poisson_trial_for_the_two_section_quintic_reference.npz'

def ar(F):return arb(F.numerator)/F.denominator
def real(x):return ar(Fraction.from_float(float(x)))
def trial(ref,rd,prod,shape):
    q=law.grid(shape,0.)
    op=law.Basis(q,*shape,2)
    g,k=law.metric(op.jets(ref[0]/rd),op.jets(ref[1]/rd),prod[0]/8)
    T=np.concatenate((np.linalg.cholesky(g),np.zeros((len(g),2,1))),axis=2)
    P=Periods(T.reshape(*shape,2,3))
    rhs=P.density*k.reshape(shape)
    v=P.solve(rhs)
    impulse=np.zeros(shape);impulse[0,0]=1
    conv=(op.b[0]@impulse.ravel()).reshape(shape)
    symbol=np.fft.fft2(conv)
    if min(abs(symbol).ravel())<.001:raise ArithmeticError('singular potential cardinal collocation')
    ctrl=np.fft.ifft2(np.fft.fft2(v)/symbol).real
    den=1<<28
    ctrl=np.rint(ctrl*den).astype(np.int64)
    if abs(ctrl).max()>=2**50:raise ArithmeticError('potential trial exceeds exactly represented controls')
    reproduced=(op.b[0]@(ctrl.ravel()/den)).reshape(shape)
    if abs(reproduced-v).max()>2/den:raise ValueError('trial interpolation phase is incorrect')
    ev=np.linalg.eigvalsh(P.C)
    return ctrl,den,dict(rhs_sample_mean=float(rhs.mean()),numerical_poisson_residual=float(max(P.stats)),
                         sampled_conductivity_min=float(ev[...,0].min()))

def main():
    ctx.prec=185;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    hist=json.loads((p/actual.OUT).read_text())
    if not hist['finished'] or hist['selected']!=1:raise ValueError('different actual harmonic parent')
    row=hist['trials'][1]
    if row['tube']['remaining_box_counts']!=[0,0] or set(row['tube']['certified_slabs'])!=set(range(435)):raise ValueError('partial physical source')
    with np.load(p/actual.PAR,allow_pickle=False) as a,np.load(p/law.parent.PAR,allow_pickle=False) as b:
        Y=a['controls'];sh=hashlib.sha256(Y.tobytes(order='C')).hexdigest()
        if int(a['choice'])!=1 or sh!=str(a['world_sha256'].item()):raise ValueError('harmonic world hash mismatch')
        ref=a['reference_controls'];rd=int(a['reference_spatial_denominator']);f=a['log_metric'];fd=int(a['log_metric_denominator'])
        prod=tuple(map(int,a['initial_product']))
        if not np.array_equal(b['controls'][[0,-1]],ref) or not np.array_equal(b['clock'],a['clock']) or int(b['spatial_denominator'])!=rd:
            raise ValueError('the two sections or clock of the static reference changed')
    shape=tuple(ref.shape[1:3])
    if shape!=(97,101) or f.shape!=(9,11) or rd&(rd-1) or rd<=0 or abs(ref).max()>=2**52:raise ValueError('unexpected cardinal nets')
    x,den,diag=trial(ref,rd,prod,shape)
    np.savez_compressed(out/FIELDS,trial_controls=x,trial_denominator=den,initial_product=prod,physical_parent=sh)
    (x.astype('<f8')/den).tofile('trial-potential.f64')
    (ref.astype('<f8')/rd).tofile('potential-reference.f64')
    Path('static-log-factor.meta').write_text(f'{f.shape[0]} {f.shape[1]} {fd}\n'+' '.join(map(str,f.ravel()))+'\n')
    Path('potential-cover.meta').write_text(' '.join(map(str,(*shape,*prod,1.,.85*diag['sampled_conductivity_min'])))+'\n')
    base=Path('original_registered_tensor.cpp');code=base.read_text();card=Path('certified_cardinal_power_and_affine_law.hpp').read_text()
    if digest(base)!='ff225b5416262b8f88e75d9bfd218c6d157641b5' or code.count(OLD)!=1:raise ValueError('unrecognized cardinal two-jet backend')
    code=code.replace(OLD,NEW)
    prefix=code[:code.index('V3 eval_cell(')]+piece(card,'struct PowerNet {','V3 eval_cell(')+piece(code,'I ip(const V3&','struct BadDirection{')+piece(code,'void read_values(','void prepare_slopes(')
    Path('product_curvature_prefix.hpp').write_text(prefix)
    gauss=Path('frozen_product_curvature.cpp').read_text()
    if gauss.count('bool connection(')!=1:raise ValueError('changed product curvature interface')
    Path('flat-potential-cover.cpp').write_text(gauss[:gauss.index('bool connection(')]+TEST+Path('flat_potential_main.cpp').read_text())
    subprocess.run(['g++','-O3','-std=c++17','-fopenmp','-ffp-contract=off','-fno-fast-math','flat-potential-cover.cpp','-o','flat-potential-cover'],check=True)
    subprocess.run(['./flat-potential-cover'],check=True)
    tab=np.loadtxt(out/'area-and-flat-potential-continuous-tile-bounds.txt',ndmin=2)
    if tab.shape!=(np.prod(shape),9) or not np.array_equal(tab[:,0],np.arange(np.prod(shape))) or not np.all(np.isfinite(tab)) or not np.all(tab[:,1]==2*tab[:,2]-1) or tab[:,2].min()<1 or tab[:,3].min()<=0:raise ValueError('incomplete area-potential tiles')
    lam=real(min(tab[:,3]));residual=real(max(tab[:,4]));osc=real(max(tab[:,6]))-real(min(tab[:,5]))
    area=sum((real(x) for x in tab[:,8]),arb(0))/len(tab)
    osc_all=osc+(1/arb(16)+1/(4*arb.pi()**2))*residual/lam
    M=area.sqrt()*osc_all.exp()
    eps=1/arb(10**6);K=((1+eps)/(1-eps)).sqrt();k=(K-1)/(K+1);b4=arb(189)/40
    delta=4*(b4+1)*k/((2*lam).sqrt()*(1-2*k*b4)*(1-k**2).sqrt())
    loss=2*(1+eps).sqrt()*M*K.sqrt()*delta
    cap=ar(Fraction(*row['endpoint']['D_rational']))
    ans=dict(finished=True,physical_run=HARM_RUN,physical_zip=HARM_ZIP,world=sh,endpoint=row['endpoint'],poisson_trial=diag,
             visits=int(tab[:,1].sum()),leaves=int(tab[:,2].sum()),lambda_lower=str(lam),residual_upper=str(residual),
             trial_oscillation_upper=str(osc),area_upper=str(area),log_flat_factor_oscillation_upper=str(osc_all),
             max_flat_factor_upper=str(M),one_ppm_affine_chart_displacement_upper=str(delta),
             one_ppm_two_endpoint_world_loss_upper=str(loss),loss_over_this_diameter_cap=str(loss/cap),
             actual_marked_lower_bounds=row['endpoint']['signed'])
    (out/OUT).write_text(json.dumps(ans));print('one frozen target, full conductivity and trial residual, conditional marked displacement at one ppm',ans,flush=True)
if __name__=='__main__':main()
