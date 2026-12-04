"""Physical derivatives and sectional distance bounds for a fixed nonconstant rotational metric."""
from fractions import Fraction
import numpy as np

import r938_select_a_complete_rotational_lapse_and_squared_radius_from_the_schur_intervals_of_a_lower_polar_annulus as schur
import r938_enclose_the_gauss_budget_and_both_true_latitude_means_on_either_schur_fitted_polar_metric as proof
import r938_translate_the_entire_hard_polar_disk_and_fit_the_gauss_curvature_of_the_lower_registered_annulus as original
import r938_vary_the_two_forward_material_labels_and_localized_cartesian_bends_of_the_full_half_shoulder_annulus_together as direct

class Clock(schur.Metric):
    def __init__(self,base,archive):
        super().__init__(base,archive['knots'])
        self.co[:]=archive['coefficients']
        if np.any(1+self.co<=0):raise ValueError('The positive spline metric lost its coefficient bound')
        self.base=base

    def first(self,x):
        j,q,P,lam,Ps,K=self.fields(x)
        dj=self.basis(x,1)@self.co[0];dq=self.basis(x,1)@self.co[1]
        log_lapse=-.5*(dj/j+dq/q)
        log_radius=lam*Ps/P
        return P,lam,log_radius,log_lapse

    def gauss(self,x):
        B,D,DD,DDD=(self.basis(x,i) for i in range(4))
        j=1+B@self.co[0];dj=D@self.co[0];ddj=DD@self.co[0]
        q=1+B@self.co[1];dq=D@self.co[1];ddq=DD@self.co[1];dddq=DDD@self.co[1]
        p,Ps,mu=self.base.p(x);L=self.L
        K0,dK0=original.target(self.base,x)
        p1=L*Ps;p2=-L**2*mu;p3=-L**2*(p1*K0+p*dK0)
        b=p*p;b1=2*p*p1;b2=2*(p1*p1+p*p2);b3=2*(3*p1*p2+p*p3)
        G=p1/p;dG=p2/p-G**2
        Q1=b1*q+b*dq;Q2=b2*q+2*b1*dq+b*ddq
        Q3=b3*q+3*b2*dq+3*b1*ddq+b*dddq
        A=Q2-G*Q1;dA=Q3-dG*Q1-G*Q2;den=2*L**2*b
        K=-(j*A+.5*dj*Q1)/den
        return K,-(dj*A+j*dA+.5*(ddj*Q1+dj*Q2))/den-2*G*K


class World(direct.Joint):
    def __init__(self,*args,clock,**kwargs):
        super().__init__(*args,**kwargs)
        self.selected=clock

    def material(self,x,u,y,columns=False):
        ret=self.actual_material(x,u,y,columns)
        Z,jac,q,a=ret[:4]
        P,lam,dP,dlam=self.selected.first(q[0])
        # The inherited metric evaluator divides the physical row by L and the angular row by the old P(x).
        # Restore the actual new normalization at q. Physical curvature always uses physical(), at fixed world points.
        scales=(self.L/lam,self.reference.p(x)[0]/P)
        if columns:
            C,bx=ret[4:]
            column=slice(self.ns,self.ns+self.nx)
            for i,dr in enumerate((dlam,dP)):
                C[i,:,:,column]-=dr[:,None,None]*Z[i+1,:,:,None]*bx[:,None,:]
                C[i]*=scales[i][:,None,None]
        for i in range(2):Z[i+1]*=scales[i][:,None]
        return (Z,jac,C) if columns else (Z,jac)


class Bands:
    def __init__(self,metric,depth=2):
        piece=proof.Piece(metric)
        nodes=sorted(set(piece.knots)|{Fraction(i,128) for i in range(129)})
        edges=[a+(b-a)*i/(2**depth) for a,b in zip(nodes,nodes[1:]) for i in range(2**depth)]+[nodes[-1]]
        self.x=np.asarray([float(x) for x in edges])
        # The physical clock and all probes use binary64 labels, so the boxes use their identical exact dyadics.
        edges=[Fraction(float(x)) for x in self.x]
        pmin=[];pmax=[];lmin=[];lmax=[]
        for l,r in zip(edges,edges[1:]):
            p,_,_=piece.evaluate(l,r);j,*_=piece.jet(0,l,r);q,*_=piece.jet(1,l,r)
            lam=piece.L/(j*q).sqrt()
            if not (p>0 and lam>0):raise ValueError('A registered distance band crosses a pole')
            pmin.append(np.nextafter(float(p.lower()),-np.inf))
            pmax.append(np.nextafter(float(p.upper()),np.inf))
            lmin.append(np.nextafter(float(lam.lower()),-np.inf))
            lmax.append(np.nextafter(float(lam.upper()),np.inf))
        self.lmin=np.array(lmin);self.lmax=np.array(lmax)
        self.Slo=np.r_[0.,np.cumsum(self.lmin*np.diff(self.x))]
        self.Shi=np.r_[0.,np.cumsum(self.lmax*np.diff(self.x))]
        n=len(lmin);self.floor=np.zeros((n,n));self.roof=np.zeros((n,n))
        for i in range(n):
            self.floor[i,i:]=np.minimum.accumulate(pmin[i:])
            self.roof[i,i:]=np.maximum.accumulate(pmax[i:])
        # Covers summation in the two cumulative physical lengths. Quantitative strict witnesses need outward post-reading.
        self.cushion=32*np.finfo(float).eps*n*(1+self.Shi[-1])

    def interval(self,x,y):
        n=len(self.lmin)
        return (np.clip(np.searchsorted(self.x,x,'left')-1,0,n-1),
                np.clip(np.searchsorted(self.x,y,'right')-1,0,n-1))

    def arc(self,x,hi=False):
        j=np.clip(np.searchsorted(self.x,x,'right')-1,0,len(self.lmin)-1)
        s,v=(self.Shi,self.lmax) if hi else (self.Slo,self.lmin)
        return s[j]+(x-self.x[j])*v[j],v[j]


class ThroughPairs(original.guarded.exchange.Pairs):
    def __init__(self,existing,bands):
        self.__dict__.update(existing.__dict__)
        self.tables=bands

    def evaluate(self,y,cache):
        D=self.tables;w=self.grid.world
        q,a=w.labels(self.grid.s,self.grid.ph,y);i,j=self.i,self.j
        q0,q1=q[0,i],q[0,j];da=(a[0,j]-a[0,i]+np.pi)%(2*np.pi)-np.pi
        lo=np.minimum(q0,q1);hi=np.maximum(q0,q1)
        x=cache[0][0];chord=np.linalg.norm(x[j]-x[i],axis=1)
        l0,d0=D.arc(q0);l1,d1=D.arc(q1);h0,e0=D.arc(q0,True);h1,e1=D.arc(q1,True)
        upper_diff=h1-h0;lower_diff=l1-l0;zz=np.zeros_like(da)
        ia,ib=D.interval(lo-.012,hi+.012);roof=D.roof[ia,ib];upper=np.hypot(upper_diff,roof*da)
        dhi=np.column_stack((-e0*upper_diff,-roof**2*da,e1*upper_diff,roof**2*da))/np.maximum(upper[:,None],1e-13)
        sign=np.sign(lower_diff);best=abs(lower_diff);dlo=np.column_stack((-d0*sign,zz,d1*sign,zz))
        for width in self.settings['widths']:
            ka,kb=D.interval(np.maximum(0.,lo-width),np.minimum(1.,hi+width));p=D.floor[ka,kb]
            # Freeze these cell endpoints for this support. Each branch is valid at nearby labels within its cells.
            within=np.hypot(lower_diff,p*da)
            early=l0+l1-2*D.Slo[ka];late=2*D.Slo[kb+1]-l0-l1
            vals=np.column_stack((within,early,late));pick=np.argmin(vals,axis=1);v=vals[np.arange(len(vals)),pick]
            win=v>best;mid=win&(pick==0)
            dlo[mid]=np.column_stack((-d0*lower_diff,-p**2*da,d1*lower_diff,p**2*da))[mid]/within[mid,None]
            for arm,sg in ((1,1),(2,-1)):
                use=win&(pick==arm);dlo[use]=np.column_stack((sg*d0,zz,sg*d1,zz))[use]
            best[win]=v[win]
        r=self.settings['radius'];eps=self.settings['epsilon'];sl=np.sqrt(1-eps);su=np.sqrt(1+eps)
        t=np.clip((best-D.cushion)*sl/(2*r),0.,np.pi/2)
        dlo*=np.where(best>D.cushion,np.cos(t)*sl,0.)[:,None];dhi*=su
        return [(2*r*np.sin(t)-chord,dlo,-1.),(chord-(upper+D.cushion)*su,-dhi,1.)]


class Grid(original.guarded.Grid):
    def __init__(self,*args,gauss_weight,bands,**kw):
        super().__init__(*args,**kw)
        self.registered_pairs=ThroughPairs(self.registered_pairs,bands)
        self.gauss_weight=gauss_weight;self.metric=self.world.selected
        x=np.unique(np.r_[np.linspace(0,1,8193),self.metric.rk])
        bad=np.flatnonzero(self.metric.fields(x)[5]<=0)
        self.positive_after=x[min(bad[-1]+2,len(x)-1)] if len(bad) else 0.

    def read(self,y):
        report,cache=super().read(y)
        q=self.world.labels(self.s,self.ph,y)[0][0];K=self.metric.fields(q)[5]
        k=cache[3];err=k.prod(axis=1)-K;i=np.argmax(abs(err));polar=(q>self.positive_after)&(K>0)
        Z=cache[7];norm=np.linalg.norm(Z[1],axis=-1)*np.linalg.norm(Z[2],axis=-1)
        shear=np.sum(Z[1]*Z[2],axis=-1)/np.maximum(norm,1e-15)
        report.update(gauss_difference=float(abs(err[i])),gauss_rms=float(np.sqrt(np.mean(err**2))),
                      gauss_site=[float(v[i]) for v in (self.s,self.ph,q,k[:,0],k[:,1],K)],
                      polar_wrong_sign=max(0.,float(-k[polar,0].min())) if np.any(polar) else 0.,
                      maximal_diagonal_error_floor=float(max(abs(shear))))
        return report,cache

    def rows(self,y,cache):
        rows=super().rows(y,cache)
        W,N,area,kap,rays=cache[:5];w=self.world
        q=w.labels(self.s,self.ph,y)[0][0];K,grad=self.metric.gauss(q)
        err=kap.prod(axis=1)-K;polar=(q>self.positive_after)&(K>0)
        pick=direct.forms.sites
        ids=np.unique(np.r_[pick(err,self.s,self.ph),pick(-err,self.s,self.ph),pick(np.where(polar,-kap[:,0],-1e30),self.s,self.ph)])
        s,u=self.s[ids],self.ph[ids];Z,V=w.physical(s,u,y,True)
        ns=N[ids];A=area[ids];dN=direct.forms.normal_columns(Z,V,ns,A)
        second=-np.einsum('ni,hni->hn',ns,Z[3:6])
        ds=-np.einsum('niv,hni->hnv',dN,Z[3:6])-np.einsum('ni,hniv->hnv',ns,V[3:6])
        # The unnormalized normal is Xu cross Xx, so d(det I)/det I=2 N.d(Xu cross Xx)/area.
        darea=np.einsum('ni,nvi->nv',ns,np.cross(V[2].transpose(0,2,1),Z[1,:,None,:])+np.cross(Z[2,:,None,:],V[1].transpose(0,2,1)))
        a,b,c=second;da,db,dc=ds
        dK=(c[:,None]*da+a[:,None]*dc-2*b[:,None]*db)/A[:,None]**2-2*kap[ids].prod(axis=1)[:,None]*darea/A[:,None]
        bx=w.fields(w.Bx,s,u,all_six=False)[0]
        row=np.hstack((dK,-grad[ids,None]*bx,np.zeros((len(ids),w.nu))))
        weight=self.r**2*self.gauss_weight
        for sg in (-1,1):rows.append((sg*weight*err[ids],sg*weight*row,1))
        ok=polar[ids]
        if np.any(ok):
            c0,c1=rays[ids[ok],:,0].T;V0=c0[:,None]*Z[1,ok]+c1[:,None]*Z[2,ok]
            dV=c0[:,None,None]*V[1,ok]+c1[:,None,None]*V[2,ok]
            dII=c0[:,None]**2*da[ok]+2*(c0*c1)[:,None]*db[ok]+c1[:,None]**2*dc[ok]
            dk=dII-2*kap[ids[ok],0,None]*np.einsum('ni,niv->nv',V0,dV)
            rows.append((-self.r*kap[ids[ok],0],-self.r*np.pad(dk,((0,0),(0,w.nx+w.nu))),1))
        # A diagonal radial metric cannot remove this correlation of the two actual material tangents.
        Z=cache[7];a,b=Z[1:3];aa=np.sum(a*a,axis=1);bb=np.sum(b*b,axis=1)
        shear=np.sum(a*b,axis=1)/np.sqrt(aa*bb)
        ids=np.unique(np.r_[pick(shear,self.x,self.u),pick(-shear,self.x,self.u)])
        W,_,C=w.material(self.x[ids],self.u[ids],y,True)
        c0,c1=C
        dxy=np.einsum('ni,niv->nv',a[ids],c1)+np.einsum('ni,niv->nv',b[ids],c0)
        logs=np.einsum('ni,niv->nv',a[ids],c0)/aa[ids,None]+np.einsum('ni,niv->nv',b[ids],c1)/bb[ids,None]
        d=dxy/np.sqrt(aa[ids]*bb[ids])[:,None]-shear[ids,None]*logs
        for sg in (-1,1):rows.append((sg*shear[ids],sg*d,0))
        return rows
