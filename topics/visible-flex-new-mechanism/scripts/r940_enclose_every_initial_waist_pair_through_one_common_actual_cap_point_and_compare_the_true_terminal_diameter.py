"""Directed initial path bounds on the whole fifth waist for an arbitrary terminal waist clock."""
from pathlib import Path
from fractions import Fraction
from math import comb, factorial, isqrt
import hashlib
import json
import sys
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from flint import arb, ctx
from r940_enclose_the_winning_off_axis_waist_pair_and_each_short_initial_world_chord_in_the_actual_fifth_cap import InitialPosition, ar, hull, out
from r940_register_the_new_convex_hull_initial_metric_to_the_actual_complete_macro_cap_by_two_positive_time_dependent_disk_shears import NR, NU, kn, LFT, WIDTH, ETA
from r940_install_the_equal_arclength_waist_frame_of_the_changed_initial_world_on_the_complete_registered_spatial_chord_movie import restore, diameter_radius
from r940_release_all_signed_time_knots_of_the_physical_closed_waist_inside_the_true_macro_and_curvature_windows_of_the_attained_cap import signed_angular_data, confirm, TIMES
from r940_change_the_initial_induced_metric_and_all_fifth_sphere_caps_with_positive_vertical_profiles_and_an_integrated_global_diameter_constraint import bank, initial_material

def exact(x):
    return Fraction.from_float(float(x))

def cardinal(x, degree):
    shifted=x+Fraction(degree+1,2)
    if shifted<=0 or shifted>=degree+1:return Fraction()
    return sum((-1)**j*comb(degree+1,j)*max(Fraction(),shifted-j)**degree for j in range(degree+2))/factorial(degree)

def periodic(x,j,n,degree):
    return cardinal((x-j+Fraction(n,2))%n-Fraction(n,2),degree)

def radial(knots,x):
    if not 0<x<1:return [Fraction()]*(len(knots)-12)
    bases=[Fraction(int(a<=x<b)) for a,b in zip(knots,knots[1:])]
    for k in range(1,6):
        values=[]
        for j in range(len(bases)-1):
            s=Fraction()
            if knots[j+k]>knots[j]:s+=(x-knots[j])*bases[j]/(knots[j+k]-knots[j])
            if knots[j+k+1]>knots[j+1]:s+=(knots[j+k+1]-x)*bases[j+1]/(knots[j+k+1]-knots[j+1])
            values.append(s)
        bases=values
    return bases[3:-3]

class CurrentInitial:
    def __init__(self,root,W,arc):
        self.base=InitialPosition(root,arc)
        self.kn=list(map(exact,kn))
        self.shared=np.asarray(W.s)
        self.N=bank.N
        self.K=bank.K
        if self.shared.shape!=((self.N-3)*self.K,3) or np.any(W.F.parent[0]) or np.any(W.c[0]) or np.any(W.F.mc[0]):
            raise ValueError('initial coefficient or material map differs from the represented world')
        self.rows=[]
        self.moments=[]
        C=W.F.O.c
        if C.shape!=(NR*NU,7):raise ValueError('unexpected convex hull field')
        yy,uu=np.meshgrid(ETA*np.linspace(.14,.86,NR),2*np.pi*np.arange(NU)/NU,indexing='ij')
        self.cache={}
        self.waist=self.base.w.H[0,0]
        if len(self.waist)!=len(self.base.w.k):raise ValueError('different frozen waist Fourier frame')
        for i,(y,u,row) in enumerate(zip(yy.ravel(),uu.ravel(),C)):
            value=[arb(0) for _ in range(3)]
            for c,(dy,dv) in zip(row,((-.17,0.),(.17,0.),(0.,-.57),(0.,.57),(.15,1.05),(-.15,-1.05),(0.,np.pi))):
                if c==0.:continue
                p=float(np.clip(y+dy,.001,ETA))
                angle=hull(ar(float(u+dv)),2*arb.pi()*(i%NU)/NU+(arb.pi() if dv==np.pi else ar(dv)))
                z=self.base.point(p,angle)
                for j in range(3):value[j]+=ar(c)*z[j]
            self.rows.append(hull(sum((ar(w) for w in row),arb(0)),ar(W.F.O.rows[i])))
            self.moments.append([hull(v,ar(x)) for v,x in zip(value,W.F.O.q[i])])
    def point(self,y,v):
        y=exact(y);v=Fraction(v)%1;key=y,v
        if key in self.cache:return self.cache[key]
        theta=2*arb.pi()*ar(v)
        if y==0:
            # All later local fields and the shared initial stencil have zero trace on the waist.
            x=theta.cos();z=theta.sin()
            for m,c in zip(self.base.w.k,self.waist):
                t=int(m)*theta;sn=t.sin();cs=t.cos()
                x+=ar(c.real)*cs-ar(c.imag)*sn;z+=ar(c.real)*sn+ar(c.imag)*cs
            result=[self.base.scale*x,self.base.scale*z,hull(ar(Fraction(1,40)),ar(.025))]
            if not all(t.is_finite() for t in result):raise ArithmeticError(('nonfinite exact Fourier seam',str(v)))
            self.cache[key]=result;return result
        X=self.base.point(float(y),theta)
        b=radial(self.kn,(y-exact(LFT))/exact(WIDTH))
        c=[periodic(NU*v,j,NU,5) for j in range(NU)]
        w=arb(0);off=[arb(0) for _ in range(3)]
        for i,h in enumerate(b):
            if not h:continue
            for j,t in enumerate(c):
                if not t:continue
                k=i*NU+j;s=ar(h*t);w+=s*self.rows[k]
                for l in range(3):off[l]+=s*self.moments[k][l]
        X=[(1-w)*x+d for x,d in zip(X,off)]
        s=(y-exact(.006))*self.N/exact(.982-.006)
        for i in range(2,self.N-1):
            a=cardinal(s-i,3)
            if not a:continue
            for j in range(self.K):
                b=periodic(self.K*v,j,self.K,3)
                if not b:continue
                weight=ar(a*b);co=self.shared[(i-2)*self.K+j]
                for l in range(3):X[l]+=weight*ar(co[l])
        if not all(t.is_finite() for t in X):raise ArithmeticError(('nonfinite initial position',float(y),str(v),[str(z) for z in X]))
        self.cache[key]=X
        return X

def length(x,y):
    return sum(((a-b)**2 for a,b in zip(x,y)),arb(0)).sqrt()

def terminal_dimensions(root,aux,rim,c):
    from r940_enclose_the_two_true_curvature_radius_endpoints_of_a_material_turning_profile_on_the_changed_closed_equal_speed_waist import terminal_box,bounds,two_versions
    arc=np.load(next(root.rglob('true-015-material-waist-angular-brackets.npz')))
    P=bounds(*map(ar,arc['P']));scale=two_versions(rim.p.scale[0],2*arb.pi()/P)
    rho,_=terminal_box(rim,aux,P,scale);n=4096;h=arb.pi()/(2*n);d=len(c)-1
    A=arb(0);B=arb(0);mass=arb(0)
    for i in range(n):
        th=h*bounds(ar(i),ar(i+1));x=th.sin()**2
        f=(2*th).sin()*sum((ar(z)*comb(d,j)*x**j*(1-x)**(d-j) for j,z in enumerate(c)),arb(0))
        a=th+f;ds=h*rho(th)
        A+=ds*a.sin();B+=ds*a.cos();mass+=ds
    return A,B,4*mass

def rolling_diameter(perimeter,B,r):
    width=(B-r).upper()
    if not width>0:raise ArithmeticError('inner planar region has no positive strip width')
    lo=Fraction();hi=Fraction(4)
    for _ in range(42):
        m=(lo+hi)/2;v=ar(m)
        cap=2*arb.pi()*v if v<=width else 4*((v*v-width*width).sqrt()+v*(width/v).asin())
        if 2*arb.pi()*r+cap<perimeter:lo=m
        else:hi=m
    return (2*(r+ar(lo))).lower()

def integer_upper(x):
    k=int(np.ceil(float(x.upper())))+1
    while not ar(k)>x:k+=1
    return k

def upper_paths(body,n,segments,R,vmax):
    scale=1<<22;unit=1<<26
    coord=[(1.-2.**-16,Fraction())]
    arms=[]
    for i in range(n):
        line=[0]
        for j in range(1,segments+1):
            line.append(len(coord))
            coord.append((float(1.-(j/segments)**2),Fraction(i,n)))
        arms.append(line)
    grid=[body.point(y,v) for y,v in coord]
    centers=[tuple(int(round(float(x.mid())*scale)) for x in q) for q in grid]
    errors=[max(integer_upper(abs(scale*x-c)) for x,c in zip(q,ct)) for q,ct in zip(grid,centers)]
    edges={tuple(sorted((i,j))) for line in arms for i,j in zip(line,line[1:])}
    # Neighbor search only supplies candidate edges. Every accepted length is checked from its directed integer box.
    tree=cKDTree(np.asarray(centers,dtype=float))
    _,idx=tree.query(centers,k=min(36,len(centers)))
    for i,row in enumerate(idx):
        for j in row:
            if int(j)!=i:edges.add(tuple(sorted((i,int(j)))))
    # Retain cross-meridian edges even when tiny polar steps would occupy the nearest-neighbor list.
    for i,line in enumerate(arms):
        for step in (1,2,4):
            for a,b in zip(line[1:],arms[(i+step)%n][1:]):edges.add(tuple(sorted((a,b))))
    costs={};cache={};rows=[];cols=[];values=[];longest=0
    for i,j in sorted(edges):
        w=errors[i]+errors[j]
        d2=sum((abs(x-y)+w)**2 for x,y in zip(centers[i],centers[j]))
        d=isqrt(d2)
        if d*d<d2:d+=1
        if d not in cache:
            val=ar(d)/scale
            cache[d]=integer_upper(unit*2*R*(val/(2*R)).asin()) if val<2*R else None
        cost=cache[d]
        if cost is None:continue
        rows.extend((i,j));cols.extend((j,i));values.extend((cost,cost))
        costs[i,j]=cost;longest=max(longest,d)
    rim=np.array([q[-1] for q in arms])
    g=csr_matrix((values,(rows,cols)),shape=(len(coord),len(coord)))
    if len(coord)*max(values,default=0)>=2**52:raise ArithmeticError('integer path sum would not be exactly represented')
    D,parents=dijkstra(g,indices=rim,return_predecessors=True)
    if not np.isfinite(D[:,rim]).all():return dict(unresolved='disconnected proposed upper graph',nodes=len(grid))
    if not np.all(D[np.isfinite(D)]==np.rint(D[np.isfinite(D)])):raise ArithmeticError('noninteger shortest path')
    # Independently verify the full predecessor trees used by the finite corner upper bounds.
    for m,source in enumerate(rim):
        for k in range(len(grid)):
            if k==source or not np.isfinite(D[m,k]):continue
            p=int(parents[m,k])
            if p<0 or (min(p,k),max(p,k)) not in costs or D[m,p]+costs[min(p,k),max(p,k)]!=D[m,k]:
                raise ArithmeticError('unverified path predecessor')
    d=D[:,rim].astype(np.int64);shift=np.roll(d,-1,axis=1);shift2=np.roll(d,-1,axis=0)
    caps=np.minimum(d+np.roll(shift,-1,axis=0),shift+shift2)
    i,j=map(int,np.unravel_index(np.argmax(caps),caps.shape));mx=int(caps[i,j])
    anchors={(0,n//2),(n//4,3*n//4)}
    anchors.update(((i+a)%n,(j+b)%n) for a in (0,1) for b in (0,1))
    paths=[]
    for a,b in sorted(anchors):
        k=int(rim[b]);seq=[k]
        while k!=rim[a]:
            k=int(parents[a,k]);seq.append(k)
        paths.append(dict(boundary_indices=[a,b],integer_cost=int(d[a,b]),cost_unit=unit,
                          material_points=[[float(coord[k][0]),str(coord[k][1])] for k in reversed(seq)],
                          integer_world_boxes=[[list(centers[k]),errors[k]] for k in reversed(seq)],coordinate_unit=scale))
    h=2*arb.pi()*vmax/n;up=h+ar(mx)/(2*unit)
    # All pairs may also go through the same actual material point with distinct incoming and outgoing spokes.
    u=D[:,0].astype(np.int64);star=h+ar(int(max(u+np.roll(u,-1))))/unit
    return dict(bound=up.upper(),star=star.upper(),nodes=len(grid),edges=len(costs),paths=paths,
                maximum_rounding_radius=Fraction(max(errors),scale),longest_edge=Fraction(longest,scale))

def main(root,aux,output):
    ctx.prec=512;W,rim,_,_,_=restore(root,aux)
    af=next(root.rglob('true-015-material-waist-angular-brackets.npz'))
    if hashlib.sha256(af.read_bytes()).hexdigest()!='2ab9b038108b63ffb259eea1aa3f46ecbedb2b04f8fbb6333d1bbc35c05dcf29':
        raise ValueError('different frozen waist')
    arc=np.load(af);body=CurrentInitial(root,W,arc)
    ys=np.array([.0625,.21875,.34375,.5,.5625,.8125,.9375,.99609375]*2);vs=np.arange(16)/16
    test=[body.point(y,exact(v)) for y,v in zip(ys,vs)]
    xyz,_=initial_material(W,ys,vs)
    err=max(abs(float(a.mid())-x) for q,z in zip(test,xyz) for a,x in zip(q,z))
    # A second direct check uses the actual world object at nonsingular material points.
    zmodel=W.any(0.,np.c_[ys,vs]).z[:,0]
    err=max(err,float(np.max(abs(zmodel-xyz))))
    if not np.isfinite(err) or err>2.e-6:raise ArithmeticError(('independent true world position disagrees',err))
    _,budget=diameter_radius(W.s)
    parent=json.loads(next(aux.rglob('whole_five_step_world_with_literal_disk_extension_of_its_new_waist_and_actual_three_component_corrections.json')).read_text())
    signed=json.loads(next(aux.rglob('signed_waist_angle_changes_at_every_true_time_knot_on_the_complete_attained_fifth_sphere.json')).read_text())
    coeff=np.asarray(signed['controls'])
    if not signed.get('independent') or not signed['steps'][-1]['waist']['certified'] or not np.array_equal(coeff,np.asarray(signed['steps'][-1]['controls'])) or len(coeff)!=len(TIMES) or np.any(coeff[0]):
        raise ValueError('the actual signed physical terminal profile is unidentified')
    data=signed['moment_enclosures']
    A,B,perimeter=terminal_dimensions(root,aux,rim,coeff[-1])
    vmax=ar(data['initial_waist_speed_upper'])
    left=body.point(0.,0);right=body.point(0.,Fraction(1,2))
    chord=abs(left[0]-right[0]).lower()
    inner=2*ar(data['initial_centered_inradius_lower'])
    chord=max(chord,inner)
    if not chord.is_finite():raise ArithmeticError(('nonfinite directed diameter witness',str(chord),str(inner),[str(x) for x in left],[str(x) for x in right]))
    unit=1<<28;floor=int(np.floor(float(chord.lower())*unit/10))-1
    while not 10*ar(floor)/unit<chord:floor-=1
    R=ar(floor)/unit
    if not R>ar(Fraction(9,50)):raise ArithmeticError(('unproved initial reach floor',out(chord)))
    eps=ar(Fraction(1,1000000));K=((1+eps)/(1-eps)).sqrt()
    # A different convex terminal profile may be tested under these explicit perimeter and width hypotheses.
    Bmax=ar(data['initial_short_axis_upper'])-ar(Fraction(3,10))*chord.lower()
    uniform=rolling_diameter(perimeter.lower(),Bmax,R)
    file=output/'proved_all_waist_distance_star_of_the_actual_initial_world_and_true_terminal_chord.json'
    output.mkdir(exist_ok=True)
    rec=dict(initial_diameter_upper=budget['diameter_upper'],initial_diameter_lower=out(chord),required_reach=out(R),
             terminal_long_chord=out(2*A),terminal_short_width=out(2*B),terminal_perimeter=out(perimeter),
             alternative_profile_short_halfwidth_upper=out(Bmax),alternative_profile_diameter_lower=out(uniform),
             midpoint_position_error=err,upper_initial_rim_speed=out(vmax),stages=[])
    def save():file.write_text(json.dumps(rec))
    save()
    for n,segments in ((16,16),(32,24),(64,32),(128,40)):
        q=upper_paths(body,n,segments,R,vmax)
        if 'unresolved' in q:
            rec['stages'].append(q);save();continue
        bound=min(q['bound'],q['star']);delta=2*A.lower()-K*bound;uniform_delta=uniform-K*bound
        ratio=2*A.lower()/bound;minimum=(ratio**2-1)/(ratio**2+1)
        ans=dict(waist_arcs=n,samples_per_meridian=segments,nodes=q['nodes'],edges=q['edges'],
                 longest_physical_edge_upper=str(q['longest_edge']),maximum_component_rounding_radius=str(q['maximum_rounding_radius']),
                 complete_graph_upper=out(q['bound']),one_center_upper=out(q['star']),all_initial_rim_pairs_upper=out(bound),
                 fixed_terminal_margin=out(delta),conditional_free_metric_epsilon_lower=out(minimum),
                 alternative_profile_margin=out(uniform_delta),excludes_one_ppm=bool(delta>0),supporting_paths=q['paths'])
        rec['stages'].append(ans);save()
        print('TRUE INITIAL RIM ALL-PAIR UPPER AND TERMINAL CHORD',json.dumps({k:v for k,v in ans.items() if k!='supporting_paths'}),flush=True)
        if delta>0 and (uniform_delta>0 or n>=64):break
    if not any('all_initial_rim_pairs_upper' in z for z in rec['stages']):raise ArithmeticError('no resolved spatial path graph')
    rec['unique_position_boxes']=len(body.cache);save()
    print('FINAL CONTINUOUS MATERIAL-CLOCK DIAMETER TEST',json.dumps({k:v for k,v in rec['stages'][-1].items() if k!='supporting_paths'}),flush=True)



def normalized_initial_arc(v,arc):
    v=Fraction(v)%1;q=int(4*v);u=4*v-q
    if q%2:u=1-u
    j=u*int(arc['n'])
    if j.denominator!=1:raise ValueError('a material path endpoint is not a saved initial arclength node')
    z=hull(ar(arc['S0lo'][int(j)]),ar(arc['S0hi'][int(j)]))/hull(*map(ar,arc['P']))
    return ar(Fraction(q+1,4))-z if q%2 else ar(Fraction(q,4))+z

def exact_height_primitive(knots,c,degree):
    from bisect import bisect_right
    edges=list(map(exact,knots));values=list(map(exact,c))
    if min(values)<=-1:raise ArithmeticError('nonpositive initial world height slope')
    t=[edges[0]]*degree+edges+[edges[-1]]*degree
    if len(t)-degree-1!=len(values):raise ValueError('height control count')
    a=[Fraction()]
    for i,v in enumerate(values):a.append(a[-1]+v*(t[i+degree+1]-t[i])/(degree+1))
    tt=[t[0]]+t+[t[-1]];k=degree+1
    def positive(x):
        if x<=edges[0]:return x
        if x>=edges[-1]:return x+a[-1]
        i=bisect_right(tt,x)-1
        b=a[i-k:i+1]
        for j in range(1,k+1):
            for l in range(k,j-1,-1):
                u=(x-tt[i-k+l])/(tt[i+l-j+1]-tt[i-k+l])
                b[l]=(1-u)*b[l-1]+u*b[l]
        return x+b[k]
    return lambda z:positive(z) if z>=0 else -positive(-z)

def height_path_upper(path,primitive,R):
    # Cauchy--Schwarz integrates the true squared height slope exactly between uncertain heights.
    scale=path['coordinate_unit']
    old=path['integer_world_boxes']
    length=arb(0)
    for (p,e),(q,f) in zip(old,old[1:]):
        xy=sum(Fraction((abs(p[j]-q[j])+e+f)**2,scale*scale) for j in (0,1))
        a=Fraction(min(p[2]-e,q[2]-f),scale);b=Fraction(max(p[2]+e,q[2]+f),scale)
        dz2=(b-a)*(primitive(b)-primitive(a))
        if dz2<0:raise ArithmeticError('nonmonotone integrated squared slope')
        chord=ar(xy+dz2).sqrt()
        if not chord<2*R:return None
        length+=2*R*(chord/(2*R)).asin()
    return length.upper()

def terminal_projection_tables(rim,aux,arc,c,R,panels,quarters,ndirs,unit):
    from r940_enclose_the_two_true_curvature_radius_endpoints_of_a_material_turning_profile_on_the_changed_closed_equal_speed_waist import terminal_box,two_versions
    P=hull(*map(ar,arc['P']));scale=two_versions(rim.p.scale[0],2*arb.pi()/P)
    rho,_=terminal_box(rim,aux,P,scale);h=arb.pi()/(2*panels);d=len(c)-1
    ss=[arb(0)];xs=[];ys=[arb(0)];normals=[]
    for j in range(panels):
        th=h*hull(ar(j),ar(j+1));x=th.sin()**2
        theta=th+(2*th).sin()*sum((ar(v)*comb(d,k)*x**k*(1-x)**(d-k) for k,v in enumerate(c)),arb(0))
        nx,ny=theta.cos(),theta.sin();delta=h*rho(th)
        if not delta>0:raise ArithmeticError('uncertain terminal arclength increment')
        normals.append((nx,ny));xs.append(delta*ny)
        ss.append(ss[-1]+delta);ys.append(ys[-1]+delta*nx)
    total=ss[-1]
    xx=[arb(0)]*(panels+1)
    for j in reversed(range(panels)):xx[j]=xx[j+1]+xs[j]
    def lower(x):
        a=int(np.floor(float(x.lower())))
        while not ar(a)<=x.lower():a-=1
        return a
    def upper(x):return -lower(-x)
    blocks=[[] for _ in range(quarters)]
    for j in range(panels):
        l=max(0,lower(quarters*ss[j]/total));u=min(quarters-1,upper(quarters*ss[j+1]/total))
        # Coordinates are monotone within the quadrant by the verified signed angle monotonicity.
        bb=(hull(xx[j],xx[j+1]),hull(ys[j],ys[j+1]),*normals[j])
        for k in range(l,u+1):blocks[k].append(bb)
    def join(b):return hull(min(x.lower() for x in b),max(x.upper() for x in b))
    blocks=[list(map(join,zip(*block))) for block in blocks]
    B=4*quarters;coord=np.zeros((B,ndirs,4),np.int64)
    for direction in range(ndirs):
        theta=2*arb.pi()*direction/ndirs;e=(theta.cos(),theta.sin())
        for k in range(B):
            q,j=divmod(k,quarters);a,b,n,m=blocks[j if not q%2 else quarters-1-j]
            sx=(-1 if q in (1,2) else 1);sy=(-1 if q>=2 else 1)
            cp=sx*e[0]*a+sy*e[1]*b;sn=abs(sx*e[0]*n+sy*e[1]*m).lower()
            sn=max(arb(0),min(arb(1),sn))
            penalty=R*(sn.asin()-sn)
            coord[k,direction]=[lower(unit*z) for z in (cp,-cp,cp+penalty,-cp+penalty)]
    return coord,4*total,scale*P,lower,upper

def signed_height_coordinate(height,primitive):
    from functools import lru_cache
    knots=list(map(exact,height['height_breaks']));c=list(map(exact,height['coef'][0]))
    degree=height['degree'];t=[knots[0]]*degree+knots+[knots[-1]]*degree
    min_v=1+min([Fraction()]+c);max_v=1+max([Fraction()]+c)
    slope=max(abs(degree*(c[j+1]-c[j])/(t[j+degree+1]-t[j+1])) for j in range(len(c)-1))
    mesh=sorted(set([Fraction()]+[a+(b-a)*j/16 for a,b in zip(knots,knots[1:]) for j in range(17)]))
    @lru_cache(None)
    def segment(a,b):
        if a==b:return arb(0)
        if b<=knots[0] or a>=knots[-1]:return ar(b-a)
        mean=(primitive(b)-primitive(a))/(b-a)
        low=max(min_v,mean-slope*(b-a)/2);high=min(max_v,mean+slope*(b-a)/2)
        lo,hi=ar(low).sqrt(),ar(high).sqrt()
        # The secant of the square root is a lower bound, Jensen is an upper bound.
        bottom=(ar(mean)+lo*hi)/(lo+hi);top=ar(mean).sqrt()
        return ar(b-a)*hull(bottom.lower(),top.upper())
    prefix=[arb(0)]
    for a,b in zip(mesh,mesh[1:]):prefix.append(prefix[-1]+segment(a,b))
    from bisect import bisect_right
    @lru_cache(None)
    def coordinate(z):
        if z<0:return -coordinate(-z)
        if z>mesh[-1]:return prefix[-1]+ar(z-mesh[-1])
        i=bisect_right(mesh,z)-1
        return prefix[i]+segment(mesh[i],z)
    return coordinate

def certified_transformed_paths(height,parse_fiber,radial,primitive,R,squared=None):
    from functools import lru_cache
    H=signed_height_coordinate(height,primitive)
    def clipped(x):
        return hull(max(arb(0),min(arb(1),x.lower())),max(arb(0),min(arb(1),x.upper())))
    def window(u):
        u=clipped(u);return 64*(u*(1-u))**3
    @lru_cache(None)
    def points(p,e,scale):
        x,y,z=[hull(ar(Fraction(v-e,scale)),ar(Fraction(v+e,scale))) for v in p]
        z=hull(H(Fraction(p[2]-e,scale)).lower(),H(Fraction(p[2]+e,scale)).upper())
        initial=[x,y,z]
        h=ar(parse_fiber['collar_height']);radius=ar(parse_fiber['spatial_normalization_radius'])
        base=(radius**2+x*x+y*y).sqrt();dx=arb(0);dy=arb(0)
        for (a,b,d),(v,w,l) in zip(parse_fiber['anchor_points'],np.asarray(parse_fiber['coef'][0]).reshape(-1,3)):
            weight=window((abs(z)-h)/(ar(d)-h))*(ar(v)+(ar(w)*x+ar(l)*y)/base)
            dx+=weight*(ar(a)-x);dy+=weight*(ar(b)-y)
        x+=dx;y+=dy;fiber=[x,y,z];rr=x*x+y*y+z*z
        L=[ar(v) for v in radial['support_radii']]
        windows=[tuple(map(ar,q)) for q in radial.get('physical_height_windows',[(radial['protected_height'],radial['protected_height_top'])]*len(L))]
        rates=radial.get('angular_rates',[4.]*len(L));amplitudes=radial.get('amplitudes',[1.]*len(L))
        if len(windows)!=len(L) or len(rates)!=len(L) or len(amplitudes)!=len(L):raise ValueError('inconsistent radial layers')
        if abs(z).upper()<=min(a for a,b in windows) or rr.lower()>=max(L)**2:return (initial,fiber,fiber,fiber) if squared else (initial,fiber,fiber)
        if not rr>0:raise ArithmeticError('the active angular ball contains the world origin')
        angles=[(ar(a)*x+ar(b)*y+ar(d)*abs(z))/rr.sqrt() for a,b,d in radial['angular_directions']]
        def smoother(v):return v**3*(10-15*v+6*v*v)
        amp=arb(1);correction=arb(0);weights={}
        controls=np.asarray(radial['coef'][0]).reshape(len(L),-1)
        directions=np.zeros_like(controls) if squared is None else np.asarray(squared['direction'][0]).reshape(controls.shape)
        for ll,(h,h1),rate,scale,co,d in zip(L,windows,rates,amplitudes,controls,directions):
            if not np.any(co) and not np.any(d):continue
            if rate not in weights:
                t=[(ar(rate)*v).exp() for v in angles];total=sum(t)
                weights[rate]=[v/total for v in t]
            u=clipped((z*z-h*h)/(h1*h1-h*h));gate=hull(smoother(u.lower()),smoother(u.upper()))
            factor=ar(scale)*gate*clipped(1-rr/ll**2)**3
            amp+=factor*sum(ar(v)*p for v,p in zip(co,weights[rate]))
            if squared is not None:
                correction+=factor*ar(squared['time_amplitudes'][0])*sum(ar(v)*p for v,p in zip(d,weights[rate]))
        if squared is None:return initial,fiber,[amp*x,amp*y,amp*z]
        u=amp*amp+2*correction
        if not u>0:raise ArithmeticError('the corrected literal world box reached a nonpositive squared radius')
        rate=u.sqrt()
        return initial,fiber,[amp*x,amp*y,amp*z],[rate*x,rate*y,rate*z]
    def lengths(row):
        seq=[points(tuple(p),int(e),int(row['coordinate_unit'])) for p,e in row['integer_world_boxes']]
        ans=[]
        for j in ((3,) if squared is not None else (1,2)):
            val=arb(0)
            for p,q in zip(seq,seq[1:]):
                chord=sum((abs(v-w).upper()**2 for v,w in zip(p[j],q[j])),arb(0)).sqrt()
                if not chord<2*R:val=None;break
                val+=2*R*(chord/(2*R)).asin()
            ans.append(None if val is None else val.upper())
        return ans
    lengths.point_boxes=points
    return lengths

def transformed_circle_path_probe(parent,stage,record,R):
    from functools import lru_cache
    h,top=map(ar,(record['waist_dead_height'],record['transition_top']));layers=[]
    for row in record['layers']:
        k=3 if row['changing_horizontal_radius'] else 2
        c=np.asarray(row['coef'][0]).reshape(2,4,3,k)
        if np.any(c):layers.append((k,c,row.get('second_angular_harmonic',False)))
    def unit(z):
        return hull(max(arb(0),min(arb(1),z.lower())),max(arb(0),min(arb(1),z.upper())))
    def smooth(z):return z**3*(10-15*z+6*z*z)
    @lru_cache(None)
    def points(p,e,scale):
        x,y,z=parent(p,e,scale)[stage]
        hz=z**2
        if abs(z).upper()<=h:return ([x,y,z],)
        v=unit((hz-h**2)/(top**2-h**2));gate=hull(smooth(v.lower()),smooth(v.upper()))
        for k,data,nonlinear_angle in layers:
            ss=x**2+y**2;rr=ss+hz
            a,b,tau,spin=arb(0),arb(0),arb(0),arb(0)
            for L,c in zip(record['active_radii'],data):
                L=ar(float(L))
                if rr.lower()>=L**2 or not np.any(c):continue
                A=unit(ss/L**2);Z=unit(hz/L**2);factor=gate*unit(1-rr/L**2)**3/L
                for i in range(4):
                    for j in range(3):
                        w=factor*comb(3,i)*A**i*(1-A)**(3-i)*comb(2,j)*Z**j*(1-Z)**(2-j)
                        if nonlinear_angle:
                            spin+=w*(ar(c[i,j,0])*(x*x-y*y)+2*ar(c[i,j,1])*x*y)/(4*L**3)
                        else:a+=w*ar(c[i,j,0]);b+=w*ar(c[i,j,1])
                        if k==3:tau+=w*L*ar(c[i,j,2])
            if nonlinear_angle:a,b=-y*spin,x*spin
            u=1+a*x+b*y;v=a*y-b*x;den=u**2+v**2
            if not den>0:raise ArithmeticError('retained position box does not separate the true circle denominator')
            px=x+ss*a;py=y+ss*b
            x,y=(1+tau)*(px*u+py*v)/den,(1+tau)*(py*u-px*v)/den
        return ([x,y,z],)
    def costs(row):
        seq=[points(tuple(p),int(e),int(row['coordinate_unit']))[0] for p,e in row['integer_world_boxes']]
        length=arb(0)
        for p,q in zip(seq,seq[1:]):
            chord=sum((abs(v-w).upper()**2 for v,w in zip(p,q)),arb(0)).sqrt().upper()
            if not chord<2*R:return [None]
            length+=2*R*(chord/(2*R)).asin()
        return [length.upper()]
    costs.point_boxes=points
    return costs

def projected_paths_on_the_retained_positions(graph,point_box,stage,R):
    from itertools import combinations
    from scipy.spatial import cKDTree
    data={};material=[];boxes=[];index={}
    for layer in graph['stages']:
        for path in layer.get('supporting_paths',[]):
            for xy,(p,e) in zip(path['material_points'],path['integer_world_boxes']):
                key=(float(xy[0]),Fraction(xy[1])%1)
                if key in index:continue
                index[key]=len(material);material.append(key)
                boxes.append(point_box(tuple(p),int(e),int(path['coordinate_unit']))[stage])
    if len(boxes)<2:return data,dict(unresolved='no saved material positions')
    X=np.array([[float(a.mid()) for a in v] for v in boxes]);r=float(R.mid());tree=cKDTree(X)
    pairs=tree.query_pairs(2*np.sqrt(3)*r*.99999,output_type='ndarray')
    lb,rb=pairs.T;ch=X[rb]-X[lb];length=np.linalg.norm(ch,axis=1);valid=length>1e-7
    lb=lb[valid];rb=rb[valid];length=length[valid];ch=ch[valid];E=ch/length[:,None]
    witnesses=[[(-1,0)]*len(length) for _ in (0,1)];alpha=np.ones((2,len(length)))
    _,near=tree.query(X,k=min(13,len(X)));unit=1<<18
    for i in range(len(X)):
        J=near[i,1:];V=X[J]-X[i];l=np.linalg.norm(V,axis=1);good=(l>1.e-7)&(l<.86*r)
        J=J[good];V=V[good];l=l[good]
        if not len(J):continue
        for side,h in ((0,lb),(1,rb)):
            active=np.flatnonzero(h==i)
            if not len(active):continue
            d=(1.-2*side)*E[active];dot=d@(V/l[:,None]).T;pen=l/(2*r)
            v=np.sign(dot)*np.maximum(0.,abs(dot)-pen*np.sqrt(np.maximum(0.,1-dot*dot)/(1-pen*pen)))
            loss=np.sqrt(np.maximum(0.,1.-2*v*dot+v*v))+abs(v)*pen
            j=np.argmin(loss,axis=1);k=np.arange(len(j))
            alpha[side,active]=np.minimum(1.,loss[k,j])
            num=np.rint(unit*v[k,j]*length[active]/l[j]).astype(int)
            for q,n,a in zip(active,J[j],num):witnesses[side][q]=(int(n),int(a))
    cost=np.full(len(length),np.inf);short=length<2*r
    cost[short]=2*r*np.arcsin(length[short]/(2*r))
    allowance=r*np.sum(np.sqrt(3.+alpha*alpha)-alpha,axis=0)
    ok=length<allowance;mid=np.sqrt(1.+(length/(2*r))**2)/2
    active=ok&(mid<1.);cost[active]=np.minimum(cost[active],4*r*np.arcsin(mid[active]))
    lens=np.zeros(len(length));good=np.ones(len(length),dtype=bool);N=12
    t=length/r;split=t*(t+2*alpha[1])/(2*(t+alpha[0]+alpha[1]))
    for g,h in ((alpha[0],split),(alpha[1],t-split)):
        for k in range(N+1):
            x=h*k/N;den=2-np.sqrt(1+x*x+2*g*x);good&=den>0.
            lens+=(r*h/N)*(.5 if k in (0,N) else 1.)/np.maximum(den,1.e-10)
    cost[good]=np.minimum(cost[good],lens[good]);ok=np.isfinite(cost)
    ii=np.flatnonzero(ok);edge={(int(lb[j]),int(rb[j])):int(j) for j in ii}
    g=csr_matrix((np.r_[cost[ok],cost[ok]],(np.r_[lb[ok],rb[ok]],np.r_[rb[ok],lb[ok]])),shape=(len(X),len(X)))
    rim=[i for i,z in enumerate(material) if z[0]==0.]
    di,prev=dijkstra(g,directed=False,indices=rim,return_predecessors=True)
    cache={};far_used=set();ordered_used=set();extra_cert=[]
    def norm(row):
        lo=[max(arb(0),abs(a).lower()) for a in row];hi=[abs(a).upper() for a in row]
        l=max(arb(0),sum((a*a for a in lo),arb(0)).lower()).sqrt().lower()
        u=sum((a*a for a in hi),arb(0)).upper().sqrt().upper()
        return hull(l,u)
    def true_edge(i,j):
        if i>j:return true_edge(j,i)
        if (i,j) in cache:return cache[i,j]
        k=edge[i,j];D=[b-a for a,b in zip(boxes[i],boxes[j])];c=norm(D);cu=c.upper();root2=2*R
        result=2*R*(cu/root2).asin() if cu<root2 else None;factors=[]
        if c>0:
            for side,p in ((0,i),(1,j)):
                n,coeff=witnesses[side][k]
                if n<0:factors.append(arb(1));continue
                q=ar(Fraction(coeff,unit));T=[a-b for a,b in zip(boxes[n],boxes[p])]
                scale=1-2*side
                a=(norm([scale*v-q*w for v,w in zip(D,T)])+abs(q)*norm(T)**2/(2*R))/c.lower()
                factors.append(min(arb(1),a.upper()))
            a,b=factors
            def reach(a):return R*((3+a*a).sqrt()-a)
            S=((1+(cu/(2*R))**2).sqrt()/2).upper()
            if cu<(reach(a)+reach(b)).lower() and S<1:
                upper=4*R*S.asin();result=upper if result is None else min(result.upper(),upper.upper())
            total=arb(0);L=cu/R;split=L*(L+2*b)/(2*(L+a+b))
            for g,h in ((a,split.upper()),(b,(L-split).upper())):
                for j0 in range(N+1):
                    x=h*j0/N;den=2-(1+x*x+2*g*x).sqrt().upper()
                    if not den>0:total=None;break
                    total+=R*h/(N*den*(2 if j0 in (0,N) else 1))
                if total is None:break
            if total is not None:result=total if result is None else min(result.upper(),total.upper())
        cache[i,j]=None if result is None else result.upper()
        if result is not None:
            ordered_used.add((i,j))
            if not cu<2*R:
                cert=dict(endpoint_materials=[[material[n][0],str(material[n][1])] for n in (i,j)],
                          chord=out(c),length_upper=out(result)[1],calibrating_neighbor_data=[])
                for side,n in ((0,i),(1,j)):
                    h,num=witnesses[side][k]
                    cert['calibrating_neighbor_data'].append(None if h<0 else [material[h][0],str(material[h][1]),num,unit])
                extra_cert.append(cert)
            if c.lower()>2*R:far_used.add((i,j))
        return cache[i,j]
    saved=[]
    for u,v in combinations(range(len(rim)),2):
        source=rim[u];target=rim[v]
        if not np.isfinite(di[u,target]):continue
        ids=[target]
        while ids[-1]!=source:
            p=int(prev[u,ids[-1]])
            if p<0 or len(ids)>len(X):raise ArithmeticError('invalid finite material projection path')
            ids.append(p)
        seq=[true_edge(i,j) for i,j in zip(ids,ids[1:])]
        if any(x is None for x in seq):continue
        val=sum(seq,arb(0)).upper();key=tuple(sorted((material[source][1],material[target][1])))
        data[key]=val
        saved.append(dict(ends=list(map(str,key)),materials=[[y,str(v)] for y,v in (material[i] for i in ids)],length_upper=out(val)[1]))
    # Reuse the same certified edge graph for simultaneous tests with a single
    # material center and three distinct protected rim marks.
    from collections import Counter
    interior=np.array([i for i,(y,v) in enumerate(material) if y>0 and np.all(np.isfinite(di[:,i]))],int)
    hubs=[]
    if len(interior) and len(rim)>=3:
        scores=Counter();scores[int(interior[np.argmin(np.max(di[:,interior],axis=0))])]=1
        for u,v,w in combinations(range(len(rim)),3):
            sums=di[u,interior]**2+di[v,interior]**2+di[w,interior]**2
            scores[int(interior[np.argmin(sums)])]+=1
        for center,_ in scores.most_common(16):
            upper={};routes={}
            for j,endpoint in enumerate(rim):
                chain=[center]
                while chain[-1]!=endpoint:
                    i=int(prev[j,chain[-1]])
                    if i<0 or len(chain)>len(X):raise ArithmeticError('invalid true material star path')
                    chain.append(i)
                seg=[true_edge(a,b) for a,b in zip(chain,chain[1:])]
                if any(s is None for s in seg):continue
                mark=str(material[endpoint][1]);upper[mark]=integer_upper((1<<36)*sum(seg,arb(0)))
                routes[mark]=[[material[i][0],str(material[i][1])] for i in chain]
            if len(upper)>=3:hubs.append(dict(material=[material[center][0],str(material[center][1])],upper=upper,length_unit=1<<36,routes=routes))
    return data,dict(protected_waist_center_paths=hubs,reused_true_material_nodes=len(X),waist_nodes=len(rim),certified_waist_pairs=len(data),
                     retained_certified_edges=len(ordered_used),retained_edges_reaching_beyond_two_R=len(far_used),
                     maximum_edge_above_two_R=max((float(norm([b-a for a,b in zip(boxes[i],boxes[j])]).upper()) for i,j in far_used),default=None),
                     extra_projection_edge_certificates=extra_cert,actual_fixed_material_paths=saved)

def directed_waist_center_cells(graph, lookup, K, nb, fine_unit):
    """Exclude a whole phase cell when three real waist balls miss every common center."""
    from itertools import combinations
    results=dict(centers=0,triples=0,denominator=8,length_unit=1<<17)
    centers=graph.get('protected_waist_center_paths',[])
    if not centers:return results,np.zeros(nb,dtype=bool)
    results['centers']=len(centers);unit=results['length_unit'];den=results['denominator']
    marks=sorted({Fraction(mark) for h in centers for mark in h['upper']})
    distance={};hub_bounds=np.full((len(centers),len(marks)),-1,np.int64)
    # Cap the integer size before products. This is only a numerical range check.
    limit=1<<25
    for i,h in enumerate(centers):
        for j,mark in enumerate(marks):
            upper=h['upper'].get(str(mark))
            if upper is None:continue
            q=integer_upper(unit*K*ar(Fraction(int(upper),h['length_unit'])))
            if not 0<=q<limit:raise ArithmeticError('unexpected protected waist ball radius')
            hub_bounds[i,j]=q
    for a,b in combinations(range(len(marks)),2):
        X=lookup[marks[a],'actual'];Y=lookup[marks[b],'actual']
        chord=np.maximum(X[:,:,1]+Y[:,:,0],X[:,:,0]+Y[:,:,1]).max(axis=1)
        if fine_unit%unit:raise ArithmeticError('incommensurate directed coordinate lattices')
        q=np.maximum(0,np.floor_divide(chord,fine_unit//unit))
        if np.max(q)>=limit:raise ArithmeticError('unexpected protected waist chord bound')
        distance[a,b]=q*q
    margin=np.full(nb,-(1<<60),dtype=np.int64);winner=np.full(nb,-1,dtype=int);witnesses=[]
    for i,j,k in combinations(range(len(marks)),3):
        idx=[i,j,k];z=hub_bounds[:,idx]
        good=np.flatnonzero(np.min(z,axis=1)>=0)
        if not len(good):continue
        results['triples']+=1; costs=z[good]*z[good]
        a,b,c=distance[i,j],distance[i,k],distance[j,k]
        for u in range(1,den-1):
            for v in range(1,den-u):
                w=den-u-v
                budget=costs@np.array([u,v,w]);m=np.argmin(budget)
                gap=u*v*a+u*w*b+v*w*c-den*budget[m]
                better=gap>margin
                if np.any(better):
                    winner[better]=len(witnesses);margin[better]=gap[better]
                    witnesses.append(dict(hub=int(good[m]),marks=[str(marks[n]) for n in idx],weights=[u,v,w]))
    if not witnesses:return results,np.zeros(nb,dtype=bool)
    ok=margin>0
    def example(i):
        return dict(phase_bin=int(i),numerator=int(margin[i]),**witnesses[int(winner[i])])
    ids=[int(i) for i in np.unique(winner[ok]) if i>=0]
    tokens={i:j for j,i in enumerate(ids)}
    # Save exact witnesses only for the cells this new test excludes.
    results.update(squared_margin_denominator=den**2*unit**2,excluded_cells=int(ok.sum()),
                   best=example(np.argmax(margin)),least=example(np.argmin(margin)),
                   evidence=[witnesses[i] for i in ids],
                   witness_by_excluded_cell=[[int(k),tokens[int(winner[k])]] for k in np.flatnonzero(ok)])
    return results,ok

def fixed_waist_phase_tests(root,aux,rim,height,fiber=None,radial=None,squared=None,table_output=None,panels=4096,quarters=256,ndirs=48,circles=None):
    # Values for the signed full-movie initial image and its actual attained height replacement.
    ctx.prec=160
    af=next(root.rglob('true-015-material-waist-angular-brackets.npz'))
    if hashlib.sha256(af.read_bytes()).hexdigest()!='2ab9b038108b63ffb259eea1aa3f46ecbedb2b04f8fbb6333d1bbc35c05dcf29':raise ValueError('unexpected initial material arclength')
    arc=np.load(af)
    graph=json.loads(next(aux.rglob('proved_all_waist_distance_star_of_the_actual_initial_world_and_true_terminal_chord.json')).read_text())
    signed=json.loads(next(aux.rglob('signed_waist_angle_changes_at_every_true_time_knot_on_the_complete_attained_fifth_sphere.json')).read_text())
    cert=signed['steps'][-1]['waist']
    if not cert['certified'] or not np.array_equal(height['angular_controls'],signed['controls']):
        raise ArithmeticError('the two attained worlds do not preserve this signed waist')
    R=ar(graph['required_reach'][0])
    if not 0<R<ar(graph['initial_diameter_lower'][0])/10:raise ArithmeticError('invalid conditional reach radius')
    # Both worlds have exactly the same initial waist and thus keep the original diameter lower witness.
    primitive=exact_height_primitive(height['height_breaks'],height['coef'][0],height['degree'])
    probe=certified_transformed_paths(height,fiber,radial,primitive,R,squared) if fiber is not None and radial is not None else None
    labels=('signed_initial','attained_height_initial')+(('attained_fiber_initial','attained_radial_initial') if probe else ())
    if squared is not None:labels=('attained_squared_radius_initial',)
    if circles is not None:
        if probe is None:raise ValueError('horizontal circle paths require the actual radial initial world')
        probe=transformed_circle_path_probe(probe.point_boxes,3 if squared is not None else 2,circles,R)
        labels=('attained_horizontal_circle_initial',)
    paths={}
    for stage in graph['stages']:
        for row in stage.get('supporting_paths',[]):
            points=row['material_points'];key=tuple(sorted((Fraction(points[0][1])%1,Fraction(points[-1][1])%1)))
            prev=paths.setdefault(key,[None]*len(labels))
            if squared is not None or circles is not None:costs=probe(row)
            else:costs=[ar(Fraction(row['integer_cost'],row['cost_unit'])),height_path_upper(row,primitive,R)]+(probe(row) if probe else [])
            for j,l in enumerate(costs):
                if l is not None and (prev[j] is None or l.upper()<prev[j].upper()):prev[j]=l
    projected={}
    if probe is not None:
        new,projected=projected_paths_on_the_retained_positions(graph,probe.point_boxes,0 if circles is not None else (3 if squared is not None else 2),R)
        slot=len(labels)-1;improved=0
        for key,v in new.items():
            old=paths.setdefault(key,[None]*len(labels))
            if old[slot] is None or v.upper()<old[slot].upper():old[slot]=v;improved+=1
        projected['strictly_improved_or_additional_paths']=improved
    unit=1<<36;P=4*quarters;nb=2*P
    def lower(x):
        a=int(np.floor(float(x.lower())))
        while not ar(a)<=x.lower():a-=1
        return a
    def upper(x):return -lower(-x)
    if squared is None and circles is None:
        Q,term,initial,_,_=terminal_projection_tables(rim,aux,arc,signed['controls'][-1],R,panels,quarters,ndirs,unit)
        if table_output is not None:
            np.savez_compressed(table_output,coordinate_lower=Q,terminal=out(term),initial=out(initial),panels=panels,
                                quarters=quarters,directions=ndirs,unit=unit,terminal_turn=signed['controls'][-1],
                                reach_lower=graph['required_reach'][0])
    else:
        table=next(aux.rglob('actual_signed_terminal_waist_phase_projection_intervals.npz'))
        digest=hashlib.sha256(table.read_bytes()).hexdigest()
        if digest!=radial.get('terminal_projection_table_sha256'):raise ArithmeticError('the saved signed support intervals have a different identity')
        a=np.load(table)
        if tuple(int(a[k]) for k in ('panels','quarters','directions','unit'))!=(panels,quarters,ndirs,unit) or not np.array_equal(a['terminal_turn'],signed['controls'][-1]) or ar(float(a['reach_lower']))!=R:
            raise ArithmeticError('different signed waist or conditional reach')
        Q=a['coordinate_lower'];term=hull(*map(ar,a['terminal']));initial=hull(*map(ar,a['initial']))
    eps=ar(Fraction(1,1000000));K=((1+eps)/(1-eps)).sqrt()
    Kcircle=K*max((initial/term).upper(),(term/initial).upper())
    drift=((Kcircle-1)/(2*(Kcircle+1))).upper()
    keys=sorted(paths);ends={v:normalized_initial_arc(v,arc) for key in keys for v in key}
    for row in projected.get('protected_waist_center_paths',[]):
        for label in row['upper']:
            v=Fraction(label)
            if v not in ends:ends[v]=normalized_initial_arc(v,arc)
    term_threshold=upper(unit*arb.pi()*R)
    reports=[]
    for sign in (1,-1):
        best=np.full((len(labels),nb),-(1<<60),np.int64);winner=np.full((len(labels),nb),-1,dtype=int)
        lookup={}
        for v,s in ends.items():
            # endpoints share the same rotation parameter for all paths, and use the full allowed drift.
            center=sign*s
            a=lower(nb*(center-drift));b=upper(nb*(center+drift))+1
            keys_=(a,b)
            if keys_ not in lookup:
                w=np.arange(nb,dtype=int)
                lo=np.floor_divide(w+a,2);hi=np.floor_divide(w+b,2)
                reserved=np.stack([Q[(lo+j)%P] for j in range(int(np.max(hi-lo))+1)])
                for j in range(len(reserved)):
                    reserved[j,lo+j>hi]=1<<58
                lookup[keys_]=np.min(reserved,axis=0)
            lookup[v,'actual']=lookup[keys_]
        for no,key in enumerate(keys):
            X,Y=[lookup[v,'actual'] for v in key]
            chord=np.maximum(X[:,:,1]+Y[:,:,0],X[:,:,0]+Y[:,:,1]).max(axis=1)
            both=np.maximum(X[:,:,3]+Y[:,:,2],X[:,:,2]+Y[:,:,3]).max(axis=1)
            demand=np.where(chord>=term_threshold,np.maximum(chord,both),chord)
            for j,length in enumerate(paths[key]):
                if length is None:continue
                margin=demand-upper(unit*K*length)
                ix=margin>best[j];best[j,ix]=margin[ix];winner[j,ix]=no
        center_report,center_excluded=directed_waist_center_cells(projected,lookup,K,nb,unit)
        for j,label in enumerate(labels):
            if not np.any(winner[j]>=0):
                item=dict(initial=label,orientation=sign,unresolved='no complete returned pair path fits the reach window')
                if j==len(labels)-1 and projected:
                    item.update(three_waist_ball_intersection=center_report,combined_excluded_cells=int(center_excluded.sum()),
                                complete_combined_phase_exclusion=bool(np.all(center_excluded)),combined_surviving_phase_cells=np.flatnonzero(~center_excluded).tolist())
                reports.append(item)
                continue
            ok=best[j]>0
            worst=int(np.argmin(best[j]));bestbin=int(np.argmax(best[j]))
            def item(i):return dict(phase_bin=i,margin_lower=int(best[j,i])/unit,
                                    witness_material=[str(v) for v in keys[int(winner[j,i])]])
            reports.append(dict(initial=label,orientation=sign,excluded_cells=int(ok.sum()),total_cells=nb,
                                all_excluded=bool(np.all(ok)),least_lower=item(worst),largest_lower=item(bestbin),
                                surviving_phase_cells=np.flatnonzero(~ok).tolist()))
            if j==len(labels)-1 and projected:
                combined=ok|center_excluded
                reports[-1].update(three_waist_ball_intersection=center_report,combined_excluded_cells=int(combined.sum()),
                                   complete_combined_phase_exclusion=bool(np.all(combined)),
                                   combined_surviving_phase_cells=np.flatnonzero(~combined).tolist())
    return dict(conditional_reach=out(R),actual_terminal_perimeter=out(term),actual_initial_perimeter=out(initial),
                normalized_arclength_drift=out(drift),fixed_material_paths=len(keys),projection_paths=projected,data=reports)

if __name__=='__main__':main(*(Path(v) for v in sys.argv[1:4]))
