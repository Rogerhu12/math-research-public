"""Floating midpoint/Fourier boundary-value screen for an ordinary positive turn.
Usage: python this-file.py port.json k [modes] [meridian intervals].
State entries are cosine coefficients of log(Q), followed by sine coefficients of P/Q.
The last block holds Q at the incoming port and all sine components of P at the waist.
Only a completed lam=1 corresponds to the requested complete input interpolation.
"""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, json, sys
def data(file):
 d=json.load(open(file));return np.asarray(d['q']),np.asarray(d['p']),d['u'],d['w']
def solve(file,profile,n=12,sub=26,upto=1.):
 q,p,uend,w=data(file);seg=(len(profile)+1)//2;U=np.r_[0,profile[:seg-1],uend];T=np.array(profile[seg-1:]);K=np.diff(U)/T;step=np.repeat(T/sub,sub);kk=np.repeat(K,sub)
 us=np.concatenate([np.linspace(a,b,sub,endpoint=False) for a,b in zip(U,U[1:])]+[[U[-1]]]);um=(us[:-1]+us[1:])/2
 N=len(step);j=np.arange(1,n+1);ang=np.arange(8*n+16)*2*np.pi/(8*n+16);co=np.cos(ang[:,None]*np.arange(n+1));si=np.sin(ang[:,None]*j);cd=np.column_stack((np.zeros_like(ang),-4*si*j));sd=4*co[:,1:]*j;ptC=co.T/len(ang)*np.r_[1.,np.repeat(2,n)][:,None];ptS=2*si.T/len(ang);ny=2*n+1;alpha=np.arange(len(q))*2*np.pi/len(q);yBC=np.mean(np.log(q)[:,None]*np.cos(alpha[:,None]*np.arange(n+1)),axis=0)*np.r_[1,np.repeat(2,n)]
 z0=np.zeros(ny);z0[0]=np.log(np.sqrt(1-uend*uend))
 def field(y,k,u,J):
  Y=co@y[:n+1];V=si@y[n+1:];Yt=cd@y[:n+1];Vt=sd@y[n+1:]
  if np.any(abs(Y)>9) or np.any(abs(V)>30):raise ArithmeticError()
  a=k*np.exp(-2*Y);F=V*V+a
  f=np.r_[ptC@(-V*Yt-Vt-u*F),ptS@(-V*Vt+a*Yt+u*V*(1+F))]
  if not J:return f,None
  return f,np.block([[ptC@((2*u*a)[:,None]*co-V[:,None]*cd),ptC@((-Yt-2*u*V)[:,None]*si-sd)],
      [ptS@((-2*a*(Yt+u*V))[:,None]*co+a[:,None]*cd),ptS@((-Vt+u*(1+3*V*V+a))[:,None]*si-V[:,None]*sd)]])
 def eq(z,lam,jac):
  val=np.zeros((N+1,ny));bc=np.mean(np.log((1-lam)*np.exp(z0[0])+lam*q)[:,None]*np.cos(alpha[:,None]*np.arange(n+1)),axis=0)*np.r_[1,np.repeat(2,n)];val[-1,:n+1]=z[-1,:n+1]-bc;val[-1,n+1:]=z[0,n+1:];d0=[];d1=[];I=np.eye(ny)
  for i in range(N):
   F,J=field((z[i+1]+z[i])/2,kk[i],um[i],jac);val[i]=z[i+1]-z[i]-step[i]*F
   if jac:d0.append(-I-step[i]/2*J);d1.append(I-step[i]/2*J)
  if not jac:return val,None
  RR=sp.lil_matrix((ny,ny*(N+1)));RR[:n+1,-ny:-n]=np.eye(n+1);RR[n+1:,n+1:ny]=np.eye(n)
  left=sp.hstack((sp.block_diag(d0),sp.csr_matrix((N*ny,ny))));right=sp.hstack((sp.csr_matrix((N*ny,ny)),sp.block_diag(d1)))
  return val,sp.vstack((left+right,RR),format='csc')
 z=np.zeros((N+1,ny));z[:,0]=.5*np.log(1-us*us)
 lam=0.;delta=.08;ittot=0
 while lam<upto-1.e-10 and delta>2.e-5:
  nxt=min(upto,lam+delta);t=z.copy();ok=False
  for it in range(18):
   ittot+=1
   try:g,L=eq(t,nxt,True)
   except ArithmeticError:break
   rr=np.max(abs(g))
   if rr<1e-9:ok=True;break
   dx=sla.spsolve(L,-g.ravel()).reshape(t.shape)
   for b in range(16):
    cand=t+2.**(-b)*dx
    try:v,_=eq(cand,nxt,False)
    except ArithmeticError:continue
    if np.max(np.abs(v))<rr*(1-1e-5*2.**(-b)):break
   else:break
   t=cand
  if ok:lam=nxt;z=t;delta=min(.2,delta*1.4)
  else:delta*=.42
 Y=co@z[-1,:n+1];P=np.exp(Y)*(si@z[-1,n+1:]);pf=ptS@P;pg=2*np.mean(np.sin(alpha[:,None]*j)*p[:,None],axis=0)
 bq=ptC@np.exp(co@z[0,:n+1]);qmin=min(np.min(np.exp(co@v[:n+1])) for v in z)
 return dict(n=n,sub=sub,lam=lam,iterations=ittot,waistq=bq[:9].tolist(),pfit=pf[:8].tolist(),ptarget=pg[:8].tolist(),P8err=(pf-pg)[:8].tolist(),qmin=qmin)
if __name__=='__main__':
 port_path=sys.argv[1]; k=float(sys.argv[2]); u=data(port_path)[2]
 print(json.dumps(solve(port_path,[u/k],int(sys.argv[3]) if len(sys.argv)>3 else 12, int(sys.argv[4]) if len(sys.argv)>4 else 26),indent=2))
