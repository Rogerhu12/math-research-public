"""Inverse radial fitting for a prescribed spherical direction, with analytic two-jet angular derivatives."""
import numpy as np
from scipy import sparse
from r940b_same_finite_hoops_true_screw_and_principal_curvature_repair import real_principal
from scipy.sparse.linalg import lsmr
from r935_whole_core_sparse_cartesian_spline_differential import scaled
from r940c_quadratic_darboux_residual_and_consistent_spherical_direction_two_jets import (
    dotjets,power,times,reference_data,matrices)
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def sphere(z):
    inv=power(dotjets(z,z),-.5)
    return times(inv,z),inv


def kin(j,g):
    D,Dt,m,mt,_=g
    T=np.stack((j[:,1]/m[:,None],j[:,2]/D[:,None]),axis=1)
    Ht=np.stack((j[:,3]/m[:,None]-T[:,0]*(mt/m)[:,None],
                 j[:,4]/D[:,None]-T[:,1]*(Dt/D)[:,None]),axis=1)
    Hp=np.stack((j[:,4]/m[:,None],j[:,5]/D[:,None]),axis=1)
    return T,np.stack((Ht/m[:,None,None],Hp/D[:,None,None]),axis=1)


def sym(A):return A+A.swapaxes(-1,-2)


def outer(x,y):return x[...,None]*y[:,None,:]


def ray(Y,c):
    z=Y.copy();z[:,0]-=c
    P,I=sphere(z)
    w=.5*dotjets(z,z)
    return z,P,I,w


class Metric:
    def __init__(self,P,geo):
        self.geo=geo;self.T,self.H=kin(P,geo)
        self.K=self.T@self.T.swapaxes(1,2)
        self.Kd=sym(self.H@self.T[:,None].swapaxes(-1,-2))
        val,Q=np.linalg.eigh(self.K)
        a,b=val.T;self.low,self.high=Q[:,:,0],Q[:,:,1]
        self.regular=(a>1.0e-12*np.maximum(1.,b))
        self.gap=b-a
        self.separated=self.regular&(self.gap>.0003*np.maximum(1.e-12,b))
        self.weight=np.clip(self.gap/np.maximum(b,1.e-14)/.075,0.,1.)**2*self.separated
        self.lam=1/np.maximum(b,1e-14)
        self.bj=np.einsum('ni,nkij,nj->nk',self.high,self.Kd,self.high)
        self.dl=-self.lam[:,None]**2*self.bj
        self.E=self.lam[:,None,None]*self.K+outer(self.dl,self.dl)/(4*self.lam[:,None,None])-np.eye(2)
        self.evals=val

    def vary(self,dP):
        t,h=kin(dP,self.geo)
        dK=sym(t@self.T.swapaxes(1,2))
        dKd=sym(h@self.T[:,None].swapaxes(-1,-2)+self.H@t[:,None].swapaxes(-1,-2))
        u,v=self.high,self.low
        db=np.einsum('ni,nij,nj->n',u,dK,u)
        delta=-self.lam**2*db
        q=np.einsum('ni,nij,nj->n',v,dK,u)/np.where(self.separated,self.gap,1.)
        dbj=np.einsum('ni,nkij,nj->nk',u,dKd,u)+2*q[:,None]*np.einsum('ni,nkij,nj->nk',v,self.Kd,u)
        dl=-2*(self.lam*delta)[:,None]*self.bj-self.lam[:,None]**2*dbj
        return (delta[:,None,None]*self.K+self.lam[:,None,None]*dK+
                sym(outer(dl,self.dl))/(4*self.lam[:,None,None])-
                (delta/(4*self.lam**2))[:,None,None]*outer(self.dl,self.dl))


def selected(world,sp,groups,c):
    rows=[]
    for group in groups:
        for k,t,p,g in group:
            Y=world.six(k,t,p);geo=reference_data(k,t)
            z,P,I,w=ray(Y,c);K=Metric(P,geo)
            T=Y[:,1:3]/np.sqrt(g)[:,:,None];eta=np.max(abs(np.linalg.eigvalsh(T@T.swapaxes(1,2))-1),axis=1)
            ec=np.max(abs(np.linalg.eigvalsh(K.E)),axis=1)*K.weight
            _,principal=real_principal(Y)
            keep=np.unique(np.r_[np.argsort(ec)[-50:],np.argsort(eta)[-70:],np.argsort(abs(w[:,0]-.5*K.lam))[-45:],
                                np.argsort(np.max(abs(principal),axis=1))[-65:],
                                np.linspace(0,len(t)-1,min(110,len(t)),dtype=int)])
            keep=keep[K.regular[keep]]
            if not len(keep):continue
            ge=tuple(a[keep] for a in geo)
            raw=sp.at(k,t[keep],p[keep]);gg=Metric(P[keep],ge)
            rows.append((k,t[keep],p[keep],ge,Y[keep],z[keep],P[keep],I[keep],w[keep],raw,gg))
    return rows


def six_dot_coeff(s,grad):
    # Each list entry is the coefficient of one raw scalar basis jet in grad : jet(s*basis).
    h=lambda a,j:np.sum(grad[:,a]*s[:,j],axis=1)
    return [sum(h(i,i) for i in range(6)),h(1,0)+2*h(3,1)+h(4,2),h(2,0)+h(4,1)+2*h(5,2),
            h(3,0),h(4,0),h(5,0)]


def sparse_derivative(raw,Q):
    return sum((scaled(a,s) for a,s in zip(raw,Q,strict=True)),sparse.csr_matrix(raw[0].shape))


@measured('true_fixed_spherical_direction_eigenvalue_angular_two_jet_spatial_compatibility_steps')
def angular(rows,n):
    allA=[];b=[]
    for k,t,p,ge,Y,z,P,I,w,raw,mt in rows:
        deriv=np.zeros((len(t),3,6,3))
        ij=((0,0),(0,1),(1,1));ww=mt.weight**.5
        for i in range(1,6):
            for h in range(3):
                d=np.zeros_like(P);d[:,i,h]=1.
                dv=mt.vary(d)
                for j,(a,b0) in enumerate(ij):deriv[:,j,i,h]=dv[:,a,b0]
        linear=[]
        for component in range(3):
            E=np.zeros_like(P);E[:,0,component]=1.
            # Differential of (z+V)/|z+V| at V=0 including both material derivatives.
            Q=times(I,E-times(P[:,:,component],P))
            linear.append([sparse_derivative(raw,six_dot_coeff(Q,deriv[:,j])) for j in range(3)])
        for j,(a,b0) in enumerate(ij):
            weight=ww*(np.sqrt(2.) if a!=b0 else 1.)/(1+np.linalg.norm(mt.E.reshape(-1,4),axis=1))
            if np.any(weight):
                allA.append(scaled(sparse.hstack([v[j] for v in linear],format='csr'),weight))
                b.append(-weight*mt.E[:,a,b0])
    if not allA:return [np.zeros((n,3))],dict(rows=0,no_separated_sites=True)
    J=sparse.vstack(allA,format='csr');v=np.concatenate(b);results=[np.zeros((n,3))];info=[]
    for d in (.003,.014,.065):
        q=lsmr(J,v,damp=d*np.sqrt(len(v)),maxiter=350,atol=1e-8,btol=1e-8)
        co=q[0].reshape(3,n).T
        co*=min(1.,.22/max(1.e-12,np.max(np.linalg.norm(co,axis=1))))
        results.append(co);info.append(dict(damping=d,iterations=q[2],original_norm=np.linalg.norm(v),
                                           predicted_norm=np.linalg.norm(J@co.T.ravel()-v)))
    return results,dict(rows=len(v),columns=3*n,fits=info)


@measured('spherical_directions_released_true_radius_and_both_eigen_gradient_orientations_in_a_shared_C2_space')
def radius(rows,co,weight_h,orientation):
    AA=[];rhs=[];ss=[];discard=0
    for k,t,p,geo,Y,z,P,I,w,raw,original in rows:
        v=np.stack([M@co for M in raw],axis=1)
        n,_=sphere(z+v);m=Metric(n,geo);rr,rt,mm,mt,K=geo
        keep=m.regular;discard+=np.count_nonzero(~keep)
        if not np.any(keep):continue
        g0=np.stack((w[:,1]/mm,w[:,2]/rr),axis=1)
        # In a possible exact solution this magnitude is fixed even if the two eigenvalues meet.
        u=m.low
        mag=np.sqrt(np.maximum(0.,m.lam*(1-m.lam*m.evals[:,0])))
        if orientation=='old':
            sign=np.where(np.sum(u*g0,axis=1)>=0,1.,-1.)
        else:
            sign=np.where(np.sum(u*m.dl,axis=1)>=0,1.,-1.)
        signed=sign[:,None]*mag[:,None]*u
        grad=(m.dl/2 if orientation=='derivative' else signed)
        # Below the gap threshold no ordered eigenvector derivative is used.
        grad=np.where(m.separated[:,None],grad,signed)
        val=.5*m.lam-w[:,0];s0=np.maximum(1.,m.lam);s1=np.maximum(1.,np.sqrt(m.lam))
        w0=1/s0;wg=weight_h/s1
        weights=(w0,wg,wg);targets=(val,grad[:,0]-g0[:,0],grad[:,1]-g0[:,1])
        bases=(raw[0],scaled(raw[1],1/mm),scaled(raw[2],1/rr))
        for aa,bb,ww in zip(bases,targets,weights,strict=True):
            AA.append(scaled(aa[keep],ww[keep]));rhs.append(ww[keep]*bb[keep])
        ss.append(float(np.max(abs(val[keep]))))
    if not AA:raise ValueError('no chart with positive spherical metric')
    A=sparse.vstack(AA,format='csr');b=np.concatenate(rhs)
    q=lsmr(A,b,damp=.002*np.sqrt(len(b)),atol=2e-8,btol=2e-8,maxiter=420)
    f=q[0];f*=min(1.,.65/max(1.e-14,np.max(abs(f))))
    return np.column_stack((f,co)),dict(rows=len(b),excluded_degenerate_points=discard,orientation=orientation,
        value_mismatch=max(ss),initial_norm=np.linalg.norm(b),predicted_norm=np.linalg.norm(A@f-b),iterations=q[2])


@measured('true_direction_map_eigenvalue_and_slope_residual_diagnostics_on_fixed_C_material')
def diagnose_radii(world,groups,c):
    out=[]
    for group in groups:
        state=[]
        for k,t,p,g in group:
            Y=world.six(k,t,p);z,P,I,w=ray(Y,c);m=Metric(P,reference_data(k,t))
            a=m.regular;b=m.separated
            def peak(e,mask):
                if not mask.any():return None
                i=np.where(mask)[0][np.argmax(e[mask])]
                return dict(value=float(e[i]),site=[float(t[i]),float(p[i])])
            e=abs(2*w[:,0]/m.lam-1)
            ee=np.max(abs(np.linalg.eigvalsh(m.E)),axis=1)
            state.append(dict(part=k,sites=len(t),positive_spherical_metric=int(a.sum()),simple_eigenvalue=int(b.sum()),
                  actual_fixed_radius_relative_error=peak(e,a),incompatibility_of_eigen_radius_gradient=peak(ee,b),
                  sampled_incompatibility_rms=float(np.sqrt(np.mean(ee[b]**2))) if np.any(b) else None))
        out.append(state)
    return out


@measured('spherical_elimination_symmetric_actual_two_jet_differential_verification')
def eigen_check(rows,co):
    step=1.e-4;errors=[];scales=[];checked=0
    for k,t,p,g,Y,z,P,I,w,raw,mt in rows:
        select=np.where(mt.separated&(mt.weight>.18))[0][::9][:30]
        if not len(select):continue
        v=np.stack([a[select]@co for a in raw],axis=1)
        zz=z[select];gg=tuple(a[select] for a in g);pp=P[select];inv=I[select]
        mat=Metric(pp,gg);left=Metric(sphere(zz-step*v)[0],gg);right=Metric(sphere(zz+step*v)[0],gg)
        ok=left.separated&right.separated
        if not ok.any():continue
        tangent=times(inv,v-times(dotjets(pp,v),pp))
        predicted=mat.vary(tangent);actual=(right.E-left.E)/(2*step)
        err=np.max(abs(actual-predicted),axis=(1,2));den=np.maximum(1.,np.max(abs(actual),axis=(1,2)))
        errors.extend((err[ok]/den[ok]).tolist());scales.extend(den[ok].tolist());checked+=int(ok.sum())
    return dict(step=step,sites=checked,maximum=max(errors,default=None),maximum_scale=max(scales,default=None))


@measured('C_complete_eigen_radius_selection_and_compatible_direction_coefficients')
def construct(world,sp,groups,c):
    data=selected(world,sp,groups,c);angle,meta=angular(data,sp.size);candidates=[];diag=[]
    if not data:raise ValueError('no regular spherical directions on any of the fitting charts')
    for i,co in enumerate(angle):
        ck=eigen_check(data,co) if i else None
        info=dict(angular_profile=i,symmetric_check=ck,radius_models=[])
        diag.append(info)
        if ck is not None and (not ck['sites'] or not np.isfinite(ck['maximum']) or ck['maximum']>8e-4):
            continue
        cs=([1.] if not i else [1.,.40])
        for scl in cs:
            for orient,w in (('old',.58),('differentiated-sign',1.),('derivative',.35)):
                q,r=radius(data,co*scl,w,orient);r.update(angular_gain=scl,angular_profile=i,weight_gradient=w)
                info['radius_models'].append(r);candidates.append((q,r))
    return candidates,dict(angular=meta,candidates=diag)
