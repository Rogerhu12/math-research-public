"""Evaluate the full three-dimensional center region and literal circular tube bends on the two received upper disks."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.distance import pdist
from scipy.ndimage import label,generate_binary_structure
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
import evaluate as old
from lid import GSPAN

def directions():
    a=np.arange(32)*2*np.pi/32
    b=np.arange(-8,9)*np.pi/16
    u,v=np.meshgrid(a,b)
    return np.stack([np.cos(v)*np.cos(u),np.cos(v)*np.sin(u),np.sin(v)],axis=-1).reshape(-1,3)

class Hard:
    def __init__(self,X,N,a,c,angles):
        self.a=a
        self.ell=a+.004
        self.c=c
        self.points=[X+t*N for t in (-1,0,1)]
        self.near=[cKDTree(v) for v in self.points]
        self.axes=angles
        self.support=np.max(self.points[0]@angles.T,axis=0)
        self.hull=self.points[0][np.unique(np.argmax(self.points[0]@angles.T,axis=0))]
    def lower(self,V,t):
        x,y,z=V.T
        g=old.G
        # The true support body is within SM in Hausdorff distance of the stadium.
        # Radius offsets of its convex planar footprint preserve this inclusion.
        d=np.hypot(x,np.maximum(0,np.maximum(-y,y-self.c)))-self.ell
        top=np.hypot(np.maximum(0,np.maximum(self.a-np.hypot(x,y),d)),z-t)
        bottom=np.hypot(np.maximum(0,d),z+2*g+t)
        dz=z+g
        turn=np.where(d>=0,abs(np.hypot(d,dz)-(g+t)),np.hypot(d,abs(dz)-(g+t)))
        return np.minimum(top,np.minimum(bottom,turn))-(old.SM+2*old.T+old.E)
    def far(self,V,outer):
        # A half-cell in azimuth plus a half-cell in elevation bounds the nearest axis angle.
        # Dot of a unit sphere direction with the nearest grid ray is at least cos(pi/32)^2.
        if outer:
            m=np.max(self.support[None,:]-V@self.axes.T,axis=1)/np.cos(np.pi/32)**2
        else:
            m=np.zeros(len(V))
            for p in self.hull:m=np.maximum(m,old.nr(V-p))
        x,y,z=V.T
        xy=np.maximum(np.hypot(x,y),np.hypot(x,y-self.c))+self.ell+old.SM
        zz=np.maximum(abs(z+old.G),abs(z+old.G+old.T+old.E))
        return np.maximum(m,np.hypot(xy,zz)+old.G-1+2*old.T)
    def center(self,V,outer=False):
        return np.stack([self.near[1].query(V)[0]-1,self.near[2].query(V)[0]-2,
                         self.lower(V,0)-1,self.lower(V,1)-2,8-self.far(V,outer)],axis=-1)
    def rings(self,O,e,f,b,nu=64):
        v=np.arange(nu)*2*np.pi/nu
        N=e[:,None,:]*np.cos(v)[None,:,None]+f[:,None,:]*np.sin(v)[None,:,None]
        X=O[:,None,:]+b*N
        out=[]
        for i,j,k in old.pairs:
            V=(X+i*N).reshape(-1,3)
            out.extend([self.near[j+1].query(V)[0].reshape(len(O),nu).min(axis=1)-k,
                        self.lower(V,j).reshape(len(O),nu).min(axis=1)-k])
        inside=(X-N).reshape(-1,3)
        out.append(8-self.far(inside,False).reshape(len(O),nu).max(axis=1))
        return np.stack(out,axis=1)
def image(X,N,step):
    jj=np.unique(np.r_[np.arange(0,len(X),step),len(X)-1]);k=max(1,step//2)
    return X[jj,::k].reshape(-1,3),N[jj,::k].reshape(-1,3)

def grid(hard,H,out):
    axes=[np.arange(-44,45)*.125,np.arange(-44,45)*.125,np.arange(-7,62)*.125]
    shape=tuple(map(len,axes))
    scores=np.zeros((*shape,5),np.float32)
    for i,x in enumerate(axes[0]):
        y,z=np.meshgrid(axes[1],axes[2],indexing='ij')
        pts=np.stack([np.full(y.size,x),y.ravel(),z.ravel()],axis=1)
        scores[i]=hard.center(pts,True).reshape(*shape[1:],5)
    worst=scores.min(axis=-1)
    pos=tuple(np.array([np.abs(a-v).argmin() for a,v in zip(axes,(0.,0.,-.625))]))
    offsets=np.stack(np.meshgrid(*[np.arange(-1,2)]*3,indexing='ij'),axis=-1).reshape(-1,3)
    offsets=[v for v in offsets if tuple(v)>tuple(np.zeros(3,int))]
    rows=[]
    for threshold in (.01,.07,.15,.25):
        mask=worst>threshold
        groups,count=label(mask,structure=generate_binary_structure(3,1))
        g=groups[pos]
        if g==0:
            rows.append(dict(threshold=threshold,start_clearance=float(worst[pos]),connected=0));continue
        good=(groups==g);ijk=np.array(np.nonzero(good)).T
        coords=np.array([ax[ind] for ax,ind in zip(axes,ijk.T)]).T
        ids=np.full(shape,-1,int);ids[tuple(ijk.T)]=np.arange(len(ijk))
        vertices=[];neighbors=[];lengths=[]
        for d in offsets:
            dest=ijk+d
            inside=np.all((dest>=0)&(dest<np.array(shape)),axis=1)
            src=np.flatnonzero(inside);target=ids[tuple(dest[inside].T)]
            valid=target>=0
            src=src[valid];target=target[valid]
            vertices.extend((src,target));neighbors.extend((target,src))
            lengths.extend((np.full(len(src),np.linalg.norm(d)*.125),)*2)
        matrix=coo_matrix((np.concatenate(lengths),(np.concatenate(vertices),np.concatenate(neighbors))),
                    shape=(len(coords),len(coords))).tocsr()
        root=ids[pos]
        dist,previous=dijkstra(matrix,directed=False,indices=root,return_predecessors=True)
        probes=[(0,0,H-1.15),(3.5,.4,2.8),(-3.5,.4,2.8),(0,3.6,2.3),
                (0,-3.6,2.3),(2.2,2.8,2.5),(-2.2,2.8,2.5)]
        examples=[]
        for p in probes:
            j=int(np.argmin(old.nr(coords-np.array(p))))
            seq=[j]
            while seq[-1]!=root:seq.append(int(previous[seq[-1]]))
            pts=coords[seq[::-1]]
            examples.append(dict(request=list(p),end=pts[-1].tolist(),miss=float(np.linalg.norm(pts[-1]-p)),
               length=float(dist[j]),self_center_diameter=float(pdist(pts).max()) if len(pts)>1 else 0.,
               path=pts.tolist()))
        rows.append(dict(threshold=threshold,connected=len(ijk),component_count=int(count),min=coords.min(axis=0).tolist(),
                         max=coords.max(axis=0).tolist(),examples=examples))
    np.savez_compressed(out/'center-work-field.npz',x=axes[0],y=axes[1],z=axes[2],five_gaps=scores)
    return rows
def first_bends(hard,final,H,a,out):
    b=a-GSPAN
    high=GSPAN
    az=np.arange(72)*np.pi/36
    angles=np.linspace(0.,2.1,43)
    table=[];values=[]
    for rc in (b+1.005,b+1.16,b+1.42,b+1.82):
        phi,ang=np.meshgrid(az,angles,indexing='ij')
        azv=np.c_[np.cos(phi.ravel()),np.sin(phi.ravel()),np.zeros(phi.size)]
        B=np.c_[-azv[:,1],azv[:,0],np.zeros(phi.size)]
        up=np.array([0.,0.,1.])
        W=np.cos(ang.ravel())[:,None]*azv-np.sin(ang.ravel())[:,None]*up
        O=rc*(1-np.cos(ang.ravel()))[:,None]*azv+(high+rc*np.sin(ang.ravel()))[:,None]*up
        block=[]
        for ib in range(0,len(O),120):
            sl=slice(ib,ib+120)
            block.append(hard.rings(O[sl],W[sl],B[sl],b,40))
        R=np.concatenate(block).reshape(len(az),len(angles),-1)
        values.append(R)
        for i,u in enumerate(az):
            # Strict display vs nominal -.007 tolerance excludes only a neighboring-contact sampling charge.
            for tol in (0.,-.007):
                indices=np.flatnonzero(R[i].min(axis=1)<tol)
                stop=int(indices[0]) if len(indices) else len(angles)
                th=float(angles[min(len(angles)-1,max(0,stop-1))])
                table.append(dict(rc=rc,az=float(u),stop=stop,theta=th,tolerance=tol,
                      first_bad_gates=R[i,stop].tolist() if stop<len(angles) else [],
                      end=O[i*len(angles)+max(0,stop-1)].tolist()))
    np.savez_compressed(out/'first-turns.npz',turns=np.array(values),az=az,theta=angles)
    table.sort(key=lambda v:(-v['theta'],v['rc']))
    best=table[:6]; held=[]
    for row in best:
        phi=row['az'];th=row['theta'];rc=row['rc']
        theta=np.linspace(0, max(.05,th+.05),max(5,int((th+.05)*100)+1))
        azv=np.array([np.cos(phi),np.sin(phi),0.]);up=np.array([0.,0.,1.])
        B=np.broadcast_to(np.array([-azv[1],azv[0],0.]),(len(theta),3))
        W=np.cos(theta)[:,None]*azv-np.sin(theta)[:,None]*up
        O=rc*(1-np.cos(theta))[:,None]*azv+(high+rc*np.sin(theta))[:,None]*up
        R=final.rings(O,W,B,b,144)
        held.append(dict(row=row, at_zero=R[0].tolist(), minimum_to_end=R[theta<=th+1e-10].min(axis=0).tolist(),
                         worst_at_row=R.min(axis=1).tolist()))
    return table,held
def run(source,k,out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    with np.load(source) as d:X,N,l,H,a=old.realdisk(d,k)
    cL=(.56,.42)[k];angs=directions()
    W,M=image(X,N,5);hard=Hard(W,M,a,cL,angs)
    W,M=image(X,N,2);held=Hard(W,M,a,cL,angs)
    rows=grid(hard,H,out)
    np.savez_compressed(out/'received-upper-working-labels.npz',X=hard.points[1],N=hard.points[2]-hard.points[1],
                         real_upper_held=held.points[1],real_normal_held=held.points[2]-held.points[1])
    bends,review=first_bends(hard,held,H,a,out)
    light=[{k:v for k,v in row.items() if k!='examples'}|{'example_summary':[
            [a['request'],a['end'],a['miss'],a['length']] for a in row.get('examples',[])]} for row in rows]
    (out/'center-corridors-and-bend-reviews.json').write_text(json.dumps(dict(rows=rows,bends=bends,refinement=review)))
    print('THREE_DIMENSIONAL_CENTER_COMPONENTS',k,json.dumps(light),flush=True)
    print('LITERAL_LOWER_FIRST_TURNS',k,json.dumps([(r['row'],r['minimum_to_end']) for r in review]),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
