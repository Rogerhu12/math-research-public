"""Give a rational material-curve length upper bound on each endpoint of a periodic biquintic torus."""
from fractions import Fraction as Q
from math import comb
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
import r940_rebuild_one_complete_periodic_spatial_torus_from_the_selected_four_physical_steps_and_enclose_its_own_endpoint_diameters as sp

def blend(x,y,t):
    return [(1-t)*a+t*b for a,b in zip(x,y)]
def interval_controls(control,start,end):
    out=[]
    for i in range(6):
        values=control
        for ratio in [start]*(5-i)+[end]*i:
            values=[blend(a,b,ratio) for a,b in zip(values,values[1:])]
        out.append(values[0])
    return out
def trace(net,cell,a,b):
    # Blossom separately along both coordinates and multiply the two degree-five Bernstein bases.
    x=net[cell[0]%sp.N,cell[1]%sp.M]
    rows=[interval_controls([[Q(int(e),sp.DEN) for e in x[i,j]] for i in range(6)],a[0],b[0]) for j in range(6)]
    block=[interval_controls([rows[j][i] for j in range(6)],a[1],b[1]) for i in range(6)]
    c=[]
    for k in range(11):
        c.append([sum(Q(comb(5,i)*comb(5,k-i),comb(10,k))*block[i][k-i][d] for i in range(max(0,k-5),min(5,k)+1)) for d in range(3)])
    return c
def polygon(v):
    lengths=[]
    for p,q in zip(v,v[1:]):
        lengths.append(sp.upper_sqrt(sum((x-y)**2 for x,y in zip(p,q))))
    return sum(lengths,Q(0))
def bisect(v):
    a=[];b=[];row=v
    while row:
        a.append(row[0]);b.append(row[-1]);row=[blend(p,q,Q(1,2)) for p,q in zip(row,row[1:])]
    return a,b[::-1]
def exact_link(net,a,b):
    d=[v-u for u,v in zip(a,b)]
    if all(x==0 for x in d):return Q(0),0
    z=[n*u-s for n,u,s in zip((sp.N,sp.M),a,sp.SHIFT)]
    diff=[d[0]*sp.N,d[1]*sp.M];knots={Q(0),Q(1)}
    for x,y in zip(z,diff):
        if not y:continue
        lo,up=sorted((x,x+y))
        for j in range(lo.numerator//lo.denominator+1,-((-up.numerator)//up.denominator)):
            k=(j-x)/y
            if 0<k<1:knots.add(k)
    t=sorted(knots);length=Q(0)
    for left,right in zip(t,t[1:]):
        m=[a+b*(left+right)/2 for a,b in zip(z,diff)]
        ij=[v.numerator//v.denominator for v in m]
        pa=[a+d*left-i for a,d,i in zip(z,diff,ij)];pb=[a+d*right-i for a,d,i in zip(z,diff,ij)]
        if any(x<0 or x>1 for x in pa+pb):raise ArithmeticError("unpaid parameter crossing")
        curve=trace(net,ij,pa,pb);h,k=bisect(curve);length+=polygon(h)+polygon(k)
    return length,len(t)-1
def near(a,b):
    # Choose one continuous short periodic lift between these particular material endpoints.
    d=[y-x for x,y in zip(a,b)]
    return [y-((v+Q(1,2)).numerator//(v+Q(1,2)).denominator) for y,v in zip(b,d)]
def candidate(net,marks):
    n,m=2*sp.N,2*sp.M
    ij=np.indices((n,m)).reshape(2,-1).T;nn=n*m
    z=np.remainder((ij+2*np.array(list(map(float,sp.SHIFT))))/np.array([n,m]),1)
    uv=np.row_stack((z,marks));T=sp.Evaluation(uv).eval(net)[:,1:3]
    G=T@sp.tr(T)
    edges_i=[];edges_j=[];cost=[]
    def connect(i,j):
        du=(uv[j]-uv[i]+.5)%1-.5
        ell=np.sqrt(np.einsum("pi,pij,pj->p",du,(G[i]+G[j])/2,du))
        edges_i.extend(i);edges_j.extend(j);cost.extend(ell)
    for di,dj in ((1,0),(0,1),(1,1),(1,-1),(1,2),(1,-2),(2,1),(2,-1),(1,3),(1,-3),(3,1),(3,-1),(2,3),(2,-3),(3,2),(3,-2)):
        j=((ij[:,0]+di)%n)*m+(ij[:,1]+dj)%m;connect(np.arange(nn),j)
    for p in range(2):
        delta=(z-marks[p]+.5)%1-.5;key=(delta*delta).sum(axis=1)
        ids=np.argsort(key)[:18];connect(np.full(len(ids),nn+p),ids)
    graph=coo_matrix((cost,(edges_i,edges_j)),shape=(nn+2,nn+2)).tocsr()
    dist,pred=dijkstra(graph,directed=False,indices=nn,return_predecessors=True)
    path=[nn+1]
    while path[-1]!=nn:
        previous=int(pred[path[-1]])
        if previous<0 or previous in path:raise ArithmeticError("no proposed material path")
        path.append(previous)
    path=path[::-1];witness=[]
    for pid in path:
        if pid>=nn:
            point=[Q.from_float(float(v)) for v in marks[pid-nn]]
        else:
            i,j=ij[pid];point=[(Q(int(i),2)+sp.SHIFT[0])/sp.N,(Q(int(j),2)+sp.SHIFT[1])/sp.M]
        witness.append(near(witness[-1],point) if witness else point)
    return witness,path,float(dist[-1])
def endpoint_paths(P,E,marks):
    data=[]
    for net,other in ((P,E),(E,P)):
        path,ids,guess=candidate(net,marks);length=Q(0);pieces=0
        for a,b in zip(path,path[1:]):
            v,n=exact_link(net,a,b);length+=v;pieces+=n
        p,q=[sp.at_mark(other,m) for m in marks]
        chord2=sum((x-y)**2 for x,y in zip(p,q));chord=sp.lower_sqrt(chord2)
        eps=max(Q(0),(chord2-length**2)/(chord2+length**2))
        data.append(dict(initial_grid_material_path=ids,grid_shape=[2*sp.N,2*sp.M],
             exact_raw_path=[list(map(str,v)) for v in path],curve_pieces=pieces,
             proposal_length=guess,embedded_path_length_upper=str(length),
             opposite_endpoint_chord_lower=str(chord),necessary_epsilon_lower=str(eps),
             display=[float(length),float(chord),float(eps)]))
    return data
