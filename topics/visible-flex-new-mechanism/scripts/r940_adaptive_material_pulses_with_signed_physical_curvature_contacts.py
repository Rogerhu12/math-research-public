"""Use both current signed curvature contacts and current Gram
contacts to fit the next sparse Cartesian positions. Only sampled
proposals, using the same units and files as the interval kernel.
"""
from r940_full_motion_compact_physical_columns_with_free_initial_vertex import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,prepare,update,sweep,bubble,linprog,defaultdict,candidates)
from r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole import (
 dot,cross,pencil)

def guard(F,N,R,time,cut):
 _,A,B,P,Q,D=F
 a=dot(A,A);b=dot(A,B);c=dot(B,B)
 det=a*c-b*b
 n=cross(B,A)/np.sqrt(det)
 j,k,l,top,bottom=pencil((a,b,c),[-R*dot(n,V) for V in (P,Q,D)])
 for sign,principal in ((1.,top),(-1.,bottom)):
  hit=np.flatnonzero(sign*principal.ravel()>cut)
  if not len(hit):continue
  az=len(N.phi)-1
  i,h=np.unravel_index(hit,a.shape)
  cells=(i//4)*241+h*240//az
  order=np.argsort(-sign*principal.ravel()[hit])
  select=order[np.unique(cells[order],return_index=True)[1]]
  u=i[select];v=h[select]
  p=(u,v)
  theta=.5*np.arctan2(np.sqrt(2.)*k[p],(j-l)[p])
  if sign<0:theta+=.5*np.pi
  aa=a[p];bb=b[p];cc=c[p];dd=det[p]
  y=np.sin(theta)*np.sqrt(aa/dd)
  x=(np.cos(theta)-np.sin(theta)*bb/np.sqrt(dd))/np.sqrt(aa)
  z=x*x*P[:,u,v]+2*x*y*Q[:,u,v]+y*y*D[:,u,v]
  normal=n[:,u,v];e=A[:,u,v];f=B[:,u,v]
  s=dot(e,z);t=dot(f,z)
  d1=(cc*s-bb*t)/dd;d2=(aa*t-bb*s)/dd
  tang=x*e+y*f;cur=principal[p]
  r=N.L;g=N.C*(1.-N.v[u])
  # Expand the exact first variation of R times signed principal
  # curvature. Derivatives of the unit normal contribute d1,d2.
  J=[(R*d1*normal-2.*x*cur*tang)/r,(R*d2*normal-2.*y*cur*tang)/g,
     -R*(x/r)**2*normal,-2.*R*x*y/(r*g)*normal,-R*(y/g)**2*normal]
  # 1000 units per unit change of normalized curvature, columns in nm.
  mat=np.stack(J,axis=1).reshape(15,-1)*sign*1.e-6
  yield np.stack([np.maximum(0.,1.-sign*cur)*650.,np.full(len(u),time),N.v[u],N.phi[v],*mat])

def focal(setup,plan,cut):
 records=[]
 for lo in range(0,len(setup.sites)-1,20):
  D=Domain(setup,setup.sites[lo:lo+21],480,4)
  masks=prepare(setup,D,plan)
  for name,k,t,F,X,Y in D.visit(1):
   if name!='affine' or t:break
   startF=update(X,masks,k);end=update(Y,masks,k+1)
   for q in (0.,.5):
    records.extend(guard((1.-q)*startF+q*end,D.N,setup.cfg['R'],k+q,cut))
  del D
 S=np.concatenate(records,axis=1) if records else np.zeros((19,0))
 report('FOCAL',count=S.shape[1],elapsed=time.monotonic()-start)
 return S[:,np.argsort(S[3])]

def prune(S,limit):
 if S.shape[1]<=limit:return S
 # Preserve peak representatives of distinct space-time cells.
 group=(S[1]*102.+S[2])*240.+S[3]
 idx=np.unique(group,return_index=True)[1]
 mask=np.ones(len(group),dtype=bool);mask[idx]=False
 take=np.r_[np.sort(idx),np.flatnonzero(mask)][:limit]
 return S[:,np.sort(take)]

def ix(phi,v,col,a,b):
 l,r=np.searchsorted(phi,col[[0,-1]])
 t=np.flatnonzero((a<=v[l:r])&(v[l:r]<=b))
 return t+l

def columns(setup,S,C,coords):
 keys=[];cost=[];rows=[];cols=[];values=[]
 v=S[5];phi=S[6];n=S.shape[1];m=C.shape[1]
 for (kind,nodes,col,mode),blocks in sorted(coords.items()):
  radii=[setup.sites[i] for i in nodes]
  a=radii[0] if kind=='bump' else 0.
  angles=np.asarray(col)*(.5*np.pi/240)
  idx=ix(phi,v,angles,a,radii[-1])
  if not len(idx):continue
  val=bubble(kind,radii,v[idx],1)*S[7,idx]*bubble('bump',angles,phi[idx],0)
  val+=bubble(kind,radii,v[idx],0)*S[8,idx]*bubble('bump',angles,phi[idx],1)
  ii=ix(C[3],C[2],angles,a,radii[-1])
  if len(ii):
   R=[bubble(kind,radii,C[2,ii],j) for j in range(3)]
   P=[bubble('bump',angles,C[3,ii],j) for j in range(3)]
   cols0=np.stack([R[1]*P[0],R[0]*P[1],R[2]*P[0],R[1]*P[1],R[0]*P[2]])
   curvature=np.sum(C[4:,ii].reshape(3,5,-1)*cols0,axis=1)
  axes=[2] if mode==2 else [0,1] if mode==0 else [0,1,2]
  for clock in sorted(blocks):
   l,w,d,e=clock
   def scale(x):return np.maximum(0.,np.minimum(np.minimum(1.,(x-l)/(w-l)),(e-x)/(e-d)))
   f=scale(S[4,idx])
   if len(ii):g=scale(C[1,ii])
   for axis in axes:
    h=val*S[9+axis,idx]*f
    choose=np.abs(h)>1.e-10
    if not np.any(choose):continue
    z=h[choose]
    rows.append(idx[choose]);cols.append(np.full(len(z),len(keys)));values.append(z)
    if len(ii):
     q=curvature[axis]*g
     select=np.flatnonzero(np.abs(q)>1.e-10)
     if len(select):
      rows.append(n+ii[select]);cols.append(np.full(len(select),len(keys)));values.append(q[select])
    k=.02/(radii[-1]-a)
    cost.append((1.+.10*k*k)*(1.+.4/(col[1]-col[0]))*(1.+.8/(e-l)))
    keys.append((clock,kind,nodes,col,axis))
 if not keys:return
 M=sp.coo_matrix((np.concatenate(values),(np.concatenate(rows),np.concatenate(cols))),
                 shape=(n+m,len(keys))).tocsr()
 return keys,np.asarray(cost),M
def propose(setup,S,C,level):
 S=prune(S,95000)
 coords=candidates(S,level)
 if not coords:return []
 S=S[:,np.argsort(S[6])]
 obj=columns(setup,S,C,coords)
 if obj is None:return []
 keys,cost,M=obj
 m,n=M.shape;r=S.shape[1]
 d=np.r_[level-S[0],C[0]]
 # Keep curvature rows hard, with the zero displacement feasible.
 # Only the signed strain rows receive penalized slacks.
 nz=M.getnnz(axis=1)>0
 lost=(~nz[:r])&(S[0]>level)
 report('ACTIVE',rows=r,curvature=int(nz[r:].sum()),cols=n,nnz=M.nnz,
        isolated=int(lost.sum()),memory=memory(),elapsed=time.monotonic()-start)
 if lost.any():
  i=np.argmax(S[0]*lost)
  report('ISOLATED',peak=float(S[0,i]),cell=S[1:4,i].tolist(),time=float(S[4,i]))
 idx=np.flatnonzero(nz)
 count=int(nz[:r].sum())
 P=M[idx];I=sp.eye(len(idx),count,format='csr')
 obj=np.r_[cost,cost,np.full(count,1.e5)]
 B=sp.hstack([P,-P,-I],format='csr')
 fit=linprog(obj,A_ub=B,b_ub=d[idx],bounds=[(0.,115.)]*(2*n)+[(0.,None)]*count,
            method='highs',options={'primal_feasibility_tolerance':1.e-8,'time_limit':720.})
 if not fit.success:
  report('REJECT',reason=fit.message,elapsed=time.monotonic()-start)
  return []
 x=np.round(fit.x[:n]-fit.x[n:2*n],4)
 change=M@x;top=change[:r]+S[0]
 result=defaultdict(list)
 for z,(t,kind,nodes,col,axis) in zip(x,keys):
  if z:result[t].append([kind,nodes,col,axis,float(z)])
 report('LP',peak=float(top.max()),original=float(S[0].max()),l1=float(abs(x).sum()),
        terms=int(np.count_nonzero(x)),peak_cell=S[1:4,np.argmax(top)].tolist(),
        guard=float(np.max(change[r:]-d[r:],initial=0.)),elapsed=time.monotonic()-start)
 return [dict(time=t,terms=terms) for t,terms in sorted(result.items())]

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[];history=[]
 for path in sys.argv[3:]:
  plan.extend(json.loads(Path(path).read_text()))
 passes=[(1200,11,32,91.45),(1440,13,32,91.4),(1680,15,40,0.)]
 for it,(az,off,n,level) in enumerate(passes,4):
  S,peak,focus,deviation=sweep(setup,plan+history,az,off,n,90.25,43)
  assert np.isfinite(S).all()
  report('STEP',it=it,peak=peak,focus=focus,deviation=deviation,count=S.shape[1],
         above92=int((S[0]>92.).sum()),sha=hashlib.sha256(S.astype('<f8').tobytes()).hexdigest(),
         elapsed=time.monotonic()-start)
  seen=set()
  for row in S.T:
   cell=tuple(row[1:4].astype(int).tolist())
   if cell in seen:continue
   seen.add(cell)
   if len(seen)>8:break
   report('CELL',it=it,cell=cell,peak=float(row[0]),time=float(row[4]),v=float(row[5]),angle=float(row[6]))
  if not level:break
  C=focal(setup,plan+history,.990)
  z=propose(setup,S,C,level)
  history+=z
  data=json.dumps(history,sort_keys=True).encode()
  path='curvature-%d.json'%it
  Path(path).write_bytes(data)
  report('SAVED',file=path,sha256=hashlib.sha256(data).hexdigest())
  if not z:break
if __name__=='__main__':main()
