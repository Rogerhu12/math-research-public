"""Repair actual sampled characteristic jets, then shoot position and frame on disjoint noncharacteristic intervals."""
from functools import lru_cache
from math import comb
import numpy as np
from scipy.linalg import qr
from scipy.optimize import brentq,least_squares,minimize_scalar
from scipy.spatial.transform import Rotation
from r938_registered_darboux_shooting_and_true_enneper_frames import L,EPS,hard_pose,gram_radius,hat
from r938_same_control_ray_across_resolved_metric_collars import operands,structural_cuts,law
from r938_true_positive_ray_and_two_complete_period_codazzi_prefixes import physical_source

B=1/.12
E=.0013


def original(s):
    s=np.atleast_1d(s);k,o,_,p,b=operands(physical_source()[0],s)
    return np.column_stack((k,o,p+b-k))


def bump(x):
    return np.maximum(0.,1.-x*x)**5


def derivative(fun,x,h):
    x=np.atleast_1d(x);h=np.broadcast_to(h,x.shape)
    y=fun((x[:,None]+h[:,None]*np.array([-2.,-1.,1.,2.])).ravel())
    rest=y.shape[1:];y=y.reshape((len(x),4)+rest)
    return np.einsum('i,ni...->n...',np.array([1.,-8.,8.,-1.]),y)/(12*h.reshape((-1,)+(1,)*len(rest)))


def spectral(rows):
    k,o,a=rows.T
    return abs((a+k)/2)+np.hypot((a-k)/2,o)


def pose(edges,samples):
    p0,F=hard_pose(0.,False);px=p0.copy();K=samples.reshape(-1,2,3)
    weights=.5+np.sqrt(3)/3
    h=np.diff(edges)/2
    averaged=np.stack((weights*K[:,0]+(1-weights)*K[:,1],(1-weights)*K[:,0]+weights*K[:,1]),axis=1)
    v=averaged.reshape(-1,3);step=np.repeat(h,2)
    rot=np.column_stack((v[:,1],-v[:,0],np.zeros(len(v))))*step[:,None]
    mats=Rotation.from_rotvec(rot).as_matrix()
    S=hat(rot);x=(rot*rot).sum(axis=1);angle=np.sqrt(x)
    a=np.empty(len(x));b=np.empty_like(a);n=x<1.e-4
    a[n]=.5-x[n]/24+x[n]**2/720-x[n]**3/40320
    b[n]=1/6-x[n]/120+x[n]**2/5040-x[n]**3/362880
    a[~n]=2*(np.sin(angle[~n]/2)/angle[~n])**2
    b[~n]=(angle[~n]-np.sin(angle[~n]))/(x[~n]*angle[~n])
    inc=step[:,None]*(np.eye(3)[0]+a[:,None]*S[:,:,0]+b[:,None]*(S@S)[:,:,0])
    for i,(lo,hi) in enumerate(zip(edges[:-1],edges[1:],strict=True)):
        if hi<=EPS or lo>=L-EPS:
            start,A=hard_pose(lo,lo>=L-EPS);end,C=hard_pose(hi,lo>=L-EPS)
            px+=F@(A.T@(end-start));F=F@(A.T@C)
        else:
            for j in (2*i,2*i+1):
                px+=F@inc[j];F=F@mats[j]
    target,A=hard_pose(L,True);return np.r_[px-target,Rotation.from_matrix(A.T@F).as_rotvec()]


class Repair:
    def __init__(self):
        self.cuts=structural_cuts();guard=physical_source()[1]
        probe=np.unique(np.r_[guard,np.linspace(0,L,801),
                  np.linspace(EPS,2*EPS,85),np.linspace(L-2*EPS,L-EPS,85)])
        f=original(probe)[:,0];roots=[];grazing=[]
        for i in range(len(probe)-1):
            if f[i]==0:roots.append(float(probe[i]))
            if f[i]*f[i+1]<0:
                roots.append(brentq(lambda x:original([x])[0,0],probe[i],probe[i+1],xtol=5.e-16))
        for i in range(1,len(probe)-1):
            if f[i-1]*f[i+1]<=0 or abs(f[i])>=min(abs(f[i-1]),abs(f[i+1])):continue
            opt=minimize_scalar(lambda x:abs(original([x])[0,0]),bounds=(probe[i-1],probe[i+1]),
                                method='bounded',options=dict(xatol=4.e-16))
            if opt.fun<1.e-6:grazing.append([float(opt.x),float(opt.fun)])
        self.nodes=[];self.unresolved=[];self.repair_edge=[]
        for x in sorted(set(roots)):
            if not EPS<x<L-EPS:continue
            distances=[abs(x-t) for t in np.r_[self.cuts,roots] if abs(x-t)>8*np.spacing(x)]
            width=min(.004,.24*min(distances))
            if width<1.e-13 or min(abs(self.cuts-x))<16*np.spacing(x):
                self.unresolved.append([x,'structural splice or unresolved width']);continue
            k,o,a=original([x])[0];delta=min(2.e-6,width/12)
            derivatives=[derivative(original,[x],delta/m)[0] for m in (1,3,9)]
            rates=[a*z[1]-2*o*z[2] for z in derivatives];M=rates[-1]
            Kdot=derivative(lambda y:law(y)[:,None],[x],delta/9)[0,0]
            if abs(derivatives[-1][0])<1.e-8:
                self.unresolved.append([x,'non-simple detected radial zero']);continue
            # Choose h(x) only for a resolved zero of both k and K. The exact criterion
            # in the accompanying proof has no numerical equality tolerance.
            tag='negative K, preserve full matrix at the located root'
            value=0.;slope=0.
            if abs(o)>1.e-6:slope=M/(4*o*o)
            elif abs(Kdot)>1.e-7 and abs(float(law(x)[0]))<1.e-10:
                tag='candidate common k/K zero';value=-M/Kdot
            else:
                self.unresolved.append([x,'inconclusive K and mixed entry at located zero']);continue
            ok=False
            for _ in range(44):
                if width<=max(40*np.spacing(x),1.e-15):break
                xx=x+width*np.linspace(-1,1,41);R=original(xx)
                hv=(value+slope*(xx-x))*bump((xx-x)/width)
                changed=R.copy();changed[:,1]+=R[:,0]*hv;changed[:,2]+=2*R[:,1]*hv+R[:,0]*hv**2
                if np.max(spectral(changed))<B*np.exp(-2.5*E):
                    ok=True;break
                width/=2
            if not ok:
                self.unresolved.append([x,'no representable local width within sampled principal allowance']);continue
            self.nodes.append(dict(s=x,width=width,h=value,h_s=slope,M_before=M,K_s=Kdot,
                       derivative_checks=[z.tolist() for z in derivatives],required=rates,case=tag))
            self.repair_edge.extend(x+width*np.linspace(-1,1,13))
        self.intervals=[];self.grazing=grazing
        nodes=np.linspace(.022,L-.022,49);allzeros=np.r_[roots,self.cuts]
        for x in nodes:
            width=min(.032,.37*float(np.min(abs(allzeros-x))))
            if width>.002 and np.min(abs(self.sheared(x+width*np.linspace(-1,1,15))[:,0]))>.035:
                self.intervals.append((float(x),float(width)))
        self.coef=np.zeros(2*len(self.intervals));self.shooting={}
        def grid(n):
            extra=[x+w*t for x,w in self.intervals for t in (-1.,-.5,0.,.5,1.)]
            z=np.unique(np.r_[guard,extra,self.repair_edge,np.linspace(0,L,n+1),
                           np.linspace(EPS,2*EPS,38),np.linspace(L-2*EPS,L-EPS,38)])
            return z[np.r_[True,np.diff(z)>8*np.finfo(float).eps]]
        self.guide=grid(90)
        e=grid(144);ee=grid(353)
        def runner(edges):
            x=((edges[:-1,None]+edges[1:,None])/2+np.diff(edges)[:,None]*np.array([-1,1])*np.sqrt(3)/6).ravel()
            a=self.sheared(x);v=self.columns(x);K=law(x);changed=np.any(v!=0,axis=1)
            def run(q):
                H=a.copy();dk,do=(v@z for z in q.reshape(2,-1));H[:,0]+=dk;H[:,1]+=do
                if np.any(abs(H[changed,0])<1.e-7):return np.full(6,1.e3)
                H[changed,2]=(K[changed]+H[changed,1]**2)/H[changed,0]
                return pose(edges,H)
            return run
        work=runner(e);test=runner(ee);before=test(self.coef)
        if len(self.intervals)>=3:
            hc=2.e-5;eye=np.eye(len(self.coef));J=np.column_stack([(work(hc*z)-work(-hc*z))/(2*hc) for z in eye])
            _,_,piv=qr(J,mode='economic',pivoting=True);pick=piv[:6];s=np.linalg.svd(J[:,pick],compute_uv=False)
            self.shooting=dict(original_six_residual=before.tolist(),observed_singular=s.tolist(),physical_indices=pick.tolist())
            if s[-1]>1.e-10:
                def vec(x):
                    q=np.zeros_like(self.coef);q[pick]=x;return q
                opt=least_squares(lambda x:work(vec(x)),np.zeros(6),bounds=(-.015,.015),
                                  xtol=1.e-12,ftol=1.e-12,gtol=1.e-12,max_nfev=28)
                candidates=[vec(np.zeros(6)),vec(opt.x)]
                refine=least_squares(lambda x:test(vec(x)),opt.x,bounds=(-.015,.015),
                            xtol=2.e-13,ftol=2.e-13,gtol=2.e-13,max_nfev=14)
                candidates.append(vec(refine.x))
                scored=[]
                for q in candidates:
                    self.coef=q
                    marks=np.unique(np.r_[self.guide,(self.guide[:-1]+self.guide[1:])/2])
                    H=self.ray(marks);peak=float(np.max(spectral(H)))
                    scored.append(dict(work=work(q).tolist(),other=test(q).tolist(),principal=peak))
                allowed=[i for i,r in enumerate(scored) if r['principal']<B*np.exp(-2.1*E)]
                best=min(allowed,key=lambda i:np.linalg.norm(scored[i]['other'])) if allowed else 0
                self.coef=candidates[best]
                self.shooting.update(actual_candidates=scored,selected=best,all_sampled_principal_failed=not allowed)
        self.prepare_generator()

    def columns(self,x):
        x=np.atleast_1d(x)
        return np.column_stack([bump((x-a)/w) for a,w in self.intervals]) if self.intervals else np.empty((len(x),0))

    def sheared(self,x):
        x=np.atleast_1d(x);H=original(x)
        h=np.zeros(len(x))
        for z in self.nodes:
            d=x-z['s'];h+=(z['h']+z['h_s']*d)*bump(d/z['width'])
        k,o,a=H.T
        return np.column_stack((k,o+k*h,a+2*o*h+k*h*h))

    def ray(self,x):
        x=np.atleast_1d(x);H=self.sheared(x);v=self.columns(x)
        if not len(self.coef) or not np.any(self.coef):return H
        k,o,a=H.T;dk,do=(v@z for z in self.coef.reshape(2,-1))
        mask=(dk!=0)|(do!=0);k=k+dk;o=o+do
        a=a.copy();a[mask]=(law(x[mask])+o[mask]**2)/k[mask]
        return np.column_stack((k,o,a))

    def prepare_generator(self):
        x=self.guide;H=self.ray(x);k,o,a=H.T
        D,U=gram_radius(x)[:2];dh=np.maximum(24*np.spacing(x),np.minimum(2.e-6,np.r_[np.diff(x)[0],np.minimum(np.diff(x)[:-1],np.diff(x)[1:]),np.diff(x)[-1]]/12))
        # Finite-center derivatives only on the free domain, with explicit traces at hard ends.
        inside=(x>EPS)&(x<L-EPS);ds=np.zeros_like(H);ds[inside]=derivative(self.ray,x[inside],dh[inside])
        c1=D*ds[:,1]+2*(U-1)*o;c2=D*ds[:,2]+(U-1)*(a-k)
        J=a*c1-2*o*c2;den=a*a+4*o*o+k*k
        q=np.divide(J,k,out=np.zeros_like(J),where=abs(k)>1.e-9)
        quotients=[]
        for z in self.nodes:
            i=int(np.argmin(abs(x-z['s'])));left=i-1;right=i+1
            d=k[right]-k[left]
            if d==0:continue
            rr=(J[right]-J[left])/d;q[i]=rr
            quotients.append(dict(s=x[i],k=k[i],J=J[i],quotient=rr,left=q[left],right=q[right],
                                  M_after=(a[i]*ds[i,1]-2*o[i]*ds[i,2])))
        G=np.column_stack(((a*q+k*c1)/(2*den),(-2*o*q+k*c2)/den,(2*o*c1+a*c2)/den))
        G[~inside]=0.
        if not np.isfinite(G).all():raise ValueError('singular angular generator at actual represented nodes')
        mag=np.linalg.norm(G,axis=1);G/=np.maximum(1.,mag/2.e7)[:,None]
        # The angular generator is one C² radial spline in each closed free interval;
        # hard-side value and both radial derivatives are zero on the represented exterior.
        from scipy.interpolate import BPoly,PchipInterpolator
        xx=x[(x>=EPS)&(x<=L-EPS)];v=G[(x>=EPS)&(x<=L-EPS)]
        slopes=PchipInterpolator(xx,v,axis=0).derivative()(xx);slopes[[0,-1]]=0.
        self.generator=BPoly.from_derivatives(xx,[[row,slope,np.zeros(3)] for row,slope in zip(v,slopes,strict=True)])
        self.record=dict(characteristics=self.nodes,unresolved=self.unresolved,suspected_grazing=self.grazing,
             shooting=self.shooting,division=quotients,maximum_ungated_generator=float(mag.max()),
             modified_generator_nodes=int(np.count_nonzero(mag>2.e7)),radial_knots=x.tolist(),
             condition='sampled radial characteristic comparison and finite radial generator; equality on the complete axis is conditional',
             exact_full_metric=False)

    def generator_at(self,s):
        s=np.atleast_1d(s);v=np.zeros((len(s),3));i=(s>EPS)&(s<L-EPS)
        v[i]=self.generator(s[i]);return v


@lru_cache(maxsize=1)
def corrected():
    return Repair()
