"""Material disk coordinates for the entire free side of an arbitrary closed reference skin."""
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import spsolve


def trim_closed_mesh(vertices,faces,level):
    """Retain level<=0 and create shared edge vertices at every transverse crossing."""
    V=np.asarray(vertices,float);F=np.asarray(faces,int);level=np.asarray(level,float)
    if len(V)!=len(level) or not np.isfinite(level).all():
        raise ValueError('one finite cut level is required per vertex')
    if np.any(level==0):raise ValueError('choose a transverse level excluding original mesh vertices')
    mask=level[F]<0
    fixed=F[mask.all(axis=1)]
    mixed=F[mask.any(axis=1)&~mask.all(axis=1)]
    extra=[];cut={};tri=[]
    def point(i):
        return V[i] if i<len(V) else extra[i-len(V)]
    for face in mixed:
        poly=[]
        for a,b in zip(face,np.roll(face,-1)):
            if level[a]<0:poly.append(int(a))
            if (level[a]<0)==(level[b]<0):continue
            key=(int(min(a,b)),int(max(a,b)))
            if key not in cut:
                t=level[a]/(level[a]-level[b])
                cut[key]=len(V)+len(extra);extra.append((1-t)*V[a]+t*V[b])
            poly.append(cut[key])
        if len(poly)==3:tri.append(poly)
        elif len(poly)==4:
            if np.linalg.norm(point(poly[1])-point(poly[3]))<np.linalg.norm(point(poly[0])-point(poly[2])):
                poly=poly[1:]+poly[:1]
            tri.extend(([poly[0],poly[1],poly[2]],[poly[0],poly[2],poly[3]]))
    T=np.r_[fixed,np.asarray(tri,dtype=int).reshape(-1,3)];ids=np.unique(T)
    new=np.full(len(V)+len(extra),-1,int);new[ids]=np.arange(len(ids))
    return np.r_[V,np.asarray(extra).reshape(-1,3)][ids],new[T],ids


def boundary_cycle(F,number_vertices):
    directed=np.concatenate((F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]))
    uniq,idx,mult=np.unique(np.sort(directed,axis=1),axis=0,return_index=True,return_counts=True)
    if mult.max()!=2 or not np.any(mult==1) or number_vertices-len(uniq)+len(F)!=1:
        raise ValueError('free mesh must be one disk with a nonempty boundary')
    single=directed[idx[mult==1]]
    if len(np.unique(single[:,0]))!=len(single) or set(single[:,0])!=set(single[:,1]):
        raise ValueError('mesh boundary is not an oriented manifold')
    nxt={int(a):int(b) for a,b in single};start=int(single[0,0]);ring=[start];i=nxt[start]
    while i!=start:
        if len(ring)>=len(nxt):raise ValueError('boundary does not close')
        ring.append(i);i=nxt[i]
    if len(ring)!=len(single):raise ValueError('multiple boundary circles')
    return np.asarray(ring),uniq


def ordered_angles(measured,boundary_xyz):
    measured=np.asarray(measured,float)
    raw=np.angle(np.exp(1j*(np.roll(measured,-1)-measured)))
    winding=int(round(raw.sum()/(2*np.pi)))
    if abs(winding)!=1:raise ValueError(('rim correspondence fails winding one',winding))
    raw=winding*raw
    lengths=np.linalg.norm(np.roll(boundary_xyz,-1,axis=0)-boundary_xyz,axis=1)
    floor=2*np.pi*1.e-4*lengths/lengths.sum()
    if np.any(raw<floor):
        lo=-2*np.pi;hi=2*np.pi
        for _ in range(80):
            mid=(lo+hi)/2
            if np.maximum(floor,raw-mid).sum()>2*np.pi:lo=mid
            else:hi=mid
        increments=np.maximum(floor,raw-(lo+hi)/2)
        increments*=2*np.pi/increments.sum()
    else:increments=raw
    a=np.r_[0.,np.cumsum(increments[:-1])]*winding
    anchor=np.angle(np.mean(np.exp(1j*(measured-a))))
    a+=anchor
    return a,winding,float(np.max(abs(np.angle(np.exp(1j*(a-measured))))))


def exact_triangle_signs(uv,F):
    # Store the material polygon as actual dyadic numbers. Python integer
    # determinants then give exact local orientations for this finite map.
    for bits in (43,48,52):
        Z=np.rint(uv*(1<<bits)).astype(np.int64)
        if len(np.unique(Z,axis=0))!=len(Z):continue
        least=None;greatest=None
        for block in np.array_split(F,max(1,(len(F)+14999)//15000)):
            p=Z[block];a=p[:,1]-p[:,0];b=p[:,2]-p[:,0]
            det=[int(x)*int(w)-int(y)*int(z) for (x,y),(z,w) in zip(a,b)]
            least=min(det) if least is None else min(least,min(det))
            greatest=max(det) if greatest is None else max(greatest,max(det))
            if least<=0<=greatest:break
        if least>0 or greatest<0:
            return Z,bits,min(abs(least),abs(greatest)),least>0
    raise ValueError('the solved map has no strictly signed dyadic mesh')


def tutte_material_disk(V,F,rim_angles):
    V=np.asarray(V,float);F=np.asarray(F,int)
    ring,edges=boundary_cycle(F,len(V));a,wind,angle_correction=ordered_angles(rim_angles,V[ring])
    def solve(geometric):
        if len(V)>90000:
            # Symmetric positive edge weights yield the same barycentric embedding
            # theorem and allow an SPD multigrid solve on a million-vertex disk.
            import pyamg
            i,j=edges.T
            w=1/np.sqrt(np.maximum(np.linalg.norm(V[i]-V[j],axis=1),1.e-16)) if geometric else np.ones(len(i))
            A=coo_matrix((np.r_[w,w],(np.r_[i,j],np.r_[j,i])),shape=(len(V),len(V))).tocsr()
            L=diags(np.asarray(A.sum(1)).ravel())-A;del A
            interior=np.setdiff1d(np.arange(len(V)),ring)
            Z=np.empty((len(V),2));Z[ring]=np.c_[np.cos(a),np.sin(a)]
            rhs=-(L[interior][:,ring]@Z[ring])
            system=L[interior][:,interior].tocsr();del L
            solver=pyamg.smoothed_aggregation_solver(system,symmetry='symmetric',max_coarse=200)
            for k in range(2):
                Z[interior,k]=solver.solve(rhs[:,k],tol=4.e-13,maxiter=160,accel='cg')
            return Z
        I=[];J=[];W=[]
        for n in range(3):
            i=F[:,n];j=F[:,(n+1)%3];k=F[:,(n+2)%3]
            x=V[j]-V[i];y=V[k]-V[i]
            lx=np.linalg.norm(x,axis=1);ly=np.linalg.norm(y,axis=1)
            if np.min(lx*ly)<=0:raise ValueError('zero world mesh edge')
            if geometric:
                den=lx*ly+np.einsum('ij,ij->i',x,y)
                si=np.linalg.norm(np.cross(x,y),axis=1)
                if np.min(si)<=0 or np.min(den)<=0:raise ValueError('degenerate world mesh triangle')
                h=si/den
                weights=(h/lx,h/ly)
            else:weights=(np.ones(len(i)),np.ones(len(i)))
            for neighbor,w in zip((j,k),weights):
                I.append(i);J.append(neighbor);W.append(w)
        A=coo_matrix((np.concatenate(W),(np.concatenate(I),np.concatenate(J))),shape=(len(V),len(V))).tocsr()
        L=diags(np.asarray(A.sum(1)).ravel())-A
        interior=np.setdiff1d(np.arange(len(V)),ring)
        Z=np.empty((len(V),2));Z[ring]=np.c_[np.cos(a),np.sin(a)]
        Z[interior]=spsolve(L[interior][:,interior].tocsc(),-(L[interior][:,ring]@Z[ring]))
        return Z
    for geometric in (True,False):
        Z=solve(geometric)
        try:dyadic,bits,min_det,ccw=exact_triangle_signs(Z,F)
        except ValueError:
            if geometric:continue
            raise
        break
    exact=dyadic.astype(float)/(1<<bits)
    # Positive finite triangles plus a strictly convex ordered boundary imply
    # a global homeomorphism onto the polygon by the degree on its interior.
    rb=dyadic[ring]
    d1=np.roll(rb,-1,axis=0)-rb;d2=np.roll(d1,-1,axis=0)
    turns=[int(x)*int(w)-int(y)*int(z) for (x,y),(z,w) in zip(d1,d2)]
    if min(v*wind for v in turns)<=0:raise ValueError('quantized boundary is not strictly convex')
    if ccw!=(wind==1):raise ValueError('interior and boundary orientations disagree')
    # Convert the polygon to the full unit disk by radial rescaling. The fitted
    # smooth world field takes ordinary unit-disk coordinates at arbitrary points.
    ra=np.mod(np.arctan2(exact[ring,1],exact[ring,0]),2*np.pi)
    order=np.argsort(ra);pa=ra[order];P=exact[ring[order]]
    t=np.mod(np.arctan2(exact[:,1],exact[:,0]),2*np.pi);ix=(np.searchsorted(pa,t,side='right')-1)%len(P)
    v=P[ix];w=P[(ix+1)%len(P)]-v;direction=np.c_[np.cos(t),np.sin(t)]
    cross=lambda x,y:x[:,0]*y[:,1]-x[:,1]*y[:,0]
    b=cross(v,w)/cross(direction,w);U=exact/b[:,None]
    U[ring]=np.c_[np.cos(a),np.sin(a)]
    return dict(uv=U,polygon=exact,uv_integer=dyadic,dyadic_bits=bits,ring=ring,angles=a,winding=wind,
                minimum_integer_area=min_det,angular_correction=angle_correction,mean_value_weights=geometric and len(V)<=90000,
                symmetric_large_mesh=len(V)>90000)


def combine_polar_and_cartesian(fr,fa,frr,fra,faa,x,y):
    r=np.hypot(x,y);rx=x/r;ry=y/r;ux=-ry/r;uy=rx/r
    def mult(a,v):return a[:,None]*v
    xx=mult(rx*rx,frr)+mult(2*rx*ux,fra)+mult(ux*ux,faa)+mult(ry*ry/r,fr)+mult(2*rx*ry/r**2,fa)
    xy=mult(rx*ry,frr)+mult(rx*uy+ry*ux,fra)+mult(ux*uy,faa)-mult(rx*ry/r,fr)+mult((ry*ry-rx*rx)/r**2,fa)
    yy=mult(ry*ry,frr)+mult(2*ry*uy,fra)+mult(uy*uy,faa)+mult(rx*rx/r,fr)-mult(2*rx*ry/r**2,fa)
    return np.stack((mult(rx,fr)+mult(ux,fa),mult(ry,fr)+mult(uy,fa),xx,xy,yy),axis=1)
