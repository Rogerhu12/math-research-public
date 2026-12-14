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


# Shared formulas retain their caller-supplied dependencies.
def shared_metric(common, np, prev, mesh, j, ref):
    old=common.metric_data(ref);n,forms=prev.material_forms(j,old,old,mesh)
    g=common.metric_data(j);inv=np.linalg.inv(np.linalg.cholesky(np.stack((
        np.stack((old[0],old[1]),axis=-1),np.stack((old[1],old[2]),axis=-1)),axis=-2)))
    def tensor(a,b,c):
        return np.stack((np.stack((a,b),axis=-1),np.stack((b,c),axis=-1)),axis=-2)
    diff=inv@tensor(g[0]-old[0],g[1]-old[1],g[2]-old[2])@inv.transpose(0,2,1)
    rows={}
    for i,k in ((0,0),(0,1),(1,1)):
        vals=diff[:,i,k];arg=int(np.argmax(np.abs(vals)))
        rows[str(i)+str(k)]=dict(value=float(vals[arg]),address=mesh.address(arg))
    forms['all_three_fixed_rows']=rows
    oldn=old[4]*mesh.sign[:,None]/old[3][:,None]
    def second(j,n):
        return tuple(np.einsum('ni,ni->n',j[:,k],n) for k in (3,4,5))
    bs=second(j,n);br=second(ref,oldn)
    kc=(bs[0]*bs[2]-bs[1]**2)/g[3]**2
    kr=(br[0]*br[2]-br[1]**2)/old[3]**2
    ids=np.flatnonzero(abs(kr)>1e-6)
    forms['intrinsic_sign_samples']=dict(nonzero_reference=len(ids),opposite_or_zero=int(np.sum(kr[ids]*kc[ids]<=0)))
    mark=int(np.argmin(np.where(mesh.labels=='wall',(mesh.a-np.pi/2)**2+(mesh.u+1.02)**2,np.inf)))
    forms['registered_large_radial_station']=dict(address=mesh.address(mark),matrix=diff[mark].tolist())
    return n,forms


def shared_extremes(np, rows):
    out={}
    for k in sorted({k for r in rows for k in r if k!='phase'}):
        pairs=[(r[k],r['phase']) for r in rows if isinstance(r.get(k),(int,float,np.number)) and np.isfinite(r[k])]
        if pairs:
            lo,hi=min(pairs),max(pairs)
            out[k]=dict(minimum=float(lo[0]),minimum_phase=float(lo[1]),maximum=float(hi[0]),maximum_phase=float(hi[1]))
    return out


def shared_marks(np, support_lip_mark, w, t):
    x=np.array([-.995,.995])
    y=np.array([-.025,.025])
    grip=w.direct('lower_face',x,y,t)[:,0]
    original=np.column_stack((x,y,np.full(2,-4.085)))
    cur=w.direct('upper_lip',[np.pi/2],[support_lip_mark()],t)[0,0]
    return dict(grip_pair_diameter=float(np.linalg.norm(grip[1]-grip[0])),
        grip_pair_material_motion=float(np.linalg.norm(grip-original,axis=1).max()),
        terminal_upper_support_y=float(cur[1]),proved_initial_support_y=1.187,
        marked_terminal_support_gap=float(cur[1]-1.187))


def shared_init(ConvexHull, Mesh, Tiled, cKDTree, common, geom, metric, np, self, w, nr, nq):
    self.mesh=Mesh(nr,nq);self.table=Tiled(w,self.mesh);self.w=w
    self.p0=self.table.ref[:,0];self.tree0=cKDTree(self.p0)
    self.d0=geom.diameter(self.p0);n0,_=metric(self.mesh,self.table.ref,self.table.ref)
    self.edge0=common.triangle_geometry(self.p0,n0,self.mesh)['largest_edge']
    self.h0=(float(ConvexHull(self.p0).volume),float(np.linalg.norm(self.p0-self.p0.mean(0),axis=1).max()))


def shared_forms(metric, self, t):
    j=self.table.field(t);n,f=metric(self.mesh,j,self.table.ref)
    row=dict(phase=float(t),fixed_gram=f['original_initial_relative_gram']['value'],
        principal_absmax=f['principal_absmax']['value'],area_min=f['area_ratio_minimum']['value'],
        invalid_normals=f['invalid_normals'])
    return j,n,f,row


def shared_body(cKDTree, common, geom, joins, marks, prev, self, t, j, n, contacts, join_jets):
    m=self.mesh;p=j[:,0];tree=cKDTree(p);d=geom.diameter(p)
    poly=common.triangle_geometry(p,n,m)
    norm=geom.ordered_chords(p,n,m.edges)
    hb=common.held_distance(p,self.p0,self.tree0,poly['largest_edge'],self.edge0)
    supports=(p.max(0)-self.p0.max(0)).tolist()+(p.min(0)-self.p0.min(0)).tolist()
    q=prev.quotient(p,self.p0,d['value'],self.d0['value'],self.h0)
    mark=marks(self.w,t)
    held=max(hb['finite_mesh_lower'],max(abs(v) for v in supports))
    row=dict(
        required_radius_from_sampled_D=.1*self.d0['value'],required_radius_from_continuum_D_upper=.865,
        marked_support_gap=mark['marked_terminal_support_gap'],ordered_inverse=norm['maximum'],coincident=norm['distinct_material_coincident_pairs'],
        diameter=d['value'],held_lower=held,held_upper=hb['finite_mesh_upper'],held_ratio=held/self.d0['value'],
        grip_ratio=mark['grip_pair_diameter']/self.d0['value'],grip_motion=mark['grip_pair_material_motion'],
        quotient_lower=q['finite_PL_lower'],quotient_upper=q['actual_corresponding_triangles_upper'],
        volume=poly['signed_volume'],face_orientation_errors=poly['faces_with_nonpositive_normal_alignment'])
    fact=dict(polyhedron=poly,diameter=d,ordered=norm,held=hb,supports=supports,quotient=q,marks=mark)
    if norm['ordered_vertices'] is not None:
        fact['ordered_witness']=[m.address(v) for v in norm['ordered_vertices']]
    if contacts:
        probe=geom.triangle_contacts(p,m.faces);fact['contacts']=probe
        row['possible_contacts']=sum(probe['possible_contacts_by_shared_vertex_count'])
        fact['normal_balls']=prev.balls(p,n,tree,.10*self.d0['value'],m)
        fact['normal_balls_continuum_D_upper']=prev.balls(p,n,tree,.865,m)
        row['largest_ball_shortfall']=max(a['shortfall'] for a in fact['normal_balls'].values() if isinstance(a,dict))
        row['largest_ball_shortfall_at_0865']=max(a['shortfall'] for a in fact['normal_balls_continuum_D_upper'].values() if isinstance(a,dict))
    if join_jets:
        fact['join_jets']=joins(self.w,m.q,t)
        row['largest_seam_jet_gap']=max(max(v) for v in fact['join_jets'].values())
    return fact,row


def shared_measure(Mesh, Replay, Tiled, extremes, metric, w, cfg, phases, progress):
    result={}
    for mode,factor in [('native',1),('doubled',2)]:
        nr=factor*cfg['validation_radial'];nq=factor*cfg['validation_angular']
        mesh=Mesh(nr,nq);tab=Tiled(w,mesh)
        physical=Replay(w,factor*cfg['world_radial'],factor*cfg['world_angular'])
        rows=[];records=[]
        for t in phases:
            j=tab.field(float(t));_,f=metric(mesh,j,tab.ref)
            jw,n,_,_=physical.forms(float(t))
            fact,val=physical.body(float(t),jw,n,False,False)
            row=dict(phase=float(t),fixed_gram=f['original_initial_relative_gram']['value'],
                principal_absmax=f['principal_absmax']['value'],area_min=f['area_ratio_minimum']['value'],**val)
            rows.append(row);records.append(dict(phase=float(t),whole=f['original_initial_relative_gram'],
                principal=f['principal_absmax'],pieces=f['pieces'],rows=f['all_three_fixed_rows'],
                station=f['registered_large_radial_station'],ordered=fact.get('ordered_witness'),
                sign=f['intrinsic_sign_samples']))
            if progress:progress(mode,row)
        result[mode]=dict(completed=len(rows),topology=mesh.facts,physical_topology=physical.mesh.facts,
            initial_mesh_D=physical.d0['value'],extrema=extremes(rows),phases=rows,actual_extreme_addresses=records)
    return result


def shared_terminal(Path, Replay, common, extremes, np, prev, w, folder, settings, progress):
    folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
    ph=np.unique(np.r_[np.linspace(0,1,settings['regular_phase_count']),settings['additional_phase_fractions']])
    save=np.asarray(settings['mesh_phase_fractions'])
    modes=[('native',Replay(w,settings['radial']//2,settings['angular']//2)),
           ('doubled',Replay(w,settings['radial'],settings['angular']))]
    idx=dict(terminal_word=w.identity(),requested_phases=len(ph),requested_meshes=len(save),
             topologies={a:b.mesh.facts for a,b in modes},initial_mesh_D=modes[-1][1].d0['value'],
             phases=[],meshes=[],detail_files=[],errors=[])
    histories={k:[] for k,_ in modes}
    for i,t in enumerate(ph):
        detail=dict(phase=float(t));errs=[]
        for name,rp in modes:
            try:
                j,n,f,row=rp.forms(float(t))
                if name=='doubled' and np.min(abs(save-t))<1e-13:
                    rec=common.write_mesh(folder/('phase-%03d.ply.gz'%i),j[:,0],rp.mesh.faces,w.identity()['sha256'],float(t))
                    idx['meshes'].append(dict(phase=float(t),**rec))
                geo,joined=rp.body(float(t),j,n,True,True);row.update(joined)
                detail[name]=dict(forms=f,geometry=geo,whole=row);histories[name].append(row)
            except Exception as error:
                errs.append(dict(mode=name,type=type(error).__name__,message=str(error)))
        detail['errors']=errs
        problems=[];clean=prev.json_ready(detail,problems)
        if problems:errs.append(dict(where='nonfinite',fields=problems))
        if errs:idx['errors'].append(dict(phase=float(t),errors=errs))
        rec=common.put_json(folder/('phase-%03d-geometry.json'%i),clean)
        idx['detail_files'].append(dict(phase=float(t),**rec))
        if 'native' in detail and 'doubled' in detail:idx['phases'].append(float(t))
        progress(dict(terminal_phase=float(t),completed_phases=len(idx['phases']),completed_meshes=len(idx['meshes']),
            native=detail.get('native',{}).get('whole'),doubled=detail.get('doubled',{}).get('whole'),errors=errs))
    idx['completed_phases']=len(idx['phases']);idx['extrema']={n:extremes(rows) for n,rows in histories.items()}
    idx['index_file']=common.put_json(folder/'closed-geometry-index.json',idx)
    return idx
