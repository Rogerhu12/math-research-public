"""Run152: one fixed R1193 metric and C2 Cartesian corrections on the entire sphere.

The independent prescribed metric is never replaced by a fitted phase-zero Gram
matrix. The temporal basis includes its constant term at t=0. A complete ambient
Fourier word moves every non-grip chart, and nested C2 tensor B-splines add local
resolution on the actual top rectangle. Both are multiplied by the same genuine
closed grip plateau. Sparse six-jet matrices retain every nonzero coefficient.
"""
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import sys
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix, hstack, coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import Delaunay
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"resume_20261129"))
import r1193_axial_packet_native as native
import r1193_balanced_packet_sphere as carrier
import r1193_physical_material_and_bulk_export as physical
import r1148_curvature_reserve_capped_mount as elementary
from r1148_curvature_reserve_capped_mount import Jet

FAMILIES=("joint-cartesian","signed-sheets","cap-and-rim")
FREQUENCY_SCALE=(2.,2.,4.)
NATIVE_SUBDIV=12
NATIVE_FLOW_STEPS=6
CARRIER=carrier.World(NATIVE_SUBDIV,NATIVE_FLOW_STEPS)
BASELINE=dict(name="R1193 independent fixed metric and finite whole sphere",
    native_subdiv=NATIVE_SUBDIV,native_flow_steps=NATIVE_FLOW_STEPS,
    k=native.K,w=native.W,ell=native.ELL,edge=native.EDGE,
    target="prescribed target_xy/target_cartesian; independent of current t=0 positions",
    initial_can_move=True)
GRIP_MATERIAL_X=(-.13999,.13999)
GRIP_MATERIAL_Y=(native.GRIP_Y,native.GRIP_Y)
GRIP_CENTER=CARRIER.top_xy(0.,native.GRIP_Y,0.)[0]
GRIP_TANGENT=np.array([0.,1.,-native.K])/np.sqrt(1+native.K**2)
GRIP_NORMAL=np.array([0.,native.K,1.])/np.sqrt(1+native.K**2)
GRIP_TRANSITION=dict(x_plateau=[-.139999,.139999],
    tangent_plateau=[-.00016,.00016],normal_plateau=[-.00002,.00002],
    widths=[.045,.012,.025],center=GRIP_CENTER.tolist(),
    tangent=GRIP_TANGENT.tolist(),normal=GRIP_NORMAL.tolist(),
    material_closed_rectangle=[-.13999,.13999,native.GRIP_Y-.00015,native.GRIP_Y+.00015])
FEATURE=dict(frequency_scale=FREQUENCY_SCALE,ambient_order_ceiling=3,
    local_top="C2 degree-three tensor B-splines with exact physical pulse and taper breaks",
    mask=GRIP_TRANSITION,reference="one frozen finite R1193 phase-zero position",
    time="all Chebyshev degrees starting at zero; no factor vanishing at t=0")
CLOCK=dict(phase_interval=[0.,1.],physical_clock="pi*(1-t)",fixed=True)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def timeword(degree,t):
    return np.polynomial.chebyshev.chebvander(np.asarray([2*float(t)-1]),degree)[0]

def base(labels,a,u,t):
    labels,a,u=np.broadcast_arrays(np.asarray(labels),np.asarray(a,float),np.asarray(u,float))
    out=np.empty((labels.size,6,3))
    lab,xx,yy=labels.ravel(),a.ravel(),u.ravel()
    for name in np.unique(lab):
        ids=np.flatnonzero(lab==name)
        if name=="top":out[ids]=CARRIER.top_xy(xx[ids],yy[ids],float(t))
        elif name=="bottom":out[ids]=CARRIER.bottom_xy(xx[ids],yy[ids],float(t))
        elif name=="side":out[ids]=CARRIER.side(xx[ids],yy[ids],float(t))
        else:raise ValueError("Unknown chart "+str(name))
    return out.reshape(labels.shape+(6,3))

def target(labels,a,u):
    labels,a,u=np.broadcast_arrays(np.asarray(labels),np.asarray(a,float),np.asarray(u,float))
    out=np.empty((labels.size,3))
    lab,xx,yy=labels.ravel(),a.ravel(),u.ravel()
    for name in np.unique(lab):
        ids=np.flatnonzero(lab==name)
        out[ids]=(CARRIER.target_cartesian(name,xx[ids],yy[ids])
                  if name in ("top","bottom") else CARRIER.target(name,xx[ids],yy[ids]))
    return out.reshape(labels.shape+(3,))

def metric_inverse(labels,a,u):
    g=target(labels,a,u)
    matrix=np.stack((np.stack((g[...,0],g[...,1]),-1),
                     np.stack((g[...,1],g[...,2]),-1)),-2)
    return np.linalg.inv(np.linalg.cholesky(matrix))

def grip_mask(ref):
    rays=[Jet(*ref[:,:,j].T) for j in range(3)]
    x=rays[0]-GRIP_CENTER[0]
    tangent=sum(GRIP_TANGENT[j]*(rays[j]-GRIP_CENTER[j]) for j in range(3))
    normal=sum(GRIP_NORMAL[j]*(rays[j]-GRIP_CENTER[j]) for j in range(3))
    bands=(elementary.band(x,*GRIP_TRANSITION["x_plateau"],.045)
           *elementary.band(tangent,*GRIP_TRANSITION["tangent_plateau"],.012)
           *elementary.band(normal,*GRIP_TRANSITION["normal_plateau"],.025))
    return 1.-bands

def multiply_jet(left,right):
    a,b=left,right
    return np.stack((a[:,0]*b[:,0],
        a[:,1]*b[:,0]+a[:,0]*b[:,1],
        a[:,2]*b[:,0]+a[:,0]*b[:,2],
        a[:,3]*b[:,0]+2*a[:,1]*b[:,1]+a[:,0]*b[:,3],
        a[:,4]*b[:,0]+a[:,1]*b[:,2]+a[:,2]*b[:,1]+a[:,0]*b[:,4],
        a[:,5]*b[:,0]+2*a[:,2]*b[:,2]+a[:,0]*b[:,5]),axis=1)

def wave_keys(family,order):
    order=min(int(order),3)
    parts=[]
    for x in range(-order,order+1):
        for y in range(-order,order+1):
            for z in range(-2*order,2*order+1):
                q=(x,y,z)
                if q==(0,0,0) or next(v for v in q if v)<0:continue
                keep=sum(abs(v) for v in q)<=order
                if family=="signed-sheets":keep|=abs(x)+abs(y)<=1 and abs(z)<=2*order
                if family=="cap-and-rim":keep|=abs(x)+abs(y)<=order and abs(z)<=1
                if keep:parts.append(q)
    parts.sort(key=lambda q:(sum(abs(v) for v in q),q))
    return [(0,0,0,0)]+[q+(v,) for q in parts for v in (0,1)]

def _unique_knots(values,left,right):
    # The required exact endpoints win over roundoff-duplicate ordinary nodes.
    arr=np.sort(np.asarray(values,float))
    out=[float(left)]
    for x in arr:
        if left<x<right and x-out[-1]>2e-13:out.append(float(x))
    if right-out[-1]>2e-13:out.append(float(right))
    else:out[-1]=float(right)
    return np.r_[[left]*3,out,[right]*3]

def knot_vectors(order):
    level=max(1,int(order)-1)
    xb=np.r_[np.linspace(-.395,.395,2**level+1),
        0.,-.14,.14,[-.1405-.0005,-.1405,-.1405+.0005],
        [.1405-.0005,.1405,.1405+.0005],
        [-.2675-.0005,-.2675,-.2675+.0005],
        [.2675-.0005,.2675,.2675+.0005],
        [-.3945-.0005,-.3945,-.3945+.0005],
        [.3945-.0005,.3945,.3945+.0005]]
    extent=3*native.W
    yb=np.r_[native.grid(1),np.linspace(-extent,extent,2**(level+2)+1),
             native.GRIP_Y+np.array([-.00015,0.,.00015])]
    return _unique_knots(xb,-.395,.395),_unique_knots(yb,-extent,extent)

@lru_cache(maxsize=32)
def _spline(knots):
    knots=np.asarray(knots,float)
    return BSpline(knots,np.eye(len(knots)-4),3,extrapolate=False)

def _prolong_axis(values,old,new,axis):
    spline=BSpline(old,np.moveaxis(values,axis,0),3,axis=0,extrapolate=False)
    # Existing knots are literally present in every later declared dyadic grid.
    old_unique,old_count=np.unique(old,return_counts=True)
    new_unique,new_count=np.unique(new,return_counts=True)
    for knot,count in zip(new_unique,new_count):
        at=np.flatnonzero(old_unique==knot)
        before=int(old_count[at[0]]) if len(at) else 0
        if count>before:spline=spline.insert_knot(float(knot),int(count-before))
    if not np.array_equal(spline.t,new):
        raise ArithmeticError("Declared B-spline refinement is not nested")
    # The declared interpolation axis was zero; discard only documented unused tail coefficients.
    return np.moveaxis(spline.c[:len(new)-4],0,axis)

class World:
    def __init__(self,family,order,degree,coefficients=None):
        if family not in FAMILIES:raise ValueError(family)
        self.family,self.order,self.degree=family,int(order),int(degree)
        self.keys=wave_keys(family,self.order)
        self.kx,self.ky=knot_vectors(self.order)
        self.nx,self.ny=len(self.kx)-4,len(self.ky)-4
        self.local_shape=(self.nx-6,self.ny-6)
        self.nlocal=int(np.prod(self.local_shape))
        self.nfeatures=len(self.keys)+self.nlocal
        self.shape=(self.degree+1,self.nfeatures,3)
        self.z=np.zeros(self.shape) if coefficients is None else np.asarray(coefficients,float).reshape(self.shape)
    def at(self,t):
        return np.einsum("d,dkc->kc",timeword(self.degree,t),self.z)
    def identity(self):
        description=dict(baseline=BASELINE,clock=CLOCK,feature=FEATURE,
            family=self.family,order=self.order,time_degree=self.degree,
            ambient_keys=self.keys,x_knots=self.kx.tolist(),y_knots=self.ky.tolist())
        head=json.dumps(description,sort_keys=True,separators=(",",":")).encode()
        return dict(family=self.family,order=self.order,time_degree=self.degree,
            coefficients=int(self.z.size),ambient_modes=len(self.keys),
            local_tensor_shape=list(self.local_shape),feature_sha256=digest(head),
            sha256=digest(head+self.z.astype("<f8").tobytes()),
            initial_can_move=True,fixed_target=BASELINE["target"])
    def lift(self,old):
        degrees=min(self.degree,old.degree)+1
        lookup={tuple(key):i for i,key in enumerate(self.keys)}
        for j,key in enumerate(old.keys):
            if tuple(key) not in lookup:raise ArithmeticError("Lost ambient feature on refinement")
            self.z[:degrees,lookup[tuple(key)]]=old.z[:degrees,j]
        full=np.zeros((degrees,old.nx,old.ny,3))
        full[:,3:-3,3:-3]=old.z[:degrees,len(old.keys):].reshape((degrees,*old.local_shape,3))
        full=_prolong_axis(full,old.kx,self.kx,1)
        full=_prolong_axis(full,old.ky,self.ky,2)
        self.z[:degrees,len(self.keys):]=full[:,3:-3,3:-3].reshape(degrees,self.nlocal,3)
    def direct(self,chart,a,u,t):
        a,u=np.broadcast_arrays(np.asarray(a,float),np.asarray(u,float))
        table=Table(self,np.full(a.size,chart),a.ravel(),u.ravel())
        return table.field(float(t),self.at(float(t))).reshape(a.shape+(6,3))
    def regularization_weights(self):
        wave=1+np.sum((np.asarray(self.keys)[:,:3]*np.asarray(FREQUENCY_SCALE))**2,axis=1)
        # Penalize coefficient size on local cells without making the fixed tiny
        # physical rounding intervals an artificial 1/h^2 equality constraint.
        local=np.full(self.nlocal,1.+self.order**2)
        return np.r_[wave,local]

class Table:
    def __init__(self,w,labels,a,u):
        self.labels,self.a,self.u=np.asarray(labels),np.asarray(a,float),np.asarray(u,float)
        self.ref=base(self.labels,self.a,self.u,0.)
        self.target=target(self.labels,self.a,self.u)
        n=len(self.a);ng=len(w.keys)
        ambient=[]
        lr,lc,lv=[],[],[]
        key=np.asarray(w.keys);wave=np.pi*key[:,:3]*np.asarray(FREQUENCY_SCALE)
        bx,by=_spline(tuple(w.kx)),_spline(tuple(w.ky))
        for begin in range(0,n,256):
            end=min(n,begin+256);ref=self.ref[begin:end]
            mask=grip_mask(ref)
            mv=np.stack(np.broadcast_arrays(*mask.parts()),axis=1)
            phase=ref@wave.T
            co,si=np.cos(phase[:,0]),np.sin(phase[:,0])
            val=np.where(key[:,3]==0,co,si);prime=np.where(key[:,3]==0,-si,co)
            word=np.stack((val,prime*phase[:,1],prime*phase[:,2],
                prime*phase[:,3]-val*phase[:,1]**2,
                prime*phase[:,4]-val*phase[:,1]*phase[:,2],
                prime*phase[:,5]-val*phase[:,2]**2),axis=1)
            ambient.append(csr_matrix(multiply_jet(mv[:,:,None],word).reshape(-1,ng)))
            ids=np.flatnonzero((self.labels[begin:end]=="top")
                &(abs(self.a[begin:end])<.395)&(abs(self.u[begin:end])<3*native.W))
            if not len(ids):continue
            x,y=self.a[begin+ids],self.u[begin+ids]
            xx=[bx(x,nu=j)[:,3:-3] for j in range(3)]
            yy=[by(y,nu=j)[:,3:-3] for j in range(3)]
            for row,local in enumerate(ids):
                ix=np.flatnonzero(np.any(np.stack([v[row]!=0. for v in xx]),axis=0))
                iy=np.flatnonzero(np.any(np.stack([v[row]!=0. for v in yy]),axis=0))
                if not len(ix) or not len(iy):continue
                i,j=np.meshgrid(ix,iy,indexing="ij");i=i.ravel();j=j.ravel()
                word=np.stack((xx[0][row,i]*yy[0][row,j],
                    xx[1][row,i]*yy[0][row,j],xx[0][row,i]*yy[1][row,j],
                    xx[2][row,i]*yy[0][row,j],xx[1][row,i]*yy[1][row,j],
                    xx[0][row,i]*yy[2][row,j]),axis=0)[None]
                product=multiply_jet(mv[local:local+1,:,None],word)[0]
                cols=i*w.local_shape[1]+j
                rr,cc=np.nonzero(product)
                lr.extend(((begin+local)*6+rr).tolist())
                lc.extend(cols[cc].tolist());lv.extend(product[rr,cc].tolist())
        from scipy.sparse import vstack
        ambient=vstack(ambient,format="csr")
        local=coo_matrix((lv,(lr,lc)),shape=(6*n,w.nlocal)).tocsr()
        self.b=hstack((ambient,local),format="csr")
        self.b.eliminate_zeros()
    def field(self,t,coefficients):
        return base(self.labels,self.a,self.u,t)+(self.b@coefficients).reshape(-1,6,3)
    def adj(self,values):
        return self.b.T@values.reshape(-1,3)

class Tiled:
    def __init__(self,w,mesh):
        self.w,self.mesh=w,mesh
        self.ref=base(mesh.labels,mesh.a,mesh.u,0.)
        self.target=target(mesh.labels,mesh.a,mesh.u)
        self.arr=np.empty((len(mesh.a),6,w.degree+1,3))
        coefficient=w.z.transpose(1,0,2).reshape(w.nfeatures,-1)
        for i in range(0,len(mesh.a),1024):
            end=min(len(mesh.a),i+1024)
            tab=Table(w,mesh.labels[i:end],mesh.a[i:end],mesh.u[i:end])
            self.arr[i:end]=(tab.b@coefficient).reshape(end-i,6,w.degree+1,3)
        self.initial=self.field(0.)
    def correction(self,t):
        return np.einsum("d,njdc->njc",timeword(self.w.degree,t),self.arr)
    def field(self,t):
        m=self.mesh
        return base(m.labels,m.a,m.u,t)+self.correction(t)

def _face_layout(name,nr,nq):
    angles=physical.angular_stations(nq)
    boundary=carrier.support(angles)[0]
    points=[np.array([[0.,0.],[0.,.75]])]
    rings=np.linspace(0.,1.,max(5,nr//2)+1)[1:-1]
    for radius in rings:
        xy=radius*boundary
        if name=="top":
            xy=xy[(abs(xy[:,0])>=.395)|(abs(xy[:,1])>=3*native.W)]
        points.append(xy)
    if name=="top":
        x=np.unique(np.r_[np.linspace(-.395,.395,2*nr+1),
            [-.395,-.3945,-.394,-.268,-.2675,-.267,-.141,-.1405,-.14,
             -.13999,0.,.13999,.14,.1405,.141,.267,.2675,.268,.394,.3945,.395]])
        y=np.unique(np.r_[np.linspace(-3*native.W,3*native.W,2*nr+1),
             native.grid(1),native.GRIP_Y+np.array([-.00015,0.,.00015])])
        xx,yy=np.meshgrid(x,y,indexing="ij")
        points.append(np.column_stack((xx.ravel(),yy.ravel())))
    else:
        for x,y,r in carrier.MARKS:
            ang=np.arange(24)*2*np.pi/24
            points.append(np.array([[x,y]]))
            for factor in (.5,1.):
                points.append(np.column_stack((x+factor*r*np.cos(ang),y+factor*r*np.sin(ang))))
    before=sum(len(a) for a in points)
    points.append(boundary)
    xy,index=np.unique(np.vstack(points),axis=0,return_inverse=True)
    rim=index[before:]
    triangles=Delaunay(xy).simplices.copy()
    a,b,c=(xy[triangles[:,j]] for j in range(3))
    sign=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(b[:,1]-a[:,1])*(c[:,0]-a[:,0])
    wrong=sign<0
    triangles[wrong]=triangles[wrong][:,[0,2,1]]
    if name=="bottom":triangles=triangles[:,[0,2,1]]
    return xy,triangles,rim,angles

class Mesh:
    def __init__(self,nr,nq,phases=(0.,1.)):
        nr,nq=int(nr),int(nq)
        top,ft,rt,angles=_face_layout("top",nr,nq)
        bottom,fb,rb,_=_face_layout("bottom",nr,nq)
        labels=[np.full(len(top),"top"),np.full(len(bottom),"bottom")]
        aa=[top[:,0],bottom[:,0]];uu=[top[:,1],bottom[:,1]]
        faces=[ft,fb+len(top)]
        rows=[rt];offset=len(top)+len(bottom)
        for su in physical.meridian_stations(max(16,nr//2))[1:-1]:
            labels.append(np.full(len(angles),"side"))
            aa.append(np.full(len(angles),su));uu.append(angles)
            rows.append(offset+np.arange(len(angles)))
            offset+=len(angles)
        rows.append(rb+len(top))
        for a,b in zip(rows,rows[1:]):
            next_a=np.roll(a,-1);next_b=np.roll(b,-1)
            faces.extend((np.column_stack((a,b,next_b)),np.column_stack((a,next_b,next_a))))
        self.labels=np.concatenate(labels);self.a=np.concatenate(aa);self.u=np.concatenate(uu)
        self.faces=np.asarray(np.vstack(faces),dtype="<i4")
        self.sign=np.where(self.labels=="bottom",-1.,1.)
        edges=np.vstack((self.faces[:,:2],self.faces[:,1:],self.faces[:,[2,0]]))
        self.edges,index,count=np.unique(np.sort(edges,axis=1),axis=0,return_inverse=True,return_counts=True)
        balance=np.bincount(index,weights=np.sign(edges[:,1]-edges[:,0]))
        nv=len(self.a)
        graph=coo_matrix((np.ones(len(self.edges)),self.edges.T),shape=(nv,nv)).tocsr()
        self.q=angles
        self.tip_index=int(np.argmin(np.where(self.labels=="bottom",
            self.a**2+(self.u-.75)**2,np.inf)))
        self.facts=dict(vertices=nv,faces=len(self.faces),edges=len(self.edges),
            components=int(connected_components(graph,directed=False,return_labels=False)),
            euler=nv-len(self.edges)+len(self.faces),wrong_edge_incidence=int(np.sum(count!=2)),
            wrong_edge_orientation=int(np.count_nonzero(balance)),angular_nodes=len(self.q),
            face_i32_sha256=digest(self.faces.tobytes()),
            material_address_sha256=digest(("\n".join(self.labels)).encode()+self.a.astype("<f8").tobytes()+self.u.astype("<f8").tobytes()),
            actual_tip_sample=self.address(self.tip_index),
            pulse_and_taper_knots="Complete central Cartesian product, original pulse/taper joins, grip boundary and full side returns",
            scope="One complete indexed three-chart sphere, both actual Cartesian poles and common rims")
    def address(self,i):
        i=int(i)
        return dict(vertex=i,chart=str(self.labels[i]),a=float(self.a[i]),u=float(self.u[i]))

class CurrentPacketProbe:
    def __init__(self,t,subdiv=1):
        source=physical.physical_packet_stations(CARRIER,float(t),subdiv=int(subdiv))
        self.a=source["material_x"].ravel();self.u=source["material_y"].ravel()
        self.labels=np.full(len(self.a),"top");self.sign=np.ones(len(self.a))
        self.facts=dict(sample="Actual current physical pulse/taper stations inverted through the same finite field",
            phase=float(t),nodes=len(self.a),material_address_sha256=digest(
                self.a.astype("<f8").tobytes()+self.u.astype("<f8").tobytes()))
    def address(self,i):
        i=int(i)
        return dict(vertex=i,chart="top",a=float(self.a[i]),u=float(self.u[i]),grid="current_packet")
def current_probes(mesh,t,nq):
    return (CurrentPacketProbe(t,max(1,int(nq)//64)),)

def joins(world,q,t):
    q=np.asarray(q,float);C,Cp,Cpp,n,T=carrier.support(q);zero=np.zeros_like(C)
    result={}
    for name,u,scale in (("top",0.,2*carrier.L),("bottom",1.,-2*carrier.L)):
        J=world.direct(name,C[:,0],C[:,1],t)
        face=carrier.compose(J,n,Cp,zero,T,Cpp)
        side=world.direct("side",np.full(q.shape,u),q,t)
        side[:,1]/=scale;side[:,3]/=scale**2;side[:,4]/=scale
        result[name+"-side"]=np.max(np.linalg.norm(face-side,axis=-1),axis=0).tolist()
    # The side is one C2 material chart at its equator. Its underlying two
    # analytic branches are independently compared by the exact carrier.
    def side_branch(upper):
        u=np.full(q.shape,.5)
        reference=CARRIER.register(CARRIER._side(u,q,upper),0.)
        current=CARRIER.register(CARRIER._side(u,q,upper),t)
        key=np.asarray(world.keys)
        wave=np.pi*key[:,:3]*np.asarray(FREQUENCY_SCALE)
        phase=reference@wave.T
        co,si=np.cos(phase[:,0]),np.sin(phase[:,0])
        value=np.where(key[:,3]==0,co,si);prime=np.where(key[:,3]==0,-si,co)
        words=np.stack((value,prime*phase[:,1],prime*phase[:,2],
            prime*phase[:,3]-value*phase[:,1]**2,
            prime*phase[:,4]-value*phase[:,1]*phase[:,2],
            prime*phase[:,5]-value*phase[:,2]**2),axis=1)
        mask=np.stack(np.broadcast_arrays(*grip_mask(reference).parts()),axis=1)
        features=multiply_jet(mask[:,:,None],words)
        return current+features@world.at(t)[:len(world.keys)]
    result["side-equator"]=np.max(np.linalg.norm(side_branch(True)-side_branch(False),axis=-1),axis=0).tolist()
    return result
