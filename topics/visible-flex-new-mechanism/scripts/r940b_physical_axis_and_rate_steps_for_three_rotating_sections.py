"""Select all three section axes and their two independent rate ratios on the actual parent trajectory."""
import numpy as np
from scipy.optimize import linprog
from r940b_three_noncommuting_spatial_rates_and_the_exact_primitive_of_the_closed_ring_frame import ThreeAxis,align_basis
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


@measured('B0_true_spectral_curvature_and_ordered_ball_response_of_three_noncoplanar_section_rates')
def fit_rates(initial,co,p,xg,ph,S,h,D,source_pairs,orientation):
    axes=initial.axes.copy();rate=initial.base_rates.copy()
    tangent=np.array([align_basis(v) for v in axes])
    def op_at(z):
        spatial=axes+np.einsum('ijk,ij->ik',tangent,z[:6].reshape(3,2))
        r=rate.copy();r[1:]*=np.exp(z[6:])
        return ThreeAxis(p,xg,initial.labels,initial.goal,initial.rim,initial.degree,spatial,r)
    def residual(op):
        rows=[]
        for t,x in ph:
            Y=op.apply(x,S,t,co)
            ev,k,_,_,n=spectra(Y,h)
            rows.extend([-ev[:,0],ev[:,1],2.5*(.1*D*(-k[:,0])-1.),2.5*(.1*D*k[:,1]-1.)])
            if len(source_pairs):
                a,b,sg=source_pairs.T
                diff=Y[b,0]-Y[a,0]
                excess=2.*.1*D*sg*orientation[a]*np.sum(diff*n[a],axis=1)-np.sum(diff*diff,axis=1)
                rows.append(60.*excess/D**2)
        return np.concatenate(rows)
    q=np.zeros(8);op=initial;v=residual(op);hist=[]
    for it in range(2):
        ids=np.unique(np.r_[np.argsort(v)[-85:],np.linspace(0,len(v)-1,100,dtype=int)])
        columns=[];usable=[];eps=.001
        for j,e in enumerate(np.eye(8)):
            try:
                hi=residual(op_at(q+eps*e));lo=residual(op_at(q-eps*e))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError):
                continue
            usable.append(j);columns.append((hi[ids]-lo[ids])/(2.*eps))
        if not columns:break
        jac=np.stack(columns,axis=1)
        k=len(usable);bounds=np.where(np.asarray(usable)<6,.22,.32)
        fit=linprog(np.r_[np.zeros(k),1.],A_ub=np.column_stack((jac,-np.ones(len(ids)))),
                    b_ub=-v[ids],bounds=[(-w,w) for w in bounds]+[(0.,None)],method='highs')
        if not fit.success:break
        move=np.zeros_like(q);move[usable]=fit.x[:-1]
        base=float(np.max(v));best=None;trials=[]
        for gain in (.15,.4,.75,1.):
            z=q+gain*move
            try:
                new=op_at(z);vv=residual(new)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as er:
                trials.append(dict(gain=gain,error=str(er)));continue
            score=float(np.max(vv));trials.append(dict(gain=gain,score=score))
            if score<base-1.e-8 and (best is None or score<best[0]):best=(score,z,new,vv)
        hist.append(dict(start=base,model=float(fit.fun),active=len(ids),available=usable,
                         rate_and_spatial_axis_step=move,trial=trials))
        if best is None:break
        _,q,op,v=best
    return op,hist
