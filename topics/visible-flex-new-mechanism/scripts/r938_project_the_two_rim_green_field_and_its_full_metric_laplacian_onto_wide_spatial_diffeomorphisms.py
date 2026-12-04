"""Project a genuine two-rim Poisson field onto physical ball maps, with the current continuous peaks included."""
import numpy as np
from scipy.linalg import solve
import r938_fit_the_actual_wide_sphere_to_its_repaired_metric_by_full_ball_diffeomorphisms_fixing_both_donors as parent

fit=parent.fit
sphere=parent.sphere


def projection(work,grids,controls,R,b,op):
    n=len(controls);matrix=np.eye(n)*op['ridge'];rhs=np.zeros(n)
    def add(D,r,weight):
        nonlocal matrix,rhs
        D=np.asarray(D).reshape(-1,n);r=np.asarray(r).reshape(-1)
        scale=weight/max(1,len(r))
        matrix+=scale*(D.T@D)
        rhs-=scale*(D.T@r)
    constraints=[]
    for g in work:
        raw,kind,C,trust=fit.systems(g,controls,R,b,op)
        for k,weight in enumerate(op['physical_weights']):
            take=kind==k
            if not np.any(take):continue
            val=raw[take];peak=max(val.max(),.03)
            active=(val>max(.02,peak*op['active_fraction']))
            if not np.any(active):continue
            add(C[take][active]/peak,val[active]/peak,weight)
        t=trust[np.max(abs(trust),axis=1)>1e-12]
        constraints.append(t)
        add(t,np.zeros(len(t)),op['physical_regularizer'])
    diag=[]
    for W,target,x,u,metric in grids:
        nx,nu=W.shape[1:3]
        # Include all endpoints, the nearest physical peaks and a uniform
        # tensor subgrid. Work at identical registered material arguments.
        ix=np.unique(np.r_[np.linspace(0,nx-1,min(op['project_x'],nx),dtype=int),
                np.argsort(abs(x-.9785443970915914))[:3],np.argsort(abs(x-.9509959847629174))[:3]])
        iu=np.unique(np.r_[np.linspace(0,nu-1,min(op['project_u'],nu),dtype=int),
                np.argmin(abs(u-1.4718592581528003)),np.argmin(abs(u-.8189155807369424))])
        W=W[:,ix][:,:,iu];target=target[:,ix][:,:,iu]
        A,Q,At,Qt=metric.read(x[ix]);w=np.sqrt(np.maximum(1e-11,np.gradient(x[ix]))[:,None]*np.maximum(1e-11,np.gradient(u[iu]))[None,:])
        w=w/np.sqrt(np.mean(w*w))
        def channels(Z):
            shape=lambda v:v[:,None,None]
            lap=Z[3]/shape(A)+Z[5]/shape(Q)+shape((Qt/Q-At/A)/(2*A))*Z[1]
            return [Z[0],Z[1]/shape(np.sqrt(A)),Z[2]/shape(np.sqrt(Q)),lap]
        residual=channels(W-target)
        cols=[[] for _ in residual]
        for term in controls:
            delta=sphere.derivative(W.reshape(6,-1,3),term,R).reshape(W.shape)
            for col,field in zip(cols,channels(delta),strict=True):col.append(field)
        norms=[]
        for vals,blocks,weight in zip(residual,cols,op['green_weights'],strict=True):
            scale=max(np.sqrt(np.average(np.sum(vals**2,axis=-1),weights=w*w)),.02)
            norms.append(float(scale))
            dp=np.stack(blocks,axis=-1)*(w/scale)[:,:,None,None]
            add(dp,vals*(w/scale)[:,:,None],weight)
        diag.append(dict(size=[len(ix),len(iu)],incoming_rms=norms))
    direction=solve(matrix,rhs,assume_a='pos',check_finite=True)
    max_abs=np.max(abs(direction))
    ratio=min(1.,op['coefficient_limit']/max(max_abs,1e-16))
    pre=direction*ratio
    worst=max(float(np.max(abs(T@pre))) for T in constraints if len(T))
    trust_scale=min(1.,1/max(worst,1e-16))
    return pre*trust_scale,dict(controls=n,raw_max=float(max_abs),coefficient_scale=float(ratio),
        physical_trust_before=float(worst),physical_trust_scale=float(trust_scale),green_projections=diag)


def compare(W,Y,metric,x,u):
    A,Q,At,Qt=metric.read(x);scale=lambda v:v[:,None,None]
    E=W-Y
    lap=E[3]/scale(A)+E[5]/scale(Q)+scale((Qt/Q-At/A)/(2*A))*E[1]
    measure=np.gradient(x)[:,None]*np.gradient(u)[None,:]*np.sqrt(A*Q)[:,None]
    def avg(x):return float(np.sqrt(np.average(np.sum(x*x,axis=-1),weights=measure)))
    return [avg(E[0]),avg(E[1]/scale(np.sqrt(A))),avg(E[2]/scale(np.sqrt(Q))),avg(lap)]
