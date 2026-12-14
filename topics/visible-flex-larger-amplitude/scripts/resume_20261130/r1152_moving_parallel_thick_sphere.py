"""A macroscopic sphere with a .95 true exterior parallel of a moving wavy core.

evaluate(chart,a,u,t) returns Cartesian position and its five true material
derivatives. The same material core normal is used to mark every parallel.
The zero-state target retains this complete position and all three Gram rows.
"""
import numpy as np
import r1148_curvature_reserve_capped_mount as elementary

SIDE = 3.13
HALF = 3.06
LIP = .010
PADDING = .20
OFFSET = .95
WAVE_HEIGHT = .016
WAVE_LENGTH = 2.04
TURN_START = -3.06
TURN_LENGTH = 4.50
RAMP = .50
CLOCK_WIDTH = TURN_LENGTH - RAMP
COMPENSATION = 1.20
MAX_SINE = .55
JET = ('p', 'a', 'u', 'aa', 'au', 'uu')

# Coefficients of the ascending w, w' and their two exact primitives on x in [0,1].
# w' as a z derivative is smootherstep(x)/CLOCK_WIDTH.
_STEP = np.array([0., 0., 0., 10., -15., 6.])
_RISING = RAMP / CLOCK_WIDTH * np.polynomial.polynomial.polyint(_STEP)
_PRIM_ONE = RAMP * np.polynomial.polynomial.polyint(_RISING)
_PRIM_TWO = RAMP * np.polynomial.polynomial.polyint(
    np.polynomial.polynomial.polymul(_RISING, _RISING))
_EDGE = RAMP / (2. * CLOCK_WIDTH)
_J_ONE = np.polynomial.polynomial.polyval(1., _PRIM_ONE)
_J_TWO = np.polynomial.polynomial.polyval(1., _PRIM_TWO)
_TOTAL_TWO = (2. * _J_TWO + RAMP - 2. * _J_ONE +
              CLOCK_WIDTH * ((1. - _EDGE)**3 - _EDGE**3) / 3.)


def clock(z):
    g = elementary
    stop = TURN_START + TURN_LENGTH
    left = g.clamp01((z - TURN_START) / RAMP)
    right = g.clamp01((stop - z) / RAMP)
    low = z.v < TURN_START + RAMP
    high = z.v > stop - RAMP
    middle = (z - TURN_START - RAMP / 2.) / CLOCK_WIDTH
    w = g.select(low, g.poly(left, _RISING),
                 g.select(high, 1. - g.poly(right, _RISING), middle))
    dw = g.select(low, g.poly(left, _STEP),
                  g.select(high, g.poly(right, _STEP), 1.)) / CLOCK_WIDTH
    i1 = g.select(low, g.poly(left, _PRIM_ONE),
                  g.select(high, TURN_LENGTH / 2. - RAMP * right + g.poly(right, _PRIM_ONE),
                           _J_ONE + CLOCK_WIDTH * (middle * middle - _EDGE**2) / 2.))
    i2 = g.select(low, g.poly(left, _PRIM_TWO),
                  g.select(high, _TOTAL_TWO - RAMP * right +
                           2. * g.poly(right, _PRIM_ONE) - g.poly(right, _PRIM_TWO),
                           _J_TWO + CLOCK_WIDTH * (middle * middle * middle - _EDGE**3) / 3.))
    i1 = g.select(z.v >= stop, TURN_LENGTH / 2. + z - stop, i1)
    i2 = g.select(z.v >= stop, _TOTAL_TWO + z - stop, i2)
    return w, dw, i1, i2


def moving_axis(z, t):
    g = elementary
    w, dw, i1, i2 = clock(z)
    sine_last = MAX_SINE * t * t
    deficit = sine_last**2 / (1. + np.sqrt(1. - sine_last**2))
    ell = np.sqrt(1. - deficit**2 / 4.)
    w2 = w * w
    length = g.root(1. - deficit**2 * w2 * (1. - w2))
    uy = sine_last * w / length
    uz = (1. - deficit * w2) / length
    raw_turn = sine_last * (1. + deficit * w2) * dw
    angular_speed = raw_turn / (length * length)
    speed = length * (1. - COMPENSATION * raw_turn / ell**3)
    gy = sine_last * i1 - COMPENSATION * sine_last**2 / ell**3 * (
        w2 / 2. + deficit * w2 * w2 / 4.)
    gz = z - deficit * i2 - COMPENSATION * sine_last / ell**3 * (
        w - deficit**2 * w * w2 * w2 / 5.)
    return gy, gz, uy, uz, speed, angular_speed


def wave(z):
    g = elementary
    arg = (np.pi / WAVE_LENGTH) * (z + HALF)
    sn, cs = g.sine(arg), g.cosine(arg)
    sn2 = sn * sn
    sn4 = sn2 * sn2
    active = np.abs(z.v) < HALF
    return (g.select(active, WAVE_HEIGHT * sn4 * sn2, 0.),
            g.select(active, (6. * WAVE_HEIGHT * np.pi / WAVE_LENGTH) * sn4 * sn * cs, 0.))


def section(angle, padding=PADDING + OFFSET):
    return elementary.section(angle, padding)


def raw(chart, a, u, t):
    g = elementary
    if chart == 'wall':
        e, p = wave(u)
        x, y, nx, ny = g.horizontal(a, PADDING + e)
        gy, gz, uy, uz, m, k = moving_axis(u, t)
        metric_speed = m - k * y
        norm = g.root(metric_speed * metric_speed + p * p)
        horizontal_normal = metric_speed / norm
        axial_normal = -p / norm
        return [x + OFFSET * horizontal_normal * nx,
                gy + y * uz + OFFSET * (horizontal_normal * ny * uz + axial_normal * uy),
                gz - y * uy + OFFSET * (-horizontal_normal * ny * uy + axial_normal * uz)]
    face, separator, piece = chart.partition('_')
    if not separator or face not in ('upper', 'lower'):
        raise ValueError('unknown material chart: ' + str(chart))
    sign = 1 if face == 'upper' else -1
    if piece == 'lip':
        q = u / LIP
        slope = g.step(q)
        inward = LIP * g.int_step(q)
        norm = g.root(slope * slope + (1. - slope) * (1. - slope))
        x, y, _, _ = g.horizontal(a, PADDING - inward + OFFSET * (1. - slope) / norm)
        z = sign * (SIDE + u - inward + OFFSET * slope / norm)
    else:
        if piece == 'face':
            x, y = a, u
        elif piece == 'polar':
            ex, ey, _, _ = g.horizontal(a, PADDING - LIP / 2.)
            x, y = u * ex, u * ey
        else:
            raise ValueError('unknown material chart: ' + str(chart))
        z = g.as_jet(sign * (SIDE + LIP / 2. + OFFSET))
    gy, gz, uy, uz, _, _ = moving_axis(z, t)
    return [x, gy + y * uz, gz - y * uy]


def grip_mask(original):
    g = elementary
    x, y, z = original
    face_height = -(SIDE + LIP / 2. + OFFSET)
    return 1. - (g.band(x, -1., 1., .035) * g.band(y, -.03, .03, .015) *
                 g.band(z, face_height - .003, face_height + .003, .025))


def evaluate(chart, a, u, t):
    if not 0. <= t <= 1.:
        raise ValueError('phase outside [0,1]')
    av, uv = np.broadcast_arrays(np.asarray(a, dtype=float), np.asarray(u, dtype=float))
    aa = elementary.Jet(av, a=1.)
    uu = elementary.Jet(uv, u=1.)
    xyz = raw(chart, aa, uu, float(t))
    return {name: np.stack([np.broadcast_to(value.parts()[i], av.shape)
                            for value in xyz], axis=-1)
            for i, name in enumerate(JET)}


def target(chart, a, u):
    data = evaluate(chart, a, u, 0.)
    a1, u1 = data['a'], data['u']
    gram = np.stack([(a1 * a1).sum(axis=-1), (a1 * u1).sum(axis=-1),
                     (u1 * u1).sum(axis=-1)], axis=-1)
    return data, gram


# Shared formulas receive the calling model and its original dependencies.
def shared_material_angles(TAU, np, n):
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


def shared_material_mesh_init(angles, connected_components, coo_matrix, digest, np, shape, support_lip_mark, self, nr, nq):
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


def shared_material_wave_keys(fam, order):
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


def shared_material_world_init(np, wave_keys, self, family, order, degree, coefficients):
    self.family,self.order,self.degree=family,int(order),int(degree)
    self.keys=wave_keys(family,self.order);self.shape=(self.degree+1,len(self.keys),3)
    self.z=np.zeros(self.shape) if coefficients is None else np.asarray(coefficients,float).reshape(self.shape)


def shared_material_world_lift(self, old):
    nd=min(self.degree,old.degree)+1;lookup={tuple(k):i for i,k in enumerate(self.keys)}
    for j,k in enumerate(old.keys):
        if k in lookup:self.z[:nd,lookup[k],:]=old.z[:nd,j,:]


def shared_material_table_init(Jet, base, np, shape, self, world, labels, a, u):
    self.labels,self.a,self.u=np.asarray(labels),np.asarray(a),np.asarray(u)
    self.ref=base(self.labels,self.a,self.u,0.)
    key=np.asarray(world.keys);wave=np.pi*key[:,:3]*np.array([.5,1.,.25])
    x=self.ref@wave.T
    phase=x[:,0];co=np.cos(phase);si=np.sin(phase)
    val=np.where(key[:,3]==0,co,si);prime=np.where(key[:,3]==0,-si,co)
    rays=[Jet(*self.ref[:,:,i].T) for i in range(3)]
    mask=shape.grip_mask(rays)
    mv,ma,mu,maa,mau,muu=[np.broadcast_to(q,(len(self.a),))[:,None] for q in mask.parts()]
    fx=prime*x[:,1];fy=prime*x[:,2]
    feature=np.stack((mv*val,ma*val+mv*fx,mu*val+mv*fy,
        maa*val+2*ma*fx+mv*(prime*x[:,3]-val*x[:,1]**2),
        mau*val+ma*fy+mu*fx+mv*(prime*x[:,4]-val*x[:,1]*x[:,2]),
        muu*val+2*mu*fy+mv*(prime*x[:,5]-val*x[:,2]**2)),axis=1)
    self.b=feature.reshape(-1,len(key))


def shared_material_tiled_init(Table, base, np, self, w, mesh):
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


def shared_material_joins(JET, np, shape, world, q, t):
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


def shared_material_base(JET, carrier, np, labels, a, u, t):
    out=np.empty((len(a),6,3))
    for chart in np.unique(labels):
        ix=np.flatnonzero(labels==chart)
        val=carrier.evaluate(str(chart),a[ix],u[ix],float(t))
        out[ix]=np.stack([val[k] for k in JET],axis=1)
    return out
