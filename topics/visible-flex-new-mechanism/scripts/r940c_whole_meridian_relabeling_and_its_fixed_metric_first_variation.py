"""Positive whole-material relabeling of a C shell, its actual differential and both old and new physical labels."""
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse.linalg import lsmr
from r935_whole_core_sparse_cartesian_spline_differential import scaled
from r940c_one_meridian_coordinate_and_two_spherical_mass_maps_on_the_disk import PositiveMap,compose
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class Registered:
    def __init__(self,base,mer,chart):self.base=base;self.mer=mer;self.chart=chart
    def six(self,k,t,p):
        x,dx,dd=self.mer.chart(k,t);lo,hi=self.chart.cuts[[0,-1]]
        keep=(x>lo)&(x<hi)
        if not np.any(keep):return self.base.six(k,t,p)
        out=np.empty((len(t),6,3));xx=x[keep];pp=p[keep]
        if not np.all(keep):out[~keep]=self.base.six(k,t[~keep],p[~keep])
        A,B=self.chart.jets(xx,pp);Y,_=self.mer.read(self.base,A[:,0],B[:,0])
        z=compose(Y,A,B);xt=dx[keep,None];xtt=dd[keep,None]
        T=z[:,1].copy();z[:,3]=z[:,3]*xt**2+T*xtt;z[:,1]*=xt;z[:,4]*=xt
        out[keep]=z;return out


class Space:
    def __init__(self,n,K):
        self.cuts=np.linspace(.002,.998,n);self.K=K;l,r=self.cuts[[0,-1]]
        k=np.r_[[l]*3,self.cuts,[r]*3];self.count=len(k)-4
        self.bs=BSpline(k,np.eye(self.count)[:,3:-3],3,extrapolate=False);self.size=(self.count-6)*(2*K+1)
    def rows(self,x,p):
        l,r=self.cuts[[0,-1]];u=np.clip(x,l,r);take=((x>l)&(x<r))[:,None]
        z=self.bs(u)*take;d=self.bs(u,nu=1)*take;j=np.arange(1,self.K+1);q=p[:,None]*j
        c=np.cos(q);s=np.sin(q);b=np.column_stack((np.ones(len(x)),c,s))
        db=np.column_stack((np.zeros(len(x)),-s*j,c*j))
        def product(r,a):return sparse.csr_matrix((r[:,:,None]*a[:,None,:]).reshape(len(x),-1))
        return product(z,b),product(d,b),product(z,db)
    def chart(self,coef):
        work=np.zeros((self.count,2,2*self.K+1))
        work[3:-3]=coef.reshape(2,self.count-6,2*self.K+1).transpose(1,0,2)
        return PositiveMap(self.cuts,work)


@measured('full_meridional_and_angular_chart_Lie_derivative_of_the_same_fixed_material_Gram')
def assemble(world,mer,sp,groups):
    rows=[];rhs=[];hold=[];points=[];maximum=0.
    for group in groups:
        for k,t,p,g in group:
            x,dx,_=mer.chart(k,t);xg=g.copy();xg[:,0]/=dx**2
            Y=world.six(k,t,p);T=Y[:,1:3]/np.sqrt(g)[:,:,None];A=T@T.swapaxes(1,2)
            V=np.linalg.eigvalsh(A);er=abs(V-1).max(axis=1);maximum=max(maximum,float(er.max()))
            use=np.unique(np.r_[np.argsort(er)[-78:],np.linspace(0,len(t)-1,min(215,len(t)),dtype=int)])
            xx,pp=x[use],p[use];gg=xg[use]
            u,_=mer.read(world,xx,pp);tang=u[:,1:3];I=tang@tang.swapaxes(1,2)
            H=u[:,[3,4,4,5]].reshape(-1,2,2,3);dI=H@tang[:,None].swapaxes(2,3);dI+=dI.swapaxes(2,3).copy()
            B,Br,Bp=sp.rows(xx,pp);jets=(Br,Bp)
            n=len(use);weight=np.sqrt((.09+np.minimum(8,(er[use]/max(.015,np.median(er)))**2))/np.sqrt(n))
            one=[]
            for i,j in ((0,0),(0,1),(1,1)):
                norm=1/np.sqrt(gg[:,i]*gg[:,j]);col=[]
                for a in range(2):
                    col.append(scaled(B,dI[:,a,i,j]*norm)+scaled(jets[i],I[:,a,j]*norm)+scaled(jets[j],I[:,i,a]*norm))
                J=sparse.hstack(col,format='csr');v=(gg[:,i] if i==j else 0.)*norm-I[:,i,j]*norm
                w=weight*(np.sqrt(2.) if i!=j else 1.);rows.append(scaled(J,w));rhs.append(w*v);one.append(J)
            normalized=I/np.sqrt(gg[:,:,None]*gg[:,None,:])
            hold.append((normalized,one));points+=list(zip([k]*n,t[use].tolist(),pp.tolist(),strict=True))
    return sparse.vstack(rows,format='csr'),np.concatenate(rhs),hold,points,maximum


@measured('whole_material_positive_disk_spline_and_active_relative_spectral_minimax')
def proposals(world,mer,groups,it):
    sp=Space(25+3*it,6+it);D,b,blocks,pts,eta=assemble(world,mer,sp,groups)
    offers=[];record=[]
    for damp in (.006,.018,.055):
        sol=lsmr(D,b,damp=damp,atol=2e-8,btol=2e-8,maxiter=430)
        x=sol[0];x*=min(1.,.15/max(1.e-12,np.max(abs(x))))
        offers.append((x,dict(type='joint least squares',damping=damp,iterations=int(sol[2]))))
    for target in (.80*eta,.58*eta):
        A=[];b0=[];x=np.zeros(2*sp.size);report=[]
        for it0 in range(5):
            top=-1.
            for I,J in blocks:
                q=I.copy()
                q[:,0,0]+=J[0]@x;q[:,0,1]+=J[1]@x;q[:,1,0]=q[:,0,1];q[:,1,1]+=J[2]@x
                ev,U=np.linalg.eigh(q)
                for branch,sign in ((0,-1.),(1,1.)):
                    debt=sign*(ev[:,branch]-1)-target;top=max(top,float(debt.max()))
                    ids=np.argsort(debt)[-8:];ids=ids[debt[ids]>-.001]
                    if not len(ids):continue
                    a,bv=U[ids,:,branch].T
                    L=sign*(scaled(J[0][ids],a*a)+scaled(J[1][ids],2*a*bv)+scaled(J[2][ids],bv*bv))
                    A.append(sparse.hstack((L,sparse.csr_matrix(-np.ones((len(ids),1)))),format='csr'))
                    b0.append(L@x-debt[ids])
            report.append(top)
            if top<.0002 or not A:break
            sol=linprog(np.r_[np.zeros(2*sp.size),1.],A_ub=sparse.vstack(A,format='csr'),b_ub=np.concatenate(b0),
                        bounds=[(-.035,.035)]*(2*sp.size)+[(0,None)],method='highs',options={'time_limit':3.})
            if not sol.success:break
            x=sol.x[:-1]
        if np.any(x):offers.append((x,dict(type='common finite angular and radial spectral cuts',eta=target,trace=report)))
    for x,meta in offers:
        h=1.
        for _ in range(19):
            try:
                chart=sp.chart(h*x)
                record.append((chart,dict(meta,legal_gain=h,det_lower=chart.det_lower)));break
            except ValueError:h*=.66
    return record,dict(site_count=len(pts),degrees_of_freedom=2*sp.size,labels=pts)
