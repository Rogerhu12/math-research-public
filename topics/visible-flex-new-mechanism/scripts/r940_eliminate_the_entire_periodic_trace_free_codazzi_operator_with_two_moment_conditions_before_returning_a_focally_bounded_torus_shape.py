"""A full periodic trace/trace-free Codazzi elimination on the true two-label metric.

Two compatibility rows and both trace-free homogeneous modes remain explicit.
Both strong finite Codazzi components have the original physical weight.
"""
from pathlib import Path
from fractions import Fraction
import json
import time
import numpy as np
from scipy import linalg,sparse
import clarabel
import r940_enforce_one_elliptic_sign_on_all_five_torus_shapes_and_eliminate_the_gauss_and_focal_equations_before_periodic_reconstruction as prev
old=prev.old;co=prev.co;CAP=prev.CAP

class Kernel:
    def __init__(self,S):
        N=S.N;cod=S.cod
        B=(cod[:,:N]+cod[:,2*N:]).toarray()
        D=sparse.hstack([cod[:,:N]-cod[:,2*N:],cod[:,N:2*N]]).toarray()
        U,s,Vt=linalg.svd(D,full_matrices=False,lapack_driver='gesdd',check_finite=False)
        # Hard-retain the final two singular channels: their *actual* singular
        # values enter the compatibility rows, including truncation splitting.
        if s[-3]<1e-10*s[0]:raise ArithmeticError(('more unresolved Codazzi channels',s[-6:]))
        P=-(Vt[:-2].T/s[:-2])@(U[:,:-2].T@B)
        T=np.c_[U[:,-2:].T@B,np.diag(s[-2:])]
        Z=linalg.null_space(T,rcond=2e-13)
        I=np.c_[np.eye(N),np.zeros((N,2))];D0=np.c_[P,Vt[-2:].T]
        X=np.vstack([I+D0[:N],D0[N:],I-D0[:N]])@Z
        E=linalg.qr(X,mode='economic',check_finite=False)[0]
        err=float(np.max(abs(cod@E)))
        if err>2e-7:raise ArithmeticError(('hard full Codazzi tangent residual',err))
        self.E=E;self.tail=s[-5:].tolist();self.compatibility=linalg.svdvals(T).tolist();self.N=N;self.err=err;self.dim=E.shape[1]
    def project(self,x):
        return self.E@(self.E.T@x)

def shape_data(x):
    h,p,q=prev.unpack(x);return h,p,q,np.max(abs(h)+np.hypot(p,q))

def residual(S,x,sg,der):
    N=S.N;a,b,c=x.reshape(3,-1);g=a*c-b*b-S.K
    v,J=S.periods(x,der);h=(a+c)/2;keep=(S.K>0)&(sg*h<np.sqrt(np.maximum(0,S.K)))
    ell=np.maximum(0,(np.sqrt(np.maximum(0,S.K))-sg*h))*(S.K>0)
    weight=np.sqrt(N)*.39
    y=np.r_[g,2*ell,weight*v]
    if der:
        dz=sparse.diags(-sg*keep)
        M=sparse.vstack([sparse.hstack([sparse.diags(c),sparse.diags(-2*b),sparse.diags(a)]),
                         sparse.hstack([dz,sparse.csr_matrix((N,N)),dz]),sparse.csr_matrix(weight*J)],format='csr')
    else:M=None
    return y,M,dict(GaussRMS=float(np.sqrt(np.mean(g*g))),GaussMax=float(np.max(abs(g))),max_elliptic_trace_defect=float(ell.max()),periods=[float(np.linalg.norm(v[:12])),float(np.linalg.norm(v[12:]))],max_abs_k=float(shape_data(x)[3]),codazzi=float(np.max(abs(S.cod@x))))

def local_sources(S):
    p=S.p;out=[np.ones(S.N)]
    for i,j in [(1,0),(0,1),(1,1),(1,-1),(2,0),(0,2),(3,1),(2,-2),(0,4),(4,0)]:
        theta=2*np.pi*(i*p[:,0]+j*p[:,1]);out.extend((np.cos(theta),np.sin(theta)))
    return np.stack(out,axis=1)

def solve(S,M,x0,sg):
    N=S.N;E=M.E;z=E.T@x0;x=E@z;z*=min(1.,.995*CAP/(shape_data(x)[3]+1e-15));start=z.copy()
    previous=None;rows=[];test=local_sources(S);rng=np.random.default_rng(39547)
    for it in range(11):
        x=E@z;y,J,oldval=residual(S,x,sg,True);J=J@E;Nrm=np.sum(J*J,axis=0)+.095
        g=J.T@y;G=J[:N].T@(y[:N,None]*test)
        # Preconditioned LS step and material Fourier envelopes of the true Gauss
        # defect are joined to all Euclidean-period and elliptic sign loads.
        from scipy.sparse.linalg import LinearOperator,cg
        sol,code=cg(LinearOperator((M.dim,M.dim),matvec=lambda a:J.T@(J@a)+.05*a),-g,
                    M=LinearOperator((M.dim,M.dim),matvec=lambda a:a/Nrm),rtol=.025,maxiter=55)
        PP=[sol[:,None],g[:,None]/Nrm[:,None],G/Nrm[:,None],J[-24:].T/Nrm[:,None],
            (J[N:2*N].T@(y[N:2*N,None]*test[:,:7]))/Nrm[:,None],(E.T@x0-z)[:,None]]
        if previous is not None:PP.append(previous[:,None])
        D=np.concatenate(PP,axis=1);D/=np.maximum(1e-18,np.linalg.norm(D,axis=0))
        Qa,U,ix=linalg.qr(D,mode='economic',pivoting=True,check_finite=False);diag=abs(np.diag(U));Q=Qa[:,:np.sum(diag>2e-7)]
        W=E@Q;V=J@Q;m=W.shape[1];aa,bb,cc=W.reshape(3,N,m);dh=(aa+cc)/2;dp=(aa-cc)/2
        H,P,q,unused=shape_data(x);rhs=[];mats=[];cones=[]
        for sgf in (-1,1):
            mat=np.stack([sgf*dh,dp,bb],axis=1).reshape(-1,m)
            par=np.stack([CAP-1e-8+sgf*H,P,q],axis=1).ravel()
            mats.append(-mat);rhs.append(par);cones.extend([clarabel.SecondOrderConeT(3) for _ in range(N)])
        # All independent physical coefficients of S have a finite trust bound.
        mats.extend((W,-W));rhs.extend([np.full(3*N,.20),np.full(3*N,.20)]);cones.append(clarabel.NonnegativeConeT(6*N))
        R=V.T@V/N+.0003*np.eye(m);v=V.T@y/N+.00002*Q.T@(z-start)
        sett=clarabel.DefaultSettings();sett.verbose=False;sett.max_iter=90
        ans=clarabel.DefaultSolver(sparse.triu(sparse.csc_matrix(R),format='csc'),v,sparse.csc_matrix(np.vstack(mats)),np.concatenate(rhs),cones,sett).solve()
        accepted=0.
        if str(ans.status) in ('Solved','AlmostSolved'):
            delta=Q@np.asarray(ans.x)
            for a in (1.,.5,.25,.125,.0625):
                zn=z+a*delta;xn=E@zn;tr,uu,nv=residual(S,xn,sg,False)
                if tr@tr<y@y-1.e-8 and shape_data(xn)[3]<CAP+1e-9:
                    z=zn;accepted=a;previous=delta;break
        rows.append([it,str(ans.status),float(accepted),m,oldval])
        if not accepted:break
    x=E@z
    return x,rows

def main():
    tic=time.monotonic();metric=co.target.Metric();r=json.loads(next(Path('area-narrow').rglob('tight-true-area-normalizer-of-the-same-prescribed-torus-metric.json')).read_text());a,b=map(Fraction,r['scale']);metric.c=float((a+b)/2)
    saved=np.load(next(Path('constrained-cartan').rglob('gauss-exact-elliptic-branches-and-their-physical-world-increments.npz')))
    raw=co.System(metric,49,35);S=co.System(metric,35,25);H=co.System(metric,79,53);K=Kernel(S)
    from scipy.spatial import cKDTree
    sel=raw.K>0;fn=cKDTree(raw.p[sel],boxsize=1);s0=saved['phase_shared_sign'][sel];sg=s0[fn.query(S.p)[1]];sgh=s0[fn.query(H.p)[1]]
    starts=[old.up(q,49,35,35,25) for q in saved['shape']];data=[];returned=[]
    for t,p in zip(saved['time'],starts):
        x,steps=solve(S,K,p,sg);returned.append(x.reshape(3,S.n,S.m))
        z=K.project(p);z*=min(1.,.995*CAP/(shape_data(z)[3]+1e-15))
        init=residual(S,z,sg,False)[2];end=residual(S,x,sg,False)[2]
        zh=old.up(z,S.n,S.m,H.n,H.m);xh=old.up(x,S.n,S.m,H.n,H.m)
        fa=residual(H,zh,sgh,False)[2];fe=residual(H,xh,sgh,False)[2]
        data.append(dict(time=float(t),start=init,final=end,held_start=fa,held_final=fe,steps=steps))
        print('EXACT GLOBAL DISCRETE CODAZZI SHAPE',t,end,fe,flush=True)
    q=dict(steps=sum(int(rec[2]>0) for row in data for rec in row['steps']),two_compatibility_singular_values=K.compatibility,
           five_smallest_tracefree_values=K.tail,eliminated_basis_max_codazzi=K.err,dimension=K.dim,nodes=S.N,
           training_Codazzi=max(x['final']['codazzi'] for x in data),training_Gauss=max(x['final']['GaussRMS'] for x in data),
           held_Codazzi=max(x['held_final']['codazzi'] for x in data),held_Gauss=max(x['held_final']['GaussRMS'] for x in data),
           held_unprojected_focal=max(x['held_final']['max_abs_k'] for x in data),seconds=time.monotonic()-tic)
    np.savez_compressed('five-codazzi-eliminated-periodic-physical-shape-proposals.npz',shape=np.asarray(returned),time=saved['time'],parent=48116199288)
    Path('periodic-tracefree-codazzi-right-inverse-two-moments-and-both-world-periods.json').write_text(json.dumps(dict(summary=q,phases=data)))
    print('RESULT '+json.dumps(q,separators=(',',':')),flush=True)
if __name__=='__main__':main()
