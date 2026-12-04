"""All angular pairs and all tangent-plane test directions on a two-ended wide radial reference."""
from fractions import Fraction as Q
import numpy as np
from flint import arb
import r938_bound_registered_wide_rim_distances_by_material_paths_and_both_true_endpoint_tangent_planes as gate
from r938_choose_the_inverse_radial_lapse_and_material_radius_under_two_separate_full_bernstein_gauss_cones import curvature
a=gate.a

def field_bound(c,order):
    # Full binary complex positive-frequency field. L1 in spatial coordinates
    # and then in frequency bounds the Euclidean magnitude uniformly.
    b=sum((k**order*(abs(Q(float(v.real)))+abs(Q(float(v.imag))))
           for k,row in enumerate(c) for v in row),Q(0))
    return a(b)

def lower_boxes(native,cap,ring,lo,M):
    src,_=gate.base.build.trace_table(native,cap[-1],ring,float(lo))
    c,v,_=[x[0] for x in src.coefficients(np.array([float(lo)]))]
    db=arb.pi()/M
    C2=field_bound(c,2);T1=field_bound(v,1)
    folded=[gate.folds(c,M,0),gate.folds(v,M,0),gate.folds(c,M,1)]
    trig=[((2*arb.pi()*i/M).cos(),(2*arb.pi()*i/M).sin()) for i in range(M)]
    out=[]
    for j in range(M):
        X,T,U=[[sum((x*trig[(j*k)%M][0]-y*trig[(j*k)%M][1] for k,(x,y) in enumerate(row)),arb(0))
                  for row in data] for data in folded]
        raw=gate.cross(T,U);area=gate.norm(raw);ut=gate.norm(U);tt=gate.norm(T)
        change=db*(C2*tt+T1*ut)+db**2*T1*C2
        if not change<area:raise ValueError('The orientation enclosure needs a smaller angular cell')
        out.append((X,gate.unit(raw),db*(ut+db*C2/2),(change/area).asin()))
    return out

def geom_envelope(native,cap,ring,lo,hi,M):
    A=lower_boxes(native,cap,ring,lo,M);tops=gate.upper_rim(cap,hi,M)
    S,H,cut,h,axis,L=cap;S,H,cut,h,L=map(a,(S,H,cut,h,L))
    theta=cut+(1-a(hi))*L/S;s=theta.sin();cs=theta.cos();d=(1-h*h*s*s).sqrt()
    delta=arb.pi()/M;dx=S*s*delta
    da=s*((1/(h*cs))**2+(h/d)**2).sqrt()*delta
    # All reported geometric upper bounds use the more demanding curvature
    # cap 1/.32 and also apply to the previous reach test with cap 10/(2H).
    B=a(Q(25,8));q=10**8;steps=128;angle=arb.pi()/(2*steps)
    # Every conversion to fixed-point is biased by an entire unit after the
    # floating approximation. Values are < 10^10 here, well inside 53 bits.
    def up(x):
        val=float(x.upper())*q
        if not abs(val)<1e10:raise ValueError('Fixed-point range exceeded')
        return int(np.ceil(val))+1
    def angle_index(sine,error):
        v=min(arb(1),abs(sine).upper());u=(v.asin()+error)/angle
        return min(steps,int(np.ceil(float(u.upper())))+1)
    cos=np.array([up((angle*k).cos()) for k in range(steps)],dtype=np.int64)
    f=np.array([up((k*angle-(k*angle).sin())/B) for k in range(steps+1)],dtype=np.int64)
    shifts=np.arange(1,steps+1)
    bound=[];origins=[]
    for k in range(M//2+1):
        dri=[];nr=[];mr=[];inflate=[]
        # Both signs and absolute angles. Native binary Fourier data need no assumed exact reflection.
        for sign in ({1,-1} if 0<k<M//2 else {1}):
            for j,(x,n,rx,rn) in enumerate(A):
                y,m=tops[(j+sign*k)%M];D=[b-a0 for a0,b in zip(x,y)];d0=gate.norm(D)
                if not d0>0:raise ValueError('Coincident hard reference centers')
                u=[b/d0 for b in D];dri.append(up(d0));inflate.append(up(rx+dx))
                nr.append(angle_index(gate.dot(u,n),rn));mr.append(angle_index(gate.dot(u,m),da))
        di=np.array(dri,dtype=np.int64)
        if di.max()>5*q:raise ValueError('Support bound outside fixed-point product range')
        # psi in [0,pi/2]; for later psi the chord projection is nonpositive.
        # Integer numerators <= (5q+1)(q+2); int64 accumulates without overflow.
        costs=(di[:,None]*cos[None,:]+q-1)//q
        costs+=f[np.minimum(steps,np.asarray(nr)[:,None]+shifts)]
        costs+=f[np.minimum(steps,np.asarray(mr)[:,None]+shifts)]
        upper=np.asarray(inflate)+np.maximum(costs.max(axis=1),2*f[-1])
        arg=int(upper.argmax());bound.append(int(upper[arg]));origins.append(arg%M)
    return bound,q,dict(angle_cells=M,pair_cells=M*M,support_direction_bins=steps,
        max_lower_displacement=str(max(x[2].upper() for x in A)),max_lower_normal_angle=str(max(x[3].upper() for x in A)),
        max_upper_displacement=str(dx.upper()),max_upper_normal_angle=str(da.upper()),charge_curvature_upper='25/8',
        worst_lower_center_by_offset=origins)

def smooth(x):
    return x**3*(10+x*(-15+6*x))

def window(t,knots,rise):
    t0,t1=map(Q,map(float,knots[[0,-1]]));d=t1-t0;l=t0+d*Q(1,128);r=t1-d*Q(1,128);w=d*rise
    if t<=l or t>=r:return arb(0)
    if t<l+w:return smooth(a((t-l)/w))
    if t>r-w:return smooth(a((r-t)/w))
    return arb(1)

def cells(profile,state,depth,rise):
    xx=[Q(float(x)) for x in profile.x];n=len(xx)
    nodes=[[a(float(x)) for x in row] for row in state]
    for side,j in ((0,0),(1,-3)):
        for k in range(2):
            for b in range(3):nodes[k][j+b]=nodes[k][j+b].union(profile.bounds[side][k][b])
    out=[];L=xx[-1]-xx[0];l=xx[0]+L*Q(1,128);r=xx[-1]-L*Q(1,128);w=L*rise
    def rng(v):return min(x.lower() for x in v).union(max(x.upper() for x in v))
    def run(t,s,sets,depth):
        if depth:
            parts=[gate.split(c) for c in sets];u=(t+s)/2
            run(t,u,[ab[0] for ab in parts],depth-1);run(u,s,[ab[1] for ab in parts],depth-1)
        else:
            alpha,p,pt,cur=map(rng,sets);cv=[window(q,profile.x,rise) for q in [t,s]+[k for k in (l,l+w,r-w,r) if t<k<s]]
            b=rng(cv);bp=arb(0)
            for t0,sign in ((l,1),(r-w,-1)):
                if t>=t0+w or s<=t0:continue
                x=a(max(Q(0),(t-t0)/w)).union(a(min(Q(1),(s-t0)/w)))
                v=sign*30*x*x*(1-x)**2/a(w)
                bp=bp.union(v) if t<t0 or s>t0+w or bp!=arb(0) else v
            if not alpha>0 or not p>0:raise ValueError('Nonpositive old profile')
            out.append((a(s-t),alpha,p,pt,cur,b,bp))
    for i in range(n-1):
        h=a(xx[i+1]-xx[i]);al,p=[gate.base.six(v[3*i:3*i+3],v[3*i+3:3*i+6],h) for v in nodes]
        pt=[5*(w-v)/h for v,w in zip(p[:-1],p[1:])]
        run(xx[i],xx[i+1],[al,p,pt,curvature(al,p,h)],depth)
    return out

def certificate(table,gamma,K):
    G=a(gamma);margin=arb(100);length=arb(0)
    for d,al,p,pt,cur,b,bp in table:
        rho=1+G*b
        numerator=cur*rho-al*pt*G*bp
        margin=min(margin,(a(K)*p*rho**3-abs(numerator)).lower())
        length+=d*rho/al.sqrt()
    return bool(margin>0),str(margin),str(length)

def calibration(table,P,angles,raw,q,samples):
    # b<=P on the annular region and true shoulder p>=1. The far reflected
    # polar disk first occurs at distance at least the new annular length>b.
    br=min([arb(1),P.lower()]+[r[2].lower() for r in table])
    L=sum((d/al.sqrt() for d,al,_,_,_,_,_ in table),arb(0))
    if not L>br:raise ValueError('The complementary polar disk can reach the proposed clipped cone')
    slopes=np.linspace(0,1,samples)
    out=[]
    for k,v in enumerate(raw):
        # Any angular pair in the cell has shortest circle difference >=delta.
        delta=2*arb.pi()*max(0,k-1)/angles
        capped=br if k<=1 else br*(delta/2).sin()/(delta/2)
        lines=[]
        for f in slopes:
            c=a(Q(float(f)))*capped.lower()*(1-a(Q(1,2**30)))
            base=c*delta;slope=arb(0)
            for d,al,p,_,_,b,_ in table:
                frac=c/p.lower()
                mu=(1-frac**2).sqrt()
                val=d*mu/al.upper().sqrt()
                base+=val;slope+=val*b.lower()
            lines.append((base.lower(),slope.lower()))
        out.append((a(Q(v,q)),lines))
    return out,str(br)

def phase_margin(lines,gamma):
    vals=[(max((base+a(gamma)*slope).lower() for base,slope in opts)-goal).lower() for goal,opts in lines]
    ix=min(range(len(vals)),key=lambda i:float(vals[i].lower()))
    return min(vals),ix
