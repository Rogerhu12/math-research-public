"""Finite Gram steps from one integrable scalar Cartesian displacement on the full annulus."""
import numpy as np
from scipy.optimize import linprog


class ScalarGram:
    """Rows use the same scalar column on every physical sample and one internally consistent pointwise sheet."""
    def __init__(self,tangent,target,axis,height_columns):
        # tangent (...,2,3), target (...,2,2), axis (...,3), height_columns (...,2,n).
        T=np.asarray(tangent,dtype=float).reshape(-1,2,3)
        g=np.broadcast_to(np.asarray(target,dtype=float),np.shape(tangent)[:-2]+(2,2)).reshape(-1,2,2)
        U=np.broadcast_to(np.asarray(axis,dtype=float),np.shape(tangent)[:-2]+(3,)).reshape(-1,3)
        J=np.asarray(height_columns,dtype=float).reshape(len(T),2,-1)
        if np.any(abs(np.linalg.norm(U,axis=1)-1)>2e-12) or not np.isfinite(T).all() or not np.isfinite(J).all():
            raise ValueError('invalid physical height axis or nonfinite field')
        L=np.linalg.cholesky(g);A=np.linalg.solve(L,T);G=A@A.transpose(0,2,1)
        C=np.linalg.solve(L,J);h=np.einsum('nij,nj->ni',A,U)
        P=A-h[...,None]*U[:,None];B=P@P.transpose(0,2,1)
        self.b,self.V=np.linalg.eigh(B)
        self.h=np.einsum('nij,ni->nj',self.V,h);self.J=self.V.transpose(0,2,1)@C
        self.count=J.shape[2];self.rows=len(T)
        self.original_spectrum=np.linalg.eigvalsh(G)
        self.floor=float(np.max(abs(self.b[:,1]-1.)))

    def exact(self,coefficients):
        c=np.asarray(coefficients,float);w=self.h+np.einsum('nik,k->ni',self.J,c)
        M=w[...,None]*w[:,None,:];M[:,0,0]+=self.b[:,0];M[:,1,1]+=self.b[:,1]
        ev,V=np.linalg.eigh(M);error=np.max(abs(ev-1),axis=1);i=int(np.argmax(error))
        return w,ev,V,dict(eta=float(error[i]),location=i,spectrum=ev[i].tolist(),
                       projected_spectrum=self.b[i].tolist(),fixed_axis_floor=self.floor,
                       relative_rms=float(np.sqrt(np.mean(np.sum((ev-1)**2,axis=1)))))

    def integrated_direction(self,guide,trust,ridge):
        # At one point the smaller projected eigenvector gives the standard best rank-one addition.
        # Here the two slopes are derivatives of the same scalar field on the entire annulus.
        v=self.h[:,0];alt=self.J[:,0]@guide
        signs=np.where(v>1e-9,1.,np.where(v< -1e-9,-1.,np.where(alt>=0,1.,-1.)))
        desired=np.zeros_like(self.h);desired[:,0]=signs*np.sqrt(np.maximum(0.,1-self.b[:,0]))
        rhs=desired-self.h
        old=np.max(abs(self.original_spectrum-1.),axis=1)
        weights=.05+old**2
        J=self.J.reshape(-1,self.count);w=np.repeat(weights,2)
        gram=(J.T*w)@J;b=J.T@(w*rhs.ravel())
        scale=max(np.trace(gram)/self.count,1e-12)
        d=np.linalg.solve(gram+ridge*scale*np.eye(self.count),b)
        size=np.max(abs(d),initial=0.)
        if size>trust:d*=trust/size
        return d,dict(original=self.exact(np.zeros(self.count))[3],actual=self.exact(d)[3],
                      integrated_residual=float(np.sqrt(np.average(np.sum((self.h+np.einsum('nik,k->ni',self.J,d)-desired)**2,axis=1),weights=weights))),
                      rank_one_floor=self.floor)
    def certify_and_cut(self,c,eta,signs,cap,tolerance):
        if not np.isfinite(eta) or eta<0:raise ValueError('the relative metric radius must be finite and nonnegative')
        l=1-eta;u=1+eta;lo=self.b[:,0];hi=self.b[:,1]
        if np.any(hi>u+tolerance) or np.any(hi<l-tolerance):
            return [],dict(infeasible_projection=True,floor=self.floor,eta=eta)
        w,ev,V,real=self.exact(c);res=[];bad=[];ties=[]
        # Every test direction gives the exactly valid upper pair |v.w|<=sqrt(u-v.Bv).
        idx=np.argsort(ev[:,1]-u)[-cap:][::-1]
        for i in idx:
            debt=ev[i,1]-u
            if debt<=tolerance:break
            v=V[i,:,1];rhs=u-(self.b[i]*v*v).sum()
            if rhs<-tolerance:return [],dict(infeasible_projection=True,floor=self.floor,eta=eta)
            v=v*(1. if v@w[i]>=0. else -1.)
            res.append((float(debt),v@self.J[i],float(np.sqrt(max(rhs,0.))-v@self.h[i]),int(i),'upper'))
        for i in np.flatnonzero((lo<l)&(l>0.)):
            x,y=w[i];s=signs[i];a=l-lo[i];b=hi[i]-l
            if b<=0.:
                # At equality the transverse component must vanish. A strictly negative gap is infeasible.
                if b<0.:return [],dict(infeasible_projection=True,floor=self.floor,eta=eta)
                if abs(y)>tolerance:
                    csign=1. if y>0 else -1.
                    ties.append((abs(y),csign*self.J[i,1],float(-csign*self.h[i,1]),int(i),'lower-degenerate-perpendicular'))
                v=np.sqrt(a)-s*x
                if v>tolerance:ties.append((float(v),-s*self.J[i,0],float(s*self.h[i,0]-np.sqrt(a)),int(i),'lower-degenerate-minor'))
            else:
                # Stable common scaling preserves the branch when the large projected eigenvalue approaches l.
                a0=np.sqrt(a);b0=np.sqrt(b);den=np.hypot(b0,y)
                violation=a0*den-s*b0*x
                if violation>tolerance*max(b0,1e-8):
                    g=np.array([-s*b0,a0*y/den])
                    rhs=g@w[i]-violation
                    bad.append((float(violation/max(b0,1e-8)),g@self.J[i],float(rhs-g@self.h[i]),int(i),'lower'))
        res.extend(sorted(bad+ties,key=lambda rec:rec[0],reverse=True)[:cap])
        return res,dict(infeasible_projection=False,eta=eta,actual=real,
                 cuts=len(res),selected_sheet_fits=not bool(res) and real['eta']<=eta+tolerance)

    def solve(self,eta,direction,trust,iterations=16,cap=24,tolerance=1e-9,physical_rows=()):
        n=self.count;direction=np.asarray(direction,float)
        # A true global scalar field supplies sheet orientation at nodes where the present component vanishes.
        v=self.h[:,0];guide=self.J[:,0]@direction
        signs=np.where(v>1e-9,1.,np.where(v< -1e-9,-1.,np.where(guide>=0,1.,-1.)))
        rows=[];rhs=[];seen=set();c=np.zeros(n);history=[];best=(np.inf,None)
        # The shared slack makes an incomplete cut model useful as a proposal. Exact finite rows decide eligibility.
        for gr,bound in physical_rows:
            a=np.zeros(2*n+1);a[:n]=gr;a[-1]=-1.;rows.append(a);rhs.append(float(bound))
        for i in range(n):
            for sign in (-1,1):
                a=np.zeros(2*n+1);a[i]=sign;a[n+i]=-1;rows.append(a);rhs.append(0.)
        status='iteration limit'
        for k in range(iterations+1):
            cuts,report=self.certify_and_cut(c,eta,signs,cap,tolerance);history.append(report)
            if report['infeasible_projection']:status='axis cannot attain the requested finite metric band';break
            value=report['actual']['eta']
            if value<best[0]:best=value,c.copy()
            if report['selected_sheet_fits']:status='finite entire-grid Gram band reached';break
            if k==iterations:break
            before=len(rows)
            for d,g,b,i,kind in cuts:
                # Deduplicate only identical stored cut coefficients, including their floating offset.
                token=(np.ascontiguousarray(g,dtype='<f8').tobytes(),float(b).hex())
                if token in seen:continue
                seen.add(token);a=np.zeros(2*n+1);a[:n]=g;a[-1]=-1.;rows.append(a);rhs.append(b)
            if len(rows)==before:status='same cuts active with a positive remaining error';break
            x=linprog(np.r_[np.zeros(n),np.full(n,1e-5/max(n,1)),1.],
                       A_ub=np.asarray(rows),b_ub=rhs,bounds=[(-trust,trust)]*n+[(0,None)]*(n+1),method='highs')
            if not x.success:status='finite cut solver '+str(x.message);break
            c=x.x[:n];history[-1]['relaxed_cut_slack']=float(x.x[-1])
        return best[1],dict(status=status,finite_history=history,requested_eta=eta,
                  tolerance=tolerance,cut_count=len(seen),observed_nodes=self.rows)
