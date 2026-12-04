"""A convex height repair and two clamped harmonic material coordinates on one registered wide world."""
from fractions import Fraction as F
import numpy as np
from scipy.linalg import solve
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, vstack
import r938_fit_full_cartesian_wide_harmonics_by_both_moving_normal_contacts_and_a_global_graph_budget as body
from r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants import ORD,Position

def paired(field,x,u):
    x,u=np.broadcast_arrays(x,u);sz=x.shape;xx=x.ravel();uu=u.ravel()
    ans=np.empty((6,len(xx),3));k=field.modes
    for i in range(0,len(xx),144):
        sl=slice(i,i+144);ang=np.exp(1j*uu[sl,None]*k)
        for a in range(3):
            co=(field.re(xx[sl],nu=a)+1j*field.im(xx[sl],nu=a))/float(field.L)**a
            for l,(d,b) in enumerate(ORD):
                if d==a:ans[l,sl]=np.einsum('nkd,nk->nd',co,ang*(1j*k)**b).real
    return ans.reshape((6,)+sz+(3,))


def flatten_derivatives(Y,t,u):
    shape=Y.shape;Y=Y.reshape(6,-1,3);t=t.reshape(6,-1);u=u.reshape(6,-1)
    J=np.stack((t[1:3].T,u[1:3].T),axis=1);C=np.linalg.inv(J)
    A=np.swapaxes(Y[1:3],0,1);F=np.swapaxes(C,1,2)@A
    raw=np.swapaxes(Y[3:6],0,1)-t[3:6].T[:,:,None]*F[:,0,None,:]-u[3:6].T[:,:,None]*F[:,1,None,:]
    H=np.array([C[:,0,i,None]*C[:,0,j,None]*raw[:,0]+(C[:,0,i,None]*C[:,1,j,None]+C[:,1,i,None]*C[:,0,j,None])*raw[:,1]
        +C[:,1,i,None]*C[:,1,j,None]*raw[:,2] for i,j in ((0,0),(0,1),(1,1))])
    return np.concatenate((Y[:1],np.swapaxes(F,0,1),H),axis=0).reshape(shape)


class Labels:
    def __init__(self,space,modes):
        self.s=space;self.L=float(space.X.L);self.modes=np.arange(0,2*modes+1,2);self.n=len(self.modes)*space.nr
    def linear(self,x,u,angle=False):
        k=self.modes+(2 if angle else 0);phase=np.asarray(u)[:,None]*k
        return [((self.s.R(x,nu=a)/self.L**a)[:,:,None]*(k**b*(np.sin if angle else np.cos)(phase+b*np.pi/2))[:,None,:]).reshape(len(x),self.n) for a,b in ORD]
    def jets(self,x,u,c):
        x,u=np.broadcast_arrays(x,u);sh=x.shape;xx=x.ravel();uu=u.ravel();t=np.empty((6,len(xx)));a=t.copy()
        for j in range(0,len(xx),1000):
            sl=slice(j,j+1000)
            t[:,sl]=self.L*np.asarray([d@c[:self.n] for d in self.linear(xx[sl],uu[sl])])
            a[:,sl]=np.asarray([d@c[self.n:] for d in self.linear(xx[sl],uu[sl],True)])
        t[0]+=self.L*xx;t[1]+=1;a[0]+=uu;a[2]+=1
        return t.reshape((6,)+sh),a.reshape((6,)+sh)
    def guard(self,c):
        t=list(map(F,self.s.R.t.tolist()));norm=[]
        for a in (0,1):
            z=np.asarray(c[a*self.n:(a+1)*self.n]).reshape(self.s.nr,-1)
            rows=[[F(0)]*z.shape[1]]*3+[[F(float(v)) for v in r] for r in z]+[[F(0)]*z.shape[1]]*3
            ang=max(sum(abs(v)*int(m) for v,m in zip(r,self.modes+2*a,strict=True)) for r in rows)
            rad=max(sum(abs(x-y) for x,y in zip(r,p,strict=True))*5/(t[j+6]-t[j+1]) for j,(r,p) in enumerate(zip(rows[:-1],rows[1:],strict=True)))
            norm.extend([rad,ang])
        total=sum(v*v for v in norm)
        return dict(passed=bool(total<F(1)),frobenius_squared_upper=str(total),component_bounds=list(map(str,norm)))
    def inverse(self,x,u,c):
        x,u=np.broadcast_arrays(x,u);xx=x.copy();uu=u.copy()
        for i in range(16):
            t,v=self.jets(xx,uu,c);dt=t[0]/self.L-x;dv=v[0]-u
            err=float(max(np.max(abs(dt)),np.max(abs(dv))))
            if err<5e-13:break
            a=t[1];b=t[2]/self.L;d=v[1]*self.L;e=v[2];det=a*e-b*d
            if np.any(det<=0):raise ArithmeticError('Invalid inverse Jacobian')
            xx=np.clip(xx-(e*dt-b*dv)/det,0,1);uu+= (d*dt-a*dv)/det
        if err>2e-10:raise ArithmeticError('Unresolved two-label inverse')
        return xx,uu,t,v,err


def harmonic_coordinates(X,reg,metric,order,angles,penalty):
    # Solve in the linearized common radial target y(t+L d) and in the
    # true angular target u+e. Later every finite candidate uses the
    # original nonlinear analytic metric and its actual inverse labels.
    v,w=np.polynomial.legendre.leggauss(order);ends=X.x
    xr=(ends[:-1,None]+np.diff(ends)[:,None]*(v+1)/2).ravel()
    wx=(np.diff(ends)[:,None]*w/2).ravel()*reg.L
    u=np.arange(angles)*2*np.pi/angles
    mats=[np.zeros((reg.n,reg.n)),np.zeros((reg.n,reg.n))]
    rhs=[np.zeros(reg.n),np.zeros(reg.n)];e0=np.zeros(2);E=[]
    for j in range(0,len(xr),10):
        sl=slice(j,j+10);xx=xr[sl];p=X.field(xx,u);T,U=p[1:3].reshape(2,-1,3)
        G=body.fit.matrix(body.fit.dot(T,T),body.fit.dot(T,U),body.fit.dot(U,U))
        det=np.sqrt(np.linalg.det(G));D=np.linalg.inv(G)*det[:,None,None]
        x0=np.repeat(xx,len(u));u0=np.tile(u,len(xx));A,Q,at,qt=metric.read(x0)
        rate=np.sqrt(A/Q);rt=rate*(at/A-qt/Q)/2
        weight=np.repeat(wx[sl],len(u))*(2*np.pi/angles)
        for k in (0,1):
            h=reg.linear(x0,u0,bool(k))
            if k==0:
                dt=reg.L*(rt[:,None]*h[0]+rate[:,None]*h[1]);du=reg.L*rate[:,None]*h[2]
                base=np.stack((rate,np.zeros(len(rate))),axis=1)
            else:
                dt,du=h[1:3];base=np.stack((np.zeros(len(rate)),np.ones(len(rate))),axis=1)
            V=np.stack((dt,du),axis=1);dv=D@V
            mats[k]+=np.einsum('p,pin,pim->nm',weight,V,dv,optimize=True)
            rhs[k]-=np.einsum('p,pi,pin->n',weight,base,dv,optimize=True)
            e0[k]+=.5*np.einsum('p,pi,pij,pj->',weight,base,D,base,optimize=True)
    c=[]
    for i in (0,1):
        v=solve(mats[i]+penalty*np.eye(reg.n),rhs[i],assume_a='pos')
        c.append(v);E.append(float(e0[i]-rhs[i]@v+.5*v@mats[i]@v))
    return np.concatenate(c),dict(order=order,angles=angles,initial_energy=e0.tolist(),linearized_energy=E,
        radial_rank=int(np.linalg.matrix_rank(mats[0])),angle_rank=int(np.linalg.matrix_rank(mats[1])))


def smoother_height(X,space,layout,R,lam,op):
    x,u=layout;Y=X.field(x,u).reshape(6,-1,3);P,T,U=Y[:3]
    ix=[j for j,(d,k,i) in enumerate(space.terms) if d==2 and k<=op['height_max_mode']]
    # Use the same actual spatial basis as the retained body; constrain
    # each scalar height and the whole flow determinant affinely.
    x0=np.repeat(x,len(u));u0=np.tile(u,len(x));blocks=[]
    for l,(a,b) in enumerate(ORD):
        rr=space.R(x0,nu=a)/float(X.L)**a
        A=np.stack([rr[:,space.terms[j][2]]*space.terms[j][1]**b*np.cos(space.terms[j][1]*u0+b*np.pi/2) for j in ix],axis=1)
        blocks.append(A)
    Z,Zt,Zu,Ztt,Ztu,Zuu=blocks;r2=np.sum(P[:,:2]**2,axis=1)
    if max(r2)>=(R-op['radius_margin'])**2:raise ArithmeticError('Horizontal extent already exceeds the height budget')
    upper=np.sqrt((R-op['radius_margin'])**2-r2)
    az=np.cross(P,U)[:,2];a0=np.cross(P,T)[:,2];d=np.cross(U,T)[:,2]
    M=body.fit.dot(np.cross(U,T),P*[1,1,lam]);md=az[:,None]*Zt-a0[:,None]*Zu+lam*d[:,None]*Z
    A=[np.c_[Z,np.zeros(len(Z))],np.c_[-Z,np.zeros(len(Z))],np.c_[-md,np.zeros(len(Z))]]
    rhs=[upper-P[:,2],P[:,2]-op['minimum_height'],M-op['minimum_flow']]
    for B,s in zip((Z,Zt,Zu,Ztt,Ztu,Zuu),op['height_scales'],strict=True):
        A.extend((np.c_[B,-np.ones(len(Z))*s],np.c_[-B,-np.ones(len(Z))*s]));rhs.extend((np.zeros(len(Z)),np.zeros(len(Z))))
    n=len(ix);res=linprog(np.r_[np.zeros(n),1.],A_ub=vstack([csr_matrix(z) for z in A],format='csr'),
        b_ub=np.concatenate(rhs),bounds=[(-.11,.11)]*n+[(0,None)],method='highs',options={'time_limit':op['height_seconds']})
    ans=np.zeros(len(space.terms))
    if res.success:ans[ix]=res.x[:n]
    return ans,dict(success=bool(res.success),message=str(res.message),controls=n,rows=sum(map(len,rhs)),
        physical_height_epigraph=float(res.fun) if res.success else None)
