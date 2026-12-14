"""All pose-node strain balls on one free symmetric material tensor.
The midpoint positions move independently. Signed curvature rows are
selected on a finer grid and updated at the next physical linearization.
Numerical proposal with independent all-link validation.
"""
from r940_a_shared_material_metric_schur_complement_with_independent_mid_links_and_knot_controls import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,
 symmetric,Cart,dot,factor,lift,cross,corrected,mirror,benchmark,energy,audit)
from r940_anisotropic_transfer_windows_for_joint_four_direction_refinement_with_endpoint_witnesses import focal,limits
from r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole import project

def extra(setup,grid,plan,x,az,n):
 D=Domain(setup,setup.sites,az,n)
 G=Cart(D,grid,False)
 hits=[0.,0.,0.,0.,0.];blocks=[]
 for i,(_,_,F,Z) in enumerate(corrected(D,G,plan,x,2)):
  rows=[];offset=[]
  for e,B in focal(G,F,setup.cfg['R'],n,.9955,380,.012,hits):
   rows.append(B);offset.append(e+.012*.00035)
  for e,B in limits(G,Z[0],F[0],n,i,hits):
   rows.append(3.*B);offset.append(3.*e)
  blocks.append((sp.vstack(rows,format='csr'),np.concatenate(offset)) if rows else None)
 report('EXTRA',az=az,n=n,hits=hits,rows=sum(len(y[1]) if y else 0 for y in blocks),
        elapsed=time.monotonic()-start,memory=memory())
 return blocks

def train(D,G,plan,grid,x,g,blocks,mu,target,cycles,ratio):
 C=symmetric(grid)
 terms=[];focal_rows=0
 reg=G.reg+.1*sum(P.T@P for P in G.maps[0])
 for i,(_,_,F,Z) in enumerate(corrected(D,G,plan,x,2)):
  H,B,e,W,k,w=G.normal(1 if i else 0,F)
  K=sp.vstack(B,format='csr')
  gap=k-.99815*w
  if blocks[i]:
   T,z=blocks[i];H+=T.T@T
   W=sp.vstack([W,T],format='csr')
   gap=np.r_[gap,z]
  A=H+mu*reg
  if i==142:
   A=C.T@(A@C);W=(W@C).tocsr();K=(K@C).tocsr()
  focal_rows+=len(gap)
  terms.append((K,W,factor(A),gap,e.ravel(),gap.copy()))
 assert len(terms)==143
 a=np.array([z[4] for z in terms])
 b=np.tile(g,(143,1))
 rho=1.54
 step=np.zeros_like(x);p=np.zeros_like(a)
 report('FACTOR',target=target,mu=mu,rows=focal_rows,memory=memory(),elapsed=time.monotonic()-start)
 for it in range(cycles):
  center=mirror(b.mean(axis=0),G.shape)
  guards=[]
  for i,(K,W,solve,gap,e,guard) in enumerate(terms):
   v=solve(K.T@(a[i]-e)+W.T@(guard-gap))
   step[i]=C@v if i==142 else v
   p[i]=e+K@v
   w=gap+W@v
   guard+=rho*(np.minimum(2.*w-guard,0.)-w)
   guards.append(np.max(w,initial=0.))
  dif=(2.*p-a-2.*center+b).reshape(143,3,-1).transpose(1,0,2)
  delta=(dif-project(dif,target*1.e-6)).transpose(1,0,2).reshape(a.shape)/(1.+ratio)
  a+=rho*(p-a-ratio*delta)
  b+=rho*(center-b+delta)
  if it%25==0 or it+1==cycles:
   report('ROUND',step=it+1,linear=energy(p,center,G.shape),focal=max(guards),elapsed=time.monotonic()-start,memory=memory())
 return step,center

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 grid0=dict(knots=[setup.sites[i] for i in ids],angular=20)
 base=np.load('safeguarded-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='2c5d4dddb7fa902c6e9ff529696229a7b73a8557c0e379f69ba441450ca4d5c7'
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 grid=dict(knots=[setup.sites[i] for i in fine],angular=40)
 base=lift(base,grid0,grid)
 x=np.zeros((143,base.shape[1]))
 x[::2]=base;x[1::2]=.5*(base[1:]+base[:-1])
 s=np.array(setup.sites)
 mids=.5*(s[1:]+s[:-1])
 nodes=np.sort(np.r_[s,mids[:12],mids[68:81],np.linspace(s[76],s[77],8,endpoint=False)[[1,2,3,5,6,7]]])
 D=Domain(setup,nodes,120,1)
 G=Cart(D,grid,True)
 e,hits=benchmark(D,G,plan,x)
 g=mirror(e.mean(axis=0),G.shape)
 report('INITIAL',score=energy(e,g,G.shape),hits=hits.tolist(),memory=memory(),elapsed=time.monotonic()-start)
 best=1.e24
 output=Path('spectral-midpoints.npz')
 for it,(goal,mu,cycles) in enumerate([(73.,.001,95),(69.,.0005,115),(65.,.00023,135),(62.,.00013,160)]):
  blocks=extra(setup,grid,plan,x,480,2)
  step,h=train(D,G,plan,grid,x,g,blocks,mu,goal,cycles,.8)
  def merit(pair,h):
   p,a,b=pair
   return p+.12*a+.08*b+150000.*max(0.,h[0]-.9991,h[1]-.001,h[2]-1.49329,.89634-h[3])
  trial=[]
  for alpha in (1.,.75,.5,.25,.125):
   E,hits=benchmark(D,G,plan,x+alpha*step)
   cost=energy(E,g+alpha*(h-g),G.shape)
   trial.append((merit(cost,hits),alpha,cost,hits.tolist()))
  val,alpha,cost,hh=min(trial)
  x+=alpha*step;g+=alpha*(h-g)
  report('TRIAL',it=it,val=val,alpha=alpha,score=cost,hits=hh,candidates=[v[0] for v in trial],
         elapsed=time.monotonic()-start,memory=memory())
  if val<best:
   best=val;np.savez(output,x=x,g=g)
  if it in (0,2):audit(setup,grid,plan,x,360,3,4)
 report('SAVED',best=best,sha256=hashlib.sha256(output.read_bytes()).hexdigest())
 audit(setup,grid,plan,np.load(output)['x'],960,9,6)
if __name__=='__main__':main()
