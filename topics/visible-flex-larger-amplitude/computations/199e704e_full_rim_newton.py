"""Block Newton solve on the original quintic Darboux equations, including signed-curvature cells."""
import argparse,json,os,tempfile
from pathlib import Path
import numpy as np
from scipy.linalg import lu_factor,lu_solve
def read(p):return json.loads(Path(p).read_bytes())
def full_newton(w,raw,geo,Nt,maxsteps,size,checkpoint,zero_turn):
 a=np.array(w['jets'],float)[:,:,:size+1];M=size;Q=M+1;R=float.fromhex(raw['R_hex']);W=float.fromhex(raw['W_hex']);coef=np.array(list(map(float.fromhex,geo['coefficients_hex'])));r=np.array([a/b for a,b in w['radial']]);N=len(r)-1;scale=(r[-1]-r[0])/N;ss=np.array([1.,scale,scale**2]);Y=-a*ss[None,:,None];freq=2*np.arange(Q);u=np.arange(Nt)*2*np.pi/Nt;C=np.cos(u[:,None]*freq);S=np.sin(u[:,None]*freq);project=C.T*(np.where(np.arange(Q)==0,1.,2.)[:,None]/Nt)
 if Nt<=6*M:raise ValueError('quadratic Fourier products require angles > 6*modes before retained projection')
 wins=np.array([(50,250),(100,280),(100,280),(18,100),(150,285),(200,285),(30,160),(65,220),(45,120),(120,200),(200,250),(30,70),(240,285)])/1000.
 def metric(t):
  k=15*W/(8*R);q=t/R;v0=k*t*(1-2*q*q/3+q**4/5);d0=k*(1-q*q)**2;v=v0;d=d0
  for j,(a,b) in enumerate(wins):
   if not a<t<b:continue
   h=(t-a)/(b-a);g=h*(1-h);F=64*g**3;P=192*g*g*(1-2*h)/(b-a)
   if j==1:v-=coef[j]*v0*F;d-=coef[j]*(d0*F+v0*P)
   else:v+=coef[j]*F;d+=coef[j]*P
  return 1+v*v,t*v*d
 H=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]]);g1=(1-1/np.sqrt(3))/2;g2=1-g1
 def point(i,x):
  h=r[i+1]-r[i];v=np.array([1.,x,x*x,x**3,x**4,x**5]);d=np.array([0.,1.,2*x,3*x*x,4*x**3,5*x**4])/h;dd=np.array([0.,0.,2.,6*x,12*x*x,20*x**3])/(h*h);hb=(H@np.array([v,d,dd]).T)*np.tile([1,h/scale,(h/scale)**2],2)[:,None];rr=r[i]+x*h;E,p=metric(rr);return i,hb,rr,E,p
 pts=[[point(i-1,g2) if i else None,point(i,0) if i<N else point(i-1,1),point(i,g1) if i<N else None] for i in range(N+1)]
 def detail(y,pp,jac):
  i,Hh,t,E,p=pp;z,v,ac=Hh.T@np.vstack((y[i],y[i+1]));s=C@v;a=C@ac;zth=S@(-freq*z);tt=C@(-freq**2*z);vm=S@(-freq*v);B=(E*tt+t*s)/t**2;V=t*vm-zth;F=B*a-(p*t*s*tt+E*V*V+p*t*t-p*zth*zth)/t**4;f=project@F
  if not jac:return f,np.max(abs(F)),np.min(B),None
  R1=project@(B[:,None]*C);R2=project@((a/t-p*tt/t**3)[:,None]*C);R3=(project@((E*a-p*s/t)[:,None]*C))*(-freq**2/t**2)
  R4=(project@((-2*E*V/t**3)[:,None]*S))*(-freq);R5=(project@(((2*E*V+2*p*zth)/t**4)[:,None]*S))*(-freq)
  blocks=scale**2*(Hh[:,2,None,None]*R1+Hh[:,1,None,None]*(R2+R4)+Hh[:,0,None,None]*(R3+R5));return f,np.max(abs(F)),np.min(B),blocks
 turnN=2048;angle=np.arange(turnN)*np.pi/turnN; tc=np.cos(angle[:,None]*freq);ts=np.sin(angle[:,None]*freq);rr=r[0];ee=metric(rr)[0]
 def spin(y,derivative=False):
  z=y[0,0];v=y[0,1]/scale
  av=tc@v;bb=-(ts@(freq*z))/rr;cc=-(tc@(freq**2*z))/rr
  U=1-bb**2;D=U-av**2/ee;V=(ee*D)**-.5;H=1+av*cc/U;val=(V*H).mean()-1
  if not derivative:return val
  ga=V*(cc/U+H*av/(ee*D));gb=V*(2*bb*av*cc/U**2+H*bb/D);gc=V*av/U
  gz=-(gb@ts*freq+gc@tc*freq**2)/(rr*turnN);gv=ga@tc/(scale*turnN)
  return val,gz,gv
 def evaluate(y,jac=False):
  peak=0;whole=0;minB=1e6;D=3*Q
  if jac:
   fd,path=tempfile.mkstemp(prefix='cap-block-',suffix='.bin');
   try:os.posix_fallocate(fd,0,8*(N+1)*D*D)
   finally:os.close(fd)
   fac=np.memmap(path,dtype='float64',mode='r+',shape=(N+1,D,D));sol=np.zeros((N+1,D));os.unlink(path)
  for i,row in enumerate(pts):
   if jac:lo=np.zeros((D,D));mid=np.zeros((D,D));hi=np.zeros((D,D));rhs=np.zeros(D)
   for j,p in enumerate(row):
    sl=slice(j*Q,(j+1)*Q)
    if p is None:
     if jac:
      mid[sl,:Q]=np.eye(Q)
      if zero_turn and i==0:
       va,gz,gv=spin(y,True);mid[0,:Q]=gz;mid[0,Q:2*Q]=gv;rhs[0]=-va
     continue
    g,sp,b,bb=detail(y,p,jac);peak=max(peak,np.max(abs(g)));whole=max(whole,sp);minB=min(minB,b)
    if jac:
     rhs[sl]=-g*scale**2;pair=[lo,mid] if p[0]<i else [mid,hi]
     for side,block in enumerate(pair):block[sl]=np.concatenate(bb[3*side:3*side+3],axis=1)
   if jac:
    if i:mid-=lo@fac[i-1];rhs-=lo@sol[i-1]
    lu=lu_factor(mid,check_finite=False);vv=lu_solve(lu,np.column_stack([hi,rhs]),check_finite=False);fac[i]=vv[:,:D];sol[i]=vv[:,-1]
  if jac:
   for i in range(N-1,-1,-1):sol[i]-=fac[i]@sol[i+1]
   del fac;step=sol.reshape(N+1,3,Q);step[0,0,1 if zero_turn else 0:]=0;step[-1,0]=0
  else:step=None
  return peak,whole,minB,step
 history=[];oldbase=w['base'];oldinner=w['inner'][0][0];base_offset=w.get('polar_translation',0.)
 def export(y):
  a=-y/ss[None,:,None];shift=a[0,0,0];base=oldbase+shift;a[:,0,0]-=shift;a[0,0,0]=0;a[-1,0,0]=w['outer']['height'][0]-base
  w['base']=base;w['inner'][0][0]=oldinner+shift;w['polar_translation']=base_offset+shift;w['jets']=a.tolist();w['block_history']=history;w['spin']=spin(y);Path(checkpoint).write_text(json.dumps(w,separators=(',',':'))+'\n')
 def merit(y,p):
  return p+(2000*abs(spin(y)) if zero_turn else 0.)
 for it in range(maxsteps):
  pe,wh,b,dy=evaluate(Y,True);status=dict(it=it,projected=pe,angular=wh,B=b,spin=spin(Y));history.append(status);print(json.dumps(status),flush=True)
  if pe<2e-10 and (not zero_turn or abs(spin(Y))<1e-13):break
  for alpha in 2.**(-np.arange(13)):
   Yn=Y+alpha*dy;res=evaluate(Yn);pnew,wnew,bnew,_=res
   if bnew>0 and merit(Yn,pnew)<merit(Y,pe):Y=Yn;status['step']=alpha;break
  else:break
  export(Y)
 pe,wh,b,_=evaluate(Y);export(Y);print(json.dumps(dict(final=[pe,wh,b],spin=spin(Y),polar_translation=w.get("polar_translation"),N=N,M=M,Nt=Nt)),flush=True)
import argparse,copy,contextlib,json
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import numpy as np
def load_module(f):
 sp=spec_from_file_location('rim_solver',f);m=module_from_spec(sp);sp.loader.exec_module(m);return m
def rotation(r,R,W,coef):
 wins=np.array([[50,250],[100,280],[100,280],[18,100],[150,285],[200,285],[30,160],[65,220],[45,120],[120,200],[200,250],[30,70],[240,285]])/1000
 k=15*W/(8*R);q=r/R;v0=k*r*(1-2*q*q/3+q**4/5);d0=k*(1-q*q)**2;v=v0.copy();d=d0.copy()
 for j,(a,b) in enumerate(wins):
  live=(r>a)&(r<b);h=np.where(live,(r-a)/(b-a),0.);g=h*(1-h);F=64*g**3;P=192*g*g*(1-2*h)/(b-a)
  if j==1:v-=coef[j]*v0*F;d-=coef[j]*(d0*F+v0*P)
  else:v+=coef[j]*F;d+=coef[j]*P
 return v,d
def main():
 p=argparse.ArgumentParser();p.add_argument('seed',type=Path);p.add_argument('out',type=Path);p.add_argument('--source',type=Path,default=Path('scripts'));p.add_argument('--solver',type=Path,default=Path(__file__));p.add_argument('--step',type=float,default=.125);p.add_argument('--modes',type=int,default=32);p.add_argument('--angles',type=int,default=256);v=p.parse_args();v.out.mkdir(exist_ok=True,parents=True);m=load_module(v.solver);target=m.read(v.seed);raw=m.read(v.source/'parameters/keep-shared-cap/raw-100.json');geo=m.read(v.source/'parameters/null-original-returns/keep/annulus-final.json');R=float.fromhex(raw['R_hex']);W=float.fromhex(raw['W_hex']);coef=np.array(list(map(float.fromhex,geo['coefficients_hex'])));r=np.array([a/b for a,b in target['radial']]);a=r[0];M=v.modes;Q=M+1;t,w=np.polynomial.legendre.leggauss(10);h=np.diff(r);ri=r[:-1,None]+.5*h[:,None]*(t+1);integ=np.r_[0.,np.cumsum((rotation(ri,R,W,coef)[0]@w)*h/2)];dr,dd=rotation(r,R,W,coef)
 inn=np.pad(np.array(target['inner'][0]),(0,Q))[:Q];outer=np.array(target['outer']['height'][:Q]);w=copy.deepcopy(target);y=np.zeros((len(r),3,Q));y[:,0,0]=-integ;y[:,1,0]=-dr;y[:,2,0]=-dd;w['base']=outer[0]+integ[-1];w['polar_translation']=w['base']-target['base'];w['jets']=y.tolist()
 ind=2*np.arange(1,Q);tp=(r[:,None]/R)**ind;tn=(a/r[:,None])**ind;c=(a/R)**ind;B=[]
 for ip,f,ends in [(ind,tp,outer[1:]),(-ind,tn,inn[1:])]:
  B.append(np.stack([(f-c)/(1-c),ip*f/(r[:,None]*(1-c)),ip*(ip-1)*f/(r[:,None]**2*(1-c))],axis=1)*ends[None,None,:])
 B=B[0]+B[1];tau=0.;step=v.step;out=v.out;attempts=[]
 while tau<1:
  h=min(step,1-tau);to=tau+h;trial=copy.deepcopy(w);yy=np.array(w['jets']);yy[:,:,1:]+=h*B;trial['inner'][0]=[w['base'],*(to*inn[1:])];trial['outer']['height']=[outer[0],*(to*outer[1:])];yy[0,0,1:]=to*inn[1:];yy[-1,0,1:]=to*outer[1:];yy[-1,0,0]=outer[0]-trial['base'];trial['jets']=yy.tolist();trial['continuation_tau']=to
  with open(out/'current.log','w') as f,contextlib.redirect_stdout(f):m.full_newton(trial,raw,geo,v.angles,12,M,out/'trial.json',True)
  hist=trial['block_history'];last=hist[-1];success=bool(last['projected']<3e-8 and abs(trial['spin'])<1e-12 and last['B']>0);rec={'from':tau,'to':to,'last':last,'spin':trial['spin'],'success':success};attempts.append(rec);print(json.dumps(rec),flush=True)
  if success:
   w=trial;tau=to;step=min(.2,h*1.5);(out/'field.json').write_text(json.dumps(w,separators=(',',':'))+'\n')
  else:
   step=h/2
   if step<.002:break
 (out/'path.json').write_text(json.dumps(attempts,separators=(',',':'))+'\n')
 if tau!=1:raise RuntimeError('Branch stopped at '+str(tau))
if __name__=='__main__' and __import__('sys').argv[1:2]==['rotation']:
 del __import__('sys').argv[1]
 main()
elif __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('field',type=Path);p.add_argument('--zero-turn',action='store_true');p.add_argument('--source',type=Path,default=Path('scripts'));p.add_argument('out',type=Path);p.add_argument('--angles',type=int,default=256);p.add_argument('--steps',type=int,default=8);p.add_argument('--modes',type=int,default=32);a=p.parse_args();w=read(a.field);raw=read(a.source/'parameters/keep-shared-cap/raw-100.json');geo=read(a.source/'parameters/null-original-returns/keep/annulus-final.json');a.out.parent.mkdir(exist_ok=True,parents=True);full_newton(w,raw,geo,a.angles,a.steps,a.modes,a.out,a.zero_turn)
