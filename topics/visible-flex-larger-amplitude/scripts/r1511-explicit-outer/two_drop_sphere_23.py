"""Positive two-drop seed for actual finite-width, two-mode mirrored spheres."""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
from broad_parabolic_meridian_23 import smoother

OUT=Path("two_drop_native");OUT.mkdir(exist_ok=True)
J=np.array([2.,3.]);I=J**2-1;R2=11/5;LAM1=7/4


class Meridian:
    def __init__(self,g,halfwidth,turn,l2,length):
        self.g=g;self.d=halfwidth;self.rt=R2+halfwidth+R2*length
        self.w1=g/LAM1;self.w2=self.w1/l2;self.turn=turn*R2
        self.th=np.arctan(self.w2)
        self.parts=[(0.,1-halfwidth,0),(1-halfwidth,1+halfwidth,1),
                    (1+halfwidth,R2-halfwidth,2),(R2-halfwidth,R2+halfwidth,3),
                    (R2+halfwidth,self.rt,4),(0.,1.,5)]
    def calc(self,i,t):
        if i==5:
            t=np.asarray(t)
            u,du=smoother(t);angle=self.th+(.5*np.pi-self.th)*u
            # Fixed 16-point Gauss integral of cos(theta) for the actual layout.
            v=.5*t[...,None]*(NODES+1)
            av=self.th+(.5*np.pi-self.th)*smoother(v)[0]
            r=self.rt+.5*self.turn*t*(np.cos(av)@WEIGHTS)
            return r,np.cos(angle),np.sin(angle),(.5*np.pi-self.th)*du/self.turn,np.ones_like(t)*self.turn
        r=np.asarray(t);one=np.ones_like(r);zero=np.zeros_like(r)
        if i==0:w=self.g*r;dw=self.g*one
        elif i==1:
            v,dv=smoother((r-(1-self.d))/(2*self.d));dv=dv/(2*self.d)
            w=(1-v)*self.g*r+v*self.w1
            dw=(1-v)*self.g+dv*(self.w1-self.g*r)
        elif i==2:w=one*self.w1;dw=zero
        elif i==3:
            v,dv=smoother((r-(R2-self.d))/(2*self.d))
            w=self.w1+v*(self.w2-self.w1);dw=dv*(self.w2-self.w1)/(2*self.d)
        else:w=one*self.w2;dw=zero
        speed=np.hypot(1.,w)
        return r,1/speed,w/speed,dw/speed**3,speed


NODES,WEIGHTS=np.polynomial.legendre.leggauss(16)


def system(geo):
    r,p,c,k,ds=geo
    M=np.stack([-I*p/r,-J**2*c/r],axis=-1)
    return ds*np.stack([M,-p/c*M],axis=1)


def shoot(model,n):
    r0=1-model.d;f=r0**J
    y=np.stack([-model.g*r0*J/(J+1)*f,f],axis=-1)
    for a,b,k in model.parts[1:]:
        samples=np.linspace(a,b,2*n+1);g=model.calc(k,samples)
        r,p,c,_,ds=g
        d=np.stack([-I[None,:]*p[:,None]/r[:,None],-J[None,:]**2*c[:,None]/r[:,None]],axis=-1)
        M=np.stack([d,-(p/c)[:,None,None]*d],axis=2)*ds[:,None,None,None]*(b-a)/n
        for e in range(n):
            mul=lambda j,Y:np.einsum('mij,mj->mi',M[2*e+j],Y)
            k1=mul(0,y);k2=mul(1,y+k1/2);k3=mul(1,y+k2/2);k4=mul(2,y+k3)
            y=y+(k1+2*k2+2*k3+k4)/6
    return y


def actual(model,weights):
    # Continuous smooth true IVP along every piece, independent of the RK root.
    r0=1-model.d;f=np.array([r0**j for j in J])*weights
    start=np.r_[np.stack([-model.g*r0*J/(J+1)*f,f],axis=-1).ravel(),.5*model.g*r0**2]
    pieces=[]
    for a,b,i in model.parts[1:]:
        def rhs(t,y):
            geo=model.calc(i,t);mat=system(geo)
            return np.r_[np.einsum('mij,mj->mi',mat,y[:4].reshape(2,2)).ravel(),geo[2]*geo[4]]
        v=solve_ivp(rhs,(a,b),start,method='DOP853',dense_output=True,rtol=7e-12,atol=3e-14,
                    max_step=max((b-a)/8,1e-6))
        pieces.append(v.sol);start=v.y[:,-1]
    return start,pieces


def geometry(model):
    end,sols=actual(model,np.ones(2));ep=end[:4].reshape(2,2)
    weights=1/ep[:,0];exitf=ep[:,1]*weights
    arrays=[]
    for a,b,i in model.parts:
        t=np.linspace(a,b,42)
        if i==0:t[0]=1.e-5
        elif i:t=t[1:]
        r,p,c,k,du=model.calc(i,t)
        if i==0:
            f=r[:,None]**J*weights
            Y=np.stack([-model.g*r[:,None]*J/(J+1)*f,f],axis=-1);z=.5*model.g*r*r
        else:
            v=sols[i-1](t).T
            Y=v[:,:4].reshape(-1,2,2)*weights[None,:,None];z=v[:,-1]
        z=z-end[-1]
        # Remove the tiny residual vertical value on a genuine C2 collar.
        # The derivative equations are still evaluated on the pre-correction solution.
        D=np.stack([-I*p[:,None]/r[:,None],-J**2*c[:,None]/r[:,None]],axis=-1)
        Ds=np.stack([I*(c*k/r+p*p/r**2)[:,None],-J**2*(p*k/r-c*p/r**2)[:,None]],axis=-1)
        mat=np.stack([D,-(p/c)[:,None,None]*D],axis=2)
        mats=np.stack([Ds,(k/c**2)[:,None,None]*D-(p/c)[:,None,None]*Ds],axis=2)
        DY=np.einsum('tmij,tmj->tmi',mat,Y)
        DDY=np.einsum('tmij,tmj->tmi',mats,Y)+np.einsum('tmij,tmj->tmi',mat,DY)
        if i==5:
            cut,dcut=smoother(t);d2=60*t*(1-t)*(1-2*t)
            Y[:,:,1]-=cut[:,None]*exitf
            DY[:,:,1]-=dcut[:,None]*exitf/model.turn
            DDY[:,:,1]-=d2[:,None]*exitf/model.turn**2
            # At the waist a_s=−j²f/r. A value/first/second Hermite change
            # in the horizontal meridian derivatives makes the mirror exactly C2.
            slope=-J**2*exitf/r[-1]
            a1=t**3*(-4+t*(7-3*t))
            d1=t**2*(-12+t*(28-15*t))
            dd1=t*(-24+t*(84-60*t))
            Y[:,:,0]-=model.turn*a1[:,None]*slope
            DY[:,:,0]-=d1[:,None]*slope
            DDY[:,:,0]-=dd1[:,None]*slope/model.turn
        arrays.append((r,z,p,c,k,Y,DY,DDY))
    r,z,p,c,k,Y,DY,DDY=[np.concatenate(a,axis=0) for a in zip(*arrays)]
    refD=float(2*np.hypot(r,z).max());refC=float(max(abs(k).max(),abs(c/r).max()))
    q=2*np.pi*np.arange(72)/72;cr,sr=np.cos(q),np.sin(q)
    def instance(b2,b3,h):
        angle=J[:,None]*q+np.array([0,h])[:,None];cs,sn=np.cos(angle),np.sin(angle)
        def stack(x,y,z):return np.stack(np.broadcast_arrays(x,y,z),axis=-1)
        def frame(data,x,y):
            a=data[:,:,0]*[b2,b3];f=data[:,:,1]*[b2,b3]
            return (stack(x[:,None]+a@cs,-(a/J)@sn,y[:,None]+f@cs),
                    stack(-(a*(J-1/J))@sn,x[:,None],-(f*J)@sn),
                    stack(-x[:,None]-(a*I)@cs,-(a*(J-1/J))@sn,-(f*J**2)@cs))
        X,V,VV=frame(Y,r,z);U,UV,_=frame(DY,p,c);UU,_,_=frame(DDY,-c*k,p*k)
        N=np.cross(U,V);area=np.linalg.norm(N,axis=-1)
        N/=np.maximum(1.e-40,area)[:,:,None];dot=lambda a,b:(a*b).sum(axis=-1)
        e,f,g=dot(U,U),dot(U,V),dot(V,V);ll,mm,nn=dot(UU,N),dot(UV,N),dot(VV,N)
        mean=(g*ll-2*f*mm+e*nn)/(2*area**2);cur=abs(mean)+np.sqrt(np.maximum(0,mean**2-(ll*nn-mm*mm)/area**2))
        W=stack(X[:,:,0]*cr-X[:,:,1]*sr,X[:,:,0]*sr+X[:,:,1]*cr,X[:,:,2])
        return W,np.array([e,f,g]),max(float(cur.max()),model.g+abs(2*b2*weights[0])),float((-dot(X,N)).min())
    rows=[]
    for b2,b3 in [(.03,.015),(.10,.05),(.25,.04),(.49,.08),(.70,.12)]:
        mr=gg=cm=0.;sup=np.inf
        for j,h in enumerate(np.pi*np.arange(9)/8):
            X,G,C,H=instance(b2,b3,h)
            if j==0:X0=X;I0=G;d=2*np.linalg.norm(X,axis=-1).max()
            e,f,g=I0;a,b,c0=G-I0;det=e*g-f*f
            tr=(a*g+c0*e-2*b*f)/det
            op=abs(tr)/2+np.sqrt(np.maximum(0.,tr**2/4-(a*c0-b*b)/det))
            def center(u):
                v=np.concatenate([u,u*[1,1,-1]],axis=1);return v-v.mean(axis=1,keepdims=True)
            xx,yy=center(X),center(X0);M=np.einsum('rqi,rqj->rij',xx,yy)/xx.shape[1]
            rms=np.maximum(0.,((xx**2+yy**2).sum(-1)).mean(axis=1)-2*np.linalg.svd(M,compute_uv=False).sum(axis=1))
            mr=max(mr,float(np.sqrt(rms.max()))/d)
            gg=max(gg,float(op.max()));cm=max(cm,C);sup=min(sup,H)
        Xm,Gm,Cm,Hm=instance(-b2,-b3,0.)
        rows.append(dict(beta=[b2,b3],rmsOver2R=mr,phaseGram=gg,phaseCD=float(cm*d),
                         phaseSupport=float(sup/d),pairMark=float(2*b2/d),pairCD=float(max(cm,Cm)*d),
                         pairGram=float(np.max(abs((Gm-I0)/np.sqrt(I0[0]*I0[2])[None,:,:])))))
    return dict(refCD=refC*refD,refD=refD,refSupport=float((r*c-z*p).min()/refD),
                fAtWaist=exitf.tolist(),poleAmplitudes=weights.tolist(),films=rows)


def main():
    rows=[]
    for g in (.40,.9,1.7):
        for width in (.015,.08,.16,.30):
            x=np.array([np.log(16/5),5/33])
            for turn in (.005,.10,.38,.75,1.20):
                def fun(c,n):
                    word=Meridian(g,width,turn,np.exp(c[0]),c[1])
                    y=shoot(word,n)
                    return y[:,1]/np.hypot(y[:,0],y[:,1])
                opt=least_squares(lambda y:fun(y,20),x,bounds=([-.9,.0001],[2.6,2.5]),
                                ftol=2e-12,xtol=2e-12,gtol=2e-12,max_nfev=45)
                use=opt.x;x=use
                if max(abs(fun(use,40)))<.008:
                    s=least_squares(lambda y:fun(y,64),use,bounds=([-.9,.0001],[2.6,2.5]),
                                    ftol=5e-13,xtol=5e-13,gtol=5e-13,max_nfev=12)
                    use=s.x;x=use
                check=fun(use,96)
                model=Meridian(g,width,turn,np.exp(use[0]),use[1])
                geo=geometry(model) if max(abs(check))<.003 else None
                rec=dict(gamma=g,width=width,turn=turn,l2=float(np.exp(use[0])),cone=float(use[1]),
                         coarseCalls=opt.nfev,residual=check.tolist(),geometry=geo)
                rows.append(rec)
                (OUT/'results.json').write_text(json.dumps(rows,allow_nan=False))
                brief=dict(rec)
                if geo:
                    brief['geometry']={key:v for key,v in geo.items() if key!='films'}
                    brief['top']=min(geo['films'],key=lambda r:r['phaseCD'])
                    brief['largestPairedMark']=geo['films'][-1]
                print('TWODROP23 '+json.dumps(brief,allow_nan=False),flush=True)
    print('ALL_TWODROP23',len(rows),flush=True)


if __name__=='__main__':main()
