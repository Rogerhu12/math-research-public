"""Regular compact material charts with explicit contact derivative and Hessian."""
import numpy as np

class MetricChart:
    def __init__(self,centers,G,H,strength,protected=None,radius=2.35):
        self.centers=np.asarray(centers,float)%1
        self.protected=np.empty((0,2)) if protected is None else np.asarray(protected,float).reshape(-1,2)%1
        self.r=[];self.C=[];self.diag=[];self.logscale=[]
        sites=self.centers
        powers=np.broadcast_to(np.asarray(strength,float),(len(sites),))
        for i,(g,h,p) in enumerate(zip(G,H,powers)):
            L=np.linalg.cholesky(g).T
            Linv=np.linalg.inv(L);Hbar=Linv.T@h@Linv
            val,V=np.linalg.eigh(Hbar)
            if np.any(val<=0):raise ValueError('metric is not positive definite')
            d=.5*p*np.log(val)
            self.C.append(V.T@L);self.diag.append(d)
            norm=float(np.sqrt(np.dot(d,d)+1e-16))
            self.logscale.append(float(np.logaddexp(0.,24*(norm-.45))))
            invg=Linv@Linv.T
            caps=[radius,.465/np.sqrt(np.diag(invg)).max()]
            copies=np.stack(np.meshgrid([-1.,0.,1.],[-1.,0.,1.],indexing='ij'),axis=-1).reshape(-1,2)
            def images(points):
                d=(points-sites[i]+.5)%1-.5
                v=(d[:,None]+copies[None]).reshape(-1,2)
                return v[np.any(v!=0.,axis=1)]
            others=images(np.vstack((sites[:i],sites[i+1:])))
            if len(others):
                distance=np.linalg.norm(others,axis=1);direction=others/distance[:,None]
                support=np.sqrt(np.einsum('pi,ij,pj->p',direction,invg,direction))
                caps.append(.465*np.min(distance/support))
            fixed=images(self.protected)
            if len(fixed):
                caps.append(.95*np.min(np.sqrt(np.einsum('pi,ij,pj->p',fixed,g,fixed))))
            self.r.append(min(caps))
        self.r=np.asarray(self.r);self.C=np.asarray(self.C);self.diag=np.asarray(self.diag)
        self.logscale=np.asarray(self.logscale)
    def mapped(self,x):
        x=np.asarray(x,float).reshape(-1,2)
        out=x.copy();jac=np.broadcast_to(np.eye(2),(len(x),2,2)).copy()
        hes=np.zeros((len(x),3,2));changed=np.zeros(len(x),bool)
        for site,c,d,R,ell in zip(self.centers,self.C,self.diag,self.r,self.logscale):
            z=(x-site+.5)%1-.5;y=z@c.T
            ss=np.sum(y*y,axis=1)/(R*R);inside=ss<1
            if not np.any(inside) or np.all(d==0.):continue
            if np.any(changed&inside):raise ArithmeticError('material chart boxes intersect')
            changed|=inside
            s=ss[inside];v=y[inside]
            # For the small matrices used on this surface ell may be near
            # 10^-5. The exact center branch also avoids division by zero
            # in the thin transition of a very large, but finite, matrix.
            pos=s>0;rho=np.zeros(len(s));rho1=np.zeros(len(s));rho2=np.zeros(len(s))
            if np.any(pos):
                if ell<.4:
                    b=np.expm1(ell);value=np.log1p(b*s[pos])/ell
                else:
                    value=np.logaddexp(np.log1p(-s[pos]),np.log(s[pos])+ell)/ell
                dd=(-np.expm1(-ell))/(s[pos]+(1-s[pos])*np.exp(-ell))
                rho[pos]=value;rho1[pos]=dd/ell;rho2[pos]=-dd*dd/ell
            chi=(1-rho)**5;first=-5*(1-rho)**4*rho1
            second=20*(1-rho)**3*rho1*rho1-5*(1-rho)**4*rho2
            amp=np.exp(chi[:,None]*d)
            inv=np.linalg.inv(c)
            out[inside]=x[inside]+(v*(amp-1))@inv.T
            cs=c.T
            ds=2*v@c/(R*R);fd=first[:,None]*ds
            J=amp[:,None,:]*(cs[None,:,:]+(v*d)[:,None,:]*fd[:,:,None])
            jac[inside]=J@inv.T
            for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
                dd=second*ds[:,a]*ds[:,b]+first*2*np.dot(cs[a],cs[b])/(R*R)
                hh=amp*d*(cs[a]*fd[:,b,None]+cs[b]*fd[:,a,None]+v*dd[:,None]+
                            d*v*(fd[:,a]*fd[:,b])[:,None])
                hes[inside,k]=hh@inv.T
        return out%1,jac,hes,changed

    def verify_spatial_derivatives(self):
        # Independent directional differences in the genuine transition
        # of the material chart, including a point just outside its support.
        rows=[];I=len(self.centers)
        for i in range(min(I,5)):
            C=self.C[i];ci=np.linalg.inv(C);r=self.r[i]
            direction=ci@np.array([.61,.79])*r
            for offset in ([.24,.17],[.72,-.11],[.966,.011],[1.035,.013]):
                x=(self.centers[i]+ci@np.asarray(offset)*r)[None]%1.
                y,J,S,_=self.mapped(x)
                first=direction@J[0]
                second=direction[0]**2*S[0,0]+2*direction[0]*direction[1]*S[0,1]+direction[1]**2*S[0,2]
                check=[]
                for e in (.002,.001,.0005,.00025):
                    yp,jp,_,_=self.mapped((x+e*direction)%1.)
                    ym,jm,_,_=self.mapped((x-e*direction)%1.)
                    d1=(((yp[0]-ym[0]+.5)%1)-.5)/(2*e)
                    d2=direction@(jp[0]-jm[0])/(2*e)
                    check.append([float(max(abs(first-d1))),float(max(abs(second-d2)))])
                rows.append(check)
        return np.max(np.asarray(rows),axis=0).tolist()

    def tested(self,G,H):
        x,J,S,_=self.mapped(self.centers)
        H0=np.stack([np.linalg.inv(np.linalg.cholesky(h)) for h in H])
        changed=J@G@J.swapaxes(1,2)
        def eig(g):return np.linalg.eigvalsh(H0@g@H0.swapaxes(1,2))
        old,new=eig(G),eig(changed)
        return dict(initial=np.max(abs(np.log(old)),axis=1).tolist(),actual=np.max(abs(np.log(new)),axis=1).tolist(),
            position=float(np.max(abs((x-self.centers+.5)%1-.5))),max_second_derivative_at_center=float(np.max(abs(S))),
            minimum_material_jac_at_centers=float(min(np.linalg.det(J))),radii=self.r.tolist())

def compose_six(W,J,S):
    T=J@W[:,1:3];out=[W[:,0],T[:,0],T[:,1]]
    for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        v,f=J[:,a,0],J[:,a,1];w,g=J[:,b,0],J[:,b,1]
        out.append((v*w)[:,None]*W[:,3]+(v*g+f*w)[:,None]*W[:,4]+(f*g)[:,None]*W[:,5]+
            np.einsum('pi,pij->pj',S[:,k],W[:,1:3]))
    return np.stack(out,axis=1)
