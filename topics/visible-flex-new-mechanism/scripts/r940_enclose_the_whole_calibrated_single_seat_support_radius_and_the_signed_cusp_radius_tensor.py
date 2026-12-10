"""Directed support radius and two-jet bounds for the literal calibrated rolling cap."""
from pathlib import Path
import json,sys,hashlib
import numpy as np
from flint import arb,ctx
from r940_use_a_compact_convex_maximum_and_a_translated_rolling_support_to_close_the_single_seat_positive_cap import Curve,Mouth,TAU,dot

ctx.prec=160
def exact(x):
    a,b=float(x).as_integer_ratio()
    return arb(a)/b
def hull(a,b):return a.union(b)
def max_upper(xs):return max(z.upper() for z in xs)
def min_lower(xs):return min(z.lower() for z in xs)
def nrm(a):return sum((x*x for x in a),arb(0)).sqrt()
def mag(a):return abs(a).upper()
def text(x):return str(x)
def normalize(a):
    v=nrm(a)
    if not v>0:raise ArithmeticError("nonpositive speed or normal interval")
    return [x/v for x in a]
def one(h,co):
    v=arb(0)
    for a in co:v=v*h+a
    return v
def cubic_bounds(spline):
    lo,hi=[],[];p=spline.x
    for k in range(len(p)-1):
        h=hull(arb(0),exact(p[k+1])-exact(p[k]));a,b,c,d=map(exact,spline.c[:,k])
        v=[one(h,[a,b,c,d]),one(h,[3*a,2*b,c]),one(h,[6*a,2*b])]
        lo.append([z.lower() for z in v]);hi.append([z.upper() for z in v])
    return [(min(v[j] for v in lo),max(v[j] for v in hi)) for j in range(3)]
def spline_enclosure(f,r,shift):
    # Cox-de Boor and its derivative are convex combinations of their local controls.
    # The midpoint evaluation uses de Boor rational arithmetic in the exact stored knots.
    # Uniform centered variation is bounded by the derivative hull across each entire span.
    k=f.k;t=list(map(exact,f.t));a=[[exact(x) for x in row] for row in f.c];n=len(a)
    da=[[(k*(y-x))/(t[i+k+1]-t[i+1]) for x,y in zip(a[i],a[i+1])] for i in range(n-1)]
    dd=[[(k-1)*(y-x)/(t[i+k+1]-t[i+2]) for x,y in zip(da[i],da[i+1])] for i in range(n-2)]
    def point(ctrl,kn,deg,ix,mid):
        vv=[c.copy() for c in ctrl[ix-deg:ix+1]]
        for lev in range(1,deg+1):
            for j in range(deg,lev-1,-1):
                off=ix-deg+j;coef=(mid-kn[off])/(kn[off+deg+1-lev]-kn[off])
                vv[j]=[(1-coef)*x+coef*y for x,y in zip(vv[j-1],vv[j])]
        return vv[-1]
    peaks=[arb(0),arb(0)];cnt=0
    for i in range(k,n):
        if f.t[i+1]<=0 or f.t[i]>=TAU:continue
        lo=hull(t[i],t[i+1]);mid=(t[i]+t[i+1])/2;rad=lo-mid
        val=point(a,t,k,i,mid);v=point(da,t[1:-1],k-1,i-1,mid)
        pv=da[i-k:i];pa=dd[i-k:i-1]
        def bound(pool,j):return hull(min(z[j] for z in pool),max(z[j] for z in pool))
        val=[x+rad*bound(pv,j) for j,x in enumerate(val)]
        v=[x+rad*bound(pa,j) for j,x in enumerate(v)]
        X=val[:3];D=v[:3];T=normalize(D);nn=val[3:];sp=sum(x*y for x,y in zip(nn,T))
        N=normalize([x-sp*y for x,y in zip(nn,T)]);Y=[x-r*y for x,y in zip(X,N)]
        for h,z in enumerate([arb(0),shift]):
            yy=Y.copy();yy[2]+=z
            peaks[h]=max(peaks[h],nrm(yy).upper())
        cnt+=1
    return peaks,cnt
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    data=[]
    for m,sha in cfg['members']:
        f=next(Path(sys.argv[3]).rglob(m));assert hashlib.sha256(f.read_bytes()).hexdigest()==sha;data.append(np.load(f))
    raw,cap=data;curve=Curve(raw,float(cap['radius']));R=exact(cap['radius'])
    tau,shift,q,delta,dc,donor=json.loads(str(cap['parameters']))
    tau,shift,q,delta,dc=map(exact,[tau,shift,q,delta,dc]);donor=list(map(exact,donor))
    Y,count=spline_enclosure(curve.f,R,shift)
    u=TAU*np.arange(len(raw['k']))/len(raw['k'])
    X,N,T,V,_,_,_,Np=curve.data(u);speed=np.linalg.norm(curve.f(u,1)[:,:3],axis=1)
    zz=dict(raw);zz.update(X=X,N=N,T=T,V=V,k=dot(Np,T)/speed,m=dot(Np,V)/speed);m=Mouth(zz)
    g=cubic_bounds(m.c);bb=cubic_bounds(m.lat)
    c,cp,cpp=[max(mag(t),mag(u)) for t,u in g]
    bp,bpp=[max(mag(t),mag(u)) for t,u in bb[1:]]
    B=hull(*bb[0]);L=arb.pi()/2-B
    w=hull(arb(0),arb(67)/100);be=B+(arb.pi()/2-B)*w
    # Intersect the trivial convex-combination latitude enclosure with its exact extrema.
    be=hull(bb[0][0],(arb(33)*bb[0][1]+67*arb.pi()/2)/100)
    cb=be.cos().lower()
    assert cb>0 and L.lower()>0 and g[0][0]>0
    tan=1/cb;wx=bp/L.lower();wb=1/L.lower()
    wxx=bpp/L.lower()+2*wx**2;wxb=bp/L.lower()**2
    dS=arb(2772)/1024/(arb(52)/100);ddS=arb(13860)/256/(arb(52)/100)**2
    v0=arb(3)/2*dc.sqrt()*arb(67)/100;dv=arb(3)/2*dc.sqrt()
    vp=dv+v0*dS;vpp=2*dS*dv+ddS*v0
    hh=c*v0;hp=cp*v0+c*vp*wx;hb=c*vp*wb
    orb=hh+hp/cb+hb
    aa=(cpp*v0+2*cp*vp*wx+c*vp*wxx+c*vpp*wx**2)/cb**2+tan*hb+hh
    ab=(cp*vp*wb+c*vpp*wx*wb+c*vp*wxb+tan*hp)/cb
    cc=c*vpp*wb**2+hh
    loss=max_upper([aa+ab,cc+ab])
    # log-sum-exp of homogeneous supports, evaluated on the unit sphere, has nonnegative radius tensor:
    # the entropy term and the weighted tangent covariance are positive.
    base_lower=R+min(arb(0),shift*q)
    smooth_rad=base_lower-loss
    entropy=max(arb(0),(tau*arb(1025).log()+shift*q).upper())
    donor_rad=mag(donor[0]+shift)+max_upper(donor[1:])
    rbound=max_upper(Y+[donor_rad])+R+entropy+delta/2+orb
    answer=dict(spans=count,continuous_rolling_center_norms=list(map(text,Y)),cubic_c=[[text(a),text(b)] for a,b in g],
       cubic_B=[[text(a),text(b)] for a,b in bb],cosine_lower=text(cb),base_radius_lower=text(base_lower),cusp_position_upper=text(orb),
       cusp_radius_tensor_loss_upper=text(loss),whole_diameter_upper=text(2*rbound),whole_radius_measure_lower=text(smooth_rad),
       diameter_pass=bool(2*rbound<arb(2948)/1000),radius_pass=bool(smooth_rad>arb(295)/1000))
    (out/'actual-whole-rolling-center-and-support-bounds.json').write_text(json.dumps(answer))
    print(json.dumps(answer),flush=True)
if __name__=='__main__':main()
