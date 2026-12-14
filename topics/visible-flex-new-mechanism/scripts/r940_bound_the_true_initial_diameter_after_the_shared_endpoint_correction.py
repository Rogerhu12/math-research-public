"""All material points of pose 0 after moving the shared endpoints.
The smooth polar terms are evaluated directly as interval remainders.
"""
import static_gram as g
from static_gram import (A,exact,one,zero,pi,unit,ctx,Poly,Matrix,comb,
  bycontrol,bernstein,angles,basis3,operators,full_panel)
from pathlib import Path
from collections import Counter
import hashlib,json,sys,math,time
import numpy as np
import multiprocessing as mp
ctx.prec=184
start=time.monotonic()
def report(tag,**kw):print(tag,json.dumps(kw,default=str),flush=True)
def load_source(cfg):
 def data(file,sha):
  p=Path(file)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
  return np.load(p,allow_pickle=False)
 item=cfg['sources'][0];parent=data(item['input'],item['sha'])
 base=data('annulus/local-0.npz','3e7fce7fd1abb83c3065e37bf6e2cb962da859c702f15807d951c482894f5def')
 history=[]
 for j,w in enumerate(cfg['past']+cfg['patch']):
  grid=dict(knots=sorted(set(cfg['knots']+w['add'])),angular=w['angular'])
  history.append((grid,base['level'+str(j)]))
 sites=sorted(set(v for gg,_ in history for v in gg['knots']))
 return parent,history,base['pole'],sites




def design(cfg,source,n,m):
 sites=source[-1]
 return dict(knots=sorted(set(cfg['knots'])|set(sites[::n])|{1}),angular=m)




def pin():
 p=Path("centers.npz")
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='d0bec19fb6bfd65a5d2e7aafb0ca20adecbf310afe9aaf84f5187e6c6f9da78c'
 old=np.load(p,allow_pickle=False)
 return old['weights'],old['polar_cartesian']



def reload_midpoints():
 w,v=pin()
 q=Path('principal.npy')
 assert hashlib.sha256(q.read_bytes()).hexdigest()=='05bf3c4f742320d7b9108e1d5da51333f7177b740ec40f97802db4062b9a0b68'
 z=np.load(q,allow_pickle=False)
 return w,v,z

def quarters():
 p=Path("quarters.npy")
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='00ccda230d9f7a4e04bb983ac7b1bccb5296a6fc575bdb308e56880ec3c79fbf'
 return np.load(p,allow_pickle=False)

def restore():
 global coarse_trace
 def read(path,sha):
  p=Path(path)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
  return np.load(p,allow_pickle=False)
 a=read('quartic-traces.npz','5d3cbb7fb7b7b0fe1fce11bc70c07f9d9413713f6538901113506911f76920bf')
 b=read('all-intervals.npz','509bd65b161499f8e6cadcf9f44971785a620d3576faea49268d983dfae2ed6a')
 c=read('endpoints.npz','9d8112513ce6c31ce4fa740825af3171d4ebaad517a9a7e9374db4832a571650')
 coarse_trace=dict(zip(a['ids'],a['coeff']))
 trace=dict(zip(b['ids'],b['coeff']))
 return trace,c



def controls(y):
 def num(a):return np.array([A(b) for b in a],dtype=object)
 # Quartic Bernstein coefficients recovered from the actual five nodes.
 U=[A(i)/4 for i in range(5)]
 T=Matrix([[comb(4,k)*u**k*(1-u)**(4-k) for k in range(5)] for u in U])
 B=(T.inv()*Matrix([list(q) for q in y])).tolist()
 return np.asarray(B,dtype=object)

def height_report(V,scale,n,ancient):
    ids=cfg['ids'][1:]+cfg['ids'][:1]
    Z={i:scale*v[n]+exact(ancient[0 if i==18 else 2+3*k]) for k,(i,v) in enumerate(zip(ids,V,strict=True))}
    order=[18,16,14,11,9,6,4,2,0]
    signed=[Z[i] for i in ids[:8]+ids]
    weights,first,second=reload_midpoints()
    q=quarters()
    trace,ends=restore()
    E={i:Z[i]+exact(ends['pose'+str(i)][-2 if i==18 else -3]) for i in ids}
    for j,(a,b) in enumerate(zip(order,order[1:])):
        y=sum(exact(x)*z for x,z in zip(weights[j],signed,strict=True))
        y+=exact(first[j][-3])+exact(second[j][-3])
        m=[(3*Z[a]+6*y-Z[b])/8+exact(q[j][0][-3]),y,(3*Z[b]+6*y-Z[a])/8+exact(q[j][1][-3])]
        for k in range(3):
            if j in coarse_trace:m[k]+=exact(coarse_trace[j][k][-3])
            m[k]+=exact(trace[j][k][-3])
        B=controls([[z] for z in [E[a]]+m+[E[b]]])[:,0]
        report('HEIGHT',j=j,lower=min(float(z) for z in B),above=all(z>A('1.34') for z in B),base=E[b])

def layer_setup(cfg,history,grid,terminal,scale):
    def weights(points):
        x=[A(str(v)) for v in points]
        t=[-v for v in x[3:0:-1]]+x+[2-v for v in x[-2:-5:-1]]
        grid=cfg['mesh']
        U=[A(2*i+1)/12 for i in range(6)]
        L=Matrix([[comb(5,j)*v**j*(1-v)**(5-j) for j in range(6)] for v in U]).inv()
        out=[]
        for i in range(len(grid)-1):
            z=cfg['fine'][i]
            k=points.index(z) if z in points else max(c for c,e in enumerate(points) if e<z)
            assert points[k]<=z and points[k+1]>=cfg['fine'][i+1]
            S=[]
            for v in U:
                w=basis3(grid[i]+(grid[i+1]-grid[i])*v,t,k)
                S.append([w.get(j,zero) for j in range(len(t)-4)])
            out.extend((L*Matrix(S)).tolist())
        return Matrix(out)

    layers=[]
    def append(grid,v,mats):
        knots=grid['knots'];m=grid['angular']
        R=weights(knots)
        coords=[]
        for B in mats:
            assert np.max(np.diff(B.indptr))<=1 and np.all(abs(B.data)==1.)
            M=(B@v).reshape(len(knots)+2,m+3)
            coords.append((R*Matrix([[exact(a)/scale for a in row] for row in M])).tolist())
        flat=[coords[a][i*6+r] for i in range(len(cfg['mesh'])-1) for a in range(3) for r in range(6)]
        layers.append((m,[{q:Matrix([row[q:q+4] for row in flat]) for q in range(m)}]))
    for G,X in history:
        r=G['knots'];m=G['angular']
        size=operators(r,m,True)[0].shape[1]
        B=operators(r,m,False);k=B[0].shape[1]
        assert len(X)==size+8*k
        append(G,X[size:size+k],B)
    B=operators(grid['knots'],grid['angular'],False)
    assert B[0].shape[1]+3==len(terminal)
    append(grid,terminal[:-3],B)
    return layers

def lift(v):
    if v<A('.58'):return zero
    if v>A('.91'):return one
    t=(v-A('.58'))/A('.33')
    return 10*t**3-15*t**4+6*t**5

def extra(u,v,c):
    r=L*(one-u.union(v))
    return lift(u).union(lift(v))*(pole[0]+(pole[1]+pole[2]*c)*r*r/2)

def price(rows,u,v,c,limit,depth,counts):
    H=extra(u,v,c)
    for i in range(6):
        x,y,z=rows[i],rows[6+i],rows[12+i]+H
        if not x*x+y*y+z*z < radius2:break
    else:
        counts['ok']+=1
        counts['radial']=max(counts['radial'],depth)
        return True
    if depth>=limit:return False
    left=[];right=[]
    for n in range(0,18,6):
        a=rows[n:n+6]
        l=[];r=[]
        while a:
            l.append(a[0]);r.append(a[-1])
            a=[(x+y)/2 for x,y in zip(a,a[1:])]
        left+=l;right+=r[::-1]
    w=(u+v)/2
    return price(left,u,w,c,limit,depth+1,counts) and price(right,w,v,c,limit,depth+1,counts)

def scan(worker):
    N=cfg['resolution'];stats=Counter()
    for index in range(worker,len(cuts)-1,4):
        a,b=cuts[index:index+2]
        assert all(a*m//N==(b-1)*m//N for m in modules)
        j=a*nt//N
        M=full_panel(0,j,a)
        left=2*A(a)*nt/N-(2*j+1)
        right=2*A(b)*nt/N-(2*j+1)
        for k in range(len(cfg['mesh'])-1):
            F=[Poly(v) for v in M[k*18:(k+1)*18]]
            u,v=cfg['mesh'][k:k+2]
            def check(s,t,depth):
                z=s.union(t)
                c=((2*j+1+z)*pi/(2*nt)).cos()
                rows=[p(z) for p in F]
                if price(rows,u,v,c,min(depth,6),0,stats):
                    stats['angular']=max(stats['angular'],depth)
                    return True
                if depth>=9:return False
                m=(s+t)/2
                return check(s,m,depth+1) and check(m,t,depth+1)
            assert check(left,right,0),(index,k)
            stats['panels']+=1
        stats['angles']+=1
        if stats['angles']%40==0:report('TRACE',worker=worker,**stats,elapsed=time.monotonic()-start)
    return dict(stats)

def main():
    global cfg,nt,L,pole,radius2,cuts,modules
    cfg=json.loads(Path(sys.argv[1]).read_text())
    src=load_source(cfg)
    raw,history,ancient,fine=src
    p=Path('endpoints.npz')
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='9d8112513ce6c31ce4fa740825af3171d4ebaad517a9a7e9374db4832a571650'
    e=np.load(p,allow_pickle=False)['pose0']
    grid=design(cfg,src,3,80)
    assert cfg['ids'][:2]==[18,0] and len(ancient)==26 and len(history)==13
    scale=exact(raw['x'][0]).exp()
    pole=[(exact(a)+exact(b))/scale for a,b in zip(ancient[2:5],e[-3:],strict=True)]
    # Image.map of the physical source uses only the even/odd mirror
    # Fourier sectors. The unused configuration field is not an extra basis.
    cfg["odd_terms"]=0
    V,g.waist_k,K,n=bycontrol(cfg,raw)
    height_report(V,scale,n,ancient)
    cfg["L"]=L=A(str(cfg["length"]));cfg["k0"]=one
    cfg["C"]=C=A(str(cfg["perimeter_scale"]))
    cfg["fine"]=fine;cfg["mesh"]=[A(str(x)) for x in fine]
    cfg["top"]=max(2*cfg["modes"]+1,4*cfg["seam_order"],2*n)
    cfg["quadrant"]=nt=480
    modules=[nt,grid['angular']]+[v['angular'] for v,w in history]
    cfg['resolution']=N=math.lcm(*modules)
    cuts=sorted(set(i*(N//m) for m in modules for i in range(m+1)))
    g.cfg=cfg
    g.coeff=[bernstein(cfg,V[0][n:],K)]
    g.models=[angles(zero,V[0][:n],cfg["top"],2*nt,14,C)]
    g.layers=layer_setup(cfg,history,grid,e,scale)
    radius2=(A('1.4934')/scale)**2
    report("INPUT",nr=len(fine)-1,na=len(cuts)-1,pole=pole,elapsed=time.monotonic()-start)
    with mp.get_context('fork').Pool(4) as pool:r=pool.map(scan,range(4))
    stats=Counter()
    for s in r:
        for k in ['radial','angular']:stats[k]=max(stats[k],s.pop(k,0))
        stats.update(s)
    assert stats['angles']==len(cuts)-1
    assert stats['panels']==(len(fine)-1)*stats['angles']
    report('RESULT',radius='1.4934',elapsed=time.monotonic()-start,**stats)
if __name__=='__main__':main()
