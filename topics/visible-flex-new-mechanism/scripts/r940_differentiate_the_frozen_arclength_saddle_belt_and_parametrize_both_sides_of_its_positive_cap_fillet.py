"""Derivative in the moving harmonic weight on the original frozen arclength circle, and regular cap charts."""
import numpy as np
from scipy.optimize import brentq
import belt
import shell

def tangent_phase(n):
    s,th,rho,X,E,V,N=belt.input_circle(0.,n);orders=belt.ORDER
    co=22*belt.COEFF[1:]*((-1.)**belt.J-1.)
    th1=-np.sum(co*np.sin(orders*th[:,None])/orders,axis=1)/rho
    r1=22*(np.sin(th)**64-np.cos(th)**64)-22*64*np.cos(th)**63*np.sin(th)*th1
    def sint(k):return np.sin(th[:,None]*k)/k
    def cint(k):return 2*np.sin(th[:,None]*k/2)**2/k
    A=1+22*np.prod(np.arange(2,65,2)/np.arange(3,66,2));B=1+22/65
    tx=rho*np.cos(th)*th1+np.sum(co*(sint(orders-1)+sint(orders+1))/2,axis=1)
    tz=-(A-B)+rho*np.sin(th)*th1+np.sum(co*(cint(1-orders)+cint(1+orders))/2,axis=1)
    a=np.arctan(belt.D*rho)[:,None];da=(belt.D*r1/(1+(belt.D*rho)**2))[:,None]
    Y=np.c_[a,a,X,E,V,N];dY=np.c_[da,da,tx,np.zeros(n),tz,th1[:,None]*N,V*0,-th1[:,None]*E]
    freq=(2j*np.pi*np.fft.fftfreq(n,d=belt.PERIOD/n))[:,None]
    def ds(z):return np.fft.ifft(freq*np.fft.fft(z,axis=0),axis=0).real
    def diff(v,y,dy):
        P=np.cosh(belt.D*v);aa=belt.D*np.tanh(belt.D*v)
        p,q,k,m,nn=belt.parts(v,y);dp=(1+p*p)*dy[:,:1];dq=(1+q*q)*dy[:,1:2]
        dk=-k*(dp+dq)/(p+q);dm=(belt.D*(dp-dq)-m*(dp+dq))/(p+q);dn=-dk*p*q-k*(dp*q+p*dq)
        ya,yb=np.split(ds(y[:,:2]),2,axis=1);dya,dyb=np.split(ds(dy[:,:2]),2,axis=1)
        E,V,N=(y[:,j:j+3] for j in (5,8,11));dE,dV,dN=(dy[:,j:j+3] for j in (5,8,11))
        return np.c_[dq*(aa-ya/P)-q*dya/P,dp*(aa+yb/P)+p*dyb/P,dV,dm*N+m*dN,
          dn*N+nn*dN,-dm*E-m*dE-dn*V-nn*dV]
    def advance(v,t,y,dy):
        def fn(x,z,j):return belt.rhs(x,z,ds),diff(x,z,j)
        a,b=fn(v,y,dy);c,d=fn(v+t/2,y+t*a/2,dy+t*b/2)
        e,f=fn(v+t/2,y+t*c/2,dy+t*d/2);g,h=fn(v+t,y+t*e,dy+t*f)
        return y+t*(a+2*c+2*e+g)/6,dy+t*(b+2*d+2*f+h)/6
    snap={}
    for i in range(193):
        if i in (144,168,192):
            p,q,k,m,nn=belt.parts(i*.30/192,Y);dp=(1+p*p)*dY[:,:1];dq=(1+q*q)*dY[:,1:2]
            dn=k*(dp+dq)/(p+q)*p*q-k*(dp*q+p*dq)
            snap[i]=[dY[:,2:5].copy(),dY[:,8:11].copy(),(dn*Y[:,11:14]+nn*dY[:,11:14]).copy()]
        if i<192:Y,dY=advance(i*.30/192,.30/192,Y,dY)
    return snap

def mesh(data,initial,n,density,shift=False):
    sraw=data['s'];nt=len(sraw);idx=np.arange(n)*nt//n
    if shift:idx=(idx+nt//(2*n))%nt
    ss=sraw[idx];init=initial['jets'][0,idx];O=-initial['N'][0,idx];foot=init[:,0]-shell.R*O
    B=shell.B;eps=shell.EPS;ytop=np.sqrt(B**2*(1-eps)-foot[:,0]**2)
    R=shell.R;vv=data['v'];J=data['jets'][:,idx];N=-data['normal_inward'][:,idx]
    fields=[];normals=[];regions=[];station=[]
    def row(X,Z,reg,t):
        fields.append(X);normals.append(Z);regions.append(reg);station.append(float(t))
    def grid(k):
        if not shift:return np.linspace(0,1,k+1)[1:]
        return np.r_[(np.arange(k)+.5)/k,1.]
    for v in (.225,.2625,.30):
        j=np.argmin(abs(vv-v));row(J[j,:,0],N[j],'belt',v)
    ids=np.where(vv>.30000001)[0]
    if density==1:ids=np.unique(np.r_[ids[:2],ids[3::3],ids[-1]])
    if density==2:ids=np.unique(np.r_[ids[:2],ids[2::2],ids[-1]])
    if shift:ids=np.unique(np.r_[np.where(vv>.300000001)[0][1::2],ids[-1]])
    for j in ids:row(J[j,:,0],N[j],'return',vv[j])
    for t in grid(6*density):
        X=init[:,0].copy();X[:,1]=1.10+t*(ytop-1.10);row(X,O,'vertical',t)
    support=np.einsum('ij,ij->i',foot,O)
    def deriv(t):return 35/16*(t-t**3+3*t**5/5-t**7/7)
    for t in grid(9*density):
        zeta=brentq(lambda z:deriv(z)-(1-2*t),-1.,1.) if t<1 else -1.
        ab=shell.abs_smooth(np.array(eps*zeta))[0]/eps
        fa=(2-eps*ab+eps*zeta)/2;fb=(2-eps*ab-eps*zeta)/2
        C=np.sqrt(fa)*foot.copy();C[:,1]=np.sqrt(B*B*fb-C[:,0]**2)
        g1=2*np.sqrt(fa)*O/support[:,None];g2=2*C/B**2;g2[:,2]=0;nn=(1-t)*g1+t*g2
        nn/=np.linalg.norm(nn,axis=1)[:,None];row(C+R*nn,nn,'round',t)
    for t in grid(13*density)[:-1]:
        C=(1-t)*np.sqrt(1-eps)*foot.copy();C[:,1]=np.sqrt(B**2-C[:,0]**2)
        nn=C.copy()/B;nn[:,2]=0;row(C+R*nn,nn,'roof',t)
    ring=len(fields);P=np.vstack((*fields,[[0,B+R,0]]));U=np.vstack((*normals,[[0,1,0]]))
    tri=[]
    for i in range(ring-1):
        for j in range(n):
            a=i*n+j;b=i*n+(j+1)%n;c=a+n;d=b+n
            tri.extend(((a,b,d),(a,d,c)) if (i+j)%2==0 else ((a,b,c),(b,d,c)))
    pole=len(P)-1;tri.extend(((ring-1)*n+j,(ring-1)*n+(j+1)%n,pole) for j in range(n))
    return dict(P=P,N=U,tri=np.array(tri),reg=np.concatenate((np.repeat(regions,n),['pole'])),st=np.r_[np.repeat(station,n),[1.]],
                s=np.r_[np.tile(ss,ring),[0.]],idx=idx,rows=np.array(regions),stations=np.array(station))
