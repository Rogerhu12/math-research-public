"""Whole Cartesian disk matched to a developed material mouth with no mirror projection."""
import numpy as np, json, sys, hashlib, time
from pathlib import Path
from scipy.spatial.transform import Rotation
from scipy import sparse as sp
from scipy.special import betaln,betainc
from scipy.linalg import null_space
from scipy.interpolate import BSpline,make_interp_spline
import r940_release_the_signed_radial_density_of_the_full_disk_using_the_018_true_rim_and_all_preserved_layers as core
from r940_release_the_signed_radial_density_of_the_full_disk_using_the_018_true_rim_and_all_preserved_layers import dot,length,mul,dens,out,pairs,solve,outer
pi=np.pi
class Material:
    def __init__(self,z,n):
        self.n=n
        w=z["state"]
        r,p,a,q=w[:,:4].T
        P=float(z["period"]);J=float(z["J"]);j=float(z["Jp"])
        self.j=J*P/(2*pi);self.q=j*P/(2*pi)
        s=z["initial_arclength"]+q
        u=(2*pi/P)*s
        assert np.all(np.diff(np.r_[u,u[0]+2*pi])>0)
        X,E,V,N=np.split(w[:,4:],4,axis=1)
        F=np.stack([X,-V,-mul(p*p/r,N),E,N],axis=1)
        phi=2*pi*np.arange(n)/n
        curve=make_interp_spline(np.r_[u,u[0]+2*pi],np.concatenate([F,F[:1]]),k=5,bc_type='periodic')
        base=curve(phi)
        self.c=np.fft.rfft(base[:,:3],axis=0).transpose(1,0,2)/n
        f=np.arange(n//2+1)
        t=np.fft.irfft(self.c[0]*(n*1j*f[:,None]),n=n,axis=0)
        Vt=np.fft.irfft(self.c[1]*(n*1j*f[:,None]),n=n,axis=0)
        m=make_interp_spline(np.r_[u,u[0]+2*pi],np.r_[p/r,p[0]/r[0]],k=5,bc_type='periodic')(phi)
        out(nodes=n,J=self.j,slope=self.q,period=P,minimum_angle_step=float(np.min(np.diff(u))),
            position_trace=float(length(t-self.j*base[:,3]).max()),
            inward_trace=float(length(Vt+self.q*base[:,3]-self.j*mul(m,base[:,4])).max()),
            turn_rate_max=float((a*r/self.j).max()),max_mean=float(np.linalg.norm(X.mean(axis=0))))
    def basis(self,y,ia):
        # Keep every input harmonic; discard no high-frequency part of the rim.
        n=self.n;f=np.arange(n//2+1);p=np.maximum(3,f)
        a=2*pi*ia/n
        v=np.zeros((6,len(y),len(a),3,21))
        t=y[:,None]
        for i,(dy,da) in enumerate(pairs):
            h=outer(y,p,dy)
            for k in range(3):
                block=(self.c[k]*((1j*f)**da*n)[:,None])
                # For the real Nyquist component use the cosine interpolant.
                if not da%2:block[-1]=block[-1].real
                for start in range(0,len(y),6):
                    rg=slice(start,start+6)
                    val=np.fft.irfft(h[k][rg,:,None]*block[None],n=n,axis=1)
                    v[i,rg,:,:,k]=val[:,ia]
            h0,h1,h2=[z[:,0,None] for z in h]
            b0=(float(dy==0)-h0)*float(da==0)
            b1=(t if dy==0 else float(dy==1))-h0-h1
            b2=(.5*t*t if dy==0 else t if dy==1 else 1.)-.5*h0-h1-h2
            co=(2**da)*np.cos(2*a+da*pi/2)
            si=(2**da)*np.sin(2*a+da*pi/2)
            basis=[b0,b1*np.cos(a+da*pi/2),b1*np.sin(a+da*pi/2),
                   -b2*(float(da==0)+co)/2,-b2*si,-b2*(float(da==0)-co)/2]
            for j,b in enumerate(basis):
                v[i,:,:,:,3+3*j:6+3*j]=b[:,:,None,None]*np.eye(3)
        return v.reshape(6,-1,3,21)

class Density:
    def __init__(self,cfg,curve):
        n=cfg['order'];i=np.arange(n+1)
        self.j=curve.j;self.q=curve.q
        self.a=1+i;self.b=n+2-i
        self.m=np.exp(betaln(self.a+.5,self.b)-betaln(self.a,self.b))
        Q=np.array([np.ones_like(self.m),self.m,np.eye(n+1)[0]])
        self.right=Q.T@np.linalg.inv(Q@Q.T);self.Z=null_space(Q)
        self.start=np.r_[cfg['pole'],np.zeros(n-2)]
        assert len(self.start)==10+n-2
    def matrix(self,y):
        a,b=self.a,self.b
        return y[:,None]*betainc(a,b,y[:,None]**2)-self.m*betainc(a+.5,b,y[:,None]**2)
    def values(self,x,M,y):
        cx,cm,cy,L=x[6:10];n=len(x)
        if not 1.33<L<3.3 or max(abs(x[:3]))>2.:raise ValueError('bad length or center')
        dL=np.eye(n)[9]/L
        pole=(cx*cy-cm**2)/(2*self.b[0]*L**2)
        dp=np.r_[np.zeros(6),cy,-2*cm,cx,np.zeros(n-9)]/(2*self.b[0]*L**2)-2*pole*dL
        w=self.right@np.array([1+self.q,self.q+self.j/L,pole])+self.Z@x[10:]
        dw=self.right@np.array([0*dL,-self.j/L*dL,dp]);dw[:,10:]+=self.Z
        self.dw=dw
        F=y-M@w
        if np.min(F/y)<.1:raise ValueError('bad radial metric')
        return L,L*F,dL,dL[None,:]-(M@dw)/F[:,None],w

def polar(x):
    P=x[:3];A,B,N=Rotation.from_rotvec(x[3:6]).as_matrix().T
    cx,cm,cy,L=x[6:10]
    return np.r_[1.,L,L*L,P,L*A,L*B,cx*N,cm*N,cy*N]

class Layer(core.Layer):
    def __init__(self,nr,na):
        self.r=core.radial(nr);self.a=np.linspace(0,2*pi,na+1)
        self.rad=BSpline(np.r_[[0.]*5,self.r,[1.]*5],np.eye(nr+5)[:,3:-3],5)
        ang=BSpline(2*pi*np.arange(-3,na+4)/na,np.eye(na)[np.arange(-1,na+2)%na],3)
        self.ang=[ang]*3
        self.sizes=[(nr-1)*na]*3
        self.coef=np.zeros(sum(self.sizes))

class Grid:
    def __init__(self,cfg,rho,curve,b,y,ia):
        self.M=rho.matrix(y);self.rho=rho;self.y=y;self.a=ia*(2*pi/curve.n);self.cfg=cfg
        self.C=curve.basis(y,ia);self.layer=b
        self.ops=b.ops(y,self.a)
        self.nu=len(rho.start)
    def eval(self,x,jac=False,detail=False):
        cx,cm,cy=x[6:9];L,J,dL,dJ,w=self.rho.values(x[:self.nu],self.M,self.y)
        J=J.repeat(len(self.a));dJ=dJ.repeat(len(self.a),axis=0)
        basis=polar(x)
        if jac:
            comb=np.zeros((21,self.nu))
            for j,v in enumerate(np.eye(10)*1e-5):
                comb[:,j]=(polar(x[:10]+v)-polar(x[:10]-v))/2e-5
        jets=self.C@basis+self.layer.jets(self.ops,x[self.nu:])
        X,S,T,P,Q,Z=jets
        U=S/L;V=T/J[:,None];A=P/L**2;B=Q/(L*J[:,None]);C=Z/J[:,None]**2
        cr=np.cross(U,V);area=length(cr)
        if area.min()<1e-7:raise ValueError('singular')
        N=cr/area[:,None]
        E=dot(U,U);F=dot(U,V);G=dot(V,V);D=area**2
        b0=-dot(N,A);b1=-dot(N,B);b2=-dot(N,C)
        r=self.cfg['R'];axis=np.array(self.cfg['axis'])
        rad=length(X);flow=dot(N*axis,X-r*N)
        outv=[];blocks=[]
        def add(value,deriv,idx=None,scale=1.,smooth=0.):
            if idx is None:idx=slice(None)
            if not smooth:g=value[idx]*scale
            else:
                idx=value/smooth > -12
                v=value[idx]/smooth
                g=np.logaddexp(0.,v)*(smooth*scale)
                scale=scale/(1+np.exp(-v))
            if not len(g):return
            outv.append(g)
            if not jac:return
            # Partials w.r.t. X,U,V,A,B,C,N. Missing slots are identically zero.
            grad=deriv(idx)
            if 6 in grad:
                d=grad.pop(6);n=N[idx];q=(d-mul(dot(d,n),n))/area[idx,None]
                grad[1]=grad.get(1,0)+np.cross(V[idx],q)
                grad[2]=grad.get(2,0)+np.cross(q,U[idx])

            dd=np.zeros((len(g),21));col=[None]*3
            logL=np.zeros(len(g));logJ=logL.copy()
            for t,z in grad.items():
                a,b=pairs[t]
                zz=z/((L**a)*(J[idx,None]**b))
                df=dot(zz,jets[t,idx])
                logL-=a*df;logJ-=b*df
                dd+=np.einsum('ik,ikj->ij',zz,self.C[t,idx])
                for l in range(3):
                    tmp=self.ops[t][l][idx].multiply(zz[:,l,None]).tocsr()
                    col[l]=tmp if col[l] is None else col[l]+tmp
            dense=dd@comb+logL[:,None]*dL+logJ[:,None]*dJ[idx]
            tab=sp.hstack([sp.csr_matrix(dense),*col],format="csr")
            blocks.append(tab.multiply(scale[:,None]).tocsr() if smooth else tab*scale)

        add(E-1,lambda i:{1:2*U[i]})
        add(F,lambda i:{1:V[i],2:U[i]},scale=np.sqrt(2.))
        add(G-1,lambda i:{2:2*V[i]})
        focus,convex,flowweight,sizeweight=self.cfg['gate']
        add(flow-.03,lambda i:{0:N[i]*axis,6:(X[i]-2*r*N[i])*axis},None,flowweight,-.004)
        add(rad-self.cfg['radius_target'],lambda i:{0:X[i]/rad[i,None]},None,sizeweight,.002)

        slack=self.cfg['slack']
        for alpha,beta,margin,weight in [(1.,-r,slack,focus),(1.,r,slack,focus),(0.,r,0.,convex)]:
            # Require the actual generalized radii, not principal values in the unachieved target.
            a=alpha*E+beta*b0;d=alpha*G+beta*b2;b=alpha*F+beta*b1
            low=.5*(a+d-np.hypot(a-d,2*b))
            def mineig(i):
                th=.5*np.arctan2(2*b[i],a[i]-d[i]);p=-np.sin(th);q=np.cos(th)
                v=mul(p,U[i])+mul(q,V[i])
                t=-beta*N[i];pp=p*p;pq=2*p*q;qq=q*q
                return {1:mul(2*alpha*p,v),2:mul(2*alpha*q,v),
                        3:mul(pp,t),4:mul(pq,t),5:mul(qq,t),
                        6:-beta*(mul(pp,A[i])+mul(pq,B[i])+mul(qq,C[i]))}
            if weight:add(low-margin,mineig,None,weight,-self.cfg['soft_focus'])
        # Both extremal eigenvalues of G-I; the two signed hinge costs
        # are continuous through a repeated eigenvalue.
        cap=self.cfg['gram_cap'];wg=self.cfg['gram_weight']
        mag=np.hypot(E-G,2*F)
        for sign in (-1,1):
            val=.5*(sign*(E+G-2)+mag)
            def active(i):
                th=.5*np.arctan2(2*F[i],E[i]-G[i])
                p=np.cos(th);q=np.sin(th)
                if sign<0:p,q=-q,p
                direction=mul(p,U[i])+mul(q,V[i])
                return {1:mul(2*sign*p,direction),2:mul(2*sign*q,direction)}
            add(val-cap,active,None,wg,.004)
        yy=self.y[:,None]
        coeff=2*yy*np.exp((self.rho.a-1)*np.log(yy*yy)+(self.rho.b-1)*np.log1p(-yy*yy)-betaln(self.rho.a,self.rho.b))
        coeff=coeff.repeat(len(self.a),axis=0)
        dw=self.rho.dw
        K=coeff@w/(L*J)
        KK=(b0*b2-b1*b1)/D
        gw=r*r*self.cfg['gauss']
        def dgauss(i):
            return {1:-2*mul(K[i],mul(G[i],U[i])-mul(F[i],V[i])),
                    2:-2*mul(K[i],mul(E[i],V[i])-mul(F[i],U[i])),
                    3:-mul(b2[i],N[i]),4:mul(2*b1[i],N[i]),5:-mul(b0[i],N[i]),
                    6:-mul(b2[i],A[i])+mul(2*b1[i],B[i])-mul(b0[i],C[i])}
        add(b0*b2-b1*b1-K*D,dgauss,scale=gw)
        if jac:
            dK=(coeff@dw)/(L*J[:,None])-K[:,None]*(dL+dJ)
            correction=sp.csr_matrix((-gw*D[:,None])*dK)
            blocks[-1]+=sp.hstack([correction,sp.csr_matrix((len(J),len(x)-self.nu))],format='csr')
        # Match physical pole determinant against the true leading radial density.
        pole_actual=(cx*cy-cm**2)/L**4
        pole_target=2*(self.rho.b[0])*w[0]/L**2
        f=np.hstack(outv)
        if jac:
            M=sp.vstack(blocks,format='csr');M.eliminate_zeros()
            return f,M
        if not detail:return f
        spec=.5*(abs(E+G-2)+np.hypot(E-G,2*F))
        mu=(G*b0-2*F*b1+E*b2)/(2*D)
        dev=np.sqrt(np.maximum(0.,mu*mu-(b0*b2-b1*b1)/D))
        def peak(v):
            i,j=np.unravel_index(v.argmax(),(len(self.y),len(self.a)))
            return [float(v.max()),float(self.y[i]),float(self.a[j])]
        return dict(min_target=float(K.min()),max_target=float(K.max()),gauss=peak(r*r*abs(KK-K)),pole_gap=float(r*r*(pole_actual-pole_target)),
            n=len(J),L=float(L),pole=x[:10].tolist(),
            pole_focal=float(r*max(abs(np.linalg.eigvalsh([[cx,cm],[cm,cy]])))/L**2),
            spec=peak(spec),rms=float(np.mean(spec**2)**.5),
            cost=float(np.dot(f,f)/len(J)),area=float(area.min()),radius=float(rad.max()),
            mixed=float(abs(F).max()),flow=float(flow.min()),focal=peak(r*(abs(mu)+dev)),
            smallest=float(np.min(mu-dev)),weights=w.tolist())

def verify(cfg,curve,rho,b,x):
    t=[.012,.192,.374,.529,.715,.907,.99]
    yt=np.unique(np.r_[core.samples(b.r,t,False),b.r[1:-1],1-np.geomspace(1.e-6,.019,12)])
    tests=[]
    for j,ys in enumerate(np.array_split(yt,15)):
        n=cfg['test_angles']
        ia=(np.arange(n)*(curve.n//n)+7*j+3)%curve.n
        test=Grid(cfg,rho,curve,b,ys,ia)
        tests.append(test.eval(x,detail=True));del test
    # Recheck the parabolic edge and the thin internal rows with the high angular frequencies resolved.
    for y in (1.e-6,.00014,.00051,.00142,.00374):
        ia=np.arange(0,curve.n,2)
        test=Grid(cfg,rho,curve,b,np.array([1-y]),ia)
        tests.append(test.eval(x,detail=True));del test
    ind={}
    for k,v in tests[0].items():
        vv=[q[k] for q in tests]
        if k=='n':ind[k]=sum(vv)
        elif k in ('min_target','area','flow','smallest'):ind[k]=min(vv)
        else:ind[k]=max(vv)
    return ind

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    assert hashlib.sha256(Path(cfg['input']).read_bytes()).hexdigest()==cfg['sha']
    start=time.monotonic()
    curve=Material(np.load(cfg['input'],allow_pickle=False),cfg['nodes'])
    rho=Density(cfg,curve)
    b=Layer(*cfg['grid'])
    x=np.r_[rho.start,b.coef]
    records=[]
    for k,stage in enumerate(cfg['schedule']):
        cfg.update(stage)
        n=cfg['train_angles'];assert curve.n%n==0
        ia=np.arange(n)*(curve.n//n)
        y=np.unique(np.r_[core.samples(b.r,cfg['offset'],False),b.r[1:-1],.99981,.99926,.99801,.99474,.98709])
        obj=Grid(cfg,rho,curve,b,y,ia)
        out(stage=k,start=obj.eval(x,detail=True))
        x,hist=solve(obj,x,cfg['iterations'],cfg['eta'])
        train=obj.eval(x,detail=True);del obj
        fn=dest/f'nonsymmetric-physical-{k}.npz'
        np.savez_compressed(fn,grid=np.array(cfg['grid']),u=x,steps=np.array(hist),w=np.array(train['weights']))
        out(stage=k,filename=fn.name,sha=hashlib.sha256(fn.read_bytes()).hexdigest())
        rec=dict(level=k,train=train,independent=verify(cfg,curve,rho,b,x),seconds=time.monotonic()-start)
        out(**rec);records.append(rec)
        (dest/'free-whole-cartesian-disk.json').write_text(json.dumps(dict(records=records,config=cfg),indent=2))
if __name__=='__main__':main()
