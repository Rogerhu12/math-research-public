"""Move the real times of every curvature transition of two unit-speed mirrors on one physical radius."""
import numpy as np
from scipy.interpolate import BSpline
from numpy.polynomial.legendre import leggauss

import r938_restore_all_eight_spindle_end_conditions_inside_the_hard_bernstein_curvature_chamber as restore

joint=restore.joint
move=joint.move


def integrate(coeff,initial,width):
    """Per-cell Bernstein integration with the actual physical cell widths."""
    increments=width*coeff.mean(axis=1)
    left=initial+np.r_[0.,np.cumsum(increments)[:-1]]
    return left[:,None]+width[:,None]*np.column_stack((np.zeros(len(width)),np.cumsum(coeff,axis=1)/coeff.shape[1]))


def integrate_jac(coeff,dcoeff,width,dwidth,dinitial):
    m=coeff.shape[1]
    prim=np.column_stack((np.zeros(len(width)),np.cumsum(coeff,axis=1)/m))
    jac=np.concatenate((np.zeros((len(width),1,dwidth.shape[1])),np.cumsum(dcoeff,axis=1)/m),axis=1)
    inc=prim[:,-1,None]*dwidth+width[:,None]*jac[:,-1]
    prefix=np.vstack((np.zeros((1,len(dinitial))),np.cumsum(inc,axis=0)[:-1]))+dinitial
    return prefix[:,None,:]+prim[:,:,None]*dwidth[:,None,:]+width[:,None,None]*jac


class Coordinates(restore.FixedJunctions):
    def __init__(self,raw,ref,opt,rims):
        super().__init__(raw,ref,opt,rims)
        self.grid0=raw['spans'].astype(float)
        if self.grid0[0]!=0. or self.grid0[-1]!=1. or np.any(np.diff(self.grid0)<=0):raise ValueError('Invalid parent abscissae')
        k=np.r_[[0.]*4,opt['time_basis_knots'],[1.]*4]
        self.time_basis=BSpline(k,np.eye(len(k)-4),3)(self.grid0)[:,1:-1]
        self.time_basis[[0,-1]]=0.
        self.clock=slice(self.n-2,self.n-2+self.time_basis.shape[1])
        self.n+=self.time_basis.shape[1];self.Lcol=self.n-2;self.Hcol=self.n-1
        # Preserve the parent's actual signs at the radius nodes. A projected zero is
        # exactly zero, including under rationalization; no small positive K is discarded.
        self.base_sign=np.sign(self.a)
        self.aphi[self.base_sign==0]=0
        # The acceleration is w*c0*c1*a on each normalized unit cell.
        self.raw_acc=np.stack([np.array(move.P.product(move.P.product(self.g.w[j:j+2],self.g.c[0][j:j+2]),
            self.g.c[1][j:j+2]),dtype=float) for j in range(len(self.g.sp)-1)])
        self.cache_key=None;self.cache_state=None

    def physical_spans(self,y):
        knots=self.grid0+self.time_basis@y[self.clock];knots[[0,-1]]=[0.,1.]
        return knots

    def coordinates(self,y):
        raw=self.a+self.aphi@y[self.rad]
        a=self.base_sign*np.maximum(self.base_sign*raw,0.)
        b=self.g.actual_nodes(y[self.geo]);L=self.L0+y[self.Lcol];H=self.H0+y[self.Hcol]
        return a,b,L,H,L/self.L0

    def state(self,y,jac=False):
        key=(y.tobytes(),jac)
        if key==self.cache_key:return self.cache_state
        a,b,L,H,_=self.coordinates(y)
        knots=self.physical_spans(y);sp=np.empty(len(self.g.sp))
        sp[::2]=knots;sp[1::2]=.5*(knots[:-1]+knots[1:])
        dx=np.diff(sp);width=L*dx
        if min(width)<=0 or L<=0 or H<=0:raise ValueError('A clock reversed a physical interval')
        frac=(self.a+self.aphi@y[self.rad])*self.base_sign
        # At an exact zero of a nonzero parent sign, use the active-side derivative for
        # proposals. The actual projected value is used in every subsequent evaluation.
        aa=np.zeros((len(a),self.n))
        aa[:,self.rad]=self.aphi*(frac>=0)[:,None]
        ac=joint.nodal_product(self.raw_acc,np.stack((a[:-1],a[1:]),axis=1))
        vel=integrate(ac,self.v0,width);p=integrate(vel,self.p0,width)
        yg=y[self.geo].reshape(2,self.g.m)
        rate=self.g.rate[:,:,:,0]+np.einsum('sikm,im->sik',self.g.rate[:,:,:,1:],yg,optimize=True)
        theta=np.stack([integrate(rate[:,i],self.g.angle0[i],width) for i in (0,1)],axis=1)
        v=dict(p=p,v=vel,acc=ac,theta=theta,width=width,spans=sp,L=L,H=H)
        if jac:
            dgrid=np.zeros((len(sp),self.n));dgrid[::2,self.clock]=self.time_basis
            dgrid[1::2]=.5*(dgrid[:-1:2]+dgrid[2::2])
            dh=L*np.diff(dgrid,axis=0);dh[:,self.Lcol]+=dx
            deg=self.raw_acc.shape[1]
            w=np.arange(deg,0,-1)/deg
            dacc=np.zeros((*ac.shape,self.n))
            dacc[:,:deg]+=self.raw_acc[:,:,None]*w[None,:,None]*aa[:-1,None,:]
            dacc[:,1:]+=self.raw_acc[:,:,None]*(1-w+1/deg)[None,:,None]*aa[1:,None,:]
            zero=np.zeros(self.n);dv=integrate_jac(ac,dacc,width,dh,zero)
            dp=integrate_jac(vel,dv,width,dh,zero)
            dt=[]
            for i in (0,1):
                fgrad=np.zeros((len(width),4,self.n));fgrad[:,:,i*self.g.m:(i+1)*self.g.m]=self.g.rate[:,i,:,1:]
                dt.append(integrate_jac(rate[:,i],fgrad,width,dh,zero))
            v.update(dp=dp,dv=dv,dacc=dacc,dtheta=np.stack(dt,axis=1),dwidth=dh)
        self.cache_key=key;self.cache_state=v
        return v

    def fields(self,y):
        v=self.state(y)
        return v['p'],v['v'],v['acc']

    def hard_rows(self,y):
        a=super().hard_rows(y)
        # The interval width factor is independent of the separately selectable L.
        norm=np.diff(self.physical_spans(y))/np.diff(self.grid0)
        a['clock_min']=self.opt['clock_width_range'][0]-norm
        a['clock_max']=norm-self.opt['clock_width_range'][1]
        return a


class Grid:
    def __init__(self,c,n,order,stride):
        self.model=c;self.n=n;self.stride=stride
        nc=len(c.grid0)*2-2
        self.cell=np.r_[np.repeat(np.arange(nc),n),nc-1]
        self.u=np.r_[np.tile(np.arange(n)/n,nc),1.]
        x=(np.arange(n)[:,None]+(leggauss(order)[0]+1)[None,:]/2)/n
        self.w=leggauss(order)[1]/(2*n)
        self.angleGauss=move.bern(4,x)
        self.mask_sign=np.array([-1 if all(row[j]+row[j+1]<0 for row in c.g.c)
            else 1 if all(row[j]+row[j+1]>0 for row in c.g.c) else 0 for j in self.cell])
        Q,T,U=c.ends[1];self.target=np.array([q for i,j in enumerate((0,len(Q)//4)) for q in
            (np.arctan2(T[j,i],T[j,2]),Q[j,i],Q[j,2])])
        self.target_z=np.array([0.,0.,1.,0.,0.,1.])
        self.factors={k:move.bern(k,self.u) for k in range(3,7)}
        self.last_key=None;self.last_world=None

    def world(self,y,jac):
        key=(y.tobytes(),jac)
        if key==self.last_key:return self.last_world
        m=self.model;src=m.state(y,jac);h=src['width'];c=self.cell;t=src['theta']
        th=np.einsum('nk,nik->ni',self.factors[4],t[c])
        a=np.einsum('nqk,cik->cnqi',self.angleGauss,t,optimize=True)
        T=np.stack((np.sin(a),np.cos(a)),axis=-1)
        inc=np.einsum('q,cnqid,c->cnid',self.w,T,h,optimize=True).reshape(-1,2,2)
        pos=m.g.pos0+np.concatenate((np.zeros((1,2,2)),np.cumsum(inc,axis=0)))
        val=np.concatenate((th[:,:,None],pos),axis=-1).reshape(len(th),6)
        J=None
        if jac:
            dt=src['dtheta'];dg=np.einsum('nqk,cikd->cnqid',self.angleGauss,dt,optimize=True)
            N=np.stack((np.cos(a),-np.sin(a)),axis=-1)
            dr=(np.einsum('q,cnqik,cnqij,c->cnikj',self.w,N,dg,h,optimize=True)
                +np.einsum('q,cnqik,cj->cnikj',self.w,T,src['dwidth'],optimize=True)).reshape(-1,2,2,m.n)
            dp=np.concatenate((np.zeros((1,2,2,m.n)),np.cumsum(dr,axis=0)))
            J=np.concatenate((np.einsum('nk,nikd->nid',self.factors[4],dt[c])[:,:,None,:],dp),axis=2).reshape(len(th),6,m.n)
        self.last_key=key;self.last_world=(val,J)
        return val,J

    def profiles(self,y,jac=False):
        q=self.model.state(y,jac);out=[]
        for name in ('p','v','acc'):
            c=q[name];f=self.factors[c.shape[1]-1]
            if jac:out.append(np.einsum('nk,nkd->nd',f,q['d'+name][self.cell],optimize=True))
            else:out.append(np.einsum('nk,nk->n',f,c[self.cell],optimize=True))
        return np.stack(out,axis=1)

    def ends(self,y,jac):
        m=self.model;X,J=self.world(y,jac);v=self.profiles(y)
        err=np.r_[X[-1]-self.target-y[m.Hcol]*self.target_z,v[-1,:2]-[m.p1,m.v1]]
        if not jac:return err
        g=np.vstack((J[-1],self.profiles(y,True)[-1,:2]));g[:6,m.Hcol]-=self.target_z
        return err,g

    def coordinates_s(self,y):
        st=self.model.state(y)
        return st['L']*st['spans'][self.cell]+st['width'][self.cell]*self.u

    def close(self,y):
        model=self.model;z=y.copy()
        # Preserve the proposed timing, length and pole. These eight physical residuals
        # can be retracted with the two independent multiplier fields and radius nodes.
        cols=np.r_[np.arange(model.g.n),np.arange(model.rad.start,model.rad.stop)]
        scale=np.r_[np.full(model.g.n,.1),np.full(model.na,1.5)]
        for _ in range(9):
            err,full=self.ends(z,True)
            if np.max(abs(err))<1.5e-13:return z
            correction=np.linalg.lstsq(full[:,cols]*scale,-err,rcond=2e-13)[0]
            if not np.all(np.isfinite(correction)) or np.max(abs(correction))>3:return None
            z[cols]+=scale*correction
        return None

    def sample_sign(self,y):
        # Four linear factors; no zero tolerance for the K>0 branch. At ambiguous
        # values evaluate the sign at the exact rational subdivision parameter.
        from fractions import Fraction
        c=self.model;a=c.coordinates(y)[0];j=self.cell
        signs=np.ones(len(j),dtype=np.int8)
        for arr,exact in ((np.asarray(c.g.w,float),c.g.w),(c.car[0],c.g.c[0]),
                         (c.car[1],c.g.c[1]),(a,None)):
            left=arr[j];right=arr[j+1];val=(1-self.u)*left+self.u*right
            s=np.sign(val).astype(np.int8)
            uncertain=(abs(val)<=8*np.finfo(float).eps*(abs(left)+abs(right)))
            for i in np.flatnonzero(uncertain):
                k=j[i];v=Fraction(1) if i==len(j)-1 else Fraction(int(i%self.n),self.n)
                l,r=(exact[k],exact[k+1]) if exact is not None else (Fraction.from_float(float(left[i])),Fraction.from_float(float(right[i])))
                f=(1-v)*l+v*r;s[i]=(f>0)-(f<0)
            signs*=s
        return signs<0

    def physical(self,y,with_jac=False):
        c=self.model;X,J=self.world(y,with_jac);p=self.profiles(y);H=c.H0+y[c.Hcol]
        vals=location(X,p,max(c.R_solve,H),self.mask_sign,self.sample_sign(y))
        vals.update({k:np.array([v]) for k,v in self.hard_rims(y,p).items()})
        vals.update({'Bernstein_'+k:v for k,v in c.hard_rows(y).items()})
        balls,_,info=joint.mirror_cloud(X,J if with_jac else None,H,c.R_solve,self.stride,c.Hcol)
        vals['signed_ball_subset']=balls
        return X,J,p,vals,self.ends(y,False),info

    def hard_rims(self,y,p):
        c=self.model;s=c.state(y);L,H=s['L'],s['H'];B=5/max(c.R_solve,H)
        if min(p[:,0])<=0 or np.max(abs(p[:,2]/p[:,0]))>=B*B:
            return {k:1. for k in ('meridian_joint','meridian_global_spin','meridian_chord','unconditional_meridian_joint','unconditional_meridian_spin')}
        breaks=L*s['spans'];ss=breaks[self.cell]+s['width'][self.cell]*self.u
        # Evaluate the actual polynomial at every quadrature point, including the
        # physical nodes through which the two mirror curvatures change sign.
        def evaluate(x):
            j=np.clip(np.searchsorted(breaks,x,side='right')-1,0,len(breaks)-2);v=(x-breaks[j])/s['width'][j]
            raw=[]
            for name in ('p','acc'):
                z=s[name];raw.append(np.sum(move.bern(z.shape[1]-1,v)*z[j],axis=-1))
            return raw+[row[j]+row[j+1] for row in c.car]
        # A sign change of the linear a inside a cell is an additional exact K=0
        # in real arithmetic. Split each quadrature there even at extremely small a.
        an=c.coordinates(y)[0];zeros=[]
        for j,(a,b) in enumerate(zip(an[:-1],an[1:])):
            if (a<0<b) or (b<0<a):
                f=abs(a)/(abs(a)+abs(b));zeros.append(breaks[j]+s['width'][j]*f)
        cuts=np.unique(np.r_[breaks,zeros])
        ref=joint.meridian.clock(evaluate,cuts,5,B,True)
        left,right,u=c.ends;l=[x[::self.stride] for x in left];r=[x[::self.stride].copy() for x in right]
        r[0][:,2]+=y[c.Hcol]
        args=(l,r,u[::self.stride],(c.p0,c.p1),(c.v0,c.v1),B)
        a=joint.meridian.compare(ref,*args)
        broad=dict(length=L,end_angle=0.,P_end=np.array([0.,L,0.]),mean=np.array([0.,L/2,0.]),var=L**2/12,W=B*L)
        b=joint.meridian.compare(broad,*args)
        return dict(meridian_joint=a['full_frame_and_displacement_excess']['maximum'],
            meridian_global_spin=min(r['maximum'] for r in a['signed_common_choice_excess']),
            meridian_chord=a['same_label_chord_excess']['maximum'],
            unconditional_meridian_joint=b['full_frame_and_displacement_excess']['maximum'],
            unconditional_meridian_spin=min(r['maximum'] for r in b['signed_common_choice_excess']))

def location(X,p,H,sg,active):
    # Proposal and finite-state measurements use the same smooth positive-side
    # value, switching it off only when the factored radius acceleration is nonnegative.
    # General rows retain their own true K even when the positive row is inactive.
    w=p.copy()
    small=np.finfo(float).tiny
    w[:,2]=np.where(active,np.minimum(w[:,2],-small),np.maximum(w[:,2],0.))
    if np.any(active&(sg==0)):raise ValueError('A positive-curvature point has conflicting mirror signs')
    result=joint.location_metrics(X,w,H,sg)
    for k in result:
        if k.startswith('positive_'):result[k]=np.where(active,result[k],-1.)
    return result
