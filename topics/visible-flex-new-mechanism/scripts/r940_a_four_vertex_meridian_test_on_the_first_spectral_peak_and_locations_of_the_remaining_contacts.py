"""Coordinated compact meridian changes at several high-cost vertices of the 79 ppm input.
Check every altered closed material cell, every link time, both principal
curvatures and the anisotropic movement constraint using outward enclosures.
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

def amplitude(j):
 # Sum of nine consecutive cardinal splines with integer centers 126...134.
 h=Poly([A(2*j+1)/2,one/2])
 def spline(x):
  if x[0]<0:x=-x
  if x[0]<1:return Poly([A(2)/3])-x*x+(x**3)*(one/2)
  if x[0]<2:return (Poly([A(2)])-x)**3*(one/6)
  return Poly([zero])
 return sum((spline(h-Poly([A(i)])) for i in range(126,135)),Poly([zero]))

def weight(k):
 p=Poly([mesh[k],mesh[k+1]-mesh[k]])
 # Terminal arcs are quintic Hermite pieces, matched to second order.
 if k<ka:
  L=mesh[ka]-mesh[kl]
  y=(Poly([mesh[ka]])-p)*(one/L)
  r=mesh[ka]-center;d=-L
 elif k>=kb:
  L=mesh[kr]-mesh[kb]
  y=(p-Poly([mesh[kb]]))*(one/L)
  r=mesh[kb]-center;d=L
 else:r=zero;d=one;y=p-Poly([center])
 h=p-Poly([center]) if ka<=k<kb else (
    (Poly([one])-10*y**3+15*y**4-6*y**5)*r+(y-6*y**3+8*y**4-3*y**5)*d)
 return [sum((h[l] if l<len(h) else zero)*A(c.comb(i,l))/c.comb(5,l) for l in range(i+1)) for i in range(6)]

def modified(raw,k,j):
 T,aff,cub,W=curves(raw,k,j)
 if not kl<=k<kr:return T,aff,cub,W
 face=j>=120
 i=j if face else 239-j
 if not 124<=i<136:return T,aff,cub,W
 h=amplitude(i);u=weight(k)
 if not face:h=Poly([h[n]*(-1)**n for n in range(len(h))])
 for knot,sigma in zip([44,45,3,9],coefficients):
  if not sigma or (knot>=44)!=face:continue
  for axis in range(3):
   Y=[h*(A(sigma)*A(directions[knot][axis])*a/100000000000) for a in u]
   W[knot][axis]=c.zipadd(W[knot][axis],Y)
   if knot<43:aff[knot][axis]=c.zipadd(aff[knot][axis],Y)
   else:
    for link in [knot-1,knot]:
     for v in range(4):
      z=A(v if link==knot-1 else 3-v)/3
      cub[link-43][v][axis]=c.zipadd(cub[link-43][v][axis],[f*z for f in Y])
 return T,aff,cub,W

def worker(u):
 global coefficients
 coefficients=amp
 a,b=panel(239-u),panel(u)
 stats=Counter();rows=[]
 for k in range(kl,kr):
  data=m.raw(a,b,239-u,k)
  ok,delta=m.verify(data,goal)
  z=Counter();bad=[]
  move=max(d.geometry(modified(b,k,u),k,z,bad),d.geometry(modified(a,k,239-u),k,z,bad))
  rows.append([u,k,ok,delta,z,move,bad])
  report('CELL',u=u,k=k,ok=ok,metric=delta,tube=z,bad=bad[:4],amplitude=move,elapsed=time.monotonic()-start)
 return rows
trials=[(-i,-i,j,j) for i,j in [(90,0),(0,90),(65,65),(130,50),(80,130),(110,110),(180,120),(130,180),(175,175),(240,200),(270,250),(340,280)]]
def probe(u):
 global coefficients
 a,b=panel(239-u),panel(u)
 passed=[]
 for t in trials:
  coefficients=t
  X=m.raw(a,b,239-u,76)
  top=0
  for level in (goal,76.75,77,77.25,77.64,78.5):
   ok,dd=m.verify(X,level)
   if ok:top=level;break
  if top==goal:passed.append(t)
  report('PROBE',u=u,strength=t,top=top,stats=dd,elapsed=time.monotonic()-start)
 return passed
def spots():
 D=np.load("contacts.npz",allow_pickle=False)
 steps=int(D['steps']);n=71*steps+1
 X,S,T,V,K,L=[D[k] for k in ('points','scores','clock','rays','gamma','low')]
 P=X*np.array([2.28,1.])
 keep=np.ones(len(X),bool)
 for i,z in enumerate(S[:,2]):
  if z<75.68:break
  if not keep[i]:continue
  mask=np.linalg.norm(P-P[i],axis=1)<.010
  mask &= S[:,2]>75.68
  keep[mask]=False
  records=[]
  for j,t in enumerate(T[i]):
   if K[i,j]==0.:continue
   score=float(K[i,j]);theta=float(.5*np.arctan2(V[i,j,1],V[i,j,0]))
   records.append([float((t%n)/steps),int(t>=n),round(score,6),round(theta,6)])
  report('SITE',v=float(X[i,0]),x=round(float(X[i,1]*480/np.pi),5),price=float(z),
    witness=float(L[i]),atoms=records,samples=int(mask.sum()))

def main():
 spots()
 global mesh,ka,kb,kl,kr,center,directions,amp,goal
 d.initialize(sys.argv[4]);sharpen()
 mesh=c.cfg['mesh']
 center=A('.27245')
 nearest=min(range(103),key=lambda i:abs(float(mesh[i])-float(center)))
 if abs(mesh[nearest]-center)<A('.003'):
  ka=kb=nearest;center=mesh[nearest]
 else:
  ka=max(i for i in range(103) if mesh[i]<center);kb=ka+1
 kl=max(i for i in range(ka) if mesh[ka]-mesh[i]>A('.014'))
 kr=min(i for i in range(kb+1,103) if mesh[i]-mesh[kb]>A('.014'))
 assert kl<=76<kr
 goal=76.5
 directions={}
 u=(A('.27245')-mesh[76])/(mesh[77]-mesh[76])
 for knot in (44,45,3,9):
  index=129 if knot>=44 else 110
  _,P,Q,_=curves(panel(index),76,index)
  control=Q[knot-44][-1] if knot>=44 else P[knot]
  direction=[]
  for row in control:
   dv=c.grad(row,mesh[77]-mesh[76])
   val=sum(p(A(5 if knot>=44 else -5)/9)*c.comb(4,i)*u**i*(1-u)**(4-i) for i,p in enumerate(dv))
   direction.append(round(1000*float(val.mid())))
  directions[knot]=direction
 report('GUIDE',ka=ka,kb=kb,kl=kl,kr=kr,center=str(center),first=str(mesh[kl]),last=str(mesh[kr]),orientation=directions)
 m.curves=modified
 assert directions[45]==[294,874,2079] and (ka,kb,kl,kr)==(76,77,73,79)
 with mp.get_context('fork').Pool(4) as pool:
  options=pool.map(probe,[128,129,127,130])
 acceptable=[v for v in trials if all(v in w for w in options)]
 amp=acceptable[0] if acceptable else (-90,-90,90,90)
 report("CHOICE",options=options,acceptable=acceptable,amp=amp)
 full=[]
 with mp.get_context('fork').Pool(4) as pool:
  for rows in pool.imap_unordered(worker,[129,130,128,131,127,132,126,133,125,134,124,135]):full.extend(rows)
 assert sorted((u,k) for u,k,*_ in full)==[(u,k) for u in range(124,136) for k in range(kl,kr)]
 data=json.dumps(sorted(full),sort_keys=True).encode()
 Path("support.json").write_bytes(data)
 report("DONE",cells=len(full),missed=[(u,k) for u,k,ok,*_ in full if not ok],bad=sum(len(v[-1]) for v in full),
    sha=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=="__main__":main()
