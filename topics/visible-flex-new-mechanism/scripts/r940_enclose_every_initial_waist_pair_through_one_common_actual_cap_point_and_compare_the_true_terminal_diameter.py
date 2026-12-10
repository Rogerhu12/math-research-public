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

if __name__=='__main__':main(*(Path(v) for v in sys.argv[1:4]))
