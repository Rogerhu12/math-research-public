"""Reach-constrained extremal turning on the actual repaired waist.
Use simultaneous arc-length and negative-curvature integration.
"""
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 sys,A,one,zero,Counter,c,q,report,panel,curves,initialize,mp,time,start,Path,json,hashlib)

def test(j):
 _,aff,cub,_=curves(panel(j),0,j)
 H=cub[-1][-1]
 a,b=[r[0].derivative() for r in H[:2]]
 U,V=[r[0]-2*r[1]+r[2] for r in H[:2]]
 Z=H[2][1]-H[2][0]
 M=a*a+b*b;P=a*b.derivative()-b*a.derivative();Q=a*V-b*U
 def info(x):
  m=M(x);p=P(x);z=Z(x)
  assert m>0 and p>0 and abs(z)>0
  tang=p/(q.scale*m*m.sqrt())
  cross=4*Q(x)/(5*q.scale*z*z*m.sqrt())
  return [tang,cross,tang*cross]
 sample=info(zero)
 assert abs(sample[1])>0
 z0,z1=[list(map(str,info(t))) for t in (-one,one)]
 lo=[A(10)]*3;hi=[A(-10)]*3
 ds=zero;pay=zero
 for i in range(256):
  y=(A(2*i-255)+c.unit)/256
  z=info(y)
  w=q.scale*M(y).sqrt()/128
  assert z[2]<0
  ds+=w;pay-=z[2]*w
  lo=[min(a,b.lower()) for a,b in zip(lo,z)]
  hi=[max(a,b.upper()) for a,b in zip(hi,z)]
 return [j,[str(ds.lower()),str(ds.upper())],[str(pay.lower()),str(pay.upper())]]


def enclose(rows,r):
 half=A.pi()/2
 L=sum((x[0] for x in rows),zero)
 J=sum((x[1] for x in rows),zero)
 assert r*J<half<L/r
 s=u=x=y=zero
 def theta(s,u):
  a=s/r;b=half-r*(J-u)
  left=min(a.lower(),b.lower())
  right=min(a.upper(),b.upper())
  return (left+right+c.unit*(right-left))/2
 for ds,dj in rows:
  a=theta(s,u);s+=ds;u+=dj
  b=theta(s,u)
  z=(a.lower()+b.upper()+c.unit*(b.upper()-a.lower()))/2
  x+=ds*z.sin()
  y+=ds*z.cos()
 assert x>y
 return [x,y,x-y]

def main():
 initialize(sys.argv[4])
 with mp.get_context('fork').Pool(4) as pool:
  out=list(pool.imap(test,range(240)))
 assert [j for j,s,g in out]==list(range(240))
 def restore(pair):
  a,b=map(A,pair)
  return (a+b+c.unit*(b-a))/2
 rows=[(restore(s),restore(g)) for j,s,g in out]
 def band(x):return [str(x.lower()),str(x.upper())]
 L=sum((x[0] for x in rows),zero)
 J=sum((x[1] for x in rows),zero)
 report('LENGTH',arc=band(L),amount=band(J))
 B={}
 for length in ['.298645','.298646055','.298749','.299','.300','.302','.303','.304','.310','.315','.32','.33','.34','.35','.36','.37','.38','.39','.40']:
  r=A(length)
  x,y,amplitude=enclose(rows,r)
  B[length]=list(map(band,(x,y,amplitude)))
  report('REACH',value=length,x=band(x),y=band(y),difference=band(amplitude),
     limit=band((L-(A.pi()/2-1)*r+A('.005'))*A('.60')))
 raw=json.dumps(dict(rows=[[band(s),band(g)] for s,g in rows],extreme=B)).encode()
 Path('turn-envelope.json').write_bytes(raw)
 report('SAVE',sha=hashlib.sha256(raw).hexdigest())
if __name__=='__main__':main()