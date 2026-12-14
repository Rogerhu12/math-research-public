"""Signed principal curvatures, including both mirror-axis labels.
Use only the physical middle, whose waist is untouched by its repair.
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
 for i in range(256):
  y=(A(2*i-255)+c.unit)/256
  z=info(y)
  lo=[min(a,b.lower()) for a,b in zip(lo,z)]
  hi=[max(a,b.upper()) for a,b in zip(hi,z)]
 return [j,list(map(str,lo)),list(map(str,hi)),list(map(str,sample)),z0,z1]

def main():
 initialize(sys.argv[4]);data=[]
 with mp.get_context('fork').Pool(4) as pool:
  for j,row in enumerate(pool.imap(test,range(240))):
   assert j==row[0]
   data.append(row)
   if j%40==39:report('PART',num=j+1,elapsed=time.monotonic()-start)
 for i in range(3):
  at=min(data,key=lambda a:float(A(a[1][i])))
  top=max(data,key=lambda a:float(A(a[2][i])))
  report('SIGNED',i=i,low=[at[0],at[1][i]],high=[top[0],top[2][i]],
         zero=sum(not (A(a[2][i])<0 or A(a[1][i])>0) for a in data),
         positive=[a[0] for a in data if A(a[3][i])>0][:18],sign=sum(A(a[3][i])>0 for a in data),
         first=data[0][4][i],last=data[-1][5][i])
 raw=json.dumps(data).encode()
 Path('wear.json').write_bytes(raw)
 report('SAVE',sha=hashlib.sha256(raw).hexdigest())
if __name__=='__main__':main()
