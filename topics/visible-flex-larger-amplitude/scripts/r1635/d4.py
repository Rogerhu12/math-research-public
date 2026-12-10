"""A full reflected R1600 hemisphere, with freely varying radial height from its pole to its waist."""
import os, json
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial, Chebyshev
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
from math import comb

cut=0.
schedule=os.environ['SCIENCE_INPUT']
B=.5704
L=.2415
e=.332
params=(1.4375,.546,.502,.565,1.)
v=Polynomial([0.,1.]);T=Polynomial([1.,0.,-1.])
P=B*sum(c*comb(4,j)*v**(2*j+3)*(1-v*v)**(4-j) for j,c in enumerate(params))
Px=P.deriv()*T
Pxx=Px.deriv()*T
def model(x,y):
    u,r,h,z=y;t=np.tanh(x);p=P(t);d=Px(t)
    return [p*p-d/2-u*u,-u*r,-2*p*h,L*r*r]
iv=solve_ivp(model,(0.,65.),(0.,1.,1.,0.),rtol=2.3e-14,atol=4e-16,method='DOP853',dense_output=True)
assert iv.success
def profile(x):
    u,r,h,z=iv.sol(x);t=np.tanh(x);p,dp,ddp=P(t),Px(t),Pxx(t)
    du=p*p-dp/2-u*u;ddu=2*p*dp-ddp/2-2*u*du
    a=r*h;ap=-a*(u+2*p);app=a*((u+2*p)**2-du-2*dp)
    g=u+p/2;gp=du+dp/2;gpp=ddu+ddp/2
    b=h*g/L;bp=h*(gp-2*p*g)/L;bpp=h*(gpp-4*p*gp+(4*p*p-2*dp)*g)/L
    return [[r,-r*u,r*(u*u-du)],[a,ap,app],[b,bp,bpp],[z,L*r*r,-2*L*u*r*r]]
def dot(a,b):return np.sum(a*b,axis=-1)
def world(x,q,eps):
    cr,sn=np.cos(2*q)[None,:],np.sin(2*q)[None,:]
    (r,rp,rpp),(a,ap,app),(b,bp,bpp),(z,zp,zpp)=[[j[:,None] for j in k] for k in profile(x)]
    a,ap,app,b,bp,bpp=[eps*j for j in [a,ap,app,b,bp,bpp]]
    def vec(*t):return np.stack(np.broadcast_arrays(*t),axis=-1)
    return [vec(r+a*cr,-a*sn/2,z+b*cr),vec(rp+ap*cr,-ap*sn/2,zp+bp*cr),
            vec(-1.5*a*sn,r+0*cr,-2*b*sn),vec(rpp+app*cr,-app*sn/2,zpp+bpp*cr),
            vec(-1.5*ap*sn,rp+0*cr,-2*bp*sn),vec(-r-3*a*cr,-1.5*a*sn,-4*b*cr)]
def geometry(x,q):
    rows=[world(x,q,i) for i in (e,-e)];F,U,V,*S=rows[0]
    E,A,G=dot(U,U),dot(U,V),dot(V,V)
    delta=E*G-A*A
    if (delta<=0).any():raise ValueError("rank")
    U0=np.sqrt(G/delta);V0=-A*U0/G;V1=1/np.sqrt(G)
    def orth1(x,y):return np.stack([U0*x+V0*y,V1*y])
    def orth2(x,y,z):return np.stack([U0**2*x+2*U0*V0*y+V0**2*z, V1*(U0*y+V0*z), V1**2*z])
    ch=np.array([[(G*dot(t,U)-A*dot(t,V))/delta,(E*dot(t,V)-A*dot(t,U))/delta] for t in S])
    data=[]
    for F,U,V,XX,XQ,QQ in rows:
        norm=np.cross(V,U)/np.linalg.norm(np.cross(V,U),axis=-1)[...,None]
        support=dot(F,norm)
        shape=orth2(-dot(XX,norm),-dot(XQ,norm),-dot(QQ,norm))
        data.append([dot(F,F)/2,orth1(dot(F,U),dot(F,V)),support,shape*support,shape])
    K=data[0][4][0]*data[0][4][2]-data[0][4][1]**2
    return K,ch,data,(U0,V0,V1)
def disk_basis(y,ns,m):
    # dx=-B*y*d/dy. Every mode regular at the pole and exactly zero at the rim.
    # Evaluating Chebyshev functions before the monomial avoids polynomial cancellation.
    t=y*y;u=2*t-1
    rows=[]
    for k in range(0,2*m+1,2):
        for i in range(ns):
            T=Chebyshev.basis(i);b=T(u);d=2*T.deriv(1)(u);dd=4*T.deriv(2)(u)
            f=(1-t)*b;ft=(1-t)*d-b;ftt=(1-t)*dd-2*d
            yk=y**k;h=yk*f;hx=-B*yk*(k*f+2*t*ft)
            hxx=B**2*yk*(k*k*f+(4*k+4)*t*ft+4*t*t*ftt)
            rows.append((k,h,hx,hxx))
    return rows

def basis(y,ns,m):
    # y=e^(-Bx). sech(Bx) is smooth in regular polar coordinates at the pole
    # and even across the waist, so the whole field has the required reflection.
    u=2*y/(1+y*y);z=(1-y*y)/(1+y*y);t=u*u
    rows=[]
    for k in range(0,2*m+1,2):
        for i in range(ns):
            T=Chebyshev.basis(i);f=T(2*t-1);ft=2*T.deriv(1)(2*t-1);ftt=4*T.deriv(2)(2*t-1)
            if k==2:
                f,ft,ftt=(1-t)*f,(1-t)*ft-f,(1-t)*ftt-2*ft
            v=u**k;h=v*f;hx=-B*v*z*(k*f+2*t*ft)
            hxx=B**2*v*(z*z*(k*k*f+(4*k+4)*t*ft+4*t*t*ftt)-t*(k*f+2*t*ft))
            rows.append((k,h,hx,hxx))
    return rows

class Cap:
    def __init__(self,ns,m,ny,nq,shift):
        grid=(np.arange(ny)+shift)/ny
        # Include the physical rim, avoid the coordinate singularity at the pole.
        y=np.r_[(1-np.cos(np.pi*grid))/2,1.]
        x=cut-np.log(y)/B;q=(np.arange(nq)+shift)*np.pi/(2*nq)
        self.x=x;self.q=q;K,ch,data,(u,v,w)=geometry(x,q)
        self.K=K.ravel();self.plus,self.minus=data;self.ending_speed=1/w[-1]
        s=ns*(m+1);n=len(y)*nq
        ops=np.empty((6,n,s))
        for c,(k,h,hx,hxx) in enumerate(basis(y,ns,m)):
            co=np.cos(k*q);cs=-k*np.sin(k*q);cc=-k*k*co
            h,dx,dq,xx,xq,qq=(j[:,None]*a for j,a in [(h,co),(hx,co),(h,cs),(hxx,co),(hx,cs),(h,cc)])
            a0,a1,a2=np.array([xx,xq,qq])-ch[:,0]*dx-ch[:,1]*dq
            ops[:,:,c]=np.array([h,u*dx+v*dq,w*dq,u*u*a0+2*u*v*a1+v*v*a2,w*(u*a1+v*a2),w*w*a2]).reshape(6,-1)
        self.op=ops
    def evaluate(self,coeff,alpha,jac=False,report=False):
        l=(1-alpha/e)/2;j=1-l
        a,b=self.plus,self.minus
        grad=j*a[1]+l*b[1];p=j*a[2]**2+l*b[2]**2+j*l*np.sum((a[1]-b[1])**2,axis=0)
        S=(j*a[3]+l*b[3]).reshape(3,-1)
        grad=grad.reshape(2,-1);O,U,V,XX,XQ,QQ=self.op
        Z,X,Y,xx,xq,qq=self.op@coeff
        p=p.ravel()+2*Z-2*(grad[0]*X+grad[1]*Y)-X*X-Y*Y
        ax,ay,az=S-np.array([xx,xq,qq])
        err=ax*az-ay*ay-self.K*p
        # Nondimensional residual with positive frozen weights at every point.
        weight=1/((.10+np.abs(self.K))*(j*a[2]**2+l*b[2]**2).ravel())
        nq=len(self.q);rim=slice(-nq,None)
        ph=(j*a[0]+l*b[0]).ravel()+Z
        fv=grad[1]+Y
        rad=2*ph[rim]-fv[rim]**2
        safe=np.sqrt(np.maximum(rad,.00001));f0=np.maximum(ph[rim],.00001)
        ell=self.ending_speed*safe/(2*f0)
        winding=ell.mean()-1
        ps=np.minimum(0.,p-.08)
        if report:
            pm=np.sqrt(np.maximum(p,1e-20))
            lo=(.5*(ax+az)-np.hypot(.5*(ax-az),ay))/pm
            hi=(.5*(ax+az)+np.hypot(.5*(ax-az),ay))/pm
            ix=np.argmax(abs(err*weight));return dict(rel=float(np.max(abs(err*weight))),abs=float(np.max(abs(err))),rms=float(np.mean((err*weight)**2)**.5),
                x=float(self.x[ix//len(self.q)]),q=float(self.q[ix%len(self.q)]),p2=float(np.min(p)),winding=float(winding),kmin=float(lo.min()),kmax=float(hi.max()),
                pole=float(np.max(abs((err*weight).reshape(len(self.x),-1)[0]))),rim=float(np.max(abs((err*weight).reshape(len(self.x),-1)[-1]))))
        if jac:
            D=-az[:,None]*XX+2*ay[:,None]*XQ-ax[:,None]*QQ
            dP=2*(O-(grad[0]+X)[:,None]*U-(grad[1]+Y)[:,None]*V)
            W=self.ending_speed*(1/(2*f0*safe)-safe/(2*f0*f0))
            Vv=-self.ending_speed*fv[rim]/(2*f0*safe)
            dw=(W[:,None]*O[rim]+Vv[:,None]*V[rim]).mean(axis=0)
            return np.vstack((weight[:,None]*(D-self.K[:,None]*dP),30*dw,.4*(p<.08)[:,None]*dP))
        return np.r_[err*weight,30*winding,.4*ps]

from scipy.spatial.transform import Rotation
import hashlib
stored=Path('prior/positive_world.npz')
assert hashlib.sha256(stored.read_bytes()).hexdigest()=='5a76b949ac271943ce51af4c3ef58e1b59befc83539216830a58f272361bcb94'
prior=np.load(stored)
def safe_rhs(x,y):
    u,lr,lh,z=y;t=np.tanh(x);p=P(t)
    return [p*p-Px(t)/2-u*u,-u,-2*p,L*np.exp(2*lr)]
ode=solve_ivp(safe_rhs,(0.,72.),(0.,0.,0.,0.),rtol=2.3e-14,atol=2e-16,method='DOP853',dense_output=True)
assert ode.success
class PositiveProfile:
    def sol(self,x):
        u,lr,lh,z=ode.sol(x)
        return u,np.exp(lr),np.exp(lh),z
iv=PositiveProfile()
def physical(y,q,c,alpha):
    x=cut-np.log(y)/B
    kmax,ns=c.shape
    rr=basis(y,ns,kmax-1)
    d=np.zeros((6,len(y),len(q)))
    for j,row in enumerate(c):
        k=2*j
        a,b,cc=(row@np.array([v[t] for v in rr[j*ns:(j+1)*ns]]) for t in (1,2,3))
        co=np.cos(k*q);sq=-k*np.sin(k*q);dc=-k*k*co
        d+=np.array([v[:,None]*h for v,h in [(a,co),(b,co),(a,sq),(cc,co),(b,sq),(a,dc)]])
    K,ch,data,(u,v,w)=geometry(x,q)
    X,U,V,XX,XQ,QQ=world(x,q,e);G=dot(V,V);F=dot(U,V);C=np.sqrt(G);T=(u[...,None]*U+v[...,None]*V)
    conn=dot(XQ,T)/C;fc=F/C
    wt=(1-alpha/e)/2;wp=1-wt;a,b=data
    grad=wp*a[1]+wt*b[1]
    p20=wp*a[2]**2+wt*b[2]**2+wp*wt*np.sum((a[1]-b[1])**2,axis=0)
    Z,dx,dq,xx,xq,qq=d
    UX=u*dx+v*dq;VQ=w*dq
    p2=p20+2*Z-2*(grad[0]*UX+grad[1]*VQ)-UX**2-VQ**2
    if p2.min()<=0:raise ValueError('positive radial support')
    p=np.sqrt(p2);A0,A1,A2=np.array([xx,xq,qq])-ch[:,0]*dx-ch[:,1]*dq
    s0,s1,s2=wp*a[3]+wt*b[3]-np.array([u*u*A0+2*u*v*A1+v*v*A2,w*(u*A1+v*A2),w*w*A2])
    c0=(s0/u+s1*fc)/p;c1=(s1/u+s2*fc)/p
    omega=np.stack([-c1,c0,-conn],axis=-1)*(-1/(B*y))[:,None,None]
    fdirs=np.stack([grad[0]+UX,grad[1]+VQ,p],axis=-1)
    return omega,fdirs,u,v,w,fc
def develop(coeff,ns,m,alpha,n,nn):
    q=2*np.pi*np.arange(nn)/nn;k=np.fft.fftfreq(nn,1/nn);h=1/n
    A=np.zeros((nn,3,3));A[:,0,0]=-np.cos(q);A[:,1,0]=-np.sin(q)
    A[:,0,1]=-np.sin(q);A[:,1,1]=np.cos(q);A[:,2,2]=1
    eta=np.sqrt(3)/6;c=coeff.reshape(m+1,ns);best=0.;pos=[0.,0.];rimg=0.;near=0.;area=0.
    cap_boundary=None;allpos=[]
    for start in range(0,n,12):
        j=np.arange(start,min(n,start+12))
        o0=physical((j+.5-eta)*h,q,c,alpha)[0];o1=physical((j+.5+eta)*h,q,c,alpha)[0]
        rot=h*(o0+o1)/2+np.sqrt(3)*h*h*np.cross(o0,o1)/12
        _,ff,uu,vv,ww,fc=physical((j+1)*h,q,c,alpha)
        for i,idx in enumerate(j):
            A=A@Rotation.from_rotvec(rot[i]).as_matrix()
            W=np.einsum('qij,qj->qi',A,ff[i]);D=np.fft.ifft((1j*k)[:,None]*np.fft.fft(W,axis=0),axis=0).real
            U=A[:,:,0]/uu[i,:,None]+fc[i,:,None]*A[:,:,1]
            T=uu[i,:,None]*U+vv[i,:,None]*D;Q=ww[i,:,None]*D
            aa,ab,bb=dot(T,T)-1,dot(T,Q),dot(Q,Q)-1
            defect=.5*abs(aa+bb)+np.hypot(.5*(aa-bb),ab)
            vv0=float(defect.max())
            if vv0>best:best=vv0;pos=[float(cut-np.log((idx+1)*h)/B),float(q[np.argmax(defect)])]
            if idx<=2:near=max(near,vv0)
            if idx==n-1:
                rimg=vv0
                N=A[:,:,2];cap_boundary=np.stack([W,U,D,N])
            if idx%(max(1,n//24))==0 or idx==n-1:allpos.append(W)
    return dict(steps=n,angles=nn,gram=best,where=pos,rim=rimg,near_pole=near),cap_boundary,np.array(allpos)
def cap_seed(alpha,ns,m):
    # Free initial guess only. Data on x>=2 impose no constraints during the solve.
    x=np.r_[np.linspace(0,2,45,endpoint=False),np.linspace(2,11,140)]
    y=np.exp(-B*x);deep=x>=2
    port=prior['scalar_'+str(alpha)].reshape(14,20)
    outer=disk_basis(np.exp(-B*(x[deep]-2)),20,13)
    pol=basis(y,ns,m);out=np.zeros((m+1,ns))
    for j in range(min(14,m+1)):
        observed=np.zeros(len(x));arr=np.array([row[1] for row in outer[j*20:(j+1)*20]])
        observed[deep]=port[j]@arr
        slope=port[j]@np.array([row[2][0] for row in outer[j*20:(j+1)*20]])
        observed[~deep]=slope*(x[~deep]-2)*(x[~deep]/2)**4
        design=np.array([row[1] for row in pol[j*ns:(j+1)*ns]]).T
        reg=np.diag(1e-6*(1+np.arange(ns))**2)
        out[j]=np.linalg.lstsq(np.vstack([design,reg]),np.r_[observed,np.zeros(ns)],rcond=1e-10)[0]
    return out.ravel()
def main():
    doc=[];saved={};past={};old_shape=None
    amps=[e,.32,.28,.20,.12,.04,0.]
    order=amps if schedule=='forward' else list(reversed(amps))
    for ns,m,ny,nq in [(12,7,40,25),(19,12,52,34)]:
        fit=Cap(ns,m,ny,nq,.5);audit=Cap(ns,m,ny+22,nq+20,.293)
        prev=None;curr={}
        for alpha in order:
            ix=np.array([j*ns+i for j in range(m+1) for i in range(ns) if alpha!=0. or j%2==0])
            def unroll(a):
                v=np.zeros((m+1)*ns);v[ix]=a
                return v
            if alpha==e:
                co=np.zeros(ns*(m+1));nf=0
            else:
                seeds=[np.zeros(ns*(m+1)),cap_seed(alpha,ns,m)]
                if prev is not None:seeds.append(prev)
                if alpha in past:
                    z=np.zeros((m+1,ns));om,on=old_shape;z[:om+1,:on]=past[alpha].reshape(om+1,on);seeds.append(z.ravel())
                starts=[np.zeros(len(ix)) if np.linalg.norm(v[ix])<1.e-8 else v[ix] for v in seeds]
                init=min(starts,key=lambda y:np.linalg.norm(fit.evaluate(unroll(y),alpha)))
                res=least_squares(lambda z:fit.evaluate(unroll(z),alpha),init,
                                  jac=lambda z:fit.evaluate(unroll(z),alpha,True)[:,ix],
                                  max_nfev=55,x_scale='jac',ftol=2e-12,xtol=2e-12,gtol=3e-10)
                co=unroll(res.x);nf=res.nfev
            prev=co;curr[alpha]=co
            key=str(ns)+'_'+str(alpha);saved['scalar_'+key]=co
            record=dict(schedule=schedule,alpha=alpha,order=[ns,m],evals=nf,scalar=audit.evaluate(co,alpha,report=True),developments=[])
            for n,nn in [(112,96),(252,176)]:
                try:world_result,port,lat=develop(co,ns,m,alpha,n,nn)
                except ValueError as ex:world_result={'guard':str(ex)}
                else:
                    Y,X,Q,N=port
                    z=Y[:,2];ux=X/np.linalg.norm(X,axis=1)[:,None]
                    world_result.update(waist_height=float(np.ptp(z)),waist_meridian_tilt=float(np.max(np.linalg.norm(ux[:,:2],axis=1))),
                        waist_normal_vertical=float(np.max(np.abs(N[:,2]))))
                    if n==252:
                        saved['waist_'+key]=port;saved['rings_'+key]=lat
                record['developments'].append(world_result)
            print("ENTIRE_REFLECTED_PHYSICAL_SPHERE",json.dumps(record,allow_nan=False),flush=True)
            doc.append(record);Path('whole_hemisphere.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
            np.savez_compressed('whole_hemisphere.npz',**saved)
        past=curr;old_shape=(m,ns)
if __name__=='__main__':main()
