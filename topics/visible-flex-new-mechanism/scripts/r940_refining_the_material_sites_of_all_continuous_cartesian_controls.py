"""A continuous physical correction on all 142 original segments.
All time and material tests are sampled. The true middle is frozen.
"""
from r940_adaptive_dual_of_the_fine_physical_gram_peaks_in_the_142_piece_movie import (
    np,sys,time,start,json,hashlib,Path,report,Files,Domain,dot,
    Cart,describe,prices,memory,factor,cuts,find)

def visit(D,n):
 for group,k,a,Y,_,_ in D.visit(n):
  if group=='affine' and a==1.:continue
  yield n*(k+43*(group=='cubic'))+int(round(n*a)),Y

def fit(G,Z,D,V,F,P,end,rho):
 orig=describe(V,P);info=orig
 out=np.zeros(G.n)
 if info['ppm']<rho:return out,None
 H=G.normal(0 if end else 1,F)[0]
 work=factor(H+6.e-5*G.reg)
 counts=[]
 for j in range(5):
  y=info['ppm']
  goal=max(rho-.65,.947*y)
  # Vast active plateaux would make the dual unduly stiff.
  # Tighten the current step only to the next group of constraints.
  from r940_exact_quadratic_updates_for_the_fixed_middle_of_the_actual_motion import err,whiten,normop
  m=normop(err(*whiten(P,Z.mult))).ravel()
  goal=max(goal,float(np.partition(m,-9000)[-9000])*1.e6)
  goal=min(goal,y-1.e-7)
  W,c=cuts(Z,P,goal*1.e-6)
  counts.append(len(c))
  x,n,e=find(work,W,c,.001,100)
  d=Z.apply(x)
  best=info;cost=prices(info,end)-.155*info['rms'];step=0.
  for h in [1.,.75,.5,.375,.25,.125,.0625,.03125]:
   m=describe(V,P+h*d)
   q=prices(m,end)-.155*m['rms']
   if q<cost:cost=q;step=h;best=m
   if m['ppm']<rho-.04 and m['focal']<.998:break
  if not step:break
  out+=step*x;info=best
  if info['ppm']<rho:break
  F+=step*G.apply(x);P+=step*d
 return out,(orig['ppm'],info['ppm'],info['focal'],max(counts))

def refine(x):
 z=np.empty((2*len(x)-1,x.shape[1]))
 z[::2]=x;z[1::2]=.5*(x[:-1]+x[1:])
 return z

def train(setup,grid,level,rho):
 D=Domain(setup,setup.sites,128,2);V=Domain(setup,setup.sites,720,7)
 G=Cart(D,grid,True);Z=Cart(V,grid,False)
 x=np.zeros((72,G.n))
 for k in range(level+1):
  n=2**k
  if k:x=refine(x)
  rows=[]
  for (i,F),(j,P) in zip(visit(D,n),visit(V,n),strict=True):
   assert i==j
   if i==71*n or (k and i%2==0):continue
   F=F+G.apply(x[i]);P=P+Z.apply(x[i])
   z,item=fit(G,Z,D,V,F,P,i==0,rho)
   if item is not None:
    x[i]+=z
    rows.append([i/n,*item])
    if len(rows)%12==1:report('STEP',level=k,count=len(rows),at=i/n,before=item[0],
                after=item[1],elapsed=time.monotonic()-start,memory=memory())
  if rows:
   a=np.array(rows)
   report('LEVEL',level=k,count=len(rows),maximum=a.max(axis=0)[1:].tolist(),
          worst=a[np.argmax(a[:,2]),0],elapsed=time.monotonic()-start)
  assert not np.any(x[-1])
 return x

def validate(setup,grid,x,n):
 q=960;r=9;z={}
 for k in range(0,len(setup.sites)-1,20):
  V=Domain(setup,setup.sites[k:k+21],q,r)
  Z=Cart(V,grid,False)
  for i,Y in visit(V,n):
   group='affine' if i<=43*n else 'cubic'
   H=Z.apply(x[i]);m=describe(V,Y+H);b=describe(V,Y)
   row=[i/n,b['ppm'],m['ppm'],m['focal'],np.sqrt(dot(H[0],H[0])).max(),
        -m['height'],-m['cylinder'],m['gap'] if i==k==0 else 0.,m['radius'] if i==0 else 0.]
   z.setdefault(group,[]).append(row)
  del V,Z
  report('CHECK',first=k,memory=memory(),elapsed=time.monotonic()-start)
 digest=hashlib.sha256()
 for group,rows in z.items():
  a=np.asarray(rows,dtype='<f8');digest.update(a.tobytes())
  report('MAX',group=group,values=a.max(axis=0)[1:].tolist(),
         at=a[a.argmax(axis=0)[1:],0].tolist())
 report('DONE',elapsed=time.monotonic()-start,sha256=digest.hexdigest())

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 nx,ny,level,rho,extra=map(int,sys.argv[3:])
 setup=Files(cfg,af);grid=dict(knots=setup.history[nx][0]['knots'],angular=ny)
 x=train(setup,grid,level,rho)
 np.savez('pulse.npz',x=x)
 report('FITTED',file_sha=hashlib.sha256(Path('pulse.npz').read_bytes()).hexdigest(),elapsed=time.monotonic()-start,sha256=hashlib.sha256(np.asarray(x,dtype='<f8').tobytes()).hexdigest())
 for _ in range(extra):x=refine(x)
 validate(setup,grid,x,2**(level+extra))
if __name__=='__main__':main()
