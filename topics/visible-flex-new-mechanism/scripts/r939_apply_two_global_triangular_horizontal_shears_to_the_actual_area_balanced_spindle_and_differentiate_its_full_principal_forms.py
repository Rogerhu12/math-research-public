"""Two global triangular horizontal shears with exact physical tangent and normal-curvature differentials."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import eigh
from scipy.optimize import linprog
import r939_translate_the_complete_nonround_hard_cap_by_a_smooth_area_calibrated_height_on_the_true_continuous_horizontal_spindle_motion as balanced


def basis(x,grid,depth=2):
    t=np.r_[[grid[0]]*5,grid,[grid[-1]]*5];spl=BSpline(t,np.eye(len(t)-6),5,extrapolate=False)
    valid=(x>grid[0])&(x<grid[-1]);rows=[]
    for order in range(depth+1):
        b=np.zeros((len(x),len(t)-6));b[valid]=spl(x[valid],order);rows.append(b[:,3:-3])
    return rows


def chart(F,i):
    return F['X'][:,i],F['T'][:,:,i],F['acc'][:,:,:,i]


def sumjet(a,b):
    return tuple(x+y for x,y in zip(a,b))


class Tensor:
    def __init__(self,z,h,grid,span):
        self.z,self.h=z,h;self.Bz=basis(z[0],grid);self.Bh=basis(h[0],span,3)

    def val(self,C,i,j):
        return np.einsum('nk,kl,nl->n',self.Bz[i],C,self.Bh[j],optimize=True)

    def jet(self,C,shift=0):
        def v(i,j):return self.val(C,i,j+shift)
        z,dz,ddz=self.z;h,dh,ddh=self.h
        f=v(0,0);fz=v(1,0);fh=v(0,1)
        df=fz[:,None]*dz+fh[:,None]*dh
        ddf=(fz[:,None,None]*ddz+fh[:,None,None]*ddh+v(2,0)[:,None,None]*dz[:,:,None]*dz[:,None,:]
             +v(1,1)[:,None,None]*(dz[:,:,None]*dh[:,None,:]+dh[:,:,None]*dz[:,None,:])
             +v(0,2)[:,None,None]*dh[:,:,None]*dh[:,None,:])
        return f,df,ddf

    def pull(self,f,df):
        """Total derivative for the cost f delta(basis)+df_i delta(basis)_i."""
        dz,dh=self.z[1],self.h[1]
        def co(w,i,j):
            return self.Bz[i].T@(w[:,None]*self.Bh[j])
        return co(f,0,0)+co(np.einsum('ni,ni->n',df,dz),1,0)+co(np.einsum('ni,ni->n',df,dh),0,1)

    def local(self,j,v):
        z,tz,az=self.z;h,th,ah=self.h
        def b(i,k):return np.outer(self.Bz[i][j],self.Bh[k][j])
        f=b(0,0);fz=b(1,0);fh=b(0,1)
        df=tz[j,:,None,None]*fz+th[j,:,None,None]*fh
        w=v@tz[j];u=v@th[j]
        dd=(v@az[j]@v)*fz+(v@ah[j]@v)*fh+w*w*b(2,0)+2*w*u*b(1,1)+u*u*b(0,2)
        return f,df,dd


class Shear:
    def __init__(self,F,C,grid,span):
        # Tangential components of a supplied Hessian are used on full-material calls.
        # The retained normal Hessian suffices for I, II, and every ambient shape variation.
        if 'acc' not in F:F=dict(F,acc=-F['II'][:,:,:,None]*F['N'][:,None,None,:])
        self.F=F
        c,d=C
        x=chart(F,0);y=chart(F,1);z=chart(F,2)
        self.first=Tensor(z,y,grid,span)
        x1=sumjet(x,self.first.jet(c))
        self.second=Tensor(z,x1,grid,span)
        y1=sumjet(y,self.second.jet(d))
        self.Vx=self.second.jet(d,1)
        self.Y=balanced.cap.form(dict(X=np.column_stack((x1[0],y1[0],z[0])),
             T=np.stack((x1[1],y1[1],z[1]),axis=2),acc=np.stack((x1[2],y1[2],z[2]),axis=3)),F)

    def pull(self,S):
        v,dv,_=self.Vx
        first=self.first.pull(np.einsum('ni,ni->n',S[:,:,1],dv),S[:,:,0]+v[:,None]*S[:,:,1])
        second=self.second.pull(np.zeros(len(v)),S[:,:,1])
        return np.stack((first,second))

    def local(self,j,v):
        f,df,dd=self.first.local(j,v);_,dv,ddv=self.second.local(j,v)
        g,gx,gxx=self.Vx
        # (parameter family, coordinate, direction of material differentiation, coefficient 1, coefficient 2)
        dT=np.zeros((2,3,2,*f.shape));dH=np.zeros((2,3,*f.shape))
        dT[0,0]=df;dT[0,1]=g[j]*df+gx[j,:,None,None]*f;dT[1,1]=dv
        dH[0,0]=dd;dH[0,1]=g[j]*dd+2*(v@gx[j])*np.einsum('i,ikl->kl',v,df)+(v@gxx[j]@v)*f
        dH[1,1]=ddv
        return dT,dH

    def bend(self,Y,j,k):
        v=Y['V'][j,:,k];K=Y['K'][j,k];N=Y['N'][j]
        dT,dH=self.local(j,v)
        T=Y['T'][j];vv=T.T@v
        A=np.einsum('i,j,ijc->c',v,v,Y['acc'][j])
        dual=Y['inv'][j]@(T@A)
        first=N[:,None]*dual[None,:]-2*K*vv[:,None]*v[None,:]
        return np.einsum('ci,pciab->pab',first,dT)-np.einsum('c,pcab->pab',N,dH)

    def metric(self,Y,j,v):
        dT,_=self.local(j,v)
        return 2*np.einsum('c,i,pciab->pab',v@Y['T'][j],v,dT)


def transform_vertical(F,amp,lo,hi):
    """A true Cartesian two-jet, even when its input tangent acceleration uses an auxiliary chart."""
    x,y,z=balanced.cap.coordinates(F);w=balanced.cap.gate(z,lo,hi)[0]
    Y=balanced.cap.form(balanced.cap.unpack((x,y,z+amp*w)),F)
    Y['G']=Y['I'];Y['inv']=np.linalg.inv(Y['G'])
    L=np.linalg.inv(np.linalg.cholesky(Y['G']))
    k,Q=np.linalg.eigh(L@Y['II']@L.transpose(0,2,1))
    Y['V']=L.transpose(0,2,1)@Q
    return Y


def height_bend(Y,j,k,dT,dA):
    v=Y['V'][j,:,k];T=Y['T'][j];N=Y['N'][j];kap=Y['K'][j,k]
    A=np.einsum('i,j,ijc->c',v,v,Y['acc'][j])
    c=Y['inv'][j]@(T@A)
    return N[2]*(c@dT[j]-v@dA[j]@v)-2*kap*(v@T[:,2])*(v@dT[j])


def schedule(s):return np.array([s,4*s*(1-s)])
