"""Use a common set of material directions to test the entire convex
hull of the original induced metrics. Only labels outside all twelve
rectangles are used. Bernstein coefficients cover continuous time.
"""
import inspect,os
import r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds as d
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import (
 m,s,g,c,q,sys,Path,A,one,zero,panel,curves,Counter,report,json,hashlib,np,mp,time,start)
Poly=m.Poly
from r940_every_material_and_time_parameter_with_a_new_40_interval_correction_and_wider_position_bounds import b,polar_mesh,indices

def initialize(path):
 global table,R

 cfg,af=json.loads(Path(sys.argv[2]).read_text())['segments']
 assert cfg['first']==1 and cfg['last']==8 and af['first']==0 and af['last']==1
 assert cfg['pairs']==af['pairs'] and cfg['ids']==af['ids']
 q.initialize(af)
 for attr in ('fine','mesh','L','C','h','top','k0'):cfg[attr]=af[attr]
 b.cfg=cfg;b.coeff=c.coeff;b.models=c.models;b.waist_k=c.waist_k
 b.layers=b.local_coefficients(cfg,q.scale)
 b.ports=b.local_coefficients(cfg,q.scale,1)
 b.shorts=b.local_coefficients(cfg,q.scale,2)
 plan=[]
 for filename in ('compact-pulses.json','successive-1.json','successive-3.json'):
  plan.extend(json.loads(Path(filename).read_text(),parse_float=str))
 active=indices(plan)
 assert len(active)==1290
 x=np.load(path,allow_pickle=False)['x']
 assert x.shape==(285,5649) and np.isfinite(x).all()
 key=hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()
 assert key=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
 report('COEFFICIENTS',digest=key,polar=float(np.max(abs(x[:,-3:]))))
 ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
 ids=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
 knots=[af['fine'][i] for i in ids];m=40
 X,Y,Z=[(O@x[284,:-3]).reshape(-1,m+3) for O in c.operators(knots,m,False)]
 assert np.array_equal(X,Y[:,::-1]) and np.array_equal(Z,Z[:,::-1]) and x[284,-1]==0.

 op=c.operators(knots,m,False)
 for M in op:assert np.max(np.diff(M.indptr))<=1 and np.all(abs(M.data)==1.)
 table=[(M@x[:,:-3].T).T.reshape(len(x),len(knots)+2,m+3) for M in op]
 # Keep only the radial spline transform. In each worker we subsequently
 # form only the four columns contributing to its current angular span.
 source=inspect.getsource(c.local_coefficients)
 source=source[:source.index('    item=')]+source[source.index('    def weights('):source.index('    layers=[]')]
 source=source.replace('def local_coefficients(cfg,scale,extra=False):','def read_radial(cfg,knots):')+'    return weights(knots)\n'
 env=dict(vars(c));exec(source,env)
 R=env['read_radial'](af,knots)
 assert R.nrows()==612 and R.ncols()==len(knots)+2
 s.polar=polar_mesh()
 s.tail=[[zero,zero,zero] for _ in range(72)]
 s.active=active
 s.reduced=None
 s.quartic_tail=[[c.exact(u)/q.scale for u in row[-3:]] for row in x]
 raw=inspect.getsource(s.panel).replace('def panel(j):','def bare_panel(j):')
 raw=raw.replace('c.panels(j,0,reduced,72)','[[[zero]]*1836]*72')
 exec(raw,vars(s))

cache={}
def radial_coefficients(index):
 if index in cache:return cache[index]
 def columns(x):
  return R*c.Matrix([[c.exact(v)/q.scale for v in row] for row in x[:,index:index+4]])
 ans=[[columns(M[i]) for M in table] for i in range(285)]
 cache[index]=ans
 return ans

def full(j):
 u=s.bare_panel(j)
 h=c.cfg['h'];z=(2*j+1)*h
 ix=j//6
 W=c.basis3(Poly([A(2*j+1)/480,one/480]),[A(i)/40 for i in range(-3,44)],ix)
 H=c.Matrix([[W[ix+r][k] for k in range(4)] for r in range(4)])
 return u,[[(L*H).tolist() for L in data] for data in radial_coefficients(ix)]

def combine(X,Y,t):
 return [[a*(one-t)+b*t for a,b in zip(v,w)] for v,w in zip(X,Y)]
def add(X,Y):
 return [c.zipadd(a,b) for a,b in zip(X,Y)]
def elevate(X):
 n=len(X)
 return [X[0]]+[combine(X[i],X[i-1],A(i)/n) for i in range(1,n)]+[X[-1]]

def quartics(U,j,k):
 raw,plan=U
 T,aff,cub,B=curves(raw,k,j)
 J=[]
 for data,(a,b0,c0) in zip(plan,s.quartic_tail):
  row=[[Poly(v) for v in d[6*k:6*k+6]] for d in data]
  col=b0+c0*raw[-1]
  row[2]=[f+a*p+v*col for f,p,v in zip(row[2],s.polar[0][k],s.polar[1][k])]
  J.append(row)
 forms=[];motion=[]
 for i in range(71):
  P=[aff[i],aff[i+1]] if i<43 else cub[i-43]
  while len(P)<5:P=elevate(P)
  forms.append([add(x,y) for x,y in zip(P,J[4*i:4*i+5])])
  for p in range(4):motion.append(add(combine(B[i],B[i+1],A(p)/4),J[4*i+p]))
 motion.append(add(B[-1],J[-1]))
 assert len(forms)==71 and len(motion)==285
 return T,[],forms,motion




patches=[(96,3,71),(37,3,50),(62,4,71),(105,2,71),(108,2,76),(62,2,50),
         (116,2,78),(108,2,50),(97,2,50),(106,2,58),(20,2,60),(6,2,50)]

def evaluate(T,l,m):
    return sum(a*A(c.comb(len(T)-1,j))*A(l)**j*A(m-l)**(len(T)-1-j)
               for j,a in enumerate(T))/A(m)**(len(T)-1)

def products(T):
    return [sum(A(c.comb(4,i)*c.comb(4,k-i))*sum(a*b for a,b in zip(T[i],T[k-i]))
                for i in range(max(k-4,0),min(k,4)+1))/c.comb(8,k) for k in range(9)]

def test(row):
    j,k,arg,n,z,sig,r,t,weight=row
    assert 0<=j<120 and 0<=k<93 and -1<=arg<=1 and 0<=n<=4
    assert weight>0 and sig in [-1,1] and 0<=z<570
    assert not any(theta-w-2<=j<theta+w+2 and i-2<=k<i+3 for theta,w,i in patches)
    x=A(arg);v=A(n)/4
    def column(P,side):
        Q=m.derivs(P,k,side)
        W=[evaluate([p(x) for p in Q[i:i+6]],n,4) for i in range(0,36,6)]
        return [A(r)*a+A(t)*b for a,b in zip(W[:3],W[3:])]
    fields=[]
    for side,p in enumerate((j,239-j)):
        fields.append([products([column(P,side) for P in L]) for L in quartics(full(p),p,k)[2]])
    tag=z%285
    h=min(tag//4,70)
    X=evaluate(fields[z//285][h],tag-4*h,4)
    assert X>0
    P=[];Q=[]
    for a,b in zip(*fields):
        R=[(u+w)/2 for u,w in zip(a,b)]
        P.extend([A(weight)*sig*(X-g)*1000000 for g in R])
        Q.extend([A(weight)*g for g in R])
    report("DIRECTION",j=j,k=k,z=z,t=tag-4*h,elapsed=time.monotonic()-start)
    # Arithmetic is kept in the same process so ball enclosures are
    # not passed through a serialization conversion.
    return P,Q

def split(T):
    X=[];Y=[]
    while T:
        X.append(T[0]);Y.append(T[-1])
        T=[(u+v)/2 for u,v in zip(T,T[1:])]
    return X,Y[::-1]

def minimize(P,Q):
    quarter=[]
    todo=[]
    for i in range(71):
        a=P[9*i:9*i+9];b=Q[9*i:9*i+9]
        quarter.extend([evaluate(a,l,4)/evaluate(b,l,4) for l in range(5)])
        todo.append((a,b,i,0,0))
    discrete=min(x.lower() for x in quarter)
    high=min(x.upper() for x in quarter)
    low=high
    where=None;leaves=0
    while todo:
        a,b,i,k,j=todo.pop()
        if all(x>0 for x in b):
            l=min((u/v).lower() for u,v in zip(a,b))
            if l>high-A('0.0000001'):
                low=min(low,l);leaves+=1
                continue
        assert k<30
        y,z=split(a);u,v=split(b)
        assert u[-1]>0
        c=(y[-1]/u[-1]).upper()
        if c<high:high=c;where=(i,2*j+1,2**(k+1))
        todo.extend([(y,u,i,k+1,2*j),(z,v,i,k+1,2*j+1)])
    assert high-low<A('0.0000001')
    return dict(discrete=str(discrete),minimum=[str(low),str(high)],at=where,leaves=leaves,
                elapsed=time.monotonic()-start)

def main():
    initialize(sys.argv[4])
    raw=Path('weighted-directions.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='ceaf8041d8e2bd80bd979ff347ebffa275cffe2dec45073aeb374b2a7453d91d'
    rows=json.loads(raw)
    assert len(rows)==15
    P=[zero]*639;Q=P.copy()
    for row in sorted(rows):
        x,y=test(row)
        P=[u+v for u,v in zip(P,x)]
        Q=[u+v for u,v in zip(Q,y)]
    result=minimize(P,Q)
    report("LOWER",**result)
    path=Path("whole-time-hull.json")
    path.write_text(json.dumps(result))
    report("HASH",sha=hashlib.sha256(path.read_bytes()).hexdigest())
if __name__=='__main__':main()
