"""Project full two-dimensional relative strain and build exact six-jet normal shape fields.

II is -N.X_ij, with N = X_u cross X_q / |X_u cross X_q|.  Thus the ideal
infinitesimal normal variation f N gives +2 f II in fixed coordinates.  The
fitted normal field below is independent of subsequent steps.  Its Cartesian
shape columns use its own finite derivatives and include both hard gates.
"""
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix, vstack
from scipy.sparse.linalg import lsmr

import r938_change_the_first_and_second_cartesian_jets_at_actual_principal_stretch_bend_and_ball_witnesses_of_the_complete_polar_surface as patches


ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
PAIRS=((3,1,1),(4,1,2),(5,2,2))


def basis(knots,degree,clamp=0):
    t=np.r_[[knots[0]]*degree,knots,[knots[-1]]*degree]
    c=np.eye(len(t)-degree-1)
    if clamp:c=c[:,clamp:-clamp]
    return BSpline(t,c,degree,extrapolate=False)


def tensor(B,q,a,frequency,wave,full=True):
    order=ORDERS if full else ORDERS[:1]
    radial=[np.nan_to_num(B(q,j)) for j in range(3 if full else 1)]
    angular=[wave(a[:,None]*frequency+j*np.pi/2)*frequency**j for j in range(3 if full else 1)]
    return np.stack([(radial[i][:,:,None]*angular[j][:,None,:]).reshape(len(q),-1) for i,j in order])


def fit_normal(sites,forms,knots,modes,damping=3e-5):
    """One smooth D2-covariant field for the same physical surface on both layouts."""
    B=basis(knots,3)
    out=dict(normal_knots=np.asarray(knots),normal_modes=modes,normal_regularization=damping)
    diagnostics=[]
    for j in range(3):
        freq=np.arange(1,2*modes+1,2) if j<2 else 2*np.arange(modes+1)
        wave=np.sin if j==1 else np.cos
        matrices=[];rhs=[]
        for st,form in zip(sites,forms):
            W,Q,A=st[:3];ids=form.ids
            for group in np.array_split(np.arange(len(ids)),max(1,(len(ids)+191)//192)):
                idx=ids[group];q=Q[0,idx];a=A[0,idx]
                cross=np.cross(W[2,idx],W[1,idx]);size=np.linalg.norm(cross,axis=1)
                jac=Q[1,idx]*A[2,idx]-Q[2,idx]*A[1,idx]
                if min(size.min(),jac.min())<=0:raise ValueError('The normal training chart is singular')
                weight=np.sqrt(form.mass[group]*jac*size/len(forms))
                matrices.append(csr_matrix(tensor(B,q,a,freq,wave,False)[0]*weight[:,None]))
                rhs.append(weight*cross[:,j]/size)
        M=vstack(matrices,format='csr');v=np.concatenate(rhs)
        sol=lsmr(M,v,damp=damping,atol=2e-8,btol=2e-8,maxiter=320)
        out['normal_coeff_'+str(j)]=sol[0]
        diagnostics.append(dict(component=j,iterations=int(sol[2]),status=int(sol[1]),weighted_residual=float(np.linalg.norm(M@sol[0]-v))))
    return out,diagnostics


def product(a,b):
    """Both six-jet arrays have compatible trailing broadcast axes."""
    y=[a[0]*b[0]]
    for i in (1,2):y.append(a[i]*b[0]+a[0]*b[i])
    for k,i,j in PAIRS:y.append(a[k]*b[0]+a[i]*b[j]+a[j]*b[i]+a[0]*b[k])
    return np.stack(y)


class NormalBank:
    """Evaluate a global scalar multiple of one fitted normal; each coefficient is an actual spatial change."""
    def __init__(self,W,q,a,hard_end,definition):
        self.W=W;self.q=q;self.a=a;self.hard_end=hard_end
        self.B=basis(definition['normal_knots'],3);k=int(definition['normal_modes'])
        self.raw=[(np.arange(1,2*k+1,2) if j<2 else 2*np.arange(k+1),
                   np.sin if j==1 else np.cos,definition['normal_coeff_'+str(j)]) for j in range(3)]
        self.F=basis(definition['shape_normal_knots'],5,3)
        self.freq=2*np.arange(1+int(definition['shape_normal_modes']))
        self.size=self.F.c.shape[1]*len(self.freq)
        jet=[];gate_values=[];ungated_errors=[]
        for j in range(0,len(q),320):
            sl=slice(j,j+320)
            v=np.stack([tensor(self.B,q[sl],a[sl],f,w)@c for f,w,c in self.raw],axis=2)
            scalar=1e-6+np.einsum('ni,ni->n',v[0],v[0])
            length=np.sqrt(scalar)
            alpha=np.einsum('ni,jni->jn',v[0],v[1:3])/scalar[None,:]
            n=np.empty_like(v);n[0]=v[0]/length[:,None]
            for i in (1,2):n[i]=(v[i]-alpha[i-1,:,None]*v[0])/length[:,None]
            for at,i,k in PAIRS:
                ai=alpha[i-1];ak=alpha[k-1]
                cross=(np.einsum('ni,ni->n',v[i],v[k])+np.einsum('ni,ni->n',v[0],v[at]))/scalar
                n[at]=(v[at]-ai[:,None]*v[k]-ak[:,None]*v[i]+(3*ai*ak-cross)[:,None]*v[0])/length[:,None]
            gate=patches.local.polar_gate(W[:,sl],q[sl],hard_end)
            exact=np.cross(W[2,sl],W[1,sl]);exact/=np.linalg.norm(exact,axis=1)[:,None]
            gate_values.append(gate[0].copy());ungated_errors.append(np.linalg.norm(n[0]-exact,axis=1))
            jet.append(product(n,gate[:,:,None]))
        self.normal=np.concatenate(jet,axis=1)
        self.gate_values=np.concatenate(gate_values);self.ungated_normal_error=np.concatenate(ungated_errors)

    def scalar(self,ids):
        return tensor(self.F,self.q[ids],self.a[ids],self.freq,np.cos)

    def directions_at(self,ids):
        return product(self.normal[:,ids,:,None],self.scalar(ids)[:,:,None,:])

    def apply(self,c):
        out=self.W.copy()
        for j in range(0,len(self.q),320):
            ids=slice(j,j+320)
            f=self.scalar(ids)@c
            out[:,ids]+=product(self.normal[:,ids],f[:,:,None])
        return out


class JointBank:
    def __init__(self,local,normal):
        self.local=local;self.normal=normal;self.size=local.size+normal.size
    def apply(self,c):
        return self.local.apply(c[:self.local.size])+(self.normal.apply(c[self.local.size:])-self.normal.W)
    def directions_at(self,ids):
        return np.concatenate((self.local.directions_at(ids),self.normal.directions_at(ids)),axis=-1)


def strain_rows(W,Q,A,clock,basis_labels):
    """Return relative strain, its exact pure-normal vector and its two infinitesimal relabelings."""
    q=Q[0];u=A[0]
    P,L,pl,ll=clock.first(q);T=W[1]/L[:,None];U=W[2]/P[:,None]
    E=np.sum(T*T,axis=1);F=np.sum(T*U,axis=1);G=np.sum(U*U,axis=1)
    n=np.cross(U,T);n/=np.linalg.norm(n,axis=1)[:,None]
    L2,M2,N2=-2*np.einsum('ni,kni->kn',n,W[3:])/np.stack([L*L,L*P,P*P])
    z=np.sqrt(2.);res=np.stack([E-1,z*F,G-1],axis=1);b=np.stack([L2,z*M2,N2],axis=1)
    R=basis_labels.design(q,u,0)[:3];Z=basis_labels.design(q,u,1)[:3]
    a=R[1]+ll[:,None]*R[0];d=pl[:,None]*R[0];c=L[:,None]/P[:,None]*R[2]
    v=P[:,None]/L[:,None]*Z[1];w=Z[2]
    j0=np.stack((-2*E[:,None]*a,-z*((a+d)*F[:,None]+c*E[:,None]),-2*(d*G[:,None]+c*F[:,None])),axis=1)
    j1=np.stack((-2*F[:,None]*v,-z*(w*F[:,None]+v*G[:,None]),-2*G[:,None]*w),axis=1)
    return res,b,np.concatenate((j0,j1),axis=-1),n


def decompose(sites,forms,clock,labels,normal_banks):
    """Use two actual quadratures of one surface to select global coefficients by weighted least squares."""
    ns=normal_banks[0].size;nl=labels.size
    ideal_H=np.zeros((nl,nl));ideal_g=np.zeros(nl)
    H=np.zeros((ns+nl,ns+nl));g=np.zeros(ns+nl)
    base=perp=weight=0.;shape_align=[]
    for st,form,nb in zip(sites,forms,normal_banks):
        W,Q,A=st[:3];ids=form.ids;angles=[];errors=[];free_count=0
        for group in np.array_split(np.arange(len(ids)),max(1,(len(ids)+127)//128)):
            i=ids[group];X=W[:,i];q=Q[:,i];a=A[:,i]
            r,b,J,n=strain_rows(X,q,a,clock,labels)
            jac=q[1]*a[2]-q[2]*a[1]
            mass=form.mass[group]*jac*np.linalg.norm(np.cross(X[1],X[2]),axis=1)/len(forms)
            if mass.min()<=0:raise ValueError('Nonpositive strain quadrature')
            P,L,_,_=clock.first(q[0]);T=X[1]/L[:,None];U=X[2]/P[:,None]
            D=nb.directions_at(i)
            Y=D[1]/L[:,None,None];V=D[2]/P[:,None,None]
            dot=lambda v,d:np.einsum('ni,nij->nj',v,d)
            S=np.stack([2*dot(T,Y),np.sqrt(2.)*(dot(T,V)+dot(U,Y)),2*dot(U,V)],axis=1)
            allJ=np.concatenate((S,J),axis=-1)
            # Only an unfrozen point can use an independent ideal normal displacement.
            active=(np.max(abs(nb.scalar(i)[0]),axis=1)>1e-12)&(np.linalg.norm(nb.normal[0,i],axis=1)>.999)
            free_count+=int(active.sum())
            if active.any():
                field=nb.normal[0,i][active];angles.extend(np.sum(field*n[active],axis=1).tolist())
                errors.extend(np.linalg.norm(field-n[active],axis=1).tolist())
            norm=np.sum(b*b,axis=1)
            unit=np.where((active&(norm>1e-14))[:,None],b/np.sqrt(np.maximum(norm[:,None],1e-14)),0.)
            pr=r-unit*np.einsum('ni,ni->n',unit,r)[:,None]
            pJ=J-unit[:,:,None]*np.einsum('ni,nik->nk',unit,J)[:,None,:]
            sw=np.sqrt(mass)[:,None]
            pj=(sw[:,:,None]*pJ).reshape(-1,nl);aj=(sw[:,:,None]*allJ).reshape(-1,ns+nl)
            ideal_H+=pj.T@pj;ideal_g+=pj.T@(pr*sw).ravel()
            H+=aj.T@aj;g+=aj.T@(r*sw).ravel()
            weight+=float(mass.sum());base+=float(np.sum(mass[:,None]*r*r));perp+=float(np.sum(mass[:,None]*pr*pr))
        shape_align.append(dict(free_count=free_count,minimum_fitted_normal_dot=min(angles,default=None),
                                maximum_free_fitted_normal_error=max(errors,default=None),
                                all_held_ungated_normal_max=float(nb.ungated_normal_error.max()),
                                all_held_ungated_normal_rms=float(np.sqrt(np.mean(nb.ungated_normal_error**2))),
                                hard_zero_count=int(np.sum(nb.gate_values==0.))))
    def solve(A,v):
        ridge=1e-6*max(1.,float(np.max(np.diag(A))))
        x=np.linalg.solve(A+ridge*np.eye(len(v)),-v)
        return x,ridge
    vi,ri=solve(ideal_H,ideal_g);co,re=solve(H,g)
    rms=lambda x:float(np.sqrt(max(0.,x)/weight))
    info=dict(total_measure=weight,original_rms=rms(base),after_pointwise_free_normal_rms=rms(perp),
              after_projected_two_labels_rms=rms(perp+2*ideal_g@vi+vi@ideal_H@vi),
              actual_global_shape_and_two_labels_linear_rms=rms(base+2*g@co+co@H@co),
              projected_ridge=ri,actual_ridge=re,normal_approximation=shape_align)
    fields=dict(ideal_label_direction=vi,actual_shape_and_label_direction=co,
                ideal_label_hessian=ideal_H,ideal_label_gradient=ideal_g,
                actual_joint_hessian=H,actual_joint_gradient=g)
    for k,(st,form,bank) in enumerate(zip(sites,forms,normal_banks)):
        W,Q,A=st[:3];data={key:[] for key in ('strain','normal_vector','ideal_f','projected','actual_linear')}
        ids=form.ids
        for group in np.array_split(np.arange(len(ids)),max(1,(len(ids)+127)//128)):
            i=ids[group];X=W[:,i];q=Q[:,i];a=A[:,i];r,b,J,_=strain_rows(X,q,a,clock,labels)
            after=r+J@vi
            active=(np.max(abs(bank.scalar(i)[0]),axis=1)>1e-12)&(np.linalg.norm(bank.normal[0,i],axis=1)>.999)
            norm=np.sum(b*b,axis=1)
            f=np.where(active&(norm>1e-14),-np.einsum('ni,ni->n',after,b)/np.maximum(norm,1e-14),0.)
            dX=bank.directions_at(i)@co[:ns]
            P,L,_,_=clock.first(q[0]);T=X[1]/L[:,None];U=X[2]/P[:,None];dT=dX[1]/L[:,None];dU=dX[2]/P[:,None]
            real=np.column_stack([2*np.sum(T*dT,axis=1),np.sqrt(2.)*np.sum(T*dU+U*dT,axis=1),2*np.sum(U*dU,axis=1)])
            for key,value in zip(data,(r,b,f,after+b*f[:,None],r+real+J@co[ns:])):data[key].append(value)
        suffix='_'+str(k)
        fields['working_indices'+suffix]=ids;fields['position'+suffix]=W[0,ids]
        fields['material_coordinates'+suffix]=np.array([Q[0,ids],A[0,ids]])
        for key,values in data.items():fields[key+suffix]=np.concatenate(values)
    return info,fields
