"""Interval evaluation of the material contact found after
elimination of every scalar normal change at that material point.
Projection and cancellation are exact algebraic definitions.
"""
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 sys,Path,hashlib,json,np,A,one,zero,c,q,report,panel,curves,initialize,g)
from r940_a_positive_matching_of_true_directional_prices_on_the_72_control_motion import evaluate,comb

def dot(x,y):return sum(a*b for a,b in zip(x,y))
def cross(x,y):return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)]
def times(a,x):return [a*t for t in x]
def add(x,y):return [a+b for a,b in zip(x,y)]
def sub(x,y):return [a-b for a,b in zip(x,y)]
def sym(a,b,d):return [(a+d)/2,(a-d)/2,b]
def norm(V):return abs(V[0])+(V[1]**2+V[2]**2).sqrt()
def normstar(V):
 return max(abs(V[0]).upper(),(V[1]**2+V[2]**2).sqrt().upper())

def point(j,k,x,u,indices):
 def read(Y,side):
  p=g.polynomials(Y,k)
  assert len(p)==90
  parts=[[evaluate(p[h+i:h+i+6],-x if side else x,u) for i in (0,6,12)] for h in range(0,90,18)]
  if side:
   parts=[[y[1],y[0],y[2]] for y in parts]
   for l in (1,3):parts[l]=times(-one,parts[l])
  return parts
 data=[curves(panel(s),k,s) for s in (j,239-j)]
 Z=read(data[0][0],0)
 a=dot(Z[0],Z[0]);b=dot(Z[0],Z[1]);d=dot(Z[1],Z[1])
 det=a*d-b*b
 c1=one/a.sqrt();c2=-b/(a*det).sqrt();c3=(a/det).sqrt()
 result=[]
 for m in indices:
  side,i=divmod(int(m),143)
  _,aff,cub,_=data[side]
  l,z=divmod(i,2)
  if i==142:Y=read(cub[-1][-1],side)
  else:
   group=aff[l:l+2] if l<43 else cub[l-43]
   t=A(z)/2;n=len(group)-1
   W=[comb(n,h)*t**h*(one-t)**(n-h) for h in range(n+1)]
   F=[read(y,side) for y in group]
   Y=[[sum(w*f[l][r] for w,f in zip(W,F)) for r in range(3)] for l in range(5)]
  U=times(c1,Y[0]);V=add(times(c2,Y[0]),times(c3,Y[1]))
  N=cross(V,U);N=times(one/dot(N,N).sqrt(),N)
  a=dot(U,U);b=dot(U,V);d=dot(V,V)
  P,Q,R=[dot(N,v) for v in Y[2:]]
  h=P*c1*c1;l=c1*(P*c2+Q*c3);n=P*c2*c2+2*c2*c3*Q+R*c3*c3
  den=a*d-b*b
  H=(h*d+n*a-2*b*l)/den
  K=(h*n-l*l)/den
  G=sym(a,b,d);B=sym(h,l,n)
  C=sub(times(H,B),times(K,G))
  result.append((G,B,C))
 return result

def price(fields,Z):
 W=zero;M=zero;P=zero;Q=zero
 c0=c1=c2=zero
 for T,(G,B,C) in zip(Z,fields):
  W+=dot(G,T)
  M+=normstar(T)
  P+=max(zero,-dot(C,T).lower())
  Q+=max(zero,((T[1]**2+T[2]**2).sqrt()-T[0]).upper()/2)
  c0=max(c0,norm(G).upper())
  c1=max(c1,norm(B).upper())
  c2=max(c2,norm(C).upper())
 assert W>zero
 z=W/M
 report('STRESS',work=str(W),mass=str(M),ppm=str(z*1.e6),c0=str(c0),c1=str(c1),c2=str(c2),
        normal_square=str(P/M),gradient_square=str(Q/M))
 # Bounds for true normal graphs, with their full quadratic terms.
 for aa in ('.0002174','.001','.0054'):
  a=A(aa)
  for dd in ('.00036','.004','.008'):
   d=A(dd)
   alpha=c0+2*a*c1+a*a*c2+d*d
   lower=z-(a*a*P+d*d*Q)/M
   if lower>zero:
    report('GRAPH',a=aa,d=dd,ppm=str(1000000*lower/(alpha+lower)))
 # At least one non-normal strain derivative on a 1 ppm fit.
 eps=one/1000000
 for bound in ('.001','.003','.0054','.008'):
  h=A(bound)
  r=(z-h*h-eps*(c0.sqrt()+h)**2/(one-eps))/(2*c0.sqrt())
  report('TANGENT',d=bound,ppm=str(1000000*r))

def main():
 initialize(sys.argv[4])
 file=Path('normal-stress.npz')
 assert hashlib.sha256(file.read_bytes()).hexdigest()=='c94f19310ed79a4d9749b98c0cb08fbeaab29c61315c17d8b26e900ea3852ee8'
 d=np.load(file,allow_pickle=False)
 i,m=map(int,d['idx'])
 k,b=divmod(i,4);j,a=divmod(m,2)
 x=A(a-1);u=A(b)/4
 T=d['stress']
 active=np.flatnonzero(np.max(abs(T),axis=1)>1.e-10)
 assert 2<=len(active)<=4
 report('LABEL',j=j,k=k,x=float(x),u=float(u),times=[(i/2 if i<143 else 142-(i-143)/2) for i in active])
 fields=point(j,k,x,u,active)
 F=[[c.exact(t) for t in T[i]] for i in active]
 B=[y[1] for y in fields]
 def proj(v,w):
  assert dot(v,v)>zero
  return sub(w,times(dot(v,w)/dot(v,v),v))
 # Orthogonal projection to the complement of the exact second
 # form at each time, followed by enforcement of zero total stress.
 linear=[[sum((one if i==j else zero)-b[i]*b[j]/dot(b,b) for b in B) for j in range(3)] for i in range(3)]
 rhs=[sum(proj(b,w)[i] for b,w in zip(B,F)) for i in range(3)]
 sol=c.Matrix(linear).inv()*c.Matrix([[r] for r in rhs])
 D=[sol[i,0] for i in range(3)]
 Z=[proj(b,sub(w,D)) for b,w in zip(B,F)]
 price(fields,Z)

if __name__=='__main__':main()