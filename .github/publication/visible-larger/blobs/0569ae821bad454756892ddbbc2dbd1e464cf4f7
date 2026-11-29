"""Complete finite R930 sphere, all ordered normal chords, realized rim jets and unregistered comparisons."""
from hashlib import sha256
import gzip,json
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull, cKDTree
from closed_body_mesh_geometry import diameter,ordered_chords,triangle_contacts
from r930_s_section_and_true_caps import B,L,U,EASE,TURN,EE
from r930_sewn_cartesian_world import proper_axis,maxnorm
def norms(x):
    return np.linalg.norm(x,axis=-1)


def identify(path):
    data=Path(path).read_bytes()
    return dict(file=Path(path).name,bytes=len(data),sha256=sha256(data).hexdigest())


def write(path,obj):
    def plain(v):
        if isinstance(v,np.ndarray):return v.tolist()
        if isinstance(v,np.generic):return v.item()
        raise TypeError(type(v).__name__)
    Path(path).write_text(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False,default=plain)+'\n')
    return identify(path)


def metrics(F,R):
    shape=F.shape[:-2]
    f=F.reshape(-1,6,3);r=R.reshape(-1,6,3)
    X=f[:,1:3];X0=r[:,1:3];g0=X0@X0.transpose(0,2,1)
    g=X@X.transpose(0,2,1)
    normal=np.cross(X[:,0],X[:,1])
    area=np.linalg.norm(normal,axis=1)
    normal=normal/np.maximum(area[:,None],1e-100)
    H=np.einsum('nic,nc->ni',f[:,3:],normal)
    II=H[:,[0,1,1,2]].reshape(-1,2,2)
    V=np.linalg.inv(np.linalg.cholesky(g0))
    relative=V@g@V.transpose(0,2,1)-np.eye(2)
    eig,w=np.linalg.eigh(g)
    floor=1e-15*np.maximum(1.,eig[:,-1])
    W=(w/np.sqrt(np.maximum(eig,floor[:,None]))[:,None,:])@w.transpose(0,2,1)
    k=np.linalg.eigvalsh(W@II@W)
    return dict(relative=relative.reshape(shape+(2,2)),gram=np.max(abs(np.linalg.eigvalsh(relative)),axis=1).reshape(shape),
                area=(area/np.sqrt(np.linalg.det(g0))).reshape(shape),curv=k.reshape(shape+(2,)),
                normal=normal.reshape(shape+(3,)),detII=np.linalg.det(II).reshape(shape),
                unresolved=(eig[:,0]<=floor).reshape(shape))


def frame(jet):
    p,t,v=np.moveaxis(jet[...,:3,:],-2,0)
    a=t/np.maximum(norms(t)[...,None],1e-80)
    n=np.cross(t,v);n/=np.maximum(norms(n)[...,None],1e-80)
    b=np.cross(n,a)
    return p,np.stack((a,b,n),axis=-1)


def balls(p,n,r):
    tree=cKDTree(p);bad=0;worst=0.;site=(-1,-1,0)
    coinc=0;count=0;max_ratio=0.
    # Dense true micro-collars may have thousands of neighbors per point.
    # Adaptive batches retain every ordered pair without allocating the
    # full candidate list for many simultaneous dense stations.
    a=0
    while a<len(p):
        lengths=tree.query_ball_point(p[a:a+192],2*r+2e-12,return_length=True)
        batch=max(1,int(np.searchsorted(np.cumsum(lengths),210000,side='right')))
        part=tree.query_ball_point(p[a:a+batch],2*r+2e-12)
        start=a;a+=batch
        sizes=np.array([len(x) for x in part])
        i=np.repeat(np.arange(start,start+len(part)),sizes)
        j=np.concatenate(part).astype(int)
        mask=i!=j
        i,j=i[mask],j[mask]
        if not len(i):continue
        d=p[j]-p[i];q=np.einsum('ij,ij->i',d,d)
        coinc+=int(np.sum(q<1e-22));count+=len(i)
        dot=np.einsum('ij,ij->i',d,n[i])
        v=r-np.sqrt(np.maximum(0.,q+r*r-2*r*np.abs(dot)))
        m=int(np.argmax(v));bad+=int(np.sum(v>1e-9))
        if v[m]>worst:worst=float(v[m]);site=(int(i[m]),int(j[m]),int(np.sign(dot[m])))
        max_ratio=max(max_ratio,float(np.max(2*r*abs(dot)/np.maximum(q,1e-24))))
    inner=p-r*n;outer=p+r*n
    dist,index=cKDTree(inner).query(outer,k=2)
    select=np.where(index[:,0]==np.arange(len(p)),1,0)
    d=dist[np.arange(len(p)),select];j=index[np.arange(len(p)),select];m=int(np.argmin(d))
    return dict(radius=r,candidate_ordered_pairs=count,coincident_distinct_material=coinc,
                tangent_intrusion=worst,tangent_site=site,tangent_ratio=max_ratio,
                violating_ordered_pairs=bad,opposite_overlap=max(0.,float(2*r-d[m])),
                opposite_site=[m,int(j[m])])


def meshfile(path,p,faces):
    header=(f"ply\nformat binary_little_endian 1.0\nelement vertex {len(p)}\n"
            f"property double x\nproperty double y\nproperty double z\nelement face {len(faces)}\n"
            "property list uchar int vertex_indices\nend_header\n").encode("ascii")
    packed=np.empty(len(faces),dtype=[("count","u1"),("indices","<i4",(3,))])
    packed["count"]=3;packed["indices"]=faces
    with Path(path).open("wb") as out:
        with gzip.GzipFile(filename="",fileobj=out,mode="wb",mtime=0,compresslevel=7) as f:
            f.write(header);f.write(np.asarray(p,dtype="<f8").tobytes());f.write(packed.tobytes())
    result=identify(path)
    return {**result,"vertices":len(p),"faces":len(faces),"single_full_binary_ply":True}



def central(w,s,y,t):
    g=w.g;s,y=np.broadcast_arrays(s,y)
    p,d,dd,*_=g.sectionjets(s,t);z=np.zeros_like(y)
    def put(a,b):return np.stack((a[...,0],b,a[...,1]),axis=-1)
    ey=np.stack((z,z+1,z),axis=-1)
    return np.stack((put(p,y),put(d,z),ey,put(dd,z),0*ey,0*ey),axis=-2)


class Grid:
    def __init__(self,g,ns,nw):
        sh,side,P=g.sh,g.side,g.period
        ang=proper_axis(np.linspace(-sh,sh,ns//2+1),np.r_[g.arcmarks,-g.arcmarks],-sh,sh)
        e=proper_axis(np.linspace(0.,TURN,max(5,ns//10)),[EE,TURN-EE],0.,TURN)[1:]
        left=4*sh+side
        top=np.r_[left+side-e[::-1],ang+sh,2*sh+e]
        bot=np.r_[left+e[::-1],3*sh+side-ang,2*sh+side-e]
        self.nr=max(4,nw//2);v=np.linspace(0.,1.,2*self.nr+1)
        le=left+TURN+(side-2*TURN)*v
        ri=2*sh+TURN+(side-2*TURN)*(1-v)
        def key(a): return np.round(np.mod(a,P),12)
        self.s=np.unique(np.r_[0.,key(top),key(bot),key(le),key(ri)])
        self.s=self.s[self.s<P-1.e-11]
        def ids(a):
            diff=abs(key(a)[...,None]-self.s);return np.argmin(np.minimum(diff,P-diff),axis=-1)
        self.top,self.bot,self.left,self.right=(ids(a) for a in (top,bot,le,ri))
        self.vert=v
        self.u=proper_axis(np.linspace(0.,L,nw+1),np.r_[.05,L-.125,U,U+EASE,
                   np.linspace(U+EASE,L-EASE,max(8,nw//2)),L-EASE,L-.15*EASE],0.,L)


def region_summary(F,O,s=None,u=None):
    out=metrics(F,O);a=out['gram'].ravel();p=int(np.argmax(a));curv=out['curv']
    z=dict(gram=float(a[p]),min_area=float(out['area'].min()),principal=float(abs(curv).max()),
           signed_min=float(curv.min()),signed_max=float(curv.max()),
           relative_rows=np.max(abs(out['relative'].reshape(-1,2,2)),axis=0).tolist(),
           unresolved=int(out['unresolved'].sum()),sites=a.size)
    if s is not None:z['gram_material']=[float(s.ravel()[p]),float(u.ravel()[p])]
    return z


def geometry(w,grid):
    g=w.g;s=grid.s;u=grid.u;pc=[];nc=[];base=[];names=[];rings=[];faces=[];caps={}
    reports={}
    def put(F,O,orient,name):
        p,fr=frame(F);ids=np.arange(sum(map(len,pc)),sum(map(len,pc))+len(p))
        pc.append(p);base.append(O[...,0,:]);nc.append(orient*fr[...,2]);names.extend([name]*len(p))
        return ids
    for sy in (-1,1):
        if sy==1:
            for y in np.linspace(-B,B,max(5,grid.nr))[1:]:
                F,O=central(w,s,y,w.t),central(w,s,y,0.)
                rings.append(put(F,O,1.,'middle'))
                reports['middle']=region_summary(F,O)
        S,V=np.meshgrid(s,u,indexing='ij'); F,O=w.field(S,V,sy)
        cyc=S%g.period; up=cyc<=2*g.sh;lo=(cyc>=2*g.sh+g.side)&(cyc<=4*g.sh+g.side)
        for label,mask in [('upper',up),('lower',lo),('ends',~(up|lo))]:
            reports[label+str(sy)]=region_summary(F[mask],O[mask],S[mask],V[mask])
        order=range(len(u)-1,-1,-1) if sy<0 else range(1,len(u))
        for j in order:
            ring=put(F[:,j],O[:,j],sy,'shoulder'+str(sy));rings.append(ring)
            if j==len(u)-1:caps[sy]=ring
    nxt=np.roll(np.arange(len(s)),-1)
    for a,b in zip(rings,rings[1:]):
        faces.extend(np.stack((a,a[nxt],b[nxt]),axis=-1));faces.extend(np.stack((a,b[nxt],b),axis=-1))
    ref=g.reference(s,np.full(len(s),L),1)
    for sy in (-1,1):
        edge=caps[sy]; columns=[edge[grid.left]];xx=[];zz=[];pairs=[]
        for a,b in zip(grid.top[1:-1],grid.bot[1:-1]):
            x=np.full(len(grid.vert)-2,ref[a,0])
            z=(1-grid.vert[1:-1])*ref[b,2]+grid.vert[1:-1]*ref[a,2]
            xx.append(x);zz.append(z);pairs.append((a,b))
        x=np.concatenate(xx);z=np.concatenate(zz)
        F=g.capjets(x,z,sy,w.t);O=g.capjets(x,z,sy,0.)
        ids=put(F,O,-sy,'disk'+str(sy)).reshape(len(pairs),-1)
        reports['disk'+str(sy)]=region_summary(F,O)
        for (a,b),row in zip(pairs,ids):columns.append(np.r_[edge[b],row,edge[a]])
        columns.append(edge[grid.right])
        for a,b in zip(columns,columns[1:]):
            f1=np.stack((a[:-1],b[:-1],b[1:]),axis=-1);f2=np.stack((a[:-1],b[1:],a[1:]),axis=-1)
            faces.extend(f1[:,::-1] if sy>0 else f1);faces.extend(f2[:,::-1] if sy>0 else f2)
    return np.concatenate(pc),np.concatenate(nc),np.concatenate(base),np.asarray(faces),reports


def rim_reports(w,axis):
    g=w.g;res={}
    for sg in (-1,1):
        for u0 in (0.,L):
            u=np.full(len(axis),u0);F,O=w.field(axis,u,sg)
            # Compare with independent physical continuation of each whole boundary.
            a=g.reference_jets(axis,u,sg,w.t) if u0==0. else g.baseline_jets(axis,u,sg,w.t)
            res[str((sg,u0))]=np.max(norms(F-a),axis=0).tolist()
    z=np.linspace(0.,L,15)
    F,_=w.field(np.zeros_like(z),z,1);R,_=w.field(np.full_like(z,g.period),z,1)
    res['physical_angular_period_six_jets']=np.max(norms(F-R),axis=0).tolist()
    # Unwrapped one-sided locations document the actual seam beyond endpoint routing.
    h=2.e-5
    A,_=w.field(np.zeros_like(z)+h,z,1);B1,_=w.field(np.zeros_like(z)+g.period-h,z,1)
    res['one_sided_angular_near_traces_six_jets']=np.max(norms(A-B1),axis=0).tolist()
    return res


def normal_data(w,ns,nr):
    g=w.g;s=np.linspace(-g.sh,g.sh,ns)
    s=np.unique(np.r_[s,g.arcmarks,-g.arcmarks])
    u=proper_axis(np.linspace(0.,L,nr),[U,U+EASE,L-EASE,L-.7*EASE,L-.15*EASE],0.,L)
    S,V=np.meshgrid(s,u,indexing='ij')
    C,J,ch=w.normal_residual(S,V);a=np.unravel_index(np.argmax(abs(C)),C.shape)
    return dict(max_scalar=float(abs(C[a])),scalar_material=[float(S[a]),float(V[a])],
                max_signed_density_error=float(np.max(abs(J))),chart=ch,sites=C.size,unsewn=w.raw)


def observations(w,grid,meshpath=None,full=True):
    p,n,p0,faces,regions=geometry(w,grid)
    result=dict(phase=w.t,regions=regions,whole_gram=max(z['gram'] for z in regions.values()),
                principal=max(z['principal'] for z in regions.values()),
                min_area=min(z['min_area'] for z in regions.values()))
    errors={}
    def observe(key,op):
        try:result[key]=op()
        except Exception as exc:result[key]=None;errors[key]=type(exc).__name__+': '+str(exc)
    if meshpath is not None:observe('mesh',lambda:meshfile(meshpath,p,faces))
    observe('physical_rims',lambda:rim_reports(w,grid.s))
    observe('normal_equation',lambda:normal_data(w,max(13,len(grid.s)//4),max(12,len(grid.u)//2)))
    edges=np.unique(np.sort(faces[:,[0,1,1,2,2,0]].reshape(-1,2),axis=1),axis=0)
    observe('initial_diameter',lambda:diameter(p0))
    if result['initial_diameter'] is not None:
        radius=.03*result['initial_diameter']['value']
        observe('signed_balls',lambda:balls(p,n,radius))
    observe('ordered_chords',lambda:ordered_chords(p,n,edges))
    if full:
        observe('triangle_contacts',lambda:triangle_contacts(p,faces))
        observe('diameter',lambda:diameter(p))
        def shape():
            d=result['diameter']['value'];d0=result['initial_diameter']['value']
            a=ConvexHull(p);b=ConvexHull(p0);radius=max(d,d0)
            v=abs(a.volume-b.volume);vol=(radius**3+3*v/(4*np.pi))**(1/3)-radius
            return dict(diameter_quotient_lower=abs(d-d0)/2,convex_volume_quotient_lower=max(0.,vol),
                        convex_volume=float(a.volume),initial_convex_volume=float(b.volume))
        observe('finite_shape',shape)
    old=cKDTree(p0);cur=cKDTree(p)
    result['whole_image']=dict(held_vertex_cloud=float(max(old.query(p)[0].max(),cur.query(p0)[0].max())),
            fixed_frame_support_lower=float(np.max(abs(np.r_[p.max(0)-p0.max(0),p.min(0)-p0.min(0)]))),
            left_support_shift=float(p[:,0].min()-p0[:,0].min()),original_analytic_D_upper=32.70,
            original_fixed_chamber_grip_lower=15.,scope='finite mesh support; R930 transverse-shooting image bound is separate')
    result['errors']=errors;result['vertices']=len(p);result['faces']=len(faces)
    return result
