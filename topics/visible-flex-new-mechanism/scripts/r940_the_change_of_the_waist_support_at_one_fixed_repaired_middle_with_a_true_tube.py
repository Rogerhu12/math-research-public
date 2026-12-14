"""Oriented support tests at the original and repaired physical middle.
Select signed chord projections between pairs of true waist labels.
The full waist and its second derivatives are shared by both metrics.
"""
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 sys,A,one,zero,Counter,c,q,report,panel,curves,initialize,mp,time,start,Path,json,hashlib)

def piece(j):
 _,aff,cub,_=curves(panel(j),0,j)
 first=aff[0];mid=cub[-1][-1]
 U,W=[r[0].derivative() for r in mid[:2]]
 C,D=[r[0]-2*r[1]+r[2] for r in mid[:2]]
 p=U*W.derivative()-W*U.derivative()
 h=U*D-W*C
 m=U*U+W*W
 z=mid[2][1]-mid[2][0]
 assert j or (W(-one)>0 and first[1][0].derivative()(-one)>0)
 out=[]
 n=96
 for i in range(n):
  y=(A(2*i+1-n)+c.unit)/n
  M=m(y)
  assert M>0 and abs(z(y))>0
  ell=q.scale*M.sqrt()*2/n
  P=p(y);Q=h(y)
  K=4*P*Q/(5*M**2*z(y)**2*q.scale**2)
  a=(P>0)-(P<0)
  out.append((str(ell),a,str(K)))
 end=[[str(q.scale*row[0](sign)) for row in first[:2]] for sign in (-one,one)]
 return j,out,end

def test(data,R,mode):
 exact=mode==2
 alpha=zero;upper=[];turn=zero
 held=Counter()
 for j,(samples,P,Q) in enumerate(data):
  angles=[]
  for ell,a,K in samples:
   code=0
   if a<0:
    if K>0:code=1
    elif K<0 and (exact or (mode==1 and -2*K*R*R>one)):code=2
   val=one/R if not code else -R*abs(K) if mode else zero
   b=(ell*val).upper()
   angles.append((ell,alpha,max(zero,b),b))
   held[code]+=1
   alpha+=b
   turn+=ell.upper()/R
  if not turn<A.pi()/2:break
  upper.append((angles,P,Q))
 result=[]
 for i in range(-32,33):
  t=A(i)/50
  C=t.cos();S=t.sin()
  def project(P):return S*P[1]-C*P[0]
  cap=zero
  a=0
  base=project(upper[0][1])
  top=A(-2)
  for j,(angles,P,Q) in enumerate(upper):
   ok=True
   for ell,alpha,plus,b in angles:
    # The actual angle has magnitude <=pi/2. For negative t,
    # sin may rise to sin(-pi/2+t) on the other side of -pi/2.
    beta=(alpha+plus+t).upper()
    if not beta<A.pi()/2:ok=False;break
    u=beta.sin().upper()
    if i<0:u=max(u,(-C).upper())
    cap+=(ell*u).upper()
   if not ok:break
   curr=project(Q)-cap
   price=((curr-base)/2).lower()
   if price>top:
    top=price
    witness=dict(i=i,a=a,b=j+1,distance=str(price))
   if curr.upper()<base.lower():base=curr;a=j+1
  result.append((top,witness))
 v,info=max(result,key=lambda x:float(x[0]))
 report('TURN',R=str(R),mode=mode,held=held,best=info,straight=result[32][1],
         elapsed=time.monotonic()-start)
 return info

def main():
 initialize(sys.argv[4])
 data=[]
 with mp.get_context('fork').Pool(4) as pool:
  for j,row,ends in pool.imap(piece,range(84)):
   assert j==len(data)
   u,v=[[A(x) for x in p] for p in ends]
   if j:assert all(abs(x-y)<A('1e-12') for x,y in zip(data[-1][2],u))
   data.append(([(A(x),a,A(y)) for x,a,y in row],u,v))
   if j%12==11:report('LOADED',count=j+1,elapsed=time.monotonic()-start)
 answers=[test(data,A(R),m) for R in ('.298645','.299','.29') for m in (0,1,2)]
 raw=json.dumps(answers,sort_keys=True).encode()
 Path('wear.json').write_bytes(raw)
 report('SAVE',sha=hashlib.sha256(raw).hexdigest())
if __name__=='__main__':main()
