"""Full C3 Cartesian bridge between a genuine signed polar disk and a flat polar disk.

The outer fitting grid represents each trial surface by one world map. Shared
radial metric profiles are extracted from that map or supplied by a frozen
previous map. This is a numerical design driver, with no existence claim.
"""
import argparse
import json
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly, BSpline
from scipy.optimize import least_squares
from scipy.special import expit

KEYS = ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
EYE3 = np.eye(3)


def law(s, y, C):
    r,p,b=y
    g=1/np.sqrt(1-C*r*r)
    K=g*g*(g*g-(b*r)**2)
    d=(1-p)*(g*g+2)-(C*r*r*g*g/(g+1))*(g-2)
    return [p,-r*K,b*d/r if r else 0.]


class North:
    def __init__(self,C,b0,smax,q):
        self.C=C
        self.q=q
        opts=dict(method="DOP853",rtol=3e-12,atol=8e-14,dense_output=True)
        self.rad=solve_ivp(lambda s,y:law(s,y,C),[0,smax],[0,1,b0],**opts).sol
        cq,sq=np.cos(q),np.sin(q)
        init=np.zeros((len(q),4,3))
        init[:,1,0]=cq
        init[:,1,1]=sq
        init[:,2,0]=-sq
        init[:,2,1]=cq
        init[:,3,2]=1
        def flow(s,y):
            _,_,ell,m,_,_,_,_=self.coeff(s)
            V=y.reshape(len(q),4,3)
            F,U,T,N=V.transpose((1,0,2))
            return np.stack((U,ell[:,None]*N,m[:,None]*N,-ell[:,None]*U-m[:,None]*T),axis=1).ravel()
        self.world=solve_ivp(flow,[0,smax],init.ravel(),**opts).sol

    def coeff(self,s):
        r,p,b=self.rad(s)
        g=1/np.sqrt(1-self.C*r*r)
        cos,sin=np.cos(3*self.q),np.sin(3*self.q)
        a=b*r
        return r,p,g*g*(g+a*cos),-g*a*sin,g-a*cos,-3*g*g*a*sin,-9*g*g*a*cos,3*a*sin

    def jets(self,s):
        r,p,ell,m,n,ellq,ellqq,nq=self.coeff(s)
        ell,m,n,ellq,ellqq,nq=[x[:,None] for x in (ell,m,n,ellq,ellqq,nq)]
        F,U,T,N=self.world(s).reshape(-1,4,3).transpose((1,0,2))
        mq=(-3*(1-self.C*r*r)**-.5*self.rad(s)[2]*r*np.cos(3*self.q))[:,None]
        Uq=p*T+r*m*N
        Tq=-p*U+r*n*N
        Nq=-r*m*U-r*n*T
        Uqq=p*Tq+r*(mq*N+m*Nq)
        Nqq=-r*(mq*U+m*Uq+nq*T+n*Tq)
        return [[F,r*T,r*Tq],[U,Uq,Uqq],[ell*N,ellq*N+ell*Nq,ellqq*N+2*ellq*Nq+ell*Nqq]]


def flat(d,height,q):
    e=np.column_stack((np.cos(q),np.sin(q),0*q))
    T=np.column_stack((-np.sin(q),np.cos(q),0*q))
    z=e*0
    F=d*e
    F[:,2]=height
    return [[F,d*T,-d*e],[-e,-T,e],[z,z,z]]


def smooth(t,width):
    # Flat to third order at both ends, including when evaluated on a knot.
    u=np.clip(t/width,0,1)
    s=u**4*(35-84*u+70*u*u-20*u**3)
    d=140*u**3*(1-u)**3/width
    dd=420*u**2*(1-u)**2*(1-2*u)/width**2
    return s,d,dd


def shifted(g0,g1,window):
    # Weights are functions only of the radial parameter.
    out={}
    for i,j in KEYS:
        a=g0[i,j].copy()
        for k in range(i+1):
            a+=math.comb(i,k)*window[k][:,None,None]*(g1[i-k,j]-g0[i-k,j])
        out[i,j]=a
    return out


class Bridge:
    def __init__(self,w,t,q,J,nrad,L,height,Rd,extra=(),fixed_disk=False,linear_gate=False):
        self.t,self.q,self.L,self.J,self.nrad=t,q,L,J,nrad
        C,b0,cut=w
        self.N=North(C,b0,cut+L*.065,q)
        na,fa=self.N.jets(cut),flat(Rd,height,q)
        self.north=na
        self.width=.06
        base={}
        for jq in range(3):
            h=BPoly.from_derivatives([0,1],[[na[i][jq]*L**i for i in range(3)],[fa[i][jq]*L**i for i in range(3)]])
            for iv,jv in KEYS:
                if jv==jq:
                    base[iv,jv]=h(t,nu=iv)
        near={k:v.copy() for k,v in base.items()}
        far={k:v.copy() for k,v in base.items()}
        for it in np.where(t<self.width)[0]:
            yy=self.N.jets(cut+L*t[it])
            for i,j in KEYS: near[i,j][it]=L**i*yy[i][j]
        for it in np.where(t>1-self.width)[0]:
            yy=flat(Rd+(1-t[it])*L,height,q)
            for i,j in KEYS: far[i,j][it]=L**i*yy[i][j]
        self.base=shifted(near,base,smooth(t,self.width))
        sw=smooth(1-t,self.width)
        self.base=shifted(far,self.base,(sw[0],-sw[1],sw[2]))
        # Every real angular mode is resolved on its natural D3 representation.
        # This includes both horizontal helicities and the vertical mean.
        self.am=[]
        for j in range(-J,J+1): self.am.append((1+3*j,'xy'))
        for j in range(J+1): self.am.append((3*j,'z'))
        ang=[]
        for iq in range(3):
            arr=[]
            for k,tag in self.am:
                c=k**iq*np.cos(k*q+iq*np.pi/2)
                s=k**iq*np.sin(k*q+iq*np.pi/2)
                arr.append(np.column_stack((c,s,s*0)) if tag=='xy' else np.column_stack((s*0,s*0,c)))
            ang.append(np.stack(arr))
        self.na=len(self.am)
        # Controls start after an open stretch of each known physical cap.
        deg=5
        lo,hi=.005,.995
        knot=np.r_[[lo]*(deg+1),np.linspace(lo,hi,nrad+5)[1:-1],[hi]*(deg+1)]
        knot=np.sort(np.r_[knot,np.array(extra,dtype=float)])
        self.knots=knot
        nlen=len(knot)-deg-1
        bsp=BSpline(knot,np.eye(nlen),deg,extrapolate=False)
        rad=[np.nan_to_num(bsp(t,nu=i))[:,4:-4] for i in range(3)]
        self.ns=rad[0].shape[1]
        self.mat={}
        for i,j in KEYS:
            self.mat[i,j]=np.einsum('vs,bqd->vqd sb',rad[i],ang[j],optimize=True).reshape(len(t),len(q),3,-1)
        self.shape=(self.ns,self.na)
        self.size=self.ns*self.na
        # Two independent physical controls also move the true south pole and
        # the radius of its planar disk while preserving the full two-jet.
        self.disk0,self.height0=Rd,height
        self.fixed_disk,self.linear_gate=fixed_disk,linear_gate
        if fixed_disk:return
        h=BPoly.from_derivatives([0,1],[[0.,0.,0.],[1.,0.,0.]])
        wh0={}; wf={}; wn={}
        for i,j in KEYS:
            wh0[i,j]=h(t,nu=i)[:,None,None]
            wf[i,j]=np.full_like(wh0[i,j],1. if i==0 else 0.)
            wn[i,j]=np.zeros_like(wh0[i,j])
        weights=shifted(wf,shifted(wn,wh0,smooth(t,self.width)),(sw[0],-sw[1],sw[2]))
        for i,j in KEYS:
            vv=np.column_stack((np.cos(q+j*np.pi/2),np.sin(q+j*np.pi/2),q*0))
            zz=np.zeros_like(vv);zz[:,2]=float(j==0)
            cols=np.stack([weights[i,j]*vv[None,:,:],weights[i,j]*zz[None,:,:]],axis=-1)
            self.mat[i,j]=np.concatenate([self.mat[i,j],cols],axis=-1)
        self.size+=2

    def jets(self,x):
        return {k:self.base[k]+v@x for k,v in self.mat.items()}

    def actual(self,field,full=False):
        F,A,B,D,M,G=[field[k] for k in KEYS]
        dot=lambda a,b:np.sum(a*b,axis=-1)
        normal=np.cross(A,B)
        area=np.linalg.norm(normal,axis=-1)
        normal=normal/np.maximum(area[...,None],1e-16)
        e,f,g=dot(A,A),dot(A,B),dot(B,B)
        ea=e.mean(1)[:,None]
        ga=g.mean(1)[:,None]
        if not full:return e,f,g,ea,ga
        l,m,n=dot(D,normal),dot(M,normal),dot(G,normal)
        H=(l*g-2*m*f+n*e)/(2*np.maximum(area**2,1e-24))
        disc=np.sqrt(np.maximum(0,H*H-(l*n-m*m)/np.maximum(area**2,1e-24)))
        return e,f,g,ea,ga,H+disc,H-disc,normal,area

    def residual(self,x,withjac=False,config=None):
        field=self.jets(x)
        e,f,g,ea,ga=self.actual(field)
        A,B=field[1,0],field[0,1]
        prod=np.sqrt(np.maximum(ea*ga,1e-22))
        # The E and G profiles here are actual angular means at the current word.
        # No radial or angular material chart is refitted per time frame.
        parts=[e/ea-1,np.sqrt(2)*f/prod,g/ga-1]
        if not withjac:return np.stack(parts).ravel()
        def dn(y,v):return np.einsum('vqd,vqdz->vqz',y,v,optimize=True)
        de=2*dn(A,self.mat[1,0]);dg=2*dn(B,self.mat[0,1]);df=dn(A,self.mat[0,1])+dn(B,self.mat[1,0])
        da,db=de.mean(1,keepdims=True),dg.mean(1,keepdims=True)
        ea,ga,prod=ea[...,None],ga[...,None],prod[...,None]
        out=[de/ea-e[...,None]*da/ea**2,np.sqrt(2)/prod*(df-f[...,None]*(da/ea+db/ga)/2),dg/ga-g[...,None]*db/ga**2]
        return np.stack(out).reshape(-1,self.size)

    def audit(self,x,center):
        Y=self.jets(x)
        F=Y[0,0]
        e,f,g,A,R,hi,lo,nn,area=self.actual(Y,True)
        E=e/A-1;G=g/R-1
        gram=np.abs((E+G)/2)+np.hypot((E-G)/2,f/np.sqrt(A*R))
        C=np.maximum(np.abs(hi),np.abs(lo))
        off=F-np.array([0,0,center])
        rad=np.sqrt((off*off).sum(2))
        supp=-(off*nn).sum(2)
        z=np.unravel_index(gram.argmax(),gram.shape)
        k=np.unravel_index(C.argmax(),C.shape)
        arcrows=self.penalized(x,False,[10,3,center,.1,0,0,0,0,True])[:2*len(self.t)*len(self.q)].reshape(-1,len(self.t),len(self.q))
        normalmix=arcrows[1]/np.sqrt(2)
        aa=arcrows[0]+normalmix**2
        arcgram=np.abs(aa/2)+np.hypot(aa/2,normalmix)
        return dict(disk=float(self.disk0+(0 if self.fixed_disk else x[-2])),height=float(self.height0+(0 if self.fixed_disk else x[-1])),Garc=float(arcgram.max()),G=float(gram.max()),Gwhere=[float(self.t[z[0]]),float(self.q[z[1]])],C=float(C.max()),Cwhere=[float(self.t[k[0]]),float(self.q[k[1]])],R=float(rad.max()),support=float(supp.min()),area=float(area.min()),sLength=float(np.trapezoid(np.sqrt(A[:,0]),self.t)),metricRMax=float(np.sqrt(R).max()),positionRange=[float(F[...,2].min()),float(F[...,2].max())],cost=float((self.residual(x)**2).mean()))
    def penalized(self,x,jac=False,setup=None):
        Cbar,Rbar,o,d,wC,wR,wH,wS,arc=setup
        Y=self.jets(x)
        F,A,B,X2,X12,X22=[Y[k] for k in KEYS]
        e,f,g,ea,ga,kh,kl,N,area=self.actual(Y,True)
        dot=lambda x,y: (x*y).sum(2)
        rad=np.linalg.norm(F-np.array([0,0,o]),axis=2)
        off=F-np.array([0,0,o])
        hs=-dot(off,N)
        det=np.maximum(area*area,1e-20)
        if jac:
            pair=lambda v,Z:np.einsum('vqd,vqdz->vqz',v,Z,optimize=True)
            fac=lambda a,b:a[...,None]*b
            de=2*pair(A,self.mat[1,0]);df=pair(A,self.mat[0,1])+pair(B,self.mat[1,0]);dg=2*pair(B,self.mat[0,1])
            Na=pair(N,self.mat[1,0]);Nb=pair(N,self.mat[0,1])
            Ast=(g[...,None]*A-f[...,None]*B)/det[...,None]
            Bst=(e[...,None]*B-f[...,None]*A)/det[...,None]
            def second(V,key):
                return pair(N,self.mat[key])-fac(dot(V,Ast),Na)-fac(dot(V,Bst),Nb)
            dl,dm,dn=second(X2,(2,0)),second(X12,(1,1)),second(X22,(0,2))
            l,m,n=dot(X2,N),dot(X12,N),dot(X22,N)
            def dcur(k):
                L=l-k*e;M=m-k*f;P=n-k*g
                denom=e*P+g*L-2*f*M
                den=np.where(np.abs(denom)<1e-10,1,denom)
                return (fac(P,dl-fac(k,de))+fac(L,dn-fac(k,dg))-2*fac(M,dm-fac(k,df)))/den[...,None]
            dkh=dcur(kh);dkl=dcur(kl)
            dr=pair(off,self.mat[0,0])/np.maximum(1e-12,rad[...,None])
            dh=-pair(N,self.mat[0,0])+fac(dot(off,Ast),Na)+fac(dot(off,Bst),Nb)
        if arc:
            # Arc-length gauge fixes the angular metric on every full circle.
            # x_theta=sqrt(g)/R; the mixed row still contains the true x_t.
            v=np.sqrt(g);vmean=v.mean(1,keepdims=True)
            vt=dot(B,X12)/v
            vtmean=vt.mean(1,keepdims=True)
            I=vt/vmean-v*vtmean/vmean**2
            def primitive(t):
                n=t.shape[1]
                k=np.fft.fftfreq(n,1/n)*3
                s=np.fft.fft(t,axis=1)
                s[:,0]=0
                if n%2==0:s[:,n//2]=0
                # Evaluation at q=0 fixes the material origin, also on a shifted grid.
                safe=k.copy();safe[0]=1
                s=s/(1j*safe.reshape((1,n)+(1,)*(s.ndim-2)))
                z=np.fft.ifft(s,axis=1).real
                phases=np.exp(-1j*k*self.q[0]).reshape((1,n)+(1,)*(s.ndim-2))
                return z-(s*phases).sum(1,keepdims=True).real/n
            beta=f/(vmean*v)-primitive(I)
            am=e-f*f/g
            ma=(am*v).mean(1,keepdims=True)/vmean
            bscale=vmean/np.sqrt(ma)
            parts=[am/ma-1,np.sqrt(2)*beta*bscale]
            if jac:
                dv=dg/(2*v[...,None]);dvmean=dv.mean(1,keepdims=True)
                dvt=(pair(X12,self.mat[0,1])+pair(B,self.mat[1,1])-fac(vt,dv))/v[...,None]
                dvtmean=dvt.mean(1,keepdims=True)
                dI=(dvt/vmean[...,None]-fac(vt/vmean**2,dvmean)
                    -fac(vtmean/vmean**2,dv)-fac(v/vmean**2,dvtmean)
                    +fac(2*v*vtmean/vmean**3,dvmean))
                db=df/(vmean*v)[...,None]-fac(f/(vmean*v),dvmean/vmean[...,None]+dv/v[...,None])-primitive(dI)
                dam=de-2*fac(f/g,df)+fac((f/g)**2,dg)
                dma=(fac(v,dam)+fac(am,dv)).mean(1,keepdims=True)/vmean[...,None]-fac(ma/vmean,dvmean)
                ddscale=fac(bscale,dvmean/vmean[...,None]-dma/(2*ma[...,None]))
                deriv=[dam/ma[...,None]-fac(am/ma**2,dma),np.sqrt(2)*(fac(bscale,db)+fac(beta,ddscale))]
        else:
            prod=np.sqrt(ea*ga)
            parts=[e/ea-1,np.sqrt(2)*f/prod,g/ga-1]
            if jac:
                da,db=de.mean(1,keepdims=True),dg.mean(1,keepdims=True)
                deriv=[de/ea[...,None]-fac(e/ea**2,da),np.sqrt(2)/prod[...,None]*(df-fac(f/2,da/ea[...,None]+db/ga[...,None])),dg/ga[...,None]-fac(g/ga**2,db)]
        def gate(value,der,weight):
            pos=np.maximum(0,value)
            parts.append(weight*(pos if self.linear_gate else pos+pos*pos))
            if jac:deriv.append(fac(weight*(value>0)*(1 if self.linear_gate else 1+2*pos),der))
        gate(kh-Cbar,dkh if jac else None,wC)
        gate(-kl-Cbar,-dkl if jac else None,wC)
        gate(rad-Rbar,dr if jac else None,wR)
        gate(d-hs,-dh if jac else None,wH)
        speed=np.sqrt(e)/self.L
        if jac:dspeed=de/(2*e[...,None])*speed[...,None]
        gate(.6-speed,-dspeed if jac else None,wS)
        gate(speed-1.5,dspeed if jac else None,wS)
        if self.fixed_disk:
            return np.stack(deriv).reshape(-1,self.size) if jac else np.stack(parts).ravel()
        if jac:
            J=np.stack(deriv).reshape(-1,self.size)
            c=np.zeros(self.size)
            if self.disk0+x[-2]<.12:c[-2]=-10
            return np.vstack((J,c))
        return np.r_[np.stack(parts).ravel(),10*max(0,.12-self.disk0-x[-2])]

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--word',default='-.55,.15,2.475')
    p.add_argument('--length',type=float,default=2.5)
    p.add_argument('--height',type=float,default=2.65)
    p.add_argument('--disk',type=float,default=.40)
    p.add_argument('--center',type=float,default=1.65)
    p.add_argument('--J',type=int,default=3)
    p.add_argument('--nr',type=int,default=5)
    p.add_argument('--nt',type=int,default=25)
    p.add_argument('--nq',type=int,default=32)
    p.add_argument('--steps',type=int,default=12)
    p.add_argument('--extra',default='')
    p.add_argument('--old-extra',default='')
    p.add_argument('--full-diameter',action='store_true')
    p.add_argument('--limits',default='2.62,1.89,.38,.20,1.5,1,.25')
    p.add_argument('--fixed-disk',action='store_true')
    p.add_argument('--linear-gate',action='store_true')
    p.add_argument('--arc',action='store_true')
    p.add_argument('--output')
    p.add_argument('--start')
    a=p.parse_args();w=list(map(float,a.word.split(',')))
    def bridge(nt,nq,stagger=False):
        t=np.linspace(0,1,nt)
        q=(np.arange(nq)+(0.37 if stagger else 0))*2*np.pi/(3*nq)
        return Bridge(w,t,q,a.J,a.nr,a.length,a.height,a.disk,[float(s) for s in a.extra.split(',') if s],a.fixed_disk,a.linear_gate)
    model=bridge(a.nt,a.nq)
    x=np.zeros(model.size) if not a.start else np.load(a.start)['x']
    if a.start and not a.fixed_disk and len(x)==model.size-2:x=np.r_[x,0,0]
    if a.start and len(x)!=model.size:
        lo,hi=.005,.995;deg=5
        orig=np.r_[[lo]*(deg+1),np.linspace(lo,hi,a.nr+5)[1:-1],[hi]*(deg+1)]
        orig=np.sort(np.r_[orig,np.array([float(w) for w in a.old_extra.split(',') if w])])
        oldns=len(orig)-deg-1-8
        if len(x)==oldns*model.na:x=np.r_[x,0,0]
        old=x[:-2].reshape(oldns,model.na)
        tr=np.linspace(lo,hi,501)
        def modes(k):return BSpline(k,np.eye(len(k)-6),5)(tr)[:,4:-4]
        b=modes(orig)@old;a1=modes(model.knots)
        new=np.linalg.lstsq(a1,b,rcond=None)[0]
        if np.max(abs(a1@new-b))>2e-8:raise ArithmeticError('old basis is not nested')
        x=np.r_[new.ravel(),x[-2:]]
    
    def report(key,model,x):
        print(json.dumps({key:model.audit(x,a.center)}),flush=True)
    print(json.dumps(dict(input=w,length=a.length,height=a.height,disk=a.disk,J=a.J,nrad=model.ns,nq=a.nq,nt=a.nt)),flush=True)
    report('initial',model,x)
    if a.steps:
        C,R,tau,wC,wR,wH,wS=map(float,a.limits.split(','))
        cfg=[C,R,a.center,tau,wC,wR,wH,wS,a.arc]
        fit=least_squares(lambda v:model.penalized(v,False,cfg),x,jac=lambda v:model.penalized(v,True,cfg),method='trf',max_nfev=a.steps,x_scale='jac',ftol=1e-10,verbose=0)
        x=fit.x
        print(json.dumps(dict(nfev=fit.nfev,termination=fit.message)),flush=True)
    report('design',model,x)
    del model
    independent=bridge(2*a.nt-1,2*a.nq,True)
    report('independent',independent,x)
    if a.full_diameter:
        from scipy.spatial import ConvexHull
        cloud=[independent.jets(x)[0,0].reshape(-1,3)]
        for t in np.linspace(0,w[2],90):
            vals=independent.N.world(t).reshape(-1,4,3)[:,0]
            cloud.append(vals)
        P=np.vstack(cloud)
        Q=[P]
        for k in (1,2):
            b=2*np.pi*k/3
            mat=np.array([[np.cos(b),-np.sin(b),0],[np.sin(b),np.cos(b),0],[0,0,1]])
            Q.append(P@mat.T)
        # Include all material points of the sampled closed seam and the south face.
        Q.append(np.array([[0.,0.,independent.height0+x[-1]]]))
        P=np.vstack(Q);P=P[ConvexHull(P).vertices]
        val=0;where=None
        for i in range(0,len(P),48):
            dif=P[i:i+48,None,:]-P[None,:,:]
            ds=(dif*dif).sum(2);s,t=np.unravel_index(ds.argmax(),ds.shape)
            if ds[s,t]>val:val=ds[s,t];where=[P[i+s].tolist(),P[t].tolist()]
        print(json.dumps(dict(sampleDiameter=float(np.sqrt(val)),ends=where,hullPoints=len(P))),flush=True)
    if a.output:np.savez(a.output,x=x)

if __name__=="__main__":main()

