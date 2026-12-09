"""Register the actual five-step physical torus by positive area flows with fixed landmark positions and prescribed tangent differentials."""
from pathlib import Path
import numpy as np
from physical_ridge_work import Surface,Ridge
from wide_physical_endpoints import time_pair
from registered_wide_world import gfield
from canonical_joint_normal import material,report


def modes(n):
    return np.array([(i,j) for i in range(n+1) for j in range(-n,n+1) if i or j>0],int)


def raw(z,k):
    angle=(2*np.pi*z)@k.T
    return np.cos(angle),np.sin(angle)


def scalar(z,k,cc):
    co,si=raw(z,k)
    return 1+co@cc[0]+si@cc[1]


def vectors(z,k,C,S):
    co,si=raw(z,k)
    val=co@C+si@S
    ds=np.stack([(-si)@(C*(2*np.pi*k[:,j:j+1]))+co@(S*(2*np.pi*k[:,j:j+1])) for j in range(2)],axis=-1)
    return val,ds


def spower(A,p):
    w,V=np.linalg.eigh(A)
    if np.min(w)<=0:raise ArithmeticError('nonpositive material Gram')
    return (V*(w**p)[...,None,:])@V.swapaxes(-1,-2)


def jacobian_goal(G0,Gt,f0,ft):
    ratio=f0/ft;root=spower(Gt,.5);inv=spower(Gt,-.5)
    scale=ratio*np.sqrt(np.linalg.det(Gt)/np.linalg.det(G0))
    D=inv@spower(root@(scale[:,None,None]*G0)@root,.5)@inv
    w,V=np.linalg.eigh(D)
    logD=(V*np.log(w)[:,None,:])@V.swapaxes(-1,-2)
    d=(ft-f0)/f0
    L=np.ones_like(f0);j=abs(d)>1e-9
    L[j]=np.log1p(d[j])/d[j];L[~j]=1-d[~j]/2+d[~j]**2/3
    return logD/(L/f0)[:,None,None]


def actual_g(world,ridge,c,t,z):
    mats=[]
    for q in np.array_split(z,max(1,int(np.ceil(len(z)/300)))):
        W,T,J=world.at_query(t,q)
        Y=ridge.transformed(W,c);T=np.linalg.solve(J.transpose(0,2,1),Y[:,1:3])
        mats.append(T@T.transpose(0,2,1))
    return np.concatenate(mats)


class PositiveDensity:
    """Each defining density is a positive constant plus a real Fourier polynomial squared, normalized to mean one."""
    def __init__(self,grid,sz,marks,order):
        self.grid=grid;self.sz=sz;self.m=marks;self.k=modes(order)
        self.k2=modes(2*order);self.co,self.si=raw(grid,self.k)
        self.phi=np.c_[np.ones(len(marks)),*raw(marks,self.k)]
        pen=np.r_[1,np.tile(1/(1+.07*np.sum(self.k**2,axis=1))**2,2)]
        self.R=pen[:,None]*np.linalg.pinv(self.phi*pen,rcond=2e-7)
        self.order=order

    def coeff(self,rho,rm):
        mean=rho.mean();root=np.sqrt(rho/mean)
        z=np.fft.fft2(root.reshape(self.sz,self.sz))/len(root)
        f=z[self.k[:,0],self.k[:,1]]
        atten=np.exp(-.3*(np.linalg.norm(self.k,axis=1)/self.order)**6)
        cc=np.r_[z[0,0].real,2*f.real*atten,-2*f.imag*atten]
        cc+=self.R@(np.sqrt(rm/mean)-self.phi@cc)
        v=cc[0]+self.co@cc[1:1+len(self.k)]+self.si@cc[1+len(self.k):]
        c0=.015;s2=(v*v).mean()
        density=(c0+v*v)/(c0+s2)
        Z=np.fft.fft2(density.reshape(self.sz,self.sz))/len(v)
        z=Z[self.k2[:,0],self.k2[:,1]]
        coeff=np.stack((2*z.real,-2*z.imag))
        return coeff,c0/(c0+s2),cc,mean


class Flux:
    def __init__(self,marks,k):
        self.m=marks;self.k=k;self.R=np.array([[0.,-1.],[1.,0.]])
        dirs=k/np.linalg.norm(k,axis=1)[:,None]
        self.v=dirs@self.R.T
        co,si=raw(marks,k);om=2*np.pi*k
        def assemble(B,D):
            v=B[:,None,:]*self.v.T[None]
            j=D[:,None,None,:]*self.v.T[None,:,None,:]*om.T[None,None,:,:]
            return np.stack((v[:,0],v[:,1],.12*j[:,0,0],.12*j[:,0,1],.12*j[:,1,0]),axis=1)
        M=np.concatenate((assemble(co,-si),assemble(si,co)),axis=-1).reshape(5*len(marks),-1)
        pen=np.tile(1/(1+.065*np.sum(k*k,axis=1))**2,2)
        U,s,Vt=np.linalg.svd(M*pen,full_matrices=False)
        ok=s>s[0]*2e-8;self.spec=[len(s),int(ok.sum()),float(s[-1]),float(s[0])]
        self.pinv=(pen[:,None]*Vt[ok].T/s[ok])@U[:,ok].T
        delta=(marks[:,None]-marks[None]+.5)%1-.5
        d=np.linalg.norm(delta,axis=2);np.fill_diagonal(d,np.inf)
        self.guard=np.minimum(.045,.42*d.min(axis=1))

    def coefficients(self,f0,ft,G0,Gt):
        k=self.k;den=2*np.pi*np.sum(k*k,axis=1)[:,None];a,b=f0-ft
        C=-b[:,None]*k/den;S=a[:,None]*k/den
        base,J=vectors(self.m,k,C,S)
        want=jacobian_goal(G0,Gt,scalar(self.m,k,f0),scalar(self.m,k,ft))
        diff=want-J
        y=np.stack((-base[:,0],-base[:,1],.12*diff[:,0,0],.12*diff[:,0,1],.12*diff[:,1,0]),axis=1)
        c,s=np.split(self.pinv@y.ravel(),2)
        C=C+c[:,None]*self.v;S=S+s[:,None]*self.v
        val,J=vectors(self.m,k,C,S)
        # The final compact scalar Hamiltonians are explicit even when the
        # interpolation matrix has poor conditioning. Their supports are disjoint.
        l=(-val)@self.R
        D=want-J;D-=.5*np.trace(D,axis1=1,axis2=2)[:,None,None]*np.eye(2)
        H=self.R.T@D;H=(H+H.swapaxes(1,2))/2
        return C,S,l,H,float(max(np.max(abs(val)),np.max(abs(D))))

    def correct(self,z,l,H,B,J):
        for m,r,lin,hess in zip(self.m,self.guard,l,H):
            d=(z-m+.5)%1-.5
            ii=np.flatnonzero(np.sum(d*d,axis=1)<r*r)
            if not len(ii):continue
            x=d[ii];u=1-np.sum(x*x,axis=1)/(r*r);g=-2*x/(r*r)
            v=u**4;dv=4*u[:,None]**3*g
            dd=12*u[:,None,None]**2*g[:,:,None]*g[:,None,:]-8*u[:,None,None]**3*np.eye(2)/(r*r)
            dh=lin+x@hess;h=.5*np.sum((x@hess)*x,axis=1)+x@lin
            B[ii]+=(v[:,None]*dh+h[:,None]*dv)@self.R.T
            J[ii]+=self.R@(h[:,None,None]*dd+v[:,None,None]*hess+dh[:,:,None]*dv[:,None,:]+dv[:,:,None]*dh[:,None,:])
        return B,J

    def rhs(self,z,V,sigma,f0,ft,data):
        C,S,l,H=data
        co,si=raw(z,self.k);k=2*np.pi*self.k
        f=(1-sigma)*f0+sigma*ft
        den=1+co@f[0]+si@f[1]
        if np.min(den)<=0:raise ArithmeticError('nonpositive numerical density')
        grad=(-si*f[0]+co*f[1])@k
        F=co@C+si@S
        J=np.stack([(-si)@(C*k[:,j:j+1])+co@(S*k[:,j:j+1]) for j in range(2)],axis=-1)
        F,J=self.correct(z,l,H,F,J)
        vel=F/den[:,None]
        d=(J-vel[:,:,None]*grad[:,None,:])/den[:,None,None]
        return vel,d@V


def flow(F,q,f0,ft,data,steps,stops):
    z=q.copy();V=np.broadcast_to(np.eye(2),(len(q),2,2)).copy();ret={0.:(z.copy(),V.copy())}
    n=0
    for target in stops:
        last=round(steps*target);h=1/steps
        for i in range(n,last):
            t=i*h;a,b=F.rhs(z,V,t,f0,ft,data)
            c,d=F.rhs(z+.5*h*a,V+.5*h*b,t+.5*h,f0,ft,data)
            e,f=F.rhs(z+.5*h*c,V+.5*h*d,t+.5*h,f0,ft,data)
            g,j=F.rhs(z+h*e,V+h*f,t+h,f0,ft,data)
            z=z+(h/6)*(a+2*c+2*e+g);V=V+(h/6)*(b+2*d+2*f+j)
        n=last;ret[target]=(z.copy(),V.copy())
    return ret


def run(p,out):
    world=Surface(p)
    inp=np.load(p/'coupled-nonuniform-world-strains-on-both-registered-torus-endpoints.npz')
    R=Ridge(inp['normals'],inp['levels'],inp['widths'])
    cc=inp['control'][0]-inp['control'][1]
    def G(t,q):
        a,h=time_pair(t,inp['times']);return actual_g(world,R,(1-h)*cc[a]+h*cc[a+1],t,q%1.)
    hot=np.array([.13791609703139726,.4695274914232447])
    marks=world.germ[0].fixed.copy()
    if np.linalg.norm((marks-hot+.5)%1-.5,axis=1).min()>.004:marks=np.vstack((marks,hot))
    k=17;ts=np.linspace(0,1,k);sz=33;grid=(np.indices((sz,sz)).reshape(2,-1).T/sz)
    fit=PositiveDensity(grid,sz,marks,4);flux=Flux(marks,fit.k2)
    fs=[];poly=[];fields=[];bounds=[];areas=[];rema=[];gm=[]
    for t in ts:
        grams=G(t,np.vstack((grid,marks)));g,m=grams[:len(grid)],grams[len(grid):]
        rho=np.sqrt(np.linalg.det(g));rm=np.sqrt(np.linalg.det(m))
        v,lb,P,A=fit.coeff(rho,rm)
        fs.append(v);poly.append(P);bounds.append(lb);areas.append(A);gm.append(m)
        a,b,c,d,r=flux.coefficients(fs[0],v,gm[0],m);fields.append((a,b,c,d));rema.append(r)
    if not np.all(np.isfinite(rema)):raise ArithmeticError('nonfinite flux')
    field=[np.stack(data) for data in zip(*fields)]
    np.savez_compressed(out/'positive_area_flux_and_registered_landmark_differentials_on_five_world_steps.npz',
        time=ts,marks=marks,guard=flux.guard,modes=fit.k2,polynomial_modes=fit.k,polynomial=np.array(poly),
        density=np.array(fs),density_lower=np.array(bounds),C=field[0],S=field[1],linear=field[2],hessian=field[3],areas=areas)
    q=np.vstack((marks,hot,material((19,23),.294),material((13,17),.657)))
    tm=np.unique(np.r_[ts[::4],(np.arange(8)+.31)/8])
    H,_=gfield(q,world.target['deviation'],world.gpar,False)
    h_inv=spower(H,-.5)
    G0=G(0.,q);rho0=np.sqrt(np.linalg.det(G0))
    stats=[];stops=(.0625,.125,.25,.5,1.);fine_steps=32
    for t in tm:
        ix,h=time_pair(t,ts);ft=(1-h)*fs[ix]+h*fs[ix+1]
        data=[(1-h)*v[ix]+h*v[ix+1] for v in field]
        traj=flow(flux,q,fs[0],ft,data,fine_steps,stops)
        if t==1.:
            deep=flow(flux,q,fs[0],ft,data,64,stops)
            refinement=[max(abs(deep[a][i]-traj[a][i]).max() for a in stops) for i in (0,1)]
            traj=deep
        row=[]
        for alpha,(xy,j) in traj.items():
            true=G(t,xy) if t else G0
            new=j.swapaxes(1,2)@true@j;nu=np.sqrt(np.linalg.det(true))*np.linalg.det(j)
            er=np.max(abs(np.linalg.eigvalsh(h_inv@new@h_inv)-1))
            Q=spower(G0,-.5);ev=np.linalg.eigvalsh(Q@new@Q)
            pair=np.max(abs((ev-1)/(ev+1)))
            anchor=np.max(abs((ev[:len(marks)]-1)/(ev[:len(marks)]+1)))
            target=(1-alpha)*fs[0]+alpha*ft
            vol=np.linalg.det(j)*scalar(xy,fit.k2,target)/scalar(q,fit.k2,fs[0])
            row.append([alpha,er,pair,anchor,np.max(abs(np.log(nu/rho0))),np.min(np.linalg.det(j)),np.max(abs(vol-1)),np.max(abs(xy[:len(marks)]-marks))])
        stats.append(row)
        print('true complete area-flow metric check',t,[(r[0],r[1],r[3],r[6]) for r in row],flush=True)
    s=np.array(stats)
    ans=dict(dataset='five accepted ambient strains after fourteen physical steps and protected charts',times=tm.tolist(),knots=ts.tolist(),
        material_points=len(q),protected=len(marks),spectrum=flux.spec,mean_area=areas,minimum_density_constant=min(bounds),
        largest_compact_interpolation_residual=max(rema),alpha=s[0,:,0].tolist(),complete_relative_metric=s[:,:,1].max(axis=0).tolist(),
        all_initial_pair_lower=s[:,:,2].max(axis=0).tolist(),registered_anchor_lower=s[:,:,3].max(axis=0).tolist(),
        peak_actual_log_area_ratio=s[:,:,4].max(axis=0).tolist(),sampled_positive_jacobian=s[:,:,5].min(axis=0).tolist(),
        normalized_density_transport=s[:,:,6].max(axis=0).tolist(),fixed_anchor_drift=s[:,:,7].max(axis=0).tolist(),
        endpoint_step_refinement=refinement)
    np.savez_compressed(out/'actual_torus_second_material_clock_registered_and_independent_tests.npz',stats=s,times=tm,sample=q)
    report(out,'complete-positive-area-flow-material-germs-and-full-physical-torus-comparison.json',ans)
    print('relative Moser complete three-Gram and protected jet summary',ans,flush=True)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);run(p,out)


if __name__=='__main__':main()
