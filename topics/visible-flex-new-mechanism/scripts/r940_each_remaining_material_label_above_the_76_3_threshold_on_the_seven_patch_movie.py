"""Localize the entire material contact set in the actual paired cell 59 of the forty-span
sphere. On the residual numerical rectangles check for one direction
whose normal curvature stays strictly away from zero on each link.
"""
import r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds as d
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 m,s,g,c,q,sys,Path,A,one,zero,panel,curves,Counter,report,json,hashlib,np,mp,time,start)
Poly=m.Poly
newcode=r"""
  bool refresh(const std::vector<Sym>& h){
    for(double s:{.003,.0005,.0001,.00001,.000001})if(at_cost(h,s))return true;
    return false;
  }
  bool at_cost(const std::vector<Sym>& h,double e){
    // A two dimensional search proposes the comparison tensor.
    // Only the independent interval tests inside verify can accept it.
    struct P { double x,y; };
    P p[132]={{-.0005,-.0005},{.0005,-.0005},{.0005,.0005},{-.0005,.0005}},r[132];
    int n=4;
    const double cost=eps.l*(1.-e);
    for(int pass=0;pass<95;pass++){
      const P v=p[0];double area=0,cx=0,cy=0;
      for(int j=2;j<n;j++){
        double a=p[j-1].x-v.x,b=p[j-1].y-v.y,c=p[j].x-v.x,d=p[j].y-v.y;
        double w=a*d-b*c;area+=w;cx+=w*(a+c);cy+=w*(b+d);
      }
      if(!(area>1.e-46))return false;
      cx=cx/(3.*area)+v.x;cy=cy/(3.*area)+v.y;
      double lo=-1.,hi=-1.,ax=0.,ay=0.,bx=0.,by=0.;
      for(auto t:h){
        double a=cx-t.b/(1.+cost),b=cy-t.c/(1.+cost),f=std::sqrt(a*a+b*b);
        double u=(t.a-cost)/(1.+cost)+f;
        if(u>lo){lo=u;ax=f>0?a/f:0.;ay=f>0?b/f:0.;}
        a=cx-t.b/(1.-cost);b=cy-t.c/(1.-cost);f=std::sqrt(a*a+b*b);
        u=(-t.a-cost)/(1.-cost)+f;
        if(u>hi){hi=u;bx=f>0?a/f:0.;by=f>0?b/f:0.;}
      }
      if(lo+hi<=0.){Y={(lo-hi)*.5,cx,cy};return true;}
      int l=0;
      auto dot=[&](P w){return lo+hi+(ax+bx)*(w.x-cx)+(ay+by)*(w.y-cy);};
      for(int j=0;j<n;j++){
        auto a=p[j],b=p[(j+1)%n];
        double f=dot(a),g=dot(b);
        if(f<=0.)r[l++]=a;
        if((f<=0.)!=(g<=0.)){
          double s=f/(f-g);
          r[l++]={a.x+s*(b.x-a.x),a.y+s*(b.y-a.y)};
        }
      }
      if(l<3)return false;
      assert(l<120);n=l;
      for(int j=0;j<n;j++)p[j]=r[j];
    }
    return false;
  }
  std::vector<Sym> table;
"""
def sharpen():
 original=c.prepare
 def insert():
  a=c.csrc
  a=a.replace('  void move(Sym',newcode+'  void move(Sym')
  a=a.replace('auto x=local(v);','auto x=local(v);table.push_back(x);')
  a=a.replace('for(int trial=0;trial<19;trial++){','table.clear();for(int trial=0;trial<60;trial++){')
  a=a.replace('if(!ok&&who>=0)move(target,', 'if(trial>=5){if(!refresh(table))break;continue;}\n       if(!ok&&who>=0)move(target,')
  a=a.replace('level>=9','level>=12').replace('eps,I(0.),0,8,ct','eps,I(0.),0,11,ct')
  for z in ['table.push_back(x);','table.clear();','if(!refresh(table))','eps,I(0.),0,11,ct']:assert z in a
  c.csrc=a
  original()
 c.prepare=insert
 m.cpp+=g.cpp
 m.prepare()
 g.certify=m.ctypes.CDLL('./guard.so').certify
 g.certify.argtypes=[m.ctypes.c_void_p,m.ctypes.c_int,m.ctypes.c_void_p,m.ctypes.c_void_p]
 g.g0=A('.298749')
 g.radius=c.native_data([g.g0])


def angular(j,r):
    h=Poly([A(2*j+1)/2,one/2])
    def spline(x):
        if x[0]<0:x=-x
        if x[0]<1:return Poly([A(2)/3])-x*x+(x**3)*(one/2)
        if x[0]<2:return (Poly([A(2)])-x)**3*(one/6)
        return Poly([zero])
    return sum((spline(h-Poly([A(i)]))*(one if r==0 else A(i-ctr)/150)
                for i in range(ctr-width,ctr+width+1)),Poly([zero]))

def radial(k,r):
    p=Poly([mesh[k],mesh[k+1]-mesh[k]])
    p=profile(k,r,p)
    return [sum((p[l] if l<len(p) else zero)*A(c.comb(i,l))/c.comb(5,l)
                for l in range(i+1)) for i in range(6)]

def profile(k,r,p):
    if ka<=k<kb:return (p-Poly([center]))*A('2.25') if r==0 else Poly([one])
    if k<ka:
        d=mesh[kl]-mesh[ka]
        y=(p-Poly([mesh[ka]]))*(one/d);v=mesh[ka]-center
    else:
        d=mesh[kr]-mesh[kb]
        y=(p-Poly([mesh[kb]]))*(one/d);v=mesh[kb]-center
    h=Poly([one])-10*y**3+15*y**4-6*y**5
    return (h*v+(y-6*y**3+8*y**4-3*y**5)*d)*A('2.25') if r==0 else h

def field(j,k,side):
    hs=[]
    for r in range(2):
        h=angular(j,r)
        if side:h=Poly([h[n]*(-1)**n for n in range(len(h))])
        hs.append([h*p for p in radial(k,r)])
    return hs

def modified(raw,k,j):
    T,aff,cub,B=curves(raw,k,j)
    if not kl<=k<kr:return T,aff,cub,B
    side=int(j>=120)
    i=239-j if side else j
    if not left<=i<right:return T,aff,cub,B
    h=field(i,k,side)
    for (sgn,t),x in zip(knots,X):
        if sgn!=side:continue
        assert 1<=t<=70
        for axis in range(3):
            a,b=[A(int(p))/10000000000 for p in x[:,axis]]
            if a==0 and b==0:continue
            Y=[v*a+w*b for v,w in zip(*h)]
            B[t][axis]=c.zipadd(B[t][axis],Y)
            if t<=43:aff[t][axis]=c.zipadd(aff[t][axis],Y)
            for link in (t-1,t):
                if link<43:continue
                for v in range(4):
                    z=A(v if link==t-1 else 3-v)/3
                    E=cub[link-43][v]
                    E[axis]=c.zipadd(E[axis],[f*z for f in Y])
    return T,aff,cub,B


def hull(data):
 a=data[0]
 for b in data[1:]:a=a.union(b)
 return a
def vectors(X):
 k=76
 h=(mesh[k+1]-mesh[k])*c.cfg["L"]
 U=[c.grad(row,h) for row in X]
 ang=lambda row:[p.derivative()*(one/(c.cfg['h']*c.cfg['C'])) for p in row]
 V=[ang(row) for row in X]
 W=[c.grad(row,h) for row in U]
 Y=[ang(row) for row in U]
 Z=[ang(row) for row in V]
 return U+V+W+Y+Z

def restrict(row,a,b):
 # Restrict a Bernstein polynomial to the closed subinterval.
 n=len(row)-1
 if a==zero and b==one:return row
 mid=lambda t,q:[(one-t)*v+t*w for v,w in zip(q,q[1:])]
 result=[]
 for j in range(n+1):
  z=row
  for _ in range(j):z=mid(b,z)
  for _ in range(n-j):z=mid(a,z)
  result.append(z[0])
 return result

def spatial(field,i,N):
 return [hull(restrict([p(unit) for p in row],A(i)/N,A(i+1)/N)) for row in field]
def curvature(tensors):
 X=[hull(z) for z in zip(*tensors)]
 a,b,c,d,e,f=X[:6]
 N=[b*f-c*e,c*d-a*f,a*e-b*d]
 return [sum(u*v for u,v in zip(N,X[i:i+3])) for i in range(6,15,3)]
def full(data,j,N):
 V,a,b,_=data
 v=[spatial(vectors(X),j,N) for X in a]
 links=[[x,y] for x,y in zip(v,v[1:])]
 for row in b:links.append([spatial(vectors(X),j,N) for X in row])
 assert len(links)==71
 return [curvature(link) for link in links]


directions=[(1,0),(0,1),(1,1),(1,-1),(1,2),(1,-2),(2,1),(2,-1),(1,4),(1,-4),(4,1),(4,-1)]
def certify(data):
 eps=c.native_data([A(".0000763")])
 buf=c.native_data(m.affine_angle(data))
 assert len(buf)==313*36*10
 count=np.zeros(8,dtype=np.int64)
 return m.tensor(buf.ctypes.data,eps.ctypes.data,2,count.ctypes.data)==0

def half(data,axis,s):
 if axis==0:return m.transform(data,A(s)/2,one/2)
 out=[]
 for j in range(0,len(data),6):
  part=data[j:j+6]
  left=[];right=[]
  for _ in range(6):
   left.append(part[0]);right.append(part[-1])
   part=[(a+b)*(one/2) for a,b in zip(part,part[1:])]
  out.extend(left if s<0 else right[::-1])
 return out

def check_angles(data,j,k,n):
 global unit
 a,b,c,d=k
 unit=A(a+b-n)/n+c_unit*A(b-a)/n
 def bound(X):
  return [hull(restrict([p(unit) for p in row],A(c)/n,A(d)/n)) for row in vectors(X)]
 V,U,B,_=data
 first=[bound(X) for X in U]
 links=[[x,y] for x,y in zip(first,first[1:])]+[[bound(X) for X in row] for row in B]
 assert len(links)==71
 def ray(tensors):
  u,h,v=curvature(tensors)
  ranks=[]
  for x,y in directions:
   z=(x*x*u+2*x*y*h+y*y*v)/(x*x+y*y)
   if abs(z)>A('.00001'):ranks.append((x,y,float(abs(z).lower())))
  return max(ranks,key=lambda a:a[2]) if ranks else None
 answers=[]
 for k,L in enumerate(links):
  item=ray(L)
  answers.append(item)
 missed=[i for i,v in enumerate(answers) if v is None]
 best=min((v[2] for v in answers if v),default=None)
 report('SEPARATE',j=j,bounds=[a,b,c,d],missed=missed,minimum=best,elapsed=time.monotonic()-start)
 return answers

def worker(j):
 a,b=panel(j),panel(239-j)
 X=m.raw(a,b,j,76)
 n=32
 good=[];bad=[]
 def step(X,i,k,depth):
  w=n>>depth
  if certify(X):
   good.append((i,k,w));return
  if w==1:
   bad.append((i,k));return
  r=w//2
  for u in (-1,1):
   L=half(X,1,u)
   for v in (-1,1):
    step(half(L,0,v),i+(v==1)*r,k+(u==1)*r,depth+1)
 step(X,0,0,0)
 assert sum(w*w for _,_,w in good)+len(bad)==n*n
 report('BOX',j=j,count=len(good),pending=len(bad),elapsed=time.monotonic()-start)
 extra=[]
 if bad:
  i,k=zip(*bad)
  rect=[min(i),max(i)+1,min(k),max(k)+1]
  for h,raw in ((j,a),(239-j,b)):
   R=rect if h==j else [n-rect[1],n-rect[0],*rect[2:]]
   extra.append((R,check_angles(modified(raw,76,h),h,R,n)))
 return j,good,bad,extra

def main():
 global mesh,c_unit,knots,X,left,right,ctr,width,kl,ka,kb,kr,center
 d.initialize(sys.argv[4]);sharpen()
 mesh=c.cfg['mesh'];c_unit=c.unit
 ctr,width,kl,ka,kb,kr=55,4,73,76,77,79
 left,right=ctr-width-2,ctr+width+2
 center=A('.275425')
 knots,X=zip(*json.loads(Path('chosen-55.json').read_text()))
 X=np.asarray(X,dtype='int64')
 assert len(X)==len(set(tuple(u) for u in knots)) and X.shape[1:]==(2,3)
 m.curves=modified
 out=[worker(59)]
 raw=json.dumps(out,sort_keys=True).encode()
 Path('pressure-59.json').write_bytes(raw)
 report('DONE',pairs=len(out),sha256=hashlib.sha256(raw).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
