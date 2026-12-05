"""Restore the true native shoulder past the narrow lower focal layer and optimize one positive height interpolation."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r939_apply_a_genuine_height_dependent_rotation_and_linear_horizontal_deformation_to_the_registered_spindle_sphere_with_all_cartesian_derivatives as phys

class ShoulderJoin:
    def __init__(self,world,lo,hi,knots):
        self.world=world;self.orig=world.support;self.donor=world.p.left;self.lo=lo;self.hi=hi
        k=np.r_[np.full(6,lo),lo+(hi-lo)*np.asarray(knots),np.full(6,hi)]
        self.b=BSpline(k,np.eye(len(k)-6),5);self.c=np.linspace(0,1,len(k)-6)
        self.c[:3]=0.;self.c[-3:]=1.
    def basis(self,z):
        t=np.clip(z,self.lo,self.hi)
        return np.stack([self.b(t,nu=d) for d in range(3)])
    @staticmethod
    def mix(H,D,values):
        # H is the old bridge; D is the true new donor at the same actual height and normal angle.
        w,d,dd=values;diff=H-D;h,p,k,u,b,rho=diff
        return D+np.stack((w*h,w*p+d*h,w*k+2*d*p+dd*h,w*u,w*b+d*u,w*rho))
    def support(self,z,u):
        out=np.empty((6,len(z)));left=z<=self.lo;right=z>=self.hi;mid=~(left|right)
        if np.any(left):out[:,left]=self.donor.section(z[left],u[left])
        if np.any(right):out[:,right]=self.orig(z[right],u[right])
        if np.any(mid):
            H=self.orig(z[mid],u[mid]);D=self.donor.section(z[mid],u[mid])
            out[:,mid]=self.mix(H,D,self.basis(z[mid])@self.c)
        return out

def spatial(H,z,angle):
    h,p,k,v,b,r=H;n=np.c_[np.cos(angle),np.sin(angle),0*z];t=np.c_[-n[:,1],n[:,0],0*z]
    a=np.hypot(1,p);N=n/a[:,None];N[:,2]=-p/a
    X=h[:,None]*n+v[:,None]*t;X[:,2]=z
    P=p[:,None]*n+b[:,None]*t;P[:,2]=1.
    T=np.stack((P,r[:,None]*t),axis=1)
    II=np.zeros((len(z),2,2));II[:,0,0]=-k/a;II[:,1,1]=r/a
    # The tangential part of the old coordinate Hessian maps into the new tangent plane.
    # This normal representative suffices for the transformed II, independent of third support derivatives.
    return dict(X=X,T=T,N=N,acc=-II[:,:,:,None]*N[:,None,None,:])

def tables(join,nz,nu,phase):
    p=join.world.p
    z=np.unique(np.clip(np.r_[np.linspace(.045,join.hi+.006,nz),
             p.lo+np.linspace(-.001,.018,37), [.058999,.05916,.05936,.07636]],.045,join.hi+.006))
    u=np.r_[0,np.pi/2,(np.arange(nu)+phase)*2*np.pi/nu];z,u=np.meshgrid(z,u,indexing='ij');z=z.ravel();u=u.ravel()
    D=[];H=[]
    for k in range(0,len(z),700):
        s=slice(k,k+700);D.append(join.donor.section(z[s],u[s]));H.append(join.orig(z[s],u[s]))
    return z,u,np.concatenate(H,axis=1),np.concatenate(D,axis=1),join.basis(z)

def from_data(repo,c,tab,affine,yaw):
    z,u,H,D,B=repo
    S=ShoulderJoin.mix(H,D,B@c);Y=phys.move(spatial(S,z,u),tab,affine,yaw)
    return Y,S

def fit(join,data,affineheight,affine,yaw,opt):
    tab=affineheight.table(data[0]);indices=np.arange(3,len(join.c)-3);start=join.c.copy();hist=[]
    for it in range(opt['iterations']):
        V,S=from_data(data,join.c,tab,affine,yaw);peak=np.max(abs(V['K']))
        selected=np.argsort(-np.max(abs(V['K']),axis=1))[:850]
        ids=np.unique(np.r_[selected,np.arange(0,len(S[0]),13)]);z,u,H,D,B=data
        blk=(z[ids],u[ids],H[:,ids],D[:,ids],B[:,ids]);st=(tab[0][:,ids],tab[1][:,ids])
        currents=V['K'][ids];jac=[]
        for j in indices:
            v=join.c.copy();v[j]+=1.e-5
            p,_=from_data(blk,v,st,affine,yaw);v[j]-=2.e-5;m,_=from_data(blk,v,st,affine,yaw)
            jac.append((p['K']-m['K'])/2.e-5)
        J=np.stack(jac,axis=-1).reshape(-1,len(indices));I=np.eye(len(join.c));mon=np.diff(I,axis=0)
        A=np.r_[np.c_[J,-np.ones(len(J))],np.c_[-J,-np.ones(len(J))],np.c_[-mon[:,indices],np.zeros(len(mon))]]
        b=np.r_[-currents.ravel(),currents.ravel(),mon@join.c]
        lo=np.maximum(-opt['trust'],-join.c[indices]);hi=np.minimum(opt['trust'],1-join.c[indices])
        sol=linprog(np.r_[0*indices,1.],A_ub=A,b_ub=b,bounds=np.c_[np.r_[lo,0],np.r_[hi,200]],method='highs')
        if not sol.success:hist.append(dict(prior=peak,message=sol.message));break
        c=join.c.copy();best=(peak,0.);tries=[]
        for rate in (1.,.55,.22,.07,.02):
            v=c.copy();v[indices]+=rate*sol.x[:-1];Y,Hnew=from_data(data,v,tab,affine,yaw)
            value=float(np.max(abs(Y['K'])));size=float(np.max(np.linalg.norm(Y['X'],axis=1)))
            valid=np.min(Hnew[5])>0 and size<opt['radius_ceiling']
            tries.append([rate,value,size,bool(valid)])
            if valid:best=min(best,(value,rate))
        hist.append(dict(prior=peak,epigraph=sol.fun,selected=best,attempts=tries))
        join.c[indices]+=best[1]*sol.x[:-1]
        if best[1]==0 or abs(peak-best[0])<2e-6:break
    return hist
