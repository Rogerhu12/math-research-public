"""Select a positive radial metric and a genuine spatial field on the retained B shell."""
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from r935_whole_core_sparse_cartesian_spline_differential import scaled
from r940b_distributed_Gauss_two_jet_and_complete_normal_circle_spatial_projection import MaterialSpace,Field,macro_rows
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import L
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import reference
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def position(k,t):
    y=reference(k,t,np.zeros_like(t),False)
    ri,rt,rtt=y[:,[0,1,3],0].T;z,zt,ztt=y[:,[0,1,3],2].T
    r_end=2.37
    s=-1. if k.startswith('lower') else 1.
    return (ri if s>0 else 2*r_end-ri)-1.13+1.24-z,s*rt-zt,s*rtt-ztt


def outer_coordinate():
    return float(position('lower-flat',np.array([.17]))[0][0])


def orientation(k):
    return -1. if k in ('upper','lower-flat') else 1.


class Global:
    def __init__(self,edges,angles):
        self.end=edges[-1];self.raw=MaterialSpace(edges,angles);self.size=self.raw.size
    def at(self,k,t,p):
        s,st,stt=position(k,t);inside=(s>0)&(s<self.end)
        M,T,P,TT,TP,PP=self.raw.at('tube',np.clip(s,0.,self.end),p)
        return M,scaled(T,st*inside),P,scaled(TT,st*st*inside)+scaled(T,stt*inside),scaled(TP,st*inside),PP


class Material:
    def __init__(self,edges):
        self.edges=np.asarray(edges);self.knots=np.r_[[edges[0]]*3,edges,[edges[-1]]*3]
        count=len(self.knots)-4;self.n=count-6
        self.b=BSpline(self.knots,np.eye(count)[:,3:-3],3,extrapolate=False)
    def at(self,k,t):
        x=position(k,t)[0];q=self.b(np.clip(x,*self.edges[[0,-1]]))
        q[(x<=self.edges[0])|(x>=self.edges[-1])]=0.
        return sparse.csr_matrix(q)
    def positive(self,c):
        return float(np.max(np.maximum(abs(c[:,0])+abs(c[:,1]),abs(c[:,2])+abs(c[:,1]))))<.7000001


def matrix(B,c):
    h=B@c;m=np.zeros((len(h),2,2));m[:,0,0]=1+h[:,0];m[:,1,1]=1+h[:,2]
    m[:,0,1]=m[:,1,0]=h[:,1];return m


def gram(A):return A@A.swapaxes(1,2)


def values(H,M):
    R=np.linalg.inv(np.linalg.cholesky(M));return np.linalg.eigvalsh(R@H@R.swapaxes(1,2))


@measured('actual_angular_mean_Gaussian_mass_and_meridional_metric_at_complete_physical_latitudes')
def latitude_diagnostics(world,group):
    results=[]
    for k,t,p,g in group:
        Y=world.six(k,t,p);T,P=Y[:,1],Y[:,2];J=np.cross(T,P);v=np.linalg.norm(P,axis=1);w=np.linalg.norm(J,axis=1)
        N=J/w[:,None];hh=np.einsum('ni,nji->nj',N,Y[:,3:])
        mass=(hh[:,0]*hh[:,2]-hh[:,1]**2)/w
        A=Y[:,1:3]/np.sqrt(g)[:,:,None];A[:,0]*=orientation(k);H=gram(A)
        for x in np.unique(t):
            use=np.where(t==x)[0];ordr=np.argsort(p[use]);u=use[ordr]
            pr=p[u];gaps=np.diff(np.r_[pr,pr[0]+2*np.pi])
            if np.max(gaps)-np.min(gaps)>1e-8:raise ValueError('angular quadrature is not a complete uniform circle')
            l=2*np.pi*np.mean(v[u]);b=np.mean(v[u,None]*N[u],axis=0)/np.mean(v[u])
            I=2*np.pi*np.mean(mass[u]);a=2*np.pi*np.mean(mass[u,None]*N[u],axis=0)
            var=mass[u]/v[u]-I/l;h=H[u];avg=np.mean(h,axis=0);ev=values(h,avg[None,:,:])
            ang=np.arange(32)*np.pi/32;dirs=np.stack((np.cos(ang),np.sin(ang)),axis=1)
            directional=np.einsum('ki,nij,kj->nk',dirs,h,dirs)
            low=np.min(directional,axis=0);high=np.max(directional,axis=0)
            results.append(dict(part=k,t=float(x),samples=len(u),mean_normal=b,scalar_mass=I,directed_mass=a,
                length=l,residual=a-I*b,weighted_scalar_rms=np.sqrt(np.average(var**2,weights=v[u])),
                fixed_original_error=float(np.max(abs(np.linalg.eigvalsh(h)-1))),
                mean_candidate_error=float(np.max(abs(ev-1))),mean_matrix=avg,
                two_point_directional_lower=float(np.max((high-low)/(high+low)))))
    return results


@measured('complete_registered_Cartesian_material_three_component_read')
def read(world,mat,co,groups):
    out=[]
    for group in groups:
        eta=-1.;site=None;peak=None;rms=0.;n=0
        for k,t,p,g in group:
            Y=world.six(k,t,p);A=Y[:,1:3]/np.sqrt(g)[:,:,None];A[:,0]*=orientation(k)
            ev=values(gram(A),matrix(mat.at(k,t),co))
            e=np.max(abs(ev-1),axis=1);i=np.argmax(e)
            if e[i]>eta:eta=float(e[i]);site=(k,float(t[i]),float(p[i]));peak=ev[i]
            n+=len(t);rms+=np.sum((ev-1)**2)
        out.append(dict(eta=eta,site=site,eigenvalues=peak,rms=np.sqrt(rms/n),sites=n))
    return out


def coord_rows(M,axis):
    return sparse.hstack([scaled(M,axis[:,j]) for j in range(3)],format='csr')


def target_rows(B,v):
    return sparse.hstack((scaled(B,v[:,0]**2),scaled(B,2*v[:,0]*v[:,1]),scaled(B,v[:,1]**2)),format='csr')


def constraints(A0,A,M,B,T,P,eta,nx,slack,initial):
    H=gram(A);G=gram(A0);cross=A@A0.swapaxes(1,2)
    lower=(1-eta)*M-cross-cross.swapaxes(1,2)+G;upper=H-(1+eta)*M
    lhs=[];rhs=[];peak=0.
    for sign,S in ((1.,upper),(-1.,lower)):
        ev,V=np.linalg.eigh(S);ex=ev[:,1]-slack;peak=max(peak,float(ex.max()))
        take=np.where(ex>3e-7)[0]
        if initial:
            # A bounded set of large constraints suffices for the first separation iteration.
            take=np.argsort(ex)[-min(360,len(ex)):]
        elif len(take)>320:take=take[np.argsort(ex[take])[-320:]]
        if not len(take):continue
        v=V[take,:,1];rowM=target_rows(B[take],v)*(-sign-eta)
        Z=np.einsum('ni,nij->nj',v,A[take] if sign>0 else A0[take])
        Z0=np.einsum('ni,nij->nj',v,A0[take])
        if nx:
            U=scaled(T[take],v[:,0])+scaled(P[take],v[:,1])
            rowX=coord_rows(U,2*sign*Z)
        else:rowX=sparse.csr_matrix((len(take),0))
        if sign>0:free=np.sum(2*Z*Z0-Z*Z,axis=1)
        else:free=-np.sum(Z0*Z0,axis=1)
        # M above is the trial matrix; the right hand constant must use the original center M0.
        lhs.append((rowX,rowM,take,v,sign));rhs.append(free)
    return lhs,rhs,peak


def cp_constraints(mat,c,nx):
    I=sparse.eye(mat.n,format='csr');Z=0*I
    a=[];rhs=[]
    for d in (0,2):
        for sign in (-1.,1.):
            for s in (-1.,1.):
                terms=[Z,s*I,Z];terms[d]=sign*I;M=sparse.hstack(terms,format='csr')
                a.append(sparse.hstack((sparse.csr_matrix((mat.n,nx)),M,sparse.csr_matrix((mat.n,1))),format='csr'))
                rhs.append(.70-M@c.T.ravel())
    return a,rhs


def sample(world,sp,mat,co,groups):
    AA=[];bb=[];dt=[];dp=[]
    for group in groups:
        for k,t,p,g in group:
            Y=world.six(k,t,p);A=Y[:,1:3]/np.sqrt(g)[:,:,None];A[:,0]*=orientation(k)
            B=mat.at(k,t);G=values(gram(A),matrix(B,co));score=np.max(abs(G-1),axis=1)
            # Include antipodal angular directions, radial extrema, and points with modest error.
            picks=[np.argsort(score)[-200:],np.linspace(0,len(t)-1,min(140,len(t)),dtype=int)]
            for x in np.unique(t):
                h=np.where(t==x)[0];picks.append(h[np.argsort(score[h])[-min(4,len(h)):]])
            ids=np.unique(np.concatenate(picks));AA.append(A[ids]);bb.append(B[ids])
            if sp is not None:
                _,d1,d2,*_=sp.at(k,t[ids],p[ids])
                dt.append(scaled(d1,orientation(k)/np.sqrt(g[ids,0])))
                dp.append(scaled(d2,1/np.sqrt(g[ids,1])))
    return (np.concatenate(AA),sparse.vstack(bb,format='csr'),
            sparse.vstack(dt,format='csr') if dt else None,sparse.vstack(dp,format='csr') if dp else None)


@measured('finite_relative_spectral_minimax_and_shape_with_positive_radial_control_matrices')
def offers(w,sp,mat,co,groups,geom,targets,trust):
    A0,B,T,P=sample(w,sp,mat,co,groups);M0=matrix(B,co);nm=3*mat.n;nx=3*sp.size if sp is not None else 0
    found=[];records=[]
    for eta in targets:
        A,bc=cp_constraints(mat,co,nx)
        if sp is not None:
            macro,info=macro_rows(w,sp,groups[0],geom)
            A.append(sparse.hstack((macro,sparse.csr_matrix((1,nm+1))),format='csr'))
            bc.append(np.array([.6*max(0.,info['retained_margin'])]))
        z=np.zeros(nx+nm+1);last=None;steps=[]
        for j in range(9):
            ca=z[:nx].reshape(3,-1).T if nx else None
            actual=A0+np.stack((T@ca,P@ca),axis=1) if nx else A0
            trial=z[nx:-1].reshape(3,mat.n).T
            rows,free,maxerr=constraints(A0,actual,matrix(B,co+trial),B,T,P,eta,nx,z[-1],j==0)
            steps.append(dict(index=j,positive_violation=maxerr))
            if not rows:break
            for (X,Q,idx,v,sign),f in zip(rows,free,strict=True):
                m=np.einsum('ni,nij,nj->n',v,M0[idx],v)
                A.append(sparse.hstack((X,Q,sparse.csr_matrix(-np.ones((len(idx),1)))),format='csr'))
                bc.append((sign+eta)*m-f)
            sol=linprog(np.r_[np.zeros(nx+nm),1.],A_ub=sparse.vstack(A,format='csr'),b_ub=np.concatenate(bc),
                        bounds=[(-trust,trust)]*nx+[(-.58,.58)]*nm+[(0,None)],method='highs')
            steps[-1]['solver']=sol.message
            if not sol.success:break
            z=sol.x;last=z.copy()
        if last is not None:
            x=last[:nx].reshape(3,-1).T if nx else None;dq=last[nx:-1].reshape(3,mat.n).T
            if not mat.positive(co+dq):raise ArithmeticError('target control bound was lost')
            pred=values(gram(A0+np.stack((T@x,P@x),axis=1) if nx else A0),matrix(B,co+dq))
            found.append((Field(sp,x) if nx else None,dq))
            records.append(dict(target_eta=eta,shared_LMI_slack=last[-1],sampled_model_eta=np.max(abs(pred-1)),separation=steps))
    return found,records


@measured('bounded_smooth_three_component_radial_profile_from_actual_means')
def mean_profile(w,mat,groups):
    B=[];F=[]
    for group in groups:
        for k,t,p,g in group:
            Y=w.six(k,t,p);A=Y[:,1:3]/np.sqrt(g)[:,:,None];A[:,0]*=orientation(k);H=gram(A)
            u=np.unique(t);B.append(mat.at(k,u).toarray());rows=[]
            for v in u:
                h=np.mean(H[t==v],axis=0)-np.eye(2);rows.append((h[0,0],h[0,1],h[1,1]))
            F.append(np.array(rows))
    Q=np.vstack(B);rhs=np.vstack(F);S=np.diff(np.eye(mat.n),n=2,axis=0)
    c=np.linalg.lstsq(np.vstack((Q,.11*S,.012*np.eye(mat.n))),
        np.vstack((rhs,np.zeros((len(S)+mat.n,3)))),rcond=None)[0]
    u=np.max(np.maximum(abs(c[:,0])+abs(c[:,1]),abs(c[:,2])+abs(c[:,1])))
    return c*min(1.,.68/max(1e-12,u))


class Tables:
    @measured('shared_actual_first_jets_and_trial_fields_for_material_design')
    def __init__(self,w,mat,groups,fields):
        self.parts=[]
        for group in groups:
            one=[]
            for k,t,p,g in group:
                Y=w.six(k,t,p);A=Y[:,1:3]/np.sqrt(g)[:,:,None];A[:,0]*=orientation(k)
                if fields:
                    X=np.stack([f.six(k,t,p)[:,1:3]/np.sqrt(g)[:,:,None] for f in fields])
                    X[:,:,0]*=orientation(k)
                else:X=None
                one.append((k,t,p,A,mat.at(k,t),X))
            self.parts.append(one)
    @measured('actual_trial_relative_eigenvalues_for_each_complete_design_rule')
    def results(self,c,k=None,step=0.):
        out=[]
        for group in self.parts:
            best=-1.;site=None;total=0.;n=0
            for key,t,p,A,B,X in group:
                h=gram(A if k is None else A+step*X[k]);e=values(h,matrix(B,c))-1;err=np.max(abs(e),axis=1);i=int(np.argmax(err))
                if err[i]>best:best=float(err[i]);site=(key,float(t[i]),float(p[i]))
                total+=np.sum(e**2);n+=len(e)
            out.append(dict(eta=best,site=site,rms=np.sqrt(total/n),sites=n))
        return out
