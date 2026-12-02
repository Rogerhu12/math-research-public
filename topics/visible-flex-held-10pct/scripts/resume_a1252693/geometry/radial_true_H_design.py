"""Compute a fixed-metric height proposal using all physical slope/second modes and the attained shoulder support budget."""
import argparse
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from annulus_lobatto import assemble
from fixed_native_annulus_multiplier import exact,metric_bounds
from radial_paid_return import sha,read,word,put,peak
from radial_true_outer_columns import model_at
from radial_positive_lift import screen

def main(a):
    md,t,y,v,sl,ss,bind=model_at(a.ring,a.native);m=md.M
    arc=read(a.outer/'center.json');orth=read(a.outer/'outer-dn.json');sc=read(a.physical/'center.json');sj=read(a.physical/'shoulder-dn.json')
    assert arc['field']==bind['field']==sc['field'] and arc['metric']==sc['metric']==bind['metric']
    assert arc['actual_joint']==sc['joined']==bind['actual_joint'] and arc['true_port_J']==bind['true_port_J']==orth['new_native_analytic_J']
    assert orth['center']==sha(a.outer/'center.json') and sj['center']==sha(a.physical/'center.json')
    assert sj['all_columns']==m and sj['actual_rows']==sc['rows'] and max(sj['original_backward'])<=2e-12
    assert orth['original_equations_per_column']==bind['unforced_rows'] and orth['maximum_original_blockwise_backward']<1e-8
    cp=a.outer/'outer-dn.npz';sp=a.physical/'shoulder-dn.npz';ap=a.outer/'all-annular-H-columns.npz'
    assert sha(cp)==orth['packet'] and sha(sp)==sj['packet'] and sha(ap)==orth['all_columns']
    with np.load(cp) as z:Jt=z['J'];vt=z['value'];H=z['physical_H']
    with np.load(sp) as z:
        Js=z['J'];vs=z['value'];Gz=z['support_gap_height_jacobian'];assert word(z['H'])==word(H)==arc['terminal_H']==sc['H']
    actual=read(a.shoulder/'angular-joint.json');meta=read(a.shoulder/'dirichlet-001/summary.json')
    assert sha(a.shoulder/'angular-joint.json')==sc['same_height_joint'] and meta['raw_sha256']==sc['actual_shoulder']
    b1=np.asarray(actual['actual_slope_coefficients']);b2=np.asarray(actual['actual_second_coefficients']);J=Js-Jt
    assert peak(np.r_[b1[1:],b2[1:],b1[0],b2[0]]-(vs-vt)[:2*m+2])<2e-8
    M1=np.vstack((J[2*m],J[:m]));M2=np.vstack((J[2*m+1],J[m:2*m]))
    j=np.arange(m+1);phi=np.linspace(0,np.pi,2049);C=np.cos(phi[:,None]*j[None,:])
    def norms(c):
        observed=peak(C@c);return dict(all_coefficients=c.tolist(),mean=float(c[0]),sample=observed,
                                      interpolated_upper=observed+np.pi**2/(8*2048**2)*float(abs(c)@j**2))
    G0=sc['old_G'];Gmin=G0-.0001
    nominal=np.linalg.lstsq(M1[1:],-b1[1:],rcond=1e-13)[0]
    unit=np.maximum.reduce((abs(nominal),.35*abs(H),max(abs(H[0]),1e-8)*2e-7/(j[1:]**2)))
    rows=[];bounds=[]
    for b,M in ((b1,M1),(b2,M2)):
        for c,V in ((C@b,C@M),(b,M),(b[:1],M[:1])):
            norm=max(peak(c),1e-12)
            for sign in (1.,-1.):
                rows.append(np.column_stack((sign*V*unit/norm,-np.ones(len(c)))));bounds.append(-sign*c/norm)
    rows.append(np.r_[-Gz*unit/(G0-Gmin),0.][None,:]);bounds.append(np.array([1.]))
    opt=linprog(np.r_[np.zeros(m),1.],A_ub=np.vstack(rows),b_ub=np.concatenate(bounds),bounds=[(-1.,1.)]*m+[(0,None)],method='highs')
    if not opt.success:raise ArithmeticError(opt.message)
    raw=opt.x[:m]*unit
    a.out.mkdir(exist_ok=False,parents=True)
    g=read(a.ring/'geometry-000.json')
    # R194 bounds include the exact and the numerical chart origin on each cell.
    wu=np.asarray([float(q) for q in metric_bounds(g,t,exact(md.ri))])
    with np.load(ap) as z:
        assert word(z['x'])==word(t) and z['source'].item()==orth['center']
        dY=z['dY'];dV=z['dV']
    baseS=screen(t,y,v,wu);options=[];selected=None
    for step in range(20):
        factor=2.**-step;HH=H+factor*raw;dH=HH-H
        ys=y+dY@dH;vv=v+dV@dH;S=screen(t,ys,vv,wu);md.H[:]=HH
        F,D=assemble(md,t,np.c_[ys,vv],1.);s1=norms(b1+M1@dH);s2=norms(b2+M2@dH);G=G0+float(Gz@dH)
        row=dict(fraction=factor,max_height_change=peak(dH),linear_G=G,linear_slope=s1,linear_second=s2,trial_S_screen=S,
                 trial_original_rows=F.size,trial_original_residual=peak(F),trial_D=D,trial_old_native_BC=peak(F.reshape(len(t),-1)[-1,y.shape[1]:]))
        options.append(row)
        if G>=Gmin-2e-12 and D>0 and S[0]>.5*baseS[0] and s1['sample']<norms(b1)['sample'] and s2['sample']<norms(b2)['sample']:
            selected=row;break
    metadata=dict(source=sha(Path(__file__)),field=bind['field'],metric=bind['metric'],native=bind['native'],true_port_J=bind['true_port_J'],
             annular_J=sha(cp),all_annular_columns=sha(ap),shoulder_J=sha(sp),physical_shoulder=sc['actual_physical'],G=G0,Gmin=Gmin,
             base_S_screen=baseS,initial_slope=norms(b1),initial_second=norms(b2),LP_objective=float(opt.fun),proposal=raw.tolist(),
             all_49_slope_rows=m+1,all_49_second_rows=m+1,possible_fractions=options,selected_fraction=None if selected is None else selected['fraction'])
    put(a.out/'design.json',metadata)
    if selected is not None:
        np.savez_compressed(a.out/'linear-trial.npz',x=t,y=ys.T,dy=vv.T,Hphysical=HH,source=sha(a.out/'design.json'),metric=bind['metric'])
        put(a.out/'target.json',dict(metric=bind['metric'],parent_field=bind['field'],parent_native=bind['native'],parent_shoulder=sc['actual_shoulder'],
            parent_support=G0,support_floor=Gmin,parent_G_gradient=Gz.tolist(),fixed_peak_hex=float(meta['peak']).hex(),
            fixed_turn_caps_hex=[float(v).hex() for v in meta['turn_caps']],target_height_hex=[float(v).hex() for v in HH],
            trial=sha(a.out/'linear-trial.npz'),design=sha(a.out/'design.json')))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('ring','native','shoulder','outer','physical','out'):p.add_argument('--'+n,type=Path,required=True)
    main(p.parse_args())
