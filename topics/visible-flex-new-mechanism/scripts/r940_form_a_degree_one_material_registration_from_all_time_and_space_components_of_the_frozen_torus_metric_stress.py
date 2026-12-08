"""A periodic material field from projected true spectral stresses on a torus."""
import numpy as np

class PeriodicField:
    def __init__(self,marks,modes=(8,5,8),space=(.075,.10),temporal=.13):
        self.marks=np.asarray(marks,float)
        k,l,n=modes
        positive=[(a,b) for a in range(k+1) for b in range(-l,l+1) if a>0 or b>0]
        self.k=2*np.pi*np.repeat(np.array(positive,float),2,axis=0)
        self.time=np.arange(n+1)*np.pi/.7
        self.sine=np.tile(np.array([False,True]),len(positive))
        self.weight=(1+np.sum((self.k*np.asarray(space))**2,axis=1))**(-2.5)
        self.tweight=(1+(self.time*temporal)**2)**(-1.5)
        x=2*np.pi*self.marks
        circle=np.stack((np.cos(x),np.sin(x)),axis=2)
        delta=circle[0]-circle[1];length=np.sum(delta*delta,axis=1)
        self.axis=int(np.argmax(length));self.v=delta[self.axis]/length[self.axis]
        self.vb=circle[1,self.axis];self.diff,self.bbase=self.mark_values()
        self.control=np.zeros((n+1,len(self.k),2))
    def mark_values(self):
        phases=self.marks@self.k.T
        m=np.where(self.sine,np.sin(phases),np.cos(phases))
        return m[0]-m[1],m[1]
    def factors(self,x):
        x=np.asarray(x);ang=x@self.k.T;s=np.sin(ang);c=np.cos(ang)
        f=np.where(self.sine,s,c);p=np.where(self.sine,c,-s)
        z=2*np.pi*x[:,self.axis];cz=np.column_stack((np.cos(z),np.sin(z)))
        sc=(cz-self.vb)@self.v
        dsc=2*np.pi*(np.column_stack((-cz[:,1],cz[:,0]))@self.v)
        ddsc=-(2*np.pi)**2*(cz@self.v)
        value=f-self.bbase-sc[:,None]*self.diff
        first=[p*self.k[None,:,j] for j in (0,1)]
        first[self.axis]-=dsc[:,None]*self.diff
        second=[]
        for a,b in ((0,0),(0,1),(1,1)):
            h=-f*self.k[None,:,a]*self.k[None,:,b]
            if a==self.axis and b==self.axis:h-=ddsc[:,None]*self.diff
            second.append(h)
        return value,first,second
    def evaluate(self,h,x):
        f,g,dd=self.factors(x);coef=np.cos(float(h)*self.time)@self.control.reshape(len(self.time),-1)
        coef=coef.reshape(-1,2)
        return f@coef,np.stack([v@coef for v in g],axis=1),np.stack([v@coef for v in dd],axis=1)
    def full_bounds(self):
        n=np.linalg.norm(self.control,axis=2);ka=np.linalg.norm(self.k,axis=1)
        c=abs(self.diff)*np.linalg.norm(self.v)
        g=ka+2*np.pi*c;H=np.sum(n*(ka**2+(2*np.pi)**2*c))
        G=np.sum(n*g);T=np.sum(self.time[:,None]*n*g)
        return dict(L=float(G),H=float(H),Td=float(T),displacement=float(np.sum(n*(2+2*c))))
    def source(self,x,hs,W,H,beta=85.):
        # T has the registered material tangent rows; no world normal
        # derivatives are used. First form the smooth absolute log stresses.
        T=W[:,:,1:3];G=T@T.swapaxes(-1,-2)
        L=np.linalg.inv(np.linalg.cholesky(H))
        lam,U=np.linalg.eigh(L[None]@G@L[None].swapaxes(-1,-2))
        ray=L[None].swapaxes(-1,-2)@U
        z=beta*np.log(lam);s=np.max(abs(z));u=np.exp(z-s);v=np.exp(-z-s);weights=(u-v)/(u+v).sum()
        S=(ray*(weights/lam)[:,:,None,:])@ray.swapaxes(-1,-2)
        A=2*S@G
        V=W[:,:,[3,4,4,5]].reshape(*T.shape[:2],2,2,3)
        shape=2*(S@T)
        B=np.einsum('tpid,tpijd->tpj',shape,V)
        # Use spatial blocks so the material basis is independent of the
        # derivative load tensor and the actual signed stress remains intact.
        load=np.zeros_like(self.control);time=np.cos(np.asarray(hs)[:,None]*self.time)
        for k in range(0,len(x),256):
            sl=slice(k,k+256)
            vals,grad,_=self.factors(x[sl])
            z=np.einsum('pj,tpa->tja',vals,B[:,sl])
            for i in (0,1):z+=np.einsum('pj,tpa->tja',grad[i],A[:,sl,i])
            load+=np.einsum('tm,tja->mja',time,z)
        self.control=-load*self.weight[None,:,None]*self.tweight[:,None,None]
        before=self.full_bounds();den=max(1e-12,before['L'])
        self.control/=den
        return dict(signed_first_work=float(np.sum(load*self.control)),raw=before,
            normalized=self.full_bounds(),beta=beta,control_count=int(self.control.size),
            target_phase_count=len(hs),spatial_sources=len(x))
    def mapped(self,h,x,amplitude):
        u,J,S=self.evaluate(h,x)
        return (x+amplitude*u)%1,np.eye(2)+amplitude*J,amplitude*S
