"""Material motion through fitted parabolic curves, its spatial lift and the derivatives of the same fixed-step rotation."""
import numpy as np
from r940_rotated_differentials_positive_scalar_integrating_factors_and_curvature_windows import normal_pair,rotated_data
from r940_free_tangent_phase_and_conformal_scale_of_a_measured_closed_sphere_normal import rotate_gauge
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


POWERS=[(i,k-i) for k in range(4) for i in range(k+1)]


def monomials(x,i=0,j=0):
    from math import factorial
    a,b=x.T
    return np.column_stack([np.zeros_like(a) if n<i or m<j else
        factorial(n)/factorial(n-i)*factorial(m)/factorial(m-j)*a**(n-i)*b**(m-j)
        for n,m in POWERS])


def determinant(x,y):
    return x[:,0]*y[:,1]-x[:,1]*y[:,0]


def cross_matrix(v):
    x,y,z=v.T;M=np.zeros((len(v),3,3),dtype=v.dtype)
    M[:,0,1]=-z;M[:,0,2]=y;M[:,1,0]=z;M[:,1,2]=-x;M[:,2,0]=-y;M[:,2,1]=x
    return M


def rotate(q):
    v=q[:,1:];a=q[:,0,None,None];K=cross_matrix(v)
    return np.eye(3)[None]+2*K@(a*np.eye(3)[None]+K)


def quaternion_rate(omega,q):
    # q rotates a spatial column; left multiplication uses the instantaneous world angular velocity.
    return .5*np.column_stack((-np.sum(omega*q[:,1:],axis=1),q[:,0,None]*omega+np.cross(omega,q[:,1:])))


class Patch:
    def __init__(self,n0,x,n,dn):
        self.n=n0.copy()
        j=int(np.argmin(abs(n0)));e=np.eye(3)[j];e-=n0*(e@n0);e/=np.linalg.norm(e)
        self.A=np.stack((e,np.cross(n0,e)))
        den=1.+n@self.n
        if min(den)<.09:raise ArithmeticError('normal crosses the stereographic exclusion point')
        u=(n@self.A.T)/den[:,None]
        du=((dn@self.A.T)-u[:,None,:]*(dn@self.n)[:,:,None])/den[:,None,None]
        W=np.exp(-.8*np.sum(x*x,axis=1))[:,None]
        A=np.vstack((W*monomials(x),.27*W*monomials(x,1,0),.27*W*monomials(x,0,1)))
        B=np.vstack((W*u,.27*W*du[:,0],.27*W*du[:,1]))
        self.co=np.linalg.lstsq(A,B,rcond=2.e-11)[0]
        ref,Nq,rho,dr=self.data(x)
        actual=np.einsum('ni,ni->n',n,np.cross(dn[:,0],dn[:,1]))
        self.report=dict(points=len(x),normal_error=float(np.max(np.linalg.norm(ref-n,axis=1))),
             normal_derivative_error=float(np.max(np.linalg.norm(Nq-dn,axis=2))),
             actual_signed_area_range=[float(actual.min()),float(actual.max())],
             fitted_signed_area_range=[float(rho.min()),float(rho.max())],
             signed_area_maximum_error=float(np.max(abs(rho-actual))))
        test=np.linspace(-1.,1.,15);xy=np.stack(np.meshgrid(test,test),axis=-1).reshape(-1,2)
        v,F,omega=self.rate(xy)
        self.scale=1./max(.025,float(np.linalg.norm(v,axis=1).max())/.72,
                          float(np.linalg.norm(omega,axis=1).max())/1.8)

    def data(self,x):
        u=monomials(x)@self.co
        d=np.stack((monomials(x,1,0)@self.co,monomials(x,0,1)@self.co),axis=1)
        uu,uv,vv=[monomials(x,i,j)@self.co for i,j in ((2,0),(1,1),(0,2))]
        den=1.+np.sum(u*u,axis=1);ds=2.*np.sum(d*u[:,None,:],axis=2)
        N=((2.-den)[:,None]*self.n+2.*u@self.A)/den[:,None]
        Nk=(2.*d@self.A-ds[:,:,None]*(self.n+N)[:,None,:])/den[:,None,None]
        det=determinant(d[:,0],d[:,1])
        grad=np.column_stack((determinant(uu,d[:,1])+determinant(d[:,0],uv),
                              determinant(uv,d[:,1])+determinant(d[:,0],vv)))
        rho=4.*det/den**2
        return N,Nk,rho,4.*grad/den[:,None]**2-2.*rho[:,None]*ds/den[:,None]

    def rate(self,x):
        N,D,rho,dr=self.data(x)
        base=1.-np.sum(x*x,axis=1);w=np.where(np.real(base)>0,base,0.)
        poly=1.+.34*x[:,0]-.51*x[:,1];h=w**5*poly
        dh=w[:,None]**5*np.array([.34,-.51])-10.*w[:,None]**4*x*poly[:,None]
        g=2.*h[:,None]*dr+rho[:,None]*dh
        V=np.column_stack((g[:,1],-g[:,0]));F=rho*rho*h
        Nt=np.einsum('ni,nij->nj',V,D)
        return V,F,np.cross(N,Nt)+F[:,None]*N

    def evolution(self,x,amount,steps):
        state=np.zeros((len(x),6),dtype=x.dtype);state[:,:2]=x;state[:,2]=1.
        step=float(amount)*self.scale/steps
        def rhs(state):
            v,_,w=self.rate(state[:,:2])
            return np.column_stack((v,quaternion_rate(w,state[:,2:])))
        for _ in range(steps):
            a=rhs(state);b=rhs(state+step*a/2);c=rhs(state+step*b/2);d=rhs(state+step*c)
            state+=step*(a+2*b+2*c+d)/6
            q=state[:,2:];q/=np.sqrt(np.sum(q*q,axis=1))[:,None]
        return rotate(state[:,2:]),state[:,:2]


@measured('R940B_material_differentials_through_true_sampled_signed_curvature_signs_and_fitted_analytic_sphere_maps')
def patches(x,labels,orientation):
    n,dn,_=normal_pair(x);n=n*orientation[:,None];dn=dn*orientation[:,None,None]
    chart=np.asarray([v[0] for v in labels]);uv=np.asarray([v[1:] for v in labels],float)
    proposals=[];reports=[]
    # Tube, shoulder and disk use their own actual native coordinates. Each support is contained
    # strictly within one shell face. This does not assume higher regularity at an internal physical seam.
    for name,rad,lo,hi in (('tube',1.15,0.,6.5),('upper',.22,0.,1.),('lower',.22,0.,1.),('upper-disk',.22,0.,1.13)):
        subset=np.flatnonzero(chart==name);candidates=[]
        for i in subset:
            u,p=uv[i]
            if u-rad<=lo or u+rad>=hi:continue
            delta=np.column_stack(((uv[subset,0]-u)/rad,np.angle(np.exp(1j*(uv[subset,1]-p)))/1.25))
            ids=np.flatnonzero(np.sum(delta*delta,axis=1)<1.26**2)
            if len(ids)<14:continue
            original=dn[subset[ids]]*np.array([rad,1.25])[None,:,None]
            density=np.sum(n[subset[ids]]*np.cross(original[:,0],original[:,1]),axis=1)
            # Prefer true sign-changing neighborhoods, retaining a measured regular one when this face has no crossing.
            change=max(0.,min(float(density.max()),float(-density.min())))
            candidates.append((change,float(np.ptp(density)),i,u,p,delta,ids,original))
        for irow in sorted(candidates,key=lambda q:(q[0],q[1]),reverse=True):
            change,span,i,u,p,delta,ii,grad=irow
            if span<1.e-8:continue
            try:patch=Patch(n[i],delta[ii],n[subset[ii]],grad)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                reports.append(dict(chart=name,center=[u,p],fit_error=str(e)));continue
            q=np.flatnonzero(np.sum(delta*delta,axis=1)<1.)
            proposals.append((patch,subset[q],delta[q],np.array([rad,1.25])))
            reports.append(dict(chart=name,center=[u,p],native_radii=[rad,1.25],support_count=len(q),
                                regularization_scale=patch.scale,actual_sign_crossing=bool(change>0),**patch.report))
            break
    return proposals,reports


@measured('R940B_common_material_Hamiltonian_flow_and_two_derivatives_of_the_identical_finite_spatial_rotation')
def transport(n,regions,amount,steps=12):
    R=np.broadcast_to(np.eye(3),(n,3,3)).copy();D=np.zeros((n,2,3,3));errors=[]
    eps=1.e-24
    for patch,ids,x,width in regions:
        rotation,z=patch.evolution(x,amount,steps);fine,zz=patch.evolution(x,amount,2*steps)
        R[ids]=fine
        for k in (0,1):
            xc=x.astype(complex);xc[:,k]+=1j*eps
            Rj,_=patch.evolution(xc,amount,2*steps)
            D[ids,k]=Rj.imag/(eps*width[k])
        N0=patch.data(x)[0];N1=patch.data(zz)[0]
        errors.append(dict(rotation_between_steps_and_double=float(np.max(abs(fine-rotation))),
               maximum_material_drift_between_steps_and_double=float(np.max(abs(z-zz))),
               transported_fitted_normal_residual=float(np.max(abs(np.einsum('nij,nj->ni',fine,N0)-N1)))))
    return R,D,errors


def unit_phase(X,donor,R,dR,weights,orientation,tau):
    normal,dn,_=normal_pair(X);normal*=orientation[:,None];dn*=orientation[:,None,None]
    N=np.einsum('nij,nj->ni',R,normal);Nk=dn@R.swapaxes(1,2)+np.einsum('nkij,nj->nki',dR,normal)
    d0=rotated_data(X,R,dR);A,B=rotate_gauge(R,dR,N,Nk,np.full(len(X),np.pi/2),np.zeros((len(X),2)))
    d1=rotated_data(X,A,B)
    w=weights/weights.sum();Z=np.column_stack((d0['nu'],d1['nu']));eig,vec=np.linalg.eigh(Z.T@(w[:,None]*Z))
    v=vec[:,0];T=v[0]*d0['T']+v[1]*d1['T'];L=d0['L']
    if np.einsum('n,nij,nij->',w,L@T,L@donor[:,1:3])<0.:v=-v;T=-T
    D=v[0]*d0['second']+v[1]*d1['second']
    c=np.einsum('n,ni,ni->',w,d0['alpha'],d0['alpha'])
    k=D@N[:,:,None];kk=k[:,(0,1,1,2),0].reshape(-1,2,2)
    return (T,D),dict(constant_phase=v,normal_closure_eigenvalues=eig,tangent_curl_RMS=float(np.sqrt(c)),
                      curvature_product_if_closed=float(tau*np.max(abs(np.linalg.eigvalsh(L@kk@L.swapaxes(1,2))))),
                      unit_conformal_scale=True,actual_integrated_body_requires_its_own_measurements=True)
