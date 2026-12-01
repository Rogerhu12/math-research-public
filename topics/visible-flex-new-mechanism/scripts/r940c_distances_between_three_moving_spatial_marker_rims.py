"""Three distinguished upper marker rims on the actual R940C Cartesian position at both times."""
import numpy as np
from r940c_whole_material_green_radius_family_on_the_actual_spatial_return import chart
from r940b_three_physical_fibre_translations_of_true_material_constellations import clock

CIRCLES = np.array([[0., 0.], [.012, 0.], [0., .012]])
RADIUS = .002
PAIRS = ((0,0), (1,1), (2,2), (0,1), (0,2), (1,2))


def product_bounds(*factors):
    value, first, second = 1., 0., 0.
    for a,b,c in factors:
        value, first, second = value*a, first*a+value*b, second*a+2*first*b+value*c
    return value, first, second


def basis_bounds(model):
    """Value, first and second ambient derivatives with respect to the unit sphere point."""
    e = np.linalg.norm(model.e)
    z, dz = .5*(1.+e), .5*e
    ax = max(np.linalg.norm(model.v), np.linalg.norm(model.w))
    na, nb = np.linalg.norm(model.a), np.linalg.norm(model.b)
    guard = ((1+na)*(1+nb), na*(1+nb)+nb*(1+na), 2*na*nb) if model.protect else (1.,0.,0.)
    # The four Bernstein cubics are powers of two affine factors. These bounds also
    # allow the small departure of stored Cartesian directions from exact unit length.
    radials = [(b*z**3,3*b*z*z*dz,6*b*z*dz*dz) for b in (1,3,3,1)]
    angles = [(1.,0.,0.), (ax,ax,0.), (ax,ax,0.),
              (2*ax*ax,4*ax*ax,4*ax*ax), (2*ax*ax,4*ax*ax,4*ax*ax)]
    return np.array([product_bounds(guard,r,a) for r in radials for a in angles])


class RimPhase:
    """The material parameters on each rim are chosen before the stored angular relabelling."""
    def __init__(self, mer, pose, ambient, model, beta, n):
        if n<8: raise ValueError('a positive angular partition of each rim is required')
        self.n = int(n)
        if self.n!=n: raise ValueError('angular count must be integral')
        self.beta, self.model = float(beta), model
        phase = 2*np.pi*np.arange(n)/n
        xy = (CIRCLES[:,None,:]+RADIUS*np.column_stack((np.cos(phase),np.sin(phase)))).reshape(-1,2)
        radius = np.linalg.norm(xy,axis=1)
        coords = np.column_stack((radius,np.arctan2(xy[:,1],xy[:,0])))
        reference = np.column_stack((xy,np.full(len(xy),1.24)))
        rot, shift = pose(beta)
        self.rot = np.asarray(rot,float)
        self.mag = np.linalg.norm(self.rot,ord=2)
        self.inv_rotation = np.linalg.norm(np.linalg.inv(self.rot),ord=2)
        X = reference@self.rot.T + shift
        self.ambient_j = np.broadcast_to(np.eye(3),(len(xy),3,3)).copy()
        self.aj1, self.aj2, self.aji = 1., 0., 1.
        if ambient is not None and ambient.periodic(beta)!=0.:
            t = ambient.periodic(beta)
            off,first,_,_ = ambient.profiles((X-ambient.x1[0])@ambient.e,t)
            X = X+off
            self.ambient_j += first[:,:,None]*ambient.e
            # Exact unit-axis formulas for the analytic AxialBend. The sampled
            # matrices and all bounds output by this module are numerical readings.
            lam = ambient.limit*clock(t)**(2 if ambient.slow_start else 1)
            a = lam*lam
            if a>=1.: raise ValueError('singular ambient profile bound')
            k = (1-a)/(1+a)
            self.aj1 = 3.
            self.aji = 1.+2./k
            hp = 30./(16.*ambient.width)
            self.aj2 = (4*a*hp+2*lam*hp+4*np.pi*lam/ambient.I1)*(1.+a*ambient.I2)/ambient.L
        self.base = X.reshape(3,n,3)
        self.map_j = self.ambient_j@self.rot
        alpha = np.pi/(mer.total+1.13)
        self.s1, self.s2 = alpha, alpha**2*np.hypot(1.+alpha*.014/3.,1.)
        sphere = chart(mer,np.full(len(xy),'upper-disk'),coords)
        if model is None:
            self.col = np.zeros((3,n,60))
            self.dc = np.zeros((3*n,2,60))
            self.weight1 = np.zeros(60)
            self.weight2 = np.zeros(60)
            return
        fields = model.columns(model.fields(sphere),beta)
        self.col = fields[:,0].reshape(3,n,60)
        er = xy/radius[:,None]
        ep = np.column_stack((-er[:,1],er[:,0]))
        self.dc = er[:,:,None]*fields[:,1,None,:]+ep[:,:,None]*fields[:,2,None,:]/radius[:,None,None]
        h = .5*(1.-np.cos(beta))
        clocks = np.abs([1. if model.initial_free else h*h,h,np.sin(beta)])
        f = basis_bounds(model)
        self.weight1 = model.D*np.outer(clocks,self.s1*f[:,1]).ravel()
        self.weight2 = model.D*np.outer(clocks,self.s1**2*f[:,2]+self.s2*f[:,1]).ravel()

    def read(self, q):
        c = np.zeros((60,3)) if q is None else np.asarray(q).reshape(60,3)
        x = self.base+self.col@c
        norms = np.linalg.norm(c,axis=1)
        j1, j2 = self.weight1@norms, self.weight2@norms
        # right-hand sides [physical coordinate, original horizontal derivative]
        wal = (self.dc@c).swapaxes(1,2)
        local = np.linalg.solve(self.map_j,wal)[:,:2,:]+np.eye(2)
        least = np.linalg.svd(local,compute_uv=False)[:,-1].reshape(3,self.n)
        # local = I + P_2 R^{-1} A^{-1} W', A = D Phi. Its variation is
        # bounded by differentiating the inverse; the smooth rim branch is flat.
        variation = RADIUS*self.inv_rotation*(self.aji**2*self.aj2*self.mag*j1+self.aji*j2)
        rim_min = np.min(least,axis=1) - np.pi/self.n*variation
        # Every curve point lies within sag of the straight segment between its two
        # adjacent samples. A farthest distance between two such segments is at vertices.
        second = RADIUS*(self.aj1*self.mag+j1)+RADIUS**2*(self.aj2*self.mag**2+j2)
        sag = .5*(np.pi/self.n)**2*second
        return x, rim_min, float(sag)

    def sag_support(self, q):
        c = np.asarray(q,float).reshape(60,3)
        norms = np.linalg.norm(c,axis=1)
        unit = np.divide(c,norms[:,None],out=np.zeros_like(c),where=norms[:,None]>0.)
        w = .5*(np.pi/self.n)**2*(RADIUS*self.weight1+RADIUS**2*self.weight2)
        return w[:,None]*unit


def farthest(x,y):
    # Keep only one block of the Cartesian pair matrix at a time.
    best = (-1.,0,0)
    for start in range(0,len(x),64):
        diff=x[start:start+64,None,:]-y[None,:,:]
        squared=np.einsum('ijk,ijk->ij',diff,diff)
        k = np.unravel_index(np.argmax(squared),squared.shape)
        item = (float(squared[k]),int(start+k[0]),int(k[1]))
        if item[0]>best[0]: best=item
    return np.sqrt(best[0]),best[1],best[2]


def compare(left,right,q):
    X,mx,sx = left.read(q)
    Y,my,sy = right.read(q)
    results=[]
    for j,k in PAIRS:
        ax,ix,jx = farthest(X[j],X[k])
        ay,iy,jy = farthest(Y[j],Y[k])
        if ay-ax-2*sx >= ax-ay-2*sy:
            donor,other = right,left
            H,L = Y,X
            ih,jh,il,jl = iy,jy,ix,jx
            high,low,sag = ay,ax,sx
        else:
            donor,other = left,right
            H,L = X,Y
            ih,jh,il,jl = ix,jx,iy,jy
            high,low,sag = ax,ay,sy
        if min(high,low)<=0.: continue
        du,dl = (H[j,ih]-H[k,jh])/high,(L[j,il]-L[k,jl])/low
        cover_gradient = np.zeros((60,3)) if q is None else other.sag_support(q)
        gradient = ((donor.col[j,ih]-donor.col[k,jh])[:,None]*du
                    -(other.col[j,il]-other.col[k,jl])[:,None]*dl-2*cover_gradient)
        results.append(dict(rims=[j+1,k+1],larger_beta=donor.beta,other_beta=other.beta,
            high_indices=[ih,jh],other_indices=[il,jl],lower=high,upper=low+2*sag,
            raw_gap=float(high-low-2*sag),gradient=gradient,source=donor,target=other))
    return dict(results=results,least_horizontal_projection=[mx.tolist(),my.tolist()],
                maximum_sag=[sx,sy],n=[left.n,right.n],
                positive_regularity_coefficients_in_floating_model=bool(min(mx.min(),my.min())>0.),
                directed_roundoff_verified=False,global_embedding_verified=False)


def summary(data):
    return {**{k:v for k,v in data.items() if k!='results'},
        'pairs':[{k:v for k,v in row.items() if k not in ('source','target','gradient')} for row in data['results']]}
