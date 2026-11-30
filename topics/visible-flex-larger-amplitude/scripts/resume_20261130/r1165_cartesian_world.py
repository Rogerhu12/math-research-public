"""Cartesian Fourier corrections on the five material charts of R1165.

The represented order-22, eight-term carrier fixes the initial metric for
this computation. No continuum reach or uniform precision bound is inherited.
"""
import hashlib
import json

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

import r1165_thick_sphere_spatial_caps as carrier
import r1148_curvature_reserve_capped_mount as elementary
from r1148_curvature_reserve_capped_mount import Jet

JET = ('p','a','u','aa','au','uu')
TAU = 2*np.pi
FAMILIES = ('joint-cartesian','signed-sheets','cap-and-rim')
FREQUENCY_SCALE = (.2,.2,.4)
GRIP_MATERIAL_X = (-.999,.999)
GRIP_MATERIAL_Y = (-.125,-.125)
CARRIER = carrier.World(order=22,terms=8,amplitude=2e-5)
BASELINE = dict(name='R1165 independently represented five Cartesian charts',
    path='topics/visible-flex-larger-amplitude/scripts/resume_20261130/r1165_thick_sphere_spatial_caps.py',
    git_blob_sha='8e4ed3000401e5ec6141b6136f85756815a981ff',
    sha256='ecd06c2a3fe0d068c02bee52118d00c15d5c6700aeef73cd1e5dbb338674e232',
    order=CARRIER.order,terms=CARRIER.terms,mu=CARRIER.amplitude)


def vertical_endpoint(p):
    return float(carrier.arcs((np.pi/2)*p,CARRIER.order)[1].end)


def clock_parameters():
    lower,upper=0.,1.
    d0=vertical_endpoint(lower)
    target=d0+1.
    if not d0<target<vertical_endpoint(upper):
        raise ArithmeticError('R1165 unit displacement is outside the original clock interval')
    for _ in range(64):
        middle=(lower+upper)/2
        if vertical_endpoint(middle)<target:lower=middle
        else:upper=middle
    p_end=(lower+upper)/2
    return dict(p_end=p_end,bracket=[lower,upper],d_initial=d0,d_target=target,
        actual_d_end=vertical_endpoint(p_end),bisections=64,
        phase_formula='phase = p_end*(pi/2)*t**2',order=CARRIER.order)


CLOCK = clock_parameters()
GRIP_TRANSITION = dict(original_zero_plateau_x=[-1.003,1.003],
    original_zero_plateau_y=[-.12961,-.11964],original_zero_plateau_z_half=.003,
    original_zero_face_height=-float(carrier.stationary(CARRIER.order)[0].end),
    exterior_widths_xyz=[.5,.5,.75],original_open_cap_xy=[-1.,1.,-.130,-.120],
    definition='one minus three multiplied C2 bands on original deformed Cartesian coordinates')
FEATURE = dict(angular_frequency='pi*k*frequency_scale_xyz',
    frequency_scale_xyz=FREQUENCY_SCALE,mask=GRIP_TRANSITION,
    material_position='Cartesian position returned by the frozen R1165 initial six-jet',
    components='all three Cartesian components on the whole closed surface')


def physical_phase(t):
    return CLOCK['p_end']*(np.pi/2)*float(t)**2


def grip_mask(original):
    x,y,z=original
    m=GRIP_TRANSITION
    h=m['original_zero_face_height']
    wx,wy,wz=m['exterior_widths_xyz']
    return (1.-elementary.band(x,*m['original_zero_plateau_x'],wx)
            *elementary.band(y,*m['original_zero_plateau_y'],wy)
            *elementary.band(z,h-.003,h+.003,wz))


def digest(b):
    return hashlib.sha256(b).hexdigest()


def cap_coordinates(r,phi):
    x=r*np.cos(phi)
    y=r*np.sin(phi)
    # The endpoint in the closed disk is exact on paper. Keep its floating
    # Cartesian representation in that disk if hypot rounds above A.
    rad=np.hypot(x,y)
    outside=rad>carrier.A
    if np.any(outside):
        scale=np.nextafter(carrier.A,0.)/rad[outside]
        x[outside]*=scale
        y[outside]*=scale
    return x,y


def base(labels,a,u,t):
    labels,a,u=np.broadcast_arrays(np.asarray(labels),np.asarray(a,float),np.asarray(u,float))
    phase=physical_phase(t)
    out=np.empty((labels.size,6,3))
    labs=labels.ravel()
    av,uv=a.ravel(),u.ravel()
    for chart in np.unique(labs):
        at=np.flatnonzero(labs==chart)
        if chart in ('lower_cap','upper_cap'):
            out[at]=CARRIER.cap_xy(str(chart),av[at],uv[at],phase)
        else:
            out[at]=CARRIER.chart(str(chart),av[at],uv[at],phase)
    return out.reshape(labels.shape+(6,3))


def with_knots(sample,required,tolerance=2e-13):
    # Preserve the physical knots. Only a numerically duplicate ordinary
    # sample point is discarded when it denotes the same mesh address.
    fixed=np.unique(np.asarray(required,float))
    if not len(fixed):return np.unique(sample)
    grid=np.asarray(sample,float)
    pos=np.searchsorted(fixed,grid)
    left=fixed[np.maximum(0,pos-1)]
    right=fixed[np.minimum(len(fixed)-1,pos)]
    extra=grid[np.minimum(abs(grid-left),abs(grid-right))>tolerance]
    return np.unique(np.r_[fixed,extra])


BEND_Y = tuple(float(c+carrier.HALF*v) for c in carrier.CENTERS for v in (-1.,-.5,0.,.5,1.))
Y_KNOTS = (.025,.125,*BEND_Y)


def front_knots(t):
    center=carrier.S-.34-(carrier.S-.68)*(2*physical_phase(t)/np.pi)
    return np.sort(np.array([center,*[center+s*carrier.RADIUS*carrier.ANGLE+e*carrier.ETA
                               for s in (-1.,1.) for e in (-1.,1.)]]))


def ring_angles(radius,uniform,material_marks=()):
    extra=[0.,np.pi/2,np.pi,3*np.pi/2,*material_marks]
    for y in Y_KNOTS:
        ratio=y/(carrier.LY*radius)
        tangency=8*np.finfo(float).eps
        if ratio>1.+tangency:continue
        theta=np.pi/2 if abs(1.-ratio)<=tangency else float(np.arcsin(ratio))
        extra.extend([theta,np.pi-theta])
    return with_knots(uniform,np.asarray(extra)%TAU)


def zip_rings(left,right,left_start,right_start):
    # March in increasing angle on the two closed rings. The angular edge
    # on the lower ring runs forward, the one on the upper ring runs back.
    i=j=0
    nl,nr=len(left),len(right)
    faces=[]
    while i<nl or j<nr:
        ai=left_start+i%nl
        bj=right_start+j%nr
        lnext=left[i+1] if i+1<nl else (TAU if i<nl else np.inf)
        rnext=right[j+1] if j+1<nr else (TAU if j<nr else np.inf)
        if lnext<=rnext:
            faces.append((ai,left_start+(i+1)%nl,bj))
            i+=1
        else:
            faces.append((ai,right_start+(j+1)%nr,bj))
            j+=1
    return faces


class Mesh:
    def __init__(self,nr,nq,phases=(0.,1.)):
        nr,nq=int(nr),int(nq)
        uniform=TAU*np.arange(nq)/nq
        schedule=np.unique(np.r_[0.,1.,np.atleast_1d(phases)])
        if np.any(schedule<0.) or np.any(schedule>1.):raise ValueError('Material clock outside [0,1]')
        cap_knots=CARRIER.parameters()['cap_radii']
        grip_radius=float(np.hypot(GRIP_MATERIAL_X[0],GRIP_MATERIAL_Y[0]))
        marks=np.mod(np.arctan2(GRIP_MATERIAL_Y,GRIP_MATERIAL_X),TAU)
        caps=with_knots(np.linspace(0.,carrier.A,max(4,nr//4)+1),
            [*cap_knots,grip_radius,*(y/carrier.LY for y in Y_KNOTS)])
        fronts=[0.,carrier.S/2,carrier.S]
        for t in schedule:
            fronts.extend(front_knots(t))
        channel=with_knots(np.linspace(0.,carrier.S,nr+1),fronts)
        turn_base=np.r_[np.linspace(0.,1.,nr+1),
                        np.linspace(.498,.502,max(4,nr//4)+1)]
        turn=with_knots(turn_base,CARRIER.parameters()['turn_breaks'])
        labels=[np.array(['lower_cap'])]
        aa=[np.array([0.])];uu=[np.array([0.])]
        rings=[];next_vertex=1
        def add_rings(chart,parameter):
            nonlocal next_vertex
            if not len(parameter):return
            radii=CARRIER._profile(chart,np.asarray(parameter),0.)[0][:,0]
            for z,r in zip(parameter,radii):
                marked=chart=='lower_cap' and z==grip_radius
                angles=ring_angles(r,uniform,marks if marked else ())
                if chart in ('lower_cap','upper_cap'):
                    a,u=cap_coordinates(z,angles)
                    if marked:
                        for angle,x,y in zip(marks,GRIP_MATERIAL_X,GRIP_MATERIAL_Y):
                            i=int(np.argmin(abs(angles-angle)))
                            a[i],u[i]=x,y
                else:
                    a,u=np.full(len(angles),z),angles
                labels.append(np.full(len(angles),chart))
                aa.append(a);uu.append(u)
                rings.append((angles,next_vertex))
                next_vertex+=len(angles)
        add_rings('lower_cap',caps[1:])
        add_rings('outgoing',channel[1:])
        add_rings('turn',turn[1:])
        add_rings('returning',channel[-2::-1])
        add_rings('upper_cap',caps[-2:0:-1])
        upper_pole=next_vertex
        labels.append(np.array(['upper_cap']));aa.append(np.array([0.]));uu.append(np.array([0.]))
        self.labels=np.concatenate(labels);self.a=np.concatenate(aa);self.u=np.concatenate(uu)
        self.sign=np.where(np.isin(self.labels,('lower_cap','outgoing','turn')),-1.,1.)
        q0,i0=rings[0]
        faces=[(0,i0+(i+1)%len(q0),i0+i) for i in range(len(q0))]
        for (ql,il),(qr,ir) in zip(rings,rings[1:]):
            faces.extend(zip_rings(ql,qr,il,ir))
        ql,il=rings[-1]
        faces.extend((il+i,il+(i+1)%len(ql),upper_pole) for i in range(len(ql)))
        self.faces=np.asarray(faces,dtype='<i4')
        es=np.vstack((self.faces[:,:2],self.faces[:,1:],self.faces[:,[2,0]]))
        self.edges,inv,counts=np.unique(np.sort(es,axis=1),axis=0,return_inverse=True,return_counts=True)
        nv=len(self.a);balance=np.bincount(inv,weights=np.sign(es[:,1]-es[:,0]))
        graph=coo_matrix((np.ones(len(self.edges)),self.edges.T),shape=(nv,nv)).tocsr()
        caprim=ring_angles(carrier.A,uniform)
        outer_radius=carrier.A+carrier.arcs(0.,CARRIER.order)[0].end
        self.q=with_knots(uniform,np.unique(np.r_[caprim,ring_angles(outer_radius,uniform)]))
        sizes=[len(x[0]) for x in rings]
        self.facts=dict(vertices=nv,faces=len(self.faces),edges=len(self.edges),
            euler=nv-len(self.edges)+len(self.faces),components=int(connected_components(graph,directed=False,return_labels=False)),
            wrong_edge_incidence=int(np.sum(counts!=2)),wrong_edge_orientation=int(np.count_nonzero(balance)),
            angular_nodes=len(self.q),angular_nodes_per_ring=sizes,radial_rings=len(rings),
            front_material_phases=schedule.tolist(),bend_initial_y=list(BEND_Y),
            grip_witness_xy=list(zip(GRIP_MATERIAL_X,GRIP_MATERIAL_Y)),
            face_i32_sha256=digest(self.faces.tobytes()),angle_sha256=digest(self.q.astype('<f8').tobytes()),
            material_address_sha256=digest(self.a.astype('<f8').tobytes()+self.u.astype('<f8').tobytes()))

    def address(self,i):
        i=int(i)
        return dict(vertex=i,chart=str(self.labels[i]),a=float(self.a[i]),u=float(self.u[i]))

class FrontProbe:
    """Two physical channel strips at this phase, independent of the closed mesh."""
    def __init__(self,t,nq):
        self.phase=float(t)
        knots=front_knots(t)
        uniform=TAU*np.arange(int(nq))/int(nq)
        # Material pre-bend knots use Y of the initial immersion at the
        # current front addresses. Both channels have the same original R.
        radii=CARRIER._profile('outgoing',knots,0.)[0][:,0]
        angles=[ring_angles(r,uniform) for r in radii]
        radial=np.concatenate([np.full(len(q),l) for l,q in zip(knots,angles)])
        azimuth=np.concatenate(angles)
        self.labels=np.repeat(['outgoing','returning'],len(radial))
        self.a=np.tile(radial,2)
        self.u=np.tile(azimuth,2)
        self.sign=np.repeat([-1.,1.],len(radial))
        self.facts=dict(sample='current front knots and center on both full-angle channels',
            material_phase=self.phase,carrier_phase=float(physical_phase(t)),front_coordinates=knots.tolist(),
            nodes=len(self.a),angular_nodes_per_front=[len(q) for q in angles],
            material_address_sha256=digest(self.a.astype('<f8').tobytes()+self.u.astype('<f8').tobytes()))
    def address(self,i):
        i=int(i)
        return dict(vertex=i,probe_vertex=i,grid='current_front_probe',
                    chart=str(self.labels[i]),a=float(self.a[i]),
                    u=float(self.u[i]),t=self.phase)


def front_probe(phase,nq):
    return FrontProbe(phase,nq)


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
        field_head=json.dumps([BASELINE,CLOCK,FEATURE,self.family,self.order,self.degree,self.keys],separators=(',',':')).encode()
        return dict(family=self.family,order=self.order,time_degree=self.degree,coefficients=int(self.z.size),
            sha256=digest(field_head+self.z.astype('<f8').tobytes()),keys_sha256=digest(head),
            current_carrier=dict(BASELINE),clock=dict(CLOCK),grip_transition=dict(GRIP_TRANSITION),
            feature_frequencies=list(FREQUENCY_SCALE),
            feature_definition_sha256=digest(json.dumps(FEATURE,sort_keys=True,separators=(',',':')).encode()))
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
        key=np.asarray(world.keys);wave=np.pi*key[:,:3]*np.asarray(FREQUENCY_SCALE)
        features=np.empty((len(self.a),6,len(key)))
        for i in range(0,len(self.a),256):
            sl=slice(i,min(i+256,len(self.a)))
            ref=self.ref[sl]
            x=ref@wave.T
            phase=x[:,0];co=np.cos(phase);si=np.sin(phase)
            val=np.where(key[:,3]==0,co,si);prime=np.where(key[:,3]==0,-si,co)
            rays=[Jet(*ref[:,:,i].T) for i in range(3)]
            mask=grip_mask(rays)
            mv,ma,mu,maa,mau,muu=[np.broadcast_to(q,(len(ref),))[:,None] for q in mask.parts()]
            fx=prime*x[:,1];fy=prime*x[:,2]
            features[sl]=np.stack((mv*val,ma*val+mv*fx,mu*val+mv*fy,
                maa*val+2*ma*fx+mv*(prime*x[:,3]-val*x[:,1]**2),
                mau*val+ma*fy+mu*fx+mv*(prime*x[:,4]-val*x[:,1]*x[:,2]),
                muu*val+2*mu*fy+mv*(prime*x[:,5]-val*x[:,2]**2)),axis=1)
        self.b=features.reshape(-1,len(key))
    def field(self,t,coeff):
        if t==0.:return self.ref
        return base(self.labels,self.a,self.u,t)+(self.b@coeff).reshape(-1,6,3)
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
    """Full six-jets on the common pre-affine material collar coordinates."""
    q=np.asarray(q,float);cs,sn=np.cos(q),np.sin(q)
    x,y=cap_coordinates(carrier.A,q)
    rep={}
    for cap,side in [('lower_cap','outgoing'),('upper_cap','returning')]:
        capjet=world.direct(cap,x,y,t)
        # The channel radial speed and acceleration at l=0 do not depend
        # on phase: its tangent is -OMEGA, and the endpoint angle slope is 0.
        speed=np.cos(carrier.OMEGA)
        v_l=np.stack((speed*cs,speed*sn),axis=-1)
        v_q=np.stack((-carrier.A*sn,carrier.A*cs),axis=-1)
        v_lq=np.stack((-speed*sn,speed*cs),axis=-1)
        v_qq=np.stack((-carrier.A*cs,-carrier.A*sn),axis=-1)
        def first(v):
            return np.einsum('ni,nij->nj',v,capjet[:,1:3])
        def second(a,b,ab):
            return (first(ab)+(a[:,0]*b[:,0])[:,None]*capjet[:,3]
                    +(a[:,0]*b[:,1]+a[:,1]*b[:,0])[:,None]*capjet[:,4]
                    +(a[:,1]*b[:,1])[:,None]*capjet[:,5])
        pushed=np.stack((capjet[:,0],first(v_l),first(v_q),second(v_l,v_l,0.*v_l),
                         second(v_l,v_q,v_lq),second(v_q,v_q,v_qq)),axis=1)
        branch=world.direct(side,np.zeros_like(q),q,t)
        rep[cap+'_'+side]=np.linalg.norm(branch-pushed,axis=-1).max(axis=0).tolist()
    for side,v,scale in [('outgoing',0.,.002),('returning',1.,-.002)]:
        branch=world.direct(side,np.full_like(q,carrier.S),q,t)
        # l = S + scale*(v-v_seam) + O((v-v_seam)^3).
        branch[:,1]*=scale
        branch[:,3]*=scale**2
        branch[:,4]*=scale
        actual=world.direct('turn',np.full_like(q,v),q,t)
        rep[side+'_turn']=np.linalg.norm(actual-branch,axis=-1).max(axis=0).tolist()
    return rep
