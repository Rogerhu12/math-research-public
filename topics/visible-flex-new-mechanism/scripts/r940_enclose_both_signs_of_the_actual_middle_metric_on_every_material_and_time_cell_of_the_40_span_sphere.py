"""Bound both relative spectral deviations on every box for the actual physical middle metric."""
import os
import r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds as d
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 m,s,c,q,sys,Path,A,one,zero,panel,curves,Counter,report,json,hashlib,np,mp,time,start)

CHECK=r'''
struct Signs { I q[6]; };
bool positive(const I* x){
 return x[0].l>0. && x[2].l>0. && (x[0]*x[2]-x[1]*x[1]).l>0.;
}
bool sign_box(const std::vector<Signs>& Q,int nt,int depth,long long* ct){
 bool up=true,down=true;
 for(const auto& z:Q){
  if(up)up=positive(z.q);
  if(down)down=positive(z.q+3);
  if(!up||!down)break;
 }
 if(up&&down){ct[0]++;ct[1]=std::max(ct[1],(long long)depth);return true;}
 if(depth>=18)return false;
 const int dim[]={angles,rad,nt},step[]={rad*nt,nt,1};
 int axis=depth%3,deg=dim[axis]-1,stride=step[axis];
 std::vector<Signs> left(Q.size()),right(Q.size());
 for(int first=0;first<(int)Q.size();first++){
  if((first/stride)%dim[axis])continue;
  for(int c=0;c<6;c++){
   I a[11];for(int i=0;i<=deg;i++)a[i]=Q[first+i*stride].q[c];
   for(int k=0;k<=deg;k++){
    left[first+k*stride].q[c]=a[0];
    right[first+(deg-k)*stride].q[c]=a[deg-k];
    for(int i=0;i<deg-k;i++)a[i]=(a[i]+a[i+1])*I(.5);
   }
  }
 }
 return sign_box(left,nt,depth+1,ct)&&sign_box(right,nt,depth+1,ct);
}
int separate(const std::vector<I>& out,I eps,long long* ct){
 int off=1;
 for(int link=0;link<142;link++){
  int nt=link<86?3:7;
  std::vector<Signs> box(angles*rad*nt);
  for(int a=0;a<angles;a++)for(int i=0;i<rad;i++)for(int t=0;t<nt;t++){
   const I* h=out.data()+a*::size+i;
   const I* g=h+(off+t)*33;
   Signs& s=box[(a*rad+i)*nt+t];
   for(int j=0;j<3;j++){
    I H=h[j*rad],d=g[j*rad]-H;
    s.q[j]=eps*H+d;s.q[j+3]=eps*H-d;
   }
  }
  if(!sign_box(box,nt,0,ct)){ct[2]=link;return 1;}
  off+=nt;
 }
 assert(off==651);return 0;
}
'''

def setup():
    d.initialize(sys.argv[4])
    marker='extern "C" int tensor('
    assert m.cpp.count(marker)==1
    first,tail=m.cpp.split(marker)
    tail=tail[:tail.index(' for(int a=0;a<angles;a++){',tail.index(' assert(off==651);'))]
    m.cpp=first+CHECK+marker+tail+' return separate(out,I(eps[0],eps[1]),ct);\n}\n}\n'
    m.prepare()

def witness():
    j,k=10,47;u=zero;t=A(3)/4
    W,F,P,B=curves(panel(j),k,j)
    def evaluate(X):
        data=m.derivs(X,k,False)
        C=[sum(A(c.comb(5,i))*t**i*(one-t)**(5-i)*ds(u) for i,ds in enumerate(data[n:n+6])) for n in range(0,36,6)]
        return sum(z*z for z in C[:3]),sum(z*v for z,v in zip(C[:3],C[3:])),sum(z*z for z in C[3:])
    a,b,g=evaluate(P[-1][-1]);u0,v0,w0=evaluate(F[0])
    det=a*g-b*b;ex=u0-a;ey=v0-b;ez=w0-g
    tr=(g*ex-2*b*ey+a*ez)/det
    spread=(tr**2-4*(ex*ez-ey*ey)/det).sqrt()
    e=max(abs((tr-spread)/2).lower(),abs((tr+spread)/2).lower())*1000000
    report('FIXED_WITNESS',cell=[j,k],radial='3/4',angle='0',ppm=str(e))
    return float(e)

def worker(j):
    aa=panel(j);bb=panel(239-j);out=[]
    ks=list(range(102)) if os.environ.get('ALL_SIGNS')=='1' else [0,7,17,31,47,58,74,76,77,83,98,101]
    for k in ks:
        data=m.raw(aa,bb,j,k)
        _,_,links,_=curves(aa,k,j)
        data[:36]=m.derivs(links[-1][-1],k,False)
        stats=Counter();bad=[]
        def test(center,width,level,eps):
            Z=c.native_data(m.affine_angle(m.transform(data,center,width)))
            ct=np.zeros(8,dtype=np.int64)
            rc=m.tensor(Z.ctypes.data,eps.ctypes.data,0,ct.ctypes.data)
            if not rc:
                stats['accepted']+=int(ct[0]);stats['maxdepth']=max(stats['maxdepth'],int(ct[1]))
                stats['angular']=max(stats['angular'],level);return True
            if level==2:bad.append(int(ct[2]));return False
            half=width/2
            return test(center-half,half,level+1,eps) and test(center+half,half,level+1,eps)
        accepted=None
        for ceiling,eps in EPS:
            stats=Counter();bad=[]
            if test(zero,one,0,eps):
                accepted=ceiling;break
        if accepted is not None:stats['ppm']=accepted
        out.append([j,k,accepted is not None,stats,bad])
    report('COLUMNS',j=j,count=len(out),failed=[(k,b) for a,k,ok,s,b in out if not ok],elapsed=time.monotonic()-start)
    return out

def main():
    global EPS
    setup();w=witness();assert w>117.95
    EPS=[(v,c.native_data([A(v)/1000000])) for v in (119,120,124,128,134,142,150,157,159)]
    sector=int(os.environ.get('SIGN_SECTOR','0'));total=int(os.environ.get('SIGN_GROUPS','1'))
    js=list(range(sector,120,total)) if os.environ.get('ALL_SIGNS')=='1' else [0,10,20,38,56,59,72,88,98,110,119]
    rows=[]
    with mp.get_context('fork').Pool(4) as pool:
        for z in pool.imap_unordered(worker,js):rows.extend(z)
    if os.environ.get('ALL_SIGNS')=='1':
        assert {(j,k) for j,k,*_ in rows}=={(j,k) for j in js for k in range(102)}
    out=json.dumps(sorted(rows),sort_keys=True,separators=(',',':')).encode()
    Path('spectral-signs-%d.json'%sector).write_bytes(out)
    report('SIGNS',group=sector,count=len(rows),failed=[(j,k) for j,k,ok,ss,b in rows if not ok],
           by_ceiling=dict(Counter(z[3]['ppm'] for z in rows)),boxes=sum(z[3]['accepted'] for z in rows),sha=hashlib.sha256(out).hexdigest())
    assert all(z[2] for z in rows)
if __name__=='__main__':main()
