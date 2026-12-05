"""Take a single coupled step with the genuine initial first form and actual support and material variables."""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import r939_couple_changes_of_the_actual_initial_induced_metric_to_all_moving_outer_parallel_surfaces_and_two_ordered_material_labels as data

def direction(states,r,options):
    count=len(states);S=states[0];k=S['coef'].shape[-1];n=k+18;nd=count*n
    mats=[];rhs=[];loss=[]
    def addlocal(i,M,b):
        M=sparse.csr_matrix(M);w=M.shape[0]
        if M.shape[1]==k:M=sparse.hstack((M,sparse.csr_matrix((w,18))),format='csr')
        B=sparse.hstack((sparse.csr_matrix((w,i*n)),M,sparse.csr_matrix((w,(count-1-i)*n))),format='csr')
        mats.append(sparse.hstack((B,-B,sparse.csr_matrix((w,1))),format='csr'));rhs.append(np.broadcast_to(b,(w,)))
    for i,s in enumerate(states):
        B=s['body'].B;C=s['body'].C;Q=s['coef'].reshape(C.size,k);cur=C.ravel()
        def preserve(M,b,tol):
            a=M@Q;bb=b-M@cur
            addlocal(i,a,np.maximum(bb,-tol)+tol)
        eye=sparse.eye(B.na);R=sparse.kron(sparse.eye(B.nr),B.radius_controls(),format='csr')
        preserve(-R,-.002,1e-7)
        D=sparse.kron(B.D2,eye,format='csr')
        preserve(D,1/(2*r)-.003,1e-7);preserve(-D,64.,1e-7)
        zy=np.repeat(np.sqrt((s['budget']-r)**2-B.zg**2),B.na)
        preserve(sparse.eye(C.size),zy,1e-7);preserve(-sparse.eye(C.size),-.001,1e-7)
        y=sparse.kron(sparse.eye(B.nr),B.angle(np.array([np.pi/2]),0),format='csr')
        preserve(y,s['slab']-r,1e-7)
        rows,bias=s['grafts'];p=rows[1]@cur+bias[1];v=rows[2]@cur+bias[2];a=np.hypot(1,p);Bend=1/(2*r)
        Dc=rows[2]-sparse.diags(Bend*3*p*a)@rows[1]
        b=np.maximum(.0002,Bend*a**3-v-.001)
        addlocal(i,Dc@Q,b)
        if i:
            log,gr=data.spectral_rows(S['G'],S['dG'],s['G'],s['dG'],k,i,count)
            log=log.ravel()
            for sign in (-1.,1.):
                ids=np.argsort(sign*log)[-min(len(log),options['rays']):]
                G=sparse.csr_matrix(sign*gr[ids]);mats.append(sparse.hstack((G,-G,-np.ones((len(ids),1))),format='csr'))
                rhs.append(-sign*log[ids]);loss.append(float((sign*log).max()))
    C0=np.zeros((2*count,nd))
    for i in range(count):
        idx=np.arange(i*n,(i+1)*n);C0[2*i,idx[:k]]=1.;C0[2*i+1,idx[k:]]=1.
    mats.append(sparse.csr_matrix(np.column_stack((C0,C0,np.zeros(2*count)))))
    rhs.append(np.tile(options['sum_amplitudes'],count))
    penalty=np.tile(np.r_[np.full(k,.012),np.full(18,.006)],count)
    sol=linprog(np.r_[penalty,penalty,1.],A_ub=sparse.vstack(mats,format='csr'),b_ub=np.concatenate(rhs),bounds=[(0,None)]*(2*nd+1),method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    coeff=(sol.x[:nd]-sol.x[nd:2*nd]).reshape(count,n)
    return coeff,dict(initial_max_log=float(max(loss)),linear_max_log=float(sol.x[-1]),total_increment=float(abs(coeff).sum()),
                      number_of_cuts=sum(m.shape[0] for m in mats))
