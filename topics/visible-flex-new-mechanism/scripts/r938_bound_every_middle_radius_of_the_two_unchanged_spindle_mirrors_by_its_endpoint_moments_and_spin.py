"""Enclose every admissible middle radius on two fixed, unit-speed spatial mirror curves."""
from fractions import Fraction as F
from bisect import bisect_left
from math import floor
import numpy as np
from flint import arb
import r938_test_the_covariant_turn_of_a_full_latitude_using_only_the_two_fixed_spindle_mirrors as frame

ar=frame.ar
poly=frame.exact
ZERO=F(0);ONE=F(1)
GRID=1<<42


def down(x):
    bound=x.lower()
    k=floor(float(bound)*GRID)-1
    while not ar(F(k,GRID))<=bound:
        k-=1
    return F(k,GRID)


def up(x):
    return -down(-x)


def split_at(b,q):
    row=list(b);left=[];right=[]
    while row:
        left.append(row[0]);right.append(row[-1])
        row=[(1-q)*x+q*y for x,y in zip(row[:-1],row[1:],strict=True)]
    return left,right[::-1]


def divide(b,n):
    cur=list(b)
    for remains in range(n,1,-1):
        left,cur=split_at(cur,F(1,remains));yield left
    yield cur


def derivative(b,h):
    return [(len(b)-1)*(y-x)/h for x,y in zip(b[:-1],b[1:],strict=True)] or [ZERO]


def extrema(b):
    return max(map(abs,b))


def advance(position,t,rate,h):
    """Composite use on each half, with the rigorous fourth derivative of exp(i theta)."""
    a,b=poly.split(t);left,mid,right=[ar(x) for x in (a[0],a[-1],b[-1])]
    f=extrema(rate);d=derivative(rate,h);g=extrema(d)
    dd=derivative(d,h);j=extrema(dd);k=extrema(derivative(dd,h))
    err=ar(h**5*(f**4+6*f*f*g+3*g*g+4*f*j+k)/2880)
    return [q+ar(h/6)*(getattr(left,fun)()+4*getattr(mid,fun)()+getattr(right,fun)())+(-err).union(err)
            for q,fun in zip(position,('sin','cos'),strict=True)]


def geometry(archive,n):
    import json
    d=json.loads(str(archive['data']));ref=json.loads(str(archive['rational_radius_definition']))
    L=poly.fraction(archive['L']);knots=[L*poly.fraction(v) for v in archive['spans']]
    count=len(knots);coef=archive['coefficients'][count:3*count].reshape(2,count)
    b=[list(map(poly.fraction,row)) for row in coef]
    c=[list(map(poly.fraction,row)) for row in archive['long_short_carriers']]
    w=list(map(poly.fraction,archive['weights_w']))
    T=[poly.fraction(z['angle']) for z in d['ports'][0]]
    X=[[ar(poly.fraction(v)) for v in z['position']] for z in d['ports'][0]]
    grid=[ZERO];out=[]
    for j,(left,right) in enumerate(zip(knots[:-1],knots[1:],strict=True)):
        rate=[poly.product(poly.product(w[j:j+2],k[j:j+2]),q[j:j+2]) for k,q in zip(c,b,strict=True)]
        if any(k[j]*k[j+1]<0 for k in c) or min(w[j:j+2])<0 or min(min(k[j:j+2]) for k in b)<=0:
            raise ValueError('A turn carrier zero was not isolated in a source span')
        tess=[list(divide(k,n)) for k in rate];h=(right-left)/n
        sign=[np.sign(k[j]+k[j+1]) for k in c]
        if sign==[1,1] and right>=F(71,10000):
            raise ArithmeticError('The known all-positive exclusion does not cover this cell')
        for k,fs in enumerate(zip(*tess,strict=True)):
            theta=[];pos=[]
            for i,f in enumerate(fs):
                t=poly.integral(f,T[i],h);T[i]=t[-1];t1,t2=poly.split(t);f1,f2=poly.split(f)
                mid=advance(X[i],t1,f1,h/2);X[i]=advance(mid,t2,f2,h/2)
                dh=ar(h/2);pos.append([q+(-dh).union(dh) for q in mid]);theta.append(frame.bounds(t))
            st=frame.state(ar(1),ar(0),ar(0),theta,pos,ar(0))
            delta=st[4];dN=[y-x for x,y in zip(*st[3],strict=True)]
            d=(theta[1]-theta[0])/2;m=(theta[0]+theta[1])/2;rt=ar(2).sqrt()
            spin=[z/rt for z in (d.cos(),d.sin(),m.cos(),-m.sin())]
            out.append(dict(rate=min(map(extrema,fs)),negative=bool(sign==[-1,-1]),D=delta,N=dN,T=st[2],spin=spin,
                        radius_lower=max(ZERO,down(2*frame.norm(delta)/arb.pi())),span=j,subcell=k))
            grid.append(left+(k+1)*h)
    return grid,out,[F(ref[k]) for k in ('p0','v0','p1','v1')]


def propagate(grid,lo,hi,p,v,reverse=False):
    a,b=p,p;l,r=v,v;out=[(a,b,l,r)]
    cuts=zip(grid[:-1],grid[1:],lo,hi,strict=True)
    if reverse:cuts=reversed(list(cuts))
    for x,y,lower,upper in cuts:
        h=y-x
        a,b=a+h*l+h*h*lower/2,b+h*r+h*h*upper/2
        l,r=l+h*lower,r+h*upper
        out.append((a,b,l,r))
    if reverse:return [(a,b,-r,-l) for a,b,l,r in reversed(out)]
    return out


def sinc(w):
    if abs(w).lower()>0:return w.sin()/w
    lower=max(ar(-1),(1-abs(w).upper()**2/6).lower())
    return lower.union(ar(1))


def impossible(z,p,v,data,B):
    """When even the most favorable p,v in this box fail, all larger K also fail."""
    K=ar(z);P=ar(p[0]).union(ar(p[1]));V=ar(v[0]).union(ar(v[1]));B=ar(B)
    length=arb.pi()*P/2;d=(B-K/B)/2
    c=-(B+K/B)/2
    A=[a+c*g for a,g in zip(data['N'],data['D'],strict=True)]
    R=[t-(V/P)*g for t,g in zip(data['T'],data['D'],strict=True)]
    if frame.operator_lower(A,R)>(length*d).upper():return True
    # Frames at the two coordinate mirrors determine a relative SO(3) rotation.
    # Taking both possible lifts allows all homotopy classes on the quarter arc.
    gain=arb.pi()/4;pc=P*c
    om=gain*frame.norm([pc,V]);s=sinc(om)
    q=data['spin'];dot=q[0]*om.cos()-gain*s*(q[2]*pc+q[3]*V)
    radius=gain*P*d
    if radius.upper()<arb.pi()/2 and abs(dot).upper()<radius.cos().lower():return True
    # Full-loop spin is fixed by extension over a smooth regular material pole.
    # Distance to any odd integer is 1-Lipschitz. A centered representative
    # plus half the enclosure width gives a lower bound on the distance.
    speed=frame.norm([V,pc]);central=F.from_float(float(speed.mid()))
    odd=2*round((central-1)/2)+1
    gap=ar(abs(central-odd))-abs(speed-ar(central))
    return bool(gap.lower()>(P*d).upper())


def moment_test(grid,lo,hi,pv):
    p0,v0,p1,v1=pv;L=grid[-1]
    m0=v1-v0;m1=p1-p0-L*v0
    def integrals(data):
        y,z=[ZERO],[ZERO]
        for a,b,c in zip(grid[:-1],grid[1:],data,strict=True):
            y.append(y[-1]+(b-a)*c);z.append(z[-1]+(b*b-a*a)*c/2)
        return y,z
    ints=[integrals(q) for q in (lo,hi)]
    best=(max(ints[0][0][-1]-m0,m0-ints[1][0][-1]),None)
    for i,(a,b) in enumerate(zip(grid[:-1],grid[1:],strict=True)):
        # An affine weight with one sign change. Include the stationary value
        # of both exact support gaps on each interior interval.
        probes=[a,(a+b)/2,b]
        for l,u in ((0,1),(1,0)):
            slope=(lo,hi)[l][i]-(lo,hi)[u][i]
            if slope:
                root=a+(m0-ints[l][0][i]-(ints[u][0][-1]-ints[u][0][i]))/slope
                if a<root<b:probes.append(root)
        for q in probes:
            T=m1+(q-L)*m0;caps=[]
            for l,u in ((0,1),(1,0)):
                yp,zp=ints[l];ym,zm=ints[u];c0,c1=(lo,hi)[l][i],(lo,hi)[u][i]
                Y=yp[i]+c0*(q-a);Z=zp[i]+c0*(q*q-a*a)/2
                V=ym[-1]-ym[i]-c1*(q-a);W=zm[-1]-zm[i]-c1*(q*q-a*a)/2
                caps.append(q*(Y+V)-(Z+W))
            for err,direction in ((caps[0]-T,'below'),(T-caps[1],'above')):
                if err>best[0]:best=(err,dict(zero=str(q),s=str(q),target=str(T),support=list(map(str,caps)),side=direction))
    return dict(exclusion=best[0]>0,largest_signed_excess=str(best[0]),excess=float(best[0]),witness=best[1])


def enclose(grid,g,pv,B,cfg):
    p0,v0,p1,v1=pv;L=grid[-1];b=ar(B)
    pu=[];pl=[];lo=[];hi=[]
    for x,y,c in zip(grid[:-1],grid[1:],g,strict=True):
        upper=min((ar(p0)*(b*ar(y)).cosh()+ar(abs(v0))*(b*ar(y)).sinh()/b).upper(),
                  (ar(p1)*(b*ar(L-x)).cosh()+ar(abs(v1))*(b*ar(L-x)).sinh()/b).upper())
        # All hard fixed curves in this input are opposite on (0.008,0.31)L;
        # the preceding positive-turn interval is excluded by the first-column theorem.
        top=up(upper);bot=c['radius_lower']
        if not 0<bot<=top:raise ArithmeticError('Physical arc endpoint separation or homogeneous bound invalid')
        h=min(B*B,B*c['rate']);pl.append(bot);pu.append(top);hi.append(top*h);lo.append(-top*h if c['negative'] else ZERO)
    history=[]
    for iteration in range(cfg['iterations']):
        forward=propagate(grid,lo,hi,p0,v0);back=propagate(grid,lo,hi,p1,-v1,True)
        nodes=[]
        for i,(f,r) in enumerate(zip(forward,back,strict=True)):
            q=(max(f[0],r[0]),min(f[1],r[1]),max(f[2],r[2]),min(f[3],r[3]))
            if q[0]>q[1] or q[2]>q[3]:
                return dict(status='all_radii_excluded_at_node',iteration=iteration,station=str(grid[i]),boxes=list(map(str,q)),history=history)
            nodes.append(q)
        changed=ZERO;upper_K=[]
        for i,(x,y,c) in enumerate(zip(grid[:-1],grid[1:],g,strict=True)):
            h=y-x;f,r=nodes[i:i+2]
            top=min(pu[i],max(f[1],r[1])+max(ZERO,-lo[i])*h*h/8)
            bot=max(pl[i],min(f[0],r[0])-max(ZERO,hi[i])*h*h/8)
            v=(max(f[2]+min(ZERO,lo[i])*h,r[2]-max(ZERO,hi[i])*h),min(f[3]+max(ZERO,hi[i])*h,r[3]-min(ZERO,lo[i])*h))
            if bot>top or v[0]>v[1]:
                return dict(status='all_radii_excluded_between_nodes',iteration=iteration,cell=[c['span'],c['subcell']],boxes=list(map(str,[bot,top,*v])),history=history)
            hmax=min(B*B,B*c['rate']);khi=hmax if c['negative'] else ZERO
            if khi and impossible(khi,(bot,top),v,c,B):
                left,right=ZERO,khi
                if impossible(ZERO,(bot,top),v,c,B):right=ZERO
                else:
                    for _ in range(cfg['curvature_bisections']):
                        mid=(left+right)/2
                        if impossible(mid,(bot,top),v,c,B):right=mid
                        else:left=mid
                khi=right
            lower=max(lo[i],-top*khi);upper=min(hi[i],top*hmax)
            changed=max(changed,lower-lo[i],hi[i]-upper)
            # Round outward between passes to keep rational numerators small.
            floor_grid=lambda a:F((a*GRID).__floor__(),GRID)
            ceil_grid=lambda a:-floor_grid(-a)
            pl[i],pu[i]=floor_grid(bot),ceil_grid(top);lo[i],hi[i]=floor_grid(lower),ceil_grid(upper);upper_K.append(float(khi))
        check=moment_test(grid,lo,hi,pv)
        history.append(dict(iteration=iteration,cells=len(g),max_acceleration_change=float(changed),largest_curvature_upper=max(upper_K),moments=check))
        if check['exclusion']:
            return dict(status='all_radii_excluded_by_end_moments',history=history)
    return dict(status='endpoint_moments_and_local_flow_boxes_still_intersect',history=history,
                radius_floor=min(map(float,pl)),radius_upper=max(map(float,pu)),
                acceleration_bounds=[min(map(float,lo)),max(map(float,hi))],
                certified_boxes=dict(grid=list(map(str,grid)),p_lower=list(map(str,pl)),p_upper=list(map(str,pu)),
                acceleration_lower=list(map(str,lo)),acceleration_upper=list(map(str,hi))))
