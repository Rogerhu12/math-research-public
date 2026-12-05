"""Positive full sections of a rolling-center body and their true outer metric variations."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r939_construct_two_real_inner_parallel_donor_sections_and_restore_the_outer_surface_and_its_original_material_collar as center

def angular(phi,n,order):
    m=2*np.arange(1,order);weight=2*(1-m/(2*order))
    angles=phi[:,None]-np.pi*np.arange(n)[None,:]/n
    lens=np.ones_like(angles)/n;angle=0*angles;rho=np.ones_like(angles)/n
    for k,w in zip(m,weight):
        co=w*np.cos(k*angles)/n
        rho+=co;lens+=co/(1-k*k);angle-=w*k*np.sin(k*angles)/(n*(1-k*k))
    return lens,angle,rho

class World:
    def __init__(self,pair,cfg):
        self.p=pair;self.r=pair.r;self.t=pair.t;self.opt=cfg;self.na=cfg['angular'];self.order=cfg['order']
        if not 1<self.order<self.na:raise ValueError('Positive angular translates must form a full partition')
        self.lo=pair.lo+.001;self.hi=pair.hi-.001
        self.knots=np.r_[[0.]*6,cfg['knots'],[1.]*6];self.nr=len(self.knots)-12
        self.b=BSpline(self.knots,np.eye(len(self.knots)-6)[:,3:-3],5,extrapolate=False)
        self.n=self.nr*(self.na+1);self.c=np.zeros(self.n)
    def table(self,Z,phi):
        H=self.p.base(Z,phi);k=self.na;M=len(Z)
        t=(Z-self.lo)/(self.hi-self.lo);live=((t>0)&(t<1))[:,None]
        b,d,e=[self.b(np.clip(t,0,1),j)*live/(self.hi-self.lo)**j for j in range(3)]
        a,ap,r=angular(phi,k,self.order)
        Q=np.empty((6,M,self.nr,k+1))
        for i,(rcoef,f) in enumerate(((b,a),(d,a),(e,a),(b,ap),(d,ap),(b,r))):
            Q[i,:,:,:k]=rcoef[:,:,None]*f[:,None,:]
        h,p,kz,hp,m,rho=H
        for i,X in enumerate((b*h[:,None],b*p[:,None]+d*h[:,None],b*kz[:,None]+2*d*p[:,None]+e*h[:,None],
                            b*hp[:,None],b*m[:,None]+d*hp[:,None],b*rho[:,None])):
            Q[i,:,:,k]=-X
        return H,Q.reshape(6,M,self.n)
    def points(self,x,u):
        chart=self.p.chart(x,u+self.t*np.pi/2);Z,phi=chart[:,0]
        J=chart[:,1:].transpose(2,1,0)
        if np.linalg.det(J).min()<=0:raise ArithmeticError('The material height and normal angle cease to be ordered')
        H,B=self.table(Z,phi)
        return dict(Z=Z,phi=phi,J=J,H=H,B=B)
    def read(self,data,c=None,derivative=False):
        c=self.c if c is None else c;Z=data['Z'];phi=data['phi'];J=data['J'];S=data['B']
        H=data['H']+S@c;F=center.outer(H,Z,phi,self.r);U=J@F['T'];F['g']=U@U.transpose(0,2,1)
        if not derivative:return F
        p=H[1];a=np.hypot(1,p);sp=S[1];r=self.r
        qz=F['upper_turn'];qu=H[4]/a**3
        dqz=S[2]/a[:,None]**3-(3*H[2]*p/a**5)[:,None]*sp
        dqu=S[4]/a[:,None]**3-(3*H[4]*p/a**5)[:,None]*sp
        n=np.c_[np.cos(phi),np.sin(phi),0*phi];e=np.c_[-n[:,1],n[:,0],0*phi]
        v=p[:,None]*n;v[:,2]=1.
        def mul(v,s):return v[:,:,None]*s[:,None,:]
        dT=mul(n,(1-r*qz)[:,None]*sp)-r*mul(v,dqz)+mul(e,S[4])
        dU=mul(e,S[5]-(r*p/a**3)[:,None]*sp)-r*mul(v,dqu)-r*mul(n,qu[:,None]*sp)
        dcol=np.einsum('nij,njkd->nikd',J,np.stack((dT,dU),axis=1))
        dg=np.einsum('nikd,njk->nijd',dcol,U);F['dg']=dg+dg.swapaxes(1,2)
        return F

def freeze(w,grid,c0,opt):
    den=w.r;Z=grid['Z'];H=grid['H'];S=grid['B'];base=H+S@c0
    active=np.max(abs(S[0])+abs(S[1])+abs(S[2]),axis=1)>1e-11
    H,S,Z,base=H[:,active],S[:,active],Z[active],base[:,active]
    A=[];B=[];n=w.n
    def add(m,r,grp=-1):
        blocks=np.zeros((len(r),n+4));blocks[:,:n]=m
        if grp>=0:blocks[:,n+grp]=-1.
        A.extend(blocks);B.extend(np.asarray(r))
    p=base[1];low=np.maximum(abs(p)-opt['slope_room'],0)
    take=low>0
    if take.any():add(-np.sign(p[take,None])*S[1,take],np.sign(p[take])*H[1,take]-low[take])
    upper=(1+low**2)**1.5
    add(S[2]/upper[:,None],np.full(len(Z),opt['turn_target'])-H[2]/upper,0)
    add(-S[2]/upper[:,None],opt['negative_limit']+H[2]/upper,1)
    max_h=np.sqrt(np.maximum(.001,(1.798-den)**2-Z*Z))
    add(9*S[0],9*(max_h-H[0]),1)
    if w.t==0:
        slab=(np.abs(np.cos(grid['phi'][active]))<1e-10)
        if slab.any():add(15*S[0,slab],15*(.558-den-H[0,slab]),1)
    # True old end shape and a convex replacement agree exactly on both open collars.
    # All positive angular curvatures remain positive independent of the finite fitting grid.
    idx=np.arange(n).reshape(w.nr,w.na+1)
    for rr in idx:
        for g in rr[:-1]:
            a=np.zeros((1,n));a[0,g]=1.;a[0,rr[-1]]=-3.5;add(a,[0.])
    for sg in (-1,1):
        add(sg*S[0],.035+sg*(base[0]-H[0]),2)
    return A,B,idx

def solve(w,grid,c0,opt,material=None):
    A,B,idx=freeze(w,grid,c0,opt);n=w.n
    if material is not None:
        data,G=material;f=w.read(data,c0,derivative=True)
        l=np.linalg.inv(np.linalg.cholesky(G));ev,q=np.linalg.eigh(l@f['g']@l.transpose(0,2,1));V=l.transpose(0,2,1)@q
        for k,sg in ((0,-1.),(1,1.)):
            log=sg*np.log(np.maximum(1e-15,ev[:,k]));ids=np.argsort(log)[-80:]
            d=sg*np.einsum('ni,nijd,nj->nd',V[ids,:,k],f['dg'][ids],V[ids,:,k])/np.maximum(1e-13,ev[ids,k,None])
            J=np.zeros((len(ids),n+4));J[:,:n]=d;J[:,n+3]=-1.
            A.extend(J);B.extend(d@c0-log[ids])
    bounds=[(0.,3.5)]*n+[(0.,None)]*4
    for i in idx[:,-1]:bounds[i]=(0.,.985)
    costs=np.r_[np.full(n,3e-5),12.,6.,.63,.7 if material is not None else 0.]
    lp=linprog(costs,A_ub=np.asarray(A),b_ub=np.asarray(B),bounds=bounds,method='highs')
    if not lp.success:return None,dict(status=lp.message,rows=len(A))
    return lp.x[:n],dict(status=lp.message,rows=len(A),slack=lp.x[n:].tolist(),cost=lp.fun)
