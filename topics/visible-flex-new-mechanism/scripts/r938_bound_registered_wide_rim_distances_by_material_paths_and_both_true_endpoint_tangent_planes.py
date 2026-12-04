"""Certified comparison of two registered hard rims, also allowing arbitrary horizontal coordinates at fixed height."""
from fractions import Fraction as Q
import numpy as np
from flint import arb
from scipy.optimize import brentq
import r938_enclose_a_single_material_height_speed_of_the_registered_wide_annulus_on_original_native_labels as base

a = base.a

def dot(x,y):
    return sum((v*w for v,w in zip(x,y)),arb(0))

def norm(x):
    return dot(x,x).sqrt()

def cross(x,y):
    return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)]

def unit(x):
    length=norm(x)
    if not length>0:raise ValueError('Singular hard tangent plane')
    return [v/length for v in x]

def folds(c,period,order):
    rows=[]
    for i in range(3):
        sums=[[Q(0),Q(0)] for _ in range(period)]
        for k,v in enumerate(c[:,i]):
            x,y=Q(float(v.real)),Q(float(v.imag))
            if order:x,y=-k*y,k*x
            sums[k%period][0]+=x;sums[k%period][1]+=y
        rows.append([(a(x),a(y)) for x,y in sums])
    return rows

def native_rim(native,cap,ring,lo,period):
    L=cap[-1];raw=native['jets'];N=raw.shape[2]
    if N%period:raise ValueError('Angles must be original native labels')
    src,_=base.build.trace_table(native,L,ring,float(lo))
    c,v,_=[x[0] for x in src.coefficients(np.array([float(lo)]))]
    folded=[folds(c,period,0),folds(v,period,0),folds(c,period,1)]
    angles=[2*arb.pi()*i/period for i in range(period)]
    shifts=[(t.cos(),t.sin()) for t in angles]
    ports=[];deviation=0.
    for j in range(period):
        fields=[]
        for k,table in enumerate(folded):
            values=[]
            for i,row in enumerate(table):
                fc=sum((x*shifts[(j*l)%period][0]-y*shifts[(j*l)%period][1] for l,(x,y) in enumerate(row)),arb(0))
                supplied=a(float(raw[ring,k,j*N//period,i]))*(a(L) if k==1 else 1)
                deviation=max(deviation,float(abs(supplied-fc).upper()))
                values.append(fc.union(supplied))
            fields.append(values)
        X,T,U=fields;ports.append((X,unit(cross(T,U))))
    return ports,deviation

def ell_integral(y,h,terms=64):
    # Integral sqrt((1-h^2 y^2)/(1-y^2)) dy. The Taylor coefficients of its
    # integrand in y^2 are positive by its logarithmic derivative and are <=1.
    z=y*y;w=h*h
    if not (0<w and w<1 and z<1):raise ValueError('Elliptic expansion out of range')
    prev,cur=arb(0),arb(1);coeff=[]
    for n in range(terms):
        coeff.append(cur/(2*n+1))
        prev,cur=cur,((2*n*(1+w)+1-w)*cur-2*w*(n-1)*prev)/(2*(n+1))
    p=arb(0)
    for c in reversed(coeff):p=p*z+c
    error=abs(y)*abs(z)**terms/((2*terms+1)*(1-abs(z)))
    return y*p+(-error).union(error)

def upper_rim(cap,hi,period):
    S,H,cut,h,axis,L=cap;S,H,cut,h,L=map(a,(S,H,cut,h,L))
    t=cut+(1-a(hi))*L/S;c,s=t.cos(),t.sin()
    if not c>0:raise ValueError('Polar graph crosses its equator')
    out=[]
    for j in range(period):
        u=2*arb.pi()*j/period;x,y=s*u.cos(),s*u.sin()
        if int(axis):x,y=y,-x
        w=(x/c).atan()/h;b=(1-y*y).sqrt();d=(1-h*h*y*y).sqrt()
        X=[S*h*b*w.sin(),S*ell_integral(y,h),H-S*h+S*h*b*w.cos()]
        N=[d*w.sin(),h*y,d*w.cos()]
        if int(axis):X=[-X[1],X[0],X[2]];N=[-N[1],N[0],N[2]]
        out.append((X,N))
    return out

def split(c):
    rows=[list(c)]
    while len(rows[-1])>1:rows.append([(x+y)/2 for x,y in zip(rows[-1][:-1],rows[-1][1:])])
    return [v[0] for v in rows],[v[-1] for v in reversed(rows)]

def radial_boxes(profile,state,depth):
    nodes=[list(map(a,v)) for v in state]
    for side,j in ((0,0),(1,-3)):
        for k in range(2):
            for b in range(3):nodes[k][j+b]=nodes[k][j+b].union(profile.bounds[side][k][b])
    cells=[]
    def recurse(h,al,p,d):
        if d:
            A,B=split(al);P,Q1=split(p)
            recurse(h/2,A,P,d-1);recurse(h/2,B,Q1,d-1)
        else:
            alo=min(v.lower() for v in al);ahi=max(v.upper() for v in al)
            plo=min(v.lower() for v in p);phi=max(v.upper() for v in p)
            if not (alo>0 and plo>0):raise ValueError('Degenerate reference in a radial interval')
            cells.append((h,1/ahi.sqrt(),1/alo.sqrt(),phi))
    for i in range(len(profile.x)-1):
        h=a(Q(float(profile.x[i+1]))-Q(float(profile.x[i])))
        c=[base.six(v[3*i:3*i+3],v[3*i+3:3*i+6],h) for v in nodes]
        recurse(h,*c,depth)
    return cells

def path_upper(cells,offset,period):
    # Choose constant angular speed on each radial cell. Binary proposals are normalized
    # by their actual integrated mass. The resulting path has exactly the target end angle.
    weights=np.array([[float(v.mid()) for v in row] for row in cells])
    dx,_,q,p=weights.T
    if offset==0:return sum((h*hi for h,_,hi,_ in cells),arb(0))
    D=2*np.pi*abs(offset)/period
    def speed(c):return c*q/(p*np.sqrt((p-c)*(p+c)))
    c=brentq(lambda c:dx@speed(c)-D,0,np.nextafter(min(p),0.),xtol=2e-14)
    rates=[a(float(v)) for v in speed(c)]
    mass=sum((h*b for (h,_,_,_),b in zip(cells,rates)),arb(0))
    delta=2*arb.pi()*abs(offset)/period
    return sum((h*(q*q+(p*b*delta/mass)**2).sqrt() for (h,_,q,p),b in zip(cells,rates)),arb(0))

def turn_loss(sine,half,B):
    beta=max(arb(0),sine.lower())
    # A directed lower clamp avoids calling asin on a last-bit interval wider than [0,1].
    if beta>=1:beta=arb(1)
    theta=beta.asin()
    leg=min(half.lower(),(theta/B).lower())
    if not leg>0:return arb(0)
    return leg-(theta.sin()-(theta-B*leg).sin())/B

def comparison(left,right,B,length,epsilon):
    X,N=left;Y,M=right;D=[v-u for u,v in zip(X,Y)];d=norm(D)
    if not d>0:raise ValueError('Coincident hard endpoints')
    ray=[v/d for v in D]
    # Optimize a supporting projection numerically; every chosen direction is
    # then unit normalized over Arb. Global shortest-path end velocities lie
    # in these two tangent planes, irrespective of travel outside the annulus.
    bm=float(B.mid());dm=float(d.mid());u=np.array([float(x.mid()) for x in ray])
    n=np.array([float(x.mid()) for x in N]);m=np.array([float(x.mid()) for x in M])
    def best(s):
        s=s/np.linalg.norm(s)
        beta=np.arcsin(np.clip(np.abs([n@s,m@s]),0,1))
        length=np.minimum(dm/2,beta/bm)
        return dm*(s@u)+np.sum(length-(np.sin(beta)-np.sin(beta-bm*length))/bm)
    from scipy.optimize import minimize
    trial=minimize(lambda y:-best(u+y[0]*n+y[1]*m),[0.,0.],method='Nelder-Mead',
                   options={'maxiter':45,'xatol':2e-6,'fatol':1e-10})
    w=unit([a(float(x)) for x in u+trial.x[0]*n+trial.x[1]*m])
    def evaluate(v):
        return dot(v,D)+turn_loss(abs(dot(N,v)),d/2,B)+turn_loss(abs(dot(M,v)),d/2,B)
    low=max(evaluate(ray).lower(),evaluate(w).lower(),d.lower())
    diff=low-(1+epsilon).sqrt()*length.upper()
    return diff,dict(chord=str(d),full_geodesic_lower=str(low),explicit_material_curve_upper=str(length.upper()),
                    difference_lower=str(diff.lower()),epsilon_required_lower=str(((low/length.upper())**2-1).lower()))

def read(native,definition,knots,state,cap,ring,settings):
    P=int(settings['period']);depth=int(settings['depth']);eps=a(Q(1,1000000));lo,hi=map(float,knots[[0,-1]])
    L=cap[-1];edges=base.build.Edges(definition['controls'],Q(float(native['t'][ring]))-Q(float(L))*Q(lo),L,cap[0],cap[2])
    profile=base.build.Profiles(edges,knots,settings['K'])
    left,deviation=native_rim(native,cap,ring,lo,P);right=upper_rim(cap,hi,P)
    # The reflected copies of a hard point are actual points of the hard parts.
    poles=2*a(float(cap[1]));diam=poles.lower()
    for x,_ in left+right:diam=max(diam,2*norm(x).lower()) if settings['central_inversion'] else diam
    B=(arb(10)/diam).upper()
    cells=radial_boxes(profile,state,depth);records=[];best=None
    for k in settings['offsets']:
        length=path_upper(cells,k,P);one=None
        for j in range(P):
            gap,q=comparison(left[j],right[(j+k)%P],B,length,eps)
            if one is None or gap.lower()>one[0]:
                one=(gap.lower(),dict(q,bottom=j,top=(j+k)%P,offset=k,period=P))
        records.append(one[1])
        if best is None or one[0]>best[0]:best=one
    return dict(strict_failure=bool(best[0]>0),best=best[1],offset_records=records,radial_cells=len(cells),pairs=P*len(records),
                native_original_labels=len(native['u']),lower_jet_hull_deviation=deviation,diameter_lower=str(diam),
                curvature_upper_from_reach=str(B),radial_length_lower=str(sum((h*lo1 for h,lo1,_,_ in cells),arb(0)).lower()),
                rules='A piecewise constant angular speed is normalized on the complete radial path. The full embedded-surface shortest curve pays the two tangent-plane losses on disjoint end segments, even when it leaves the tested annulus.')
