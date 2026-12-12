"""Move a rolling torus in three dimensions using a certified auxiliary flat chart and the actual phasewise harmonic coordinate mismatch."""
from fractions import Fraction
from pathlib import Path
import json,subprocess
import numpy as np
from scipy.ndimage import gaussian_filter
from flint import arb
import actual_anchored_shape_driver as actor
from harm_world import Periods
from true_product_reference_curvature import piece
from verified_cardinal_second_differences import OLD,NEW,TEST,digest

law=actor.law
OUT='true_auxiliary_flat_chart_and_independent_harmonic_transport_world_changes_of_the_anchored_torus.json'
PAR='new_closed_torus_from_a_certified_auxiliary_flat_chart_and_true_normal_density_displacement.npz'
CHART='closed_auxiliary_flat_torus_and_periodic_harmonic_trial.npz'
PARENT_MEASURE='retained_initial_ellipticity_and_conditional_flat_coordinate_window.json'
data={}
def exact(v):
    x=Fraction.from_float(float(v));return arb(x.numerator)/x.denominator
def prepare(meta,world_sha,endpoint):
    old=json.loads((Path('previous')/PARENT_MEASURE).read_text())
    if not old['finished'] or not (arb(old['lambda_lower'])>arb(24836)/100000 and arb(old['one_ppm_affine_chart_displacement_upper'])<arb(16246)/10**9):raise ValueError('different original ellipticity or harmonic chart displacement')
    base=json.loads((Path('previous')/actor.anchor.OUT).read_text())
    if old['world']!=base['hash']:raise ValueError('wrong initial harmonic donor')
    ref=meta['reference_controls'];rd=int(meta['reference_spatial_denominator']);pr=tuple(map(int,meta['initial_product']));f=meta['log_metric'];fd=int(meta['log_metric_denominator'])
    sh=tuple(ref.shape[1:3]);q=law.grid(sh,0.);B=law.Basis(q,*sh,2)
    source=Path('previous')/CHART
    with np.load(source,allow_pickle=False) as z:
        if str(z['physical_parent'].item())!=world_sha:raise ValueError('saved harmonic chart is bound to another physical world')
        ctrl=z['controls'];unit=int(z['unit']);sa,sb,den=map(int,z['flat_form'])
        if ctrl.shape!=(*sh,2) or unit!=2**28 or den!=unit or sa<=0 or abs(ctrl).max()>=2**50:
            raise ValueError('invalid original chart array')
    qa=sa/unit;qb=sb/unit
    data.update(q=q,B=B,refH=np.array([np.log((1+qb*qb)/qa),-qb]))
    data['potential']=(B.b[0]@(ctrl.reshape(-1,2)/unit)).reshape(*sh,2)
    (ctrl.astype('<f8')/unit).tofile('auxiliary-harmonic-map.f64');(ref.astype('<f8')/rd).tofile('potential-reference.f64')
    Path('static-log-factor.meta').write_text(f'{f.shape[0]} {f.shape[1]} {fd}\n'+' '.join(map(str,f.ravel()))+'\n')
    Path('auxiliary-chart.meta').write_text(' '.join(map(str,(*sh,*pr,sa,sb)))+'\n')
    base=Path('original_registered_tensor.cpp');code=base.read_text();card=Path('certified_cardinal_power_and_affine_law.hpp').read_text()
    if digest(base)!='ff225b5416262b8f88e75d9bfd218c6d157641b5' or code.count(OLD)!=1:raise ValueError('unrecognized cardinal two-jet backend')
    code=code.replace(OLD,NEW)
    prefix=code[:code.index('V3 eval_cell(')]+piece(card,'struct PowerNet {','V3 eval_cell(')+piece(code,'I ip(const V3&','struct BadDirection{')+piece(code,'void read_values(','void prepare_slopes(')
    Path('product_curvature_prefix.hpp').write_text(prefix)
    gauss=Path('frozen_product_curvature.cpp').read_text()
    if gauss.count('bool connection(')!=1:raise ValueError('changed product curvature interface')
    Path('auxiliary-chart-cover.cpp').write_text(gauss[:gauss.index('bool connection(')]+TEST+Path('auxiliary_chart_and_world_lipschitz.cpp').read_text())
    subprocess.run(['g++','-O3','-std=c++17','-fopenmp','-ffp-contract=off','-fno-fast-math','auxiliary-chart-cover.cpp','-o','auxiliary-chart-cover'],check=True)
    for shift in range(23):
        current_unit=unit*(1<<shift);(ctrl.astype('<f8')/current_unit).tofile('auxiliary-harmonic-map.f64')
        outcome=subprocess.run(['./auxiliary-chart-cover'])
        if outcome.returncode==0:break
        if outcome.returncode!=5:raise RuntimeError(('interval chart code rejected its arithmetic',outcome.returncode))
    else:raise ArithmeticError('no directed degree-one auxiliary chart on the actual target')
    data['potential']=(B.b[0]@(ctrl.reshape(-1,2)/current_unit)).reshape(*sh,2)
    np.savez_compressed(Path('world')/CHART,controls=ctrl,unit=current_unit,flat_form=np.array([sa,sb,unit]),physical_parent=world_sha)
    print('original saved auxiliary-chart control shape and retained dyadic multiplier',ctrl.shape,shift,flush=True)
    table=np.loadtxt(Path('world')/'true-periodic-auxiliary-chart-tile-bounds.txt',ndmin=2)
    if table.shape!=(np.prod(sh),6) or not np.array_equal(table[:,0],np.arange(len(table))) or not np.isfinite(table).all() or not np.all(table[:,1]==2*table[:,2]-1) or table[:,2].min()<1 or table[:,5].min()<=0:raise ValueError('incomplete positive chart')
    kk=exact(max(table[:,3]));wl=exact(max(table[:,4]));lam=arb(24836)/100000;delta=arb(16246)/10**9
    eps=arb(1)/10**6;near=((1+eps)/(1-eps)).sqrt();normalized=delta*near.sqrt()/lam.sqrt()
    result=dict(actual_raw_chart_run=48998522514,chart_gain_denominator=1<<shift,visits=int(table[:,1].sum()),leaves=int(table[:,2].sum()),flat_form=[sa,sb,unit],positive_jacobian=str(exact(min(table[:,5]))),distortion=str(kk),reference_inverse_world_lip=str(wl),physical_parent=world_sha)
    if (kk/2).exp()*normalized<1:
        loss=2*(1+eps).sqrt()*wl*(arb.pi()*arb(1).exp()).sqrt()*((normalized.log()/kk).exp())
        den=Fraction(*endpoint['endpoint']['D_rational'])
        result.update(two_world_ends_loss=str(loss),relative_loss=str(loss/(arb(den.numerator)/den.denominator)))
    print('auxiliary flat chart and complete marked displacement estimate',result,flush=True)
    return result
def physical_modes(net,B,W,full,WF,sh):
    X=data['B'].jets(net);T=X[:,1:3];S=T.reshape(*law.SH,2,3);P=Periods(S)
    g=T@T.swapaxes(-1,-2);density=np.sqrt(np.linalg.det(g));N=np.cross(T[:,0],T[:,1])/density[:,None]
    II=np.stack([np.einsum('bi,bi->b',N,X[:,j]) for j in (3,4,4,5)],axis=1).reshape(-1,2,2)
    trace=np.einsum('bij,bij->b',np.linalg.inv(g),II)
    diff=data['potential']-(P.U-data['q'].reshape(*law.SH,2)-[.125,0.]);diff-=diff.mean((0,1))
    D=P.D.reshape(-1,2,2)
    v=np.linalg.solve(D@D.swapaxes(-1,-2)+.0001*np.eye(2),D@diff.reshape(-1,2,1))[:,:,0]
    trans=np.einsum('bi,bij->bj',v,T).reshape(*law.SH,3)
    # The second field corrects the actual area derivative induced by the first material transport.
    td=full.jets(trans)[:,1:3]
    div=np.einsum('bij,bij->b',np.linalg.inv(g),T@td.swapaxes(-1,-2))
    mismatch=np.log(density*np.linalg.det(WF))+div
    val,J,res=actor.quantities(B.jets(net)[:,1:3],sh,B)
    normal=N.reshape(*law.SH,3);displacement=(mismatch*trace/(trace*trace+.0625)).reshape(law.SH)
    period_grad=(val[:2]-data['refH'])@J[:2].reshape(2,-1)
    shape_grad=(period_grad.reshape(*law.SH,3)*normal).sum(2)
    fields=[trans,gaussian_filter(displacement,1.2,mode='wrap')[:,:,None]*normal,gaussian_filter(shape_grad,1.8,mode='wrap')[:,:,None]*normal]
    whitened=WF@T;ev,V=np.linalg.eigh(whitened@whitened.swapaxes(-1,-2))
    for side,sg in ((0,-1),(1,1)):
        err=sg*(ev[:,side]-1);w=np.exp((err-err.max())/.014);w/=w.sum()
        u=np.einsum('bi,bij->bj',V[:,:,side],WF);dir=np.einsum('bi,bij->bj',u,T)
        grad=actor.pull(full,2*sg*w[:,None,None]*u[:,:,None]*dir[:,None,:])
        fields.append(gaussian_filter(grad,(1.6,1.6,0.),mode='wrap'))
    fields=np.array([v-v.mean((0,1)) for v in fields])
    fields/=np.maximum(1.e-16,np.linalg.norm(fields,axis=-1).reshape(5,-1).max(1))[:,None,None,None]
    return fields,val,np.einsum('aijk,bijk->ab',J,fields),res,int(np.prod(law.SH))
if __name__=='__main__':
    actor.main(physical_modes,prepare,OUT,PAR,'auxiliary_chart_normal_transport')
