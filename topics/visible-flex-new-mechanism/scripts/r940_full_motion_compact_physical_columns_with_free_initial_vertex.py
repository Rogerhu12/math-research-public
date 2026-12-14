"""Update actual Cartesian controls by sparse signed eigenvalue cuts.
Controls of earlier iterations can be supplied as separate immutable
files. This is only a proposal, with a separate full interval check.
"""
from r940_compact_cartesian_pulses_over_the_active_material_cells_of_the_43_affine_links import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,
 memory,err,whiten,create,normop,quad,stats,bubble,weight,linprog)
import scipy.sparse as sp
from collections import Counter,defaultdict

def column(setup,D,kind,nodes,col):
 radii=[setup.sites[i] for i in nodes]
 N=D.N
 low=radii[0] if kind=='bump' else 0.
 upper=radii[-1]
 az=np.asarray(col)*(.5*np.pi/240)
 rows=np.where((low<=N.v)&(N.v<=upper))[0]
 if not len(rows):return
 cols=np.where((az[0]<=N.phi)&(N.phi<=az[-1]))[0]
 if not len(cols):return
 s=slice(int(rows[0]),int(rows[-1])+1)
 t=slice(int(cols[0]),int(cols[-1])+1)
 out=[]
 for l,r in N.pairs:
  u=bubble(kind,radii,N.v[s],l)/N.L**l
  p=bubble('bump',az,N.phi[t],r)
  out.append(1.e-9*u[:,None]*p[None,:]/(N.C*(1.-N.v[s,None]))**r)
 return s,t,np.asarray(out)
def prepare(setup,D,plan):
 masks=defaultdict(list)
 for block in plan:
  for kind,nodes,col,axis,amp in block['terms']:
   record=column(setup,D,kind,nodes,col)
   if record is None:continue
   s,t,values=record
   for i in range(block['time'][0]+1,block['time'][-1]):
    masks[i].append((s,t,axis,values,amp*weight(i,block['time'])))
 return masks
def update(F,masks,i):
 if i not in masks:return F
 Y=F.copy()
 for s,t,a,p,r in masks[i]:Y[:,a,s,t]+=r*p
 return Y

def collect(setup,D,plan,lo,noff,az,n,cut,events,last):
 U=D.base[18];A=create(None,U);M=prepare(setup,D,plan)
 before=len(events)
 worst=-1.;focus=-1.;deviation=0.
 for name,k,t,Y,X,Z in D.visit(1):
  if name!='affine' or t or k>=last:break
  if not k:
   startF=update(X,M,k);u,v=whiten(startF,A)
  end=update(Z,M,k+1)
  if k in M or k+1 in M:
   for a in (0.,.5,1.):
    F=(1.-a)*startF+a*end
    focus=max(focus,float(stats(U,F,setup.cfg['R'])[1]))
   deviation=max(deviation,float(np.max(np.linalg.norm(end[0]-Z[0],axis=0))),float(np.max(np.linalg.norm(startF[0]-X[0],axis=0))))
  p,q=whiten(end,A)
  E=err(u,v);F=err(p,q);Q=quad(p-u,q-v)
  skip=np.maximum.reduce([normop(E),normop(F),normop((E+F-Q)*.5)])*1.e6
  rows,cols=np.where(skip>min(cut,85.))
  if len(rows):
   L=E[:,rows,cols]*1.e6;R=F[:,rows,cols]*1.e6;J=Q[:,rows,cols]*1.e6
   peak=np.full(len(rows),-1.)
   clock=np.zeros(len(rows))
   for s in np.arange(n+1)/n:
    z=normop((1.-s)*L+s*R-s*(1.-s)*J)
    hit=z>peak
    clock[hit]=s;peak[hit]=z[hit]
   worst=max(worst,float(peak.max()))
   idx=peak>cut
   if np.any(idx):
    i=rows[idx];j=cols[idx];s=clock[idx]
    a,b,c=(1.-s)*L[:,idx]+s*R[:,idx]-s*(1.-s)*J[:,idx]
    sign=np.where(a+c>=0.,1.,-1.)
    theta=.5*np.arctan2(np.sqrt(2.)*b,a-c)+np.where(sign<0.,.5*np.pi,0.)
    uu=np.cos(theta);vv=np.sin(theta)
    speed=((1.-s)*u[:,i,j]+s*p[:,i,j])*uu+((1.-s)*v[:,i,j]+s*q[:,i,j])*vv
    r=(A[0][i,j]*uu+A[1][i,j]*vv)/D.N.L
    g=(A[2][i,j]*vv)/(D.N.C*(1.-D.N.v[i]))
    events.append(np.stack([peak[idx],np.full_like(s,k),lo+i//noff,
      np.minimum(j*240//az,239),k+s,D.N.v[i],D.N.phi[j],r,g,*(speed*sign*.002)]))
  u,v=p,q;startF=end
 return worst,focus,deviation,sum(x.shape[1] for x in events[before:])
def sweep(setup,plan,az,noff,n,cut,last):
 peak=focus=-1.;maxdisp=0.;events=[]
 for lo in range(0,len(setup.sites)-1,16):
  D=Domain(setup,setup.sites[lo:lo+17],az,noff)
  p,f,m,count=collect(setup,D,plan,lo,noff,az,n,cut,events,last)
  peak=max(p,peak);focus=max(focus,f);maxdisp=max(maxdisp,m)
  report('SCAN',first=lo,peak=p,focal=f,count=count,memory=memory(),elapsed=time.monotonic()-start)
  del D
 if not events:return np.zeros((12,0)),peak,focus,maxdisp
 S=np.concatenate(events,axis=1)
 return S[:,np.argsort(-S[0])],peak,focus,maxdisp
def candidates(S,level):
 unique=set()
 for row in S.T:
  if row[0]<level:break
  unique.add(tuple(map(int,row[1:4])))
 coords=defaultdict(set)
 for k,l,j in unique:
  radial=[]
  if l<=19:
   radial+= [('flat',(0,19),0),('flat',(6,22),0),('flat',(12,26),0),
             ('odd',(16,),2),('odd',(25,),2)]
  if l>=4:
   for start in range(l-2,l+1):
    for h in (1,2):
     nodes=tuple(range(start,start+4*h+1,h))
     if nodes[0]>0 and nodes[-1]<102:radial.append(('bump',nodes,-1))
  for m in (j,j+1):
   for w in (1,2):
    col=tuple(range(m-2*w,m+2*w+1,w))
    if col[0]<=0 or col[-1]>=240:continue
    for basis in radial:
     kind,nodes,mode=basis
     for t in (k,k+1):
      if t==43:continue
      for r in (1,4):
       clock=((-1 if t==0 else max(0,t-r)),t,t,min(43,t+r))
       coords[(kind,nodes,col,mode)].add(clock)
 return coords

def columns(setup,S,coords):
 values,rows,cols=[],[],[]
 keys=[];cost=[]
 v=S[5];phi=S[6]
 for (kind,nodes,col,mode),blocks in sorted(coords.items()):
  radii=[setup.sites[i] for i in nodes]
  a=radii[0] if kind=='bump' else 0.
  angles=np.asarray(col)*(.5*np.pi/240)
  idx=np.flatnonzero((a<=v)&(v<=radii[-1])&(angles[0]<=phi)&(phi<=angles[-1]))
  if not len(idx):continue
  val=bubble(kind,radii,v[idx],1)*S[7,idx]*bubble('bump',angles,phi[idx],0)
  val+=bubble(kind,radii,v[idx],0)*S[8,idx]*bubble('bump',angles,phi[idx],1)
  axes=[2] if mode==2 else [0,1] if mode==0 else [0,1,2]
  for clock in sorted(blocks):
   l,m,d,e=clock
   x=S[4,idx]
   f=np.minimum(np.minimum(1.,(x-l)/(m-l)),(e-x)/(e-d))
   for axis in axes:
    h=val*S[9+axis,idx]*f
    choose=(np.abs(h)>1.e-10)&(f>0.)
    if not np.any(choose):continue
    b=h[choose]
    rows.append(idx[choose]);cols.append(np.full(len(b),len(keys)));values.append(b)
    k=.02/(radii[-1]-a)
    cost.append((1.+.06*k*k)*(1.+.35/(col[1]-col[0]))*(1.+.9/(e-l)))
    keys.append((clock,kind,nodes,col,axis))
 if not keys:return
 M=sp.coo_matrix((np.concatenate(values),(np.concatenate(rows),np.concatenate(cols))),
                 shape=(S.shape[1],len(keys))).tocsr()
 return keys,np.asarray(cost),M

def propose(setup,S,level):
 coords=candidates(S,level)
 if not coords:return []
 keys,cost,M=columns(setup,S,coords)
 m,n=M.shape
 # Penalize each violation. A row with no available support is reported.
 report('ACTIVE',rows=m,cols=n,nnz=M.nnz,isolated=int(((M.getnnz(axis=1)==0)&(S[0]>level)).sum()))
 c=np.r_[cost,cost,np.full(m,1.e5)]
 B=sp.hstack([M,-M,-sp.eye(m,format='csr')],format='csr')
 r=linprog(c,A_ub=B,b_ub=level-S[0],bounds=[(0.,145.)]*(2*n)+[(0.,None)]*m,
            method='highs',options={'primal_feasibility_tolerance':1.e-8})
 assert r.success
 x=np.round(r.x[:n]-r.x[n:2*n],4)
 top=S[0]+M@x
 result=defaultdict(list)
 for z,(t,kind,nodes,col,axis) in zip(x,keys):
  if z:result[t].append([kind,nodes,col,axis,float(z)])
 report('LP',peak=float(top.max()),original=float(S[0,0]),l1=float(abs(x).sum()),
        terms=int(np.count_nonzero(x)),peak_cell=S[1:4,np.argmax(top)].tolist(),
        elapsed=time.monotonic()-start)
 return [dict(time=t,terms=terms) for t,terms in sorted(result.items())]

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[];history=[];distance=0.
 for path in sys.argv[3:]:
  plan.extend(json.loads(Path(path).read_text()))
 for it,(az,off,n,level,last) in enumerate([(1920,17,12,93.9,5),(1680,15,36,94.2,43),(1920,18,48,0.,43)],2):
  S,peak,focus,deviation=sweep(setup,plan+history,az,off,n,91.5,last)
  assert np.isfinite(S).all()
  report('STEP',it=it,peak=peak,focus=focus,deviation=deviation,count=S.shape[1],last=last,
         above96=int((S[0]>96.).sum()),sha=hashlib.sha256(S.astype('<f8').tobytes()).hexdigest(),
         elapsed=time.monotonic()-start)
  seen=set()
  for row in S.T:
   cell=tuple(row[1:4].astype(int).tolist())
   if cell in seen:continue
   seen.add(cell)
   if len(seen)>10:break
   report('CELL',it=it,cell=cell,peak=float(row[0]),time=float(row[4]),v=float(row[5]),angle=float(row[6]))
  if not level:break
  z=propose(setup,S,level)
  history+=z
  data=json.dumps(history,sort_keys=True).encode()
  path='successive-%d.json'%it
  Path(path).write_bytes(data)
  report('SAVED',file=path,sha256=hashlib.sha256(data).hexdigest())
if __name__=='__main__':main()
