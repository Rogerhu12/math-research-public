"""Smooth common tilt rate with an explicit complete 2 by 2 shape matrix on each material circle."""
import numpy as np
from scipy.interpolate import BSpline,BPoly
from scipy.optimize import linprog
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import L,UPPER,reference
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured

PARTS=[('upper-flat',1.13,UPPER),('upper',0.,1.),('tube',0.,L)]


def rt(k,t):
    Y=reference(k,t,np.zeros_like(t))
    return tuple(Y[:,j,d] for d in (0,2) for j in (0,1,3))


def arc(k,t):
    r,rt0,rtt,z,zt,ztt=rt(k,t)
    return r-1.13+1.24-z,rt0-zt,rtt-ztt


class Profile:
    def __init__(self,cuts):
        self.cuts=np.asarray(cuts);self.knots=np.r_[[cuts[0]]*3,cuts,[cuts[-1]]*3]
        n=len(self.knots)-4;self.b=BSpline(self.knots,np.eye(n)[:,2:-2],3,extrapolate=False)
        self.ib=self.b.antiderivative();self.first=self.ib(cuts[0]);self.n=n-4
    def matrices(self,s):
        x=np.clip(s,self.cuts[0],self.cuts[-1]);inside=(s>self.cuts[0])&(s<self.cuts[-1])
        return self.ib(x)-self.first,self.b(x)*inside[:,None],self.b(x,nu=1)*inside[:,None]


def regular_samples(n):
    vals=[]
    for k,a,b in PARTS:
        t=np.unique(np.r_[np.linspace(a,b,n),[.25,.75] if k=='upper' else []])
        r,r1,r2,z,z1,z2=rt(k,t);x,x1,x2=arc(k,t)
        if np.min(abs(x1))<=1.e-8:raise ValueError('proposed meridian coordinate lost its regular derivative')
        vals.append(np.column_stack((x,r,r1/x1,(r2*x1-r1*x2)/x1**3,z,z1/x1,(z2*x1-z1*x2)/x1**3)))
    arr=np.vstack(vals);o=np.argsort(arr[:,0]);arr=arr[o]
    # The same physical seam represented in the adjacent two charts need only be integrated once.
    return arr[np.r_[True,np.diff(arr[:,0])>5e-12]]


def shapes(rows,u,v,angles):
    _,r,A,rr,_,z,zz=rows.T;r,A,rr,z,zz=[q[:,None] for q in (r,A,rr,z,zz)]
    cp=np.cos(angles);sn=np.sin(angles);u=u[:,None];v=v[:,None];b=z+r*u*cp;E=A*A+b*b
    a=(A*zz-b*rr+u*cp*(2*A*A+b*b)+A*r*v*cp)/E**1.5
    mix=-A*u*sn/E;d=b/(r*np.sqrt(E))
    return np.stack((a,mix,mix,d),axis=-1).reshape(*a.shape,2,2)


def interval_check(rows,u,v,angles,lim):
    S=shapes(rows,u,0*v,angles);a,b,c=S[:,:,0,0],S[:,:,0,1],S[:,:,1,1]
    r=rows[:,1,None];A=rows[:,2,None];z=rows[:,5,None];cp=np.cos(angles)[None,:]
    E=A*A+(z+r*u[:,None]*cp)**2;coef=A*r*cp/E**1.5
    lo=np.full_like(c,-np.inf);hi=np.full_like(c,np.inf);bad=abs(c)>lim
    regular=abs(c)<lim-1e-12
    low=np.full_like(c,-lim);upp=np.full_like(c,lim)
    low[regular]+=b[regular]**2/(lim+c[regular]);upp[regular]-=b[regular]**2/(lim-c[regular])
    bad|=(~regular)&(abs(b)>1e-10)
    active=abs(coef)>2e-12
    ix=active&(coef>0);lo[ix]=(low[ix]-a[ix])/coef[ix];hi[ix]=(upp[ix]-a[ix])/coef[ix]
    ix=active&(coef<0);lo[ix]=(upp[ix]-a[ix])/coef[ix];hi[ix]=(low[ix]-a[ix])/coef[ix]
    bad|=(~active)&((a<low-2e-10)|(a>upp+2e-10));lo=lo.max(axis=1);hi=hi.min(axis=1)
    return dict(radius_allowance=lim,rows=len(rows),angles=len(angles),empty_intervals=int(np.sum(bad.any(axis=1)|(lo>hi+1e-9))),
                outside_chosen_acceleration=int(np.sum((v<lo-1e-8)|(v>hi+1e-8)|bad.any(axis=1))),
                exact_sampled_max=float(np.max(abs(np.linalg.eigvalsh(shapes(rows,u,v,angles))))))


@measured('C_bent_complete_meridian_tilt_rates_and_two_principal_curvature_optimal_controls')
def designs():
    rows=regular_samples(115);x,r,A,rr,zz,B,bb=rows.T
    hi=x[-1]-.045;cuts=np.unique(np.r_[np.linspace(.006,hi,25),.045,.12,.21,.30,.42,.54,.68,.88,1.10,1.38,1.72])
    ps=Profile(cuts);theta,M,V=ps.matrices(x);ang=np.linspace(0,np.pi,27);n=ps.n
    weights=np.gradient(x)*(zz-zz[-1]+.65);payoff=M.T@weights
    outputs=[]
    for eta in (.065,.09,.13,.18,.24):
        budget=eta*(A*A+B*B)/(r*(np.sqrt(B*B+eta*(A*A+B*B))+abs(B)))
        for lim in (.945,1.035):
            q=np.zeros(n);hist=[]
            for it in range(12):
                u=M@q;v=V@q;S=shapes(rows,u,v,ang);ev,vec=np.linalg.eigh(S)
                dU=shapes(rows,u+1.e-18j,v,ang).imag/1.e-18;dV=shapes(rows,u,v+1.e-18j,ang).imag/1.e-18
                ku=np.einsum('...ki,...kl,...li->...i',vec,dU,vec);kv=np.einsum('...ki,...kl,...li->...i',vec,dV,vec)
                R=[];rhs=[]
                for sign in (-1.,1.):
                    j=0 if sign<0 else 1
                    # Retain all angular directions; the small unknown vector is just the radial spline coefficients.
                    tangent=sign*(ku[:,:,j,None]*M[:,None,:]+kv[:,:,j,None]*V[:,None,:])
                    R.append(tangent.reshape(-1,n));rhs.append((lim-sign*ev[:,:,j]).ravel())
                R.extend((M,-M));rhs.extend((budget-u,budget+u))
                trust=.07 if it<4 else .035
                sol=linprog(-payoff,A_ub=np.vstack(R),b_ub=np.concatenate(rhs),bounds=[(-trust,trust)]*n,method='highs')
                if not sol.success:hist.append(dict(exit=sol.message));break
                old=float(payoff@q);ok=None
                for h in (1.,.67,.4,.23,.12,.057,.022):
                    trial=q+h*sol.x
                    maxk=np.max(abs(np.linalg.eigvalsh(shapes(rows,M@trial,V@trial,ang))))
                    if maxk<=lim+1e-4 and max(abs(M@trial)-budget)<1e-6 and payoff@trial>old+1e-7:
                        ok=trial;hist.append(dict(step=h,payoff=float(payoff@trial),max_abs_curvature=maxk));break
                if ok is None:break
                q=ok
            strict=regular_samples(327);tt,mm,vv=ps.matrices(strict[:,0]);check=interval_check(strict,mm@q,vv@q,np.linspace(0,np.pi,109),lim)
            outputs.append((q,dict(eta=eta,kcap=lim,model=check,terminal_tilt=float((tt@q)[-1]),iterations=hist)))
    return ps,outputs


class ControlCircle:
    @measured('C_rebuild_smooth_rate_true_accumulated_center_and_consistent_position_field')
    def __init__(self,profile,co,n):
        self.ps=profile;self.co=co;self.center={};state=np.array([0.,1.24]);gx,gw=np.polynomial.legendre.leggauss(12)
        for k,a,b in PARTS:
            nodes=np.unique(np.r_[np.linspace(a,b,n+1),[.25,.75] if k=='upper' else []])
            dx=np.diff(nodes);pts=nodes[:-1,None]+.5*dx[:,None]*(1+gx)
            t=pts.ravel();_,_,_,_,zt,_=rt(k,t);x=arc(k,t)[0];th=self.ps.matrices(x)[0]@co
            f=np.column_stack((-zt*np.sin(th),zt*np.cos(th))).reshape(len(dx),len(gx),2)
            integ=.5*dx[:,None]*np.einsum('nij,i->nj',f,gw)
            cumulative=np.vstack((np.zeros((1,2)),np.cumsum(integ,axis=0)))
            values=state+cumulative-(cumulative[-1] if k=='upper' else cumulative[0])
            _,_,_,_,zt,ztt=rt(k,nodes);x,xt,_=arc(k,nodes);th,u,_=self.ps.matrices(x)
            th=th@co;dth=(u@co)*xt;co0,si=np.cos(th),np.sin(th)
            first=np.column_stack((-zt*si,zt*co0))
            second=np.column_stack((-ztt*si-zt*co0*dth,ztt*co0-zt*si*dth))
            self.center[k]=BPoly.from_derivatives(nodes,np.stack((values,first,second),axis=1),extrapolate=False)
            state=values[0 if k=='upper' else -1].copy()
        self.terminal=np.r_[th[-1],state];self.endZ=rt('tube',np.array([L]))[3][0]

    def six(self,k,t,p):
        t=np.asarray(t);p=np.asarray(p);Y=reference(k,t,p);x=Y[:,:,0];y=Y[:,:,1]
        if k.startswith('lower'):
            a,cx,cz=self.terminal;c=np.cos(a);s=np.sin(a);out=Y.copy();z=Y[:,:,2].copy();z[:,0]-=self.endZ
            out[:,:,0]=c*x-s*z;out[:,:,2]=s*x+c*z;out[:,0,0]+=cx;out[:,0,2]+=cz;return out
        u,ut,utt=arc(k,t);ang,da,dda=self.ps.matrices(u);th=ang@self.co
        a=(da@self.co)*ut;ap=(dda@self.co)*ut*ut+(da@self.co)*utt
        cc=self.center[k];lo,hi=cc.x[[0,-1]];eps=32*np.spacing(max(1.,abs(lo),abs(hi)))
        if t.min()<lo-eps or t.max()>hi+eps:raise ValueError('label outside physical meridian chart')
        cx,cz=cc(t,extrapolate=True).T;dx,dz=cc(t,nu=1,extrapolate=True).T
        ddx,ddz=cc(t,nu=2,extrapolate=True).T;c,s=np.cos(th),np.sin(th)
        def axis(f,df,d2f,h,dh,d2h):
            ret=f[:,None]*x;ret[:,0]+=h;ret[:,1]+=df*x[:,0]+dh
            ret[:,3]+=2*df*x[:,1]+d2f*x[:,0]+d2h;ret[:,4]+=df*x[:,2];return ret
        return np.stack((axis(c,-s*a,-c*a*a-s*ap,cx,dx,ddx),y,axis(s,c*a,-s*a*a+c*ap,cz,dz,ddz)),axis=2)
