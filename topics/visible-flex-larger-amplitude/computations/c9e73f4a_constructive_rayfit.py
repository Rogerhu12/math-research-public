"""Fit the actual rolled-cap sphere in the material rays of its pole-normalized conformal chart."""
import argparse
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial
from scipy.interpolate import CubicSpline
from scipy.optimize import linprog
from bbc97128_polar_conformal import Polar
from bbc97128_weak_cylindrical import SLOTS
from c9e73f4a_conformal_exchange import emit,transfer


def dot(a,b):
    return np.sum(a*b,axis=-1)


def angles(n):
    q=np.linspace(0,np.pi/2,n)
    k=2*np.arange(n)
    c=np.cos(q[:,None]*k);s=np.sin(q[:,None]*k)
    w=np.r_[.5,np.ones(n-2),.5]
    inverse=(2/(n-1))*c*w[:,None]*w[None,:]
    even_derivative=(inverse*(-k))@s.T
    odd_derivative=(2/(n-1))*(s*k)@c.T
    return q,even_derivative,odd_derivative


def mesh(g,n):
    t=np.unique(np.clip(np.r_[np.linspace(0,1,n),np.arange(g.j+1)/g.j,g.conformal_breaks,.022,.94,.99,
              1-g.endcap.width/g.l,1-g.endcap.width/(4*g.l),getattr(getattr(g,'lift',None),'width',0)/g.l],0,1))
    t=t[np.r_[True,np.diff(t)>1.e-10]]
    return np.ravel(np.column_stack([t[:-1],(t[:-1]+t[1:])/2]).tolist()+[[t[-1],t[-1]]])[:-1]


def integrate(y,t):
    h=np.diff(t[::2])[:,None]
    a,b,c=y[:-1:2],y[1::2],y[2::2]
    sub=h*(a+4*b+c)/6
    out=np.empty_like(y);out[::2]=np.vstack([np.zeros_like(y[:1]),np.cumsum(sub,axis=0)])
    out[1::2]=out[:-1:2]+h*(5*a+8*b-c)/24
    return out


def rays(g,p,t,q):
    def speed(t,u):
        k=p.modes;y=p.B(t)@p.coeff;dy=p.B(t,1)@p.coeff
        xt=np.cos(u[:,None]*k)@dy;xu=-(np.sin(u[:,None]*k)*k)@y
        st=g.at([t],u,1,0)[:,0].T;su=g.at([t],u,0,1)[:,0].T
        e=dot(st,st);f=dot(st,su);h=dot(su,su)
        # Exact cap material in a collar, exact waist orthogonality from the reflected geometry.
        z=np.clip((.99-t)/.05,0,1);cut=z**3*(10-15*z+6*z*z)
        return cut*(e*xu-f*xt)/(h*xt-f*xu)
    U=np.empty((len(t),len(q)));P=np.empty_like(U);U[-1]=q
    for j in range(len(t)-1,0,-1):
        a=t[j];h=t[j-1]-a;y=U[j];k1=speed(a,y)
        k2=speed(a+h/2,y+h*k1/2);k3=speed(a+h/2,y+h*k2/2);k4=speed(a+h,y+h*k3)
        U[j-1]=y+h*(k1+2*k2+2*k3+k4)/6;P[j]=k1
    P[0]=speed(t[0],U[0])
    return U,P


def analytical_basis(t,u,nd,nm,a,b):
    z=Polynomial([0,1]);base=(4*z*(1-z))**3
    res=np.stack([(base*(2*z-1)**j).deriv(a)(t) for j in range(nd)],axis=-1)
    k=2*np.arange(nm+1);wave=np.cos(u[...,None]*k+.5*np.pi*b)*k**b
    return (res[...,None]*wave[...,None,:]).reshape(*u.shape,nd*len(k))


class RayChart:
    def __init__(self,g,p,nt,nq,nd,nm):
        self.t=mesh(g,nt);self.q,self.even,self.odd=angles(nq);self.nd=nd;self.nm=nm;self.gauge=0.;self.equal=False;self.target=1.82693;self.last_lamb=None;self.last_response=None
        t=self.t;q=self.q;self.g=g;u,v=rays(g,p,t,q)
        k=p.modes
        wave=u[...,None]*k
        b0=p.B(t)@p.coeff;b1=p.B(t,1)@p.coeff
        self.xi=np.einsum('ij,ikj->ik',b0,np.cos(wave))
        xu=-np.einsum('ij,ikj->ik',b0*k,np.sin(wave))
        self.xit=np.einsum('ij,ikj->ik',b1,np.cos(wave))+v*xu
        self.u=u;self.v=v;self.uq=1+(u-q)@self.odd
        if self.uq.min()<.08:raise ValueError('angular flow folded')
        ans=[]
        for j,s in enumerate(t):
            ans.append([x[:,0].T for x in g.world_jets(np.array([s]),u[j])])
        self.native_jets=np.array(ans).transpose(1,0,2,3)
        self.X,self.ujet=self.base_jets(p)
        cap,nc,kc=g.endcap.polar(g.p,np.linspace(0,g.rho,22),q)
        self.capk=np.max(abs(kc));self.capD=2*np.linalg.norm(cap,axis=0).max();self.delta=g.material_pair()[0]
        T=np.broadcast_to(t[:,None],u.shape);self.B=analytical_basis(T,u,nd,nm,0,0)
        self.Bt=analytical_basis(T,u,nd,nm,1,0)
        self.Bu=analytical_basis(T,u,nd,nm,0,1)
        self.Braw=[self.B,self.Bt,self.Bu]+[analytical_basis(T,u,nd,nm,a,b) for a,b in SLOTS[3:]]
        rr=Polynomial([0.,1.]);bubble=(rr*(1-rr)*4)**3
        self.b=[bubble.deriv(a)(t)[:,None] for a in range(3)]
        self.radial_fraction=np.linspace(0,1,151)
    def base_jets(self,p):
        t,u,v,uq=self.t,self.u,self.v,self.uq
        X,S,U,SS,SU,UU=self.native_jets;k=p.modes;wave=u[...,None]*k
        def ev(b,j):return np.einsum('tk,tqk->tq',b*k**j,np.cos(wave+j*np.pi/2))
        h=p.B(t)@p.coeff;ht=p.B(t,1)@p.coeff;htt=p.B(t,2)@p.coeff
        xt,xtt,xtu,xu,xuu=ev(ht,0),ev(htt,0),ev(ht,1),ev(h,1),ev(h,2)
        E=dot(S,S);F=dot(S,U);G=dot(U,U)
        N=E*xu-F*xt;D=G*xt-F*xu;P=N/D
        def deriv(S1,U1,xi1,xu1):
            dE=2*dot(S,S1);dF=dot(S1,U)+dot(S,U1);dG=2*dot(U,U1)
            return ((dE*xu+E*xu1-dF*xt-F*xi1)-P*(dG*xt+G*xi1-dF*xu-F*xu1))/D
        Pt=deriv(SS,SU,xtt,xtu);Pu=deriv(SU,UU,xtu,xuu)
        y=np.clip((.99-t[:,None])/.05,0,1);cut=y**3*(10-15*y+6*y*y)
        dc=np.where((y>0)&(y<1),-30*y*y*(1-y)**2/.05,0.)
        utt=dc*P+cut*(Pt+v*Pu);utq=cut*Pu*uq;uqq=(uq-1)@self.even
        v=v[...,None];uq=uq[...,None]
        return [X,S+U*v,U*uq,SS+2*SU*v+UU*v*v+U*utt[...,None],
                (SU+UU*v)*uq+U*utq[...,None],UU*uq*uq+U*uqq[...,None]],(utt,utq,uqq)
    def amplitudes(self,z,lamb=None):
        J,S,U,SS,SU,UU=self.X
        f,ft,fu,ftt,ftu,fuu=[b@z for b in self.Braw]
        v,uq,utt,utq,uqq=self.v,self.uq,*self.ujet
        fields=[f,ft+fu*v,fu*uq,ftt+2*ftu*v+fuu*v*v+fu*utt,(ftu+fuu*v)*uq+fu*utq,fuu*uq**2+fu*uqq]
        a,b,c=self.b
        if self.equal and lamb is None:
            S0=S*(1+f[...,None])+J*fields[1][...,None];V=S*a[...,None]+J*b[...,None]
            lamb=np.zeros(len(self.q))
            for _ in range(8):
                W=S0+V*lamb[None,:,None];speed=np.linalg.norm(W,axis=-1)
                L=integrate(speed,self.t)[-1];resp=integrate(dot(W,V)/speed,self.t)[-1]
                if np.max(abs(L-self.target))<3.e-13:break
                if np.min(abs(resp))<.01:raise ValueError('broad radial length response vanishes')
                lamb-=(L-self.target)/resp
            self.last_response=resp
            if np.max(abs(L-self.target))>1.e-10:raise ValueError('length root failed')
        if lamb is None:lamb=np.zeros(len(self.q))
        self.last_lamb=lamb;du=lamb@self.even;duu=du@self.odd
        return [v+w for v,w in zip(fields,(a*lamb,b*lamb,a*du,c*lamb,b*du,a*duu))]
    def values(self,z,lamb=None):
        x,s,u,ss,su,uu=self.X
        f,ft,fu,ftt,ftu,fuu=[a[...,None] for a in self.amplitudes(z,lamb)]
        m=1+f;X=m*x;S=m*s+ft*x;U=m*u+fu*x
        n=np.cross(U,S);area=np.linalg.norm(n,axis=-1);n/=area[...,None]
        e=dot(S,S);h=dot(S,U);v=dot(U,U)
        l=dot(n,m*ss+2*ft*s+ftt*x);j=dot(n,m*su+fu*s+ft*u+ftu*x);b=dot(n,m*uu+2*fu*u+fuu*x)
        H=(v*l-2*h*j+e*b)/(2*area**2);disc=np.sqrt(np.maximum(0,H**2-(l*b-j*j)/area**2))
        D=max(self.capD,2*np.linalg.norm(X,axis=-1).max())
        return D,np.r_[((H+disc)*D).ravel(),((H-disc)*D).ravel(),self.capk*D],self.delta/D
    def report(self,z,lamb=None):
        d,k,w=self.values(z,lamb);return dict(D_sample=float(d),kD=float(np.max(abs(k))),material_over_D=float(w),
            lambda_range=[float(self.last_lamb.min()),float(self.last_lamb.max())])
    def normal_screen(self,z,lamb,D):
        from bbc97128_federer_radial import select_pairs
        x,s,u,*_=self.X;f,ft,fu,*_=self.amplitudes(z,lamb)
        m=1+f[...,None];X=m*x;S=m*s+ft[...,None]*x;U=m*u+fu[...,None]*x
        n=np.cross(U,S);n/=np.linalg.norm(n,axis=-1)[...,None]
        rp=np.linspace(0,self.g.rho,13,endpoint=False);c,nn,_=self.g.endcap.polar(self.g.p,rp,self.q)
        array=lambda a:a.reshape(-1,3)
        keep=(slice(None,None,max(1,len(self.t)//145)),slice(None,None,max(1,len(self.q)//49)))
        data=dict(x=np.vstack((array(X[keep]),array(c.transpose(1,2,0)))),n=np.vstack((array(n[keep]),array(nn.transpose(1,2,0)))))
        _,res=select_pairs(data,.1*D,D);res['finite_radius_over_D']=res['finite_radius_upper']/D
        return res
    def latitude_clock(self,z,lamb=None,reference=None):
        from scipy.fft import dct
        x,xt,xq,xtt,xtq,xqq=self.X
        f,ft,fq,ftt,ftq,fqq=[v[...,None] for v in self.amplitudes(z,lamb)]
        m=1+f;S=m*xt+ft*x;U=m*xq+fq*x
        SS=m*xtt+2*ft*xt+ftt*x;SU=m*xtq+ft*xq+fq*xt+ftq*x
        v=np.linalg.norm(S,axis=-1);T=S/v[...,None];A=integrate(v,self.t);A=A[-1:]-A
        L=A[0];mean=L.mean();dL=L-mean;t=self.t[:,None]
        cut=1-10*t**3+15*t**4-6*t**5;dc=-30*t*t*(1-t)**2;dd=-60*t*(1-t)*(1-2*t)
        s=A-cut*dL;st=-v-dc*dL;sq=s@self.even
        stq=-dot(T,SU)-dc*(dL@self.even);stt=-dot(T,SS)-dd*dL
        tq=-sq/st;tqt=-(stq+tq*stt)/st
        V=U+S*tq[...,None];absV=np.linalg.norm(V,axis=-1)
        Vs=(SU+SS*tq[...,None]+S*tqt[...,None])/st[...,None]
        sigma_s=dot(V,Vs)/absV
        tqq=-(sq@self.odd+2*stq*tq+stt*tq*tq)/st
        VV=m*xqq+2*fq*xq+fqq*x+2*SU*tq[...,None]+SS*(tq*tq)[...,None]+S*tqq[...,None]
        unit=V/absV[...,None]
        wa=dot(S/st[...,None],VV-unit*dot(VV,unit)[...,None])/absV
        level=self.radial_fraction*mean
        def values(a):
            return np.stack([np.interp(level,s[::-1,j],a[::-1,j]) for j in range(len(self.q))],axis=1)
        w,ws,f0,e=map(values,(absV,sigma_s,dot(S,V)/(st*absV),(v/st)**2))
        def antiderivative(a):
            co=dct(a,type=1,axis=1)/(len(self.q)-1);co[:,[0,-1]]*=.5
            ks=2*np.arange(1,len(self.q))
            return co[:,0,None]*self.q+(co[:,1:]/ks)@np.sin(ks[:,None]*self.q),co[:,0,None]
        arc,r=antiderivative(w);arcs,rs=antiderivative(ws);theta=arc/r
        flux,fluxmean=antiderivative(values(wa))
        y=flux-theta*fluxmean
        check=float(abs(y-(f0-arcs+theta*rs)).max())
        self.last_latitude_reference=dict(levels=self.radial_fraction,R2=r[:,0]**2,L=mean)
        if reference is None:ru=r;scale=1.
        else:
            rr=CubicSpline(reference['levels'],np.log(reference['R2']),bc_type=((1,2*reference['L']/self.g.rho),(1,0.)))
            ru=np.exp(rr(self.radial_fraction)/2)[:,None];scale=mean/reference['L']
        a=scale**2*(e+y*y-f0*f0)-1;b=scale*y*r/ru;c=(r/ru)**2-1
        op=.5*(abs(a+c)+np.hypot(a-c,2*b))
        return dict(Gram=float(op.max()),shear_y=float(abs(y).max()),old_shear_f=float(abs(f0).max()),
                    angular=float(abs(c).max()),meridional=float(abs(a).max()),
                    E_minus_one=float(abs(e-1).max()),curvature_angle_integral_check=check,min_angle_speed=float(np.min(w/r)))
    def metric(self,z,transport=False,reference=None,lamb=None):
        x,S,U,*_=self.X;f,ft,fu,*_=self.amplitudes(z,lamb)
        st=(1+f[...,None])*S+ft[...,None]*x;sq=(1+f[...,None])*U+fu[...,None]*x
        v=np.linalg.norm(st,axis=-1);sp=integrate(v,self.t)
        A=sp[-1:]-sp;L=A[0];mean=np.mean(L);dL=L-mean
        # Move only the material chart to line up the genuine waist. The reference pole is unchanged.
        t=self.t[:,None];cut=1-10*t**3+15*t**4-6*t**5;dc=-30*t*t*(1-t)**2
        s=A-cut*dL;st0=-v-dc*dL
        if self.gauge:
            # A single scalar function of the fixed pole potential defines nearly conformal levels.
            # Match the true cap arclength on an entire collar, with two continuous derivatives.
            guide=CubicSpline(self.xi.mean(1),A.mean(1),bc_type=((2,0.),'natural'))
            y=np.clip((.99-t)/.05,0,1);c0=self.gauge*y**3*(10-15*y+6*y*y)
            c1=np.where((y>0)&(y<1),-self.gauge*30*y*y*(1-y)**2/.05,0.)
            v0=np.clip(t/.022,0,1);w0=v0**3*(10-15*v0+6*v0*v0)
            wd=np.where((v0>0)&(v0<1),30*v0*v0*(1-v0)**2/.022,0.)
            c1=c1*w0+c0*wd;c0=c0*w0
            target=guide(self.xi)
            st0=(1-c0)*st0+c0*guide(self.xi,1)*self.xit+c1*(target-s)
            s=(1-c0)*s+c0*target
        if np.max(st0)>=0:raise ValueError('nonpositive radial chart speed')
        sq0=s@self.even
        dtq=-sq0/st0;c=dot(st,sq);d=dot(sq,sq)
        E=(v/st0)**2;F=(c+v*v*dtq)/st0;G=d+2*c*dtq+v*v*dtq**2
        grid=self.radial_fraction*mean
        def level(h):
            return np.column_stack([np.interp(grid,s[::-1,j],h[::-1,j]) for j in range(len(self.q))])
        E,F,G=map(level,(E,F,G));weight=np.r_[.5,np.ones(len(self.q)-2),.5]/(len(self.q)-1)
        R=G@weight;E0=E@weight
        self.current_reference={'E_xx':E0*mean**2,'G_qq':R,'levels':self.radial_fraction}
        if reference is not None:
            grid0=reference['levels'];e0=reference['E_xx'];r0=reference['G_qq']
            E0=np.exp(CubicSpline(grid0,np.log(e0),bc_type=((1,0.),(1,0.)))(self.radial_fraction))/mean**2
            R=np.exp(CubicSpline(grid0,np.log(r0),bc_type=((1,2*np.sqrt(e0[0])/self.g.rho),(1,0.)))(self.radial_fraction))
        e=E/E0[:,None]-1;f=F/np.sqrt(E0*R)[:,None];h=G/R[:,None]-1
        spectral=.5*(np.abs(e+h)+np.sqrt((e-h)**2+4*f*f))
        extra={'orthogonal_transport':orthogonal(E,F,G,grid,self.q)} if transport else {}
        return (e,f,h),L,dict(**extra,max_gram=float(spectral.max()),shear=float(np.max(abs(f))),
            angular=float(np.max(abs(h))),meridional=float(np.max(abs(e))),length_min=float(L.min()),
            length_max=float(L.max()),length_spread=float(np.ptp(L)),minimum_uq=float(self.uq.min()),
            waist_slide=float(np.max(abs(self.u[0]-self.q))),peak_indices=np.unravel_index(spectral.argmax(),spectral.shape))


def orthogonal(E,F,G,s,q):
    _,_,odd=angles(len(q));k=2*np.arange(len(q));sin=np.sin(q[:,None]*k)
    rhs=-F/G
    coef=2*rhs@sin/(len(q)-1)
    w=q.copy();flow=[w.copy()]
    def ev(v,c):return np.sin(v[:,None]*k)@c
    for j,h in enumerate(np.diff(s)):
        c=(coef[j]+coef[j+1])/2
        a=ev(w,coef[j]);b=ev(w+h*a/2,c);d=ev(w+h*b/2,c);e=ev(w+h*d,coef[j+1])
        w=w+h*(a+2*b+2*d+e)/6;flow.append(w.copy())
    w=np.stack(flow);wq=1+(w-q)@odd
    metric=E-F*F/G
    ee=np.stack([np.interp(z,q,y) for z,y in zip(w,metric)]);gg=np.stack([np.interp(z,q,y) for z,y in zip(w,G)])*wq*wq
    delta=lambda x:np.ptp(x,axis=1)/(np.max(x,axis=1)+np.min(x,axis=1))
    return dict(max_Gram=float(max(delta(ee).max(),delta(gg).max())),meridional=float(delta(ee).max()),
        angular=float(delta(gg).max()),min_transport_derivative=float(wq.min()),max_slide=float(np.max(abs(w-q))))


def cosine_transfer(q,r):
    from scipy.fft import dct
    C=dct(np.eye(len(q)),type=1,axis=0)/(len(q)-1);C[[0,-1]]*=.5
    return np.cos(r[:,None]*2*np.arange(len(q)))@C


def improve(chart,phy,z,steps,trust):
    map_lambda=cosine_transfer(chart.q,phy.q)
    def read(z):
        (e,f,h),L,report=chart.metric(z)
        # Directional Rayleigh quotients retain the sign before maximization.
        spec=np.r_[e.ravel(),h.ravel(),(.5*(e+h)+f).ravel(),(.5*(e+h)-f).ravel(),
                   70*((L-L.mean())/L.mean())]
        D,K,delta=phy.values(z,map_lambda@chart.last_lamb)
        return spec,K,delta,report
    for it in range(steps):
        m,k,delta,rep=read(z);score=rep['max_gram']
        # Linearize all close metric/curvature walls, with separate held-out checks below.
        ix=np.flatnonzero(np.abs(m)>.24*np.max(abs(m)))
        ik=np.flatnonzero(abs(k)>9.48);dm=[];dk=[];dd=[]
        ep=8.e-7
        for j in range(len(z)):
            zz=z.copy();zz[j]+=ep;mm,kk,de,_=read(zz)
            dm.append((mm[ix]-m[ix])/ep);dk.append((kk[ik]-k[ik])/ep);dd.append((de-delta)/ep)
        A=np.array(dm).T;K=np.array(dk).T;dd=np.array(dd);n=len(z)
        m0=m[ix];k0=k[ik];walls=max(abs(k).max()-.001,9.997)
        blocks=[np.c_[A,-np.ones(len(A))],np.c_[-A,-np.ones(len(A))],np.c_[K,np.zeros(len(K))],
                np.c_[-K,np.zeros(len(K))],np.r_[-dd,0.][None,:]]
        rhs=np.r_[-m0,m0,walls-k0,walls+k0,delta-.20001]
        bound=trust/(1+(.15*np.tile(2*np.arange(chart.nm+1),chart.nd))**2)
        ans=linprog(np.r_[np.zeros(n),1],A_ub=np.vstack(blocks),b_ub=rhs,bounds=list(zip(-bound,bound))+[(0,None)],method='highs')
        if not ans.success and abs(k).max()>9.997:
            rhs[2*len(m0):2*len(m0)+2*len(k0)]+=abs(k).max()-walls
            ans=linprog(np.r_[np.zeros(n),1],A_ub=np.vstack(blocks),b_ub=rhs,bounds=list(zip(-bound,bound))+[(0,None)],method='highs')
        if not ans.success:emit('linear_wall',reason=ans.message);break
        accepted=False
        for alpha in (1.,.6,.35,.2,.1,.05):
            new=z+alpha*ans.x[:-1];_,kk,de,rr=read(new)
            if rr['max_gram']<score*(1-1.e-5) and abs(kk).max()<=max(10.00002,abs(k).max()+.00001) and de>=.2:
                z=new;accepted=True
                emit('true_world_step',step=it+1,alpha=alpha,metric=rr,physical=phy.report(z,map_lambda@chart.last_lamb));break
        if not accepted:
            trust*=.45;emit('trust_reduced',step=it+1,trust=trust)
    return z

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('warm',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--field',type=Path);p.add_argument('--M',type=int,default=16);p.add_argument('--factor',type=int,default=2)
    p.add_argument('--nt',type=int,default=67);p.add_argument('--nq',type=int,default=49)
    p.add_argument('--nd',type=int,default=3);p.add_argument('--nm',type=int,default=8)
    p.add_argument('--gauge',type=float,default=-1.);p.add_argument('--equal',action='store_true');p.add_argument('--target',type=float,default=1.82693);p.add_argument('--normal',action='store_true')
    p.add_argument('--guard',action='store_true')
    p.add_argument('--steps',type=int,default=5);p.add_argument('--trust',type=float,default=.0006);p.add_argument('--holdout',action='store_true')
    a=p.parse_args();_,g=transfer(a.source,a.warm);p=Polar(g,a.M,a.factor);a.output.mkdir(parents=True,exist_ok=True)
    if a.field and a.field.exists():p.coeff=np.load(a.field)
    else:
        emit('conformal_field',weak_residual=p.solve());np.save(a.output/'field.npy',p.coeff)
    chart=RayChart(g,p,a.nt,a.nq,a.nd,a.nm)
    z=np.zeros(a.nd*(a.nm+1))
    chart.equal=a.equal;chart.target=a.target;options=[]
    for blend in ([0.,.5,.85,1.] if a.gauge<0 else [a.gauge]):
        chart.gauge=blend;_,_,rep=chart.metric(z);emit('gauge_choice',blend=blend,**rep)
        options.append((rep['max_gram'],blend))
    chart.gauge=min(options)[1];_,lens,rep=chart.metric(z,transport=True);emit('starting_true_polar_rays',**rep)
    phy=RayChart(g,p,int(1.45*a.nt),int(1.5*a.nq)+1,a.nd,a.nm) if a.guard else chart
    lift=cosine_transfer(chart.q,phy.q);emit('starting_world',**phy.report(z,lift@chart.last_lamb))
    z=improve(chart,phy,z,a.steps,a.trust)
    np.save(a.output/'physical.npy',z);emit('fitted_true_rays',selected_gauge=chart.gauge,metric=chart.metric(z,transport=True)[2],physical=phy.report(z,lift@chart.last_lamb))
    ref=chart.current_reference
    chart.amplitudes(z)
    from scipy.fft import dct
    fixed=dct(chart.last_lamb,type=1)/(len(chart.q)-1);fixed[[0,-1]]*=.5
    np.savez(a.output/'metric.npz',**ref,gauge=chart.gauge,lambda_cosine=fixed,target=a.target)
    lat=chart.latitude_clock(z)
    lref=chart.last_latitude_reference;np.savez(a.output/'latitude_metric.npz',**lref)
    emit('latitude_arclength_clock',**lat)
    if chart.last_response is not None:emit('actual_length_response',derivative=[float(chart.last_response.min()),float(chart.last_response.max())])
    if a.holdout:
        fine=RayChart(g,p,2*a.nt-1,2*a.nq-1,a.nd,a.nm)
        fine.gauge=chart.gauge;fine.radial_fraction=np.linspace(0,1,401)
        fine.target=a.target;lf=np.cos(fine.q[:,None]*2*np.arange(len(fixed)))@fixed
        actual=fine.report(z,lf);emit('held_out_true_rays',fixed_reference=fine.metric(z,True,ref,lf)[2],physical=actual)
        emit('held_out_latitude_arclength_clock',**fine.latitude_clock(z,lf,lref))
        if a.normal:emit('true_normal_pairs',**fine.normal_screen(z,lf,actual['D_sample']))
    np.savez(a.output/'rays.npz',t=chart.t,angle=chart.q,native_angle=chart.u,native_derivative=chart.v,initial_length=lens)
if __name__=='__main__':main()
