"""Differentiate the exact intrinsic log determinant metric on material
polynomial cells. Use the stationary equations for both derivatives and
interval arithmetic for the value and for its intrinsic Gauss curvature.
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


from math import comb,factorial
from flint import arb
import itertools
epsilon=A(75)/10**6

def polynomial(P,i,x):
    return sum((P[k]*comb(k,i)*factorial(i)*x**(k-i) for k in range(i,len(P))),zero)

def jet(V,i,j,x,t):
    for l in range(i):
        V=[(a-b)*(5-l) for a,b in zip(V[1:],V[:-1])]
    n=len(V)-1
    coef=[A(comb(n,l))*t**l*(1-t)**(n-l) for l in range(n+1)]
    return sum(k*polynomial(P,j,x) for k,P in zip(coef,V))

def poses(Q,j,side,k,x,t):
    # The exchanged Cartesian axes are removed by subsequent dot products.
    XX=-x if side else x
    def at(Ax):
        return {(r-l,l):[(q.scale*(-1 if side and l%2 else 1))*jet(V,r-l,l,XX,t) for V in Ax]
                for r in (1,2,3) for l in range(r+1)}
    history=[]
    for n,link in enumerate(quartics(Q,j,k)[2]):
        Y=[at(P) for P in link]
        for h in range(4 if n<70 else 5):
            w=[A(comb(4,l)*h**l*(4-h)**(4-l))/256 for l in range(5)]
            history.append({idx:[sum(r*a for r,a in zip(w,V)) for V in zip(*(y[idx] for y in Y))] for idx in Y[0]})
    assert len(history)==285
    return history

def normalize(J,H):
    # Material derivative directions du=r dt and dv=s dt+z dx are
    # frozen at the evaluation point for the whole Taylor jet.
    r,s,z=H
    return {(i,j):[sum(comb(j,l)*r**i*s**(j-l)*z**l*J[i+j-l,l][a] for l in range(j+1))
                   for a in range(3)] for i,j in J}

def gram_jet(F):
    def comp(n,m,j,k):
        return sum(comb(n,l)*comb(m,h)*dot(F[1-j+l,j+h],F[1-k+n-l,k+m-h])
                   for l in range(n+1) for h in range(m+1))
    return [tuple(comp(n,m,j,k) for j,k in ((0,0),(0,1),(1,1))) for n,m in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]

def solve(M,V):
    return [q[0] for q in c.Matrix(M).solve(c.Matrix([[v] for v in V])).tolist()]

def inverse(X):
    a,b,d=X
    D=a*d-b*b
    assert D>0 and a>0
    return d/D,-b/D,a/D

def dot3(P,U):
    a,b,d=P
    r,s,z=U
    return (a*r+b*s,a*s+b*z,b*r+d*s,b*s+d*z)

def affine(r,a,s,b):
    return [r*x+s*y for x,y in zip(a,b)]

def sand(P,U):
    a,b,d=P
    l,m,n,h=dot3(P,U)
    return [l*a+m*b,l*b+m*d,n*b+h*d]

def triple(P,U,V):
    # Matrix P U P V P plus its transpose.
    r,s,z=sand(P,U)
    y,n,m,h=dot3(P,V)
    return [2*(r*y+s*n),r*m+s*h+s*y+z*n,2*(s*m+z*h)]

def operators(G,Z):
    profiles=[]
    L=[[zero,zero,zero] for j in range(3)]
    grad=[zero]*3
    for F in G:
        for sig in [1,-1]:
            a=sig+epsilon
            T=affine(a,Z,-sig,F[0])
            P=inverse(T)
            grad=affine(one,grad,a,P)
            for j,unit in enumerate(((one,zero,zero),(zero,one,zero),(zero,zero,one))):
                L[j]=affine(one,L[j],a*a,sand(P,unit))
            profiles.append((F,sig,a,P))
    return [list(v) for v in zip(*L)],grad,profiles

def enclosure(G):
    Z,margin,_,_=enclose([F[0] for F in G])
    # Tighten by direct Newton steps and then repeat the independent
    # decrement test at the rounded midpoint.
    for it in range(3):
        L,V,_=operators(G,Z)
        Z=[(x+y).mid() for x,y in zip(Z,solve(L,V))]
    _,V,terms=operators(G,Z)
    for F,sig,a,P in terms:
        T=affine(a,Z,-sig,F[0])
        assert positives(affine(A('.0002'),[one,zero,one],-one,T))
    r=A('.0002')*(abs(V[0])+2*abs(V[1])+abs(V[2])).upper()/((one-epsilon)*A(1140).sqrt())
    assert r<A('.00001')
    margin=(epsilon*r/(one-r)).upper()
    assert max(Z[0],Z[2])<2
    return [a+arb(0,2*margin) for a in Z],margin

def intrinsic(Z,G):
    L,grad,terms=operators(G,Z)
    jets=[Z]
    for i in [1,2]:
        V=[zero]*3
        for F,sig,a,P in terms:
            V=affine(one,V,a*sig,sand(P,F[i]))
        jets.append(solve(L,V))
    for j,(p,q) in enumerate(((1,1),(1,2),(2,2)),3):
        V=[zero]*3
        for F,sig,a,P in terms:
            U=affine(a,jets[p],-sig,F[p])
            W=affine(a,jets[q],-sig,F[q])
            V=affine(one,V,a*sig,sand(P,F[j]))
            V=affine(one,V,a,triple(P,U,W))
        jets.append(solve(L,V))
    (E,F,G),u,v,uu,uv,vv=jets
    det=E*G-F*F
    gu=[u[0]/2,u[1]-v[0]/2]
    gv=[v[1]-u[2]/2,v[2]/2]
    gm=[v[0]/2,u[2]/2]
    def prod(a,b):
        return (G*a[0]*b[0]-F*(a[0]*b[1]+a[1]*b[0])+E*a[1]*b[1])/det
    return (uv[1]-(uu[2]+vv[0])/2+prod(gm,gm)-prod(gu,gv))/det

def inspect_label(raw,j,k,x,t):
    data=[]
    for side,p in enumerate((j,239-j)):
        data.extend(poses(raw[side],p,side,k,x,t))
    U,V=data[0][1,0],data[0][0,1]
    a,b,d=dot(U,U),dot(U,V),dot(V,V)
    r=one/a.sqrt()
    z=one/(d-b*b/a).sqrt()
    s=-b*z/a
    G=[gram_jet(normalize(J,(r,s,z))) for J in data]
    Z,margin=enclosure(G)
    K=intrinsic(Z,G)
    rec=dict(k=k,angle=j,x=str(x),t=str(t),K=str(K),relative=str(margin),
             elapsed=time.monotonic()-start)
    report("CURVATURE",**rec)
    return K,rec

def main():
    initialize(sys.argv[4])
    records=[]
    for j,k,x,t in [(6,50,-one/5,one/12),(93,60,3*one/5,one/4),(30,50,3*one/5,one/2)]:
        raw=[full(j),full(239-j)]
        for l,u in [(k-1,one),(k,zero),(k,t)]:
            K,rec=inspect_label(raw,j,l,x,u)
            if l<k:old=K
            elif u==zero:
                rec['jump']=str(K-old)
                report("JUMP",cell=k,x=str(x),difference=str(K-old))
            records.append(rec)
    data=json.dumps(records,sort_keys=True).encode()
    Path('intrinsic.json').write_bytes(data)
    report('HASH',sha=hashlib.sha256(data).hexdigest())

if __name__=='__main__':main()