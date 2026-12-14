"""Certify the fixed log determinant metric at individual material labels by
the decrement bound. Enclose both selected and intervening physical times
using the same metric. No spatial coverage is asserted.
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



def propose(E):
    # E contains trial floating point errors in ppm after exact whitening.
    from scipy.optimize import linprog
    v=np.array([1.,0.,1.])
    I=np.eye(3)
    B=np.array([[0.,0.,1.],[0.,-2.,0.],[1.,0.,0.]])
    z=np.mean(E,axis=0)
    t=np.array([1.000075,-.999925])[:,None,None]
    def slack(x):
        return 75.*v+t*x-np.array([1.,-1.])[:,None,None]*E
    cuts=[];bound=[]
    for _ in range(100):
        C=slack(z)
        M=C[:,:,[0,1,1,2]].reshape(2,len(E),2,2)
        w,Q=np.linalg.eigh(M)
        if w[:,:,0].min()>.03:break
        for i in range(2):
            ids=np.argsort(w[i,:,0])[:8]
            for j in ids:
                a,b=Q[i,j,:,0]
                L=np.array([a*a,2*a*b,b*b])
                cuts.append(np.r_[-t[i,0,0]*L,1.])
                bound.append(75.-(1.-2*i)*(L@E[j]))
        fit=linprog([0.,0.,0.,-1.],A_ub=cuts,b_ub=bound,
                    bounds=[(-400.,400.)]*3+[(-400.,100.)],method='highs-ds')
        assert fit.success
        z=fit.x[:3]
    else:raise RuntimeError("no numerical seed")
    def loss(x):
        a,b,d=np.moveaxis(slack(x),2,0)
        det=a*d-b*b
        if np.min(a)<=0 or np.min(det)<=0:return 1.e100
        return -np.log(det).sum()
    for _ in range(80):
        C=slack(z)
        W=C@B
        D=(C*W).sum(axis=2,keepdims=True)*.5
        J=(t*W/D).reshape(-1,3)
        H=J.T@J-(t*t/D).sum()*B
        d=np.linalg.solve(H,J.sum(axis=0))
        if np.linalg.norm(d)<1.e-12:break
        alpha=1.
        while alpha>1.e-12 and loss(z+alpha*d)>loss(z)+1.e-11:alpha*=.5
        z=z+alpha*d
    return [A('%.12f'%x) for x in z]

def positives(S):
    a,b,d=S
    return a>0 and a*d-b*b>0

def enclose(forms):
    assert len(forms)==570
    e=A(75)/10**6
    I=[one,zero,one]
    raw=[[10**6*(p-h) for p,h in zip(F,I)] for F in forms]
    x=propose(np.array([[float(v) for v in row] for row in raw]))
    Z=[h+p/10**6 for p,h in zip(x,I)]
    g=[zero]*3
    for row in raw:
        for s in [1,-1]:
            t=s+e
            S=[75*h+t*v-s*w for h,v,w in zip(I,x,row)]
            assert positives(S) and positives([200*h-v for h,v in zip(I,S)])
            a,b,d=S
            m=t/(a*d-b*b)
            g=[u+m*v for u,v in zip(g,[d,-2*b,a])]
    # Negative Hessian of L in these three variables dominates
    # 1140 * (1-e)^2 / 200^2 times the Euclidean identity.
    r=A(200)*sum(abs(v).upper() for v in g)/((one-e)*A(1140).sqrt())
    assert r<A('.00001')
    a=(e*r/(one-r)).upper()
    return Z,a,x,r

def dot(X,Y):
    return sum(x*y for x,y in zip(X,Y))

def gram(X,Y):
    return [dot(X[:3],Y[:3]),(dot(X[:3],Y[3:])+dot(X[3:],Y[:3]))/2,dot(X[3:],Y[3:])]

def combine_rows(W,T):
    return [sum(a*x for a,x in zip(W,H)) for H in zip(*T)]

def bezier(T,s):
    n=len(T)-1
    return combine_rows([A(c.comb(n,k))*s**k*(one-s)**(n-k) for k in range(n+1)],T)

def subdivision(T):
    P=[];Q=[]
    while T:
        P.append(T[0]);Q.append(T[-1])
        T=[[(x+y)/2 for x,y in zip(a,b)] for a,b in zip(T,T[1:])]
    return P,Q[::-1]

def controls(T):
    return [combine_rows([A(c.comb(4,j)*c.comb(4,k-j))/c.comb(8,k) for j in range(max(k-4,0),min(k,4)+1)],
                         [gram(T[j],T[k-j]) for j in range(max(k-4,0),min(k,4)+1)])
            for k in range(9)]

def spectral(X,Z,margin):
    a,b,d=Z
    v,w,z=[x-y for x,y in zip(X,Z)]
    D=a*d-b*b
    T=(d*v-2*b*w+a*z)/D
    P=(v*z-w*w)/D
    discr=T*T-4*P
    hi=(abs(T).upper()+abs(discr).upper().sqrt())/2
    upper=(10**6*(hi+margin)/(one-margin)).upper()
    lower=zero
    if discr>0:
        lo=((abs(T)+discr.sqrt())/2).lower()
        if lo>margin:lower=(10**6*(lo-margin)/(one+margin)).lower()
    return lower,upper

def measure(j,k,x,t):
    weight=[A(c.comb(5,i))*t**i*(one-t)**(5-i) for i in range(6)]
    U=[]
    for side,p in enumerate((j,239-j)):
        for link in quartics(full(p),p,k)[2]:
            Q=[]
            for P in link:
                Y=m.derivs(P,k,side)
                Q.append([sum(a*r(x) for a,r in zip(weight,Y[i:i+6])) for i in range(0,36,6)])
            U.append(Q)
    assert len(U)==142
    a,b,d=gram(U[0][0],U[0][0])
    r=one/a.sqrt()
    z=one/(d-b*b/a).sqrt()
    s=-b*z/a
    def lin(V):
        return [r*x for x in V[:3]]+[s*x+z*y for x,y in zip(V[:3],V[3:])]
    data=[controls([lin(row) for row in link]) for link in U]
    F=[]
    for i,T in enumerate(data):
        F.extend(bezier(T,A(j)/4) for j in range(4))
        if i%71==70:F.append(T[-1])
    Z,a,x0,r=enclose(F)
    report("NEWTON",panel=j,radial=k,terms=len(F),trial=[str(v) for v in x0],decrement=str(r),relative=str(a))
    selected=[spectral(M,Z,a) for M in F]
    lower=max(q[0] for q in selected)
    upper=max(q[1] for q in selected)
    best=lower
    point=['selected']
    todo=[(i,T,0,0) for i,T in enumerate(data)]
    leaves=[]
    while todo:
        i,T,depth,l=todo.pop()
        high=max(spectral(M,Z,a)[1] for M in T)
        if high<best+A('0.00001'):
            leaves.append(high)
            continue
        assert depth<24
        X,Y=subdivision(T)
        lo=spectral(X[-1],Z,a)[0]
        if lo>best:
            best=lo;point=[i,2*l+1,2**(depth+1)]
        todo.extend([(i,Y,depth+1,2*l+1),(i,X,depth+1,2*l)])
    top=max(leaves)
    assert top<best+A('0.00001')
    R=dict(panel=j,radial=k,chosen=[str(lower),str(upper)],all_times=[str(best),str(top)],
           labels=point,leaves=len(leaves),seconds=time.monotonic()-start)
    report("PRICE",**R)
    return R

def main():
    initialize(sys.argv[4])
    results=[]
    for j,k,x,v in [(6,50,-one/5,one/12),(93,60,3*one/5,one/4),(30,50,3*one/5,one/2)]:
        results.append(measure(j,k,x,v))
    data=json.dumps(results,sort_keys=True).encode()
    Path('fixed-clock.json').write_bytes(data)
    report('HASH',sha=hashlib.sha256(data).hexdigest())
if __name__=='__main__':main()