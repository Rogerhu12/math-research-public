"""Second and third Cartesian metric equations on a physical mirrored Hermite sphere."""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from hermite_mirror_waist import Model,XB,AA,A,JOIN,DS,GAMMA,step,linear_ramp

OUT=Path("mirror_jet_native")
OUT.mkdir(exist_ok=True)
J=15
NQ=64
m=np.arange(J+1)
ij=1j*m
q=2*np.pi*np.arange(NQ)/NQ
x={(1,0):.5,(0,1):.5}
y={(1,0):-.5j,(0,1):.5j}


def add(*items):
    out={}
    for multiplier,poly in items:
        for k,v in poly.items():
            out[k]=out.get(k,0.)+multiplier*v
    return {k:v for k,v in out.items() if v!=0}


def mul(a,b):
    out={}
    for (i,j),v in a.items():
        for (k,l),w in b.items():
            key=(i+k,j+l)
            out[key]=out.get(key,0.)+v*w
    return out


def der(a,axis):
    out={}
    for (i,j),v in a.items():
        for key,h in [((i-1,j),i*(1 if axis==0 else 1j)),
                      ((i,j-1),j*(1 if axis==0 else -1j))]:
            if h:out[key]=out.get(key,0.)+v*h
    return out


def prim(a,b):
    z=add((1,mul(x,a)),(1,mul(y,b)))
    return {k:v/sum(k) for k,v in z.items()}


def central(jets,harm,curv):
    n=len(jets)
    def product(i,j):
        items=[]
        for e in range(n):
            for comp in range(3):
                items.append((-.5,mul(der(jets[e][comp],i),der(jets[n-1-e][comp],j))))
        return add(*items)
    xx,xy,yy=product(0,0),product(0,1),product(1,1)
    incompat=add((1,der(der(xx,1),1)),(-2,der(der(xy,0),1)),(1,der(der(yy,0),0)))
    f={(i+1,j+1):-v/(4*curv*(i+1)*(j+1)) for (i,j),v in incompat.items()}
    for i,v in enumerate(harm):
        if i==0:f[0,0]=f.get((0,0),0)+v.real
        else:
            f[i,0]=f.get((i,0),0.)+v
            f[0,i]=f.get((0,i),0.)+np.conj(v)
    fx,fy=der(f,0),der(f,1)
    p=add((1,xx),(-curv,mul(x,fx)))
    h=add((1,xy),(-curv/2,mul(x,fy)),(-curv/2,mul(y,fx)))
    r=add((1,yy),(-curv,mul(y,fy)))
    alpha=prim(add((1,der(p,1)),(-1,der(h,0))),
               add((1,der(h,1)),(-1,der(r,0))))
    u,v=prim(p,add((1,h),(1,alpha))),prim(add((1,h),(-1,alpha)),r)
    errors=[add((1,der(u,0)),(-1,p)),add((1,der(v,1)),(-1,r)),
            add((.5,der(u,1)),(.5,der(v,0)),(-1,h))]
    return [u,v,f],max((abs(z) for e in errors for z in e.values()),default=0.)


def ring(poly,r):
    z=np.exp(1j*q)*r
    return np.real(sum((v*z**i*np.conj(z)**j for (i,j),v in poly.items()),np.zeros(NQ)))


def fft(g):return np.fft.rfft(g,axis=-1)[...,:J+1]/NQ
def world(f):return np.fft.irfft(f,n=NQ,axis=-1)*NQ
def dot(a,b):return np.sum(a*b,axis=0)


class Background:
    def __init__(self,row,basis):
        self.mod=Model(basis,row["height"],row["width"],row["ease"])
        mt=self.mod;T=row["roots"][0]["T"];self.length=row["roots"][0]["cone"]
        self.T=T;self.height=row["height"];self.width=mt.width;self.ease=mt.ease
        z=mt.boundary(T)
        _,_,_,b,wb,self.wc,self.join=z
        self.b=b;self.wb=wb;self.rc=np.exp(JOIN)+self.length
        self.rho,self.q=basis
        self.y1=np.log(self.rho)-DS/2;self.r0=b*np.exp(self.y1)
        def cs(y,z):
            v,k=z
            return np.array([1,2*AA*k+v*v-A-k*k])/k
        self.core=solve_ivp(cs,(0.,-2*DS-.002),[XB,self.q],method="DOP853",
                    dense_output=True,rtol=1e-13,atol=1e-15).sol
        self.bounds=[self.y1,self.y1+DS,-2*DS,-DS,0.]
        self.v=solve_ivp(lambda t,_:[self.kap(t)],(0.,self.y1),[np.log(wb)],method="DOP853",
                    max_step=DS/10,dense_output=True,rtol=1e-13,atol=1e-15).sol
        self.curv=np.exp(self.v(self.y1)[0])/self.r0
        poleamp=mt.cap[3][:,0]/self.r0**np.array([2,5])
        self.famp=poleamp
        def radius(t,_):
            theta=self.angle(t)[0]
            return [self.rc*self.width*np.cos(theta)]
        self.turnR=solve_ivp(radius,(0.,1.),[self.rc],dense_output=True,method="DOP853",
                       rtol=1e-13,atol=1e-15,max_step=.025).sol
        self.rw=self.turnR(1.)[0]
        self.parts=[(l,r,self.cap) for l,r in zip(self.bounds[:-1],self.bounds[1:])]
        self.parts.extend([(XB,T,self.mid),(0.,JOIN,self.splice),(0.,self.length,self.cone),
                          (0.,1.,self.turn),(0.,.12*self.rw,self.cylinder)])
    def angle(self,t):
        h,dh=linear_ramp(t,self.ease);a0=np.arctan(self.wc)
        return a0+(np.pi/2-a0)*h,(np.pi/2-a0)*dh
    def kap(self,y):
        a=step(np.clip((y-self.y1)/DS,0,1))[0]
        c=step(np.clip((y+2*DS)/DS,0,1))[0]
        X,Q=self.core(max(-2*DS,y))
        return (1-c)*(1+(GAMMA-1)*a)+c*(X*X-A)/Q**2
    def ray(self,r,w,logder,dr):
        p=1/np.hypot(1.,w);c=w*p
        return r,p,c,logder*w*p**3,dr/p
    def cap(self,y):
        r=self.b*np.exp(y);w=np.exp(self.v(y)[0])
        return self.ray(r,w,self.kap(y)/r,r)
    def mid(self,t):
        r,rx=self.mod.raw(t);w=self.wb*np.exp(-2*AA*(t-XB))*rx/self.q
        return self.ray(self.b*r,w,(t*t-A)*r/(self.b*rx**2),self.b*rx)
    def splice(self,y):
        v=self.join.sol(y);t,Q=v[:2];r=np.exp(y)
        return self.ray(r,np.exp(v[2]),(t*t-A)*(1-step(y/JOIN)[0])/(Q**2*r),r)
    def cone(self,t):return self.ray(np.exp(JOIN)+t,self.wc,0.,1.)
    def turn(self,t):
        a,d=self.angle(t)
        return self.turnR(t)[0],np.cos(a),np.sin(a),d/(self.rc*self.width),self.rc*self.width
    def cylinder(self,t):return self.rw,0.,1.,0.,1.


def read_state(z,geo,masks,want=False):
    r,p,c,km,_=geo
    n=len(z)
    qs=[];ss=[];sqs=[];fs=[];az=[];out=np.zeros_like(z)
    for k in range(n):
        active=masks[k]
        amps=z[k,0]*active;omega=z[k,1]*active
        if k:
            aa=-.5*sum(dot(ss[i],ss[k-1-i]) for i in range(k))
            bb=-sum(dot(ss[i],qs[k-1-i]) for i in range(k))
            cc=-.5*sum(dot(qs[i],qs[k-1-i]) for i in range(k))/r
            ccs=(-sum(dot(sqs[i],qs[k-1-i]) for i in range(k))-p*cc)/r
            A0,B0,C0,CS=fft(np.array([aa,bb,cc,ccs]))
        else:A0,B0,C0,CS=np.zeros((4,J+1),complex)
        for row in (A0,B0,C0,CS):row[~active]=0.
        a=amps+C0;a[0]=C0[0]
        b=np.empty_like(a);b[0]=amps[0];b[1:]=-amps[1:]/ij[1:]
        f=omega-p*C0/c
        us=(-(m*m-1)*p*amps-m*m*c*omega-ij*B0)/r
        os=A0/c-p*us/c-km*C0/c**2
        os[0]=A0[0]/c-km*C0[0]/c**2
        us[0]=(B0[0]+p*b[0])/r
        as_=us+CS;as_[0]=CS[0]
        bs=np.empty_like(b);bs[0]=us[0];bs[1:]=-us[1:]/ij[1:]
        f_s=os+km*C0/c**2-p*CS/c
        ss.append(world(np.array([as_,bs,f_s])))
        qs.append(world(np.array([ij*a-b,ij*b+a,ij*f])))
        sqs.append(world(np.array([ij*as_-bs,ij*bs+as_,ij*f_s])))
        fs.append(f);az.append((a,b,f))
        out[k]=np.array([us,os])
    if want:return np.array(fs),az
    return out


def initial(bg,harms):
    prev=[];state=[];qq=[];err=0.
    r=bg.r0;p=1/np.hypot(1,bg.curv*r);c=bg.curv*r*p
    for k,H in enumerate(harms):
        xyz,e=central(prev,H,bg.curv);prev.append(xyz)
        val=[ring(v,r) for v in xyz]
        a,b,f=fft(np.array([np.cos(q)*val[0]+np.sin(q)*val[1],
                           -np.sin(q)*val[0]+np.cos(q)*val[1],val[2]]))
        C0=fft(-.5*sum((dot(qq[i],qq[k-1-i]) for i in range(k)),np.zeros(NQ))/r)
        U=a-C0;U[0]=b[0];omega=f+p*C0/c
        state.append([U,omega])
        qq.append(world(np.array([ij*a-b,ij*b+a,ij*f])))
        # This diagnostic is in raw monomial coefficient units.
        err=max(err,e)
    return np.array(state),err


def run(bg,harms,refine):
    state,e=initial(bg,harms);shape=state.shape
    spectra=[];masks=[]
    for k,h in enumerate(harms):
        support=set(np.nonzero(h)[0]);support|={-j for j in support}
        for i in range(k):support|={u+v for u in spectra[i] for v in spectra[k-i-1]}
        spectra.append(support)
        masks.append(np.array([j in support for j in m]))
        state[k,:,~masks[-1]]=0.
    for l,r,geo in bg.parts:
        def fun(t,z):
            g=geo(t)
            return g[-1]*read_state(z.reshape(shape),g,masks).ravel()
        v=solve_ivp(fun,(l,r),state.ravel(),method='DOP853',rtol=2e-11/refine,
                    atol=1e-12/refine,max_step=(r-l)/(7*refine))
        if not v.success:raise RuntimeError(v.message)
        state=v.y[:,-1].reshape(shape)
    fs,az=read_state(state,bg.cylinder(0.),masks,True)
    return fs,e


def main():
    rows=json.loads(Path('mirror_parent/records.json').read_text())
    row=next(x for x in rows if x['height']==.45 and x['width']==1.25 and x['ease']==.06)
    bg=Background(row,row['source'])
    jobs=[]
    for re in (1,2):
        H=np.zeros(J+1,complex);H[1:]=.5/bg.r0**m[1:]
        lin=run(bg,[H],re)[0][0]
        for a,b in [(1,0),(0,1),(1,1),(.75,-.5)]:
            h=np.zeros(J+1,complex);h[2]=.5*a*bg.famp[0];h[5]=-.5j*b*bg.famp[1]
            zero=np.zeros_like(h)
            f2,e=run(bg,[h,zero],re)
            hc=np.zeros_like(h);hc[0]=-f2[1,0].real
            for j in [3,4,7,10]:
                if abs(lin[j])<1e-10:raise ValueError('required harmonic has tiny transfer')
                hc[j]=-f2[1,j]*H[j]/lin[j]
            f3,e3=run(bg,[h,hc,zero],re)
            hz=np.zeros_like(h);hz[0]=-f3[2,0].real
            for j in [1,6,8,9,12,15]:
                if abs(lin[j])<1e-10:raise ValueError('required third harmonic has tiny transfer')
                hz[j]=-f3[2,j]*H[j]/lin[j]
            mod=np.column_stack([f3[0],f3[1],f3[2]])
            np.savez_compressed(OUT/f'closure_{re}_{a}_{b}.npz',response=lin,jet=mod,
                              second=hc,thirdNonresonant=hz,physical=[bg.r0,bg.curv,bg.rw])
            rec=dict(refine=re,weights=[a,b],modes2_5=[2*f3[2,2].real,-2*f3[2,5].imag],
                     firstWaist=float(max(abs(f3[0]))),secondWaist=float(max(abs(f3[1]))),
                     otherThirdMax=float(max(abs(f3[2,j]) for j in [0,1,3,4,6,7,8,9,10,11,12,13,14,15])),
                     minSecondTransfer=float(min(abs(lin[j]) for j in [3,4,7,10])),
                     polePolynomialCoefficientResidual=float(max(e,e3)),truePoleCurvature=bg.curv)
            jobs.append(rec)
            (OUT/'state.json').write_text(json.dumps(jobs,allow_nan=False))
            print('MIRROR_JET '+json.dumps(rec,allow_nan=False),flush=True)
    print('ALL_MIRROR_JET '+str(len(jobs)),flush=True)


if __name__=='__main__':main()
