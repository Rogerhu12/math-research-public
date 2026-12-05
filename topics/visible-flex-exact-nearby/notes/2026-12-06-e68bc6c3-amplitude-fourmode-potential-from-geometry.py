"""Floating nonlinear Gauss solve. The full terminal angular condition and both Codazzi equations are built into the potential."""
from pathlib import Path
import runpy,sys,os
import numpy as np
from numpy.polynomial import Polynomial,Legendre
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
mod=runpy.run_path(str(Path(__file__).with_name('2026-12-06-e68bc6c3-amplitude-fourmode-joint-geometry-gauss.py')))
def average(x): return (x.sum(axis=1)-(x[:,0]+x[:,-1])/2)/(x.shape[1]-1)
def even(v,order):
    a=np.concatenate([v,v[:,-2:0:-1]],axis=1)
    n=a.shape[1]
    return np.fft.irfft(np.fft.rfft(a,axis=1)*(4j*np.arange(n//2+1))**order,n=n,axis=1)[:,:v.shape[1]]
def basis(t,pp,nb):
    from math import comb
    p=Polynomial(pp)
    return np.array([[sum(comb(j,k)*p.deriv(k)(t)*Legendre.basis(i,domain=[0,1]).deriv(j-k)(t) for k in range(j+1)) for i in range(nb)] for j in range(3)])
def integrate(y,s):
    return cumulative_simpson(y,x=s,axis=0,initial=0)
class System:
    def __init__(self,refs,nr,nm,pod,nt,nd,geom):
        self.nr=nr;self.nm=nm;self.pod=pod
        self.ng=nr*(nm+pod+1)+1;self.nw=nr+1;self.n=self.ng+self.nw
        D=mod['D'];f=np.asarray(D['f']);p=np.asarray(D['p']);q=np.asarray(D['q'])
        x=np.asarray(D['x']);w0=mod['w0'];self.w0=w0;N=p.size
        high=mod['Direct'](5,4,nt,nd);t=high.t;self.len=x[0];s=self.s=t*self.len;self.t=t
        F,U,V,Us,Ut,Vt,Ust=high.field(x);cross=np.cross(U,V);normal=cross/np.linalg.norm(cross,axis=2)[:,:,None]
        E=np.sum(U**2,axis=2);w=(average(np.sum(V**2,axis=2)))**.5
        u=average(np.sum(V*Ut,axis=2))/w;k=u**2-average(np.sum(Ut**2+V*Ust,axis=2));self.w0f=w.copy();self.u0=u.copy();self.ww0=-k/w
        self.flat=os.environ.get("E68_FLAT_END","1")=="1"
        if self.flat:
            layer=.22
            def flatshape(px):
                g=np.exp((t-1)/layer);p=Polynomial(px)
                return p(t)*g,(p.deriv()(t)+p(t)/layer)*g,(p.deriv(2)(t)+2*p.deriv()(t)/layer+p(t)/layer**2)*g
            bw=flatshape([0,0,0,.5,-1,.5])
            fee=self.ww0[-1]
            self.w0f-=self.len**2*fee*bw[0];self.u0-=self.len*fee*bw[1];self.ww0-=fee*bw[2]

        ids=np.rint(high.th*4/(2*np.pi)*N).astype(int)%N
        self.q0=q[ids];self.p0=p[ids];self.dp0=np.asarray(D['dp'])[ids];ip=np.asarray(D['ip'])[ids]
        S=w[:,None]*np.sum(normal*Us,axis=2)/E
        Z=integrate(S,s)
        delta=-w0*ip-Z[-1];delta-=average(delta[None,:])[0]
        self.zr=Z+(3*t*t-2*t**3)[:,None]*delta
        self.sr=S+((6*t-6*t*t)/self.len)[:,None]*delta
        first=even(Z,1);second=even(Z,2);smooth=(3*t*t-2*t**3)[:,None]
        self.zrt=first+smooth*(-w0*self.p0-first[-1]);self.zrtt=second+smooth*(-w0*self.dp0-second[-1])
        # Derivatives of an even function on the symmetry axes vanish analytically.
        self.zrt[:,[0,-1]]=0
        if self.flat:
            terminal=self.sr[-1:].copy()
            bt,db,_=flatshape([0,0,-1,1])
            self.zr-=self.len*bt[:,None]*terminal
            self.sr-=db[:,None]*terminal
            self.zrt-=self.len*bt[:,None]*even(terminal,1)
            self.zrtt-=self.len*bt[:,None]*even(terminal,2)
        self.ang0=np.arctan2(U[0,[0,-1],2],np.linalg.norm(U[0,[0,-1],:2],axis=1));self.zinitial=F[0,[0,-1],2]
        self.rinitial=np.linalg.norm(F[0,[0,-1],:2],axis=1);self.geom=geom
        # Mode shapes are stored on a dense grid independently of the solve grid.
        data=refs
        phi=4*high.th
        A=np.stack([np.cos(j*phi) for j in range(nm+1)])
        ext=2*data.shape[1]-2;freq=np.arange(ext//2+1)
        for v in data[:pod]:
            co=np.fft.rfft(np.r_[v,v[-2:0:-1]]).real/ext
            wav=co[0]+2*sum(co[j]*np.cos(j*phi) for j in range(1,len(co)-1))+co[-1]*np.cos((len(co)-1)*phi)
            A=np.vstack((A,wav))
        # Scale angular directions by their second derivative size for conditioning.
        self.a0=A;self.a1=even(A,1);self.a1[:,[0,-1]]=0;self.a2=even(A,2)
        zt=basis(t,[0,0,1,-2,1] if self.flat else [0,0,1,-1],nr);wt=basis(t,[0,0,0,1,-3,3,-1] if self.flat else [0,0,0,1,-2,1],nr)
        self.dz=[];self.dzt=[];self.dztt=[];self.dzs=[]
        def forms(az,b):
            F=np.einsum('jt,ia->taji',b,az).reshape(nt,nd,-1)
            return F
        ep=Polynomial([0,0,3,-2])
        def zcol(aa,bb,term):
            return np.concatenate((forms(aa,bb),np.broadcast_to(term[:,None,None],(nt,nd,1)),np.zeros((nt,nd,self.nw))),axis=2)
        self.z1=zcol(self.a1,zt[0],0*t);self.z2=zcol(self.a2,zt[0],0*t)
        self.sp=zcol(self.a0,zt[1]/self.len,ep.deriv()(t)/self.len)
        we=Polynomial([0,0,0,10,-15,6] if self.flat else [0,0,0,4,-3])
        self.wm=[np.column_stack((np.zeros((nt,self.ng)),a.T,we.deriv(j)(t)))/self.len**j for j,a in enumerate(wt)]
        self.mirror=np.ones(nd);self.mirror[[0,-1]]=np.sqrt(.5)
    def function(self,x,jac=False,detail=False):
        w,u,wss=(v+A@x for v,A in zip((self.w0f,self.u0,self.ww0),self.wm))
        S=self.sr+self.sp@x
        P=(self.w0*self.p0+self.zrt+self.z1@x)/w[:,None]
        B=self.w0*self.dp0+self.zrtt+self.z2@x
        Q=self.q0+integrate(B/w[:,None]**2+(u/w)[:,None]*S,self.s)
        G=Q*S-P*P+(w*wss)[:,None]
        den=np.sqrt((Q-S)**2+4*P**2+1.e-20);cur=(np.abs(Q+S)+den)/(2*w[:,None])
        angles=self.ang0+integrate(S[:,[0,-1]]/w[:,None],self.s)
        zz=self.zinitial+integrate(np.sin(angles),self.s);rr=self.rinitial+integrate(np.cos(angles),self.s)
        ax=np.r_[angles[-1]-np.pi/2,zz[-1,0]-zz[-1,1]]
        if detail:return {'gauss':float(np.max(abs(G))),'rms':float(np.mean(G*G)**.5),'endP':float(np.max(abs(P[-1]))),'initialG':float(np.max(abs(G[0]))),'axes':ax.tolist(),'z':zz[-1].tolist(),'r':rr[-1].tolist(),'kmax':float(np.max(cur)),'w':w[-1],'minW':min(w),'minQ':float(np.min(Q)),'index':list(map(int,np.unravel_index(np.argmax(abs(G)),G.shape)))}
        wg=self.mirror[None,:]
        tag=self.geom
        penalty=.10
        if not jac:
            return np.r_[(wg*G).ravel(),tag*ax,penalty*np.maximum(cur-5.76,0).ravel(),self.reg*x]
        dw,du,dwss=self.wm;dp=(self.z1-P[:,:,None]*dw[:,None,:])/w[:,None,None]
        dqs=self.z2/w[:,None,None]**2-2*B[:,:,None]*dw[:,None,:]/w[:,None,None]**3+(du/w[:,None]-dw*(u/w**2)[:,None])[:,None,:]*S[:,:,None]+(u/w)[:,None,None]*self.sp
        dq=integrate(dqs,self.s)
        dg=dq*S[:,:,None]+Q[:,:,None]*self.sp-2*P[:,:,None]*dp+(dw*wss[:,None]+dwss*w[:,None])[:,None,:]
        da=integrate(self.sp[:,[0,-1],:]/w[:,None,None]-(S[:,[0,-1]]/w[:,None]**2)[:,:,None]*dw[:,None,:],self.s)
        dz=integrate(np.cos(angles)[:,:,None]*da,self.s)[-1]
        dc=(np.sign(Q+S)[:,:,None]*(dq+self.sp)+((Q-S)[:,:,None]*(dq-self.sp)+4*P[:,:,None]*dp)/den[:,:,None])/(2*w[:,None,None])-cur[:,:,None]*dw[:,None,:]/w[:,None,None]
        return np.vstack([(wg[:,:,None]*dg).reshape(-1,self.n),tag*da[-1],tag*(dz[0]-dz[1]),(penalty*(cur>5.76)[:,:,None]*dc).reshape(-1,self.n),self.reg*np.eye(self.n)])
def getrefs(nm):
    DD=mod['D'];p=np.asarray(DD['p']);q=np.asarray(DD['q']);m=len(p)//2+1
    S=(p*p+DD.get("k0",-.1521))/q
    obs=np.array([q,S,np.asarray(DD['dp']),p*p,p*p/q,1/q])
    z=[]
    for v in obs:
        co=np.fft.rfft(v);co[:nm+1]=0;freq=np.arange(co.size);co[nm+1:]/=-(4*freq[nm+1:])**2
        row=np.fft.irfft(co)[:m]
        for a in z:row-=np.dot(row,a)*a
        if np.linalg.norm(row)>1.e-14:z.append(row/np.linalg.norm(row))
    return np.array(z)
if __name__=='__main__':
    n,m,p,nt,nd=map(int,sys.argv[1:6]);tag=float(sys.argv[6]);steps=int(sys.argv[7]);refs=getrefs(m)
    a=System(refs,n,m,p,nt,nd,tag);x=np.zeros(a.n);save=Path('/tmp')/('2026-12-06-e68bc6c3-amplitude-fourmode-potential-seed-'+Path(os.environ.get('E68_GEOM_INPUT','baseline')).stem+'-'+str((n,m,p,nt,nd,tag)).replace(' ','')+'.json')
    if len(sys.argv)>8:
        import json
        checkpoint=json.loads(Path(sys.argv[8]).read_text());old=np.asarray(checkpoint['x']);on,om,op,ont,ond,tag0=checkpoint['grid']
        if (n,m,p)==(on,om,op):x=old
        else:
            oldobj=System(getrefs(om),on,om,op,7,nd,tag0);oldrows=old[:oldobj.ng-1].reshape(on,-1)
            B=np.linalg.lstsq(a.a0.T,oldobj.a0.T@oldrows.T,rcond=1.e-11)[0]
            xrows=x[:a.ng-1].reshape(n,-1);num=min(n,on);xrows[:num]=B.T[:num]
            x[a.ng-1]=old[oldobj.ng-1];x[a.ng:a.ng+num]=old[oldobj.ng:oldobj.ng+num];x[-1]=old[-1]
            del oldobj
    print('initial',a.function(x,detail=True),flush=True)
    for reg in [.0003,1.e-5,1.e-6]:
        a.reg=reg;opt=least_squares(lambda y:a.function(y),x,jac=lambda y:a.function(y,True),max_nfev=steps,x_scale='jac',method='trf',ftol=3.e-10,gtol=3.e-10,xtol=3.e-10)
        x=opt.x;out=a.function(x,detail=True);print('solve',reg,opt.nfev,out,flush=True)
        import json
        print("checkpoint",str(save),flush=True);save.write_text(json.dumps(dict(x=x.tolist(),grid=[n,m,p,nt,nd,tag],summary=out)))
    # Re-evaluate whole residual and every angular row on an independent finer tensor grid.
    del a;import gc;gc.collect()
    b=System(refs,n,m,p,2*nt-1,2*nd-1,tag)
    print('check',b.function(x,detail=True),flush=True)
