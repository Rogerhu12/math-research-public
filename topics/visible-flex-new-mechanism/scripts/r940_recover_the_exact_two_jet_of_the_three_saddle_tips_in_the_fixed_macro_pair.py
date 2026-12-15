"""Directed checks of actual Cartesian fields at both axis feet and the local saddle correction."""
import ctypes,inspect
import r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change as p
from r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change import (
    d,m,s,g,c,q,sys,Path,A,one,zero,Counter,report,json,hashlib,np,mp,time,start,Poly,add)


import os,zipfile,subprocess
def read_map(x,knots):
    m=120
    operators=c.operators(knots,m,False)
    for u in operators:
        assert np.max(np.diff(u.indptr))<=1 and np.all(abs(u.data)==1.)
    X,Y,Z=[(u@x[:-3]).reshape(len(knots)+2,m+3) for u in operators]

    source=inspect.getsource(c.local_coefficients)
    source=source[:source.index('    item=')]+source[source.index('    def weights('):source.index('    layers=[]')]
    source=source.replace('def local_coefficients(cfg,scale,extra=False):','def read_radial(cfg,knots):')+'    return weights(knots)\n'
    env=dict(vars(c));exec(source,env)
    R=env['read_radial'](c.cfg,knots)
    assert R.nrows()==612 and R.ncols()==len(knots)+2
    return [R*c.Matrix([[c.exact(v)/q.scale for v in row] for row in u]) for u in (X,Y,Z)],[c.exact(v)/q.scale for v in x[-3:]]

def material(j,field):
    table,tail=field
    ix=j//2
    W=c.basis3(Poly([A(2*j+1)/480,one/480]),[A(i)/120 for i in range(-3,124)],ix)
    H=c.Matrix([[W[ix+r][k] for k in range(4)] for r in range(4)])
    data=[]
    for R in table:
        B=c.Matrix([[R[k,a] for a in range(ix,ix+4)] for k in range(6)])
        data.append([Poly(v) for v in (B*H).tolist()])
    # All three extra polar functions have zero two-jet on v <= .58.
    for k in range(1):
        for r in range(6):
            assert all(s.polar[m][k][r].is_zero() for m in (0,1))
    return data



from flint import ctx
ctx.prec=max(ctx.prec,160)
from math import comb
def norm(v):return sum((x*x for x in v),zero)
def absmax(v):return max(abs(x).upper() for x in v)
def delta(v,w):return [a-b for a,b in zip(v,w)]
def dot(v,w):return sum((a*b for a,b in zip(v,w)),zero)
def cross(v,w):return [v[j]*w[k]-v[k]*w[j] for j,k in ((1,2),(2,0),(0,1))]
def box(x):return zero.union(x)
def m2(u,v):return [[dot(u,u),dot(v,u)],[dot(v,u),dot(v,v)]]
def good(G):
    a,b=G[0]
    u,v=G[1]
    return a>0 and v>0 and a.lower()*v.lower()>abs(b).upper()*abs(u).upper()
def principal(G,J,scale):
    return all(good([[a+sign*scale*b for a,b in zip(x,y)] for x,y in zip(G,J)]) for sign in (1,-1))
def closeness(H,G,eps):
    return all(good([[eps*a+sign*(a-b) for a,b in zip(x,y)] for x,y in zip(H,G)]) for sign in (1,-1))
def jet(M,axis,u,v,h,k):
    # u,v are inward signed coordinates. Angular p-coordinate of panel j is
    # x in [-1,1], increasing from the x-axis or towards the y-axis.
    r=u/h; t=1-r
    z=1-2*axis
    x=z*(2*v/k-1)
    def component(row,a,b):
        y=[f for f in row]
        for _ in range(a):y=[(y[i+1]-y[i])*(len(y)-1) for i in range(len(y)-1)]
        for _ in range(b):y=[f.derivative() for f in y]
        n=len(y)-1
        out=zero
        for i in range(n+1):
            out+=y[0](x)*comb(n,i)*r**i
            y=[y[j+1]-y[j] for j in range(len(y)-1)]
        return q.scale*(2*z/k)**b/h**a*out
    return [[component(row,a,b) for row in M] for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
def panel(M,axis,names,H,h,k):
    # Tangent defects d1 and d2 are removed linearly with the same bump.
    w=one/10**7
    R=A('0.29866')
    kw=A('-.12') if axis or names=='middle' else A('-3.27')
    ku=A('-.04')/kw
    at=jet(M,axis,zero,zero,h,k)
    d1,d2=delta(H[1],at[1]),delta(H[2],at[2])
    d=absmax(d1+d2)
    c1=ku*norm(H[1])-at[3][axis]
    c2=kw*norm(H[2])-at[5][axis]
    old=at[3][axis]/norm(at[1]),at[5][axis]/norm(at[2])
    assert all((y).contains(0) for y in at[4])
    for j in (3,5):
        assert all(t.contains(0) for i,t in enumerate(at[j]) if i!=axis)
    report('TIP',axis=axis,which=names,before=[str(x) for x in old],frame=str(d),
           position=str(at[0][axis]),signed=[str(ku),str(kw)],gauss=str(ku*kw),
           unit=[str(norm(H[i])) for i in (1,2)])
    assert d<A('1e-12')
    J=jet(M,axis,box(w),box(w),h,k)
    # Signed second derivative is the one-sided interval [-bminus,bplus].
    scales=[one/(2*10**8),one/2,one]
    ws=[]
    for l in scales:
        a,b=[t for t in scales if t is not l]
        ws.append(a*b/((a-l)*(b-l)))
    assert (sum(ws)-1).contains(0) and (sum(a*b for a,b in zip(ws,scales))).contains(0)
    assert (sum(a*b*b for a,b in zip(ws,scales))).contains(0)
    assert ws[0]>0 and ws[1]<0 and ws[2]>0
    fp=sum(abs(a)*b for a,b in zip(ws,scales))
    tot=abs(c1)+abs(c2)
    # |chi'| <=6/w and |chi''| <=30/w^2.
    # The two normal terms add <=6*tot*fp w to each first derivative.
    # The tangent linear cutoff costs <=13d and <=84d/w.
    j1=6*tot*fp*w+13*d
    j2=30*tot*fp+84*d/w
    second=ws[1].union(ws[0]+ws[2])
    for i in (1,2):J[i]=[t+j1*c.unit for t in J[i]]
    for i in (3,4,5):J[i]=[t+j2*c.unit for t in J[i]]
    J[3][axis]+=c1*second
    J[5][axis]+=c2*second
    # Compare all principal directions in the actual Gram, even where
    # the corrected second derivatives fill their entire allowed ranges.
    G=m2(J[1],J[2])
    N=cross(J[2],J[1])
    fac=norm(N).sqrt()
    assert fac>A('.99')
    B=[dot(N,t)/fac for t in J[3:]]
    S=[[B[0],B[1]],[B[1],B[2]]]
    report('PATCH',axis=axis,which=names,height=str(tot*fp*w*w+2*d*w),gram=[str(G[0][0]),str(G[1][0]),str(G[1][1])],
           b=[str(t) for t in B],drift=[str(j1),str(j2)],regular=principal(G,S,R))
    assert principal(G,S,R)
    return G
def polar_tip(j,i,raw,M,index):
    table,tail=M
    x=1 if i else -1
    radius=[[max(abs(R[k,b]).upper() for b in range(123)) for k in (609,610,611)] for R in table]
    assert max(max(row) for row in radius)<A('1e-22')
    near,angle=raw
    forms=p.quartics(raw,j,101)[2]
    F=forms[0][0] if index==0 else forms[-1][-1]
    z=F[2]
    col=tail[1]+tail[2]*near[-1](A(x))
    def base(a,t):
        v=F[a][t](A(x))+c.unit*radius[a][t-3]
        if a==2:v+=tail[0]*s.polar[0][101][t]+col*s.polar[1][101][t]
        return v*q.scale
    value=base(2,5)
    v=5*(base(i,4)-base(i,5))
    b=20*(value-2*base(2,4)+base(2,3))
    assert all(base(a,5).contains(0) for a in (0,1))
    assert (value-base(2,4)).contains(0)
    assert v>0
    report("POLE",which=index,axis=i,z=str(value),tangent=str(v),curvature=str(b/v**2))
    return v,b/v**2

def poles(F,H):
    result=[]
    for i,j in [(0,0),(1,239)]:
        raw=p.full(j)
        result.append([polar_tip(j,i,raw,m,z) for z,m in enumerate([F,H])])
    for i in [0,1]:
        t=result[0][i]
        u=result[1][i]
        assert (t[0]-u[0]).contains(0)
        report("POLAR",which=i,K=str(t[1]*u[1]),tip=str(((t[0]/result[0][1][0])**2-1)*10**6))
    return result

def main():
    p.initialize(sys.argv[4])
    with np.load("fixed-axis-position.npz",allow_pickle=False) as a:
        y=a['first']
        assert np.array_equal(a['knots'],c.cfg['fine']) and int(a['angular'])==120
        assert hashlib.sha256(y.astype('<f8').tobytes()).hexdigest()=='703f282392be857b40fdfc9df8b2eaceeeb6da9bb3753ead23bddf3e3e2f5e3e'
        F=read_map(y[-1],c.cfg['fine'])
        H=read_map(a['middle'],c.cfg['fine'])
    bound=[]
    for i,j in [(0,0),(1,239)]:
        full=p.quartics(p.full(j),j,0)[2]
        f=add(full[0][0],material(j,F))
        g=add(full[-1][-1],material(j,H))
        h=jet(g,i,zero,zero,one,one)
        a,b=h[1][2],h[2][1-i]
        assert a>1.e-6 and b>1.e-6
        J=jet(g,i,zero,zero,a,b)
        U=panel(f,i,'first',J,a,b)
        V=panel(g,i,'middle',J,a,b)
        test=next((e for e in [1,2,5,10,15,20,25,50,100,150] if closeness(V,U,A(e)/10**6)),None)
        report('BOTH',axis=i,price=test,phase=[str(a),str(b)])
        assert test is not None
        bound.append(test)
    poles(F,H)
    Path('axis-turning.json').write_text(json.dumps(bound))
if __name__=='__main__':main()
