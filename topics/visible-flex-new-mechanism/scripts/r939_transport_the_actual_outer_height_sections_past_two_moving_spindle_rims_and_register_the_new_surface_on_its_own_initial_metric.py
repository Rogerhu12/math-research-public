"""Construct the actual outer surfaces at moved pole poses directly in physical height and horizontal normal angle."""
import numpy as np
import r939_transport_complete_center_surfaces_in_height_and_restore_the_moving_polar_donor_over_a_finite_physical_collar as transport

old=transport.old
w=old.w
J=w.g.Jet

def unary(x,f,df,ddf):
    a=x.a
    return J(f,df*a[1],df*a[2],df*a[3]+ddf*a[1]**2,df*a[4]+ddf*a[1]*a[2],df*a[5]+ddf*a[2]**2)

def root(x):
    y=np.sqrt(x.a[0])
    return unary(x,y,.5/y,-.25/y**3)

def cut(body,phi,r):
    """Actual outer height of a fixed center-height port, with both of its angular derivatives."""
    unique,inv=np.unique(np.mod(phi,2*np.pi),return_inverse=True)
    h,H,S=body.h,body.H,body.S
    cz=H-S*h+(S*h-r)*np.cos(body.q/h+.012)
    ca=np.cos(unique)
    lo=np.sqrt(np.maximum(0.,1-h*h/np.maximum(ca**2,1e-30)));hi=np.ones_like(lo)
    for it in range(54):
        m=(lo+hi)/2;nh2=1-m*m;D=1-nh2*ca*ca
        val=m*(S*h*np.sqrt(np.maximum(0.,1-nh2*ca*ca/(h*h))/D)-r)
        sel=val<cz-H+S*h;lo=np.where(sel,m,lo);hi=np.where(sel,hi,m)
    m=(lo+hi)/2;M=J(m,1.,0.);p=J(unique,0.,1.);a=p.cos();e=(1-M*M)*a*a
    F=M*(S*h*root((1-e/(h*h))/(1-e))-r)-(cz-H+S*h)
    if np.min(F.a[1])<=0 or np.max(abs(F.a[0]))>8e-12:raise ArithmeticError('True spindle normal cut is not a simple verified numerical root')
    m1=-F.a[2]/F.a[1];m2=-(F.a[5]+2*F.a[4]*m1+F.a[3]*m1*m1)/F.a[1]
    return J((cz+r*m)[inv],0.,(r*m1)[inv],0.,0.,(r*m2)[inv])

def support(reader,z,phi):
    h,p,zz,g,b,rho=reader(z.a[0],phi.a[0])
    return w.pull(h,p,g,zz,b,rho-h,z,phi)

def traces(f):
    a=f.a
    return np.stack((a[0],a[1],a[3],a[2],a[4],a[5]+a[0]))

class Bridge(old.change.recover.Bridge):
    def __init__(self,src,opt):
        self.__dict__.update(src.__dict__);self.opt=opt
    def section(self,Z,theta):
        Z,theta=np.broadcast_arrays(Z,theta);U=cut(self.body,theta,self.r)
        h=Z>=U.a[0];v=np.empty((6,len(Z)))
        if h.any():v[:,h]=self.body.sp.section(Z[h],theta[h])
        if h.all():return v
        use=~h;u=J(theta[use],0.,1.);z=J(Z[use],1.,0.);U=J.array(U.a[:,use]);bottom=self.opt['flat_height']
        x=(z-bottom)/(U-bottom);f,f1,f2=transport.axial_weight(x.a[0],self.opt['lock'],self.opt['ramp'])
        W=unary(x,f,f1,f2);parts=[];ans=J(np.zeros(len(f)))
        for frac,source in zip(self.weights,self.parents):
            Ui=cut(source.body,u.a[0],self.r);shift=Ui-U;ZI=z+W*shift
            if np.min(ZI.a[1])<=0:raise ArithmeticError('The actual source height warp reverses')
            ans=ans+frac*support(source.section,ZI,u);parts.append((frac,source,Ui))
        V=traces(ans)
        # A single source with the same h is related by an exact vertical translation on the upper collar.
        if len(parts)>1:
            live=f>0
            if live.any():
                um=J.array(u.a[:,live]);zm=J.array(z.a[:,live]);cutnew=J.array(U.a[:,live]);wm=J.array(W.a[:,live])
                dep=w.stopped_jet(cutnew-zm,self.opt['depth'])
                corr=support(self.body.sp.section,cutnew-dep,um)
                for frac,source,Ui in parts:
                    corr=corr-frac*support(source.body.sp.section,J.array(Ui.a[:,live])-dep,um)
                V[:,live]+=traces(wm*corr)
        v[:,use]=V;return v

def normal_data(A,z,t):
    h,p,k,g,b,rho=A;a=np.hypot(1.,p);co=np.cos(t);si=np.sin(t)
    X=np.stack((h*co-g*si,h*si+g*co,z),axis=-1);N=np.stack((co/a,si/a,-p/a),axis=-1)
    m=-b/a;c=1/(a*rho);q=k/a**3
    S=np.zeros((len(t),2,2));S[:,0,0]=c;S[:,0,1]=S[:,1,0]=m*c;S[:,1,1]=m*m*c-q
    return X,N,np.linalg.eigvalsh(S),q
