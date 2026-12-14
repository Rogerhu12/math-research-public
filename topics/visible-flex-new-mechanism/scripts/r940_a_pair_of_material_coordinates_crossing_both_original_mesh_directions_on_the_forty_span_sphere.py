"""Both coordinates of the material chart on paired angular cells,
fitted at independent vertices. Only the interval test accepts a plan.
The physical positions are unchanged.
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



chart=r'''
struct Range {
 I f[3],d[3],h[3];bool have=false;
};
Range enclosure[3][102][142];
struct Step {
 I e[7][11][18],v[4];bool present=false;
};
Step field[144];
I width;
int region=0,left=0,right=0,side0=0;
extern "C" void restart(int k,int l,int r){
 scan=false;region=k;left=l;right=r;
 for(Step& x:field)x=Step{};
}
extern "C" void sweep(int k,int which,const double* span,const double* gradient){
 scan=true;region=k;width=I(span[0],span[1]);
 side0=which;source_gradient=gradient;
 for(Range& x:enclosure[side0][k])x.have=false;
}
extern "C" void shift(int key,const double* values){
 assert(0<=key&&key<144);
 Step& u=field[key];
 auto take=[&](){I h(values[0],values[1]);values+=2;return h;};
 for(I& x:u.v)x=take();
 for(auto& a:u.e)for(auto& r:a)for(I& x:r)x=take();
 u.present=true;
}
void collect(const I* values,int arc,int off,int n){
 auto& entry=enclosure[side0][region][arc];
 for(int a=0;a<7;a++)for(int row=off;row<=off+n;row++){
  const I* p=values+a*::size+row*33;
  const I* q=angular_data+a*::size+row*33;
  for(int i=0;i<3;i++)for(int r=0;r<10;r++){
   I x=p[i*11+r],y=p[i*11+r+1],v=(y-x)*I(10.)*reciprocal(width);
   I g=unite(x,y),z=unite(q[i*11+r],q[i*11+r+1]);
   if(!entry.have&&r==0){entry.f[i]=g;entry.d[i]=v;entry.h[i]=z;}
   else{entry.f[i]=unite(entry.f[i],g);entry.d[i]=unite(entry.d[i],v);entry.h[i]=unite(entry.h[i],z);}
  }
  entry.have=true;
 }
 assert(entry.have);
}
I linear(int i,I a,I b,I c,I p,I q,I r,I s){
 if(i==0)return I(2.)*(a*p+b*r);
 if(i==1)return b*(p+s)+a*q+c*r;
 return I(2.)*(b*q+c*s);
}
void apply_shift(I* values,int arc,int off,int n,int key){
 auto& S=field[key];auto& T=field[key+1];
 if(!S.present&&!T.present)return;
 Range R=enclosure[1][region][arc];assert(R.have);
 for(int ell=0;ell<3;ell++)for(int r:{region-1,region,region+1})if(left<=r&&r<right){
  auto& N=enclosure[ell][r][arc];assert(N.have);
  for(int i=0;i<3;i++){
   R.d[i]=unite(R.d[i],N.d[i]);R.h[i]=unite(R.h[i],N.h[i]);
  }
 }
 I C[4][3],err[3];
 for(int c=0;c<4;c++)for(int i=0;i<3;i++)
  C[c][i]=values[(c%2)*6*::size+(c/2)*10+11*i];
 I sech=reciprocal(I(60.));
 for(int a=0;a<7;a++)for(int r=0;r<11;r++)for(int i=0;i<3;i++){
  I h;
  for(int k=0;k<4;k++)
   h=h+C[k][i]*I((k%2?a:6-a)*(k/2?r:10-r))*sech;
  for(int j=0;j<=n;j++){
   I z=values[a*::size+(off+j)*33+11*i+r]-h;
   if(a==0&&r==0&&j==0)err[i]=z;
   else err[i]=unite(err[i],z);
  }
 }
 for(int i=0;i<3;i++){
  I gap=I(-.00000021,.00000021)*(R.d[i]+I(-1.,1.)*R.h[i]);
  R.f[i]=R.f[i]+gap;err[i]=err[i]+gap;
 }
 I p=unite(S.v[0],T.v[0]),q=unite(S.v[1],T.v[1]),r=unite(S.v[2],T.v[2]),s=unite(S.v[3],T.v[3]);
 I a=R.f[0],b=R.f[1],c=R.f[2];
 I quad[3]={a*p*p+I(2.)*b*p*r+c*r*r,
   a*p*q+b*(p*s+q*r)+c*r*s,a*q*q+I(2.)*b*q*s+c*s*s};
 for(int j=0;j<=n;j++){
  I l=I(n-j)*reciprocal(I(n)),h=I(j)*reciprocal(I(n));
  for(int u=0;u<7;u++)for(int v=0;v<11;v++){
   auto mix=[&](int i){return l*S.e[u][v][i]+h*T.e[u][v][i];};
   I x=mix(0),y=mix(1),D[4][4],P[4];
   for(int k=0;k<4;k++)for(int i=0;i<4;i++){
    D[k][i]=mix(2+4*k+i);P[i]=P[i]+D[k][i];
   }
   I* z=values+u*::size+(off+j)*33+v;
   for(int i=0;i<3;i++){
    I change=linear(i,err[0],err[1],err[2],P[0],P[1],P[2],P[3]);
    for(int k=0;k<4;k++)
     change=change+linear(i,C[k][0],C[k][1],C[k][2],D[k][0],D[k][1],D[k][2],D[k][3]);
    z[11*i]=z[11*i]+x*R.d[i]+y*R.h[i]+change+quad[i];
   }
  }
 }
}
void modify(I* values){
 int arc=0,off=1;
 for(int n:{2,6})for(int side=0;side<2;side++){
  for(int t=(n==2?0:43);t<(n==2?43:71);t++){
   if(scan)collect(values,arc,off,n);
   else apply_shift(values,arc,off,n,72*side+t);
   off+=n+1;arc++;
  }
 }
 assert(off==651&&arc==142);
}
'''
def install():
 global restart,sweep,shift
 m.cpp=m.cpp.replace('struct V{I v[6];};','struct V{I v[6],g[6];};\nbool scan=false;\nconst double* source_gradient;\nI *angular_data,*first;')
 m.cpp=m.cpp.replace('void unpack(J& y','void input(J& y')
 m.cpp=m.cpp.replace('inline I inner(',r'''
void unpack(J& y,const double*& v){
 if(scan){
  input(y,source_gradient);
  for(auto& row:y.p)for(V& b:row)for(int i=0;i<6;i++)b.g[i]=b.v[i];
 }
 input(y,v);
}
inline I inner(''')
 m.cpp=m.cpp.replace('z[2*rad]=z[2*rad]+f*inner(u+3,v+3);',r'''
    z[2*rad]=z[2*rad]+f*inner(u+3,v+3);
    if(scan){
      I* e=angular_data+(z-first);
      auto a0=x.p[r][a].g,b0=y.p[t][b].g;
      e[0]=e[0]+f*(inner(a0,v)+inner(u,b0));
      e[rad]=e[rad]+f*(inner(a0,v+3)+inner(u,b0+3));
      e[2*rad]=e[2*rad]+f*(inner(a0+3,v+3)+inner(u+3,b0+3));
    }''')
 m.cpp=m.cpp.replace(' Product weights;',r'''
 std::vector<I> angular(scan?angles*::size:0);
 first=out.data();angular_data=angular.data();
 Product weights;''')
 for k in ('bool scan=false','angular_data+(z-first)','input(y,source_gradient)','first=out.data()'):assert k in m.cpp
 m.cpp=m.cpp.replace('extern "C" int tensor(',chart+'extern "C" int tensor(')
 m.cpp=m.cpp.replace('assert(off==651);','assert(off==651);\n modify(out.data());if(scan)return 0;')
 assert 'modify(out.data());' in m.cpp
 sharpen()
 t=m.ctypes
 lib=t.CDLL('./guard.so')
 restart=lib.restart;sweep=lib.sweep;shift=lib.shift
 restart.argtypes=[t.c_int]*3
 sweep.argtypes=[t.c_int,t.c_int,t.c_void_p,t.c_void_p]
 shift.argtypes=[t.c_int,t.c_void_p]
 for f in (restart,sweep,shift):f.restype=None
def elevate(rows):
 while len(rows)<11:rows=c.elevate(rows)
 return rows

def angle_coeff(q):
 # Substitute angle 2t-1 and elevate to Bernstein degree six.
 x=Poly([zero]);z=Poly([-one,2*one])
 for i in range(len(q)-1,-1,-1):x=x*z+Poly([q[i]])
 assert len(x)<=5
 return [sum(x[i]*c.comb(j,i)/c.comb(6,i) for i in range(min(j+1,len(x)))) if len(x) else zero for j in range(7)]
def check(data,j,k,level):
 eps=c.native_data([A(str(level))/1000000])
 stats=Counter()
 def test(s,w,depth):
  patch(j,k,s,w)
  buf=c.native_data(m.affine_angle(m.transform(data,s,w)))
  assert len(buf)==313*36*10
  count=np.zeros(8,dtype=np.int64)
  code=m.tensor(buf.ctypes.data,eps.ctypes.data,2+depth,count.ctypes.data)
  if not code:
   stats['boxes']+=int(count[7]);stats['radial_tests']+=int(count[0])
   for name,value in zip(('radial','temporal','projection','angular','restart'),list(count[1:4])+[count[6],depth]):
    stats[name]=max(stats[name],int(value))
   return True
  if depth==2:return False
  h=w/2
  return test(s-h,h,depth+1) and test(s+h,h,depth+1)
 return test(zero,one,0),stats

def reader(j,spans):
 cache={}
 for i in (j-1,j,j+1):
  a=panel(i);b=panel(239-i)
  for k in spans:
   data=m.raw(a,b,i,k)
   if i==j:cache[k]=data
   w=c.native_data([mesh[k+1]-mesh[k]])
   grad=c.native_data(m.affine_angle([p.derivative()*(one/c.cfg["h"]) for p in data]))
   sweep(k,i-j+1,w.ctypes.data,grad.ctypes.data)
   buf=c.native_data(m.affine_angle(data))
   args=c.native_data([A('.000077')]);ct=np.zeros(8,dtype=np.int64)
   assert len(buf)==len(grad)==313*36*10
   assert m.tensor(buf.ctypes.data,args.ctypes.data,0,ct.ctypes.data)==0
 return cache

def prepare_base(a,b,j,k):
    # Store the full sampled time history of physical differentiations in the
    # exact coordinates used by the certified full-tensor verifier.
    coefficients=m.raw(a,b,j,k)
    z=np.zeros((len(coefficients),22),dtype=np.float64)
    for i,p in enumerate(coefficients):
        for n in range(min(22,len(p))):
            z[i,n]=float(p[n].mid())
    return z.reshape(313,2,3,6,22)

def bernweights(n,t):
    return np.array([c.comb(n,i)*t**i*(1.-t)**(n-i) for i in range(n+1)]).T

def sample_rows(Z,u,v,steps):
    # Z shape (time controls, two columns, Cartesian rows, radial controls, powers)
    basis=(bernweights(5,v)[:,:,None]*(u[:,None,None]**np.arange(22)[None,None,:])).reshape(len(u),-1)
    W=(basis@Z.reshape(-1,132).T).reshape(len(u),313,2,3)
    affine=W[:,1:89].reshape(len(u),2,44,2,3)
    cubic=W[:,89:].reshape(len(u),2,28,4,2,3)
    t=np.arange(steps)/steps
    A=affine[:,:,:-1,None,:,:]*(1.-t[None,None,None,:,None,None])+affine[:,:,1:,None,:,:]*t[None,None,None,:,None,None]
    B=np.einsum('qj,mhrjvc->mhrqvc',bernweights(3,t),cubic)
    return np.concatenate([A.reshape(len(u),2,-1,2,3),B.reshape(len(u),2,-1,2,3),
                           cubic[:,:,-1:,-1]],axis=2),W[:,0]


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

def gather(j):
    a=panel(j);b=panel(239-j)
    records=[]
    for k in range(kl,kr):
        Z=prepare_base(a,b,j,k)
        h=field(j,k,False)
        dense=abs(j+.5-ctr)<2.75 and k in (ka,kb-1)
        az=11 if dense else 3
        nx=13 if dense else 3
        u,v=np.meshgrid(np.linspace(-1.,1.,az,endpoint=False),np.linspace(0.,1.,nx,endpoint=False))
        u=u.ravel();v=v.ravel()
        P,H=sample_rows(Z,u,v,steps)
        U=np.empty((len(u),2,2))
        for idx,z in enumerate(h):
            A1=c.grad(z,(mesh[k+1]-mesh[k])*c.cfg['L'])
            A2=[p.derivative()*(one/(c.cfg['h']*c.cfg['C'])) for p in z]
            for i,w in enumerate([A1,A2]):
                g=bernweights(len(w)-1,v)
                for row,p in enumerate(u):
                    U[row,i,idx]=sum(float(r(A(str(p))).mid())*n for r,n in zip(w,g[row]))
        records.append((P,H,U))
    return records


def patch(j,k,s,w):
 restart(k,kl,kr)
 h=field(j,k,False)
 L,C,D=c.cfg['L'],c.cfg['C'],c.cfg['h']
 for (side,t),x in zip(knots,plan_values):
  if not x.any():continue
  U,W=[[a*(A(int(x[0,axis]))/10000000000)+b*(A(int(x[1,axis]))/10000000000)
        for a,b in zip(*h)] for axis in range(2)]
  derivatives=[c.grad(U,mesh[k+1]-mesh[k]),[p.derivative()*(L/(D*C)) for p in U],
        [p*(C/L) for p in c.grad(W,mesh[k+1]-mesh[k])],[p.derivative()*(one/D) for p in W]]
  def coeff(P):return [angle_coeff(p) for p in m.transform(elevate(P),s,w)]
  B=[coeff(P) for P in [U,W]+derivatives]
  bounds=[max(abs(v).upper() for row in b for v in row) for b in B]
  assert max(bounds[:2])<A('.0000002') and max(bounds[2:])<A('.000080')
  out=[B[0],B[1]]
  for corner in range(4):
   l=Poly([one/2,one/2 if corner%2 else -one/2])
   for P in derivatives:
    M=m.transform(P,s,w)
    d=len(M)
    if corner//2:
     V=[Poly([zero])]+[p*l*(A(i+1)/d) for i,p in enumerate(M)]
    else:
     V=[p*l*(A(d-i)/d) for i,p in enumerate(M)]+[Poly([zero])]
    out.append([angle_coeff(p) for p in elevate(V)])
  vals=[b[r][a] for a in range(7) for r in range(11) for b in out]
  args=c.native_data([c.unit*z for z in bounds[2:]]+vals)
  shift(72*side+t,args.ctypes.data)

def worker(j):
 cache=reader(j,range(kl,kr))
 rows=[]
 for k in range(kl,kr):
  ok=False
  for level in (75.75,76.,76.5,77.25,77.64):
   ok,stats=check(cache[k],j,k,level)
   if ok:break
  rows.append((j,k,level if ok else 0.,stats))
  report('CELL',j=j,k=k,level=level if ok else None,stats=stats,elapsed=time.monotonic()-start)
 return rows
def fit(P,H,U,knots,steps,goal,tax=.002):
    # P shape n,2,t,2,3 physical components in each tangent column, H shape n,2,3
    # U shape n,2,2 normalized derivatives for each of two scalar position bases
    import scipy.sparse as sp
    from scipy.optimize import linprog
    n=len(P);nt=P.shape[2]
    W=np.linalg.inv(np.linalg.cholesky(H@H.transpose(0,2,1)))
    V=W[:,None,None]@P
    A=W@U
    scales=np.array([float(c.cfg["L"]),float(c.cfg["C"])])
    G=V@V.swapaxes(-1,-2)
    packed=lambda a,b,d:np.stack([.5*(a+d),.5*(a-d),b],axis=-1)
    R=packed(G[...,0,0]-1.,G[...,0,1],G[...,1,1]-1.)*1.e6
    J=np.zeros((2,nt,len(knots)))
    for i,(side,t) in enumerate(knots):
        J[side,:,i]=np.maximum(0.,1.-abs(t-np.arange(nt)/steps))
    m=4*len(knots)
    X=np.zeros((len(knots),2,2))
    center=np.zeros((n,3))
    # Variable order: m corrections, m epigraphs for their magnitudes,
    # three centers at each site, one common slack.
    cols=2*m+3*n+1
    objective=np.zeros(cols);objective[m:2*m]=tax;objective[-1]=1
    def cap(M):
        return sp.vstack([sp.eye(m),-sp.eye(m)],format='csr')
    rows=[sp.hstack([cap(m),-abs(cap(m)),sp.csr_matrix((2*m,3*n+1))],format='csr')]
    rhs=[np.zeros(2*m)]
    best=1.e6;sol=None
    bounds=[(-.65,.65)]*m+[(0.,.65)]*m+[(-350.,350.)]*(3*n)+[(-4.,300.)]
    lower=-4.
    for it in range(48):
        B=(J.reshape(-1,len(knots))@X.reshape(len(knots),4)).reshape(2,nt,2,2)
        V1=(A[:,None,None]@B)@(P*scales[:,None])
        D=V1@V.swapaxes(-1,-2)
        Y=R+packed(2*D[...,0,0],D[...,0,1]+D[...,1,0],2*D[...,1,1])
        peak=-1.e7;amount=0
        for sigma in (1.,-1.):
            beta=sigma+goal*1.e-6
            Z=sigma*Y-beta*center[:,None,None,:]
            gap=Z[:,:,:,0]+np.hypot(Z[:,:,:,1],Z[:,:,:,2])-goal
            peak=max(peak,float(gap.max()))
            score=gap.reshape(n,-1)
            tm=score.argmax(axis=1)
            i=np.nonzero(score[np.arange(n),tm]>lower+.0008)[0]
            if not len(i):continue
            side=tm[i]//nt
            t=tm[i]%nt
            angle=.5*np.arctan2(Z[i,side,t,2],Z[i,side,t,1])
            p=np.stack([np.cos(angle),np.sin(angle)],axis=1)
            a=np.einsum('ij,ijk->ik',p,A[i])
            b=np.einsum('ij,ijk->ik',p,V[i,side,t])
            q=np.stack([np.ones(len(i)),np.cos(2*angle),np.sin(2*angle)],axis=1)
            projection=np.einsum('ij,ikj->ik',b,P[i,side,t])*scales
            M=2*sigma*np.einsum('ij,ik,il->ijkl',J[side,t],a,projection).reshape(len(i),m)
            F=sp.coo_matrix(((-beta*q).ravel(),(np.repeat(np.arange(len(i)),3),(3*i[:,None]+np.arange(3)).ravel())),shape=(len(i),3*n))
            rows.append(sp.hstack([sp.csr_matrix(M),sp.csr_matrix((len(i),m)),F,-np.ones((len(i),1))],format='csr'))
            rhs.append(goal-sigma*np.einsum('ij,ij->i',q,R[i,side,t]))
            amount+=len(i)
        if peak<best:
            best=peak;sol=X.copy()
        if not amount:break
        fit=linprog(objective,A_ub=sp.vstack(rows,format='csr'),b_ub=np.concatenate(rhs),bounds=bounds,method='highs-ds')
        if not fit.success:raise ValueError(fit.message)
        X=fit.x[:m].reshape(len(knots),2,2)
        center=fit.x[2*m:-1].reshape(n,3)
        lower=float(fit.x[-1])
        report('CUT',it=it,peak=peak+goal,best=best+goal,lower=lower+goal,active=amount,elapsed=time.monotonic()-start)
    return sol


def main():
    global plan_values,center,ctr,width,left,right,kl,ka,kb,kr,mesh,knots,X,steps,levels
    d.initialize(sys.argv[4])
    install()
    mesh=c.cfg['mesh']
    ctr=110;width=3
    kl,ka,kb,kr=73,76,77,79
    center=A('.27245')
    levels=[75.75,76.,76.5,76.75,77.,77.25,77.64,78.5]
    left,right=ctr-width-2,ctr+width+2
    steps=16
    knots=sorted(set([(0,k) for k in (1,2,3,4,5,7,8,9,10,11)]+[(1,k) for k in (1,2,3,4,42,43,44,45,46,47)]))
    assert 0<left<right<120 and 1<=kl<ka<kb<kr<101
    assert min(mesh[k+1]-mesh[k] for k in range(kl,kr))>A('.000001') and c.cfg['h']>A('.000001')
    with mp.get_context('fork').Pool(4) as pool:
        pairs=pool.map(gather,range(left,right))
    P,H,U=[np.concatenate(v) for v in zip(*(row for group in pairs for row in group))]
    del pairs
    report('DATA',n=len(P),steps=steps,before=float(np.max(abs(H))),elapsed=time.monotonic()-start)
    X=fit(P,H,U,knots,steps,75.5,.010)
    X=np.rint(X*10000).astype('int64')
    del P,H,U
    X[np.abs(X)<=2]=0
    plan_values=X.copy()
    plan=[(k,t.tolist()) for k,t in zip(knots,X) if t.any()]
    data=json.dumps(plan,separators=(',',':')).encode()
    Path('chosen.json').write_bytes(data)
    report('COEFS',count=len(plan),sha=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
    full=[]
    with mp.get_context('fork').Pool(4) as pool:
        for rows in pool.imap_unordered(worker,range(left,right)):full.extend(rows)
    assert sorted((j,k) for j,k,*_ in full)==[(j,k) for j in range(left,right) for k in range(kl,kr)]
    data=json.dumps(sorted(full),sort_keys=True).encode()
    Path('support.json').write_bytes(data)
    report('DONE',cells=len(full),prices=Counter(u[2] for u in full),bad=[u[:2] for u in full if not u[2]],
        sha=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()