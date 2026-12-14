"""Full interval checks with geometric inheritance on untouched
links. A norm comparison to the original immersion can discharge
a small-curvature change. All failures of this comparison go to
the direct focal test using the actual updated physical jets.
"""
import ctypes
from r940_refine_the_persistent_material_ceilings_including_endpoint_pulses import (
 c,q,sys,Path,hashlib,json,Counter,np,A,one,zero,mp,report,time,start,
 first,summary,supports,indices,fields)
from r940_interval_enclosure_for_successive_compact_cartesian_controls_on_the_43_affine_links import (
 Poly,displacement,amplitude,panel,guard)

quick=r'''
extern "C" int perturb(const double* points,const double* changes,const double* radius){
 I p[15],h[15];
 for(int j=0;j<15;j++){
  for(int i=0;i<12;i++){
   int k=2*((i/6)*90+j*6+i%6);
   I y(points[k],points[k+1]),d(changes[k],changes[k+1]);
   assert(y.l<=y.h&&d.l<=d.h);
   p[j]=i?unite(p[j],y):y;
   h[j]=i?unite(h[j],d):d;
  }
 }
 auto sqnorm=[](const I* v,int l,int r){
  I s;
  for(int j=l;j<r;j++){
   I a(max(std::abs(v[j].l),std::abs(v[j].h)));
   s=s+(a*a)*((j>=9&&j<12)?2.:1.);
  }
  return rt(I(s.h));
 };
 I u,v,w;
 for(int k=0;k<3;k++){
   u=u+p[k]*p[k];v=v+p[k]*p[k+3];w=w+p[k+3]*p[k+3];
 }
 I m=I(min(u.l,w.l))-I(max(std::abs(v.l),std::abs(v.h)));
 if(m.l<=0)return 0;
 I d=sqnorm(h,0,6)*reciprocal(rt(m));
 if(d.h>=1.)return 0;
 I old(radius[0],radius[1]),goal(radius[2],radius[3]);
 I strain=I(1.)+d;
 I estimate=strain*strain*old+(sqnorm(h,6,15)+rt(I(2.))*d*sqnorm(p,6,15))*reciprocal(m);
 return estimate.h<goal.l;
}
'''
def setup():
 global probe,rad
 q.FOCAL=q.FOCAL.replace('d>=11','d>=14').replace('t>=9','t>=12')+quick
 q.prepare()
 probe=ctypes.CDLL('./guard.so').perturb
 probe.argtypes=[ctypes.c_void_p]*3;probe.restype=ctypes.c_int
 rad=c.native_data([one/A('.298773'),one/A('.2986652')])

def fast(controls,extra):
 unit=A(0,1)
 p=c.native_data(r(unit) for r in controls)
 y=c.native_data(r(unit) for r in extra)
 return probe(p.ctypes.data,y.ctypes.data,rad.ctypes.data)

def trajectory(raw,k,j,requests,full):
 def read(M):
  return [[Poly(r) for r in M[18*k+6*i:18*k+6*(i+1)]] for i in range(3)]
 X,Y,Z,U,V,G,H,J,*D=map(read,raw)
 W=fields(Z,k)[1]
 F=[c.lincomb(X,Y,D[0],zero)]
 first=X
 for w in range(4):
  last=Y if w==3 else c.combine(X,Y,U,V,[G,H,J][w],A(w+1)/4)
  for t in c.cfg['gridtime'][w][1:]:
   i=len(F)
   end=c.lincomb(first,last,D[i],t)
   if 13<=k<17 and (i==32 and 2<=j<6 or i==41 and 10<=j<14):
    # With three components push_vertex returns just the three positions.
    end=c.push_vertex(j,k,i,end,0)
   F.append(end)
  first=last
 assert len(F)==len(D)==44
 changed=set();increments={}
 for times,item in requests:
  axis=item[3]
  delta=displacement(k,j,item)
  for i in range(times[0]+1,times[-1]):
   weight=amplitude(i,times)
   if i not in increments:increments[i]=[[Poly([zero])]*6 for _ in range(3)]
   increments[i][axis]=[p+t*weight for p,t in zip(increments[i][axis],delta)]
   changed.update((i-1,i))
 changed.discard(-1)
 assert all(0<=v<43 for v in changed)
 tested=list(range(43)) if full else sorted(changed)
 assert tested
 data=W[:];blocks=[];known={}
 def grab(i):
  if i in known:return known[i]
  S=F[i]
  if i in increments:
   R=increments[i]
   S=[c.zipadd(v,t) for v,t in zip(S,R)]
   shift=q.fields(R,k)[2]
  else:shift=[Poly([zero])]*90
  known[i]=(*fields(S,k),shift)
  return known[i]
 for i in tested:
  P,T,L,U=grab(i)
  J,G,B,V=grab(i+1)
  data+=c.gram(P,J,W,T,G)
  if i in changed:blocks.append((i,L+B,U+V))
 return data,blocks,tested

def check(v,k,j,stats,record,tested):
    cfg=c.cfg;bounds=c.bounds;enclose=c.enclose
    flat=[p for row in v for p in c.uniform(row)]
    assert len(flat)==33*(1+3*len(tested))
    packed=np.zeros(2*33*(1+3*43),dtype=np.float64)
    accepted=0
    def solve(x,y,depth):
        nonlocal accepted
        iv=x.union(y)
        packed[:2*len(flat)]=c.native_data(p(iv) for p in flat)
        data=packed
        for mode in range(accepted,len(bounds)):
            if mode>accepted and depth<cfg["refine"]:break
            ct=np.zeros(6,dtype=np.int64)
            code=enclose(data.ctypes.data,bounds[mode].ctypes.data,min(10,4+depth),ct.ctypes.data)
            if not code:
                stats["ok"+str(mode)]+=int(ct[0])
                for tag,val in zip(["radial","temporal","projection","angular"],list(ct[1:4])+[depth]):
                    stats[tag]=max(stats[tag],int(val))
                accepted=mode
                return True
            else:
                if mode==accepted and depth>=cfg["refine"]:
                    stats["trouble"+str(ct[4])]+=1
        if depth>=cfg['depth_max']:
            record.append([j,k,float(x),float(y),tested[int(ct[4])] if 0<=ct[4]<len(tested) else -1,int(ct[5])])
            return False
        m=(x+y)/2
        return solve(x,m,depth+1) and solve(m,y,depth+1)
    return solve(-one,one,0),accepted

def worker(j):
 raw=q.panel(j)
 stats=Counter();bad=[];out=[]
 for k in todo[j]:
  requests=active.get((j,k),[])
  assert k!=101 or not requests
  data,blocks,tested=trajectory(raw,k,j,requests,A0[j,k]>levels[0])
  stats['gram_links']+=len(tested)
  ok,mode=check(data,k,j,stats,bad,tested)
  for i,control,shift in blocks:
   stats['links']+=1
   if fast(control,shift):stats['perturb']+=1
   elif not q.guard(control,stats):
    bad.append([j,k,'focal',i]);ok=False
  out.append([j,k,levels[mode] if ok else 0])
 return j,out,stats,bad

def main():
 global active,todo,levels,A0
 sector=int(sys.argv[4]);assert 0<=sector<4
 paths=sys.argv[5:]
 assert paths[0]=='compact-pulses.json' and len(paths)>1
 A0=first()
 levels=[92,93,94,95,96]
 plan=[]
 for path in paths:
  raw=Path(path).read_bytes()
  report('SOURCE',file=path,sha=hashlib.sha256(raw).hexdigest())
  plan.extend(json.loads(raw,parse_float=str))
 active=indices(plan)
 assert set(active)==supports(paths)
 changed=supports(paths[1:])
 todo={}
 count=0
 # Regroup by residue modulo four to distribute difficult patches.
 for j in range(sector,240,4):
  cells=[k for k in range(102) if A0[j,k]>levels[0] or (j,k) in changed]
  if cells:todo[j]=cells;count+=len(cells)
 report('TASK',sector=sector,cells=count,angles=len(todo),changed=len(changed))
 q.initialize(json.loads(Path(sys.argv[2]).read_text()))
 setup()
 c.cfg.update(refine=6,depth_max=11)
 c.bounds=[c.native_data([A(p)/1000000,zero]) for p in levels]
 bad=[];stats=Counter();out=[]
 with mp.get_context('fork').Pool(4) as pool:
  for j,rows,s,trouble in pool.imap_unordered(worker,sorted(todo,key=lambda p:-len(todo[p]))):
   for key in ('angular','radial','temporal','focal_angle','focal_radial','focal_time'):
    stats[key]=max(stats[key],s.pop(key,0))
   stats.update(s);out+=rows;bad+=trouble
   report('PART',j=j,done=len(out),failed=len(bad),elapsed=time.monotonic()-start)
 assert sorted((j,k) for j,k,e in out)==[(j,k) for j in sorted(todo) for k in todo[j]]
 assert len(out)==count
 for j,k,e in out:A0[j,k]=e
 result={p:e for p,e in A0.items() if p[0]%4==sector}
 assert len(result)==6120
 data=json.dumps(sorted((j,k,e) for (j,k),e in result.items()),separators=(',',':')).encode()
 Path('checked-%d.json'%sector).write_bytes(data)
 report('RESULT',sector=sector,summary=summary(result),counts=stats,
        top=sum(e>levels[0] or not e for e in result.values()),bad=len(bad),elapsed=time.monotonic()-start)
 for row in bad[:20]:report('UNRESOLVED',record=row)
 for j,k,e in sorted(out,key=lambda r:-r[2])[:30]:
  if e>levels[0]:report('HIGH',j=j,k=k,ceiling=e)
if __name__=='__main__':main()
