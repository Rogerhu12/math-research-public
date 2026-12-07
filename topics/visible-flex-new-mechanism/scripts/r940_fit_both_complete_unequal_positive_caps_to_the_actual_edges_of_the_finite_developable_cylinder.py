"""Fit both complete unequal caps to the two true traces of the exact flat cylinder."""
from pathlib import Path
import argparse,json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline,CubicSpline
from scipy.linalg import lstsq
from scipy.optimize import least_squares
from scipy.special import roots_legendre

def dot(a,b):
    return np.sum(a*b,axis=-1)

def normalize(a):
    return a/np.linalg.norm(a,axis=-1)[:,None]

class Shoulder:
    def __init__(self,L,a):
        self.L=L
        self.a=a
        def rhs(s,Y):
            P,U,W,Z=Y
            alpha,n=self.angle(s)
            sn=np.sin(alpha)
            return [np.cos(alpha),2*P*n*W/sn**2,2*sn*U/P**2,sn]
        self.solve=solve_ivp(rhs,[0.,L],[1.,1.,1.,0.],method='DOP853',dense_output=True,
                             rtol=2e-13,atol=2e-14,max_step=L/96).sol
        self.end=self.solve(L)

    def angle(self,s):
        t=np.pi*s/self.L
        j=np.sin(t); c=np.cos(t)
        h=.5*j*(1+c)+self.a*j**3
        n=.5*(c*(1+c)-j*j)+3*self.a*j*j*c
        return np.pi/2+self.L*h/np.pi,n

class Reference:
    def __init__(self):
        self.pieces=(Shoulder(1.2,.8),Shoulder(.45,0.))
        P,U,W,Z=self.pieces[0].end
        p,u,w,z=self.pieces[1].end
        self.p=P
        self.U=U
        self.W=W
        self.R=P/p
        self.ell=-P**2*(W/U+w/(self.R*u))/2
        self.center=((Z+1)-self.R*(z+1))/2
        self.pole=.5*(self.ell+Z+1+self.R*(z+1))
        self.multiplier=(1.,-U/u)

    def data(self,side,s,t):
        S=self.pieces[side];sgn=1-2*side
        r=(1.,self.R)[side];x=s/r
        cap=x<=np.pi/2
        alpha=np.minimum(x,np.pi/2)
        n=np.ones_like(x);p=np.sin(alpha)
        Z=np.cos(alpha)+S.end[3]
        uu=np.tan(alpha/2)**2;ww=uu.copy()
        if np.any(~cap):
            a=x[~cap]-np.pi/2
            alpha[~cap],n[~cap]=S.angle(a)
            pi,ui,wi,zi=S.solve(a)
            p[~cap]=pi
            uu[~cap]=ui;ww[~cap]=wi;Z[~cap]=S.end[3]-zi
        z=sgn*(r*Z+self.ell/2)-self.center
        er=np.column_stack([np.cos(t),np.sin(t),np.zeros_like(t)])
        et=np.column_stack([-np.sin(t),np.cos(t),np.zeros_like(t)])
        ez=np.broadcast_to([0.,0.,1.],er.shape)
        def tensor(v,T):
            return v[:,None,None]*T[None,:,:]
        E=tensor(np.cos(alpha),er)-tensor(sgn*np.sin(alpha),ez)
        N=tensor(np.sin(alpha),er)+tensor(sgn*np.cos(alpha),ez)
        base=[tensor(r*p,er)+tensor(z,ez),E,tensor(r*p,et),-n[:,None,None]*N/r,
              tensor(np.cos(alpha),et),-tensor(r*p,er)]
        sa=np.sin(alpha);A=uu*sa;B=p*ww
        C=np.divide(-2*B-np.cos(alpha)*A,sa,out=np.zeros_like(sa),where=np.abs(sa)>1e-12)
        V=self.multiplier[side]*((A[:,None,None]*E+C[:,None,None]*N)*np.cos(2*t)[None,:,None]
                                  +tensor(B,et)*np.sin(2*t)[None,:,None])
        return base,r*p,V

def interpolate_periodic(arr,z):
    n=len(arr)
    return CubicSpline(np.arange(n+1)*2*np.pi/n,np.concatenate([arr,arr[:1]],axis=0),
                       bc_type='periodic')(z%(2*np.pi))

class Cylinder:
    def __init__(self,ref,amp,n=2048):
        self.r=ref
        self.spectral_n=n
        t=np.arange(n)*2*np.pi/n
        P=ref.p
        gain=amp/(1+4096*amp**2)
        d=-3*ref.W*gain*np.sin(2*t)
        h=-amp*ref.U*np.cos(2*t);hz=2*amp*ref.U*np.sin(2*t)/P
        f=np.sqrt(1-hz**2)
        T=np.column_stack([-f*np.sin(t+d),f*np.cos(t+d),hz])
        k=np.fft.fftfreq(n,1/n).reshape(-1,1)
        def diff(g,j=1):
            return np.fft.ifft(np.fft.fft(g,axis=0)*(1j*k)**j,axis=0).real
        coeff=np.fft.fft(P*T,axis=0)
        integ=np.zeros_like(coeff);integ[1:]=coeff[1:]/(1j*k[1:])
        gamma=np.fft.ifft(integ,axis=0).real
        gamma[:,2]=h+ref.ell/2-ref.center
        T1=diff(T)/P;T2=diff(T,2)/P**2
        kap=np.linalg.norm(T1,axis=1);N=normalize(T1);B=np.cross(T,N)
        q=dot(np.cross(T,T1),T2)/kap**3
        qp=diff(q[:,None])[:,0]/P
        self.table=np.c_[gamma,T,N,B,kap,q,qp]
        self.minimum_J=min(1.,np.min(1-ref.ell*qp))
        self.maximum_k=np.max(kap*(1+q*q)/np.minimum(1.,1-ref.ell*qp))
        if self.minimum_J<=0:
            raise ValueError('cylinder material inverse failed')
        self.map=CubicSpline(np.r_[t,2*np.pi],np.r_[q,q[:1]],bc_type='periodic')

    def edges(self,side):
        p=self.r.p;v=self.r.ell*side;direction=1-2*side
        target=np.arange(self.spectral_n)*2*np.pi/self.spectral_n
        w=target.copy()
        for _ in range(12):
            q=self.map(w%(2*np.pi));qp=self.map(w%(2*np.pi),1)/p
            w-=(w-v*q/p-target)/(1-v*qp)
        error=np.max(abs(w-v*self.map(w%(2*np.pi))/p-target))
        if error>5e-13:
            raise ArithmeticError(f'circle inverse residual {error}')
        a=interpolate_periodic(self.table,w)
        G,T,N,B=np.split(a[:,:12],4,axis=1)
        k,q,qp=a[:,12],a[:,13],a[:,14];J=1-v*qp
        X=G-v*(B+q[:,None]*T)
        return np.stack([X,-direction*B,k[:,None]*q[:,None]**2*N/J[:,None]],axis=1)

class Cap:
    def __init__(self,ref,side,deg,sections):
        self.ref=ref;self.side=side
        self.scale=(1.,ref.R)[side]
        self.T=self.scale*(np.pi/2+ref.pieces[side].L)
        self.sphere=self.scale*np.pi/2
        st=np.unique(np.r_[np.linspace(0,self.sphere,sections+1),np.linspace(self.sphere,self.T,sections+1)])
        kv=np.r_[[0.]*6,(st[1:-1]/self.T)**2,[1.]*6]
        # Dropping the last three controls gives exact zero value, slope and
        # second derivative at the seam for every correction component.
        self.radial=BSpline(kv,np.eye(len(kv)-6)[:,:-3],5,axis=0)
        self.blocks=[(1,1+2*k) for k in range(-deg,deg+1)]+[(0,2*k) for k in range(deg+1)]

    def basis(self,s,t,full=True):
        x=s/self.T;q=x*x;d=1/self.T
        B=self.radial(q);Bs=self.radial(q,1)*(2*x*d)[:,None]
        Bss=self.radial(q,2)*(2*x*d)[:,None]**2+self.radial(q,1)*2*d*d
        out=[[] for _ in range(6 if full else 3)]
        for horiz,h in self.blocks:
            k=abs(h);p=x**k
            dp=k*d*x**max(0,k-1)
            ddp=k*max(0,k-1)*d*d*x**max(0,k-2)
            v=B*p[:,None];vs=Bs*p[:,None]+B*dp[:,None]
            vss=Bss*p[:,None]+2*Bs*dp[:,None]+B*ddp[:,None]
            C=np.cos(h*t);S=np.sin(h*t);Z=np.zeros_like(t)
            if horiz:
                ang=np.column_stack([C,S,Z]);at=h*np.column_stack([-S,C,Z])
            else:
                ang=np.column_stack([Z,Z,C]);at=np.column_stack([Z,Z,-h*S])
            for dest,(row,col) in zip(out,[(v,ang),(vs,ang),(v,at),(vss,ang),(vs,at),(v,-h*h*ang)]):
                dest.append(np.einsum('ri,aj->raji',row,col))
        return [np.concatenate(v,axis=3) for v in out]

    def define_seam(self,cylinder):
        n=cylinder.spectral_n;t=np.arange(n)*2*np.pi/n
        initial=self.ref.data(self.side,np.array([self.T]),t)[0]
        D=cylinder.edges(self.side)-np.stack([initial[k][0] for k in [0,1,3]],axis=1)
        freq=np.fft.fftfreq(n,1/n)
        C=np.fft.fft(D,axis=0)/n
        # Retain fixed low and high frequencies chosen by an explicit absolute
        # error bound on the actual second angular derivative of this seam.
        keep=np.max(abs(C),axis=(1,2))*(1+freq*freq)>2e-10
        keep[np.abs(freq)<=10]=True
        self.lift=(C[keep],freq[keep])
        removed=~keep;self.lift_tail=float(np.sum(np.max(abs(C[removed]),axis=(1,2))*(1+freq[removed]**2)))

    def given(self,s,t):
        base,p,V=self.ref.data(self.side,s,t);coef,freq=self.lift
        # The cardinal lift is supported away from the material pole. It
        # interpolates exactly the three normal derivatives at the fixed seam.
        width=.77*self.T;u=np.clip((s-self.T+width)/width,0,1)
        pol=np.array([[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]])
        pol=pol*np.array([1.,width,width**2])[:,None]
        R=[]
        for j in range(3):
            v=np.stack([np.polynomial.polynomial.polyval(u,np.polynomial.polynomial.polyder(c,j)) for c in pol],axis=1)/width**j
            R.append(v)
        e=np.exp(1j*freq[:,None]*t)
        A=[np.einsum('ha,hqc,h->aqc',e,coef,(1j*freq)**j,optimize=True).real for j in range(3)]
        for k,(jr,ja) in enumerate([(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]):
            base[k]+=np.einsum('rq,aqc->rac',R[jr],A[ja])
        return base,p,V

def coordinates(cap,kept=False):
    n=61 if kept else 13
    nodes=roots_legendre(n)[0]
    s=np.unique(np.r_[(nodes+1)*cap.sphere/2,cap.sphere+(nodes+1)*(cap.T-cap.sphere)/2,
                       cap.sphere,cap.T,cap.T*.23,cap.sphere*.0003])
    t=np.arange(41 if kept else 17)*np.pi/(2*(41 if kept else 17))+(1e-4 if kept else 0)
    return s,t

def measured(X,P,side):
    Y,S,U,SS,SU,UU=X
    N=np.cross(S,U)*(1-2*side);area=np.linalg.norm(N,axis=-1);N/=area[...,None]
    E=dot(S,S);F=dot(S,U);G=dot(U,U)
    l=dot(SS,N);m=dot(SU,N);n=dot(UU,N)
    H=(G*l+E*n-2*F*m)/(2*area**2);K=(l*n-m*m)/area**2
    eig=abs(H)+np.sqrt(np.maximum(0,H*H-K))
    P=P[:,None];G=G/P**2
    err=abs((E+G)/2-1)+np.hypot((E-G)/2,F/P)
    return dict(g=float(err.max()),k=float(eig.max()),support=float(dot(Y,N).min()),
                area=float((area/P).min()),radius=float(np.linalg.norm(Y,axis=-1).max()))

def fit(cap,amp,cylinder,deg,sec,out):
    cap.define_seam(cylinder);s,t=coordinates(cap)
    base,P,V=cap.given(s,t);B=cap.basis(s,t,True)
    raw=cap.ref.data(cap.side,s,t)[0][0]
    n=B[0].shape[-1]
    v=lstsq(B[0].reshape(-1,n),(raw+amp*V-base[0]).ravel(),cond=1e-9)[0]
    S=base[1].reshape(-1,3);U=(base[2]/P[:,None,None]).reshape(-1,3)
    D=B[1].reshape(-1,3,n);C=(B[2]/P[:,None,None,None]).reshape(-1,3,n)
    ratios=np.cos(np.minimum(s/cap.scale,np.pi/2))
    outer=(s>cap.sphere)
    ratios[outer]=np.cos(cap.ref.pieces[cap.side].angle((s[outer]-cap.sphere)/cap.scale)[0])
    pp=P[:,None,None];pr=ratios[:,None,None]
    CC0=[base[3],(base[4]-pr*base[2]/pp)/pp,(base[5]+pp*pr*base[1])/pp**2]
    pp=pp[...,None];pr=pr[...,None]
    CC1=[B[3],(B[4]-pr*B[2]/pp)/pp,(B[5]+pp*pr*B[1])/pp**2]
    cc0=[x.reshape(-1,3) for x in CC0];cc1=[x.reshape(-1,3,n) for x in CC1]
    reg=2e-7;Bmax=1/.35;focal_weight=.08
    def calc(v,jac=False):
        a=S+D@v;b=U+C@v
        e=dot(a,a);f=dot(a,b);g=dot(b,b)
        normal=np.cross(a,b);area=np.linalg.norm(normal,axis=1)
        if np.min(area)<1e-10:
            raise ValueError('trial became singular')
        normal/=area[:,None];det=area*area
        spatial=[x+d@v for x,d in zip(cc0,cc1)]
        ii=np.column_stack([dot(x,normal) for x in spatial])
        gram=np.column_stack([e,f,g])
        if jac:
            ngs=np.einsum('ai,ain->an',normal,D);ngu=np.einsum('ai,ain->an',normal,C)
            G=np.stack([2*np.einsum('ai,ain->an',a,D),np.einsum('ai,ain->an',a,C)+np.einsum('ai,ain->an',b,D),
                              2*np.einsum('ai,ain->an',b,C)],axis=1)
            H=[]
            for x,d in zip(spatial,cc1):
                c1=(g*dot(a,x)-f*dot(b,x))/det;c2=(e*dot(b,x)-f*dot(a,x))/det
                H.append(np.einsum('ai,ain->an',normal,d)-ngs*c1[:,None]-ngu*c2[:,None])
            H=np.stack(H,axis=1);rows=[G[:,0],G[:,1],G[:,2]]
        else:
            rows=[e-1,f,g-1]
        for sign in [-1,1]:
            matrix=sign*ii-Bmax*gram
            aa,ab,bb=matrix.T;w=.5*(aa-bb);rr=np.hypot(w,ab);eig=.5*(aa+bb)+rr
            if jac:
                frac=w/np.maximum(rr,1e-20);wt=np.stack([.5*(1+frac),ab/np.maximum(rr,1e-20),.5*(1-frac)],axis=1)
                rows.append(focal_weight*(eig>0)[:,None]*np.einsum('ai,ain->an',wt,sign*H-Bmax*G))
            else:
                rows.append(focal_weight*np.maximum(0,eig))
        return np.vstack(rows+[reg*np.eye(n)]) if jac else np.concatenate(rows+[reg*v])
    fit=least_squares(calc,v,jac=lambda v:calc(v,True),max_nfev=55,ftol=2e-12,gtol=3e-12,xtol=1e-12)
    c=fit.x;hs,ht=coordinates(cap,True);part=[];saved=[]
    for x in np.array_split(hs,8):
        z,pp,_=cap.given(x,ht);b=cap.basis(x,ht)
        X=[zj+bj@c for zj,bj in zip(z,b)]
        part.append(measured(X,pp,cap.side));saved.append(np.stack(X,axis=2))
    summary={key:(min if key in ['area','support'] else max)(v[key] for v in part) for key in part[0]}
    row=dict(side=cap.side,amp=amp,degree=deg,sections=sec,free=n,nfev=fit.nfev,
             cylinder_min_J=cylinder.minimum_J,cylinder_max_k=cylinder.maximum_k,
             seam_spectral_bound=cap.lift_tail,field=summary)
    np.savez_compressed(out/f'side-{cap.side}-degree-{deg}-amplitude-{amp:.4f}.npz',
            coefficients=c,radial_knots=cap.radial.t,blocks=cap.blocks,s=hs,angle=ht,
            six=np.concatenate(saved,axis=0),rim=cylinder.edges(cap.side),summary=json.dumps(row))
    return row

def main(args):
    out=args.out;out.mkdir(parents=True,exist_ok=True)
    ref=Reference();data=[]
    print('TRUE_REFERENCE',ref.p,ref.R,ref.ell,ref.center,ref.pole,flush=True)
    for amp in [.0005,.002,.008,.016,.035,.060]:
        cyl=Cylinder(ref,amp)
        for side in [0,1]:
            for deg,sections in [(2,2),(3,3)]:
                cap=Cap(ref,side,deg,sections)
                row=fit(cap,amp,cyl,deg,sections,out)
                data.append(row);print('ACTUAL_TWO_CAP',json.dumps(row),flush=True)
                (out/'whole-cap-progress.json').write_text(json.dumps(data,indent=2))
if __name__=='__main__':
    arg=argparse.ArgumentParser();arg.add_argument('--out',type=Path,required=True);main(arg.parse_args())
