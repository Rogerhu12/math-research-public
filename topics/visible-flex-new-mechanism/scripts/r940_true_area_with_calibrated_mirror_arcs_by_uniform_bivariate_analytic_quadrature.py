"""Interval physical areas after the exact three-arc calibration.
Use analytic power bounds on the two spatial variables to enclose
positive tensor Gauss quadrature of a polynomial cross-product norm.
"""
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 sys,A,one,zero,Counter,np,c,q,report,panel,curves,initialize,mp,time,start)
from r940_calibrate_all_three_true_mirror_lengths_by_a_continuous_family_of_physical_diagonal_maps import integral,Poly,comb
from r940_position_jets_of_the_joint_72_real_controls_with_the_full_cubic_history import jets

times=(0,3,9,37.5,71)
def dot(a,b):return sum((x*y for x,y in zip(a,b)),zero)
def cross(a,b):return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]

def selected(data):
 _,aff,cub,_=data
 for t in times:
  if t<43:
   i=int(t);z=c.exact(t-i)
   yield [[A0*(one-z)+B0*z for A0,B0 in zip(X,Y)] for X,Y in zip(aff[i],aff[i+1])]
  elif t==71:yield cub[-1][-1]
  else:
   m=int(t);z=c.exact(t-m)
   group=cub[m-43]
   W=[comb(3,i)*z**i*(1-z)**(3-i) for i in range(4)]
   yield [[sum((F[h][i]*w for w,F in zip(W,group)),Poly([zero])) for i in range(6)] for h in range(3)]


def initial(task):
 edge,begin,end=task
 result=[[[zero for _ in times] for i in (0,1)]][0]
 def cell(j,k,raw):
  if edge<2:
   a=Poly([one/2,one/2]);b=Poly([one/2,-one/2])
   C=[(a**h)*(b**(4-h))*(5*comb(4,h)) for h in range(5)]
   sign=one if edge else -one
   def read(X):
    def velocity(row):
     y=[p(sign) for p in row]
     return sum((r*(z-u) for r,u,z in zip(C,y,y[1:])),Poly([zero]))
    return [velocity(X[i]) for i in (edge,2)]
  else:
   def read(X):return [X[i][0].derivative()*2 for i in (0,1)]
  for i,X in enumerate(selected(curves(raw,k,j))):
   u,v=read(X);price=integral(u*u+v*v)
   result[0][i]+=price(u*u);result[1][i]+=price(v*v)
 if edge<2:
  j=239*edge;raw=panel(j)
  for k in range(begin,end):cell(j,k,raw)
 else:
  for j in range(begin,end):cell(j,0,panel(j))
 return edge,[[str(x) for x in row] for row in result]

def calibration(pool):
 P=[[[zero for _ in times] for _ in range(2)] for _ in range(3)]
 tasks=[(j,0,102) for j in range(2)]+[(2,k,k+15) for k in range(0,240,15)]
 for edge,table in pool.imap(initial,tasks):
  for i,row in enumerate(table):
   for j,z in enumerate(row):P[edge][i][j]+=A(z)
 targets=[A('2.286706'),A('2.286706'),P[2][0][0]+P[2][1][0]]
 out=[]
 for k,t in enumerate(times):
  lengths=[y[0][k]+y[1][k] for y in P]
  a,b,d=[y[0][k]/L for y,L in zip(P,lengths)]
  u,v,w=[(h/L).log() for h,L in zip(targets,lengths)]
  z=(d*u/a+(one-d)*v/b-w)/(d*(one-a)/a+(one-d)*(one-b)/b)
  x=(u-(one-a)*z)/a;y=(v-(one-b)*z)/b
  row=[c.exact(float(w)) for w in (x,y,z)]
  assert all(abs(q-r)<A('1e-12') for q,r in zip(row,[x,y,z]))
  # The prior full interval contraction gives residual from the
  # true log scales <=10*(.0000332)^2. Use 1.11e-8 here.
  out.append([q.exp() for q in row])
  report('SCALE',time=t,l0=str(row[0]),l1=str(row[1]),l2=str(row[2]))
 return out

def legendre(n):
 seeds=np.polynomial.legendre.leggauss(n)[0]
 X=Poly([zero,one]);p=Poly([one]);q=X
 for k in range(1,n):
  p,q=q,(q*X*(2*k+1)-p*k)*(one/(k+1))
 nodes=[]
 for y in seeds:
  a=c.exact(y);r=A('1e-14')
  assert q(a-r)*q(a+r)<zero
  z=a+c.unit*r
  for k in range(3):
   z=a-q(a)/q.derivative()(z)
   a=z.mid()
  weight=one/((one-z*z)*(q.derivative()(z)**2))
  assert weight>zero and z>-one and z<one
  if nodes:assert nodes[-1][0]<z
  nodes.append((z,weight))
 return nodes


def powers(n):
 a=Poly([one/2,one/2]);b=Poly([one/2,-one/2])
 t=[(a**i)*(b**(n-i))*comb(n,i) for i in range(n+1)]
 return [[p[k] for p in t] for k in range(n+1)]

def form(row):
 return [sum((p*y for p,y in zip(row,w)),Poly([zero])) for w in change[len(row)-1]]

def split(row,radial,sign):
 f=Poly([sign/2,one/2])
 if not radial:
  out=[]
  for p in row:
   y=Poly([zero])
   for i in range(len(p)-1,-1,-1):y=y*f+Poly([p[i]])
   out.append(y)
  return out
 out=[Poly([zero]) for p in row]
 for i,p in enumerate(row):
  for j in range(i+1):out[j]=out[j]+p*(A(comb(i,j))*sign**(i-j)/(2**i))
 return out

def area(M,a,b,depth=0):
 # M consists of six polynomials in the centered radial variable,
 # with angular polynomial coefficients. The radial weight is a+bs.
 h=[r[0][0] if len(r[0]) else zero for r in M]
 wu=dot(h[:3],h[:3]).sqrt();wv=dot(h[3:],h[3:]).sqrt()
 W=cross(h[:3],h[3:]);w=dot(W,W).sqrt()
 assert w>zero
 p4=[];p2=[];radius=[]
 for row in M:
  R=zero;D=zero;E=zero
  for j,p in enumerate(row):
   for k in range(len(p)):
    v=p[k]
    E+=abs(v-v.mid()).upper()
    if j+k:
     R+=abs(v).upper()*4**(j+k)
     D+=abs(v).upper()*2**(j+k)
  p4.append(R);p2.append(D);radius.append(E)
 def size(P):
  u=dot(P[:3],P[:3]).sqrt()
  v=dot(P[3:],P[3:]).sqrt()
  return u*wv+v*wu+u*v
 if size(p4)<A('.4')*w:n=9;r=4
 elif size(p2)<A('.4')*w:n=17;r=2
 else:
  assert depth<12
  radial=depth%3!=2
  def half(sign):
   Z=[split(row,radial,sign) for row in M]
   return area(Z,a+b*sign/2 if radial else a,b/2 if radial else b,depth+1)
  return (half(-one)+half(one))/2
 # Compare the actual family with one fixed coefficient polynomial.
 # Noncentral variations of U,V on the unit bidisk are bounded by
 # p2, so every coefficient radius is multiplied by a safe norm.
 E=size(radius)+dot(radius[:3],radius[:3]).sqrt()*dot(p2[3:],p2[3:]).sqrt()
 E+=dot(radius[3:],radius[3:]).sqrt()*dot(p2[:3],p2[:3]).sqrt()
 S=zero
 for s,ws in rules[n]:
  terms=[]
  for row in M:
   y=row[-1]
   for p in row[-2::-1]:y=y*s+p
   terms.append(y)
  Q=[terms[(k+1)%3]*terms[3+(k+2)%3]-terms[(k+2)%3]*terms[3+(k+1)%3] for k in range(3)]
  P=Q[0]*Q[0]+Q[1]*Q[1]+Q[2]*Q[2]
  S+=ws*(a+b*s)*sum(wx*P(x).sqrt() for x,wx in rules[n])
 counts[n]+=1;counts['depth']=max(counts['depth'],depth)
 return S+c.unit*(a+abs(b))*(E+2*w/(r**(2*n-1)))

def worker(j):
 global counts
 counts=Counter()
 p=panel(j);result=[zero for t in times]
 mesh=c.cfg['mesh']
 for k in range(102):
  width=mesh[k+1]-mesh[k]
  a,b=(width/2,-width/2) if k==101 else (one,zero)
  for i,X in enumerate(selected(curves(p,k,j))):
   J=jets(X,k)[3:]
   M=[[y*s for y in form(row)] for row,s in zip(J,scale[i]*2)]
   result[i]+=area(M,a,b)*width
 return j,[str(z) for z in result],counts

def main():
 global rules,change,scale
 initialize(sys.argv[4])
 rules={n:legendre(n) for n in (9,17)}
 change={n:powers(n) for n in (3,4,5)}
 with mp.get_context('fork').Pool(4) as pool:scale=calibration(pool)
 total=Counter();value=[zero for t in times]
 factor=8*2*c.cfg['h']*c.cfg['C']*c.cfg['L']*q.scale**2
 seen=set()
 with mp.get_context('fork').Pool(4) as pool:
  for j,data,stats in pool.imap(worker,range(240)):
   for k,r in enumerate(data):value[k]+=A(r)
   for n in (9,17):total[n]+=stats[n]
   total['depth']=max(total['depth'],stats['depth'])
   seen.add(j)
   if len(seen)%20==0:report('BLOCK',count=len(seen),stats=total,elapsed=time.monotonic()-start)
 assert seen==set(range(240))
 delta=A('2.22e-8')
 values=[]
 for t,z in zip(times,value):
  y=factor*z*(c.unit*delta).exp()
  report('AREA',time=t,linear=str(factor*z),true=str(y))
  values.append(y)
 a=max(values,key=float);b=min(values,key=float)
 report('PRICE',ppm=str(1000000*(a-b)/(a+b)),elapsed=time.monotonic()-start)

if __name__=='__main__':main()