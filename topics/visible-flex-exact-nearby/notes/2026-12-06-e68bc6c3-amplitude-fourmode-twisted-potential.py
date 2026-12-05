"""Full reflected-rotation end conditions eliminated in the Codazzi potential; floating bridge search."""
import runpy,os,sys,json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.optimize import least_squares
from scipy.fft import dct
p=Path(__file__).with_name('2026-12-06-e68bc6c3-amplitude-fourmode-potential-from-geometry.py')
g=runpy.run_path(str(p))
def integral(x,s):return cumulative_simpson(x,x=s,initial=0,axis=0)
def coeff(x):
    a=dct(x,axis=0,type=1)/(x.shape[0]-1)
    a[0]*=.5;a[-1]*=.5
    return a
class Twist(g['System']):
 def __init__(self,refs,nr,nm,po,nt,nd,tag):
    super().__init__(refs,nr,nm,po,nt,nd,tag)
    self.od=np.arange(1,nd-1,2);th=np.linspace(0,np.pi,nd)
    self.ac=np.cos(th[:,None]*self.od);self.am=-16*self.od*self.od;self.at=-4*self.od*np.sin(th[:,None]*self.od)
    t=self.t;self.bb=t*t*(1-t)**2;self.bp=2*t*(1-t)*(1-2*t)/self.len
    # All odd terminal sine components are free. Even endpoint radial slopes
    # are free as the transverse curvature of the limiting collar is unknown.
    om=np.arange(1,nm+1,2);em=np.arange(0,nm+1,2);q=len(om)+len(em);self.oldn=self.n;self.n+=q
    self.wm=[np.pad(a,((0,0),(0,q))) for a in self.wm]
    functions=[]
    for k in om:
        functions.append((k,3*t*t-2*t**3,(6*t-6*t*t)/self.len,1/(4*k)))
    for k in em:
        functions.append((k,t*t*(t-1),(3*t*t-2*t)/self.len,1/max(1,k)))
    for key,id in [('z1',1),('z2',2),('sp',0)]:
        cols=[]
        for k,b,db,fac in functions:
            A=np.cos(k*th);aa=[A,-4*k*np.sin(k*th),-(4*k)**2*A][id]
            cols.append(fac*(db if id==0 else b)[:,None]*aa)
        setattr(self,key,np.concatenate((getattr(self,key),np.stack(cols,axis=2)),axis=2))
 def calc(self,x,jac=False,detail=False):
    w,u,wss=(v+A@x for v,A in zip((self.w0f,self.u0,self.ww0),self.wm));s=self.s;bb=self.bb;bp=self.bp
    Su=self.sr+self.sp@x;num=self.w0*self.p0+self.zrt+self.z1@x;B=self.w0*self.dp0+self.zrtt+self.z2@x
    Qu=self.q0+integral(B/w[:,None]**2+(u/w)[:,None]*Su,s)
    A=integral(bb/w**2,s);D=integral(bp*u/w,s);H=A[:,None]*self.am+D[:,None]
    d=-coeff(Qu[-1])[self.od]/H[-1]
    S=Su+bp[:,None]*(self.ac@d);P=(num+bb[:,None]*(self.at@d))/w[:,None];Q=Qu+(H*d)@self.ac.T
    G=Q*S-P**2+(w*wss)[:,None];den=np.sqrt((Q-S)**2+4*P**2+1.e-18);cur=(abs(Q+S)+den)/(2*w[:,None])
    aa=self.ang0+integral(S[:,[0,-1]]/w[:,None],s);rz=self.rinitial+integral(np.cos(aa),s);zz=self.zinitial+integral(np.sin(aa),s)
    ax=np.array([sum(aa[-1])-np.pi,rz[-1,0]-rz[-1,1]])
    if detail:
        return dict(gauss=float(np.max(abs(G))),rms=float(np.mean(G*G)**.5),axes=ax.tolist(),z=zz[-1].tolist(),r=rz[-1].tolist(),shape=float(np.max(cur)),minQ=float(np.min(Q)),waistQ=[min(Q[-1]),max(Q[-1])],waistP=float(max(abs(P[-1]))),exitQodd=float(max(abs(Q[-1]-Q[-1,::-1]))),exitPeven=float(max(abs(P[-1]-P[-1,::-1]))),initial=float(max(abs(G[0]))),w=w[-1],k=[float(min(-w*wss)),float(max(-w*wss))],endHeight=float(zz[-1].mean()))
    pcur=.15;tag=self.geom;pos=.12
    if not jac:return np.r_[(G*self.mirror[None,:]).ravel(),tag*ax,pcur*np.maximum(cur-5.72,0).ravel(),pos*np.minimum(Q[-1]-.04,0),self.reg*x]
    dw,du,dwss=self.wm
    dqs=self.z2/w[:,None,None]**2-2*B[:,:,None]*dw[:,None,:]/w[:,None,None]**3+(du/w[:,None]-dw*(u/w**2)[:,None])[:,None,:]*Su[:,:,None]+(u/w)[:,None,None]*self.sp
    dQu=integral(dqs,s);del dqs
    dA=integral((-2*bb/w**3)[:,None]*dw,s);dD=integral(bp[:,None]*(du/w[:,None]-dw*(u/w**2)[:,None]),s)
    dH=dA[:,None,:]*self.am[None,:,None]+dD[:,None,:]
    dd=-(coeff(dQu[-1])[self.od]+d[:,None]*dH[-1])/H[-1,:,None]
    dQ=dQu+np.einsum('tjx,aj->tax',dH*d[None,:,None]+H[:,:,None]*dd[None,:,:],self.ac,optimize=True);del dQu,dH
    dS=self.sp+bp[:,None,None]*(self.ac@dd)[None,:,:]
    dP=(self.z1+bb[:,None,None]*(self.at@dd)[None,:,:]-P[:,:,None]*dw[:,None,:])/w[:,None,None]
    dG=dQ*S[:,:,None]+Q[:,:,None]*dS-2*P[:,:,None]*dP+(dw*wss[:,None]+dwss*w[:,None])[:,None,:]
    da=integral(dS[:,[0,-1],:]/w[:,None,None]-(S[:,[0,-1]]/w[:,None]**2)[:,:,None]*dw[:,None,:],s)
    dr=integral(-np.sin(aa)[:,:,None]*da,s)[-1];daxes=np.array([da[-1].sum(axis=0),dr[0]-dr[1]])
    dc=(np.sign(Q+S)[:,:,None]*(dQ+dS)+((Q-S)[:,:,None]*(dQ-dS)+4*P[:,:,None]*dP)/den[:,:,None])/(2*w[:,None,None])-cur[:,:,None]*dw[:,None,:]/w[:,None,None]
    return np.vstack([(self.mirror[None,:,None]*dG).reshape(-1,self.n),tag*daxes,(pcur*(cur>5.72)[:,:,None]*dc).reshape(-1,self.n),pos*(Q[-1]<.04)[:,None]*dQ[-1],self.reg*np.eye(self.n)])
if __name__=='__main__':
 n,m,po,nt,nd=map(int,sys.argv[1:6]);tag=float(sys.argv[6]);steps=int(sys.argv[7]);refs=g['getrefs'](m);ob=Twist(refs,n,m,po,nt,nd,tag);x=np.zeros(ob.n)
 if len(sys.argv)>8:x=np.array(json.loads(Path(sys.argv[8]).read_text())['x'])
 print('init',ob.calc(x,detail=True),flush=True)
 for reg in [4e-4,3e-5,3e-6]:
    ob.reg=reg;opt=least_squares(lambda v:ob.calc(v),x,jac=lambda v:ob.calc(v,True),x_scale='jac',max_nfev=steps,ftol=1e-9,gtol=1e-9,xtol=1e-9);x=opt.x
    info=ob.calc(x,detail=True);print(reg,opt.nfev,info,flush=True)
    fname=os.environ.get('E68_SAVE','/tmp/e68-twisted-port')+'-'+str((n,m,po,nt,nd,tag)).replace(' ','')+'.json'
    Path(fname).write_text(json.dumps(dict(x=x.tolist(),grid=[n,m,po,nt,nd,tag],summary=info)))
 del ob
 ob=Twist(refs,n,m,po,2*nt-1,2*nd-1,tag);print('fine',ob.calc(x,detail=True),flush=True)
