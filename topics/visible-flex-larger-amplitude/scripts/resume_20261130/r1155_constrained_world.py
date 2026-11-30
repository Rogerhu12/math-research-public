"""Run147: broad smooth grip extension on the same original R1152 fixed metric.

The current carrier, material nodes, all Fourier frequencies and all temporal
words remain those of Run146. The hard zero grip set is unchanged; its exterior
transition is wider. Every Cartesian derivative below differentiates that
actual mask, including its first and second derivatives.
"""
import hashlib
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
import r1152_moving_parallel_thick_sphere as shape
import r1155_unit_speed_neutral_axis as carrier
from r1148_curvature_reserve_capped_mount import Jet
import r1148_curvature_reserve_capped_mount as elementary

JET = ('p','a','u','aa','au','uu')
TAU = 2*np.pi
FAMILIES = ('joint-cartesian','signed-sheets','cap-and-rim')
BASELINE = dict(name='R1155 complete unit-speed neutral-axis carrier',
    path='topics/visible-flex-larger-amplitude/scripts/resume_20261130/r1155_unit_speed_neutral_axis.py',
    git_blob_sha='79c3ab8a3652c6fcaccb58833c9d1dbbe1d76194',
    sha256='37c64f9c2e50a41934abee7f2666c2d063c1b46ac01c2aadf18944ae2561fca1')

GRIP_TRANSITION = dict(
    original_zero_plateau_x=[-1.,1.], original_zero_plateau_y=[-.03,.03],
    original_zero_plateau_z_half=.003,
    exterior_widths_xyz=[.50,.50,.75],
    original_zero_face_height=-(shape.SIDE+shape.LIP/2.+shape.OFFSET),
    definition='one minus the product of the three original C2 band functions; same zero plateau, broader exterior transitions')


def grip_mask(original):
    x,y,z=original;g=elementary;c=GRIP_TRANSITION
    h=c['original_zero_face_height'];wx,wy,wz=c['exterior_widths_xyz']
    return 1.-g.band(x,-1.,1.,wx)*g.band(y,-.03,.03,wy)*g.band(z,h-.003,h+.003,wz)


def digest(b):
    return hashlib.sha256(b).hexdigest()


def angles(n):
    # Monotone weighted sum of the normal angle and both genuine ellipse parameters.
    # The weight includes the complete .95 offset and the core-wave horizontal allowance.
    lo=np.zeros(n); hi=np.full(n,TAU); target=TAU*np.arange(n)/n
    for _ in range(53):
        q=(lo+hi)/2
        h=np.mod(np.arctan2(.001*np.sin(q),np.cos(q)),TAU)
        k=np.mod(np.arctan2(.020*np.sin(q),.0005*np.cos(q)),TAU)
        below=(1.166*q+h+.020*k)/2.186<target
        lo=np.where(below,q,lo);hi=np.where(below,hi,q)
    q=(lo+hi)/2
    extras=np.array([0.,np.pi/2,np.pi,3*np.pi/2,np.arctan2(.60,-.80)])
    for x in extras:
        q=q[np.abs(np.angle(np.exp(1j*(q-x))))>1e-12]
    return np.sort(np.r_[q,extras])


def support_lip_mark():
    # Preserve the original R1152 marked lip address and every original mesh node.
    # It is a valid material witness, not an asserted support maximizer of the
    # new carrier or of any fitted corrected surface.
    right = 1.
    left = 0.
    s = shape.MAX_SINE
    wanted = s / (np.sqrt(1. - s*s) + s)
    for _ in range(53):
        mid = (left+right)/2.
        if mid**3*(10.+mid*(-15.+6.*mid)) < wanted:
            left = mid
        else:
            right = mid
    return shape.LIP*(left+right)/2.


class Mesh:
    def __init__(self,nr,nq):
        self.q=q=angles(int(nq)); na=len(q)
        labels=[]; aa=[]; uu=[]
        face_edge=shape.section(q,shape.PADDING-shape.LIP/2)
        def pole(s):
            labels.append(np.array([s+'_face']));aa.append([0.]);uu.append([0.])
        def ring(label,a,u):
            labels.append(np.full(na,label));aa.append(np.broadcast_to(a,(na,)));uu.append(np.broadcast_to(u,(na,)))
        nf=max(4,int(nr)//4);nl=max(4,int(nr)//5)
        pole('lower')
        for f in np.linspace(0.,1.,nf+1)[1:]:
            ring('lower_face',f*face_edge[:,0],f*face_edge[:,1])
        lip=np.linspace(0.,shape.LIP,nl+1)
        for must in (support_lip_mark(),shape.LIP/2.):
            lip=np.r_[lip[abs(lip-must)>2e-14],must]
        lip=np.sort(lip)
        for b in lip[-2::-1]:
            ring('lower_lip',q,b)
        z=np.unique(np.round(np.r_[np.linspace(-shape.SIDE,shape.SIDE,int(nr)+1),
            np.linspace(-shape.HALF,shape.HALF,25),-1.02,0.,1.02,
            shape.TURN_START,shape.TURN_START+shape.RAMP,shape.TURN_START+shape.TURN_LENGTH-shape.RAMP,
            shape.TURN_START+shape.TURN_LENGTH],13))
        for v in z[1:]:
            ring('wall',q,v)
        for b in lip[1:]:
            ring('upper_lip',q,b)
        for f in np.linspace(1.,0.,nf+1)[1:-1]:
            ring('upper_face',f*face_edge[:,0],f*face_edge[:,1])
        pole('upper')
        self.labels=np.concatenate(labels);self.a=np.concatenate(aa);self.u=np.concatenate(uu)
        self.sign=np.where(self.labels=='lower_lip',-1.,np.where(self.labels=='lower_face',-1.,1.))
        nv=len(self.a);r=np.arange(1,nv-1,dtype='<i4').reshape(-1,na);s=np.roll(r,-1,axis=1)
        self.faces=np.vstack((np.column_stack((np.zeros(na),s[0],r[0])),
            np.stack((r[:-1],s[:-1],s[1:]),-1).reshape(-1,3),
            np.stack((r[:-1],s[1:],r[1:]),-1).reshape(-1,3),
            np.column_stack((r[-1],s[-1],np.full(na,nv-1))))).astype('<i4')
        es=np.vstack((self.faces[:,:2],self.faces[:,1:],self.faces[:,[2,0]]))
        self.edges,inv,counts=np.unique(np.sort(es,axis=1),axis=0,return_inverse=True,return_counts=True)
        bal=np.bincount(inv,weights=np.sign(es[:,1]-es[:,0]))
        graph=coo_matrix((np.ones(len(self.edges)),self.edges.T),shape=(nv,nv)).tocsr()
        self.facts=dict(vertices=nv,faces=len(self.faces),edges=len(self.edges),euler=nv-len(self.edges)+len(self.faces),
            components=int(connected_components(graph,directed=False,return_labels=False)),
            wrong_edge_incidence=int(np.sum(counts!=2)),wrong_edge_orientation=int(np.count_nonzero(bal)),
            angular_nodes=na,radial_rings=len(r),face_i32_sha256=digest(self.faces.tobytes()),
            angle_sha256=digest(q.astype('<f8').tobytes()))
    def address(self,i):
        i=int(i)
        return dict(vertex=i,chart=str(self.labels[i]),a=float(self.a[i]),u=float(self.u[i]))


def base(labels,a,u,t):
    out=np.empty((len(a),6,3))
    for chart in np.unique(labels):
        ix=np.flatnonzero(labels==chart)
        val=carrier.evaluate(str(chart),a[ix],u[ix],float(t))
        out[ix]=np.stack([val[k] for k in JET],axis=1)
    return out


def wave_keys(fam,order):
    parts=[]
    for x in range(-order,order+1):
        for y in range(-order,order+1):
            for z in range(-2*order,2*order+1):
                q=(x,y,z)
                if q==(0,0,0) or next(v for v in q if v)<0:
                    continue
                keep=abs(x)+abs(y)+abs(z)<=order
                if fam=='signed-sheets':
                    keep|=abs(x)+abs(y)<=1 and abs(z)<=2*order
                if fam=='cap-and-rim':
                    keep|=abs(x)+abs(y)<=order and abs(z)<=1
                if keep:parts.append(q)
    parts.sort(key=lambda q:(sum(abs(v) for v in q),q))
    return [(0,0,0,0)]+[q+(p,) for q in parts for p in (0,1)]


def timeword(degree,t):
    return t*t*np.polynomial.chebyshev.chebvander(np.asarray([2*t-1]),degree)[0]


class World:
    def __init__(self,family,order,degree,coefficients=None):
        self.family,self.order,self.degree=family,int(order),int(degree)
        self.keys=wave_keys(family,self.order);self.shape=(self.degree+1,len(self.keys),3)
        self.z=np.zeros(self.shape) if coefficients is None else np.asarray(coefficients,float).reshape(self.shape)
    def identity(self):
        head=json.dumps([self.family,self.order,self.degree,self.keys],separators=(',',':')).encode()
        field_head=json.dumps([BASELINE,GRIP_TRANSITION,self.family,self.order,self.degree,self.keys],separators=(',',':')).encode()
        return dict(family=self.family,order=self.order,time_degree=self.degree,coefficients=int(self.z.size),
            sha256=digest(field_head+self.z.astype('<f8').tobytes()),keys_sha256=digest(head),
            current_carrier=dict(BASELINE),grip_transition=dict(GRIP_TRANSITION),
            feature_definition_sha256=digest(json.dumps(GRIP_TRANSITION,sort_keys=True,separators=(',',':')).encode()))
    def lift(self,old):
        nd=min(self.degree,old.degree)+1;lookup={tuple(k):i for i,k in enumerate(self.keys)}
        for j,k in enumerate(old.keys):
            if k in lookup:self.z[:nd,lookup[k],:]=old.z[:nd,j,:]
    def at(self,t):
        return np.einsum('t,tkj->kj',timeword(self.degree,t),self.z)
    def direct(self,chart,a,u,t):
        av,uv=np.broadcast_arrays(np.asarray(a,float),np.asarray(u,float));sh=av.shape
        tab=Table(self,np.full(av.size,chart,dtype=object),av.ravel(),uv.ravel())
        return tab.field(t,self.at(t)).reshape(sh+(6,3))


class Table:
    def __init__(self,world,labels,a,u):
        self.labels,self.a,self.u=np.asarray(labels),np.asarray(a),np.asarray(u)
        self.ref=base(self.labels,self.a,self.u,0.)
        key=np.asarray(world.keys);wave=np.pi*key[:,:3]*np.array([.5,1.,.25])
        x=self.ref@wave.T
        phase=x[:,0];co=np.cos(phase);si=np.sin(phase)
        val=np.where(key[:,3]==0,co,si);prime=np.where(key[:,3]==0,-si,co)
        rays=[Jet(*self.ref[:,:,i].T) for i in range(3)]
        mask=grip_mask(rays)
        mv,ma,mu,maa,mau,muu=[np.broadcast_to(q,(len(self.a),))[:,None] for q in mask.parts()]
        fx=prime*x[:,1];fy=prime*x[:,2]
        feature=np.stack((mv*val,ma*val+mv*fx,mu*val+mv*fy,
            maa*val+2*ma*fx+mv*(prime*x[:,3]-val*x[:,1]**2),
            mau*val+ma*fy+mu*fx+mv*(prime*x[:,4]-val*x[:,1]*x[:,2]),
            muu*val+2*mu*fy+mv*(prime*x[:,5]-val*x[:,2]**2)),axis=1)
        self.b=feature.reshape(-1,len(key))
    def field(self,t,coeff):
        old=self.ref if t==0 else base(self.labels,self.a,self.u,t)
        return old+(self.b@coeff).reshape(-1,6,3)
    def adj(self,values):
        return self.b.T@values.reshape(-1,3)


class Tiled:
    def __init__(self,w,mesh):
        self.w=w;self.mesh=mesh
        self.ref=base(mesh.labels,mesh.a,mesh.u,0.)
        # Contract the *same* spatial word once per tile. Every physical phase retains
        # every temporal coefficient and receives its own Cartesian base section.
        coeff=w.z.transpose(1,0,2).reshape(len(w.keys),-1)
        self.arr=np.empty((len(mesh.a),6,w.degree+1,3))
        for i in range(0,len(mesh.a),256):
            sl=slice(i,min(len(mesh.a),i+256))
            tab=Table(w,mesh.labels[sl],mesh.a[sl],mesh.u[sl])
            self.arr[sl]=(tab.b@coeff).reshape(-1,6,w.degree+1,3)
    def field(self,t):
        if t==0.:return self.ref
        m=self.mesh
        return base(m.labels,m.a,m.u,t)+np.einsum('d,njdc->njc',timeword(self.w.degree,t),self.arr)


def joins(world,q,t):
    """At four true complete rims compare all jets in the same local coordinates."""
    rep={}
    for cap,sg in [('upper',1.),('lower',-1.)]:
        w=world.direct('wall',q,float(sg*shape.SIDE),t)
        l=world.direct(cap+'_lip',q,0.,t)
        cmp=w.copy();cmp[:,2]*=sg;cmp[:,4]*=sg
        rep[cap+'_wall']=np.linalg.norm(l-cmp,axis=-1).max(axis=0).tolist()
        l=world.direct(cap+'_lip',q,shape.LIP,t)
        old=shape.evaluate(cap+'_lip',q,shape.LIP,0.)
        f=world.direct(cap+'_face',old['p'][:,0],old['p'][:,1],t)
        base_dir=[old[k][:,:2] for k in JET]
        def push(direction):
            return np.einsum('ni,nij->nj',direction,f[:,1:3])
        def second(a,b,ab):
            return (push(ab)+(a[:,0]*b[:,0])[:,None]*f[:,3]+
                (a[:,0]*b[:,1]+a[:,1]*b[:,0])[:,None]*f[:,4]+(a[:,1]*b[:,1])[:,None]*f[:,5])
        _,a,b,aa,ab,bb=base_dir
        cmp=np.stack((f[:,0],push(a),push(b),second(a,a,aa),second(a,b,ab),second(b,b,bb)),axis=1)
        rep[cap+'_face']=np.linalg.norm(l-cmp,axis=-1).max(axis=0).tolist()
    return rep
