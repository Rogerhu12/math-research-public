"""Certify a pair of separated horizontal supporting centers by enclosing each actual spline interval."""
import hashlib,json,math,sys
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
from flint import arb,ctx
from r940_change_the_actual_chiral_spatial_reciprocal_radius_and_positive_material_clock_with_the_complete_metric import ContactSupport,TAU

def ar(x):
    a,b=float(x).as_integer_ratio()
    return arb(a)/b
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def box(x,y):return arb((x+y)/2,((y-x)/2).upper())
def diff_table(S):
    c=np.concatenate((S.X.c,S.raw.c),axis=1);tt=S.X.t;degree=S.X.k
    assert np.array_equal(tt,S.raw.t) and degree==9
    t=list(map(ar,tt));C=[[[ar(z) for z in row] for row in c]];T=[t]
    for d in range(1,degree+1):
        prev=C[-1];tt0=T[-1];k=degree-d+1
        C.append([[k*(v-w)/(tt0[j+k+1]-tt0[j+1]) for v,w in zip(prev[j+1],prev[j])] for j in range(len(prev)-1)])
        T.append(tt0[1:-1])
    rec={}
    for idx in range(degree,len(tt)-degree-1):
        mid=(t[idx]+t[idx+1])/2;coeff=[]
        for d in range(degree+1):
            k=degree-d;j=idx-d;kn=T[d];P=[q[:] for q in C[d][j-k:j+1]]
            for h in range(1,k+1):
                for l in range(k,h-1,-1):
                    i=j-k+l;a=(mid-kn[i])/(kn[i+k-h+1]-kn[i])
                    P[l]=[x+a*(y-x) for x,y in zip(P[l-1],P[l])]
            coeff.append([x/math.factorial(d) for x in P[k]])
        rec[idx]=(mid,coeff)
    return tt,t,rec,c

def curve(rec,I,rho):
    mid,C=rec;d=I-mid;k=len(C)-1;v=C[-1][:];dv=[arb(0)]*3
    for j in range(k-1,-1,-1):
        dv=[dv[i]*d+v[i] for i in range(3)]
        v=[a*d+b for a,b in zip(v,C[j])]
    n=dot(dv,dv).sqrt()
    if not n>0:return None
    T=[a/n for a in dv];raw=v[3:];a=dot(raw,T);n0=[b-a*t for b,t in zip(raw,T)];ln=dot(n0,n0).sqrt()
    if not ln>0:return None
    return [a-rho*b/ln for a,b in zip(v[:3],n0)]
def certify(S,delta):
    grid=TAU*np.arange(65536)/65536;Y=S.center_positions(grid)[:,:2]
    hull=ConvexHull(Y).vertices
    edges=[]
    for i,j in zip(hull,np.roll(hull,-1)):
        v=Y[j]-Y[i];L=np.linalg.norm(v)
        if min((int(j)-int(i))%len(Y),(int(i)-int(j))%len(Y))>=3:edges.append((L,int(i),int(j),np.array([v[1],-v[0]])/L))
    edges.sort(key=lambda a:-a[0]);print("nonadjacent candidate chords",len(edges),[(a[0],a[1],a[2]) for a in edges[:12]],flush=True)
    assert edges
    tt,t,rec,c=diff_table(S);rho=ar(S.r0)
    for L,i,j,n in edges[:10]:
        T=np.array([-n[1],n[0]]);x=list(map(ar,n));y=list(map(ar,T));e=ar(delta)
        def ab(z):return dot(z[:2],x),dot(z[:2],y)
        def sample(k):
            u=grid[k];idx=np.searchsorted(tt,u,side='right')-1
            return ab(curve(rec[idx],ar(u),rho))
        AL,BL=sample(i);AR,BR=sample(j)
        if BL>BR:AL,AR=AR,AL;BL,BR=BR,BL;i,j=j,i
        gap=BR-BL;bl=BL+gap/3;br=BR-gap/3
        stack=[(k,t[k],t[k+1],0) for k in rec];visited=0;reached=0;leaves=0;fail=0
        while stack:
            k,a,b,d=stack.pop();visited+=1;reached=max(reached,d)
            u=curve(rec[k],box(a,b),rho)
            if u is not None:
                A,B=ab(u)
                # On the middle-slope set, AL and AR dominate respectively for t<=0 and t>=0.
                if (B<=bl or B>=br or (A<AL and A<AR)) and (B<=bl or A-e*B<AL-e*BL) and (B>=br or A+e*B<AR+e*BR):
                    leaves+=1;continue
            if d>=24:fail+=1;break
            m=(a+b)/2;stack.extend([(k,a,m,d+1),(k,m,b,d+1)])
        if fail:continue
        # For every normalized normal in this interval the nonzero hard-maximum weight has a uniform value.
        V=box(-e,e);nx=x[0]+V*y[0];ny=x[1]+V*y[1];nn=(nx*nx+ny*ny).sqrt()
        nx/=nn;ny/=nn;pi=arb.pi();chi=1-(ar(.011)/ar(.311))**5*(126-420*(ar(.011)/ar(.311))+540*(ar(.011)/ar(.311))**2-315*(ar(.011)/ar(.311))**3+70*(ar(.011)/ar(.311))**4)
        # The added cusp is nonnegative. A normalized finite softmax is no lower than a sampled maximum minus T log N.
        # For a conservative lower bound use an actual discrete owner rather than a continuous witness.
        q=np.argmin(abs(S.owner_angles-grid[i]));owner=float(S.owner_angles[q]);oi=np.searchsorted(tt,owner,side='right')-1
        AY,BY=ab(curve(rec[oi],ar(owner),rho));hbase=rho+(AY+V*BY)/nn-ar(S.temp)*arb(len(S.owner_angles)).log()
        hdon=ar(.008)*nx-ar(.012)*ny+ar(.303)+(ar(.36)**2*nx*nx+ar(.145)**2*ny*ny).sqrt()
        return dict(witness_u=[float(grid[i]),float(grid[j])],horizontal_axis=n.tolist(),delta=delta,
            separating_tangent_gap_lower=float((br-bl).lower()),hard_mix_lower=float(chi.lower()),center_chord_lower=float(((br-bl)/(x[0]*x[0]+x[1]*x[1]).sqrt()).lower()),
            donor_gap_upper=float((hdon-hbase).upper()),old_support_lower=float(hbase.lower()),
            whole_intervals=len(rec),visited=visited,leaves=leaves,max_depth=reached,unresolved=0,
            long_hull_edges=len(edges),R=S.r0,temperature=S.temp),tt,c
    raise ArithmeticError("no directed separation in the selected hull chords")
def main():
    ctx.prec=160;cfg=json.loads(Path(sys.argv[1]).read_text());p=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    def f(n):return next(p.rglob(n))
    pa=f('actual-chiral-parabolic-port-for-the-positive-disk.npz');old=f('actual-complete-spherical-support-cap-and-parabolic-boundary.npz')
    S=ContactSupport(np.load(pa),np.load(old),cfg);rep,kn,co=certify(S,.001)
    np.savez_compressed(out/'true-horizontal-maximum-test-binary-spline-input.npz',knots=kn,position_controls=co[:,:3],raw_normal_controls=co[:,3:],degree=9)
    rep['input_sha']=hashlib.sha256(pa.read_bytes()).hexdigest();rep['saved_spline_sha']=hashlib.sha256((out/'true-horizontal-maximum-test-binary-spline-input.npz').read_bytes()).hexdigest()
    (out/'whole-horizontal-maximum-separation.json').write_text(json.dumps(rep));print(json.dumps(rep),flush=True)
if __name__=='__main__':main()
