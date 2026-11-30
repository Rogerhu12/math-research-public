"""A complete axial radial graph, with the actual fixed upper C cap and a movable lower pole."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.linalg import lstsq
from scipy.interpolate import BSpline
from scipy.optimize import minimize,LinearConstraint
from r940c_quadratic_darboux_residual_and_consistent_spherical_direction_two_jets import dotjets,times,power
from r940c_complete_free_disk_Dirichlet_angles_and_their_physical_radius_response import to_world
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def unary(a,f,first,second):
    y=a*first[:,None];y[:,0]=f;y[:,3]+=second*a[:,1]**2
    y[:,4]+=second*a[:,1]*a[:,2];y[:,5]+=second*a[:,2]**2
    return y


def const(x,k):
    y=np.zeros((len(x),6));y[:,0]=k;return y


def prod(a,b):
    return times(a,b[:,:,None])[:,:,0]


def update(a,i):
    b=a.copy();b[:,0]+=i;return b


def window(x,a,b):
    z=np.clip((x[:,0]-a)/(b-a),0,1);v=z*(1-z)
    return unary(x,z**3*(10+z*(-15+6*z)),30*v*v/(b-a),60*v*(1-2*z)/(b-a)**2)


def smoothstep(z):
    return z**3*(10+z*(-15+6*z))


class PlaneStep:
    """A finite composition uses distinct material-point centers, including at the pole."""
    def __init__(self,center,radius,delta,limit):
        self.center=np.asarray(center);self.radius=np.asarray(radius);self.delta=np.asarray(delta)
        if not np.all(np.isfinite([limit])) or limit<=0:raise ValueError('invalid outer circle')
        if np.any(np.linalg.norm(self.center,axis=1)+self.radius>=limit) or np.any(self.radius<=0):
            raise ValueError('plane field touches the hard collar')
        touch=np.linalg.norm(self.center[:,None]-self.center[None,:],axis=-1)<=self.radius[:,None]+self.radius[None,:]+1e-12
        # 8 sqrt(u)(1-u)^3 <= 8/sqrt(7)*(6/7)^3 < 2 for 0<=u<=1.
        self.lip=float(np.max(touch@(2*np.linalg.norm(self.delta,axis=1)/self.radius)))
        if not np.isfinite(self.lip) or self.lip>=.95:raise ValueError('plane field is outside its certified inverse neighborhood')
    def value(self,x):
        y=x.copy()
        for a,r,d in zip(self.center,self.radius,self.delta,strict=True):
            z=np.maximum(0.,1-np.sum((x-a)**2,axis=1)/r**2)
            y+=z[:,None]**4*d
        return y
    def six(self,X):
        Y=X.copy()
        for a,r,d in zip(self.center,self.radius,self.delta,strict=True):
            V=X.copy();V[:,0]-=a
            z=update(-dotjets(V,V)/r**2,1.);mask=z[:,0]>0
            if np.any(mask):Y[mask]+=power(z[mask],4)[:,:,None]*d
        return Y


class RadialClock:
    """Positive C2 radial registration; the zero first and last three controls retain both open ends."""
    def __init__(self,cuts,co):
        self.cuts=np.asarray(cuts);self.co=np.asarray(co)
        if np.any(self.co[:3]) or np.any(self.co[-3:]):raise ValueError('the axial clock lacks its full hard two-jet')
        knots=np.r_[[cuts[0]]*3,cuts,[cuts[-1]]*3]
        self.fun=BSpline(knots,co,3,extrapolate=False)
        self.lower=float(1+min(0.,float(self.fun.derivative().c.min())))
        if self.lower<=.025 or not np.isfinite(self.lower):raise ValueError('unsigned radial integral on the sphere')
    def apply(self,x):
        s=x[:,0];l,r=self.cuts[[0,-1]];a=(s>l)&(s<r);z=x.copy()
        if np.any(a):
            v=s[a];z[a]+=unary(x[a],self.fun(v),self.fun(v,1),self.fun(v,2))
        return z
    @classmethod
    def fit(cls,r,desired):
        cuts=np.linspace(.005,.991,24);kn=np.r_[[cuts[0]]*3,cuts,[cuts[-1]]*3]
        n=len(kn)-4;basis=BSpline(kn,np.eye(n)[:,3:-3],3,extrapolate=False)
        cover=(r>cuts[0])&(r<cuts[-1])
        X=basis(r[cover]);y=desired[cover]-r[cover]
        G=X.T@X+1.5*np.eye(X.shape[1]);rhs=X.T@y;D=basis.derivative().c
        z=np.linalg.solve(G,rhs);z*=min(1.,.90/max(1.e-12,float(np.max(-(D@z)))))
        ret=minimize(lambda q:.5*q@G@q-rhs@q,z,jac=lambda q:G@q-rhs,
            constraints=[LinearConstraint(D,-.94,np.inf)],method='SLSQP',options={'maxiter':100,'ftol':1e-10})
        co=ret.x if ret.success and np.min(D@ret.x)>-.97 else z
        return cls(cuts,np.r_[np.zeros(3),co,np.zeros(3)])


class Axial:
    def __init__(self,world,mer,l,steps=(),cshape=.68,outer=.93,clock=None,radial_mix=0.):
        if l<.10 or not .1<cshape<outer<1 or not 0<=radial_mix<=1:raise ValueError('invalid axial clock or center')
        self.world=world;self.mer=mer;self.l=float(l);self.center=np.array([0.,0.,1.24-l])
        self.radius=(np.hypot(1.13,l)+l)/1.13
        self.steps=tuple(steps);self.start=cshape;self.end=outer;self.clock=clock;self.radial_mix=radial_mix
    def basic(self,x,p):
        rho=update(-self.mer.total*x,1.13+self.mer.total)
        R2=update(prod(rho,rho),self.l**2);RH=power(R2,.5)
        h=prod(update(RH,self.l),power(rho,-1.))
        # min h(x)=h(0). Below the transition the planar disk coordinates are linear in Cartesian material radius.
        u=1.13+self.mer.total;alpha=.90*(np.hypot(u,self.l)+self.l)/u
        ramp=window(x,self.start,self.end)
        r=alpha*x+prod(ramp,h-alpha*x)
        if self.clock is not None:r=self.radius*self.clock.apply(r/self.radius)
        z=p[:,0]
        C=unary(p,np.cos(z),-np.sin(z),-np.cos(z));S=unary(p,np.sin(z),np.cos(z),-np.sin(z))
        return times(r,np.stack((C,S),axis=2)),RH
    def six(self,k,t,p):
        donor=self.world.six(k,t,p);out=donor.copy()
        active=t>1.13 if k=='upper-flat' else np.ones(len(t),dtype=bool)
        if not np.any(active):return out
        q,dq,dd=self.mer.chart(k,t[active]);x=const(q,q);x[:,1]=dq;x[:,3]=dd
        angle=const(q,p[active]);angle[:,2]=1.
        W,RH=self.basic(x,angle)
        for s in self.steps:W=s.six(W)
        # At the physical rim both fields are exactly the analytic flat reference on a neighborhood.
        blend=window(x,.97,.992)
        a=donor[active].copy();a[:,0]-=self.center
        R=power(update(dotjets(a,a),1.e-8),.5)
        if self.radial_mix:
            from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import reference
            ref=reference(k,t[active],p[active],True);ref[:,0]-=self.center
            rr=power(update(dotjets(ref,ref),1.e-8),.5)
            R=(1-self.radial_mix)*R+self.radial_mix*rr
        R+=prod(blend,RH-R)
        out[active]=to_world(R,W,self.center,np.eye(3))
        return out


def points(w,mer,x,p,l):
    Y,_=mer.read(w,x,p);c=np.array([0.,0.,1.24-l]);a=Y[:,0]-c
    mag=np.sqrt(np.sum(a*a,axis=1)+1e-12);den=mag-a[:,2]
    W=a[:,:2]/np.maximum(den,1e-9)[:,None];r0=(np.hypot(1.13,l)+l)/1.13
    norm=np.linalg.norm(W,axis=1)
    return W*np.minimum(1.,.995*r0/np.maximum(norm,1e-14))[:,None],norm


@measured('C_axial_material_complete_disk_angular_carrier_and_globally_invertible_plane_fits')
def fit(world,mer,l,harmonic=None,depth=6):
    # All trial maps fix an open set about the true hard rim. Axis-centered coordinates
    # do not pin the material south pole: include a movable patch at its angular image.
    ny=46;nt=67;xx=np.r_[0.,np.repeat(np.linspace(.025,.965,ny),nt)]
    pp=np.r_[0.,np.tile(2*np.pi*np.arange(nt)/nt,ny)]
    desired,rr=points(world,mer,xx,pp,l);base=Axial(world,mer,l)
    q=const(xx,xx);phi=const(pp,pp)
    Y=base.basic(q,phi)[0][:,0]
    R=base.radius
    if harmonic is not None:
        alt=np.asarray(harmonic(xx,pp))
        if alt.shape!=desired.shape:raise ValueError('harmonic samples are not on the same axial disk and center')
        desired=alt.copy()
    clock=RadialClock.fit(np.linalg.norm(Y,axis=1)/R,np.linalg.norm(desired,axis=1)/R)
    base=Axial(world,mer,l,clock=clock);Y=base.basic(q,phi)[0][:,0]
    def score(a):
        d=np.linalg.norm(a-desired,axis=1)/R
        return float(np.mean(d*d)),float(np.max(d))
    initial=score(Y);runs=[dict(initial=initial,points=len(xx),source_outside=int(np.sum(rr>=R)),positive_radial_clock=clock.lower)]
    ans=[];states=[(base,dict(center_depth=l,stages=0,objective=initial))]
    for j in range(depth):
        before=score(Y);residual=(desired-Y);order=np.argsort(np.linalg.norm(residual,axis=1))[::-1]
        centers=[];width=[]
        for idx in np.r_[0,order]:
            a=Y[idx];h=R-np.linalg.norm(a)
            r=min((.48 if j<3 else .28)*R,.86*h)
            if r<.045*R or any(np.linalg.norm(a-c)<.56*min(r,rad) for c,rad in zip(centers,width)):continue
            centers.append(a.copy());width.append(r)
            if len(centers)>=32:break
        if not centers:break
        centers=np.asarray(centers);width=np.asarray(width)
        dz=(Y[:,None]-centers[None,:])/width[None,:,None]
        A=np.maximum(0.,1-np.sum(dz**2,axis=2))**4
        weights=np.sqrt(.12+np.linalg.norm(residual,axis=1)/max(.01*R,np.max(np.linalg.norm(residual,axis=1))))
        # The least-squares problem is for both physical plane coordinates on one common material rule.
        D=lstsq(np.vstack((weights[:,None]*A,.1*np.eye(len(width)))),
                np.vstack((weights[:,None]*residual,np.zeros((len(width),2)))),lapack_driver='gelsy')[0]
        touch=np.linalg.norm(centers[:,None]-centers[None,:],axis=-1)<=width[:,None]+width[None,:]+1e-12
        lip=max(float(np.max(touch@(2*np.linalg.norm(D,axis=1)/width))),1e-15)
        gain=min(1.,.84/lip);best=None
        for fraction in (1.,.55,.25):
            step=PlaneStep(centers,width,gain*fraction*D,R);z=step.value(Y);after=score(z)
            if after[0]<before[0]-1e-9 and (best is None or after[0]<best[0][0]):
                best=(after,step,z)
        if best is None:break
        after,step,Y=best;ans.append(step);runs.append(dict(trial=j,scale=gain,objective=after,lip=step.lip))
        if j in (1,3,depth-1):states.append((Axial(world,mer,l,ans.copy(),clock=clock),dict(center_depth=l,stages=j+1,objective=after)))
    return states,runs


def interpolate_disk(problem,solution,axes):
    # Bring the actual Dirichlet displacement back from its own orthonormal world basis
    # to standard axial world x/y coordinates. Both stereographic charts have the same pole.
    W=solution@axes[:2,:2]
    z=problem.node_x[:,None]*np.column_stack((np.cos(problem.node_p),np.sin(problem.node_p)))
    tri=z[problem.tri];ab=tri[:,1:]-tri[:,:1]
    inverse=np.linalg.inv(ab.swapaxes(1,2));tree=cKDTree(tri.mean(axis=1))
    def value(x,p):
        target=x[:,None]*np.column_stack((np.cos(p),np.sin(p)));ids=tree.query(target,k=18)[1]
        out=np.empty((len(x),2))
        for j,(q,candidates) in enumerate(zip(target,ids,strict=True)):
            d=np.einsum('nij,nj->ni',inverse[candidates],q-tri[candidates,0])
            w=np.column_stack((1-d.sum(axis=1),d));score=w.min(axis=1);best=int(np.argmax(score))
            if score[best]<-5.e-9:
                d=np.einsum('nij,nj->ni',inverse,q-tri[:,0]);w=np.column_stack((1-d.sum(axis=1),d))
                score=w.min(axis=1);best=int(np.argmax(score))
                if score[best]<-5.e-9:raise ValueError('a requested angular fit point leaves the true finite disk polygon')
                it=best
            else:it=candidates[best]
            out[j]=w[best]@W[problem.tri[it]]
        return out
    return value


def params(a):
    return (a.l,a.radial_mix,a.clock.cuts,a.clock.co,[(r.center,r.radius,r.delta) for r in a.steps])


@measured('C_embedded_axial_whole_disk_candidates_and_their_actual_harmonic_coordinate_fits')
def complete_options(w,mer,oldcenter):
    from r940c_complete_free_disk_Dirichlet_angles_and_their_physical_radius_response import DiskModes,Problem
    out=[];reports=[]
    depths=list(dict.fromkeys([float(np.clip(1.24-oldcenter[2],.75,6.)),1.6,3.7]))
    for j,l in enumerate(depths):
        states,info=fit(w,mer,l);records=dict(center_depth=l,direct=info);reports.append(records)
        select=[states[-1]] if len(states)<3 else [states[1],states[-1]]
        for z,meta in select:
            for mix in (0.,.35):
                shape=Axial(w,mer,l,z.steps,clock=z.clock,radial_mix=mix)
                out.append((shape,dict(kind='axial embedded disk',radial_mix=mix,**meta),('axis-graph',params(shape))))
        start=select[-1][0]
        if j>1:continue
        for mix in (0.,.55,1.):
            source=Axial(w,mer,l,start.steps,clock=start.clock,radial_mix=mix)
            try:
                modes=DiskModes(1,1);pb=Problem(source,mer,source.center,modes,20,57)
                fields,rec=pb.solve(np.zeros(modes.n));records.setdefault('harmonic',[]).append(dict(radial_mix=mix,**rec))
                if fields is None:continue
                result,progress=fit(w,mer,l,interpolate_disk(pb,fields[0],pb.E))
                zz,meta=result[-1];shape=Axial(w,mer,l,zz.steps,clock=zz.clock,radial_mix=mix)
                records['harmonic'][-1]['axial_clock_fit']=progress
                out.append((shape,dict(kind='axial embedded disk',harmonic=True,radial_mix=mix,**meta),('axis-graph',params(shape))))
                break
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                records.setdefault('unresolved_harmonic',[]).append(dict(radial_mix=mix,error=str(e)))
    return out,reports
