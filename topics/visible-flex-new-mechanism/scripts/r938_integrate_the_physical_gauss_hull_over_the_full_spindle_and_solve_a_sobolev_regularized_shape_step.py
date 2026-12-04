"""Build Sobolev-regularized physical world directions from the full material Gauss hull."""
import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
import r938_differentiate_the_angular_codazzi_moments_of_one_complete_spindle_position_in_its_fixed_material_chart as codazzi

geo=codazzi.geo
sp=geo.sp


def energy_features(g,W,B):
    p,pt,acc,lam,lp=g.param
    f,gauss,deficit=geo.geometry_and_errors(W,g.param,B,-1)
    T,U,N,area,eig,axes,n,m,ell,K,target,index=f
    mean=(n+ell)/2;dev=(n-ell)/2;radius=np.hypot(dev,m)
    h=(B+target/B)/2;d=(B-target/B)/2
    positive=target>0
    cone=np.sqrt(np.maximum(target,0)+radius**2)
    if np.max(abs(target))>B**2*(1+1e-8):
        raise ValueError('The target metric exceeds the curvature bound')
    outside1=np.where(positive,mean+cone,abs(mean)-h)
    outside2=np.where(positive,-mean-h,radius-d)
    return f,[sp.dot(T,T)-1,np.sqrt(2)*sp.dot(T,U),sp.dot(U,U)-1,
              np.maximum(outside1,0)/B,np.maximum(outside2,0)/B,(K-target)/B**2]


class MaterialEnergy:
    def __init__(self,weak,B,op):
        self.weak=weak;self.g=weak.g;self.B=B;self.op=op
        self.ids=np.arange(len(self.g.s))
        mass,_,_=codazzi.weights(self.g.s.reshape(weak.shape),self.g.u.reshape(weak.shape))
        if np.min(mass)<-1e-12:raise ValueError('Nonpositive bulk quadrature')
        area=np.maximum(mass,0)*self.g.param[0]*self.g.param[3]
        self.mass=area/area.sum()

    def report(self,W):
        f,features=energy_features(self.g,W,self.B)
        rms=np.sqrt([self.mass@(r*r) for r in features])
        val=float(np.sqrt(self.op['bulk_feature_weights']@(rms*rms)))
        return val,dict(rms=rms.tolist(),value=val,shape=list(self.weak.shape))

    def jacobians(self,W):
        g=self.g;ids=self.ids;B=self.B
        f,features=energy_features(g,W,B)
        T,U,N,area,eig,axes,n,m,ell,K,target,index=f
        p,pt,acc,lam,lp=g.param
        for xt,xu,r in ((2*T/lam[:,None],None,features[0]),
                          (np.sqrt(2)*U/lam[:,None],np.sqrt(2)*T/p[:,None],features[1]),
                          (None,2*U/p[:,None],features[2])):
            yield geo.cartesian_rows(g,ids,(None,xt,xu,None,None,None)),r
        a=(n+ell)/2;x=(n-ell)/2
        rad=np.hypot(x,m);positive=target>0;cone=np.sqrt(np.maximum(target,0)+rad**2)
        for j in (0,1):
            if j==0:
                da=np.where(positive,1.,np.sign(a))
                dx=np.where(positive,x/cone.clip(1e-16),0.)
                dm=np.where(positive,m/cone.clip(1e-16),0.)
            else:
                da=np.where(positive,-1.,0.)
                dx=np.where(positive,0.,x/rad.clip(1e-16))
                dm=np.where(positive,0.,m/rad.clip(1e-16))
            active=(features[3+j]>0)/B
            vtt=active*(da+dx)/(2*lam**2);vtu=active*dm/(lam*p);vuu=active*(da-dx)/(2*p**2)
            Y=vtt[:,None]*W[3]+vtu[:,None]*W[4]+vuu[:,None]*W[5]
            q=(Y-sp.dot(Y,N)[:,None]*N)/(area*lam*p)[:,None]
            coeff=(None,np.cross(q,W[2]),np.cross(W[1],q),
                   vtt[:,None]*N,vtu[:,None]*N,vuu[:,None]*N)
            yield geo.cartesian_rows(g,ids,coeff),features[3+j]
        coeff=geo.derivative_columns(g,W,f,ids,'gauss',B,-1)
        yield geo.cartesian_rows(g,ids,coeff),features[5]


def chart_regularizer(energy,op):
    """Integrated covariant first and second derivatives of the actual vector variation."""
    g=energy.g;ids=np.arange(0,len(g.s),op['sobolev_stride'])
    p,pt,acc,lam,lp=[q[ids,None] for q in g.param]
    w=energy.mass[ids];w=w/w.sum()
    weights=np.asarray(op['sobolev_weights'])
    for xyz in range(3):
        v,xt,xu,tt,tu,uu=[g.basis.matrix(g.f,*order,xyz,ids) for order in sp.ORD]
        cols=(v,xt/lam,xu/p,(tt-lp*xt/lam)/lam**2,
              np.sqrt(2)*(tu-pt*xu/p)/(lam*p),(uu+p*pt*xt/lam**2)/p**2)
        H=np.zeros((v.shape[1],v.shape[1]))
        for v,weight in zip(cols,weights,strict=True):
            A=csr_matrix(np.sqrt(w*weight)[:,None]*v)
            H+=(A.T@A).toarray()
        yield H


def exchange(grids,world,weak,weak_world,energy,peak,B,H,op,it):
    """Finite reduced minimax with separate area-integrated Newton sources."""
    n=3*grids[0].basis.n
    gram=np.zeros((n,n));rhs=np.zeros((n,10))
    family=np.asarray(op['merit_weights'])
    full=[];current=[];tags=[]
    def normal(A,r,w,tag):
        J=csr_matrix(np.sqrt(w)[:,None]*A)
        gram[:]+=(J.T@J).toarray()
        rhs[:,tag]-=J.T@(np.sqrt(w)*r)
    for g,W in zip(grids,world,strict=True):
        A,V,F,_=geo.rows(g,W,B,H,op,False)
        full.append(A);current.append(V);tags.append(F)
        for j in range(7):
            select=(F==j)&(V>0)
            if not np.any(select):continue
            r=V[select];rel=r/max(r.max(),1e-8)
            normal(A[select],r,family[j]*(.2+.8*rel**4)/len(r),j)
    bulk_jac=[];bulk_peak=[];derivative=[]
    for q,W in zip(energy,weak_world,strict=True):
        grad=np.zeros(n);total=0.
        for k,(A,r) in enumerate(q.jacobians(W)):
            w=q.mass*op['bulk_feature_weights'][k]
            total+=w@(r*r);grad+=A.T@(w*r)
            normal(A,r,w*op['bulk_strength'],9)
        val=np.sqrt(total);bulk_jac.append(grad/max(val,1e-15));bulk_peak.append(val)
        if it==0:
            v=np.cos(np.arange(n)*.183+.91);v/=np.linalg.norm(v)
            dW=q.g.change(v);step=1e-5/max(1.,np.max(abs(dW)))
            predicted=float(bulk_jac[-1]@v)
            observed=(q.report(W+step*dW)[0]-q.report(W-step*dW)[0])/(2*step)
            derivative.append(dict(bulk_predicted=predicted,bulk_observed=observed,step=step,absolute_error=abs(observed-predicted)))
        if it==0 or not hasattr(q,'regularizer'):
            q.regularizer=list(chart_regularizer(q,op))
        count=n//3
        for j,J in enumerate(q.regularizer):
            sel=slice(j*count,(j+1)*count);gram[sel,sel]+=J
    full.append(np.asarray(bulk_jac));current.append(np.asarray(bulk_peak));tags.append(np.full(len(energy),9))
    for q,W in zip(weak,weak_world,strict=True):
        a,v,f,diag=q.rows(W,op,it==0)
        full.append(a);current.append(v);tags.append(f);derivative.append(diag)
        for j in (7,8):
            use=(f==j)&(v>0)
            if np.any(use):normal(a[use],v[use],np.full(use.sum(),family[j]/use.sum()),j)
    diag=np.diag(gram).copy();gram.flat[::n+1]+=op['newton_ridge']*np.maximum(diag,1e-8)
    fac=cho_factor(gram,check_finite=False)
    D=cho_solve(fac,rhs,check_finite=False)
    A=np.vstack(full);V=np.concatenate(current);F=np.concatenate(tags)
    col=np.max(abs(A@D),axis=0);good=col>1e-10
    if not good.any():return None,[dict(no_active_stress=True)],derivative
    D=D[:,good]/col[good];size=D.shape[1]
    reduced=A@D
    bounds=np.maximum(peak,np.array([np.max(V[F==j],initial=0.) for j in range(10)]))+op['linear_slack']
    mat=np.column_stack((reduced,-np.eye(10)[F]))
    sol=linprog(np.r_[np.zeros(size),family],A_ub=mat,b_ub=-V,
                bounds=[(-op['reduced_bound'],op['reduced_bound'])]*size+[(0,float(q)) for q in bounds],method='highs')
    report=dict(success=bool(sol.success),message=str(sol.message),rows=len(V),spatial_columns=n,
        reduced_columns=size,normal_sources=np.flatnonzero(good).tolist(),type='reduced-Sobolev-Gauss-Newton',
        subspace_normal_residual=float(np.linalg.norm(gram@(D*col[good])-rhs[:,good])/max(np.linalg.norm(rhs[:,good]),1e-15)))
    if not sol.success:return None,[report],derivative
    delta=D@sol.x[:size];report['reduced_step']=sol.x[:size].tolist();report['epigraph']=sol.x[size:].tolist()
    return delta,[report],derivative
