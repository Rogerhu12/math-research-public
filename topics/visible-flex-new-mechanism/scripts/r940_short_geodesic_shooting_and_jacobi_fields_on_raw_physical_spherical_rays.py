"""Short geodesics, their endpoint first variations and radial Jacobi fields on a Cartesian sphere."""
import numpy as np
from scipy.interpolate import RectBivariateSpline


def unit(q):
    return q/np.linalg.norm(q,axis=-1,keepdims=True)


def tangent(n):
    k=np.argmin(abs(n),axis=1)
    a=unit(np.cross(n,np.eye(3)[k]))
    return np.stack([a,np.cross(n,a)],axis=2)


class PhysicalSphere:
    """Six overlapping gnomonic charts carry the one physical position. All derivatives use these positions."""
    def __init__(self,physical,grid):
        self.charts=[];self.axis=np.linspace(-1.14,1.14,grid)
        u,v=np.meshgrid(self.axis,self.axis,indexing='ij')
        for face in range(6):
            k=face//2;i=(k+1)%3;j=(k+2)%3;sg=1 if face%2 else -1
            ray=np.zeros((u.size,3));ray[:,k]=sg;ray[:,i]=u.ravel();ray[:,j]=v.ravel()
            X=np.vstack([physical(unit(z)) for z in np.array_split(ray,max(1,int(np.ceil(len(ray)/900))))])
            self.charts.append([RectBivariateSpline(self.axis,self.axis,X[:,m].reshape(u.shape),kx=5,ky=5,s=0) for m in range(3)])

    def differential(self,n,v,second=True):
        n=unit(n);v=v-n*np.sum(n*v,axis=1)[:,None]
        k=np.argmax(abs(n),axis=1);ii=np.arange(len(n));face=2*k+(n[ii,k]>0)
        velocity=np.zeros_like(n);acc=np.zeros_like(n);curv=np.zeros(len(n))
        for f,banks in enumerate(self.charts):
            idx=np.flatnonzero(face==f)
            if len(idx)==0:continue
            k0=f//2;i=(k0+1)%3;j=(k0+2)%3;sg=1 if f%2 else -1
            a=n[idx];b=v[idx];den=sg*a[:,k0];u=a[:,i]/den;w=a[:,j]/den
            vu=(b[:,i]-sg*u*b[:,k0])/den;vv=(b[:,j]-sg*w*b[:,k0])/den
            def grad(du,dv):
                return np.column_stack([z.ev(u,w,dx=du,dy=dv) for z in banks])
            Xu=grad(1,0);Xv=grad(0,1);Y=Xu*vu[:,None]+Xv*vv[:,None];velocity[idx]=Y
            if not second:continue
            Xuu=grad(2,0);Xuv=grad(1,1);Xvv=grad(0,2)
            g11=np.sum(Xu*Xu,axis=1);g12=np.sum(Xu*Xv,axis=1);g22=np.sum(Xv*Xv,axis=1)
            det=g11*g22-g12*g12
            if np.any(det<=0):raise ArithmeticError('singular interpolated position')
            C=Xuu*vu[:,None]**2+2*Xuv*(vu*vv)[:,None]+Xvv*vv[:,None]**2
            z=np.sum(Xu*C,axis=1);q=np.sum(Xv*C,axis=1)
            au=(g12*q-g22*z)/det;av=(g12*z-g11*q)/det
            dA=np.zeros_like(a);dA[:,i]=vu;dA[:,j]=vv
            ddA=np.zeros_like(a);ddA[:,i]=au;ddA[:,j]=av
            acc[idx]=den[:,None]*(ddA-a*np.sum(a*ddA,axis=1)[:,None]-2*b*np.sum(a*dA,axis=1)[:,None])-a*np.sum(b*b,axis=1)[:,None]
            N=unit(np.cross(Xu,Xv))
            curv[idx]=(np.sum(N*Xuu,axis=1)*np.sum(N*Xvv,axis=1)-np.sum(N*Xuv,axis=1)**2)/det
        return velocity,acc,curv

    def rhs(self,state):
        n=state[:,:3];v=state[:,3:6];speed,acc,K=self.differential(n,v)
        K=K*np.sum(speed*speed,axis=1)
        return np.column_stack([v,acc,state[:,7],-K*state[:,6]])

    def integrate(self,a,v,steps,record=False):
        state=np.column_stack([a,v,np.zeros(len(v)),np.ones(len(v))]);path=[state.copy()] if record else []
        h=1/steps
        for i in range(steps):
            f=self.rhs(state);g=self.rhs(state+.5*h*f);j=self.rhs(state+.5*h*g);k=self.rhs(state+h*j)
            state=state+h/6*(f+2*g+2*j+k);state[:,:3]=unit(state[:,:3])
            state[:,3:6]-=state[:,:3]*np.sum(state[:,:3]*state[:,3:6],axis=1)[:,None]
            if record:path.append(state.copy())
        return np.array(path) if record else state

    def shoot(self,a,b,steps,max_iter=8):
        c=np.clip(np.sum(a*b,axis=1),-1.,1.);ang=np.arccos(c)
        initial=(b-a*c[:,None])*(ang/np.maximum(np.sin(ang),1e-12))[:,None]
        a_frame=tangent(a);b_frame=tangent(b)
        vel=initial.copy();count=0;err=np.full(len(a),np.inf)
        for outer in range(max_iter):
            ids=np.flatnonzero(err>3e-10)
            if not len(ids):break
            z=vel[ids];delta=2.e-6
            v=np.concatenate([z,z+delta*a_frame[ids,:,0],z+delta*a_frame[ids,:,1]])
            end=self.integrate(np.tile(a[ids],(3,1)),v,steps)[:,:3].reshape(3,len(ids),3)
            diff=end[0]-b[ids];err[ids]=np.linalg.norm(diff,axis=1)
            base=np.einsum('ndi,nd->ni',b_frame[ids],diff)
            D=np.einsum('ndi,mnd->nim',b_frame[ids],(end[1:]-end[0])/delta)
            active=err[ids]>3e-10
            if not active.any():break
            use=ids[active];P=D[active]
            # Damping prevents a single near-cut address from invalidating the remaining rays.
            U,sv,Vt=np.linalg.svd(P)
            increment=np.einsum('nij,nj->ni',Vt.transpose(0,2,1),
                             np.einsum('nij,nj->ni',U.transpose(0,2,1),-base[active])/np.maximum(sv,.12))
            v3=np.einsum('ndi,ni->nd',a_frame[use],increment)
            v3*=np.minimum(1.,.20/np.maximum(np.linalg.norm(v3,axis=1),1e-30))[:,None]
            vel[use]+=v3;count+=len(use)
        path=self.integrate(a,vel,steps,True)
        err=np.linalg.norm(path[-1,:,:3]-b,axis=1)
        return path,err

    def length(self,path):
        v=self.differential(path[0,:,:3],path[0,:,3:6],False)[0]
        return np.linalg.norm(v,axis=1)
