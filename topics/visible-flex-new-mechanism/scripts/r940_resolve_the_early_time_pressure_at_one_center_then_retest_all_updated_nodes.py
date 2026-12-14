"""Physical early-time repair followed by all-node and off-node
checks against one fixed material center. Sampled data only.
"""
import r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates as fixed
from r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates import (
 np,sys,time,start,json,hashlib,Path,report,Files,Domain,sp,
 memory,err,whiten,create,normop,quad,stats,prepare,update,corrected,
 symmetric,dot,factor,lift,cross,contact,focal,limits,basis,freeze,proposal)

def center():
 # Make large Newton moves pay for a substantial part of the
 # predicted decrease. Record the final step in every grid block.
 fixed.cpp=fixed.cpp.replace('.01*(d.a*','.32*(d.a*').replace('it<40','it<140')
 fixed.cpp=fixed.cpp.replace('norm<1.e-8','norm<2.e-8')
 fixed.get_center=fixed.compile_kernel()

def solve(i,F,Z,U,V,G,n):
 H,*_=G.normal(0 if not i else 1,U)
 reg=H+.0015*G.reg+.025*sum(A.T@A for A in G.maps[0])
 rows=[];offset=[]
 def price(Y,B):
  m=normop(err(*whiten(Y,V.mult)))
  peak=float(m.max())
  focus=float(V.N.residual(V.X,Y,False,False,True)['focus'][0])
  dist=float(np.sqrt(dot(B[0],B[0])).max())
  radius=gap=0.
  penalty=max(.06*(focus-.99885),dist-.00085,0.)
  if not i:
   radius=float(np.sqrt(dot(Y[0],Y[0])).max())
   gap=float(Y[0,0,0,0]-Y[0,1,0,-1])
   penalty=max(penalty,1.2*(radius-1.49328),1.2*(.89636-gap))
  return peak+penalty,[1.e6*peak,focus,dist,radius,gap]
 x=winner=np.zeros(G.n)
 best,saved=price(F,Z)
 report('INITIAL',i=i,m=saved)
 # Keep the best accepted point. Add constraints discovered at the
 # full trial even if backtracking preferred a shorter step.
 def absorb(y,D,goal,maxrows):
  L=F+D
  rec=contact(V,L,goal-.45e-6,maxrows,n)
  if rec is not None:
   t,B,_=rec
   rows.append(B);offset.append(t-goal-B@y)
  k=[0.]*5
  for t,B in focal(V,L,V.N.cfg['R'],n,.99735,660,.009,k):
   rows.append(B);offset.append(t+.009*.00055-B@y)
  for t,B in limits(V,Z[0]+D[0],L[0],n,i,k):
   rows.append(B*3.);offset.append(3.*(t-B@y))
 D=V.apply(x)
 for phase in range(10):
  if best<68.4e-6:break
  goal=69.2e-6 if phase<4 else 67.5e-6
  absorb(x,D,goal,13600 if phase<4 else 7400)
  y=proposal(reg,rows,offset,None,.14 if phase<4 else .065,98 if phase<5 else 155)
  T=V.apply(y)
  original=best;choice=0.
  for a in (1.,.5,.25,.125,.0625,.03125,.015625):
   B=D+a*(T-D)
   cost,info=price(F+B,Z+B)
   if a==1.:trial=info
   if cost<best:
    choice=a;best=cost;winner=x+a*(y-x);saved=info
   if best<original and cost>best+.7e-6:break
  if choice<1.:
   absorb(y,T,goal,5400)
  x=winner;D=V.apply(x)
  report('MOVE',i=i,phase=phase,step=choice,m=saved,full=trial[0],rows=sum(map(len,offset)),
         elapsed=time.monotonic()-start,memory=memory())
 return winner,saved

def audit(setup,grid,old,plan,x,all_x,az,n,s):
 maximum=0.;knots=0.;focus=0.;where=[];whereF=[]
 radius=0.;gap=0.;dist=0.;digest=hashlib.sha256()
 for lo in range(0,len(setup.sites)-1,17):
  D=Domain(setup,setup.sites[lo:lo+18],az,n)
  G=basis(D,grid,False);M=freeze(D,old,plan,x,80.)
  for k,t,F,Z in corrected(D,G,plan,all_x,s):
   p=k*s+int(round(t*s))
   if p==0:
    radius=max(radius,float(np.sqrt(dot(F[0],F[0])).max()))
    if not lo:gap=float(F[0,0,0,0]-F[0,1,0,-1])
   e=normop(err(*whiten(F,M)))
   peak=float(e.max()*1.e6)
   if (2*p)%s==0:knots=max(knots,peak)
   if peak>maximum:
    i,j=np.unravel_index(np.argmax(e),e.shape)
    where=[k+t,float(D.N.v[i]),float(D.N.phi[j])]
    maximum=peak
   foc=D.N.residual(G.X,F,False,False,True)['focus']
   if foc[0]>focus:focus=float(foc[0]);whereF=[k+t,*map(float,foc[1:])]
   dist=max(dist,float(np.sqrt(dot(Z[0],Z[0])).max()))
   digest.update(np.asarray([peak,foc[0]],dtype='<f8').tobytes())
  report('AUDIT',block=lo,max=maximum,where=where,knots=knots,focus=focus,whereF=whereF,radius=radius,gap=gap,dist=dist,sha256=digest.hexdigest(),memory=memory(),elapsed=time.monotonic()-start)

def main():
 cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
 setup=Files(cfg,af)
 plan=[]
 for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
 center()
 base=np.load('lifted-pressure.npz',allow_pickle=False)['x']
 assert hashlib.sha256(base.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
 x=np.zeros((143,base.shape[1]));x[::2]=base;x[1::2]=.5*(base[1:]+base[:-1])
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 old=dict(knots=[setup.sites[i] for i in fine],angular=40)
 finer=sorted(set(fine+list(range(0,17))+list(range(69,81))))
 grid=dict(knots=[setup.sites[i] for i in finer],angular=80)
 n=4;D=Domain(setup,setup.sites,480,n)
 V=basis(D,grid,False)
 V.mult=freeze(D,old,plan,x,80.)
 A=Domain(setup,setup.sites,180,2)
 G=basis(A,grid,True)
 out=np.zeros((143,G.n))
 for j in (0,1):
  out[j::2]=np.load('fixed-node-%d.npz'%j,allow_pickle=False)['x']
 for i,((k,t,F,Z),(l,s,U,_)) in enumerate(zip(
        corrected(D,basis(D,old,False),plan,x,2),corrected(A,basis(A,old,False),plan,x,2))):
  assert k==l and t==s
  if i>8:break
  y,m=solve(i,F,Z,U,V,G,n)
  report('EARLY',i=i,m=m)
  out[i]=y
 lifted=lift(base,old,grid)
 out[::2]+=lifted
 out[1::2]+=.5*(lifted[1:]+lifted[:-1])
 path=Path('early-node.npz')
 np.savez(path,x=out)
 report('OUTPUT',sha256=hashlib.sha256(path.read_bytes()).hexdigest(),array=hashlib.sha256(out.astype('<f8').tobytes()).hexdigest(),elapsed=time.monotonic()-start)
 del V,D,A,G
 audit(setup,grid,old,plan,x,out,720,6,6)

if __name__=='__main__':main()