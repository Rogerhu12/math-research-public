"""Check noncharacteristic coordinates for the actual full pressure
region on the forty-span family and on the seven-patch movie.
Use the unscaled physical determinant, both original halves and
all temporal and spatial parameters through the old interval reader.
"""
import r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds as d
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 m,s,g,c,q,sys,Path,A,one,zero,panel,curves,Counter,report,json,hashlib,np,mp,time,start)
Poly=m.Poly
unit=None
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

def modified(raw,k,j):
    T,aff,cub,B=curves(raw,k,j)
    if not kl<=k<kr:return T,aff,cub,B
    side=int(j>=120)
    i=239-j if side else j
    if not left<=i<right:return T,aff,cub,B
    h=field(i,k,side)
    for (sgn,t),x in zip(physical_vertices,physical_coefficients):
        if sgn!=side:continue
        assert 1<=t<=70
        for axis in range(3):
            a,b=[A(int(p))/10000000000 for p in x[:,axis]]
            if a==0 and b==0:continue
            Y=[v*a+w*b for v,w in zip(*h)]
            B[t][axis]=c.zipadd(B[t][axis],Y)
            if t<=43:aff[t][axis]=c.zipadd(aff[t][axis],Y)
            for link in (t-1,t):
                if link<43:continue
                for v in range(4):
                    z=A(v if link==t-1 else 3-v)/3
                    E=cub[link-43][v]
                    E[axis]=c.zipadd(E[axis],[f*z for f in Y])
    return T,aff,cub,B



def hull(data):
 a=data[0]
 for b in data[1:]:a=a.union(b)
 return a
def vectors(X):
 k=76
 h=(mesh[k+1]-mesh[k])*c.cfg["L"]
 U=[c.grad(row,h) for row in X]
 ang=lambda row:[p.derivative()*(one/(c.cfg['h']*c.cfg['C'])) for p in row]
 V=[ang(row) for row in X]
 W=[c.grad(row,h) for row in U]
 Y=[ang(row) for row in U]
 Z=[ang(row) for row in V]
 return U+V+W+Y+Z

def restrict(row,a,b):
 # Restrict a Bernstein polynomial to the closed subinterval.
 n=len(row)-1
 if a==zero and b==one:return row
 mid=lambda t,q:[(one-t)*v+t*w for v,w in zip(q,q[1:])]
 result=[]
 for j in range(n+1):
  z=row
  for _ in range(j):z=mid(b,z)
  for _ in range(n-j):z=mid(a,z)
  result.append(z[0])
 return result

def spatial(field,i,N):
 return [hull(restrict([p(unit) for p in row],A(i)/N,A(i+1)/N)) for row in field]
def curvature(tensors):
 X=[hull(z) for z in zip(*tensors)]
 a,b,c,d,e,f=X[:6]
 N=[b*f-c*e,c*d-a*f,a*e-b*d]
 return [sum(u*v for u,v in zip(N,X[i:i+3])) for i in range(6,15,3)]
def full(data,j,N):
 V,a,b,_=data
 v=[spatial(vectors(X),j,N) for X in a]
 links=[[x,y] for x,y in zip(v,v[1:])]
 for row in b:links.append([spatial(vectors(X),j,N) for X in row])
 assert len(links)==71
 return [curvature(link) for link in links]

def worker(task):
 global unit
 actual,j=task
 raw=panel(j)
 C=(modified if actual else curves)(raw,76,j)
 final=[]
 F,a,b,_=C
 opts=[(1,0),(0,1),(1,1),(1,-1),(1,2),(1,-2),(2,1),(2,-1),(1,4),(1,-4),(4,1),(4,-1)]
 for t,X in [(0,a[0]),(43,a[43]),(45,b[2][0]),(71,b[-1][-1])]:
  q=vectors(X)
  stats=[]
  for r in (zero,one/2,one):
   row=[]
   for z in (-one,zero,one):
    pos=[hull(restrict([p(z) for p in d],r,r)) for d in q]
    row.append([round(float(u.mid()),5) for u in curvature([pos])])
   stats.append(row)
  report('PROBE',patched=actual,j=j,t=t,low=min(min(v[0] for v in x) for x in stats),
         high=max(max(v[0] for v in x) for x in stats),
         mid=stats[1][1],first=stats[0][1],last=stats[-1][1])
 for angular,N in [(5,12)]:
  blocks=[]
  for n in range(angular):
   unit=A(2*n+1-angular)/angular+c.unit/angular
   blocks.extend(full(C,i,N) for i in range(N))
  rows=[[hull(list(v)) for v in zip(*group)] for group in zip(*blocks)]
  limits=[[float(y.lower()),float(y.upper())] for y in map(hull,map(list,zip(*rows)))]
  axes=[[i for i,(u,v,w) in enumerate(rows) if not(abs(u*r*r+2*r*s*v+w*s*s)>A('.00001'))] for r,s in opts]
  missed=sorted(set.intersection(*map(set,axes)))
  report('SHAPE',patched=actual,j=j,n=N,limits=limits,bad=[len(v) for v in axes],
         missed=missed,elapsed=time.monotonic()-start)
  final.append((N,limits,axes))
 return (actual,j,final)

def main():
 global mesh,kl,ka,kb,kr,ctr,width,left,right,center
 global physical_vertices,physical_coefficients
 d.initialize(sys.argv[4])
 mesh=c.cfg['mesh']
 kl,ka,kb,kr=73,76,77,79
 ctr,width,left,right=111,4,105,117
 center=A('.27443')
 physical_vertices,physical_coefficients=zip(*json.loads(Path('chosen-111.json').read_text()))
 physical_coefficients=np.asarray(physical_coefficients,dtype='int64')
 assert len(set(tuple(v) for v in physical_vertices))==len(physical_vertices)
 assert physical_coefficients.shape[1:]==(2,3)
 tasks=[(False,j) for j in (109,110,111,128,129,130)]+[(True,j) for j in (111,128)]
 with mp.get_context('fork').Pool(4) as pool:
  R=pool.map(worker,tasks)
 raw=json.dumps(R,sort_keys=True).encode()
 Path('physical-direction.json').write_bytes(raw)
 report('DONE',blocks=len(R),sha256=hashlib.sha256(raw).hexdigest(),elapsed=time.monotonic()-start)
if __name__=='__main__':main()
