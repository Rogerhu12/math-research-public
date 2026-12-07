"""Build true initial surface samples and price paths between the four actual material marks.

The computed edge costs use the radius of the completed smoothed sphere. The
small raw-to-smoothed surface distance is included at both ends. Numerical
point evaluation errors are reported separately from the geometric theorem.
"""
import json
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
import r940_recover_the_whole_shortened_common_metric_cylinder_and_both_smooth_boundary_circles_at_arbitrary_fixed_material_coordinates as g
LAM=261125/262144
R=.998
REACH=.9979996
S=3.991
CZ=3.1212
EY=np.array([0.,1.,0.])
def norm(a):return np.linalg.norm(a,axis=-1)
def geometry(body,l):
    v=body.eval(l,l*0)
    C,T=v[0],v[1];N=np.cross(T,v[2]);Q=C+R*N
    x,z=Q[:,0],Q[:,2]-CZ
    y=np.sqrt(S*S-x*x-z*z)
    P=Q+y[:,None]*EY
    n0=-N;n1=(P-np.array([0.,0.,CZ]))/S
    cp=np.einsum('ij,ij->i',n0,n1);ph=np.arccos(np.clip(cp,-1,1))
    side=(n1-cp[:,None]*n0)/np.sin(ph)[:,None]
    return C,Q,y,P,n0,ph,side

def true_roof_grid(Q,h,max_gap):
    # On the real center curve |Q'(l)| <= 2; polygons are homotopic to Q
    # outside the max_gap neighborhood. Only strictly interior points are used.
    poly=Q[:,[0,2]];d=np.roll(poly,-1,axis=0)-poly;pts=[]
    for z in np.arange(poly[:,1].min()+.31*h,poly[:,1].max(),h):
        y0=poly[:,1];cross=(y0>z)!=((y0+d[:,1])>z)
        cut=np.sort(poly[cross,0]+(z-y0[cross])*d[cross,0]/d[cross,1])
        if len(cut)%2:raise ArithmeticError('odd winding ray')
        for lo,hi in cut.reshape(-1,2):
            xs=np.arange(lo+.25*h,hi,h)
            if len(xs):pts.extend(np.c_[xs,xs*0+z])
    p=np.array(pts);tree=cKDTree(poly)
    # Distance to any polygon segment is >= nearest sampled vertex - max_gap,
    # since every segment has length <=2 max_gap and either endpoint is within
    # max_gap of an arbitrary point of its nearer half. Use a strict cushion.
    clearance=tree.query(p)[0]-max_gap
    p=p[clearance>max_gap+2e-5]
    if not len(p):return np.empty((0,3)),p
    z=p[:,1]-CZ;b=np.sqrt(S*S-p[:,0]**2-z**2);n=np.c_[p[:,0],b,z]/S
    return np.array([0.,0.,CZ])+(S+R)*n,p

def pointset(n,ny,na,h):
    marks=np.array([g.END-g.E,g.END+g.E,g.LH-(g.END-g.E),g.LH-(g.END+g.E)])
    b=g.Body(LAM);l=np.unique(np.r_[np.arange(n)*g.PERIOD/n,marks,g.LH,g.LC,g.LC+g.L,g.LH+np.array(b.end_r),g.PERIOD-np.array(b.end_r)]%g.PERIOD)
    C,Q,y,P,n0,ph,side=geometry(b,l)
    X=[];labels=[];p1=[];p2=[]
    def add(x,tag,a,c):
        X.append(x);labels.extend([tag]*len(x));p1.extend(a);p2.extend(c)
    add(b.eval(marks,0*marks)[0],'mark',marks,0*marks)
    for u in np.linspace(0,1,ny,endpoint=False):
        t=u*y;add(C+t[:,None]*EY,'wall',l,t)
    for u in np.linspace(0,1,na):
        a=u*ph;nn=np.cos(a)[:,None]*n0+np.sin(a)[:,None]*side
        add(P+R*nn,'fan',l,a)
    xx,xz=true_roof_grid(Q,h,np.diff(np.r_[l,l[0]+g.PERIOD]).max())
    add(xx,'roof',xz[:,0],xz[:,1])
    x=np.vstack(X);tags=np.asarray(labels);a=np.asarray(p1);c=np.asarray(p2)
    # Only exact-coordinate duplicates are dropped, keeping mark IDs first.
    _,ix=np.unique(x,return_index=True,axis=0);ix=np.sort(ix)
    if list(ix[:4])!=[0,1,2,3]:raise ArithmeticError('four material marks must all remain distinct')
    return x[ix],tags[ix],a[ix],c[ix],marks

def graph(x,nn):
    tree=cKDTree(x);row=[];col=[];cost=[]
    # Keep directed nearest-neighbor edges explicitly, then form their
    # undirected union with matching costs. No long inverse-grid path assumed.
    for ids in np.array_split(np.arange(len(x)),max(1,len(x)//1800)):
        d,ix=tree.query(x[ids],k=min(nn,len(x)),distance_upper_bound=1.979)
        rr=np.broadcast_to(ids[:,None],ix.shape);use=(ix<len(x))&(d>1e-12)&np.isfinite(d)
        row.extend(rr[use].tolist());col.extend(ix[use].tolist())
        extra=2.e-9  # explicit numerical coordinate-error allowance per edge in the screen
        cost.extend((2*REACH*np.arcsin((d[use]+extra+4e-18)/(2*REACH))).tolist())
    row=np.asarray(row,np.int32);col=np.asarray(col,np.int32)
    A=coo_matrix((cost,(row,col)),shape=(len(x),len(x))).tocsr()
    return A.maximum(A.T)

def main():
    out=Path('out');out.mkdir(exist_ok=True)
    result={}
    for n,ny,na,h,k in ((228,14,13,.085,76),(408,21,19,.055,96),(652,31,28,.038,128)):
        X,tags,a,c,marks=pointset(n,ny,na,h)
        Y=g.Body(.02).eval(marks,marks*0)[0];end=norm(Y[:,None]-Y[None,:]);zero=norm(X[:4,None]-X[None,:4])
        G=graph(X,k);ds,pr=dijkstra(G,directed=False,indices=np.arange(4),return_predecessors=True)
        U=ds[:,:4]
        if np.min(U-zero)<-1.e-8 or not np.all(np.isfinite(U)):raise ArithmeticError('path must dominate initial Euclidean chord')
        paths={};wits={}
        for i in range(4):
            for j in range(i+1,4):
                cur=j;route=[cur]
                while cur!=i:
                    cur=pr[i,cur];route.append(int(cur))
                    if cur<0:raise ArithmeticError('broken path')
                route=np.array(route[::-1]);p=X[route];q=np.diff(p,axis=0);ell=norm(q)
                local=2*REACH*np.arcsin((ell+2e-9+4e-18)/(2*REACH))
                key=f'{i}-{j}';wits[key]=dict(count=len(route),U=float(local.sum()),initial=float(zero[i,j]),end=float(end[i,j]),largest=float(max(ell)),
                                           pieces={str(s):int(c0) for s,c0 in zip(*np.unique(tags[route],return_counts=True))})
                for lab,arr in (('indices',route),('xyz',p),('part',tags[route]),('p1',a[route]),('p2',c[route]),('chord',ell),('BLW',local)):
                    paths[key+'_'+lab]=arr
        np.savez_compressed(out/f'actual-crown-four-mark-paths-{n}.npz',xyz=X,part=tags,p1=a,p2=c,mark_parameter=marks,
            initial_chords=zero,terminal_chords=end,path_upper=U,**paths)
        result[n]=dict(nodes=len(X),edges=G.nnz//2,summary=wits)
        print('NEW_CROWN_ALL_SIX_PATHS',n,json.dumps(result[n]),flush=True)
        (out/'actual-four-mark-path-graph.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':main()
