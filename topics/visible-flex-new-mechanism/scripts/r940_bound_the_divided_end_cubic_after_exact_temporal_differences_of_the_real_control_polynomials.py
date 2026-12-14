"""Enclose first and second derivatives of the full physical difference
from the common middle along the last cubic arc. Use the same four
radial spans, with both angular halves and both actual physical inputs.
"""
from r940_the_initial_physical_displacement_and_both_angular_halves_after_all_74_75_ppm_updates import restore
import r940_retain_every_material_level_while_reversing_one_positive_meridian_arc_of_the_physical_middle as r
from r940_retain_every_material_level_while_reversing_one_positive_meridian_arc_of_the_physical_middle import (
 A,one,zero,mp,Path,report,json,time,start,panel,q,c,curves,Poly,hashlib,dot3,jets)
old=r.old

def bound(cell):
 axis,k,source=cell
 j=[0,239][axis]
 f=curves if source==0 else old.position
 Y=f(panels[axis],k,j)[2][-1]
 # Time reversed control differences are multiplied by the actual
 # Bernstein weights in s from 0 at the physical middle to 1/128.
 Z=Y[-1]
 gap=A('.5')/128+A(0,.5)/128
 U=jets(k,Z)
 V=[]
 for weights in ((0,0,3,-3),(0,3,-6,3),(1,-3,3,-1)):
  diff=[[sum((weights[i]*Y[i][a][b] for i in range(4)),Poly([zero]))
          for b in range(6)] for a in range(3)]
  V.append(jets(k,diff))
 def norm(w):return sum((abs(t).upper()**2 for t in w),zero).sqrt().upper()
 def hess(T):
  return (norm(T[2])**2+2*norm(T[3])**2+norm(T[4])**2).sqrt().upper()
 top=[zero]*3;low=A(100.)
 count=0
 for p in range(16):
  y=(A(p)+A('.5')+A(0,.5))/8-1
  def angular(A0):
   return [[Poly([b(y) for b in series]) for series in row] for row in A0]
  G=angular(U)
  H=[angular(W) for W in V]
  for m in range(64):
   u=(A(m)+A('.5')+A(0,.5))/64
   a=[[v(u) for v in row] for row in G]
   b=[[(H[2][i][a](u)*gap+H[1][i][a](u))*gap+H[0][i][a](u) for a in range(3)] for i in range(5)]
   E=dot3(a[0],a[0]);F=dot3(a[0],a[1]);J=dot3(a[1],a[1])
   g=min(E.lower(),J.lower())-abs(F).upper()
   assert g>0
   low=min(low,g.lower())
   M1=((norm(b[0])**2+norm(b[1])**2)/g).sqrt()
   M2=hess(b)/g
   M0=(hess(a)+1)/g
   top=[max(x,y.upper()) for x,y in zip(top,[M1,M2,M0])]
   count+=1
 assert count==1024
 return [j,k,source,str(low),*map(str,top)]

def main():
 global panels
 r.ctx.prec=160
 restore()
 r.ctx.prec=max(150,r.ctx.prec)
 r.mesh=c.cfg['mesh']
 assert r.mesh[34]<A('.07043') and r.mesh[38]>A('.07595')
 panels=[panel(0),panel(239)]
 with mp.get_context('fork').Pool(4) as pool:
  details=pool.map(bound,[(a,k,t) for a in (0,1) for k in range(34,38) for t in (0,1)])
 for j,k,t,low,*stats in details:report('CLOCK',j=j,k=k,source=t,cells=1024,speed2=low,bounds=stats)
 data=json.dumps(details).encode()
 Path('clock-envelope.json').write_bytes(data)
 report('SAVE',sha=hashlib.sha256(data).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()