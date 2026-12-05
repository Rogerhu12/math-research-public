"""One global C2 map with exact prescribed polar caps and two physical moment conditions per radial interval."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
import r939_continue_both_exact_nonround_polar_disks_through_every_moving_latitude_of_a_closed_spatial_sphere as cap


TAU=2*np.pi


def bernstein_bounds(sp,t):
    step=np.diff(t)
    expand=step.reshape((-1,)+(1,)*(sp(t).ndim-1))
    y,d=sp(t),sp(t,1)
    return np.stack([y[:-1],y[:-1]+expand*d[:-1]/3,y[1:]-expand*d[1:]/3,y[1:]],axis=1)


def rz(angle):
    c=np.cos(angle);s=np.sin(angle)
    return np.array([[c,-s,0],[s,c,0],[0,0,1]])


def norm(v):
    return np.linalg.norm(v,axis=-1)


def unit(v):
    return v/norm(v)[...,None]


def gate(x):
    z=np.clip(x,0,1)
    return z**3*(10-15*z+6*z*z),30*z*z*(1-z)**2,60*z*(1-z)*(1-2*z)


def tensor_grid(z):
    s,si=np.unique(z['s'],return_inverse=True)
    u,ui=np.unique(z['u'],return_inverse=True)
    order=np.argsort(si*len(u)+ui)
    if not np.array_equal((si*len(u)+ui)[order],np.arange(len(s)*len(u))):
        raise ValueError('native material product grid required')
    if max(abs(np.diff(np.r_[u,u[0]+TAU])-TAU/len(u)))>1e-12:
        raise ValueError('unequally spaced source angles')
    return s,u,z['world'][:,:,order].reshape(len(z['times']),6,len(s),len(u),3)


class Polar:
    def __init__(self,s,u,J,times,points,normals,side,S,pole):
        self.side=side;self.S=S;self.pole=pole
        idx=0 if side==-1 else 1
        self.C=CubicSpline(times,points[:,idx],axis=0,bc_type='natural')
        self.records=[]
        theta=(pole-side*s)/S
        valid=np.flatnonzero((theta>.10)&(theta<.69))
        if len(valid)<2:raise ValueError('two interior cap traces required')
        rings=valid[np.unique(np.round(np.linspace(0,len(valid)-1,min(4,len(valid)))).astype(int))]
        phi=side*u
        quats=[];par=[]
        for j,ctr,n0 in zip(J,points[:,idx],normals[:,idx]):
            outer=unit(n0)
            near=np.argmin(theta)
            v=np.mean((j[0,near]-ctr)*np.cos(u)[:,None],axis=0)
            a=unit(v-outer*(v@outer))
            R=np.column_stack([a,np.cross(outer,a),outer])
            obs=(j[0,rings]-ctr)@R;acc=j[3,rings]@R
            th=theta[rings,None]
            def residual(val):
                h,k,yaw=val
                Y=cap.spindle_six(S,float(h),th,phi[None,:]-k)
                O=rz(k+yaw)
                return np.r_[(Y[0]@O.T-obs).ravel(),(.14*(Y[3]@O.T-acc)).ravel()]
            starts=[np.array([1.025,k,0.]) for k in [0,np.pi/4,np.pi/2,3*np.pi/4]]
            if par:starts.insert(0,np.array(par[-1]))
            sol=[least_squares(residual,x,bounds=([.83,-np.inf,-.35],[1.17,np.inf,.35]),
                               xtol=3e-12,gtol=2e-12,ftol=2e-12,max_nfev=36) for x in starts]
            best=min(v.cost for v in sol)
            close=[v for v in sol if v.cost<=best+1e-17]
            if par:
                ref=par[-1][1]
                sel=min(close,key=lambda v:abs(np.sin(v.x[1]-ref)))
                chosen=sel.x.copy();chosen[1]=ref+((chosen[1]-ref+np.pi/2)%np.pi-np.pi/2)
            else:
                sel=min(close,key=lambda v:abs(np.sin(v.x[1])))
                chosen=sel.x.copy();chosen[1]=(chosen[1]+np.pi/2)%np.pi-np.pi/2
            par.append(chosen)
            q=Rotation.from_matrix(R).as_quat()
            if quats and q@quats[-1]<0:q=-q
            quats.append(q)
            self.records.append({'h':float(chosen[0]),'principal_phase':float(chosen[1]),
                                 'max_weighted_cap_residual':float(np.max(abs(residual(chosen))))})
        self.free=(points[:,idx].copy(),np.array(quats),np.array(par))
        self.quats=CubicSpline(times,np.array(quats),bc_type='natural')
        self.params=CubicSpline(times,np.array(par),axis=0,bc_type='natural')
        ctrl=bernstein_bounds(self.quats,times)
        proj=np.einsum('tkc,tc->tk',ctrl,np.array(quats)[:-1])
        hctrl=bernstein_bounds(self.params,times)[:,:,0]
        self.guard=dict(quaternion_norm_lower=float(proj.min()),h_lo=float(hctrl.min()),h_hi=float(hctrl.max()))
        if proj.min()<=.75 or hctrl.min()<.80 or hctrl.max()>1.19:raise ArithmeticError(self.guard)

    def read(self,t,s,u):
        h,k,yaw=self.params(t)
        R=Rotation.from_quat(unit(self.quats(t))).as_matrix()@rz(k+yaw)
        j=cap.spindle_six(self.S,float(h),((self.pole-self.side*s)/self.S)[:,None],self.side*u[None,:]-k)@R.T
        j[0]+=self.C(t)
        j[1]*=self.side;j[2]*=self.side
        return j

    def pole_data(self,t):
        return self.C(t),Rotation.from_quat(unit(self.quats(t))).as_matrix()[:,2]


class Body:
    def __init__(self,s,u,J,times,width,max_mode):
        self.s=s
        self.k=np.arange(min(max_mode,len(u)//2)+1)
        self.w=np.where(self.k==0,1.,2.)
        if not len(u)%2 and self.k[-1]==len(u)//2:self.w[-1]=1.
        phase=np.exp(-1j*self.k*u[0])/len(u)
        a=np.fft.rfft(J[:,[0,1,3]],axis=3)[:,:,:,:len(self.k)]*phase[None,None,None,:,None]
        self.integrate(s,times,width,a)

    def integrate(self,s,times,width,a):
        self.s=s;self.free=a;self.width=width
        X,V,K=a[:,0],a[:,1],a[:,2]
        knots=[0]
        for i in range(1,len(s)-1):
            if s[i]-s[knots[-1]]>=width and s[-1]-s[i]>=.6*width:knots.append(i)
        knots.append(len(s)-1)
        self.macro=s[knots]
        self.mid=np.zeros(len(s)-1,int)
        pos=np.empty_like(X[:,:-1]);vel=np.empty_like(pos)
        dp=[];dv=[]
        for m,(i,l) in enumerate(zip(knots[:-1],knots[1:])):
            p,v=X[:,i],V[:,i]
            for k in range(i,l):
                self.mid[k]=m;pos[:,k]=p;vel[:,k]=v
                d=s[k+1]-s[k]
                p=p+d*v+d*d*(2*K[:,k]+K[:,k+1])/6
                v=v+.5*d*(K[:,k]+K[:,k+1])
            dp.append(X[:,l]-p)
            dv.append((s[l]-s[i])*(V[:,l]-v))
        self.data=[CubicSpline(times,x,axis=0,bc_type='natural') for x in
                   [pos,vel,K,np.stack(dp,axis=1),np.stack(dv,axis=1)]]
        self.moments=dict(macro_lengths=[float(np.diff(self.macro).min()),float(np.diff(self.macro).max())],
                          position_max=float(np.abs(dp).max()),scaled_velocity_max=float(np.abs(dv).max()))
        self.time=None

    def read(self,t,s,u):
        if self.time!=t:
            self.data_at_time=[v(t) for v in self.data];self.time=t
        pos,vel,K,DP,DV=self.data_at_time
        ix=np.clip(np.searchsorted(self.s,s,side='right')-1,0,len(self.s)-2)
        m=self.mid[ix]
        d=s-self.s[ix];dh=self.s[ix+1]-self.s[ix]
        a=(self.macro[m+1]-self.macro[m])[:,None,None]
        z=(s-self.macro[m])[:,None,None]/a
        # Integrated linear acceleration plus the exact value and slope moments at the two ends.
        P=[z**3*(10-15*z+6*z*z),30*z*z*(1-z)**2/a,60*z*(1-z)*(1-2*z)/a**2]
        V=[z**3*(-4+7*z-3*z*z),z*z*(-12+28*z-15*z*z)/a,z*(-24+84*z-60*z*z)/a**2]
        d=d[:,None,None];dk=(K[ix+1]-K[ix])/dh[:,None,None]
        at=[pos[ix]+d*vel[ix]+.5*d*d*K[ix]+d**3*dk/6,vel[ix]+d*K[ix]+.5*d*d*dk,K[ix]+d*dk]
        for l in range(3):at[l]+=P[l]*DP[m]+V[l]*DV[m]
        expo=self.w[None,:]*np.exp(1j*np.outer(u,self.k))
        def val(js,ju):
            return np.einsum('skc,uk->suc',at[js],expo*(1j*self.k[None,:])**ju,optimize=True).real
        return np.stack([val(0,0),val(1,0),val(0,1),val(2,0),val(1,1),val(0,2)])


class Movie:
    def __init__(self,z,width,mode,polar=None):
        s,u,j=tensor_grid(z);self.ts=z['times'].copy();self.S=cap.b.A/cap.b.el.CAP_RAD;self.pole=cap.b.POLE
        self.body=Body(s,u,j,self.ts,width,mode)
        self.polar=polar or [Polar(s,u,j,self.ts,z['poles'],z['pole_normals'],side,self.S,self.pole) for side in [-1,1]]
        self.outer=.86;self.inner=.62

    def read(self,t,s,u):
        s,u=np.asarray(s),np.asarray(u)
        out=np.zeros((6,len(s),len(u),3))
        theta=(self.pole-abs(s))/self.S
        core=theta>self.inner-1e-12
        if core.any():out[:,core]=self.body.read(t,s[core],u)
        for p in self.polar:
            take=(p.side*s>=0)&(theta<self.outer)
            if not take.any():continue
            j=p.read(t,s[take],u);d=out[:,take]-j
            q,q1,q2=gate((theta[take]-self.inner)/(self.outer-self.inner))
            ds=-p.side/(self.S*(self.outer-self.inner))
            out[:,take]=j+cap.radial_product(q,q1*ds,q2*ds*ds,d)
        if not np.all(np.isfinite(out)):raise ArithmeticError('nonfinite physical field')
        return out

    def pole_data(self,t):
        ab=[p.pole_data(t) for p in self.polar]
        return tuple(np.stack(q) for q in zip(*ab))

    def save(self,path):
        data=dict(times=self.ts,s=self.body.s,modes=self.body.k,weights=self.body.w,width=self.body.width,
                  S=self.S,pole=self.pole,inner=self.inner,outer=self.outer,cartesian_trace=self.body.free)
        for i,p in enumerate(self.polar):
            for key,arr in zip(['C','quat','h_phase_yaw'],p.free):data[f'{key}_{i}']=arr
        np.savez_compressed(path,**data)

    @classmethod
    def load(cls,path):
        z=np.load(path)
        X=cls.__new__(cls)
        X.ts=z['times'];X.S=float(z['S']);X.pole=float(z['pole'])
        X.inner=float(z['inner']);X.outer=float(z['outer'])
        X.body=Body.__new__(Body);X.body.k=z['modes'];X.body.w=z['weights']
        X.body.integrate(z['s'],X.ts,float(z['width']),z['cartesian_trace'])
        X.polar=[]
        for i,side in enumerate([-1,1]):
            p=Polar.__new__(Polar);p.S=X.S;p.pole=X.pole;p.side=side
            p.free=tuple(z[f'{field}_{i}'] for field in ['C','quat','h_phase_yaw'])
            p.C,p.quats,p.params=[CubicSpline(X.ts,v,axis=0,bc_type='natural') for v in p.free]
            X.polar.append(p)
        return X
