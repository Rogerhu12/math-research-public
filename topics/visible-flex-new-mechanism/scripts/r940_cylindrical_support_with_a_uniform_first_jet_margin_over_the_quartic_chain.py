"""Check the cylindrical sufficient condition for the rolling tube, except for curvature, on the continuous quartic time chain.
Use a common regularized cylindrical frame and all angular and height levels.
"""
import static_gram as g
from static_gram import (A,exact,one,zero,pi,unit,ctx,Poly,Matrix,comb,
  bycontrol,bernstein,angles,basis3,operators,full_panel)
from pathlib import Path
from collections import Counter
import hashlib,json,sys,math,time
import numpy as np
import multiprocessing as mp
ctx.prec=184
start=time.monotonic()
def report(tag,**kw):print(tag,json.dumps(kw,default=str),flush=True)
def load_source(cfg):
 def data(file,sha):
  p=Path(file)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
  return np.load(p,allow_pickle=False)
 item=cfg['sources'][0];parent=data(item['input'],item['sha'])
 base=data('annulus/local-0.npz','3e7fce7fd1abb83c3065e37bf6e2cb962da859c702f15807d951c482894f5def')
 history=[]
 for j,w in enumerate(cfg['past']+cfg['patch']):
  grid=dict(knots=sorted(set(cfg['knots']+w['add'])),angular=w['angular'])
  history.append((grid,base['level'+str(j)]))
 sites=sorted(set(v for gg,_ in history for v in gg['knots']))
 return parent,history,base['pole'],sites




def design(cfg,source,n,m):
 sites=source[-1]
 return dict(knots=sorted(set(cfg['knots'])|set(sites[::n])|{1}),angular=m)




def pin():
 p=Path("centers.npz")
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='d0bec19fb6bfd65a5d2e7aafb0ca20adecbf310afe9aaf84f5187e6c6f9da78c'
 old=np.load(p,allow_pickle=False)
 return old['weights'],old['polar_cartesian']



def reload_midpoints():
 w,v=pin()
 q=Path('principal.npy')
 assert hashlib.sha256(q.read_bytes()).hexdigest()=='05bf3c4f742320d7b9108e1d5da51333f7177b740ec40f97802db4062b9a0b68'
 z=np.load(q,allow_pickle=False)
 return w,v,z

def quarters():
 p=Path("quarters.npy")
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='00ccda230d9f7a4e04bb983ac7b1bccb5296a6fc575bdb308e56880ec3c79fbf'
 return np.load(p,allow_pickle=False)

def restore():
 global coarse_trace
 def read(path,sha):
  p=Path(path)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
  return np.load(p,allow_pickle=False)
 a=read('quartic-traces.npz','5d3cbb7fb7b7b0fe1fce11bc70c07f9d9413713f6538901113506911f76920bf')
 b=read('all-intervals.npz','509bd65b161499f8e6cadcf9f44971785a620d3576faea49268d983dfae2ed6a')
 c=read('endpoints.npz','9d8112513ce6c31ce4fa740825af3171d4ebaad517a9a7e9374db4832a571650')
 coarse_trace=dict(zip(a['ids'],a['coeff']))
 trace=dict(zip(b['ids'],b['coeff']))
 return trace,c



def controls(y):
 def num(a):return np.array([A(b) for b in a],dtype=object)
 # Quartic Bernstein coefficients recovered from the actual five nodes.
 U=[A(i)/4 for i in range(5)]
 T=Matrix([[comb(4,k)*u**k*(1-u)**(4-k) for k in range(5)] for u in U])
 B=(T.inv()*Matrix([list(q) for q in y])).tolist()
 return np.asarray(B,dtype=object)

# An interval is stored as midpoint + [-radius,radius], stacked vertically.
# All arithmetic after Arb uses binary64 and an absolute plus relative guard.
NA=480
def box(a):
 m=float(a.mid())
 r=(float(a.rad())+abs(m)*1.e-15+1.e-260)*1.00000001
 assert A(m)-A(r)<a and A(m)+A(r)>a
 return m,r

def boxes(a):
 z=np.asarray(a,dtype=object)
 return np.asarray([box(t) for t in z.ravel()],dtype=float).T.reshape(2,*z.shape)
def pad(x):return (np.abs(x)+1.e-4)*3.e-11
def pack(m,r):
 r=r+pad(m)+pad(r)
 return np.stack((m,r))
def sumiv(A,B):
 return pack(A[0]+B[0],A[1]+B[1]+pad(A[0])+pad(B[0]))
def neg(A):return np.stack((-A[0],A[1]))
def mul(A,B):
 a,b=A;c,d=B
 return pack(a*c,(np.abs(a)+b)*d+b*np.abs(c))
def matmul(A,B):
 a,b=A;c,d=B
 assert a.shape[-1]<=2000
 return pack(a@c,(np.abs(a)+b)@d+b@np.abs(c)+pad(np.abs(a)@np.abs(c)))
def hull(F,axis):
 m,r=F
 x=np.min(m-r-pad(m)-pad(r),axis=axis)
 y=np.max(m+r+pad(m)+pad(r),axis=axis)
 return pack(.5*(x+y),.5*(y-x)+pad(x)+pad(y))
def lower(F):
 return F[0]-F[1]-pad(F[0])-pad(F[1])
def clock(tag,**kw):
 import resource
 report(tag,**kw,mb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,seconds=time.monotonic()-start)

# The eight components are X/rho, Y/rho, Xv/L, Yv/L, Zv/(L rho),
# Xtheta/(C rho), Ytheta/(C rho), Ztheta/(C rho^2).
components=[(0,0,0,1),(1,0,0,1),(0,1,0,0),(1,1,0,0),(2,1,0,1),(0,0,1,1),(1,0,1,1),(2,0,1,2)]

def norm_rows(row,i,d,p):
 n=len(row)-1
 u,v=mesh[i:i+2]
 if d:
  row=[(y-x)*n/(L*(v-u)) for x,y in zip(row,row[1:])]
  n-=1
 r=1-u;s=1-v
 out=[]
 for j,q in enumerate(row):
  if p==0:den=one
  if p==1:den=(r*(n-j)+s*j)/n
  if p==2:den=(r*r*(n-j)*(n-j-1)+2*r*s*j*(n-j)+s*s*j*(j-1))/(n*(n-1))
  # Those vanished coefficients are zero by the prescribed polar jet.
  if i+1==nr and n-j<p:
   out.append(out[-1])
  else:
   assert den>0
   out.append(q/den)
 return out

def originals(k):
 W=vecs[k]
 M=bernstein(cfg,W[n:],K).tolist()
 cols=len(M[0])
 P=angles(zero,W[:n],cfg["top"],2*NA,14,C)[1][:NA]
 U=[[],[]];h=pi/(4*NA)
 for piece in P:
  q=[Poly(row) for row in piece.tolist()]
  U[0].append([f(unit) for f in q])
  U[1].append([f.derivative()(unit)/(h*C) for f in q])
 V=[boxes(u).transpose(0,2,1) for u in U]
 vals=[]
 for axis,d,t,p in components:
  A0=[]
  for i in range(nr):
   ix=18*i+6*axis
   R=np.asarray(M[ix:ix+6],dtype=object)
   if t:
    R[:,4]=zero   # derivative of the constant harmonic vanishes
   A0.extend(norm_rows(R,i,d,p))
  X=matmul(boxes(A0),V[t])
  vals.append(hull(X.reshape(2,nr,6-d,NA),1))
 return mul(np.stack(vals,axis=1),boxes(scale).reshape(2,1,1,1))

def prepare_layer(grid):
 knots=grid["knots"];m=grid['angular']
 key=tuple(knots),m
 if key in pre:return pre[key]
 x=[A(str(v)) for v in knots]
 t=[-v for v in x[3:0:-1]]+x+[2-v for v in x[-2:-5:-1]]
 U=[A(2*i+1)/8 for i in range(4)]
 W=Matrix([[comb(3,j)*u**j*(1-u)**(3-j) for j in range(4)] for u in U]).inv()
 loc=[]
 aiv={}
 for i in range(nr):
  k=max(j for j,v in enumerate(knots) if v<=fine[i])
  assert knots[k+1]>=fine[i+1]
  loc.append(np.arange(k,k+4))
  B=[]
  for r in U:
   z=basis3(mesh[i]+(mesh[i+1]-mesh[i])*r,t,k)
   B.append([z[q] for q in range(k,k+4)])
  P=np.asarray((W*Matrix(B)).tolist(),dtype=object)
  for _,d,j,p in components:
   key2=(d,j,p)
   if key2 in aiv and len(aiv[key2])>i:continue
   Q=norm_rows(P,i,d,p)
   if j:Q=[[v*(2*m)/(pi*C) for v in row] for row in Q]
   aiv.setdefault(key2,[]).append(Q)
 aiv={k:boxes(z) for k,z in aiv.items()}
 # A cell has angular cubic controls k..k+3. Derivatives have 3.
 ix={}
 for j in [0,1]:
  cut=[]
  for l in range(NA):
   low=l*m//NA;hi=((l+1)*m-1)//NA
   cut.append(np.arange(low,hi+4-j))
  nmax=max(map(len,cut))
  ix[j]=np.array([np.pad(i,(0,nmax-len(i)),mode='edge') for i in cut])
 out=(np.array(loc),aiv,ix)
 pre[key]=out
 return out

def field(grid,v,center):
 loc,sc,ang=prepare_layer(grid)
 r=grid['knots'];m=grid['angular']
 T=operators(r,m,center)
 assert len(v)==T[0].shape[1]
 q=[]
 for B in T:
  assert np.max(np.diff(B.indptr))<=1 and np.all(abs(B.data)==1.)
  q.append((B@v).reshape(len(r)+2,m+3))
 vals=[]
 for axis,d,t,p in components:
  F=q[axis]
  if t:
   M=np.diff(F,axis=1)
   E=pad(F[:,:-1])+pad(F[:,1:])
  else:
   M=F
   E=np.zeros_like(M)
  Y=np.stack([M[loc],E[loc]])
  X=matmul(sc[d,t,p],Y)
  Z=hull(X,1)
  vals.append(hull(Z[:,:,ang[t]],2))
 return np.stack(vals,axis=1)

def profiles():
 global T0,T2,Tphi,Co,Si
 P=[[],[],[]]
 for l,r in zip(fine,fine[1:]):
  u=A(str(l));v=A(str(r))
  if l>=.91:A0,A2,A3=zero,-L,-L*L/C
  elif r<=.58:A0,A2,A3=zero,zero,zero
  else:
   rho=one-u.union(v)
   a=A(str(max(l,.58)));b=A(str(min(r,.91)))
   t=(a.union(b)-A('.58'))/A('.33')
   s=t*t*t*(10+t*(-15+6*t))
   der=30*t*t*(one-t)*(one-t)/A('.33')
   A0=der/(L*rho)
   A2=L*(der*rho/2-s)
   A3=-(L*L/C)*s
  for p,z in zip(P,[A0,A2,A3]):p.append(z)
 T0,T2,Tphi=[boxes(v).reshape((2,-1,1)) for v in P]
 ang=[A(k).union(A(k+1))*pi/NA for k in range(NA)]
 Co=boxes([v.cos() for v in ang]).reshape((2,1,-1))
 Si=boxes([v.sin() for v in ang]).reshape((2,1,-1))
def polar(v):
 a,b,c=[boxes(exact(a)).reshape(2,1,1) for a in list(v)+[0.]*(3-len(v))]
 z=np.zeros_like(null)
 z[:,4]=sumiv(mul(T0,a),mul(T2,sumiv(b,mul(Co,c))))
 z[:,7]=mul(Tphi,mul(c,Si))
 return z
def corr(grid,v,center=False):
 r=2 if center else 3
 return sumiv(field(grid,v[:-r],center),polar(v[-r:]))

def original(k):
 Y=originals(k)
 center=(k==8)
 for G,x in history:
  knots,m=G["knots"],G["angular"]
  a=operators(knots,m,True)[0].shape[1]
  b=operators(knots,m,False)[0].shape[1]
  assert len(x)==a+8*b
  v=x[:a] if center else x[a+b*k:a+b*(k+1)]
  Y=sumiv(Y,field(G,v,center))
 z=ancient[:2] if center else ancient[2+3*k:5+3*k]
 return sumiv(Y,polar(z))
def flip(S):
 Z=S[:,[1,0,3,2,4,6,5,7],:,::-1].copy()
 Z[0,5:]*=-1.
 return Z

def curve(j):
 w,x,y=reload_midpoints()
 g1,g2=grid1,grid2
 q=quarters()
 trace,ends=restore()
 a,b=order[j:j+2]
 # 17 original fields, then two end increments, a midpoint
 # increment shared at both intermediate quarters and three new nodes.
 data=list(base)
 data.extend([corr(g2,ends['pose'+str(k)],k==18) for k in [a,b]])
 data.append(sumiv(corr(g1,x[j]),corr(g2,y[j])))
 for k in range(3):
  X=corr(g2,trace[j][k])
  if j in coarse_trace:X=sumiv(X,corr(g1,coarse_trace[j][k]))
  if k!=1:X=sumiv(X,corr(g1,q[j][k//2]))
  data.append(X)
 assert len(data)==23
 eye=np.asarray([[one if i==k else zero for i in range(23)] for k in range(23)],dtype=object)
 X=eye[8+ids.index(a)];Z=eye[8+ids.index(b)]
 Y=sum((r*exact(t) for r,t in zip(eye[:17],w[j],strict=True)),eye[19])
 rows=[X+eye[17],(3*X+6*Y-Z)/8+eye[20],Y+eye[21],(3*Z+6*Y-X)/8+eye[22],Z+eye[18]]
 B=controls(rows)
 assert all(sum(r[:17])>A('.999') for r in B)
 return B,np.stack(data,axis=1).reshape((2,23,8,-1))

def split(B):
 left=[];right=[]
 while len(B):
  left.append(B[0])
  right.append(B[-1])
  B=(B[1:]+B[:-1])/2
 return np.stack(left),np.stack(right[::-1])

def check(B,tape,indices,level,stats):
 stats['depth']=max(stats['depth'],level)
 Q=boxes(B)
 bad=[]
 for u in range(0,len(indices),16384):
  ix=indices[u:u+16384]
  X=matmul(Q,tape[:,:,:,ix].reshape(2,23,-1)).reshape(2,5,8,-1)
  V=hull(X,0)
  if eps:
   V[1]+=eps+pad(V[1])
  x,y,U,W,z,a,b,c=[V[:,k] for k in range(8)]
  l=sumiv(mul(b,z),neg(mul(c,W)))
  m=sumiv(mul(c,U),neg(mul(a,z)))
  dot=lower(sumiv(mul(x,l),mul(y,m)))
  w=sumiv(mul(x,b),neg(mul(y,a)))
  r=sumiv(mul(x,W),neg(mul(y,U)))
  d=np.maximum(dot,lower(sumiv(mul(w,z),neg(mul(r,c)))))
  h=lower(z)
  n0=sumiv(mul(a,W),neg(mul(b,U)))
  def abslo(A):return np.maximum(0.,np.abs(A[0])-A[1]-pad(A[0])-pad(A[1]))
  def abshi(A):return np.abs(A[0])+A[1]+pad(A[0])+pad(A[1])
  # H = l^2 + m^2. Keep 1e-13 in positive denominators.
  H=abshi(l)**2+abshi(m)**2+1.e-13
  L2=abslo(n0)**2
  r2=abslo(x)**2+abslo(y)**2
  T1=sumiv(mul(x,m),neg(mul(y,l)))
  T2=sumiv(mul(c,sumiv(mul(x,U),mul(y,W))),neg(mul(z,sumiv(mul(x,a),mul(y,b)))))
  T=np.minimum(abshi(T1),abshi(T2))
  q=np.maximum(0.,d)**2
  rho=np.maximum(0.,1.-np.asarray(fine)[1+ix//NA]-1.e-9)
  bound=(rho**2+L2/H)*np.maximum(q/H,r2*q/(q+T**2+1.e-13))
  assert np.all(np.isfinite(bound+d+h))
  yes=(d>1.e-9)&(h>1.e-9)&(bound>.2987**2)
  if np.any(yes):
   stats['reach_gate']=min(stats['reach_gate'],float(np.sqrt(np.min(bound[yes]))))
   stats['support']=min(stats['support'],float(np.min(d[yes])))
   stats['height']=min(stats['height'],float(np.min(h[yes])))
   stats['accepted']+=int(yes.sum())
  if level==5 and not np.all(yes):
   stats['types']+=np.bincount((d[~yes]<=1.e-9).astype(int),minlength=2)
  if not np.all(yes):
   bad.extend(ix[~yes])
   worst=np.argmin(bound)
   value=float(np.sqrt(bound[worst]))
   if level==5 and value<stats['fail']:
    stats['fail']=value;stats['where']=list(map(int,divmod(ix[worst],NA)))
    stats['box']=V[:,:,worst].tolist()
 if not bad:return
 if level==5:
  stats['unresolved']+=len(bad)
  return
 for A0 in split(B):check(A0,tape,np.asarray(bad),level+1,stats)

def main():
 global cfg,nr,mesh,fine,L,C,K,n,scale,vecs,history,ancient,pre,null
 global base,order,ids,grid1,grid2,eps
 cfg=json.loads(Path(sys.argv[1]).read_text())
 src=load_source(cfg)
 raw,history,ancient,fine=src
 assert len(fine)==199
 fine=sorted(set(fine)|{j/320 for j in range(100,320)})
 nr=len(fine)-1
 grid1=design(cfg,src,4,52)
 grid2=design(cfg,src,3,80)
 scale=exact(raw['x'][0]).exp()
 cfg["odd_terms"]=0
 vecs,g.waist_k,K,n=bycontrol(cfg,raw)
 cfg["L"]=L=A(str(cfg["length"]));cfg["k0"]=one
 cfg["C"]=C=A(str(cfg["perimeter_scale"]))
 cfg["fine"]=fine;cfg["mesh"]=mesh=[A(str(x)) for x in fine]
 cfg["top"]=max(2*cfg["modes"]+1,4*cfg["seam_order"],2*n)
 assert A('2.4')>L>2 and C>1
 pre={};null=np.zeros((2,8,nr,NA))
 ids=cfg['ids'][1:]+[18];order=[18,16,14,11,9,6,4,2,0]
 assert len(ids)==9 and len(ancient)==26 and len(vecs)==len(ids)
 profiles()
 clock("START",n=nr,m=NA)
 X=[]
 for k in range(9):
  Y=original(k)
  clock("POSE",k=k,radius=Y[1].max(),coordinate=[float(v.max()) for v in Y[1]])
  X.append(Y)
 base=[flip(q) for q in X[:8]]+X
 errs=0
 for j in range(8):
  B,tape=curve(j)
  for val in [.003,.001,0.]:
   eps=val
   stats=dict(reach_gate=100.,types=np.zeros(2),depth=0,support=100.,height=100.,accepted=0,unresolved=0,fail=1.)
   check(B,tape,np.arange(nr*NA),0,stats)
   clock("REPORT",j=j,eps=eps,**stats)
   if not stats['unresolved']:break
  errs+=stats['unresolved']
  del tape
 clock("END",bad=errs)
 assert not errs
if __name__=='__main__':main()
