"""Concave and convex finite bounds for a moving conformal pole and a simultaneously moving physical surface."""
import numpy as np


def quat_product_part(x,b):
    return np.concatenate((1-np.einsum('ni,i->n',x,b)[:,None],np.cross(b[None],x)),axis=1)


class PoleWindow:
    def __init__(self,x,b,eta):
        self.x=x;self.b=b;self.eta=float(eta)
        self.base=quat_product_part(x,b);self.norm=np.linalg.norm(self.base,axis=1);self.w=self.norm**2
        if self.eta<=0 or self.norm.min()<=0:raise ArithmeticError('uncertified old conformal pole')

    def affine_adjoint(self,p):
        t=p[:,:1];v=p[:,1:]
        return -t*self.b+np.cross(v,self.b),-t*self.x+np.cross(self.x,v)

    def bounds(self,dx,db):
        lin=self.base.copy();lin[:,0]-=dx@self.b+self.x@db
        lin[:,1:]+=np.cross(self.b,dx)+np.cross(db,self.x)
        size=np.linalg.norm(lin,axis=1)
        rem=.5*(self.eta*(db@db)+np.sum(dx**2,axis=1)/self.eta)
        # The minimum-norm subgradient at a zero affine quaternion is valid.
        unit=lin/np.maximum(size,1e-300)[:,None];gx,gb=self.affine_adjoint(unit)
        upper=(size+rem)**2
        uX=2*(size+rem)[:,None]*(gx+dx/self.eta)
        uB=2*(size+rem)[:,None]*(gb+self.eta*db)
        lower=2*np.sum(self.base*lin,axis=1)-self.w-2*self.norm*rem
        gx,gb=self.affine_adjoint(self.base)
        lX=2*gx-2*self.norm[:,None]*dx/self.eta
        lB=2*gb-2*self.norm[:,None]*self.eta*db
        actual=np.sum(quat_product_part(self.x+dx,self.b+db)**2,axis=1)
        return lower,upper,lX,lB,uX,uB,actual


class JointPoleArea:
    def __init__(self,F,modes,base,eta):
        from finite_conformal_gram_and_area_window import AreaWindow
        self.raw=AreaWindow(F,modes,base)
        self.pole=PoleWindow(F[:,0],base,eta)

    def rows(self,c,delta):
        raw=self.raw;z=c[:-3].reshape(-1,3);db=c[-3:];dx=raw.Xbasis@z
        v,w,vX,vB,wX,wB,wactual=self.pole.bounds(dx,db)
        U=raw.D@z;A=U@raw.frame.swapaxes(1,2)
        p=(A[:,0,0]-A[:,1,1])/2;q=(A[:,0,1]+A[:,1,0])/2
        j=raw.area*(1+np.trace(A,axis1=1,axis2=2)-p*p-q*q)
        up=raw.area*.5*np.sum((raw.frame+U)**2,axis=(1,2))
        Dj=np.zeros_like(A);Dj[:,0,0]=1-p;Dj[:,1,1]=1+p;Dj[:,0,1]=Dj[:,1,0]=-q
        re=j/raw.area;vr=v/raw.w;rows=[]
        if min(re.min(),vr.min())<=1e-7:
            for i in np.argsort(vr)[:8]:
                d=-np.r_[(raw.Xbasis[i,:,None]*vX[i]).ravel(),vB[i]]/raw.w[i]
                rows.append((d,1e-7-vr[i],None))
            for i in np.argsort(re)[:8]:
                d=-np.r_[(raw.D[i].T@Dj[i]@raw.frame[i]).ravel(),np.zeros(3)]
                rows.append((d,1e-7-re[i],None))
            return rows,None
        e=raw.u;lower=2*e-e*e*w*w/j;upper=.5*((up/v)**2/raw.area+raw.area/v**2)
        fw=-2*e*e*w/j;fv=-(up*up/raw.area+raw.area)/v**3
        dL=(raw.area*e*e*w*w/(j*j))[:,None,None]*(Dj@raw.frame)
        dU=(up/v**2)[:,None,None]*(raw.frame+U)
        gl=np.r_[raw.gradients(dL,fw[:,None]*wX,np.ones(len(w))),(fw[:,None]*wB).mean(axis=0)]
        gu=np.r_[raw.gradients(dU,fv[:,None]*vX,np.ones(len(w))),(fv[:,None]*vB).mean(axis=0)]
        actualT=raw.T+raw.Tbasis@z
        area=np.mean(np.linalg.norm(np.cross(actualT[:,0],actualT[:,1]),axis=1)/wactual**2)
        bounds=np.array([lower.mean(),area,upper.mean()])
        return [(-gl/raw.mean,1-delta-bounds[0]/raw.mean,None),
                (gu/raw.mean,bounds[2]/raw.mean-1-delta,None)],bounds


class JointPolePhysicalWindow:
    def __init__(self,section,astar,epsilon,delta,eta=2.):
        self.delta=delta
        self.area=JointPoleArea(section.parts[1],section.shapes[1],section.pole,eta)
        n=section.n;Z=section.parts[0][:n];M=section.shapes[0][:n]
        self.pole=PoleWindow(Z[:,0],section.pole,eta);self.Xbasis=M[:,0]
        self.Z=section.L@section.J[:n]@Z[:,1:3];self.B=section.L@section.J[:n]@M[:,1:3]
        L,_,R=np.linalg.svd(self.Z,full_matrices=False);self.Q=R.swapaxes(1,2)@L.swapaxes(1,2)
        self.u=np.sqrt((1+epsilon)*(1-delta)*self.area.raw.mean/astar)
        self.l=np.sqrt((1-epsilon)*(1+delta)*self.area.raw.mean/astar)

    def rows(self,c):
        rows,est=self.area.rows(c,self.delta)
        if est is None:return rows
        z=c[:-3].reshape(-1,3);db=c[-3:];X=self.Xbasis@z;T=self.Z+self.B@z
        v,w,vX,vB,wX,wB,_=self.pole.bounds(X,db)
        L,sv,R=np.linalg.svd(T,full_matrices=False);S=T@self.Q
        ev,U=np.linalg.eigh((S+S.swapaxes(1,2))/2)
        values=(sv[:,0]-self.u*v,self.l*w-ev[:,0])
        for k,a in enumerate(values):
            for i in np.argsort(a)[-16:]:
                if k==0:
                    g=(L[i,:,0]@self.B[i])[:,None]*R[i,0]-self.u*self.Xbasis[i,:,None]*vX[i]
                    gb=-self.u*vB[i]
                else:
                    e=U[i,:,0]
                    g=self.l*self.Xbasis[i,:,None]*wX[i]-(e@self.B[i])[:,None]*(self.Q[i]@e)
                    gb=self.l*wB[i]
                rows.append((np.r_[g.ravel(),gb]/self.pole.w[i],a[i]/self.pole.w[i],None))
        return rows

    def check(self,c):
        d=np.cos(np.arange(len(c))*.49)*.017;d[-3:]=[.021,-.013,.015];h=2.**-15
        v,b=self.area.rows(c,self.delta);plus=self.area.rows(c+h*d,self.delta)[0];minus=self.area.rows(c-h*d,self.delta)[0]
        if b is None:raise ArithmeticError('area check outside positive branch')
        err=max(abs((p[1]-m[1])/(2*h)-r[0]@d) for p,m,r in zip(plus,minus,v))
        slack=min(b[1]-b[0],b[2]-b[1])
        if err>3e-7 or slack< -3e-10*self.area.raw.mean:raise ArithmeticError(('joint moved pole and world area',err,slack))
        return [float(err),float(slack),b.tolist()]
