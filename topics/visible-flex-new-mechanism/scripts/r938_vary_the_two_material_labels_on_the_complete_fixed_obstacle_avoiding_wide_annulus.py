"""Reparametrize an entire saved obstacle-avoiding world annulus at fixed material metric."""
import numpy as np
from scipy.linalg import lstsq
import r938_register_the_low_curvature_wide_meridian_image_by_two_free_labels_over_its_full_material_annulus as labels
import r938_fit_the_two_true_wide_meridian_collars_in_a_radius_field_with_separate_inward_and_outward_room as construction

fit,space=labels.fit,labels.space


class Pullback:
    def __init__(self,register,initial,physical_layers):
        self.register=register
        for key in ('base','C','L','radius','lam','br','ref','dyadic_source_deviation','n'):
            setattr(self,key,getattr(register,key))
        parent=register;z=initial;self.field_certificates=[]
        for settings,controls in physical_layers:
            result=construction.Image(parent,z,settings)
            if parent is register:self.inner=result
            cert=result.certificate(controls)
            if not cert['passed']:raise ValueError('Uncertified frozen radius coefficients')
            self.field_certificates.append(cert)
            parent=result;z=controls
        self.outer=parent;self.fixed=z

    def fields(self,x,u,z,world=False):
        # Only the register inside the innermost physical layer varies. All three
        # radius fields are fixed functions of physical meridian and azimuth.
        self.inner.parent_z=z
        return self.outer.fields(x,u,self.fixed,world)

    def jets(self,x,u,z):
        W,V=self.fields(x,u,z);a,b=V['eta'],V['phi']
        return W,dict(azimuth_u=b[2],height_s_at_fixed_azimuth=a[1]-a[2]*b[1]/b[2],height=a[0])


def tangent_columns(surface,x,u,z,W,V):
    # D Psi is in (s,u) columns. q=(D Psi)^-1 delta Psi is a material
    # displacement and D_i q=(D Psi)^-1(D_i delta Psi - D_i D Psi q).
    register=surface.register;a,b=V['a'],V['phi'];s0,u0=space.identity(x,u,surface.L)
    phi_basis=register.F[2].basis(s0[0]/surface.L,u0[0])[:3]
    lat_basis=register.F[1].basis(s0[0]/surface.L,b[0])
    lat=register.F[1].field(s0[0]/surface.L,b[0],z[register.parts[1]])
    da=np.zeros((*a[:3].shape,surface.n));db=np.zeros_like(da)
    da[...,register.parts[1]]=surface.L*fit.angles(lat_basis,s0,b)[:3]
    da[...,register.parts[2]]=surface.L*fit.first_product(fit.first_axes(lat,s0,b,1)[...,None],phi_basis)
    db[...,register.parts[2]]=phi_basis
    det=a[1]*b[2]-a[2]*b[1]
    if np.min(det)<=0:raise ValueError('The physical register lost orientation')
    def inverse(v,w):
        return ((b[2][...,None]*v-a[2][...,None]*w)/det[...,None],
                (a[1][...,None]*w-b[1][...,None]*v)/det[...,None])
    qs,qu=inverse(da[0],db[0])
    def contract(left,right,v,w):
        return left[...,None]*v[...,None,:]+right[...,None]*w[...,None,:]
    actual=[contract(W[1],W[2],qs,qu)]
    for i,ii,jj in ((1,3,4),(2,4,5)):
        q1,q2=inverse(da[i]-a[ii][...,None]*qs-a[jj][...,None]*qu,
                      db[i]-b[ii][...,None]*qs-b[jj][...,None]*qu)
        actual.append(contract(W[ii],W[jj],qs,qu)+contract(W[1],W[2],q1,q2))
    hp=V['original_height']
    de=(fit.first_product(fit.first_axes(hp,a,b,0)[...,None],da)
        +fit.first_product(fit.first_axes(hp,a,b,1)[...,None],db))
    return np.stack(actual),de,db


def data(grid,z):
    W,V=grid.s.fields(grid.x,grid.u,z);p=grid.p
    dW,de,dp=tangent_columns(grid.s,grid.x,grid.u,z,W,V)
    T,U=W[1],W[2]/p[...,None]
    dT,dU=dW[1],dW[2]/p[...,None,None]
    pairdot=lambda X,dX:np.einsum('...c,...cn->...n',X,dX,optimize=True)
    E=fit.dot(T,T);G=fit.dot(U,U);F=fit.dot(T,U);den=np.sqrt(E*G)
    y=[.5*np.log(E),.5*np.log(G),F/den]
    d=[pairdot(T,dT)/E[...,None],pairdot(U,dU)/G[...,None]]
    d.append((pairdot(U,dT)+pairdot(T,dU))/den[...,None]-y[2][...,None]*(d[0]+d[1]))
    I=np.stack((E,F,F,G),axis=-1).reshape(*E.shape,2,2)
    ev,vec=np.linalg.eigh(I)
    dI=(2*E[...,None]*d[0],pairdot(U,dT)+pairdot(T,dU),2*G[...,None]*d[1])
    def ray(v):
        a,b=v[...,0,None],v[...,1,None]
        return a*a*dI[0]+2*a*b*dI[1]+b*b*dI[2]
    gram=[(np.log(ev[...,i]),ray(vec[...,i])/ev[...,i,None]) for i in range(2)]
    pair=grid.choose(W)[0];a,b=pair[:,:2].astype(int).T;sa,sb,x,yv=pair[:,2:].T;ix=np.arange(len(a))
    def side(site,sg):
        u,v=x,yv*sg;val=E[ix,site]*u*u+2*F[ix,site]*u*v+G[ix,site]*v*v
        dg=u[:,None]**2*dI[0][ix,site]+(2*u*v)[:,None]*dI[1][ix,site]+v[:,None]**2*dI[2][ix,site]
        return val,dg/val[:,None]
    va,da=side(a,sa);vb,db=side(b,sb)
    root=fit.collar.roots.read(W,p[:,0],grid.ps,grid.s.lam,grid.s.radius,grid.op['root_eps'])
    win,Jwin,valid=fit.root_rows(root,V,de,dp,grid.op['root_eps'],grid.s.radius,grid.s.lam)
    return y,d,gram,(np.log(vb/va),db-da),(win[valid],Jwin[valid]),np.concatenate((de[:3],dp[:3]),axis=0)


def propose(work,z,op,index):
    y,J,gram,phase,rwin,register=data(work,z)
    eq=fit.LeastSquares(work.s.n)
    for j in range(3):
        eq.add('actual_tangent_'+str(j),y[j],J[j],op['tangent_weights'][j])
        if j<2:
            eq.add('within_latitude_'+str(j),y[j]-y[j].mean(axis=1,keepdims=True),
                   J[j]-J[j].mean(axis=1,keepdims=True),op['ring_weight'])
    for j in range(2):eq.add('spectral_log_'+str(j),gram[j][0],gram[j][1],op['spectral_weight'][index])
    eq.add('ordered_phase',phase[0],phase[1],op['phase_weight'][index])
    # Extra rows pay the actual worst point and the worst ring as well as the integral fit.
    for j,(values,rows) in enumerate(gram):
        ids=np.argsort(abs(values).ravel())[-min(op['tail_sites'],values.size):]
        eq.add('tail_spectral_'+str(j),values.ravel()[ids],rows.reshape(-1,work.s.n)[ids],op['spectral_tail'][index])
    values,rows=phase
    ids=np.argsort(abs(values).ravel())[-min(op['tail_rings'],values.size):]
    eq.add('tail_ordered_phase',values[ids],rows[ids],op['phase_tail'][index])
    if len(rwin[0]):eq.add('radius_excess',rwin[0],rwin[1],op['radius_weight'][index],True)
    A=np.vstack(eq.rows);b=np.concatenate(eq.rhs);n=work.s.n
    costs=[]
    for J,weight in zip(register,op['coordinate_penalties'],strict=True):
        J=J.reshape(-1,n);costs.append(weight*J/np.sqrt(len(J)))
    A=np.vstack((A,*costs));b=np.pad(b,(0,sum(map(len,costs))))
    col=np.maximum(np.linalg.norm(A,axis=0),op['min_column_norm']);M=A/col
    sol,_,rank,sv=lstsq(np.vstack((M,op['damping'][index]**.5*np.eye(n))),np.r_[b,np.zeros(n)],lapack_driver='gelsd')
    D=sol/col
    # Calibrate the length using *physical* first variations of height and azimuth.
    # This finite working trust serves only to set the new trial amplitudes.
    step=np.max(abs(np.einsum('kwun,n->kwu',register,D)),axis=(1,2))
    scale=min(1.,float(np.min(np.asarray(op['coordinate_trust'])/np.maximum(step,1e-16))))
    return scale*D,dict(physical_columns=n,least_squares_rows=len(A),rank=int(rank),singular_values=[float(sv[-1]),float(sv[0])],
        groups=eq.groups,unscaled_coordinate_maxima=step.tolist(),trial_direction_scale=scale,
        predicted_squared_before=float(b@b),predicted_squared_after=float(np.linalg.norm(A@(scale*D)-b)**2))
