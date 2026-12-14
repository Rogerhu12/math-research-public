"""Thresholds for the complete 79 ppm physical input before alterations.
Keep a strict passing level on every published pair of material cells.
A failed verification is never used to deduce a lower bound.
"""
import os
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


levels=(70.,72.,74.,75.,75.25,75.5,75.75)
def sweep(j):
 a=panel(j);b=panel(239-j)
 out=[]
 for k in range(102):
  data=m.raw(a,b,j,k)
  # Failures merely change the search order. Only the returned
  # positive test at a recorded level is used in subsequent proofs.
  ok,s=m.verify(data,levels[0])
  if ok:
   level=levels[0]
  else:
   lo=1;hi=len(levels);s=None
   while lo<hi:
    i=(lo+hi)//2
    ok,t=m.verify(data,levels[i])
    if ok:hi=i;s=t
    else:lo=i+1
   if s is None:
    assert lo==len(levels)
    out.append((j,k,0,{}))
    continue
   level=levels[lo]
  out.append((j,k,level,s))
 return out

def main():
 part=int(sys.argv[5]);assert 0<=part<4
 d.initialize(sys.argv[4])
 sharpen()
 out=[]
 work=list(range(part,120,4))
 with mp.get_context('fork').Pool(4) as pool:
  for rows in pool.imap_unordered(sweep,work):
   j=rows[0][0]
   assert [x[:2] for x in rows]==[(j,k) for k in range(102)]
   out.extend(rows)
   report('ROW',j=j,prices=Counter(x[2] for x in rows),
          count=len(out),elapsed=time.monotonic()-start)
 assert sorted(x[:2] for x in out)==[(j,k) for j in work for k in range(102)]
 data=json.dumps(sorted(out),sort_keys=True).encode()
 Path('levels-%d.json'%part).write_bytes(data)
 report('REMAIN',part=part,above75=[x[:3] for x in sorted(out) if x[2]>75. or not x[2]])
 report('DONE',part=part,count=len(out),prices=Counter(x[2] for x in out),
        sha=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()