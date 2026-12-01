"""Four-frame dual witnesses for a common two-dimensional material metric, with simultaneous physical columns."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
import numpy as np

RAYS=((1,0),(2,1),(1,1),(1,2),(0,1),(-1,2),(-1,1),(-2,1))

def cross(a,b):
    return a[0]*b[1]-a[1]*b[0]

def sub(a,b):
    return a[0]-b[0],a[1]-b[1]

@lru_cache(maxsize=1)
def bank():
    circle=[(F(x*x-y*y,x*x+y*y),F(2*x*y,x*x+y*y)) for x,y in RAYS]
    records=[(((i,F(1)),),((i,F(1)),)) for i in range(len(RAYS))]
    for i,j,k,l in combinations(range(len(RAYS)),4):
        a,c,b,d=[circle[s] for s in (i,j,k,l)]
        u=sub(b,a);v=sub(d,c);h=sub(c,a);det=cross(u,v)
        if det==0:raise ArithmeticError('expected intersecting projective chords')
        t=cross(h,v)/det;s=cross(h,u)/det
        if not 0<t<1 or not 0<s<1:raise ArithmeticError('directions do not alternate')
        left=((i,1-t),(k,t));right=((j,1-s),(l,s))
        for axis in (0,1):
            if sum(w*circle[q][axis] for q,w in left)!=sum(w*circle[q][axis] for q,w in right):
                raise ArithmeticError('the source-direction masses have different second moments')
        records.extend(((left,right),(right,left)))
    return records

def directions():
    v=np.asarray(RAYS,dtype=float)
    return v/np.linalg.norm(v,axis=1)[:,None]

def witnesses(times,tangents,W,labels,maximum=6):
    """tangents is time x material x 2 x 3, W is one fixed binary frame per material point."""
    t=np.asarray(times);T=np.asarray(tangents);W=np.asarray(W)
    if len(t)==0 or T.shape!=(len(t),len(labels),2,3) or W.shape!=(len(labels),2,2):raise ValueError('inconsistent material labels, times or jet shapes')
    if not np.isfinite(T).all() or not np.isfinite(W).all():raise ValueError('nonfinite tangent comparison')
    V=directions()[None]@W;d=V[None]@T
    norm2=np.einsum('tnrd,tnrd->tnr',d,d)
    hi=norm2.argmax(axis=0);lo=norm2.argmin(axis=0)
    top=norm2.max(axis=0);low=norm2.min(axis=0)
    if np.any(low<=0):raise ArithmeticError('a sampled material direction has zero speed')
    best=np.full(len(labels),-np.inf);which=np.zeros(len(labels),int)
    for j,(plus,minus) in enumerate(bank()):
        P=sum(float(w)*top[:,v] for v,w in plus);Q=sum(float(w)*low[:,v] for v,w in minus)
        value=(P-Q)/(P+Q);take=value>best;best[take]=value[take];which[take]=j
    result=[]
    for i in np.argsort(-best)[:min(maximum,len(labels))]:
        def atoms(set_,clock):
            return [dict(direction=list(RAYS[k]),weight=str(w),time=float(t[clock[i,k]]),
                         measured_squared_length=float(norm2[clock[i,k],i,k])) for k,w in set_]
        plus,minus=bank()[which[i]];a=atoms(plus,hi);b=atoms(minus,lo)
        result.append(dict(site=int(i),label=[int(labels[i][0]),int(labels[i][1]),float(labels[i][2]),float(labels[i][3])],
            trial_ratio=float(best[i]),source_frame=W[i].tolist(),positive=a,negative=b,interval_verified=False))
    return result

def affine_packet(witness,records,scalar_jets,space,clock):
    """Raw physical tangent columns act on the fixed material directions of this witness."""
    i=witness['site'];W=np.asarray(witness['source_frame']);groups=[]
    for side in ('positive','negative'):
        group=[]
        for a in witness[side]:
            t=a['time'];v=np.array(a['direction'],float);v=(v/np.linalg.norm(v))@W
            original=v@records[t]['Y'][i,1:3];basis=v@scalar_jets[i,1:3][:,space]
            group.append((float(F(a['weight'])),original,clock(t),basis))
        groups.append(group)
    return groups

def convex_defect(packet,Z,eta):
    p,m=packet;value=0.;gradient=np.zeros_like(Z);scale=0.
    for positive,atoms in ((True,p),(False,m)):
        for w,v,time,basis in atoms:
            delta=basis@np.einsum('t,tmd->md',time,Z)
            if positive:
                f=(1.-eta)*w;pos=v+delta;term=pos@pos
            else:
                f=-(1.+eta)*w;pos=v;term=v@v+2*v@delta
            value+=f*term
            gradient+=2*f*time[:,None,None]*basis[None,:,None]*pos
            scale+=w*(v@v)
    if not scale>0:raise ArithmeticError('the chosen dual witness has no spatial scale')
    return value/scale,gradient/scale

def verified_ratio(witness,interval_tangents):
    """Each supplied pair of 3-vector rows must enclose the true derivatives at that same label/time.
    Endpoints of intervals may be dyadics or rational strings. Numerical sample vectors do not supply enclosures.
    """
    W=[[F(x) for x in row] for row in witness['source_frame']]
    def side(atoms,lower):
        out=F(0)
        for a in atoms:
            x,y=a['direction'];scale=x*x+y*y
            v=[x*W[0][j]+y*W[1][j] for j in range(2)]
            T=interval_tangents[a['time']];s=F(0)
            for h in range(3):
                low=F(0);high=F(0)
                for j in range(2):
                    l,r=map(F,T[j][h])
                    if l>r:raise ValueError('reversed enclosure')
                    products=(v[j]*l,v[j]*r);low+=min(products);high+=max(products)
                if lower:s+=F(0) if low<=0<=high else min(low**2,high**2)
                else:s+=max(low**2,high**2)
            out+=F(a['weight'])*s/scale
        return out
    # Verify both mass identities from this actual input, including off-diagonal entries.
    def balance(atoms):
        out=[F(0)]*3
        for a in atoms:
            x,y=a['direction'];w=F(a['weight'])
            if w<0 or x*x+y*y==0:raise ValueError('invalid direction or weight')
            for j,v in enumerate((x*x,x*y,y*y)):out[j]+=w*F(v,x*x+y*y)
        if out[0]+out[2]!=1:raise ValueError('masses must sum to one')
        return out
    if balance(witness['positive'])!=balance(witness['negative']):raise ValueError('directions do not balance')
    P=side(witness['positive'],True);Q=side(witness['negative'],False)
    if P+Q<=0:raise ValueError('empty positive denominator')
    return dict(positive_lower=str(P),negative_upper=str(Q),ratio_lower=str(max(F(0),(P-Q)/(P+Q))))
