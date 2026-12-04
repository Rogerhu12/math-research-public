"""Evaluate any receiving cut of the archived ruled spindle from one position and in the same material angle."""
import numpy as np
import r938_restore_the_wide_spindle_in_all_material_labels_by_inverting_its_true_ruled_annulus as wide

class ReceivingCuts:
    def __init__(self,archive,reference=.55):
        # Only the three saved endpoints of the Cauchy transport enter the
        # ruled annulus. No spatial frame equation or Cauchy initial-value
        # problem is solved here.
        tap=wide.tap
        class End:
            boundary=tap.Taper.boundary
        c=End()
        c.H=float(archive['height']);c.delta=float(archive['delta'])
        c.P=float(archive['P_terminal']);c.v=float(archive['v_terminal'])
        c.cap=tap.physical.Spindle(.35,.21,.94)
        end=np.asarray(archive['scaled_position_coeffs_tau_twojets'])[-1]
        c.glast=end[0].copy();c.tlast=end[1].copy()
        c.blast=tap.fourier(archive['final_scaled_evolution'][1])
        self.rule=wide.Ruled(c);self.P0=c.P;self.v=c.v;self.H=c.H
        self.labels=archive['material_u'].copy();self.reference=reference
        self.cache={}
        ids=np.flatnonzero(archive['selected_p']==reference)
        if len(ids)!=1 or not .79<c.v<.81:raise ValueError('Unexpected original ruling or reference cut')
        j=self.nine(reference,self.labels)
        baseline=archive['all_nine_at_selected_radii'][ids[0]]
        self.original_error=np.max(np.linalg.norm(j-baseline,axis=-1),axis=2)
        if self.original_error.max()>2e-8:raise ArithmeticError('Source ruled annulus does not reproduce its true nine traces')
        fast=self.rim(reference,self.labels)
        self.fast_registration_error=np.max(np.linalg.norm(fast-np.stack((j[0,0],j[1,0],j[0,1])),axis=-1),axis=1)
        if self.fast_registration_error.max()>3e-10:raise ArithmeticError('First derivatives of the ruled map were not reproduced')

    def travel(self,P):
        if not self.P0<=P<=.75:raise ValueError('Receiving cut lies outside the registered ruled donor')
        return (P-self.P0)/self.v

    def nine(self,P,u):
        return self.rule.jet(self.travel(P),np.asarray(u),arrival=True)[0]

    def rim(self,P,u):
        """X, incoming X_s, and X_u at one P; the pole translation is separate."""
        u=np.asarray(u);key=(float(P),u.shape,u.tobytes())
        if key in self.cache:return self.cache[key]
        t=self.travel(P);r=self.rule.r
        a,j=self.rule.inverse_alpha(t,u)
        g,D,bb=self.rule.c.boundary(a,1)
        beta,beta_a=bb
        z=wide.positive_root(t,beta,r)
        den=r+(1+beta*beta)*z;zt=(r+t)/den
        za=-beta*beta_a*z*z/den
        drift=-beta*r*zt/(self.v*((r+z)**2+(beta*z)**2))
        Xa=g[1]+za[:,None]*D[0]+z[:,None]*D[1]
        X=g[0]+z[:,None]*D[0];Xu=Xa/j[:,None]
        Xs=-zt[:,None]*D[0]+drift[:,None]*Xu
        result=np.stack((X,Xs,Xu))
        if len(self.cache)>15:self.cache.clear()
        self.cache[key]=result
        return result

    def boundary_trace(self,P):
        # Quotient using the actual tensor derivatives rather than assuming a
        # perfect finite mirror. Return the signed ell in the e_u cross e_s convention.
        J=self.nine(P,np.array([0.,np.pi/2]));X,T,U=J[0,0],J[1,0],J[0,1]
        T1=-J[2,0]/self.v;U1=-J[1,1]/self.v;UU1=-J[1,2]/self.v
        normal=np.cross(U,T);area=np.linalg.norm(normal,axis=1);N=normal/area[:,None]
        diff=np.cross(U1,T)+np.cross(U,T1)
        dN=(diff-np.sum(diff*N,axis=1)[:,None]*N)/area[:,None]
        speed2=np.sum(U*U,axis=1);ell=np.sum(J[0,2]*N,axis=1)/speed2
        dell=(np.sum(UU1*N+J[0,2]*dN,axis=1)-2*ell*np.sum(U*U1,axis=1))/speed2
        return dict(position=X,arrival_tangent=T,angular_tangent=U,normal=N,ell=ell,
            dposition=-T/self.v,dtangent=T1,dangular_tangent=U1,dell=dell,
            relative_first_form=np.stack((np.sum(T*T,axis=1)-1,np.sum(T*U,axis=1)/P,speed2/P**2-1)))
