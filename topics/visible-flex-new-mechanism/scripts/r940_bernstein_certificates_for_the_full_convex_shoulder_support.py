"""Directed admissibility of every R940 shoulder in a fixed angular/meridional support dictionary."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
from r894_certified_mass_energy_on_registered_tangent_boxes import wave

N=8
FOURIER=((0,'cos'),(1,'cos'),(1,'sin'),(2,'cos'),(2,'sin'),(3,'cos'),(3,'sin'))
LABELS=tuple((i,k,name) for i in range(3,N) for k,name in FOURIER)
SCALE=1<<64


def elevate(a,n):
    while len(a)<n+1:
        d=len(a)
        a=[a[0]]+[(j*a[j-1]+(d-j)*a[j])/d for j in range(1,d)]+[a[-1]]
    return a


def multiply(a,b):
    l=len(a)-1;m=len(b)-1
    return [sum(Q(comb(l,i)*comb(m,j-i),comb(l+m,j))*a[i]*b[j-i]
                for i in range(max(0,j-m),min(l,j)+1)) for j in range(l+m+1)]


def diff(a):
    return [(len(a)-1)*(b-c) for c,b in zip(a[:-1],a[1:],strict=True)]


def half(a):
    left=[a[0]];right=[a[-1]]
    while len(a)>1:
        a=[(v+w)/2 for v,w in zip(a[:-1],a[1:],strict=True)]
        left.append(a[0]);right.append(a[-1])
    return left,right[::-1]


def polys(co):
    originals={(1,'cos'):Q(11,20),(2,'cos'):Q(1,160),
               (3,'cos'):Q(1,320),(3,'sin'):Q(1,320)}
    l=[Q(j,35)-Q(j==7,5) for j in range(8)]
    geometry=[[],[],[]]
    for k,f in FOURIER:
        a=[(Q(35,100)+Q(64*i,3300) if k==0 else 0)
            +originals.get((k,f),Q(0))*Q(max(i-2,0),31) for i in range(34)]
        extra=[Q(0) for _ in range(N+1)]
        for i in range(3,N):
            extra[i]=Q.from_float(float(co[LABELS.index((i,k,f))]))
        a=[x+y for x,y in zip(a,elevate(extra,33),strict=True)]
        p=diff(a);z=multiply(l,diff(p))
        geometry[0].append([(1-k*k)*v for v in a])
        geometry[1].append(p)
        geometry[2].append([x-y for x,y in zip(elevate(p,len(z)-1),z,strict=True)])
    return geometry


def scaled(a):
    v=a*SCALE
    return v.numerator//v.denominator,-((-v.numerator)//v.denominator)


@lru_cache(maxsize=1024)
def angles(j,count):
    out=[]
    for k,name in FOURIER:
        if k==0:out.append((SCALE,SCALE));continue
        box=wave(Q(j,count),Q(j+1,count),k)[int(name=='sin')]
        out.append((scaled(box.lo)[0],scaled(box.hi)[1]))
    return out


def check(co):
    best=[None]*3;visited=0;unresolved=[]
    def run(pol,a,b,depth,index):
        nonlocal visited
        waves=list(zip(*pol,strict=True))
        scaled_rows=[[scaled(v) for v in row] for row in waves]
        for angle_count in (16,64):
            worst=None
            for j in range(angle_count):
                w=angles(j,angle_count)
                for k,row in enumerate(scaled_rows):
                    bound=sum(min(aa*bb for aa in y for bb in x) for y,x in zip(row,w,strict=True))
                    if worst is None or bound<worst[0]:worst=(bound,j,k)
            visited+=angle_count*len(scaled_rows)
            if worst[0]>0:
                if best[index] is None or worst[0]<best[index][0]:
                    best[index]=(worst[0],str(a),str(b),worst[1],angle_count,worst[2])
                return
        if depth>=4:
            unresolved.append((index,str(a),str(b),worst[1],angle_count,worst[2],str(Q(worst[0],SCALE**2))))
            return
        pairs=[half(z) for z in pol];m=(a+b)/2
        run([x[0] for x in pairs],a,m,depth+1,index)
        run([x[1] for x in pairs],m,b,depth+1,index)
    for i,p in enumerate(polys(co)):run(p,Q(0),Q(1),0,i)
    return dict(covered=not unresolved,scalar_tests=visited,
        smallest_certified=[[str(Q(v[0],SCALE**2)),*v[1:]] if v else None for v in best],
        unresolved=unresolved)
