import numpy as np
from finite_twojet import splines, meridian,m,c,d,k,g

def curvature(sp,y,u,q,geometry=False):
    r,z,ry,zy=meridian(y)
    v=np.where(y<.5,2*np.pi*y,np.pi*(2*y-1))
    fc=np.where(y<.5,c,d);bc=np.where(y<.5,k,0.)
    sv,cv=np.sin(v),np.cos(v)
    ph=np.pi*y**2*(3-2*y)+fc*sv**3+bc*sv**3*cv
    vp=6*np.pi*y*(1-y)+6*np.pi*fc*sv**2*cv+2*np.pi*bc*(3*sv**2*cv**2-sv**4)
    vpp=6*np.pi*(1-2*y)+12*np.pi**2*fc*(2*sv*cv**2-sv**3)+4*np.pi**2*bc*(6*sv*cv**3-10*sv**3*cv)
    l=1+g*(np.hypot(vp,.5)-4); lp=g*vp*vpp/np.hypot(vp,.5)
    ryy=lp*np.sin(ph)+l*vp*np.cos(ph);zyy=lp*np.cos(ph)-l*vp*np.sin(ph)
    def jet(order_y,order_u):
        cf=sp(y,nu=order_y)
        out=np.zeros((len(y),len(u),3))
        if order_u==0:
            r0,z0=((r,z),(ry,zy),(ryy,zyy))[order_y]
            out[:,:,0]=r0[:,None];out[:,:,2]=z0[:,None]
        for i in range(2):
            fq=(i+1)*m
            x=fq*u+order_u*np.pi/2
            phase=q**(i+1)*fq**order_u
            for j,mod in enumerate([np.cos(x),np.sin(x),np.cos(x)]):
                out[:,:,j]+=phase*cf[:,3*i+j,None]*mod
        return out
    def rot(X):return np.stack((-X[:,:,1],X[:,:,0],0*X[:,:,2]),axis=-1)
    x=jet(0,0);vy=jet(1,0);wu=jet(0,1)+rot(x)
    ay=jet(2,0);au=jet(1,1)+rot(vy);bu=jet(0,2)+2*rot(jet(0,1))+rot(rot(x))
    n=np.cross(vy,wu);area=np.linalg.norm(n,axis=-1);n=n/area[:,:,None]
    dot=lambda a,b:np.sum(a*b,axis=-1)
    if geometry==2: return x,n,vy,wu,au
    if geometry: return x,n,vy,wu
    E,F,G=dot(vy,vy),dot(vy,wu),dot(wu,wu)
    A,B,C=dot(n,ay),dot(n,au),dot(n,bu)
    H=(A*G-2*B*F+C*E)/(2*area**2);K=(A*C-B*B)/area**2
    kr=abs(H)+np.sqrt(np.maximum(0,H**2-K))
    loc=np.unravel_index(np.argmax(kr),kr.shape)
    return kr[loc],(y[loc[0]],u[loc[1]]),area.min()
if __name__=='__main__':
    s=splines(256)
    for q in [.0001,.00025,.0004,.00045,.0006]:
        print(q,curvature(s,np.linspace(0,1,601),2*np.pi*np.arange(181)/181,q),flush=True)
