"""A closed physical vertex mesh, an exact mod-two winding calculation and a conditional full diameter."""
from collections import Counter
from fractions import Fraction as F
from heapq import heappop,heappush
from math import isqrt
import numpy as np
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import Labels,key
from r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere import CAP,R
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def sub(x,y):return tuple(a-b for a,b in zip(x,y,strict=True))
def dot(x,y):return sum(a*b for a,b in zip(x,y,strict=True))
def cross(x,y):return (x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0])
def norm2(x):return dot(x,x)


def sqrt_bracket(x,bits=72):
    x=F(x)
    if x<0:raise ValueError('negative radicand')
    den=1<<bits
    a=isqrt(x.numerator*den*den//x.denominator);lo=F(a,den)
    return lo,lo if lo*lo==x else F(a+1,den)


def make_mesh(n=50):
    if n<4:raise ValueError('not a closed azimuthal mesh')
    ang=2*np.pi*np.arange(n)/n
    # Each shared boundary ring is represented once. The true cap poles each have one label.
    starts=[('lower-flat',0.)]
    pieces=(('lower-flat',0.,.32,5),('lower',1.,0.,35),('tube',6.5,0.,51),
            ('upper',0.,1.,35),('upper-flat',1.16,1.13,2),('upper-disk',1.13,0.,11))
    for name,a,b,k in pieces:
        starts.extend((name,float(t)) for t in np.linspace(a,b,k+1)[1:])
    labels=[];rings=[];faces=[]
    for j,(name,t) in enumerate(starts):
        ps=(0.,) if j==0 or j==len(starts)-1 else ang
        ring=list(range(len(labels),len(labels)+len(ps)));rings.append(ring)
        labels.extend(key((name,t,float(p))) for p in ps)
    for a,b in zip(rings[:-1],rings[1:],strict=True):
        if len(a)==1:faces.extend((a[0],b[(i+1)%n],b[i]) for i in range(n))
        elif len(b)==1:faces.extend((a[i],a[(i+1)%n],b[0]) for i in range(n))
        else:
            for i in range(n):
                j=(i+1)%n;faces.extend(((a[i],a[j],b[i]),(a[j],b[j],b[i])))
    if len(labels)!=len(set(labels)):raise ValueError('one seam used incompatible material indices')
    occ=Counter(tuple(sorted((v[i],v[(i+1)%3]))) for v in faces for i in range(3))
    if any(k!=2 for k in occ.values()):raise ValueError('material mesh is not a closed mod-two cycle')
    return labels,faces,tuple(occ)


def vertex_diameter(points,budget=60000):
    nodes=[]
    def build(ids):
        k=len(nodes);nodes.append(None)
        lo=tuple(min(points[i][j] for i in ids) for j in range(3))
        hi=tuple(max(points[i][j] for i in ids) for j in range(3))
        children=None
        if len(ids)>20:
            ax=max(range(3),key=lambda j:hi[j]-lo[j]);ii=sorted(ids,key=lambda i:points[i][ax]);m=len(ii)//2
            children=build(ii[:m]),build(ii[m:])
        nodes[k]=(lo,hi,children,ids if children is None else None,len(ids))
        return k
    root=build(list(range(len(points))));pair=(0,0);best=0
    for a in range(3):
        i=min(range(len(points)),key=lambda i:points[i][a]);j=max(range(len(points)),key=lambda i:points[i][a])
        d=norm2(sub(points[i],points[j]))
        if d>best:best=d;pair=i,j
    queue=[]
    def put(i,j):
        l,h=nodes[i][:2];a,b=nodes[j][:2]
        ub=sum(max(abs(z-w),abs(v-u))**2 for z,w,v,u in zip(l,b,h,a,strict=True))
        if ub>best:heappush(queue,(-ub,i,j))
    put(root,root);visits=0
    while queue and visits<budget:
        ub,i,j=heappop(queue);visits+=1
        if -ub<=best:break
        u,v=nodes[i],nodes[j]
        if u[2] is None and v[2] is None:
            for a in u[3]:
                for b in v[3]:
                    if i==j and b<=a:continue
                    q=norm2(sub(points[a],points[b]))
                    if q>best:best=q;pair=a,b
        elif i==j:
            a,b=u[2];put(a,a);put(a,b);put(b,b)
        elif u[2] is not None and (v[2] is None or u[4]>=v[4]):
            put(u[2][0],j);put(u[2][1],j)
        else:put(i,v[2][0]);put(i,v[2][1])
    return best,max(best,-queue[0][0]) if queue else best,pair,visits


def ray_parity(points,faces,o,max_rays=24):
    faces_data=[]
    for i,j,k in faces:
        a,b,c=(sub(points[x],o) for x in (i,j,k));u=sub(b,a);v=sub(c,a);normal=cross(u,v)
        if norm2(normal):faces_data.append((a,b,c,normal,dot(normal,a)))
    for t in range(1,max_rays+1):
        d=(1,t,t*t);hits=0;generic=True
        for a,b,c,n,q in faces_data:
            den=dot(n,d)
            if den==0:
                if q==0:generic=False;break
                continue
            if q*den<0:continue
            # The intersection point relative to the ray origin is (q/den)*d.
            orient=1 if den>0 else -1
            sides=[]
            for x,y in ((a,b),(b,c),(c,a)):
                diff=tuple(q*dx-den*xx for dx,xx in zip(d,x,strict=True))
                sides.append(orient*dot(n,cross(sub(y,x),diff)))
            if min(sides)<0:continue
            if not q or min(sides)==0:generic=False;break
            hits+=1
        if generic:return dict(direction=d,intersections=hits,parity=hits%2,nondegenerate_faces=len(faces_data))
    return dict(parity=None,reason='no generic exact ray among the attempted directions')


@measured('B11_initial_diameter_from_closed_vertex_triangles_and_the_exact_normal_center_winding')
def full_mesh_diameter(surface,fields,azimuth=50):
    tags,faces,edges=make_mesh(azimuth)
    grid=Labels(surface,fields,(2,1,.123),tags,[],[],budget=0)
    xyz=grid.Y[[grid.index[v] for v in tags],0]
    den=1<<38
    def dyad(x):return round(F.from_float(float(x))*den)
    pts=[tuple(dyad(x) for x in p) for p in xyz]
    # At the native upper disk radius .5 and angle zero the current B11 reference
    # has exactly the direct planar branch of reference(), without any relief or donor correction.
    exact_o=(F(1,2),F(0),F.from_float(float(CAP+R))-F(3,4))
    o=tuple(round(q*den) for q in exact_o)
    do=sqrt_bracket(sum((q-F(x,den))**2 for q,x in zip(exact_o,o,strict=True)))[1]
    winding=ray_parity(pts,faces,o)
    edge=max(edges,key=lambda e:norm2(sub(pts[e[0]],pts[e[1]])));hh=norm2(sub(pts[edge[0]],pts[edge[1]]))
    dl,du,ij,visits=vertex_diameter(pts)
    hu=sqrt_bracket(F(hh,den*den))[1];Du=sqrt_bracket(F(du,den*den))[1]
    rounding=sqrt_bracket(F(3,4*den*den))[1];rows=[]
    r=F(1);rp=F(3,4)
    for error in (F(0),F(1,10000),F(1,1000),F(1,100)):
        delta=rounding+error;v=(hu+2*delta)**2/3
        row=dict(assumed_error_of_the_native_position_evaluator=str(error),total_vertex_error_upper=str(delta))
        if v<r*r:
            eps=r-sqrt_bracket(r*r-v)[0]
            row.update(epsilon_upper=str(eps),exact_normal_center_avoided=bool(eps+delta+do<rp))
            if winding.get('parity')==1 and eps+delta+do<rp:
                val=Du+2*delta+2*eps
                row.update(conditional_diameter_upper=str(val),display=float(val))
        rows.append(row)
    return dict(initial_analytic_reach_assumed_at_least=str(r),interior_normal_ball_radius=str(rp),
        conditional_only=True,unverified_native_vertex_values=True,normal_center_exact=list(map(str,exact_o)),
        exact_ray=winding,rounded_denominator=den,material_vertices=len(tags),faces=len(faces),longest_edge_labels=[tags[i] for i in edge],
        squared_longest_rounded_edge_numerator=hh,distance_numerators_on_the_squared_grid=[dl,du],exact_vertex_search_closed=dl==du,
        vertex_search_blocks=visits,lower_distance_witness=[tags[i] for i in ij],cases=rows)
