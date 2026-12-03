"""Move the material latitudes and their physical curves on the two actually returned spheres."""
import argparse
import json
import time
import traceback
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog

import r938_fit_full_nonrigid_physical_latitudes_to_the_same_fixed_sphere_metric as prev

base,poses,dot=prev.base,prev.poses,prev.dot
orders=prev.orders


class Labels:
    """Two compact C² potentials in the old (s,theta), with both mirrors."""
    def __init__(self,T,opt,family):
        S=family.S
        old=np.pad(S.split(family.z)[2],((3,3),(0,0)))
        ids=np.arange(len(old)-1)
        dc=3*(old[1:]-old[:-1])/((S.right-S.left)*(S.knots[ids+4]-S.knots[ids+1]))[:,None]
        # Original theta=u+q(s,u); each sine coefficient of q is divided by k.
        self.old_qs=float(np.max(np.sum(abs(dc)/S.k,axis=1)))+2e-12
        self.lo=opt['support_left'];self.hi=opt['support_right_fraction']*T
        self.nr=opt['label_radial_modes'];self.nt=opt['label_angular_modes']
        self.n=self.nr*self.nt
        self.knots=np.r_[np.full(3,self.lo),np.linspace(self.lo,self.hi,self.nr+4),np.full(3,self.hi)]
        self.spline=BSpline(self.knots,np.eye(self.nr+6)[:,3:-3],3,extrapolate=False)

    def basis(self,s,u,j,i,h):
        k=2*(np.arange(self.nt)+j)
        rad=self.spline(np.clip(s,self.lo,self.hi),nu=i)*((s>=self.lo)&(s<=self.hi))[...,None]
        ang=k**h*(np.sin if j else np.cos)(u[...,None]*k+h*np.pi/2)
        return (rad[...,None]*ang[...,None,:]).reshape((*s.shape,self.n))

    def functions(self,s,u,z,second=False):
        s,u=np.broadcast_arrays(s,u)
        z=z.reshape(2,self.nr,self.nt)
        inside=((s>=self.lo)&(s<=self.hi))[...,None]
        ind=orders if second else orders[:3]
        rad=[self.spline(np.clip(s,self.lo,self.hi),nu=i)*inside for i in range(3 if second else 2)]
        out=[]
        for j in range(2):
            k=2*(np.arange(self.nt)+j)
            f=np.sin if j else np.cos
            ang=[k**h*f(u[...,None]*k+h*np.pi/2) for h in range(3 if second else 2)]
            rr=[b@z[j] for b in rad]
            out.append(np.stack([dot(rr[i],ang[h]) for i,h in ind]))
        return np.stack(out)

    def global_chart(self,z):
        # Convex hull of complete radial coefficient rows and actual derivative rows.
        bounds=[]
        for j,coef in enumerate(z.reshape(2,self.nr,self.nt)):
            c=np.pad(coef,((3,3),(0,0)))
            ind=np.arange(len(c)-1)
            dc=3*(c[1:]-c[:-1])/(self.knots[ind+4]-self.knots[ind+1])[:,None]
            k=2*(np.arange(self.nt)+j)
            a=np.linspace(0.,np.pi,257)
            def intervals(cc,freq,func):
                vals=cc@func(freq[:,None]*a)
                slack=(np.abs(cc)@freq)*np.pi/512+2e-13
                return [float(np.min(vals.min(1)-slack)),float(np.max(vals.max(1)+slack))]
            bs=intervals(dc,k,np.sin if j else np.cos)
            bu=intervals(c*(k if j else -k),k,np.cos if j else np.sin)
            bounds.append([bs,bu])
        sa,su=bounds[0];bs,bu=bounds[1]
        aa=1+sa[0];bb=1+bu[0]
        low=aa*bb-max(abs(x*y) for x in su for y in bs) if min(aa,bb)>0 else -1.
        ray=aa-max(abs(x) for x in su)*self.old_qs
        return dict(radial_derivative=aa,angular_derivative=bb,det_lower=float(low),component_bounds=bounds,
                    original_qs_abs_bound=self.old_qs,original_ray_radial_derivative_lower=ray,
                    acceptance_lower=min(float(low),ray))


class FrozenMetric:
    """Use the archived reference function, together with its analytic first derivatives."""
    def __init__(self,family):
        self.S=family.S;self.a,self.b=self.S.split(family.z)[-2:]

    def evaluate(self,s):
        S=self.S
        A,G=S.reference(s,self.a,self.b)
        x=np.clip((s-S.left)/(S.right-S.left),0.,1.)
        w=x**3*(10-15*x+6*x*x);dw=30*x*x*(1-x)**2/(S.right-S.left)
        h=1+w*(S.T-s-1);dh=dw*(S.T-s-1)-w
        B=S.basis(s,1)
        dA=A*(np.log(S.pole)*dw+B@self.a)
        dG=G*(np.log(S.pole)*dw+B@self.b)+2*np.exp(np.log(S.pole)*w+S.basis(s,0)@self.b)*h*dh
        return A,G,dA,dG


def transform(labels,metric,ctl,s,u,J):
    F=labels.functions(s,u,ctl,True)
    r=s+F[0,0];angle=u+F[1,0]
    L=np.moveaxis(F[:,1:3],(0,1),(-2,-1))+np.eye(2)
    inv=np.linalg.inv(L)
    V=np.stack((J[1],J[2]),axis=-1)@inv
    H=J[3:]-np.einsum('...ak,ki...->i...a',V,F[:,3:])
    def sec(q,w):
        a,b=inv[...,0,q],inv[...,1,q]
        c,d=inv[...,0,w],inv[...,1,w]
        return (a*c)[...,None]*H[0]+(a*d+b*c)[...,None]*H[1]+(b*d)[...,None]*H[2]
    W=np.stack((J[0],V[...,0],V[...,1],sec(0,0),sec(0,1),sec(1,1)))
    return r,angle,W,np.stack(metric.evaluate(r)[:2])


def chart_state(labels,metric,s,u,W,z):
    F=labels.functions(s,u,z);r=s+F[0,0]
    d=np.moveaxis(F[:,1:3],(0,1),(-2,-1))+np.eye(2)
    A,G,dA,dG=metric.evaluate(r)
    L=np.swapaxes(d,-1,-2)@(np.stack((A,G),axis=-1)[...,None]*d)
    pack=prev.spectral(W,np.stack((A,G)))
    T,U=W[1:3]
    I=np.stack((dot(T,T),dot(T,U),dot(T,U),dot(U,U)),axis=-1).reshape((*s.shape,2,2))
    inv=np.linalg.inv(np.linalg.cholesky(L));ev,v=np.linalg.eigh(inv@I@np.swapaxes(inv,-1,-2))
    pack['ev']=np.swapaxes(inv,-1,-2)@v;pack['metric']=ev-1
    return pack,d,(A,G,dA,dG),I


def metric_label_rows(labels,s,u,idx,kind,pack,d,ref):
    t=s.ravel()[idx];theta=u.ravel()[idx];A,G,dA,dG=[v.ravel()[idx] for v in ref]
    j=int(kind[-1]);w=pack['ev'].reshape(-1,2,2)[idx,:,j]
    lam=1+pack['metric'].reshape(-1,2)[idx,j]
    lp=(d.reshape(-1,2,2)[idx]@w[...,None])[...,0]
    parts=[]
    for h,co in enumerate((A,G)):
        bs=labels.basis(t,theta,h,1,0);bu=labels.basis(t,theta,h,0,1)
        part=(2*co*lp[:,h])[:,None]*(w[:,0,None]*bs+w[:,1,None]*bu)
        if h==0:
            part+=((dA*lp[:,0]**2+dG*lp[:,1]**2)[:,None]*labels.basis(t,theta,0,0,0))
        parts.append((-np.where(lam>=1,1.,-1.)*lam)[:,None]*part)
    return np.column_stack(parts)


def grid_weights(s,u):
    if np.ptp(s,axis=1).max()>3e-11:raise ValueError('Dirichlet quadrature needs true level circles')
    ds=np.gradient(s.mean(axis=1));ds[[0,-1]]*=.5
    step=(np.roll(u,-1,axis=1)-u)%(2*np.pi)
    if np.max(abs(step.sum(axis=1)-2*np.pi))>1e-9:raise ValueError('Angular quadrature is not degree one')
    return ds[:,None]*(step+np.roll(step,1,axis=1))*.5


def ritz(labels,metric,s,u,W,opt):
    # Minimize the physical Dirichlet energies of x(r) and angle separately,
    # x'=sqrt(A/G). The target remains the original fixed metric.
    wt=grid_weights(s,u)
    mask=(s>labels.lo)&(s<labels.hi);t=s[mask];a=u[mask]
    T=W[1][mask];U=W[2][mask];E,F,G=dot(T,T),dot(T,U),dot(U,U)
    vol=np.linalg.norm(np.cross(U,T),axis=-1)
    C=np.stack((G,-F,-F,E),axis=-1).reshape((-1,2,2))*(wt[mask]/vol)[:,None,None]
    z=np.zeros(2*labels.n);reads=[]
    for j in range(2):
        basis=[labels.basis(t,a,j,i,k) for i,k in orders[:3]]
        b,bt,bu=basis;zc=z.reshape(2,-1)[j]
        def state(c):
            dr=np.stack(((1 if j==0 else 0)+bt@c,(1 if j else 0)+bu@c),axis=-1)
            mult=np.ones_like(t);dmu=np.zeros_like(t)
            if j==0:
                ar,gr,ap,gp=metric.evaluate(t+b@c)
                mult=np.sqrt(ar/gr);dmu=.5*mult*(ap/ar-gp/gr)
            return mult[:,None]*dr,mult,dmu,dr
        def value(c):
            p=state(c)[0]
            return float(.5*np.einsum('ni,nij,nj->',p,C,p,optimize=True))
        for it in range(opt['ritz_steps']):
            v,mu,dmu,dr=state(zc)
            B=np.stack((bt,bu),axis=1)*mu[:,None,None]+(dmu[:,None]*dr)[...,None]*b[:,None,:]
            mat=np.einsum('nik,nij,njl->kl',B,C,B,optimize=True)
            rhs=-np.einsum('nik,nij,nj->k',B,C,v,optimize=True)
            reg=1e-10*max(1.,np.max(np.diag(mat)));d=np.linalg.solve(mat+reg*np.eye(len(mat)),rhs)
            before=value(zc);best=before;choice=0.
            for f in opt['fractions']:
                c=z.copy();c[j*labels.n:(j+1)*labels.n]+=f*d
                if labels.global_chart(c)['acceptance_lower']<opt['det_min']:continue
                after=value(c[j*labels.n:(j+1)*labels.n])
                if after<best:best,choice=after,f
            reads.append(dict(component=j,step=it,before=before,after=best,fraction=choice,regularizer=reg))
            zc+=choice*d
            if choice==0:break
    return z,reads

def reference_layout(family,direction,spec,cert,old_space,t,u,W):
    tt=t if t.ndim==2 else t[:,None]
    _,g=family.material(W,tt,u[None,:],float(spec['nineteenth_amount'])*direction)
    P=family.S
    start,end=spec['selected_join']
    s,th,J,ref=prev.cylinder_join((g['s'],g['clock'],g['Y'],g['ref']),P.T,P.pole,cert,start,end)
    return s,th,J+old_space.apply(spec['c'],s,th),ref


class LevelGrid:
    def __init__(self,family,direction,spec,cert,old_space,labels,values,angles):
        self.family,self.direction,self.spec,self.cert,self.old_space=family,direction,spec,cert,old_space
        self.labels,self.r,self.u=labels,np.asarray(values),np.asarray(angles)
        self.last=None;self.cached=None;self.evaluations=0

    def single(self,r,phi,z):
        # Two actual target labels held fixed; used for the true phase Rayleigh check.
        S=self.family.S;h,clock=S.split(self.family.z)[1:3]
        q=np.array([r,phi])
        for _ in range(25):
            F=self.labels.functions(q[:1],q[1:],z)[:,:,0]
            res=q+F[:,0]-[r,phi]
            if np.linalg.norm(res,np.inf)<2e-14:break
            q=q-np.linalg.solve(np.eye(2)+F[:,1:],res)
        s,theta=q;u=theta;t=s
        for _ in range(40):
            Q=S.jet(clock,np.array([s]),np.array([u]),'clock',1)[:,0]
            err=u+Q[0]-theta
            if abs(err)<3e-14:break
            u-=err/(1+Q[2])
        lo,hi=0.,S.T
        for _ in range(55):
            H=S.jet(h,np.array([t]),np.array([u]),'level',1)[:,0]
            err=t+H[0]-s
            if abs(err)<3e-14:break
            if err>0:hi=t
            else:lo=t
            v=t-err/(1+H[1]);t=v if lo<v<hi else .5*(lo+hi)
        orig=np.array([u]);tt=np.array([t])
        W,_=base.prev.original_column(S.mat,S.state,S.waist,tt,u,S.opt)
        return reference_layout(self.family,self.direction,self.spec,self.cert,self.old_space,tt,orig,W[:,:,None,:])

    def evaluate(self,z):
        # Each column holds a genuine original donor angle, so all vector jets are
        # evaluated from their defining functions at the recovered original radius.
        if self.last is not None and np.array_equal(z,self.last):return self.cached
        family=self.family;S=family.S;scalar,clock=S.split(family.z)[1:3]
        u=self.u[None,:];goal=self.r[:,None]
        def inverse(target,fn):
            lo=np.zeros(np.broadcast_shapes(target.shape,u.shape));hi=lo+S.T
            X=np.broadcast_to(target,lo.shape).copy()
            for _ in range(52):
                value,jac=fn(X);error=value-target;use=abs(error)>5e-14
                if not np.any(use):break
                lo=np.where(use&(error<0),X,lo);hi=np.where(use&(error>0),X,hi)
                trial=X-error/np.where(jac>1e-10,jac,1.)
                X=np.where(use,np.where((lo<trial)&(trial<hi),trial,.5*(lo+hi)),X)
            err=float(np.max(abs(fn(X)[0]-target)))
            if err>4e-12:raise ValueError('New original material radius inversion failed')
            return X,err
        def newlevel(s):
            q=S.jet(clock,s,u,'clock',1);theta=u+q[0]
            a=self.labels.functions(s,theta,z)[0]
            return s+a[0],1+a[1]+a[2]*q[1]
        s,e0=inverse(goal,newlevel)
        def oldlevel(t):
            h=S.jet(scalar,t,u,'level',1)
            return t+h[0],1+h[1]
        t,e1=inverse(s,oldlevel)
        Y=np.empty((6,*t.shape,3))
        for j,uj in enumerate(self.u):
            Y[:,:,j,:],_=base.prev.original_column(S.mat,S.state,S.waist,t[:,j],uj,S.opt)
        self.cached=reference_layout(family,self.direction,self.spec,self.cert,self.old_space,t,self.u,Y)
        self.last=z.copy();self.evaluations+=1;self.error=max(e0,e1)
        return self.cached


class Problem:
    def __init__(self,S,labels,space,metric,layouts,grid,rho,opt):
        self.S,self.labels,self.space,self.metric=S,labels,space,metric
        self.layouts,self.grid,self.rho,self.opt=layouts,grid,rho,opt
        self.n=space.size+2*labels.n

    def state(self,A,c,z):
        s,u,X,_=A
        W=X+self.space.apply(c,s,u)
        st=chart_state(self.labels,self.metric,s,u,W,z)
        return W,*st

    def summary(self,c,z):
        rows=[]
        for lay in self.layouts:
            s,u,J,ref=lay;W,pack,_,_,_=self.state(lay,c,z)
            j=prev.extrema(pack,self.rho)
            rows.append(dict(metric=float(abs(pack['metric']).max()),
                curvature=float(abs(pack['curvature']).max()),radius=float(pack['radius'].max()),
                support=float(pack['support'].min()),geometry=float(max(j[k].max() for k in ('k0','k1','radius','support')))))
        return dict(rows=rows,metric=max(x['metric'] for x in rows),geometry=max(x['geometry'] for x in rows),
                    pooled_curvature_budget=.2*max(x['radius'] for x in rows)*max(x['curvature'] for x in rows)-1,
                    pooled_support_margin=min(x['support'] for x in rows)-.2*max(x['radius'] for x in rows))

    def level(self,c,z,grid,rows=False):
        lay=grid.evaluate(z)
        s,u,X,_=lay;W=X+self.space.apply(c,s,u)
        r,ang,Y,ref=transform(self.labels,self.metric,z,s,u,W)
        if np.max(abs(r-grid.r[:,None]))>5e-12:raise ValueError('Incomplete new material latitude')
        theta_steps=(np.roll(ang,-1,axis=1)-ang)%(2*np.pi)
        if abs(theta_steps.sum(axis=1)-2*np.pi).max()>1e-9:raise ValueError('New longitude order on true level')
        M,rel,curv,sup,R=poses.geometry(Y,ref)
        ph=poses.phase_pairs(M,ang);peak=np.unravel_index(np.argmax(rel),rel.shape)
        read=dict(phase=ph,fixed=float(rel.max()),rms=float(np.sqrt(np.mean(rel**2))),
                  maximum_curvature=float(curv.max()),minimum_support=float(sup.min()),maximum_radius=float(R.max()),
                  peak=[float(r[peak]),float(ang[peak])],inverse_error=grid.error,unique_original_recoveries=grid.evaluations)
        if not rows:return read,(r,ang,Y,ref,M)
        n1,n2=s.shape;j,k=np.triu_indices(n2,1)
        F=self.labels.functions(s,u,z)
        J=np.moveaxis(F[:,1:3],(0,1),(-2,-1))+np.eye(2)
        mats=np.stack((M[0],M[1],M[1],M[2]),axis=-1).reshape((*s.shape,2,2))
        hot=[]
        for i in range(n1):
            sep=abs((ang[i,j]-ang[i,k]+np.pi)%(2*np.pi)-np.pi)
            keep=sep<=np.pi/2+1e-13
            a=np.r_[j[keep],k[keep]];b=np.r_[k[keep],j[keep]]
            inv=np.linalg.inv(np.linalg.cholesky(mats[i,a]))
            ev,v=np.linalg.eigh(inv@mats[i,b]@inv.swapaxes(-1,-2))
            h=int(np.argmax(ev[:,1]));lam=ev[h,1]
            e=inv[h].T@v[h,:,1]
            hot.append(((lam-1)/(lam+1),i,int(a[h]),int(b[h]),float(lam),e))
        chosen=sorted(hot,key=lambda x:-x[0])[:self.opt['hot_phase_rings']]
        def direction(indices):
            ii=np.array([o[1] for o in chosen]);jj=np.array([o[indices] for o in chosen])
            e=np.array([o[-1] for o in chosen])
            g=np.linalg.solve(J[ii,jj],e[...,None])[...,0]
            times=s[ii,jj];angles=u[ii,jj];V=Y[:,ii,jj]
            tangent=e[:,0,None]*V[1]+e[:,1,None]*V[2]
            grad=np.zeros((len(ii),6,3))
            grad[:,1]=2*g[:,0,None]*tangent;grad[:,2]=2*g[:,1,None]*tangent
            cols=[self.space.rows(times,angles,grad)]
            # At fixed new labels a tag change samples the changed physical site.
            # Both Hessians of the very same position enter its first variation.
            for l in range(2):
                hess=e[:,0,None]*V[3+l]+e[:,1,None]*V[4+l]
                b0=self.labels.basis(times,angles,l,0,0)
                b1=self.labels.basis(times,angles,l,1,0)
                b2=self.labels.basis(times,angles,l,0,1)
                cols.append(-2*dot(tangent,hess)[:,None]*b0-2*dot(tangent,V[1+l])[:,None]*(
                     g[:,0,None]*b1+g[:,1,None]*b2))
            return np.column_stack(cols)
        lam=np.array([o[4] for o in chosen])
        data=2*(direction(3)-lam[:,None]*direction(2))/(1+lam[:,None])**2
        return read,(np.array([o[0] for o in chosen]),data,
                     [[int(o[1]),int(o[2]),int(o[3]),float(r[o[1],o[2]]),float(ang[o[1],o[2]]),float(ang[o[1],o[3]]),o[-1].tolist()] for o in chosen])

    def cut_rows(self,c,z):
        rows=[];values=[];moving=[]
        for lay in self.layouts:
            s,u,_,ref=lay;W,pack,d,refs,_=self.state(lay,c,z)
            vv=prev.extrema(pack,self.rho)
            for kind,a in vv.items():
                selected=[]
                for t in np.array_split(np.arange(len(s)),self.opt['radial_cuts']):
                    for aa in np.array_split(np.arange(s.shape[1]),self.opt['angular_cuts']):
                        part=a[np.ix_(t,aa)]
                        i,j=np.unravel_index(np.argmax(part),part.shape)
                        selected.append(t[i]*s.shape[1]+aa[j])
                idx=np.unique(selected)
                v,G=prev.row_data(W,ref,self.rho,kind,idx,pack)
                xyz=self.space.rows(s.ravel()[idx],u.ravel()[idx],G)
                lab=metric_label_rows(self.labels,s,u,idx,kind,pack,d,refs) if kind.startswith('m') else np.zeros((len(idx),2*self.labels.n))
                rows.append(np.column_stack((xyz,lab)));values.extend(v)
                moving.extend([float(kind.startswith('m'))]*len(v))
        phase,(v,d,addresses)=self.level(c,z,self.grid,True);w=self.opt['phase_weight']
        rows.append(w*d);values.extend(w*v);moving.extend(np.ones(len(v)))
        return np.vstack(rows),np.array(values),np.array(moving),phase,addresses

def pair_audit(problem,c,z,record,dc,dz,prediction):
    _,_,_,level,left,right,ray=record;e=np.asarray(ray)
    def value(cc,zz):
        d=[]
        for angle in (left,right):
            s,u,W,_=problem.grid.single(level,angle,zz)
            r,th,Y,_=transform(problem.labels,problem.metric,zz,s,u,W+problem.space.apply(cc,s,u))
            if abs(float(r[0,0])-level)>1e-11 or abs(float(th[0,0])-angle)>1e-11:
                raise ValueError('Failed fixed two-label inverse')
            v=e[0]*Y[1,0,0]+e[1]*Y[2,0,0];d.append(v@v)
        return (d[1]-d[0])/(d[1]+d[0])
    log=[]
    for h in (.001,.0005):
        observed=(value(c+h*dc,z+h*dz)-value(c-h*dc,z-h*dz))/(2*h)
        log.append(dict(h=h,observed=float(observed),predicted=float(prediction),absolute_error=float(abs(observed-prediction))))
    return log

def main():
    ap=argparse.ArgumentParser()
    required=('config','out','capacity-config','capacity-working','capacity-field','old-field',
              'prior-frozen','prior-field','coarse','fine','failed','shoulder','disk','state','donor-config',
              'fifteen-config','base-config','pose-return','original-projection','blend-projection',
              'parent-config','parent-return','original-definition','blend-definition','original-field','blend-field')
    for name in required:ap.add_argument('--'+name,type=Path,required=True)
    o=ap.parse_args();cfg=json.loads(o.config.read_bytes());opt=cfg['design']
    out=o.out;out.mkdir(exist_ok=True,parents=True);tic=time.perf_counter_ns()
    rep=dict(status='entered',old_shape_fits=0,old_Green_solves=0,old_donor_ODEs=0,old_pose_solves=0,families={})
    def save():
        rep['science_ns']=time.perf_counter_ns()-tic
        f=out/'summary.tmp';f.write_text(json.dumps(rep,allow_nan=False)+'\n');f.replace(out/'summary.json')
    save()
    try:
        for k,sha in cfg['inputs'].items():
            if base.old.digest(getattr(o,k))!=sha:raise ValueError('Different registered input '+k)
        oldcfg=json.loads(o.parent_config.read_bytes());old=oldcfg['design']
        rep0=json.loads(o.parent_return.read_bytes())
        if rep0['status']!='complete' or len(rep0['families'])!=2:raise ValueError('Incomplete source position')
        family,orig,donors=prev.load_charts(o,cfg)
        T=family.S.T;metric=FrozenMetric(family);cert=rep0['old_and_new_exact_polar_data']
        old_space=prev.Space(T,old);shape=prev.Space(T,opt);labels=Labels(T,opt,family)
        zero_c=np.zeros(shape.size);zero_z=np.zeros(2*labels.n)
        if shape.lo!=labels.lo or shape.hi!=labels.hi or abs(shape.hi-family.S.right)>1e-12:
            raise ValueError('New spaces must preserve the actual waist and both cylinder disks')
        fresh,inv=base.fresh_layout(family.S,family.z,old['held_radii'],old['held_angles'])
        for tag,df,ff in [('eighteen',o.original_definition,o.original_field),
                          ('positive-blend',o.blend_definition,o.blend_field)]:
            parent=rep0['families'][tag];actual=parent['final']
            if actual['definition']['sha256']!=base.old.digest(df) or actual['field']['sha256']!=base.old.digest(ff):
                raise ValueError('Source field and definition do not belong to the same returned position')
            with np.load(df,allow_pickle=False) as f:spec={k:f[k] for k in f.files}
            if (not np.array_equal(spec['nineteenth_original'],orig) or not np.array_equal(spec['eighteenth_controls'],family.z)
                or not np.array_equal(spec['radial_knots'],old_space.knots) or not np.array_equal(spec['frequencies'],old_space.frequencies)
                or spec['meridian']!=T or spec['receiver_axis']!=cert['strong_axis'] or spec['receiver_curvature']!=2.
                or spec['receiver_height']!=cert['cylinder_height'] or spec['reference_pole_scale_squared']!=family.S.pole):
                raise ValueError('Incompatible physical parameterization')
            def restore(Y):
                return reference_layout(family,orig,spec,cert,old_space,*Y)
            ls=[restore(Y) for Y in donors];hold0=restore(fresh)
            with np.load(ff,allow_pickle=False) as f:
                discrepancies=[float(np.max(abs(x-f[k]))) for x,k in zip(hold0,('material_s','longitude','new_physical_jets','frozen_reference'),strict=True)]
            if max(discrepancies)>3e-9:raise ValueError('Restored source sphere differs from its saved independently evaluated jets')
            v=actual['five']
            lo=.2*v['maximum_sample_radius'];hi=min(1/v['maximum_sample_curvature'],v['minimum_sample_support'])
            if not lo<hi:raise ValueError('No sampled geometric budget in the parent')
            rho=.5*(lo+hi)
            n=opt['work_rings'];ang=(np.arange(opt['work_angles'])+.413)*2*np.pi/opt['work_angles']
            rr=np.unique(np.r_[.012,(np.arange(n)+.391)*T/n,T*(1-1.93e-4),
                     np.array(parent['hot_radii']),actual['independent_after']['relative_peak'][0],
                     actual['independent_after']['curvature_peak'][0]])
            grid=LevelGrid(family,orig,spec,cert,old_space,labels,rr,ang)
            prob=Problem(family.S,labels,shape,metric,ls,grid,rho,opt)
            def checkpoint(word,c,z):
                return base.old.record(out/(tag+'-'+word+'.npz'),cartesian=c,new_label_coefficients=z,
                    cartesian_knots=shape.knots,cartesian_modes=np.array(shape.frequencies),label_knots=labels.knots,
                    label_shape=np.array([labels.nr,labels.nt]),frozen_radius=rho,
                    true_parent_git_input_sha256=actual['definition']['sha256'])
            st=dict(source_definition=actual['definition'],source_field=actual['field'],source_replay=discrepancies,
                    source_radial_inverse_error=inv,rho=rho,chart_trials=[],steps=[])
            rep['families'][tag]=st;save()
            c=zero_c.copy();z=zero_z.copy()
            v0=prob.summary(c,z);h0=prob.level(c,z,grid)[0]
            w=opt['phase_weight']
            def merit(v,h):return max(v['metric'],w*h['phase']['necessary_lower'])+.12*v['metric']+.12*w*h['phase']['necessary_lower']
            st['original']=dict(five=v0,new_work_levels=h0)
            zritz,ri=ritz(labels,metric,*hold0[:3],opt)
            st['ritz']=dict(iterations=ri,full_direction=checkpoint('full-Dirichlet-material-direction',c,zritz))
            best=merit(v0,h0)
            for f in opt['fractions']:
                zz=f*zritz;chart=labels.global_chart(zz)
                if chart['acceptance_lower']<opt['det_min']:continue
                v=prob.summary(c,zz);ph=prob.level(c,zz,grid)[0];score=merit(v,ph)
                st['chart_trials'].append(dict(fraction=f,five=v,phase=ph,merit=score))
                if score<best:best=score;z=zz
                save()
            st['starting_state']=checkpoint('selected-material-chart',c,z);save()
            step_sizes=np.r_[np.tile(np.tile(np.asarray(opt['shape_scale']),shape.nr),3),
                np.tile(np.asarray(opt['radial_label_scale']),labels.nr),np.tile(np.asarray(opt['angle_label_scale']),labels.nr)]
            for it,trust in enumerate(opt['trust_sizes']):
                rows,rhs,moving,ph,addresses=prob.cut_rows(c,z)
                g=prob.summary(c,z);before=merit(g,ph)
                scales=trust*step_sizes
                ans=linprog(np.r_[np.zeros(prob.n),1.],A_ub=np.c_[rows*scales,-moving],
                            b_ub=-rhs,bounds=[(-1.,1.)]*prob.n+[(0,None)],method='highs')
                rec=dict(step=it,trust=trust,success=bool(ans.success),message=ans.message,
                         phase_addresses=addresses,rows=int(len(rhs)),before=before,trials=[])
                st['steps'].append(rec);save()
                if not ans.success:continue
                dc,dz=np.split(ans.x[:-1]*scales,[shape.size]);rec['model_epigraph']=float(ans.x[-1])
                rec['direction']=checkpoint('joint-direction-'+str(it),dc,dz);save()
                if it==0:
                    rec['fixed_two_label_derivative']=pair_audit(prob,c,z,addresses[0],dc,dz,
                        rows[-len(addresses)]@np.r_[dc,dz]/w)
                    save()
                cand=[]
                for f in opt['fractions']:
                    cc,zz=c+f*dc,z+f*dz;chart=labels.global_chart(zz)
                    tr=dict(fraction=f,chart=chart);rec['trials'].append(tr)
                    if chart['acceptance_lower']<opt['det_min']:continue
                    v=prob.summary(cc,zz);tr['five']=v
                    if v['geometry']>0 or v['metric']>g['metric']+opt['metric_trade']:continue
                    h=prob.level(cc,zz,grid)[0];score=merit(v,h)
                    tr.update(levels=h,merit=score)
                    if score<before-1e-8:cand.append((score,f,cc,zz))
                    save()
                if cand:
                    _,rec['selected_fraction'],c,z=min(cand,key=lambda e:e[0])
                else:rec['selected_fraction']=0
                rec['frozen_state']=checkpoint('accepted-'+str(it),c,z);save()
            st['final_definition']=checkpoint('final-definition',c,z);save()
            off=opt['held_rings'];m=opt['held_angles']
            rv=np.unique(np.r_[0.,(np.arange(off)+.73)*T/off,np.linspace(.06,.20,11),
                      T*(1-1.27e-4),np.array(parent['hot_radii'])+.000317])
            finalgrid=LevelGrid(family,orig,spec,cert,old_space,labels,rv,(np.arange(m)+.231)*2*np.pi/m)
            final,values=prob.level(c,z,finalgrid)
            r,phi,Y,ref,M=values
            protection=r<family.S.opt['t0']-2e-6
            origJ=finalgrid.cached[2]
            st['final']=dict(five=prob.summary(c,z),held=final,global_chart=labels.global_chart(z),
                sampled_protected_waist_sixjet_change=float(abs(Y[:,protection]-origJ[:,protection]).max()),
                sampled_cylinder_sixjet_change=float(abs(Y[:,r>=family.S.right]-origJ[:,r>=family.S.right]).max()),
                field=base.old.record(out/(tag+'-independent-actual-levels.npz'),new_radial=r,new_angle=phi,
                    old_radial=finalgrid.cached[0],old_angle=finalgrid.cached[1],physical_six_jets=Y,
                    frozen_reference=ref,first_form=M))
            save()
        rep['status']='complete';save();print('JOINT_MATERIAL_POSITION_RETURN',json.dumps(rep),flush=True)
    except Exception as ex:
        rep.update(status='partial',error=repr(ex),traceback=traceback.format_exc());save();raise


if __name__=='__main__':
    main()
