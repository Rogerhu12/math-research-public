"""Two positive material coordinates on an actual off-grid physical function, with a fixed true reference."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve
import r939_project_the_true_rotated_differentials_of_a_thick_spindle_movie_onto_integrable_cartesian_sphere_changes as basis
import r939_evaluate_the_explicit_spindle_movie_at_paired_material_coordinates_and_move_its_true_principal_bending_peaks as shape


def branches(s,u,t,coeff,plan,X):
    s=np.asarray(s);u=np.asarray(u)
    if coeff is None:
        one=np.ones_like(s);z=np.zeros_like(s)
        return s,u,np.stack([one,z,z,z,z, z,one,z,z,z])
    bound=X.pole-X.inner*X.S;planrad=plan['radial'];na=plan['angular']
    h=basis.temporal(t,.5,plan['temporal']);cs=np.einsum('t,tnk->nk',h,coeff)
    B=basis.Basis(s,u,bound,planrad,na,quadrature=False)
    f,fs,fu,fss,fsu,fuu=[b@cs[:,0] for b in B.fields]
    Q=s+f
    H=basis.Basis(Q,u,bound,planrad,na,quadrature=False)
    g,gq,gu,gqq,gqu,guu=[b@cs[:,1] for b in H.fields]
    qs=1+fs;qu=fu
    A=u+g
    ass=gqq*qs**2+gq*fss
    asu=gqq*qs*qu+gqu*qs+gq*fsu
    auu=gqq*qu**2+2*gqu*qu+guu+gq*fuu
    return Q,A,np.stack([qs,qu,fss,fsu,fuu,gq*qs,1+gu+gq*qu,ass,asu,auu])


def compose(J,p):
    qs,qu,qss,qsu,quu,azs,azu,ass,asu,auu=[v[:,None] for v in p]
    X,V,U,SS,SU,UU=J
    return np.stack([X,V*qs+U*azs,V*qu+U*azu,
                V*qss+U*ass+SS*qs**2+2*SU*qs*azs+UU*azs**2,
                V*qsu+U*asu+SS*qs*qu+SU*(qs*azu+qu*azs)+UU*azs*azu,
                V*quu+U*auu+SS*qu**2+2*SU*qu*azu+UU*azu**2])


def guarded(coeff,plan,X):
    nr,na=plan['radial'],plan['angular'];bound=X.pole-X.inner*X.S
    B=basis.Basis(np.array([0.]),np.array([0.]),bound,nr,na,quadrature=False)
    nt=len(coeff)
    # Express every temporal control relative to the reference at 1/2; temporal basis is a partition of unity.
    # temporal(t)=original(t)−original(.5), with the final (dependent) function dropped.
    from scipy.interpolate import BSpline
    knots=np.r_[[0.]*4,np.linspace(0,1,plan['temporal']-2)[1:-1],[1.]*4]
    w=BSpline(knots,np.eye(len(knots)-4),3)(.5)
    c=np.concatenate([coeff,np.zeros_like(coeff[:1])]);c=c-np.einsum('t,tnk->nk',w,c)[None]
    f=c[:,:,0].reshape(len(c),-1,na);g=c[:,:,1].reshape(len(c),-1,na)
    k=B.knots
    radial=np.max(np.abs(3*np.diff(f,axis=1)/(k[4:-1]-k[1:-4])[None,:,None]))
    # 30 x^2(1-x)^2 / .35 is <= 1.875/.35.
    df=float(radial+(1.875/.35)*np.max(abs(f)))
    du=float(na*np.max(np.abs(g-np.roll(g,1,axis=2)))/(2*np.pi))
    return dict(max_radial_derivative=df,max_angular_derivative=du,min_det=(1-df)*(1-du))


def fit(X,blocks,plan,reference,fixed_metric,extra):
    rhs=None;total=None;nt=plan['temporal'];bound=X.pole-X.inner*X.S
    for z in blocks:
        s,u=z['s'],z['u'];B=basis.Basis(s,u,bound,plan['radial'],plan['angular'])
        b,bs,bu=B.fields[:3];gstar=fixed_metric(z)
        ci=basis.T(np.linalg.inv(np.linalg.cholesky(gstar)))
        D=[basis.mul(bs,ci[:,0,k])+basis.mul(bu,ci[:,1,k]) for k in range(2)]
        area=B.cell*np.sqrt(np.linalg.det(gstar))
        for i in range(0,len(z['times']),plan.get('time_stride',2)):
            t=float(z['times'][i])
            T=basis.temporal(t,reference,nt)
            if np.max(abs(T))<1e-12:continue
            J=extra(z,i)
            P=J[1:3].transpose(1,2,0)
            I=basis.T(P)@P
            S=basis.T(J[[3,4]].transpose(1,2,0))@P
            U=basis.T(J[[4,5]].transpose(1,2,0))@P
            dI=[basis.T(ci)@(d+basis.T(d))@ci for d in [S,U]]
            H=basis.T(ci)@I@ci
            rc=basis.T(ci)@I
            err=np.max(abs(np.linalg.eigvalsh(H)-1),axis=1)
            weight=area*(.2+4*(err/max(.01,err.max()))**plan['power'])
            first,bend,mass,_=basis.sub_blocks(J,gstar,B,plan['power'])
            reg=plan['smooth']**2*bend+.018*first+.003*mass
            local=sparse.kron(sparse.eye(2),reg,format='csr')
            f=np.zeros(2*B.n)
            for a,c in [(0,0),(1,1),(0,1)]:
                mult=1 if a==c else np.sqrt(2.)
                cols=[]
                for k in range(2):
                    col=basis.mul(b,dI[k][:,a,c])+basis.mul(D[c],rc[:,a,k])+basis.mul(D[a],rc[:,c,k])
                    cols.append(.5*mult*col)
                A=sparse.hstack(cols,format='csr')
                local+=basis.sparse_gram(A,weight)
                f+=A.T@(.5*mult*(float(a==c)-H[:,a,c])*weight)
            L=sparse.kron(sparse.csr_matrix(np.outer(T,T)),local,format='csr')
            v=np.outer(T,f).ravel()
            total=L if total is None else total+L
            rhs=v if rhs is None else rhs+v
    total+=sparse.eye(total.shape[0],format='csr')*.00012
    out=spsolve(total.tocsc(),rhs)
    if not np.all(np.isfinite(out)):raise ArithmeticError('nonfinite label solution')
    return out.reshape(len(T),2,B.n).transpose(0,2,1),float(np.linalg.norm(total@out-rhs)/np.linalg.norm(rhs))


def evaluate(X,s,u,t,rows,bend,coeff,plan):
    q,a,mapjet=branches(s,u,t,coeff,plan,X)
    J=shape.paired(X,t,q,a)
    Y=shape.apply(J,t,q,a,rows,bend)
    return compose(Y,mapjet)
