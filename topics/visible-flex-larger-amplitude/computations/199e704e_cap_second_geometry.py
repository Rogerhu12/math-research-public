"""Exact radial polynomial bounds and Cartan-defect transport for R1355 curvature."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import json,hashlib,sys

def add(*xs):
 out=[F(0)]*max(map(len,xs))
 for p in xs:
  for i,v in enumerate(p):out[i]+=v
 return out

def sc(p,c):return [v*c for v in p]
def mul(p,q):
 a=[F(0)]*(len(p)+len(q)-1)
 for i,v in enumerate(p):
  for j,w in enumerate(q):a[i+j]+=v*w
 return a

def der(p):return [i*p[i] for i in range(1,len(p))] or [F(0)]
def power(p,n):
 a=[F(1)]
 for _ in range(n):a=mul(a,p)
 return a

def bern(p):
 n=len(p)-1
 return [sum((p[k]*F(comb(j,k),comb(n,k)) for k in range(j+1)),F(0)) for j in range(n+1)]
def mag(p):return max(map(abs,bern(p)))
def read(p):return json.loads(Path(p).read_bytes())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def up(x,n=10**18):return -(-(x*n).numerator//(x*n).denominator)
WINS=[(50,250),(100,280),(100,280),(18,100),(150,285),(200,285),(30,160),(65,220),(45,120),(120,200),(200,250),(30,70),(240,285)]

def metric(lo,hi,R,W,co):
 r=[lo,hi-lo];r2=power(sc(r,1/R),2)
 w0=sc(mul(r,add([F(1)],sc(r2,F(-2,3)),sc(mul(r2,r2),F(1,5)))),F(15,8)*W/R)
 w=w0
 for k,(a,b) in enumerate(WINS):
  a,b=F(a,1000),F(b,1000)
  if lo>=b or hi<=a:continue
  assert a<=lo<hi<=b,('metric window crosses radial cell',lo,hi,a,b)
  t=[(lo-a)/(b-a),(hi-lo)/(b-a)];v=mul(t,add([F(1)],sc(t,-1)));bump=sc(power(v,3),64)
  w=add(w,sc(mul(w0,bump),-co[k]) if k==1 else sc(bump,co[k]))
 wb=mag(w);wpb=mag(sc(der(w),1/(hi-lo)))
 return wb*wb,2*wb*wpb

def height_polys(left,right,h):
 rows=[]
 for col in range(len(left[0])):
  z,v,j=(F(x[col]) for x in left);Z,V,J=(F(x[col]) for x in right)
  b=h*v;c=h*h*j/2;D=Z-z-b-c;S=h*V-b-2*c;A=h*h*J-2*c
  rows.append([z,b,c,10*D-4*S+A/2,-15*D+7*S-A,6*D-3*S+A/2])
 return rows

def build(field,raw,geo,rows,direct):
 w,raw,g,rs,di=map(read,(field,raw,geo,rows,direct))
 assert sha(field)==di['field'] and sha(rows)==di['rows']
 r=[F(*x) for x in w['radial']];R,W=[F(float.fromhex(raw[k])) for k in ('R_hex','W_hex')];co=[F(float.fromhex(x)) for x in g['coefficients_hex']]
 assert len(rs)==len(r)-1==727 and len(co)==13
 G=F(int(di['gradient_upper_scaled']),int(di['scale']));assert G<F(95,1000)
 Vlow=1-2*G*G;ell=F(99,100);nz=F(98,100);speed=F(1003,1000)
 assert (1-G*G)>=ell*ell and Vlow/F(1005,1000)>nz*nz and Vlow**3>F(20,21)**2
 cells=[]
 for i,(lo,hi) in enumerate(zip(r,r[1:])):
  h=hi-lo;rr=[lo,h];ps=height_polys(w['jets'][i],w['jets'][i+1],h)
  d=[sc(der(p),1/h) for p in ps];dd=[sc(der(v),1/h) for v in d]
  sv=sum(map(mag,d));av=sum(map(mag,dd));st=sum(2*k*mag(v) for k,v in enumerate(d))
  tau=sum(2*k*mag(p) for k,p in enumerate(ps))/lo
  tt=sum((2*k)**2*mag(p) for k,p in enumerate(ps))/lo
  mixed=sum(2*k*mag(add(mul(rr,v),sc(p,-1))) for k,(p,v) in enumerate(zip(ps,d)))/lo**2
  tang=sum(mag(add(mul(rr,v),sc(p,-(2*k)**2))) for k,(p,v) in enumerate(zip(ps,d)))/lo**2
  w2,ep=metric(lo,hi,R,W,co)
  assert w2<F(5,1000)
  A=av+ep*sv/2;B=mixed;C=tang+w2*sv/lo
  base=max(A+B,B+C)/nz
  vtheta=2*sv*st+2*(1+w2)*tau*tt
  # |c_theta-omega_r|=r |F|/V^(3/2), angular degree of F <=192.
  f=F(rs[i][1])*F(21,20);fq=f*(192+F(3,2)*vtheta/Vlow)
  assert rs[i][0]==i and rs[i][2]>0
  cells.append(dict(lo=lo,hi=min(hi,R),h=min(hi,R)-lo,base=base,f=f,fq=fq,ep=ep,
    Wtheta=1+(G+G/F(99,100))* (st+G)/ell,st=st,tau=tau,A=A,B=B,C=C))
  if i%150==0:print(json.dumps({'radial_cell':i,'base_bound_display':float(base)}),flush=True)
 return cells,R,G

def transport(cells,eta,etatheta,D,Dtheta,reverse=False):
 speed=F(1003,1000);results=[]
 for c in (list(reversed(cells)) if reverse else cells):
  lo,hi,h=c['lo'],c['hi'],c['h'];f,fq=c['f'],c['fq']
  inc=f*(lo*h+h*h/2);incq=fq*(lo*h+h*h/2)
  if reverse:
   integ=eta*h+f*(hi*h*h/2-h**3/6)
   integq=etatheta*h+fq*(hi*h*h/2-h**3/6)
  else:
   integ=eta*h+f*(lo*h*h/2+h**3/6)
   integq=etatheta*h+fq*(lo*h*h/2+h**3/6)
  eta+=inc;etatheta+=incq
  wt=c['Wtheta']+speed*eta
  D+=speed*integ;Dtheta+=wt*integ+speed*integq
  off=(speed*eta+D/lo)/lo;qq=(hi*eta+Dtheta)/lo**2
  results.append(dict(eta=eta,etatheta=etatheta,D=D,Dtheta=Dtheta,error=off+qq))
 if reverse:results.reverse()
 return results

def cartesian_bound(terms,a):
 p=read(terms);q=[]
 for dx,dy in ((2,0),(1,1),(0,2)):
  b=F(0)
  for axis in p:
   acc={}
   for i,j,x in axis:
    if i<dx or j<dy:continue
    v=F(x)
    for k in range(dx):v*=i-k
    for k in range(dy):v*=j-k
    key=(i-dx,j-dy);acc[key]=acc.get(key,F(0))+v
   b+=sum(abs(v)*a**(i+j) for (i,j),v in acc.items())
  q.append(b)
 return max(q[0]+q[1],q[1]+q[2])

def main(field,terms,proof,direct,rows,sw,raw,geo):
 a=read(proof);ss=read(sw);assert ss['disk']==sha(proof) and a['continuous_guard']==sha(direct) and a['seam']['files'][2]==sha(terms) and a['seam']['files'][3]==sha(raw)
 cells,R,G=build(field,raw,geo,rows,direct)
 e0=F(a['seam']['root_turn_ceil_at_1e24'],10**24);D0=F(a['seam']['root_position_ceil_at_1e24'],10**24)
 inner=transport(cells,e0,128*e0,D0,128*D0)
 u=ss['upper_at_1e18'];outer=transport(cells,F(u['outer_turn'],10**18),F(0),F(0),F(0),True)
 eps=F(a['global']['whole_cap_spectral_upper_at_1e20'],10**20);epssw=F(u['whole_switched_gram'],10**18)
 phase=F(u['phase_misalignment'],10**18);pos=F(u['R_position_alignment'],10**18)+F(1003,1000)*(R-F(6,100))*phase
 first=F(15,8)/F(21,100);second=F(6)/F(21,100)**2
 vals=[]
 for cell,ii,oo in zip(cells,inner,outer):
  lo,hi=cell['lo'],cell['hi'];err=ii['error']
  if hi>F(6,100) and lo<F(27,100):
   off=first*(hi*phase+ii['D']+oo['D'])/lo
   rr=2*first*F(1003,1000)*phase+(second+cell['ep']*first/2)*pos
   qq=first*pos/lo
   err=max(ii['error'],oo['error'])+off+max(rr,qq)
  elif lo>=F(27,100):err=oo['error']
  vals.append((cell['base']+err)/(1-epssw))
 center=cartesian_bound(terms,F(9,500))
 # R1350's exact Wiener seam de obeys de <= its outward-rounded Gram bound /2.
 # Differentiating the three degree-5 Hermite polynomials twice costs at most 600/h.
 seam_de=F(a['seam']['upper_ceil_at_1e20'],2*10**20)
 core=(center+F(600)*seam_de/F(9,1000))/(1-eps)
 maximum=max([core,*vals]);assert maximum<F(7,10),'Cap curvature bound unresolved';peak=max(range(len(vals)),key=vals.__getitem__)
 result={'field':sha(field),'raw':sha(raw),'geometry':sha(geo),'terms':sha(terms),'disk_receipt':sha(proof),'switch_receipt':sha(sw),'cells':len(cells),'scale':'1000000000000000000','upper_at_1e18':{'cartesian_polynomial':up(center),'central_sewn_disk':up(core),'annulus_with_switch':up(max(vals)),'whole_switched_cap_curvature':up(maximum),'max_abs_Eprime':up(max(v['ep'] for v in cells))},'peak_radial_cell':peak,'peak_radial_interval':[[x.numerator,x.denominator] for x in (cells[peak]['lo'],cells[peak]['hi'])], 'display':{'whole':float(maximum),'core':float(core),'annulus':float(max(vals))}}
 print(json.dumps(result,separators=(',',':')),flush=True)
 return result
if __name__=='__main__':main(*sys.argv[1:])
