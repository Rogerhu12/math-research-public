"""Full nonconvex parallel bodies with two hard circular disks, two rounded wedge cuts and one elongated front."""
import numpy as np
from scipy.special import betainc,logsumexp

H=1.435; ROOT=np.sqrt(2.); RHO=.47; A=1.003; B=1.006
O=np.array([-.20,0.,0.]); I=np.eye(3); EZ=I[2]; EY=I[1]; TWO=2*np.pi
NORTH=np.array([1.,0.,1.])/ROOT; SOUTH=np.array([1.,0.,-1.])/ROOT
TIP_RADIUS=.07; RC=1.05; XSTART=.386; FILTER=.004
XC=XSTART+RC/ROOT; ZC=H-ROOT*RHO-XSTART+RC/ROOT
ETA=.0007; TAU=.00075; PAD=.010
EX=I[0]

def dot(a,b):
    return np.sum(a*b,axis=-1)

def fan(lats,az):
    h=np.linspace(-np.pi/2,np.pi/2,lats+1)[1:-1]
    u=np.arange(az)*TWO/az
    c,t=np.meshgrid(h,u,indexing='ij')
    return np.vstack((EZ,-EZ,np.stack((np.cos(c)*np.cos(t),np.cos(c)*np.sin(t),np.sin(c)),axis=-1).reshape(-1,3)))

def wedge(X,side,level):
    # Translate the 90/135-degree upper quadrant tangentially to the sloping polar plane.
    dx=X[:,0]-XC; dz=side*X[:,2]-ZC
    cuts=np.column_stack((np.zeros(len(X))-FILTER,dx,(dx-dz)/2,-dz,np.zeros(len(X))+FILTER))
    order=np.argsort(cuts,axis=1)
    split=np.take_along_axis(np.clip(cuts,-FILTER,FILTER),order,axis=1)
    s=(1+split/FILTER)/2
    m0=betainc(4,4,s)
    m1=FILTER*(betainc(5,4,s)-m0)
    m2=FILTER**2*((10/9)*betainc(6,4,s)-2*betainc(5,4,s)+m0)
    w,a,b=[np.diff(v,axis=1) for v in (m0,m1,m2)]
    t=(split[:,1:]+split[:,:-1])/2
    x=dx[:,None]-t; z=dz[:,None]+t
    flat=(x>=0)&(z<0); slope=(x-z<=0)&(x+z<0); vertex=(x<0)&(x-z>0)
    X1=dx[:,None];Z1=dz[:,None];v=(X1+Z1)/2
    dd=np.sum(flat*(w*Z1**2+2*Z1*a+b)+slope*(2*w*v*v)+vertex*(w*(X1**2+Z1**2)+2*(Z1-X1)*a+2*b),axis=1)
    val=(RC**2-dd)/(2*RC)
    if not level:return val
    gx=-np.sum(slope*w*v+vertex*(w*X1-a),axis=1)/RC
    gz=-side*np.sum(slope*w*v+(flat|vertex)*(w*Z1+a),axis=1)/RC
    gr=np.column_stack((gx,np.zeros_like(gx),gz))
    if level==1:return val,gr
    P=np.zeros((len(X),3,3))
    P[:,0,0]=-np.sum(w*(slope/2+vertex),axis=1)/RC
    P[:,2,2]=-np.sum(w*(slope/2+vertex+flat),axis=1)/RC
    P[:,2,0]=P[:,0,2]=-side*np.sum(w*slope,axis=1)/(2*RC)
    if level==2:return val,gr,P
    # Differentiate the endpoint masses of the fixed Hessians on the wedge regions.
    dg=np.array([[0.,0.,0.],[1.,0.,0.],[.5,0.,-side*.5],[0.,0.,-side],[0.,0.,0.]])
    movable=np.take_along_axis((abs(cuts)<FILTER),order,axis=1)
    pdf=140*s**3*(1-s)**3/(2*FILTER)
    dm=np.diff((pdf*movable)[:,:,None]*dg[order],axis=1)
    T=np.zeros((len(X),3,3,3))
    T[:,0,0]=-np.sum(dm*(slope/2+vertex)[:,:,None],axis=1)/RC
    T[:,2,2]=-np.sum(dm*(slope/2+vertex+flat)[:,:,None],axis=1)/RC
    T[:,2,0]=T[:,0,2]=-side*np.sum(dm*slope[:,:,None],axis=1)/(2*RC)
    return val,gr,P,T

def maximum(U,V,level):
    a=U[0] if level else U;b=V[0] if level else V;x=(a-b)/ETA
    z=np.clip((1+x)/2,0,1);c=betainc(5,5,z)
    f=np.where(x>=1,a,np.where(x<=-1,b+0.,b+ETA*((1+x)*c-betainc(6,5,z))))
    if not level:return f
    d=U[1]-V[1];g=V[1]+c[:,None]*d
    if level==1:return f,g
    p=(315/256)/ETA*(1-np.clip(x,-1,1)**2)**4
    dh=U[2]-V[2]
    h=V[2]+c[:,None,None]*dh+p[:,None,None]*d[:,:,None]*d[:,None,:]
    if level==2:return f,g,h
    q=-8*(315/256)*np.clip(x,-1,1)*(1-np.clip(x,-1,1)**2)**3/ETA**2
    outer=d[:,:,None,None]*dh[:,None,:,:]
    t=V[3]+c[:,None,None,None]*(U[3]-V[3])+p[:,None,None,None]*(outer+outer.swapaxes(1,2)+outer.swapaxes(1,3))
    return f,g,h,t+q[:,None,None,None]*d[:,:,None,None]*d[:,None,:,None]*d[:,None,None,:]

class Body:
    def __init__(self,tip,wings=()):
        self.tip=tip
        self.nu=fan(32,64)
        h=[]
        for sign,n in ((1,NORTH),(-1,SOUTH)):
            R=sign*H*EZ-RHO*n
            h.append(self.nu@R+B*np.sqrt(np.maximum(0.,1-(self.nu@n)**2)))
        h.append(tip*self.nu[:,0]+TIP_RADIUS)
        for x,y,radius in wings:
            h.append(x*self.nu[:,0]+y*np.abs(self.nu[:,1])+radius)
        self.support=np.max(h,axis=0)+PAD
        self.offset=(O@self.nu.T-self.support)
    def cage(self,X,level):
        scores=(X@self.nu.T-self.support)/TAU
        ls=logsumexp(scores,axis=1)
        if not level:return TAU*ls
        wt=np.exp(scores-ls[:,None]);g=wt@self.nu
        if level==1:return TAU*ls,g
        tensor=(wt@(self.nu[:,:,None]*self.nu[:,None,:]).reshape(-1,9)).reshape(-1,3,3)
        h=(tensor-g[:,:,None]*g[:,None,:])/TAU
        if level==2:return TAU*ls,g,h
        t=np.empty((len(X),3,3,3))
        for j in range(len(X)):
            d=self.nu-g[j];t[j]=np.einsum("i,ia,ib,ic->abc",wt[j],d,d,d,optimize=True)/TAU**2
        return TAU*ls,g,h,t
    def field(self,X,level):
        return maximum(self.cage(X,level),maximum(wedge(X,1,level),wedge(X,-1,level),level),level)
    def ray(self,d):
        # First bound the convex cage radially through its full support table; then use
        # bracketed steps and all defining functions on only the true active supports.
        proj=d@self.nu.T
        rr=np.min(np.divide(-self.offset,proj,out=np.full_like(proj,np.inf),where=proj>0),axis=1)
        lo=np.zeros_like(rr);hi=rr+.00001
        # Scores of a fixed plane are affine along a ray. On [0,hi], supports more
        # than 80 temperatures below zero at both ends cannot materially affect a zero.
        end=self.offset+proj*hi[:,None]
        keep=np.where(np.max(np.maximum(end,self.offset),axis=0)>-100*TAU)[0]
        v=proj[:,keep];origin=self.offset[keep]
        for _ in range(40):
            r=(lo+hi)/2; q=O+r[:,None]*d
            cv=TAU*logsumexp((origin+r[:,None]*v)/TAU,axis=1)
            if not keep.size:cv=np.full_like(r,-1.)
            inside=maximum(cv,maximum(wedge(q,1,0),wedge(q,-1,0),0),0)<0
            lo=np.where(inside,r,lo);hi=np.where(inside,hi,r)
        Y=O+((lo+hi)/2)[:,None]*d
        residual,G,Hf=self.field(Y,2);length=np.linalg.norm(G,axis=1);N=G/length[:,None]
        axis=np.broadcast_to(EZ,N.shape).copy();axis[abs(N[:,2])>.8]=EY
        e=np.cross(axis,N);e/=np.linalg.norm(e,axis=1)[:,None];E=np.stack((e,np.cross(N,e)),axis=-1)
        S=np.swapaxes(E,1,2)@Hf@E/length[:,None,None];k=np.linalg.eigvalsh(S)
        return Y+RHO*N,N,k/(1+RHO*k),np.column_stack((abs(residual),dot(G,d),length,k[:,0],k[:,1]))

def hard_distance(X,n,sign):
    Y=X-sign*H*EZ;v=Y@n
    return np.hypot(v,np.linalg.norm(Y-v[:,None]*n,axis=1)-A)
