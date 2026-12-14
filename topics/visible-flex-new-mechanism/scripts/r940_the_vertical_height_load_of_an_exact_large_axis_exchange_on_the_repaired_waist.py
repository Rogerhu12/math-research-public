"""Bound the necessary cubic coefficient of a Fermi height variation
and produce admissible turning envelopes for comparison.
"""
import json,hashlib,time
from pathlib import Path
from flint import arb as A,ctx
ctx.prec=116
def get(name,digest):
 b=Path(name).read_bytes()
 assert hashlib.sha256(b).hexdigest()==digest
 return json.loads(b)
def interval(pair):
 return A(pair[0]).union(A(pair[1]))

curves=get('wear.json','354a6d1f8a33085b087ca6a36312ce798fd44804496e76f134ba9b0f14702832')
panels=get('turn-envelope.json','7844f133695662740562d4b769d174dd2261d57b91011ea5c378217e88a50b64')['rows']
assert len(curves)==len(panels)==240
zero=A(0);half=A.pi()/2
T=[]
for j,record in enumerate(curves):
 assert j==record[0]
 length,load=map(interval,panels[j])
 transverse=-interval([record[1][1],record[2][1]])
 assert transverse>zero and length>zero and load>zero
 T.append((length,load,transverse**2))

def increasing_bound(A0,r,high):
 # Integral of the lower turning rate on each tail. high=True
 # takes a lower bound so as to majorize the feasible angle.
 z=half;tail=[z]
 for h,w,t in reversed(T):
  if high:k=max((r*w).lower(),(w/(t.upper()+A0).sqrt()).lower())
  else:k=max((r*w).upper(),(w/(t.lower()+A0).sqrt()).upper())
  z-=k
  tail.append(z)
 return tail[::-1]

def decreasing_bound(B0,r,high):
 # Integral of the upper turning rate on each prefix.
 z=zero;prefix=[z]
 for h,w,t in T:
  if high:
   d=t.lower()-B0
   k=(h/r).upper()
   if d>0:k=min(k,(w/d.sqrt()).upper())
  else:
   d=t.upper()-B0
   # Integral of min is not the min of the integrals.
   # Use the pointwise lower curvature bound on this panel.
   k=(h/r).lower()
   if not d<=0:
    load=-A(curves[len(prefix)-1][2][2])
    assert load>0
    k=min(k,(h*load/d.upper().sqrt()).lower())
  z+=k
  prefix.append(z)
 return prefix

def score(prefix,tail,high):
 price=zero
 for j,(h,w,t) in enumerate(T):
  i=j+int(high)
  if high:z=min(prefix[i].upper(),tail[i].upper(),half.upper())
  else:z=max(zero,min(prefix[i].lower(),tail[i].lower()))
  # sin(theta)-cos(theta) increases on the indicated interval.
  assert -A('.01')<z<A('1.59')
  price+=h*(z.sin()-z.cos())
 return price.upper() if high else price.lower()

def verify(r,goal,high):
 # A>=0, B>=0, change in the squared transverse curvature in [-B,A].
 # 0.01 steps. For an upper test the continuous A may be rounded up
 # and B can use the largest already rejected value in each row.
 N=100;top=1130;total=2100
 peak=zero;witness=None;rows=[]
 table={}
 def run(m,p,tail):
  if p not in table:table[p]=decreasing_bound(A(p)/N,r,high)
  return score(table[p],tail,high)
 for m in range(top+1):
  tail=increasing_bound(A(m)/N,r,high)
  if high:
   # Try to exclude B up to one point below previous best cost.
   p=min(930,total-m)
   if p<0:break
   y=run(m,p,tail)
   if not y<goal:
    low=-1;end=p
    while end>low+1:
     i=(end+low)//2
     if run(m,i,tail)<goal:low=i
     else:end=i
    p=low
    total=min(total,p+m)
    if p>=0:y=run(m,p,tail)
   if p>=0:
    assert y<goal
    peak=max(peak,y.upper())
   rows.append([m,p,str(y)])
  else:
   if m==0:continue
   p=min(930,total-m-1)
   if p<1:break
   y=run(m,p,tail)
   if y>goal:
    lo=0;hi=p
    while hi>lo+1:
     i=(hi+lo)//2
     if run(m,i,tail)>goal:hi=i
     else:lo=i
    value=run(m,hi,tail)
    assert value>goal
    total=hi+m;witness=[m,hi,str(value)]
 if high:
  assert 0<total<2000
  assert len(rows)>min(total,top)
  assert all(p>=min(930,total-j) for j,p,x in rows if j<=total)
  result=dict(radius=str(r),target=str(goal),excluded=(total-1)/N,upper=str(peak),rows=len(rows))
 else:
  assert witness
  result=dict(radius=str(r),target=str(goal),attained=total/N,witness=witness)
 print('PRICE',json.dumps(result),flush=True)
 return [result,rows]

if __name__=='__main__':
 start=time.monotonic()
 data=[]
 for rad,goal,high in [('.298645','.896',True),('.303','.896',False),
                       ('.298645','.820',True),('.303','.820',False),
                       ('.298645','1.0',True),('.303','1.0',False)]:
  data.append(verify(A(rad),A(goal),high))
 raw=json.dumps(data,separators=(',',':')).encode()
 Path('height-load.json').write_bytes(raw)
 print('SAVE',json.dumps(dict(sha=hashlib.sha256(raw).hexdigest(),elapsed=time.monotonic()-start)))
