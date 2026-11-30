"""Verify the exact decimal ASCII facets form an embedded torus by its two physical angle coordinates."""
import argparse,hashlib,json
from decimal import Decimal
from pathlib import Path

def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])

def verify(path):
    lines=path.read_text().splitlines();raw=[tuple(Decimal(w) for w in l.split()[1:]) for l in lines if l.startswith('vertex ')]
    exp=max(-x.as_tuple().exponent for p in raw for x in p);raise10=10**exp
    def whole(x):
        tup=x.as_tuple();v=0
        for digit in tup.digits:v=10*v+digit
        return (-1 if tup.sign else 1)*v*10**(tup.exponent+exp)
    vs=[tuple(whole(x) for x in v) for v in raw];assert len(vs)%3==0
    D=raise10;axis=69*D;den=80;w=(3,4,12);O=(207*D,276*D,0);hits=0;edge={};vertices=set(vs);links={x:{} for x in vertices}
    for i in range(0,len(vs),3):
        pts=vs[i:i+3];a,b,c=pts;n=cross(sub(b,a),sub(c,a));p=dot(n,a)
        assert n!=(0,0,0)
        for x,y in ((a,b),(b,c),(c,a)):
            if (x,y) in edge:raise ValueError('repeated oriented edge')
            edge[x,y]=1
        for x,y,z in ((a,b,c),(b,c,a),(c,a,b)):
            if y in links[x]:raise ArithmeticError('broken oriented vertex link')
            links[x][y]=z
        xy=lambda x:x[:2]
        base=xy(a);proj=min(dot(base,xy(x)) for x in pts);top=max(dot(xy(n),xy(x)) for x in pts)
        # rho>=proj/|base| and rho<=max|vertex_xy| over this facet.
        if proj<=0:raise ArithmeticError('unresolved horizontal half-plane')
        if top>=0:
            if p<=0 or (den*p*proj)**2<=(axis*top)**2*dot(base,base):raise ArithmeticError('facet upper normal cone')
        elif p<0:
            r2=max(dot(xy(x),xy(x)) for x in pts)
            if (axis*top)**2<=(den*p)**2*r2:raise ArithmeticError('facet lower normal cone')
        # Unique regular two-angle label, represented by O/400+t*(3,4,12), t>0.
        det=dot(n,w);num=400*p-dot(n,O)
        if det==0:
            if num==0:raise ArithmeticError('ray in triangle plane')
            continue
        if num*det<=0:continue
        z=tuple(det*x+num*v for x,v in zip(O,w));sg=1 if det>0 else -1
        bars=[sg*dot(n,cross(sub(y,x),tuple(zj-400*det*xj for zj,xj in zip(z,x)))) for x,y in ((a,b),(b,c),(c,a))]
        if min(bars)>=0:
            if min(bars)==0:raise ArithmeticError('label on an edge')
            hits+=1
    if not all((b,a) in edge for a,b in edge):raise ArithmeticError('boundary or orientation mismatch')
    for x,link in links.items():
        first=next(iter(link));visited=set();y=first
        while y not in visited:
            visited.add(y);y=link[y]
        if y!=first or len(visited)!=len(link):raise ArithmeticError('disconnected vertex link')
    seen=set();stack=[next(iter(vertices))]
    while stack:
        v=stack.pop()
        if v in seen:continue
        seen.add(v);stack.extend(w for w in links[v] if w not in seen)
    if seen!=vertices:raise ValueError('disconnected actual mesh')
    chi=len(vertices)-len(edge)//2+len(vs)//3
    if hits!=1 or chi!=0:raise ArithmeticError(('wrong projection degree or topology',hits,chi))
    return dict(file=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),bytes=path.stat().st_size,
        exact_decimal_scale_exponent=exp,V=len(vertices),E=len(edge)//2,F=len(vs)//3,euler=chi,
        positive_facet_transversality=True,oriented_regular_ray_hits=hits)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+');o=p.parse_args()
    for path in o.files:print(json.dumps(verify(path)),flush=True)
