"""Two positive normalized radial controls for the transition of a compact contact map."""
import numpy as np
import r940_apply_compact_rigid_rotations_translations_and_homotheties_on_the_two_actual_end_neighborhoods_of_an_ordered_spindle_contact as contact


def easing(s,b,c):
    """Value, first and second derivatives with respect to inward shell coordinate s."""
    z=np.clip(s,0.,1.)
    a=z*(1-z);x=2*z-1
    density=1+b*x+c*(x*x-1/7)
    standard=z**3*(10+z*(-15+6*z))
    F=standard+a**3*(-10*b-(60/7)*c*x)
    Fp=30*a*a*density
    Fpp=-60*a*x*density+30*a*a*(2*b+4*c*x)
    return F,Fp,Fpp


class Profiled(contact.Plateau):
    @classmethod
    def original_geometry(cls,F,b,c):
        G=cls.__new__(cls)
        G.__dict__=F.__dict__.copy()
        G.b,G.c=map(float,(b,c))
        if abs(G.b)+(6/7)*abs(G.c)>=1:
            raise ValueError('A modified radial cutoff is no longer a positive normalized transition')
        return G

    def apply(self,W,amplitude):
        if amplitude == 0:
            return W
        new=W.copy()
        selected=np.flatnonzero(self.active(W[0]))
        for start in range(0,len(selected),400):
            ids=selected[start:start+400]
            points,J,H=self.geometry(W[0,ids],amplitude)
            new[0,ids]=points
            for k in (1,2):
                new[k,ids]=np.einsum('nij,nj->ni',J,W[k,ids])
            for ix,iy,j in ((1,1,3),(1,2,4),(2,2,5)):
                new[j,ids]=np.einsum('nij,nj->ni',J,W[j,ids])+np.einsum('nijk,nj,nk->ni',H,W[ix,ids],W[iy,ids])
        return new

    def bound(self,coefficient):
        if self.kind=='rotation':return 1.
        D=(15/(8*(1-self.flat)))*(1+abs(self.b)+(6/7)*abs(self.c))
        if self.kind=='translation':
            return 1-abs(coefficient)*D*np.linalg.norm(self.rotation@self.axis/self.widths)
        return 1-abs(coefficient)*(1+D)

    def window(self,X):
        u=X-self.center
        Ar=u@self.form
        rr=np.sqrt(np.maximum(np.sum(Ar*u,axis=1),0.))
        root=1-self.flat
        w,d,dd=easing((1-rr)/root,self.b,self.c)
        g=np.zeros_like(X);H=np.zeros((len(X),3,3))
        chosen=(rr>self.flat)&(rr<1.)
        if np.any(chosen):
            r=rr[chosen]
            q=Ar[chosen]/r[:,None]
            h=(self.form[None,:,:]-q[:,:,None]*q[:,None,:])/r[:,None,None]
            first=-d[chosen]/root
            g[chosen]=first[:,None]*q
            H[chosen]=dd[chosen,None,None]*q[:,:,None]*q[:,None,:]/root**2+first[:,None,None]*h
        return w,g,H


def coefficients(ops):
    keys=sorted({(j,f.kind) for j,(fs,dz) in enumerate(ops) for f,amplitude in fs if amplitude})
    return keys


def modified(ops,keys,controls):
    controls=np.asarray(controls,float).reshape(len(keys),2)
    indices={key:i for i,key in enumerate(keys)}
    result=[]
    for j,(fields,dz) in enumerate(ops):
        group=[]
        for f,co in fields:
            b,c=controls[indices[j,f.kind]]
            F=Profiled.original_geometry(f,b,c)
            if F.bound(co)<=.50:
                raise ArithmeticError('A modified moving contact reverses a source line or ray')
            group.append((F,co))
        result.append((group,dz))
    return result


def formula_check():
    s=np.linspace(.014,.986,43);h=2e-5
    estimates=[]
    for b,c in ((.31,.28),(-.29,.34),(.26,-.35)):
        F,Fp,Fpp=easing(s,b,c)
        L=easing(s-h,b,c);R=easing(s+h,b,c)
        estimates.append(max(np.max(abs((R[0]-L[0])/(2*h)-Fp)),np.max(abs((R[1]-L[1])/(2*h)-Fpp))))
        z=easing(np.array([-1.,0.,1.,2.]),b,c)
        if not np.all(z[0]==[0.,0.,1.,1.]) or np.any(z[1]) or np.any(z[2]):
            raise ArithmeticError('A central pose or the exterior changed')
    if max(estimates)>5e-7:raise ArithmeticError(('The normalized cutoff two-jet failed',estimates))
    return list(map(float,estimates))
