"""Full shape and action Jacobians with independently rebuilt two-sided physical observations."""
import numpy as np
from scipy.optimize import linprog
from r885_complete_named_scientific_operands import aid
from r930_registered_cartesian_surface_and_full_orbit import World

FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)
GROUPS=('rows','hessian','generator_one_form','actual_lie','three_gram','physical','hard_six','phase_six')


def shifted(W,d,h):
    n=len(W.q)
    return World(W.book,W.labels,W.q+h*d[:n],W.action.degrees,W.action_q+h*d[n:])


def derivative(O,W,F,P,d,h,tries):
    key=[O.id,W.tag(),None if F is None else F.tag(),list(P),aid(d),float(h),tries]
    def read():
        history=[]
        for _ in range(tries):
            try:
                a=O.read(shifted(W,d,hcur[0]),F,P);b=O.read(shifted(W,d,-hcur[0]),F,P)
                out={k:(a[k]-b[k])/(2*hcur[0]) for k in GROUPS}
                if not all(np.isfinite(v).all() for v in out.values()):raise ArithmeticError('nonfinite signed field')
                return dict(columns=out,actual_step=hcur[0],failed_larger=history)
            except FAIL as e:
                history.append([hcur[0],str(e)]);hcur[0]*=.5
        raise ValueError('two-sided full verification failed: '+str(history))
    hcur=[h]
    return O.book.unit('R930_two_full_signed_world_and_action_observations',key,read)


def operator(O,W,F,P,cfg):
    n=len(W.q)+len(W.action_q);key=[O.id,W.tag(),None if F is None else F.tag(),list(P),cfg]
    def build():
        cols={k:[] for k in GROUPS}
        costs=[];analytical=[]
        for i in range(n):
            d=np.zeros(n);d[i]=1.
            r=derivative(O,W,F,P,d,cfg['column_step'],cfg['halvings'])
            costs.append(r['actual_step'])
            for name in GROUPS:cols[name].append(r['columns'][name].ravel())
            if i<len(W.q):
                # At fixed raw material nodes the full shape derivative also has an
                # independent analytic value, including motion of the fitted potential.
                ana=O.fit(W,W.labels[i])['delta_hessian']
                er=ana-r['columns']['hessian']
                analytical.append(dict(label=list(W.labels[i]),max=float(np.max(abs(er))),
                    relative=float(np.linalg.norm(er)/max(1.,np.linalg.norm(ana)))))
        J={name:np.stack(vec,axis=1) for name,vec in cols.items()}
        residual=O.read(W,F,P)['rows']
        U,s,V=np.linalg.svd(J['rows'],full_matrices=False)
        if (len(s)!=n or not np.isfinite(s).all() or s[0]<=0.):
            raise ArithmeticError('complete shape and action spectrum unavailable')
        return dict(columns=J,steps=costs,analytic_shape_hessian=analytical,
                    spectrum=s,right_vectors=V,UTresidual=U.T@residual)
    return O.book.unit('R930_entire_shape_and_clock_model_with_every_original_column',key,build)


def check(O,W,F,P,m,seed,cfg):
    key=[O.id,W.tag(),None if F is None else F.tag(),list(P),seed,cfg]
    def verify():
        rng=np.random.default_rng(seed)
        d=rng.normal(size=len(W.q)+len(W.action_q));d/=np.linalg.norm(d)
        errors=[]
        for candidate_h in cfg['independent_steps']:
            r=derivative(O,W,F,P,d,candidate_h,cfg['halvings']);e={}
            for name in GROUPS:
                truth=r['columns'][name].ravel();model=m['columns'][name]@d
                e[name]=dict(relative=float(np.linalg.norm(truth-model)/max(1.,np.linalg.norm(truth))),
                             peak=float(np.max(abs(truth-model))))
            errors.append(dict(actual_step=r['actual_step'],groups=e))
        ok=any(all(a['relative']<=cfg['verification_tolerance'] for a in x['groups'].values()) for x in errors)
        shape_ok=all(z['relative']<=cfg['verification_tolerance'] for z in m['analytic_shape_hessian'])
        return dict(seed=int(seed),direction=d.tolist(),signed=errors,all_groups_passed=ok,shape_hessian_passed=shape_ok)
    return O.book.unit('R930_independent_complete_material_six_Gram_Hessian_and_physical_direction',key,verify)


def proposal(O,W,F,P,m,kind,trust):
    key=[O.id,W.tag(),None if F is None else F.tag(),list(P),kind,trust]
    def form():
        residual=O.read(W,F,P)['rows'];J=m['columns']['rows'];s=m['spectrum']
        if kind=='whole_max':
            n=min(320,len(residual));sel=np.argpartition(abs(residual),-n)[-n:];A=J[sel];b=residual[sel]
            A=np.r_[np.c_[A,-np.ones(n)],np.c_[-A,-np.ones(n)]]
            lp=linprog(np.r_[np.zeros(J.shape[1]),1.],A_ub=A,b_ub=np.r_[-b,b],
                    bounds=[(-trust,trust)]*J.shape[1]+[(0,None)],method='highs')
            if not lp.success:raise ArithmeticError(str(lp.message))
            step=lp.x[:-1]
        else:
            ridge=max(1.e-11,s[0]*float(kind))
            step=-m['right_vectors'].T@((s/(s*s+ridge*ridge))*m['UTresidual'])
        return step*min(1.,trust/max(np.linalg.norm(step),1.e-16))
    return O.book.unit('R930_complete_space_physical_and_material_proposal',key,form)
