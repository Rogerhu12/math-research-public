"""Finite commuting-latitude metric cuts with two newly free stationary endpoint integrals."""
import numpy as np
from scipy.optimize import linprog


class Metric:
    def __init__(self,X,basis,target,yy):
        x=np.asarray(X).reshape(-1,6,3);y=np.asarray(yy).ravel()
        M=np.asarray(target).reshape(-1,2,2);m=np.sqrt(M[:,0,0]);D=np.sqrt(M[:,1,1])
        self.U=x[:,1]/m[:,None];self.V=x[:,2]/D[:,None];self.J=np.zeros((len(y),basis.count,3))
        from r935_two_stationary_cap_poses_and_the_complete_marked_spatial_shell import cross_axis
        w=basis.values(y)[...,1]/m[:,None]
        self.J[:,:basis.n]=w[...,None]*cross_axis(x[:,0])[:,None]
        self.J[:,basis.n:,2]=w
        self.sig=np.linalg.norm(self.V,axis=1)
        self.T=self.V/self.sig[:,None];P=self.U-np.sum(self.U*self.T,axis=1)[:,None]*self.T
        N=np.linalg.norm(P,axis=1)
        if np.any(N<=0) or np.any(self.sig<=0):raise ValueError('zero material slope in the incoming sphere')
        self.n=P/N[:,None]
    def residual(self,d):
        U=self.U+np.einsum('nka,k->na',self.J,d)
        e=np.sum(U*U,axis=1);f=np.sum(U*self.V,axis=1);g=self.sig**2;s=np.hypot(e-g,2*f)
        l=(e+g-s)/2;h=(e+g+s)/2;loss=np.maximum(h-1,1-l);i=int(np.argmax(loss))
        return U,dict(eta=float(loss[i]),max_index=i,relative_gram_at_peak=[float(x[i]) for x in (e,f,g)],
                      angular_floor=float(np.max(abs(g-1))),rms=float(np.sqrt(np.mean((e-1)**2+2*f*f+(g-1)**2))))
    def cone_step(self,eta,curr,limits,trust,guards,iterations,cap):
        u=1+eta;l=1.-eta;s2=self.sig**2
        if np.any(s2>u) or np.any(s2<l):return None,dict(angular_infeasible=True,angular_floor=float(np.max(abs(s2-1))))
        count=self.J.shape[1];rows=[];rhs=[];seen=set()
        def cut(a,b):
            k=(np.round(a,11).tobytes(),round(float(b),11))
            if k in seen:return False
            seen.add(k);rows.append(np.r_[a,np.zeros(count),-1]);rhs.append(b);return True
        for a,b in guards:cut(a,b)
        for i in range(count):
            for sign in (1,-1):
                v=np.zeros(2*count+1);v[i]=sign;v[count+i]=-1;rows.append(v);rhs.append(0.)
        for sign,limit in ((1,limits[1]),(-1,-limits[0])):
            v=np.zeros(2*count+1);v[count//2:count]=sign;rows.append(v);rhs.append(limit-sign*curr)
        d=np.zeros(count);track=[];best=(np.inf,None);status='finite cut budget'
        for it in range(iterations+1):
            U,measured=self.residual(d);xi=np.sum(U*self.T,axis=1);normal=np.sum(U*self.n,axis=1)
            track.append(measured)
            if measured['eta']<best[0]:best=measured['eta'],d.copy()
            fresh=0
            for upper in (True,False):
                if not upper and l<=0:continue
                gap=u-s2 if upper else s2-l
                # Degenerate angular equality needs zero shear, plus the remaining scalar norm check.
                tie=gap==0.;active=~tie;z=np.zeros(len(gap));gr=np.zeros_like(U)
                for i in np.flatnonzero(tie):
                    slope=self.T[i]@self.J[i].T
                    if abs(xi[i])>1e-10:fresh+=cut(np.sign(xi[i])*slope,np.sign(xi[i])*(slope@d-xi[i]))
                if upper:
                    f=np.zeros_like(gap);f[active]=s2[active]/gap[active]
                    z=np.sum(U*U,axis=1)+f*xi**2-u
                    gr=2*(U+(f*xi)[:,None]*self.T)
                else:
                    f=np.zeros_like(gap);f[active]=l/gap[active]
                    den=np.sqrt(l+f*xi**2)
                    z=den-normal;gr=(f*xi/den)[:,None]*self.T-self.n
                ids=np.argsort(z)[-cap:][::-1]
                for i in ids:
                    if z[i]<=1e-10:break
                    slope=self.J[i]@gr[i];fresh+=cut(slope,slope@d-z[i])
            if not fresh:
                status='no new finite cut';break
            lp=linprog(np.r_[np.zeros(count),np.full(count,.002/count),1.],A_ub=rows,b_ub=rhs,
                bounds=[(-trust,trust)]*count+[(0.,trust)]*count+[(0.,None)],method='highs')
            if not lp.success:status=lp.message;break
            d=lp.x[:count]
        _,r=self.residual(d)
        if r['eta']<best[0]:best=r['eta'],d.copy()
        return best[1],dict(target=eta,status=status,iterations=track,model_rows=len(rows),best_finite_eta=best[0])

    def best_along(self,d,interval,rounds=17):
        """Intersect all one-variable finite PSD conditions on an actual screw direction, including both lower sheets."""
        W=np.einsum('nka,k->na',self.J,d);g=self.sig**2
        e=np.sum(self.U**2,axis=1);b=2*np.sum(self.U*W,axis=1);a=np.sum(W*W,axis=1)
        f=np.sum(self.U*self.V,axis=1);k=np.sum(W*self.V,axis=1)
        def feasible(eta):
            l,u=1-eta,1+eta
            if np.any(g>u) or np.any(g<l):return None
            lo,hi=interval;holes=[]
            rules=[(-a,-b,u-e),(-(u-g)*a-k*k,-(u-g)*b-2*f*k,(u-g)*(u-e)-f*f)]
            if l>0:rules.extend(((a,b,e-l),((g-l)*a-k*k,(g-l)*b-2*f*k,(g-l)*(e-l)-f*f)))
            for A,B,C in rules:
                zero=A==0;bp=zero&(B>0);bm=zero&(B<0)
                if np.any(zero&(B==0)&(C<0)):return None
                if np.any(bp):lo=max(lo,float(np.max(-C[bp]/B[bp])))
                if np.any(bm):hi=min(hi,float(np.min(-C[bm]/B[bm])))
                if hi<lo:return None
                disc=B*B-4*A*C;conc=A<0
                if np.any(conc&(disc<0)):return None
                with_roots=(conc|(A>0)&(disc>0))
                if not np.any(with_roots):continue
                aa=A[with_roots];bb=B[with_roots];cc=C[with_roots]
                rt=np.sqrt(np.maximum(disc[with_roots],0.))
                qr=-.5*(bb+np.copysign(rt,bb))
                r1=qr/aa;r2=np.divide(cc,qr,out=(-.5*bb/aa).copy(),where=qr!=0)
                left=np.minimum(r1,r2);right=np.maximum(r1,r2);must=aa<0
                if np.any(must):
                    lo=max(lo,float(max(left[must])));hi=min(hi,float(min(right[must])))
                    if hi<lo:return None
                bad=(~must)&(left<hi)&(right>lo)
                if np.any(bad):holes.append(np.column_stack((left[bad],right[bad])))
            if not holes:return float(np.clip(0.,lo,hi))
            ranges=np.concatenate(holes);ranges=ranges[(ranges[:,0]<hi)&(ranges[:,1]>lo)]
            if not len(ranges):return float(np.clip(0.,lo,hi))
            # For a convex quadratic the excluded interval is open, so coincident endpoints are admissible.
            ranges=ranges[np.argsort(ranges[:,0],kind='stable')]
            covers=np.maximum.accumulate(np.maximum(ranges[:,1],lo))
            previous=np.r_[lo,covers[:-1]]
            gap=np.flatnonzero(ranges[:,0]>=previous)
            t=previous[gap[0]] if len(gap) else covers[-1]
            return float(t) if t<=hi else None
        z=np.zeros_like(d);_,original=self.residual(z);best=original['eta'];pick=0.;lower=float(max(abs(g-1)))
        trace=[]
        for it in range(rounds):
            eta=(lower+best)/2;t=feasible(eta)
            if t is None:lower=eta;continue
            er=e+t*(b+t*a);fr=f+t*k;spread=np.hypot(er-g,2*fr)
            real=float(np.max(np.maximum((er+g+spread)/2-1.,1.-(er+g-spread)/2)))
            trace.append([eta,t,real])
            if real<best:best=real;pick=t
            else:break
        return pick*d,dict(kind='direct intersection of all finite quadratic PSD constraints on one full physical screw direction',
            scale=pick,floor_from_angle=original['angular_floor'],original=original['eta'],actual_replayed_metric=best,
            bisection_lower_float=lower,trials=trace,roundoff_certified=False)
