"""Reproducible rejected eight-mode phase fit, 2026-12-05 (Taipei).

This is floating-point evidence only. The angular representation on both halves,
the positive pole cut, and the radial march are discrete. A zero of the chosen
eight mixed sine coefficients on the original grid transfers its leading
unfitted error to physical mode 22 in independent resolutions.

Run with Python (NumPy, SciPy) and Node. For the frozen candidate, run
    python THIS_FILE.py --candidate --eval --modes 8 --nodes 256 --res 140 --steps 4
    python THIS_FILE.py --candidate --eval --modes 24 --nodes 512 --res 420 --pole .008 --end .9999 --steps 7
    python THIS_FILE.py --candidate --eval --modes 32 --nodes 1024 --res 650 --pole .004 --end .9999 --steps 7
For the original Newton search, use --orth --ncontrol 12 --poly 3 --modes 8
--nodes 256 --res 140 --steps 4 --iters 12. The frozen angular coefficients
below use the original windowed cosine basis, independent of SVD sign choices.
The associated source vector in the orthonormalized coordinates of our run
was [-0.3355628035980989,-0.5622474302420398,-1.7419651968624992,-1.48644380697733,0.011004200041137778,0.005704887119462539,-0.004858436406446344,0.001646798133976864,0.011483591575464424,0.02372570536958452,-0.0008519029377053998,0.021219821126216332,0.019848302991419743,0.009128085963625304,0.014197335541430713,-0.01564258941862372].

Input: R383 normal-angle triangle at lambda=.15, exponential convolution on
[-.022,.022], e=0. An even pi-periodic perturbation vanishes on the circular
arc and is projected off the quadrant constant and sine-weighted moments by
quadrature. The positive radius uses the first transverse slope crossing and
a Gaussian-even-polynomial radial profile. The body x ends at .82 followed
by a modified-curvature shoulder of physical width .001. At the positive rim
we prescribe all retained nonconstant cosine coefficients of C, determine
its independent mean at the approximate polar boundary, and compare physical
sine coefficients of B with those of the actual nonlinear material body.
The nonlinear Gauss term is (gamma*eta**2+m**2)/(1+eta), gamma=K/C0**2.
The pole cutoff uses a Cartesian mode-2 leading jet, and treats all higher
mixed inhomogeneous Riccati components there as zero.

On the 8-mode training grid max mixed error was 1.55e-14 in the SVD basis
(and 1.76e-11 in the frozen raw-basis rerun after basis conversion),
mean C error +.000320116, physical sampled largest principal curvature 6.36796,
and positive meridional length 1.65653712. The grid samples of waist curvature
radius lay in [.78665999,1.15678907] with support-function change .00071762.
The external 24- and 32-mode passes found:
 modes, nodes, max trained block, max held-out block, mean C error, max curvature
    24    512      .00253332          .02340783         -.00008776     6.40780
    32   1024      .00252142          .02338488         -.00007846     6.40858
In both passes the held-out maximum is the sine coefficient at n=22.
The low-mode root does not give an all-angle cap or certified curvature.
"""
import argparse,json,subprocess
from pathlib import Path
CAP_NODE = r"""
function runPositive(a,sigma,cs,bt,beta,bas,rmi=0.01,xmax=.999,res=650,steps=25,maxit=200){
const modes=cs.length,nth=12*modes,log0=Math.log(rmi),dy=(Math.log(xmax)-log0)/res,Nx=2500,dx=1/Nx;
let nn=Array.from({length:modes},(_,i)=>2*(i+1));let co=Array.from({length:nth},(_,i)=>nn.map(n=>Math.cos(2*Math.PI*i*n/nth))),si=Array.from({length:nth},(_,i)=>nn.map(n=>Math.sin(2*Math.PI*i*n/nth)));
function kern(x){let h=1-x*x, gp=globalThis.gparams??{},mu=gp.mu??1,zone=gp.zone??1,edge=gp.edge??1;let t=2*x*x-1, coeff=gp.poly??[],t0=1,t1=t,total=0;for(let j=0;j<coeff.length;j++){total+=coeff[j]*t1;[t0,t1]=[t1,2*t*t1-t0];}return Math.exp(total)*h*(1+.5*h)*(bas+Math.exp(-beta*(mu-x)**2)+Math.exp(-beta*(mu+x)**2))*(edge+(1-edge)*(-Math.expm1(-(h*h)/(zone*zone))))}
function rad(J,full){let w=0,v=1,en=0,tab=[];let f=(x,z,V)=>[V,-J*kern(x)*z,2*J*kern(x)*z*V];for(let i=0;i<Nx;i++){let x=i*dx;if(full)tab.push([w,v,en]);let p=f(x,w,v),q=f(x+dx/2,w+dx*p[0]/2,v+dx*p[1]/2),r=f(x+dx/2,w+dx*q[0]/2,v+dx*q[1]/2),s=f(x+dx,w+dx*r[0],v+dx*r[1]);w+=dx*(p[0]+2*q[0]+2*r[0]+s[0])/6;v+=dx*(p[1]+2*q[1]+2*r[1]+s[1])/6;en+=dx*(p[2]+2*q[2]+2*r[2]+s[2])/6;}if(full)tab.push([w,v,en]);return [w,v,en,tab]}
let jl=1,jh=2;while(rad(jh,false)[1]>-sigma && jh<1e5){jl=jh;jh*=1.13;}if(jh>=1e5)throw Error('no first transverse radius');for(let i=0;i<35;i++){let jm=(jl+jh)/2;if(rad(jm,false)[1]<-sigma)jh=jm;else jl=jm;}
let J=(jl+jh)/2,[w0,v0,en0,tab]=rad(J,true),R=a/w0;
function coeff(y){let x=Math.exp(y),i=Math.min(Nx-1,Math.floor(x/dx)),u=x/dx-i; let [w,v,en]=tab[i].map((x,k)=>x+u*(tab[i+1][k]-x));return [x/w,v,J*kern(x)*w*w/en,Math.sqrt(en)/(R*w)];}
let geo=Array.from({length:res+1},(_,i)=>coeff(log0+i*dy));let mid=Array.from({length:res},(_,i)=>coeff(log0+(i+.5)*dy));
let matrix=n=>Array.from({length:res+1},()=>new Float64Array(n));let p=matrix(modes);p[0].fill(1);
for(let i=0;i<res;i++)for(let j=0;j<modes;j++){
 let [d,v,G]=mid[i],n=nn[j],b=v*(G-1),s=Math.hypot(b,2*n*Math.sqrt(G));
 let ep=(b+s)/(2*n),em=(b-s)/(2*n),P=p[i][j],h=Math.exp(-d*s*dy),diff=ep-em;
 p[i+1][j]=ep+(P-ep)*h*diff/((P-em)-(P-ep)*h);
}
function step(z,k,f,dt){let e=Math.expm1(k*dt);return z*(e+1)+f*(Math.abs(k)>1e-10?e/k:dt);}
let E=matrix(modes+1),M=matrix(modes),N=matrix(modes+1),Cref=geo.at(-1)[3];let trace=[],result,okay=false;
for(let jj=1;jj<=steps;jj++){let lam=jj/steps,dam=.38,it=0;for(it=0;it<maxit;it++){
let cmin=Infinity;for(let i=0;i<=res;i++){N[i].fill(0);let g=geo[i][2];for(let k=0;k<nth;k++){let d=E[i][0],v=0;for(let j=0;j<modes;j++){d+=E[i][j+1]*co[k][j];v+=M[i][j]*si[k][j]};cmin=Math.min(cmin,1+d);
let val=(g*d*d+v*v)/(1+d);N[i][0]+=val/nth;for(let j=0;j<modes;j++)N[i][j+1]+=2*val*co[k][j]/nth;}}
if(cmin<.001||!Number.isFinite(cmin)){trace.push(["negative",jj,it,cmin]);break;}
let eta=matrix(modes+1),mix=matrix(modes),src=matrix(modes);
for(let i=0;i<res;i++){let [d,v,g]=mid[i];for(let j=0;j<modes;j++){let n=nn[j],t=.5*(p[i][j]+p[i+1][j]),Q=.5*(N[i][j+1]+N[i+1][j+1]);src[i+1][j]=step(src[i][j],-d*(v*(1+g)+n*t),-d*(n+v*t)*Q,dy);}}
for(let j=0;j<modes;j++)eta[res][j+1]=cs[j]*lam/Cref;
for(let i=res-1;i>=0;i--){let [d,v,g]=mid[i];for(let j=0;j<modes;j++){let n=nn[j],t=.5*(p[i][j]+p[i+1][j]),Q=.5*(N[i][j+1]+N[i+1][j+1]),s=.5*(src[i][j]+src[i+1][j]);eta[i][j+1]=step(eta[i+1][j+1],d*(n*t-2*v*g),d*(n*s+v*Q),-dy);}}
eta[0][0]=Math.hypot(1,eta[0][1])-1;
for(let i=0;i<res;i++){let [d,v,g]=mid[i],s=.5*(N[i][0]+N[i+1][0]);eta[i+1][0]=step(eta[i][0],-2*d*v*g,d*v*s,dy);}
let delta=0;for(let i=0;i<=res;i++){for(let j=0;j<modes;j++)mix[i][j]=p[i][j]*eta[i][j+1]+src[i][j];for(let j=0;j<=modes;j++){let dd=eta[i][j]-E[i][j];delta=Math.max(delta,Math.abs(dd));E[i][j]+=dam*dd;}for(let j=0;j<modes;j++)M[i][j]+=dam*(mix[i][j]-M[i][j]);}
if(delta<2e-6){trace.push([lam,it,cmin,eta[0][1],(1+E[res][0])*Cref,M[res][0]*Cref]);break;}
}
if(it>=maxit||trace.at(-1)?.[0]==="negative")break;if(jj===steps)okay=true;
}
let curv=0,cmin=Infinity;for(let i=0;i<=res;i++){let G=geo[i][2],C0=geo[i][3];for(let k=0;k<nth;k++){let c=1+E[i][0],b=0;for(let j=0;j<modes;j++){c+=E[i][j+1]*co[k][j];b+=M[i][j]*si[k][j];}let A=(G+b*b)/c;curv=Math.max(curv,.5*C0*(A+c+Math.hypot(A-c,2*b)));cmin=Math.min(cmin,c*C0);}}return {R,J,curv,cmin,p:Array.from(p.at(-1)),okay,trace:trace.slice(-4),mean:(1+E.at(-1)[0])*Cref,bt:bt,cap:Array.from(M.at(-1),x=>x*Cref)};
}

import fs from 'node:fs';
let r=JSON.parse(fs.readFileSync(0,'utf8')),o=[];
for(let rec of r.rows){globalThis.gparams=rec.par;
let a=runPositive(rec.a,rec.s,rec.C,rec.M,rec.par.beta,rec.par.bs,r.pole??.012,r.edge,r.res,r.steps,120);
o.push({ok:a.okay,err:a.cap.map((x,i)=>x-rec.M[i]),mean:a.mean-rec.cm,R:a.R,J:a.J,kmax:a.curv,cmin:a.cmin,trace:a.trace});}
console.log(JSON.stringify(o));

"""
import numpy as np
from scipy.special import beta
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
here=Path(__file__).parent
ap=argparse.ArgumentParser()
ap.add_argument('--modes',type=int,default=6);ap.add_argument('--nodes',type=int,default=256)
ap.add_argument('--res',type=int,default=120);ap.add_argument('--steps',type=int,default=5)
ap.add_argument('--cut',type=float,default=.82);ap.add_argument('--iters',type=int,default=4)
ap.add_argument('--width',type=float,default=.001);ap.add_argument('--offset',type=int,default=1)
ap.add_argument('--zscale',type=float,default=.3);ap.add_argument('--coeff')
ap.add_argument('--rcond',type=float,default=.0002);ap.add_argument('--orth',action='store_true');ap.add_argument('--bet',type=float,default=25);ap.add_argument('--ncontrol',type=int)
ap.add_argument('--poly',type=int,default=0);ap.add_argument('--pole',type=float,default=.012);ap.add_argument('--end',type=float,default=.9995);ap.add_argument('--bs',type=float,default=.0008);ap.add_argument('--zone',type=float,default=.2);ap.add_argument('--edge',type=float,default=1);ap.add_argument('--eval',action='store_true');ap.add_argument('--save');ap.add_argument('--maxdg',type=float,default=.05)
ap.add_argument('--candidate',action='store_true')
args=ap.parse_args()
if args.candidate:
 args.ncontrol=12;args.poly=3;args.orth=False;args.coeff='[-0.3355628035980989,-0.5622474302420398,-1.7419651968624992,-1.48644380697733,-17123.122755161585,-14057.866508580884,-10619.808843709268,-7347.060641200876,-4623.209891672999,-2620.6290680077946,-1319.7090757782325,-578.4982259672174,-213.84955506446715,-63.25134397711193,-13.493244548206418,-1.574257802689688]'
nrp=args.poly+1;n=args.nodes;m=args.modes;nc=args.ncontrol or m-1
P=8192;zeta=np.arange(P)*(2*np.pi/P);ks=np.fft.fftfreq(P,1/P);kn=np.fft.fftfreq(n,1/n);kn[n//2]=0
ns=np.arange(2,P//2,6);cc=np.ones(len(ns))
for i in range(1,len(cc)):cc[i]=cc[i-1]*(i-1+2/3)/i
g,w=leggauss(288);w*=np.exp(-1/(1-g*g));w/=w.sum()
cc*=2/(beta(1/3,1/3)/3)*(-1.)**np.arange(len(cc))/(3*np.arange(len(cc))+1)*(np.cos(np.outer(.022*ns,g))@w)
fc=np.zeros(P,complex);fc[ns]=fc[-ns]=cc*P/2
rho0=1+.15*np.fft.ifft(fc).real
arg=np.cos(2*(np.pi/6-.022))-np.cos(2*zeta)
window=np.zeros_like(arg)
window[arg>0]=np.exp(-(.12/arg[arg>0])**2)
raw=np.cos(np.outer(np.arange(nc+2)*2,zeta))*window
quarter=slice(0,P//4+1)
mom=np.array([raw.mean(axis=1),np.trapezoid(raw[:,quarter]*np.sin(zeta[quarter]),zeta[quarter],axis=1)]) if hasattr(np,'trapz') else np.array([raw.mean(axis=1),np.trapezoid(raw[:,quarter]*np.sin(zeta[quarter]),zeta[quarter],axis=1)])
basis=raw[2:]-np.linalg.solve(mom[:,:2],mom[:,2:]).T@raw[:2]
if args.orth:
 U,d,V=np.linalg.svd(basis,full_matrices=False)
 basis=np.sqrt(P)*V
 if d[-1]/d[0]<1e-13: raise ValueError(('angular basis degeneracy',d[-1]/d[0]))
# radial normalization, using the same oscillator as R388
cc=[1.]
for j in range(24):cc.append((-1.5*cc[-1]+2.25*(cc[-2] if j else 0))/((3*j+3)*(3*j+2)))
cc=np.array(cc)
def radial(x):
 z=np.polynomial.polynomial.polyval(x**3,cc);v=-2*x*x*np.polynomial.polynomial.polyval(x**3,np.arange(1,len(cc))*cc[1:]);d=.09+v*v
 return 1/z,v/np.sqrt(d),-.09*x*(2/3-x**3)*z**4/d**2,1.5*np.sqrt(d)/z**2
def evolve(y,ro):
 a,s,K,clock=ro; u,v=y[:,0],y[:,1]
 Y=np.fft.ifft(1j*kn*np.fft.fft(y,axis=-1),axis=-1).real; du,dv=Y[:,0],Y[:,1]
 S=u*u+K*v*v;b=s/a
 return clock*np.stack(((u*du+K*v*dv)/a-b*u*(1+S),(u*dv-v*du)/a+b*v*(1-S)),axis=1)
def rk(y,h,r0,r1,r2):
 p=evolve(y,r0);q=evolve(y+h*p/2,r1);r=evolve(y+h*q/2,r1);s=evolve(y+h*r,r2)
 return y+h*(p+2*q+2*r+s)/6
def residual(rows):
 th=np.arange(n)*(2*np.pi/n)
 yy=[];meta=[]
 for row in rows:
  rho=rho0+row[nrp:]@basis
  prim=np.fft.fft(rho-1);prim[1:]/=1j*ks[1:];prim[0]=0
  tt=zeta+np.fft.ifft(prim).real
  if rho.min()<.52 or rho.max()>1.5:
   raise ValueError((rho.min(),rho.max()))
  vv=-CubicSpline(np.r_[tt,2*np.pi],np.r_[rho,rho[0]],bc_type='periodic')(th)
  yy.append([np.zeros(n),vv]);dF=np.fft.fft(rho-rho0)/(1-ks*ks+(np.abs(ks)==1));dF[np.abs(ks)==1]=0
  meta.append([rho.min(),rho.max(),np.abs(np.fft.ifft(dF).real).max()])
 yy=np.array(yy)
 nr=round(args.cut/.001);dx=args.cut/nr
 for i in range(nr):yy=rk(yy,dx,radial(i*dx),radial((i+.5)*dx),radial((i+1)*dx))
 a,s,k,_=radial(args.cut);ww=args.width
 def rr(x,y):return [y[1],-k*(1-(x/ww)**2)*y[0]]
 ss=solve_ivp(rr,(0,ww),[a,s],dense_output=True,rtol=1e-11,atol=1e-14)
 def shoulder(x):return *ss.sol(x),k*(1-(x/ww)**2),1
 dx=ww/40
 for i in range(40):yy=rk(yy,dx,shoulder(i*dx),shoulder((i+.5)*dx),shoulder((i+1)*dx))
 a,s=ss.y[:,-1];co=np.fft.rfft(-1/yy[:,1],axis=-1)/n;mi=np.fft.rfft(yy[:,0]/yy[:,1],axis=-1)/n
 records=[]
 for i,row in enumerate(rows):
  par={'beta':args.bet*np.exp(row[0]),'bs':args.bs,'mu':1,'edge':args.edge,'zone':args.zone,'poly':row[1:nrp].tolist()}
  records.append(dict(a=a,s=s,C=(2*co[i,2:2*m+1:2].real).tolist(),M=(-2*mi[i,2:2*m+1:2].imag).tolist(),cm=co[i,0].real,par=par))
 proc=subprocess.run(['node','--input-type=module','-e',CAP_NODE],input=json.dumps(dict(rows=records,edge=args.end,pole=args.pole,res=args.res,steps=args.steps)),capture_output=True,text=True,check=True)
 ans=json.loads(proc.stdout)
 return np.array([a['err'] for a in ans]),ans,meta
v=np.zeros(nc+nrp) if args.coeff is None else np.array(json.loads(args.coeff))
if args.eval:
 e,rep,me=residual([v])
 print(json.dumps(dict(co=v.tolist(),meta=[float(z) for z in me[0]],result=rep[0])),flush=True);quit()
ds=np.r_[np.full(nrp,.001),np.full(nc,.0001)]
for it in range(args.iters):
 trial=np.vstack([v]+[v+np.eye(nc+nrp)[i]*ds[i] for i in range(nc+nrp)])
 e,report,meta=residual(trial)
 print(it,'control',v.tolist(),'rho',meta[0],'R',report[0]['R'],'ok',report[0]['ok'],'kmax',report[0]['kmax'],'mean',report[0]['mean'],'err',e[0].tolist(),flush=True)
 if args.save:Path(args.save).write_text(json.dumps(v.tolist()))
 if not all(x['ok'] for x in report):print(report[0]['trace'],flush=True);break
 J=(e[1:]-e[0]).T/ds
 sv=np.linalg.svd(J,compute_uv=False)
 reg=args.rcond
 for trial_reg in range(20):
  penalty=np.diag(np.r_[np.full(nrp,.04),np.ones(nc)])*reg
  update=np.linalg.lstsq(np.vstack((J,penalty)),np.r_[-e[0],np.zeros(nc+nrp)],rcond=1e-13)[0]
  if np.max(np.abs(update[nrp:]@basis))<=args.maxdg*1.34:break
  reg*=1.8
 factor=min(1,.6/max(np.max(abs(update[:nrp])),1e-15),args.maxdg/max(np.max(np.abs(update[nrp:]@basis)),1e-15))
 print('singular ratio',sv[-1]/sv[0],'step norm',np.linalg.norm(update),'damping',factor,flush=True)
 v+=factor*update
