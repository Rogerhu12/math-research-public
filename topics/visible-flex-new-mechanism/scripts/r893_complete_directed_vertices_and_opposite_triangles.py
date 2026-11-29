"""Exact closest triangles on integer meshes and distance intervals for the input binary PL images."""
from math import isqrt
import heapq
import numpy as np
from scipy.spatial import cKDTree

SCALE=1<<24


def integer_mesh(shell):
    p,_,_,_,faces=shell['mesh']
    if not np.isfinite(p).all() or np.max(abs(p))>=16:
        raise ValueError('vertex outside the fixed-point geometry domain')
    z=np.rint(p*SCALE).astype(np.int64)
    f=np.asarray(faces,np.int64)
    if f.ndim!=2 or f.shape[1]!=3 or not len(f) or np.min(f)<0 or np.max(f)>=len(z):
        raise ValueError('incomplete material incidence')
    lo=z[f].min(axis=1);hi=z[f].max(axis=1);centers=lo+hi
    low=[];high=[];data=[];order=[]
    def build(ids):
        node=len(data);data.append(None)
        a=lo[ids].min(axis=0);b=hi[ids].max(axis=0);low.append(a);high.append(b)
        if len(ids)<=12:
            start=len(order);order.extend(ids.tolist());data[node]=[-1,-1,start,len(order)]
        else:
            dim=int(np.argmax(b-a))
            ids=ids[np.argsort(centers[ids,dim],kind='stable')]
            middle=len(ids)//2;left=build(ids[:middle]);right=build(ids[middle:])
            data[node]=[left,right,-1,-1]
        return node
    build(np.arange(len(f)))
    edges=np.roll(z[f],1,axis=1)-z[f]
    largest=int(np.max(np.sum(edges*edges,axis=-1)))
    return dict(vertices=z,faces=f,incident=np.unique(f),lo=np.array(low),hi=np.array(high),
                data=np.array(data),order=np.array(order),max_edge_squared=largest)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def sub(x,y):
    return tuple(a-b for a,b in zip(x,y,strict=True))


def triangle(p,points):
    """Squared distance as a rational, with a feasible barycentric point on every face."""
    a,b,c=points
    u=sub(b,a);v=sub(c,a);d=sub(p,a)
    uu=dot(u,u);uv=dot(u,v);vv=dot(v,v);du=dot(d,u);dv=dot(d,v)
    det=uu*vv-uv*uv
    h=vv*du-uv*dv;k=uu*dv-uv*du
    if det>0 and min(h,k)>=0 and h+k<=det:
        return dot(d,d)*det-du*h-dv*k,det,(det-h-k,h,k),det
    best=None
    for i,j in ((0,1),(1,2),(2,0)):
        v=sub(points[j],points[i]);d=sub(p,points[i]);den=dot(v,v)
        if den:
            t=max(0,min(dot(d,v),den))
            num=dot(d,d)*den-2*t*dot(d,v)+t*t
        else:
            den=1;t=0;num=dot(d,d)
        w=[0,0,0];w[i]=den-t;w[j]=t
        if best is None or num*best[1]<best[0]*den:best=(num,den,tuple(w),den)
    return best


def box_sq(p,lo,hi):
    return sum(max(a-x,0,x-b)**2 for x,a,b in zip(p,lo,hi,strict=True))


def nearest(p,T,hint_face):
    """Every target subtree is visited or separated by an exact integer squared-distance bound."""
    def face(i):
        idx=T['faces'][i].tolist()
        points=[T['vertices'][j].tolist() for j in idx]
        return (*triangle(p,points),i)
    best=face(hint_face);opened=1;skipped=0
    queue=[(0,0)]
    while queue:
        bound,node=heapq.heappop(queue)
        if bound*best[1]>=best[0]:
            skipped+=len(queue)+1;break
        left,right,i,j=T['data'][node].tolist()
        if left<0:
            for idx in T['order'][i:j]:
                result=face(int(idx));opened+=1
                if result[0]*best[1]<best[0]*result[1]:best=result
        else:
            for child in (left,right):
                lower=box_sq(p,T['lo'][child].tolist(),T['hi'][child].tolist())
                if lower*best[1]<best[0]:heapq.heappush(queue,(lower,child))
                else:skipped+=1
    return best,opened,skipped


def upper_hints(S,T):
    a=S['incident'];b=T['incident'];z=S['vertices'];w=T['vertices']
    _,ix=cKDTree(w[b]).query(z[a])
    hits=b[ix];d=z[a]-w[hits];sq=np.sum(d*d,axis=1)
    incident=np.full(len(w),-1,dtype=np.int64)
    for col in range(3):incident[T['faces'][:,col]]=np.arange(len(T['faces']))
    if np.any(incident[hits]<0):raise ArithmeticError('unreachable target hint')
    order=np.argsort(-sq,kind='stable')
    return dict(sources=a[order],targets=hits[order],squared_upper=sq[order],faces=incident[hits[order]])


def one_order(book,source,target):
    def mesh(g):
        return book.unit('R893_actual_full_incident_PL_integer_tree',[g['key'],SCALE],lambda:integer_mesh(g))
    S=mesh(source);T=mesh(target);key=[source['key'],target['key'],SCALE]
    hints=book.unit('R893_all_source_labels_and_attained_opposite_upper_hints',key,lambda:upper_hints(S,T))
    rows=hints['sources'];bounds=hints['squared_upper'];winning=None;opened=0;pruned=0
    checked=0
    for start in range(0,len(rows),24):
        if winning is not None and int(bounds[start])*winning['den']<=winning['num']:break
        def solve_block():
            result=winning;visits=0;omitted=0;used=0
            for i in range(start,min(start+24,len(rows))):
                if result is not None and int(bounds[i])*result['den']<=result['num']:break
                src=int(rows[i])
                (num,den,bary,bden,which),count,skip=nearest(S['vertices'][src].tolist(),T,int(hints['faces'][i]))
                if result is None or num*result['den']>result['num']*den:
                    result=dict(source=src,num=num,den=den,bary=list(bary),bden=bden,face=int(which))
                visits+=count;omitted+=skip;used+=1
            return dict(winner=result,exact_sources=used,target_face_tests=visits,target_box_prunes=omitted)
        block=book.unit('R893_complete_directed_maximum_over_a_material_vertex_block',key+[start],solve_block)
        winning=block['winner'];opened+=block['target_face_tests'];pruned+=block['target_box_prunes']
        checked+=block['exact_sources']
    if winning is None:raise ValueError('empty source surface')
    num=winning['num'];den=winning['den'];bden=winning['bden']
    # Quantization moves each vertex (hence every matching barycentric point) by sqrt(3)/(2*SCALE).
    floor=isqrt(num//den);ceiling=floor+int(floor*floor*den<num);over=ceiling+2
    face=T['faces'][winning['face']].tolist();weights=[v/bden for v in winning['bary']]
    mz=S['max_edge_squared'];edge=isqrt(mz);edge+=int(edge*edge<mz)
    # A triangle point lies within (2/3)*longest_edge of its largest-barycentric-weight vertex.
    return dict(lower=max(0,floor-2)/SCALE,upper=over/SCALE,
        directed_whole_source_PL_upper=(over+(2*edge+2)//3)/SCALE,
        source_vertex=winning['source'],upper_face=face,upper_bary=weights,
        quantized_bary_numerators=[str(v) for v in winning['bary']],quantized_bary_denominator=str(bden),
        quantized_optimum_squared=[str(num),str(den)],scale=SCALE,incident_source_vertices=len(rows),
        exact_source_queries=checked,excluded_by_attained_vertex=len(rows)-checked,all_target_triangles=len(T['faces']),
        target_face_tests=opened,target_box_prunes=pruned,source_gap_to_continuum_unpaid=True)


def witness_pairs(book,shells,phases):
    out=[]
    for t in range(1,len(shells)):
        for i,j in ((0,t),(t,0)):
            key=[shells[i]['key'],shells[j]['key'],SCALE]
            record=book.unit('R893_source_vertices_against_the_entire_other_physical_mesh',key,
                             lambda i=i,j=j:one_order(book,shells[i],shells[j]))
            out.append(dict(record,source_phase_index=i,target_phase_index=j,phase_pair=[phases[i],phases[j]]))
    return out
