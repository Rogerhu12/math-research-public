"""The full analytic elliptic waist, circular polar faces, and nonuniform annulus in one material disk."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.special import ellipe,ellipeinc
from scipy.integrate import cumulative_simpson
from scipy.special import hyp2f1

# Slots are value,r,u,rr,ru,uu. All products below differentiate one position.
class J:
    __array_priority__=1000
    def __init__(self,v):
        if isinstance(v,J):self.q=v.q;return
        a=np.asarray(v);self.q=(a,)+(np.zeros_like(a,dtype=float),)*5
    @classmethod
    def raw(cls,q):
        x=object.__new__(cls);x.q=tuple(q);return x
    @property
    def v(self):return self.q[0]
    def __add__(self,o):
        o=J(o);return J.raw([a+b for a,b in zip(self.q,o.q)])
    __radd__=__add__
    def __neg__(self):return J.raw([-a for a in self.q])
    def __sub__(self,o):return self+-J(o)
    def __rsub__(self,o):return J(o)+-self
    def __mul__(self,o):
        a,x,y,xx,xy,yy=self.q;b,u,v,uu,uv,vv=J(o).q
        return J.raw((a*b,x*b+a*u,y*b+a*v,xx*b+2*x*u+a*uu,xy*b+x*v+y*u+a*uv,yy*b+2*y*v+a*vv))
    __rmul__=__mul__
    def lift(self,v,d,e):
        a,x,y,xx,xy,yy=self.q
        return J.raw((v,d*x,d*y,d*xx+e*x*x,d*xy+e*x*y,d*yy+e*y*y))
    def __pow__(self,n):
        v=self.v
        if n==0:return J(np.ones_like(v))
        if n==1:return self
        return self.lift(v**n,n*v**(n-1),n*(n-1)*v**(n-2))
    def __truediv__(self,o):return self*(J(o)**-1.)
    def __rtruediv__(self,o):return J(o)*(self**-1.)
    def sin(self):return self.lift(np.sin(self.v),np.cos(self.v),-np.sin(self.v))
    def cos(self):return self.lift(np.cos(self.v),-np.sin(self.v),-np.cos(self.v))
    def atan(self):
        t=1+self.v**2;return self.lift(np.arctan(self.v),1/t,-2*self.v/t**2)
    def exp(self):
        a=np.exp(self.v);return self.lift(a,a,a)
    def pos(self):
        return J.raw([np.where(self.v>0,a,0.) for a in self.q])

def step(x,a,b):
    v=(x-a)/(b-a);y=10*v**3-15*v**4+6*v**5
    return J.raw([np.where(v.v<=0,0.,np.where(v.v>=1,float(i==0),t)) for i,t in enumerate(y.q)])

def jvars(r,u):
    z=np.zeros_like(r);o=np.ones_like(r)
    return J.raw((r,o,z,z,z,z)),J.raw((u,z,o,z,z,z))

class Ellipse:
    def __init__(self,c):
        self.a,self.b,self.c,self.h,self.h0,self.q0,self.rp=c
        self.m=1-(self.b/self.a)**2;self.R=(4*self.a*ellipe(self.m)+2*np.pi*self.c)/(2*np.pi)
    def arcinv(self,u):
        a,b,c=self.a,self.b,self.c;z=np.mod(u,2*np.pi);phi=z.copy()
        low=np.zeros_like(z);hi=np.full_like(z,2*np.pi)
        for j in range(34):
            ss=np.sin(phi);cs=np.cos(phi);v=np.sqrt((a*ss)**2+(b*cs)**2)
            turn=np.arctan2(a*ss,b*cs);turn=np.where(turn<0,turn+2*np.pi,turn)
            sx=a*(ellipeinc(phi-np.pi/2,self.m)+ellipe(self.m))+c*turn
            error=sx-self.R*z;ds=v+c*a*b/v**2
            lo=error<0;low=np.where(lo,phi,low);hi=np.where(lo,hi,phi)
            trial=phi-error/ds
            trial=np.where((trial>=low)&(trial<=hi),trial,(hi+low)/2)
            if np.max(abs(error))<2e-13:break
            phi=trial
        ss=np.sin(phi);cs=np.cos(phi);v=np.sqrt((a*ss)**2+(b*cs)**2);ds=v+c*a*b/v**2
        dv=(a*a-b*b)*ss*cs/v;ds2=dv*(1-2*c*a*b/v**3)
        return phi+(u-z),self.R/ds,-self.R**2*ds2/ds**3
    def waist(self,u):
        a,b,c=self.a,self.b,self.c;phi,_,_=self.arcinv(u)
        ss=np.sin(phi);cs=np.cos(phi);v=np.hypot(a*ss,b*cs);zero=np.zeros_like(u)
        N=np.stack([-b*cs/v,zero,-a*ss/v],axis=-1)
        T=np.stack([-a*ss/v,zero,b*cs/v],axis=-1)
        X=np.stack([a*cs,zero,b*ss],axis=-1)-c*N
        return X,T,N,c+v**3/(a*b)
    def material(self,r,u):
        a,b=self.a,self.b;uu=u.v
        sc=((1-step(r,.59,.735))*np.log(b/a)).exp()
        cs=u.cos();sn=u.sin();rad=r*((sc*cs)**2+sn**2)**.5
        angle=u+(((1-sc)*sn*cs)/(sc*cs**2+sn**2)).atan()
        phi,ph1,ph2=self.arcinv(uu);angle+=step(rad,.74,.795)*(u.lift(phi,ph1,ph2)-u)
        return rad,angle

    def closed(self,rr,uu):
        r,u=jvars(rr,uu);a,b,c,h,h0,q0,rp=self.a,self.b,self.c,self.h,self.h0,self.q0,self.rp
        rad,angle=self.material(r,u)
        t=rad.atan()+(np.pi/4)*step(rad,.65,1.)
        co,si=t.cos(),t.sin();ct,st=angle.cos(),angle.sin()
        A=[si**2/(1-q0),h*h*co**2/(h*h-h0*h0),si**2*((a*ct)**2+(b*st)**2)+32*h*h*co**2]
        B=[q0/(1-q0),h0*h0/(h*h-h0*h0),32*h*h+rp*rp]
        av=np.stack([k.v for k in A]);bv=np.array(B)[:,None]
        with np.errstate(divide='ignore'):hi=np.min(np.where(av>0,(1+bv)/av,np.inf),axis=0)
        lo=np.zeros_like(hi)
        for i in range(53):
            mid=(lo+hi)/2;ex=np.maximum(0.,av*mid-bv);flag=np.sum(ex**4,axis=0)<1
            lo=np.where(flag,mid,lo);hi=np.where(flag,hi,mid)
        ww=(lo+hi)/2;w=J(ww);den=4*np.sum(np.maximum(0.,av*ww-bv)**3*av,axis=0)
        for i in range(2):
            defect=sum((v*w-k).pos()**4 for v,k in zip(A,B))-1
            defect=J.raw((np.zeros_like(ww),)+defect.q[1:])
            w-=defect/den
        v=w**.5;X=a*v*si*ct;Y=h*v*co;Z=b*v*si*st
        q=(X/a)**2+(Z/b)**2;v1=((q-q0)/(1-q0)).pos()**3/(1-q0)
        v2=((Y**2-h0*h0)/(h*h-h0*h0)).pos()**3/(h*h-h0*h0)
        v3=(X**2+Z**2+32*(Y**2-h*h)-rp*rp).pos()**3
        n=[X*(v1/a**2+v3),Y*(v2+32*v3),Z*(v1/b**2+v3)]
        ln=sum(k**2 for k in n)**.5
        G=[p+c*v/ln for p,v in zip((X,Y,Z),n)]
        W=np.stack([np.stack(k.q,axis=1) for k in G],axis=2)
        yy=np.stack(Y.q,axis=1)
        return W,yy


def shoulder(E,n,steps,max_lam=.12,stop=.20):
    u=2*np.pi*np.arange(n)/n;X,T,N,rho=E.waist(u);V=np.zeros_like(X);V[:,1]=1
    state=np.column_stack([rho,rho,T,V,N,np.zeros_like(X)])
    wave=1j*np.arange(n//2+1)/E.R;wave[-1]=0
    def rhs(z,Y):
        r,s=Y[:,0],Y[:,1];d=max_lam*z;J2=1+max_lam**2*z**4/6;J=J2**.5
        beta=max_lam**2*z**3/(3*J2)
        rx,sx=np.fft.irfft(np.fft.rfft(Y[:,:2],axis=0)*wave[:,None],n=n,axis=0).T
        relax=(s-r)/(2*z) if z else np.zeros(n)
        vr=-d*s*rx/J2+relax+beta*s*(1+d*d*r*r)
        vs=d*r*sx/J2-relax+beta*r*(1+d*d*s*s)
        m=d*(r-s)/(r+s);nn=-2*d*d*r*s/(r+s)
        t,v,no=Y[:,2:5],Y[:,5:8],Y[:,8:11]
        return np.column_stack([vr,vs,m[:,None]*no/J,nn[:,None]*no/J,
                                -(m[:,None]*t+nn[:,None]*v)/J,(v-V)/J])
    za=np.linspace(0,stop,steps+1);l=cumulative_simpson(1/np.sqrt(1+max_lam**2*za**4/6),x=za,initial=0)
    seq=[];idx=[]
    for i,z in enumerate(za):
        if i%4==0 or i==steps:
            r,s=state[:,0],state[:,1];nn=-2*(max_lam*z)**2*r*s/(r+s)
            seq.append(np.stack([state[:,11:14],state[:,5:8]-V,nn[:,None]*state[:,8:11]],axis=0));idx.append(i)
        if i==steps:break
        dz=za[i+1]-z;a=rhs(z,state);b0=rhs(z+dz/2,state+dz*a/2)
        c0=rhs(z+dz/2,state+dz*b0/2);dd=rhs(z+dz,state+dz*c0)
        state+=dz*(a+2*b0+2*c0+dd)/6
    y=np.asarray(seq);ind=np.array(idx);gain=np.diag([1.]*3)
    return l[ind],u,y


class Developed:
    def __init__(self,l,u,y):
        self.l=l;self.u=u;self.n=len(u);self.F=np.fft.rfft(y,axis=2)/self.n
        self.wave=np.arange(len(u)//2+1);self.scale=np.full(len(self.wave),2.);self.scale[[0,-1]]=1
    def get(self,l,u):
        # Three consistent radial jets of one quintic position at the angular Fourier data.
        out=np.zeros((len(l),6,3));left=np.clip(np.searchsorted(self.l,l,side='right')-1,0,len(self.l)-2)
        for j in np.unique(left):
            for rev in (False,True):
                sel=(left==j)&((l>(self.l[j]+self.l[j+1])/2)==rev)
                if not np.any(sel):continue
                a,b=(j+1,j) if rev else (j,j+1);h=self.l[b]-self.l[a];t=((l[sel]-self.l[a])/h)[:,None]
                E=np.exp(1j*u[sel,None]*self.wave)*self.scale
                vec=np.vstack([self.F[a],self.F[b]]).transpose(1,0,2).reshape(len(self.wave),18)
                for k in range(3):
                    val=((E*(1j*self.wave)**k)@vec).real.reshape(-1,6,3)
                    y,v,w,y1,v1,w1=val.transpose(1,0,2)
                    dv=h*v;dv1=h*v1;dw=h*h*w;dw1=h*h*w1;delta=y1-y
                    A=10*delta-6*dv-4*dv1-1.5*dw+.5*dw1
                    B=-15*delta+8*dv+7*dv1+1.5*dw-dw1;C=6*delta-3*dv-3*dv1-.5*dw+.5*dw1
                    out[sel,(0,2,5)[k]]=y+t*(dv+t*(dw/2+t*(A+t*(B+t*C))))
                    if k<2:out[sel,(1,4)[k]]=(dv+t*(dw+t*(3*A+t*(4*B+t*5*C))))/h
                    if k==0:out[sel,3]=(dw+t*(6*A+t*(12*B+t*20*C)))/(h*h)
        return out


def actual(E,G,r,u,width):
    W,y=E.closed(r,u);sel=(y[:,0]>.40)&(y[:,0]<.40+2*width)&(r>.795)
    if not np.any(sel):return W
    R,U=jvars(r[sel],u[sel]);L=J.raw(tuple(y[sel].T))-.4;cs=1-step(L,width,2*width)
    dx=G.get(L.v,u[sel])
    # get slots are here l,u,ll,lu,uu, then pull l=Y(r,u)-.4.
    for k in range(3):
        vec=dx[:,:,k];dr,du,drr,dru,duu=L.q[1:]
        A=J.raw((vec[:,0],vec[:,1]*dr,vec[:,2]+vec[:,1]*du,
            vec[:,3]*dr**2+vec[:,1]*drr,vec[:,4]*dr+vec[:,3]*dr*du+vec[:,1]*dru,
            vec[:,5]+2*vec[:,4]*du+vec[:,3]*du**2+vec[:,1]*duu))
        W[sel,:,k]+=np.stack((cs*A).q,axis=1)
    return W


def price(E,G,nr,nu,off,width,quad,lam):
    u=(np.arange(nu)+off)*2*np.pi/nu
    # A separate Cartesian polar neighborhood belongs to the exact Euclidean face.
    rad=np.unique(np.r_[np.linspace(.001,1,nr),np.linspace(.45,.60,31),np.linspace(.795,.88,45)])
    g_rows=[];A_rows=[];Xt=[];row_report=[];src=[];hard=[];pole=[];quadrature=2*np.pi*np.arange(quad)/quad
    for r in rad:
        W=actual(E,G,np.full(nu,r),u,width);X=W[:,0];T=W[:,1:3];g=T@T.transpose(0,2,1)
        cr=np.cross(T[:,0],T[:,1]);aa=np.linalg.norm(cr,axis=1);N=cr/aa[:,None]
        bb=np.einsum('ni,nki->nk',N,W[:,3:]);II=bb[:,[0,1,1,2]].reshape(-1,2,2)
        iv=np.linalg.inv(np.linalg.cholesky(g));k=np.linalg.eigvalsh(iv@II@iv.transpose(0,2,1))
        fixed=actual(E,G,np.full(quad,r),quadrature,width);tg=fixed[:,1:3]@fixed[:,1:3].transpose(0,2,1)
        mean=np.mean(tg,axis=0)
        if r<=.5:
            target=np.diag([E.b**2,(E.b*r)**2]);ig=np.linalg.inv(np.linalg.cholesky(target))
            pole.append(float(abs(np.linalg.eigvalsh(ig@g@ig.T)-1).max()));mean=target
        rj,_=jvars(np.array([r]),np.array([0.]));tj=rj.atan()+(np.pi/4)*step(rj,.65,1.)
        if r>.795:
            yy=E.h*tj.cos()/tj.sin()
            if yy.v[0]<.4+1.25*width:
                ll=max(0.,yy.v[0]-.4);depth=ll
                for _ in range(3):depth-=(depth*hyp2f1(.25,.5,1.25,-lam**2*depth**4/6)-ll)*np.sqrt(1+lam**2*depth**4/6)
                target=np.diag([yy.q[1][0]**2,E.R**2*(1+lam**2*depth**4/6)])
                ig=np.linalg.inv(np.linalg.cholesky(target))
                if ll<=width:hard.append(float(abs(np.linalg.eigvalsh(ig@g@ig.T)-1).max()))
                q=np.clip((ll-width)/(.25*width),0.,1.);weight=q**3*(10-15*q+6*q*q)
                mean=(1-weight)*target+weight*mean
        gg=np.linalg.inv(np.linalg.cholesky(mean));v=np.linalg.eigvalsh(gg@g@gg.T)
        g_rows.append(mean);A_rows.append(aa.mean());Xt.append(X);src.append(W)
        row_report.append((r,float(abs(v-1).max()),float(abs(k).max()),float(2*np.linalg.norm(X,axis=1).max())))
    rr=np.asarray(row_report)
    return dict(canonical_radius=rad,true_material_angle=u,position_six=np.asarray(src),actual_mean_gram=np.asarray(g_rows),
                mean_area_density=np.asarray(A_rows),radial_diagnostics=rr),dict(nr=len(rad),nu=nu,ordinary_gram=float(rr[:,1].max()),
         worst_gram_radius=float(rr[np.argmax(rr[:,1]),0]),kmax=float(rr[:,2].max()),sample_center_diameter=float(rr[:,3].max()),
         true_hard_gram=max(hard),true_flat_pole_gram=max(pole),material_quarter_chord_loss=E.a-E.b,positive_width=int(np.sum((rad>.795)&(rad<.87))))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    E=Ellipse(cfg['shape']);records=[]
    nf=cfg['shoulder_angle_count'];steps=cfg['shoulder_depth_steps']
    l,u,z=shoulder(E,nf,steps,cfg['lambda'],2.1*cfg['width'])
    G=Developed(l,u,z)
    np.savez_compressed(out/'elliptic-common-shoulder-one-position.npz',meridian_arclength=l,angle=u,position_radial_jet=z,
                        shape=np.asarray(cfg['shape']),lam=cfg['lambda'],width=cfg['width'])
    for i,(nr,nu,off) in enumerate(cfg['cases']):
        arr,report=price(E,G,nr,nu,off,cfg['width'],cfg['fixed_comparison_angular_quadrature'],cfg['lambda'])
        print('NEW_COMPLETE_ELLIPTIC_WORLD',json.dumps(report),flush=True);records.append(report)
        np.savez_compressed(out/f'elliptic-seed-measurement-{i}.npz',**arr)
        (out/'summary.json').write_text(json.dumps(records,indent=2))


if __name__=='__main__':main()
