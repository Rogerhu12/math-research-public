"""Exact finite polynomial in the independent retraction amplitude on both grids of each actual finite surface."""
import itertools
import numpy as np

import r811_eight_marked_length_roots as roots
import r811_three_gram_rows_and_nested_full_operator as op


GRIDS=(('train',1),('validation',1),('validation',2),('train',2))


def polynomial(job,ph,d,q,purpose,ref):
    k=op.key(job,ph,d,purpose,ref,q);name='r811_true_linear_and_quadratic_full_material_amplitude'
    if job.p.filename(name,k).is_file():return job.p.get(name,k,None)
    base=op.reading(job,ph,d,purpose,ref,np.r_[q,0.])
    rep=job.rings.table(ph,d,ref,q)
    if not rep['regular']:raise roots.BranchUnavailable(rep['error'])
    g=job.raw.field(ph,d,purpose,ref)[1]['source']
    def compute():
        A=[];B=[]
        for side,st in zip((1,-1),base['halves'],strict=True):
            u=job.rings.displacement(ph,d,ref,q,g['ell'],g['sigma'],side,False)
            dt=u[2]/g['h'][...,None];dw=(u[1]-g['a'][...,None]*dt)/g['b'][...,None]
            T,W=st['T'],st['W'];mask=st['fixed'];dot=roots.vdot
            la=np.stack((2*dot(W,dw),dot(T,dw)+dot(W,dt),2*dot(T,dt)),axis=-1)
            lb=np.stack((dot(dw,dw),dot(dw,dt),dot(dt,dt)),axis=-1)
            A.append(np.r_[la.ravel(),(u[0,mask]/.05).ravel()])
            B.append(np.r_[lb.ravel(),np.zeros(3*np.count_nonzero(mask))])
        l=np.concatenate(A);v=np.concatenate(B);t=base['raw'];n=len(t)
        return dict(linear=l,quadratic=v,rows=n,coefficients=np.array(
                [t@t,2*(t@l),l@l+2*(t@v),2*(l@v),v@v])/n)
    return job.p.get(name,k,compute)


def real_unit_roots(coeff):
    c=np.trim_zeros(np.asarray(coeff),'b')
    if len(c)<2:return []
    out=np.polynomial.polynomial.polyroots(c)
    return [float(z.real) for z in out if abs(z.imag)<1.e-9 and 0.<z.real<1.]


def seeds(job,ph,d,q,carried):
    """Minimise the maximum of the four actual squared RMS polynomials on [0,1].

    Stationary points and pairwise crossings suffice in exact arithmetic.
    All selected floating amplitudes are independently realised on the actual
    surfaces, including both endpoints, before any winner is admitted.
    """
    key=[ph,d,job.level,job.array_id(q)]
    z=[polynomial(job,ph,d,q,p,r) for p,r in GRIDS];kind='r811_actual_finite_amplitudes_from_four_actual_grid_quartics'
    def solve():
        c=[p['coefficients'] for p in z];tests={0.,1.}
        for p in c:tests.update(real_unit_roots(np.polynomial.polynomial.polyder(p)))
        for a,b in itertools.combinations(c,2):tests.update(real_unit_roots(a-b))
        t=np.array(sorted(tests));f=np.array([np.polynomial.polynomial.polyval(t,v) for v in c])
        return dict(amplitudes=t,estimated_mse=f,chosen=float(t[np.argmin(np.max(f,axis=0))]))
    sel=job.p.get(kind,key,solve);options=np.unique([0.,1.,sel['chosen'],carried])
    trials=[]
    for t in options:
        x=np.r_[q,t];v=job.readings(ph,d,x);y=[p['rms'] for p in v]
        measured=np.square(y)
        pred=np.asarray([np.polynomial.polynomial.polyval(t,p['coefficients']) for p in z])
        err=float(np.max(abs(measured-pred)))
        if err>3.e-10*max(1.,float(np.max(measured)),float(np.max(abs(pred)))):
            raise ArithmeticError('Amended finite positions differ from the actual four directed Gram polynomials.')
        trials.append(dict(tau=float(t),q=job.array_id(x),rms=y,peaks=[p['maximum'] for p in v],
                           amplitude_mse_check=err))
    return trials
