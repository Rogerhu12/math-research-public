"""Finite two-generator Cayley fitting with true physical material, metric, curvature, and contact residuals."""
import numpy as np
from scipy.optimize import least_squares
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class Endpoints:
    def __init__(self,m,atlas,contacts,D,inputs):
        self.m=m;self.a=atlas;self.D=D
        raw=np.stack([v for u,z,_ in inputs for v in (u,z)])
        _,s,V=np.linalg.svd(raw,full_matrices=False);V=V[s>1.e-8*s[0]][:5].copy()
        self.basis=np.stack([v/max(np.linalg.norm(m.matrix(v),2),1.e-12) for v in V])
        self.G=np.stack([m.matrix(v) for v in self.basis]);self.k=len(V)
        self.phi=np.stack([b@m.lift for b in atlas.B],axis=1)
        lookup={int(v):j for j,v in enumerate(atlas.ids)}
        self.contacts=[(lookup[i],lookup[j],sign) for _,i,j,sign in contacts if i!=j and i in lookup and j in lookup]
        self.phases=[]
        for t in (.40,.73,1.):
            q,S,c=m.state(t);y=(atlas.Y+atlas.delta(q))@S
            self.phases.append((t,m.clock(t),c.ravel(),y))
        self.anchors=[]
        anchors,old=m.q.anchors(m.nodes[-1],m.P[-1])
        for ids,w,kind in anchors[:4]:
            a=w@(m.phi[ids]-m.phi[ids[0]])
            y=w@(old[ids]-old[ids[0]]);x=w@(m.q.X[ids]-m.q.X[ids[0]])
            if np.linalg.norm(y)>1.e-10:self.anchors.append((a,y,x,kind))

    def advance(self,g,h,z,t,jac):
        n=len(self.G);S=np.einsum('i,imn->mn',g,self.G);V=np.einsum('i,imn->mn',h,self.G);I=np.eye(len(S))
        A=I-.5*t*S;B=I-.5*t*t*V
        x=np.linalg.solve(A,(I+.5*t*S)@z)
        y=np.linalg.solve(B,(I+.5*t*t*V)@x)
        if not jac:return (y-z).reshape(-1,3),None
        J1=np.linalg.solve(A,.5*t*(self.G@(z+x)).T)
        J1=np.linalg.solve(B,(I+.5*t*t*V)@J1)
        J2=np.linalg.solve(B,.5*t*t*(self.G@(x+y)).T)
        return (y-z).reshape(-1,3),np.column_stack((J1,J2)).reshape(-1,3,2*n)

    def evaluate(self,x,jac):
        g,h=x[:self.k],x[self.k:];r=[];J=[];a=self.a
        def put(row,dr):
            r.extend(np.asarray(row).ravel())
            if jac:J.extend(np.asarray(dr).reshape(-1,2*self.k))
        for t,z,c,y0 in self.phases:
            dc,jc=self.advance(g,h,c,z,jac);Y=y0+np.einsum('nim,mc->nic',self.phi,dc,optimize=True)
            dY=np.einsum('nim,mcj->nicj',self.phi,jc,optimize=True) if jac else None
            T=Y[:,1:3];I=T@T.swapaxes(1,2);A=a.L@T
            E,K,frames,L,N=spectra(Y,a.h)
            metric=A@A.swapaxes(1,2)-np.eye(2)
            # Direct matrix entries remain smooth at repeated metric eigenvalues.
            scale=np.array([1.,np.sqrt(2.),1.])[None,:]/np.sqrt(len(T))
            dr=None
            if jac:
                dA=np.einsum('nij,njck->nick',a.L,dY[:,1:3]);dI=np.einsum('nic,njck->nijk',A,dA);dI+=dI.swapaxes(1,2).copy()
                dr=dI[:,[0,0,1],[0,1,1]]*scale[:,:,None]
            put(metric[:,[0,0,1],[0,1,1]]*scale,dr)
            for j in range(2):
                v=frames[:,:,j];k=K[:,j]
                w=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1);rr=.1*self.D
                dkap=None
                if jac:
                    B=np.einsum('ni,nic->nc',w,Y[:,3:]);gamma=np.linalg.solve(I,(T@B[:,:,None]))[:,:,0]
                    dH=np.einsum('ni,nick->nck',w,dY[:,3:])-np.einsum('ni,nick->nck',gamma,dY[:,1:3])
                    tan=np.einsum('ni,nic->nc',v,T);dt=np.einsum('ni,nick->nck',v,dY[:,1:3])
                    dkap=rr*(np.einsum('ni,nik->nk',N,dH)-2*k[:,None]*np.einsum('ni,nik->nk',tan,dt))
                for sign in (-1.,1.):
                    b=sign*rr*k-.985;active=b>0.
                    put(2.5*np.maximum(b,0.),2.5*sign*active[:,None]*dkap if jac else None)
            for i,j,sign in self.contacts:
                V=Y[j,0]-Y[i,0];n=N[i]*a.g.orientation[a.ids[i]];tau=.1*self.D
                val=2*tau*sign*n@V-V@V
                ds=max(.025,np.linalg.norm(y0[j,0]-y0[i,0]))**2;dval=None
                if jac:
                    dx=dY[j,0]-dY[i,0];weight=np.linalg.solve(I[i],T[i]@V)
                    dn=-np.einsum('i,c,ick->k',weight,n,dY[i,1:3])
                    dval=(2*(tau*sign*n-V)@dx+2*tau*sign*dn)/ds
                put(2.*max(val/ds,0.),2.*(val>0.)*dval if jac else None)
            if t==1.:
                for w,y,first,kind in self.anchors:
                    val=y+w@dc;norm=np.linalg.norm(val)
                    deficit=.30+(np.linalg.norm(first)-norm)/self.D
                    dd=None if not jac else -(val/max(norm,1.e-12))@np.einsum('m,mcj->cj',w,jc)/self.D
                    put(self.material_weight*max(0.,deficit),self.material_weight*(deficit>0.)*dd if jac else None)
        put(.001*x,.001*np.eye(len(x)) if jac else None)
        return np.array(J) if jac else np.array(r)


@measured('B11_joint_two_stage_finite_Cayley_adjoint_and_true_three_phase_geometry_fit')
def fitted_directions(m,atlas,contacts,D,inputs):
    fit=Endpoints(m,atlas,contacts,D,inputs);out=[];scale=np.arange(2*fit.k,dtype=float)+1.;scale/=np.linalg.norm(scale)
    for weight in (.8,3.5):
        fit.material_weight=weight;x0=.02*np.sin(np.arange(2*fit.k)+.4)
        J=fit.evaluate(x0,True);eps=3.e-6
        a=(fit.evaluate(x0+eps*scale,False)-fit.evaluate(x0-eps*scale,False))/(2*eps)
        delerr=np.linalg.norm(a-J@scale)/(1.+np.linalg.norm(a))
        report=dict(type='joint finite two-stage Cayley inversion',material_weight=weight,
            actual_material_controls_per_velocity=fit.k,centered_signed_derivative_relative=float(delerr))
        if not np.isfinite(delerr) or delerr>1.e-3:
            out.append((None,None,report));continue
        try:
            sol=least_squares(lambda z:fit.evaluate(z,False),x0,jac=lambda z:fit.evaluate(z,True),
                bounds=(-1.5,1.5),max_nfev=26,method='trf',gtol=2.e-7,ftol=2.e-7,xtol=2.e-7)
            u=sol.x[:fit.k]@fit.basis;v=sol.x[fit.k:]@fit.basis
            report.update(iterations=sol.nfev,status=int(sol.status),before=float(np.linalg.norm(fit.evaluate(x0,False))),
                after=float(np.linalg.norm(sol.fun)),controls=sol.x)
            out.append((u,v,report))
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
            report['error']=str(exc);out.append((None,None,report))
    return out
