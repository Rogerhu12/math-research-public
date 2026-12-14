"""Certify the full metric's marked singular latitude and its second arclength harmonic."""
import sys

from flint import arb, ctx
import coupled as src


def dot(u,v):
    return sum((a*b for a,b in zip(u,v)),arb(0))


def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def spline_weights(K,x):
    candidates=[i for i in range(len(K)-1) if K[i]<x and x<K[i+1]]
    if len(candidates)!=1:
        raise ValueError('native latitude coincides with a later knot')
    i=candidates[0]
    H=[K[0]]*5+list(K)+[K[-1]]*5
    W=[[arb(1),arb(0),arb(0)]]
    for k in range(1,6):
        C=[[arb(0) for d in range(3)] for l in range(k+1)]
        for l,(f,df,ddf) in enumerate(W):
            j=i+5-k+1+l
            slope=1/(H[j+k]-H[j]);a=(x-H[j])*slope
            for d,z in enumerate(((1-a)*f,(1-a)*df-slope*f,(1-a)*ddf-2*slope*df)):
                C[l][d]+=z
            for d,z in enumerate((a*f,a*df+slope*f,a*ddf+2*slope*df)):
                C[l+1][d]+=z
        W=C
    return i,W


def read_coefficients(j,layers,spec):
    q=src.q;x=q(src.xk[j]);raw=src.U0[0,0,j]
    maxm=max(26,max(m for c,m in spec)+1,max(2*L for K,L,v in layers))
    out=[[[arb(0) for h in range(3)] for m in range(maxm)] for d in range(3)]
    for d in range(3):
        for m in range(26):
            for h in range(3):out[d][m][h]=q(raw[d,m,h])
    for (h,m),poly in spec.items():
        for d in range(3):
            out[d][m][h]+=poly(x)
            poly=poly.derivative()
    for K,L,v in layers:
        i,W=spline_weights(K,x)
        for h in range(3):
            for l in range(L):
                m=2*l+int(h!=2);data=[v[i+a][h*L+l] for a in range(6)]
                for d in range(3):out[d][m][h]+=dot(data,[w[d] for w in W])
    return out


def jump(j,d):
    # Only the native radial Hermite piece has a break at this selected knot.
    q=src.q
    def Q(l,dr):
        return sum((q(c) for c in src.U0[0,0,l,dr,:,d]),arb(0))
    def third(i,side):
        h=q(src.xk[i+1])-q(src.xk[i]);p=Q(i,0);r=Q(i+1,0)
        b=Q(i,1);v=Q(i+1,1);a=Q(i,2);w=Q(i+1,2)
        c=[p,p+h*b/5,p+2*h*b/5+h*h*a/20,r-2*h*v/5+h*h*w/20,r-h*v/5,r]
        a,b,c,d=c[side:side+4]
        return 60*(d-3*c+3*b-a)/(h**3)
    return third(j,0)-third(j-1,2)


def functions(data,angle):
    k=len(data[0])
    co=[(i*angle).cos() for i in range(k)]
    si=[(i*angle).sin() for i in range(k)]
    def vec(dr,dt):
        out=[]
        for h in range(3):
            trig=([co,si,co] if h!=1 else [si,co,si])[dt]
            sign=-1 if (dt==2 or (dt==1 and h!=1)) else 1
            out.append(sum((sign*m**dt*data[dr][m][h]*trig[m] for m in range(int(h!=2),k,2)),arb(0)))
        return out
    u,v,A,M,B=[vec(i,j) for i,j in ((1,0),(0,1),(2,0),(1,1),(0,2))]
    n=cross(u,v);det=dot(n,n)
    assert det>0
    return dot(v,v).sqrt(),(dot(n,A)*dot(n,B)-dot(n,M)**2)/(det**2),n,B,det


def check(j,count,inputs):
    data=read_coefficients(j,*inputs)
    speed,K,n,B,det=functions(data,arb(0))
    J=dot(n,[jump(j,0),arb(0),jump(j,2)])*dot(n,B)/(det**2)
    print('INTRINSIC_RADIAL_DERIVATIVE_JUMP',j,str(J),flush=True)
    if J.contains(0):return False
    dx=arb.pi()/(2*count);ds=[];ks=[];phase=arb('.5','.5')
    for i in range(count):
        speed,K,*_=functions(data,(arb(i)+phase)*dx)
        ds.append(speed*dx);ks.append(K)
    length=sum(ds,arb(0))
    moment=arb(0);prefix=arb(0)
    for d,k in zip(ds,ks):
        zone=prefix.union(prefix+d)
        moment+=k*(arb.pi()*zone/length).cos()*d
        prefix+=d
    print('SECOND_ARCLENGTH_HARMONIC',j,count,'quarter_length',str(length),'quarter_integral',str(moment),flush=True)
    return not moment.contains(0)


if __name__=='__main__':
    ctx.prec=640
    raw=src.raw_layers(0.,False)
    tables=[src.shape(0,*item) for item in raw]
    spec=src.spectral_position(0,0.,src.load_inputs())
    found=False
    for j in (74,119,183,235):
        try:
            found=check(j,int(sys.argv[1]),(tables,spec))
        except ValueError as e:
            if 'coincides' not in str(e):raise
        if found:break
    if not found:raise RuntimeError('no intrinsic circle was certified')
