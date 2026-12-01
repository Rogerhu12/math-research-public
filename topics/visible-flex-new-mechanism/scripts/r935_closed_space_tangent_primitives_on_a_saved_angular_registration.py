"""Recover the paid H39 clock and integrate closed space tangent fields on the unchanged latitude target."""
import numpy as np
from scipy.interpolate import BSpline, CubicSpline
from r935_move_oblique_middle_lines_on_the_retained_rounded_annulus import restore, FreeShell
from r935_actual_clocked_shell_and_shapes_that_change_its_latitude_lengths import Clocked, LengthColumn
from r935_positive_saved_latitude_arclength_and_fixed_metric_circumferences import LatitudeArc, ranges


def retained(doc, ref):
    P = restore(doc['fixed_descriptor']['body'], [])
    qseed = np.asarray(doc['original_controls'])
    F = doc['length_fields']
    e = P.cfg['open_fraction']
    knots = ranges(len(F['radial']), e, 1-e)
    oldcols = [LengthColumn(P, qseed, knots, np.asarray(g), np.asarray(F['centroid_controls']))
               for g in F['radial_gain_controls']]
    raw = FreeShell(P, oldcols, doc['compact_fields'], ref)
    data = doc['selected']
    clock = LatitudeArc.__new__(LatitudeArc)
    coeff = np.asarray(data['angular_coefficients'])
    clock.count, clock.n = coeff.shape
    clock.e, clock.d = e, 2*np.pi/clock.n
    clock.knots = np.asarray(data['radial_knots'])
    clock.poly = BSpline(clock.knots, coeff, 3, axis=0)
    clock.twist_coefficients = np.asarray(data['twist_coefficients'])
    clock.twist = BSpline(clock.knots, clock.twist_coefficients, 3)
    clock.blend, clock.twist_scale, clock.power = (data[k] for k in ('blend','twist_scale','power'))
    clock.floor, clock.raw_speed_range = data['minimum_normalized_density_coefficient'], data['raw_speed_range']
    clock.cache = {}
    q = np.asarray(doc['controls'])
    if len(q) != raw.count:
        raise ValueError('the actual H39 controls and reconstructed position space differ')
    return Clocked(raw, clock), q


def normalize(A):
    h = np.linalg.norm(A, axis=1)
    if h.min() <= 1e-10 or not np.isfinite(h).all():
        raise ValueError('the proposed direction vanishes at an angular node')
    return A/h[:, None]


def balanced(V):
    """Smooth geometric median where the minimizer differs from every measured vector."""
    centre = np.median(V,axis=0)
    for _ in range(45):
        U = V-centre
        lengths = np.linalg.norm(U,axis=1)
        if lengths.min() <= 1e-9:
            raise ValueError('the median met a sampled vector')
        T = U/lengths[:,None]
        mean = T.mean(axis=0)
        if np.linalg.norm(mean) <= 3e-13:
            break
        H = (np.eye(3)/lengths[:,None,None] -
             T[:,:,None]*T[:,None,:]/lengths[:,None,None]).mean(axis=0)
        dx = np.linalg.solve(H+1e-13*np.eye(3),mean)
        for j in range(22):
            trial = centre + dx*(.5**j)
            if np.linalg.norm(V-trial,axis=1).mean() <= lengths.mean():
                centre = trial
                break
        else:
            break
    T = normalize(V-centre)
    return T,float(np.linalg.norm(T.mean(axis=0))),float(np.linalg.norm(V-centre,axis=1).min())


def clamp(x, span):
    t = np.clip(x/span,0.,1.)
    return (t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2/span,
            60*t*(1-t)*(1-2*t)/span**2)


class CircleField:
    def __init__(self, y, c, width):
        self.e = y[0];self.right = y[-1];self.width = width
        self.spline = CubicSpline(y,c,axis=0,bc_type='natural')
        self.k = np.arange(c.shape[1])

    def six(self,y,p):
        y,p=np.broadcast_arrays(y,p);y=y.ravel();p=p.ravel()
        ans=np.zeros((len(y),6,3));ids=np.flatnonzero((y>self.e)&(y<self.right))
        for off in range(0,len(ids),256):
            i=ids[off:off+256];u,ix=np.unique(y[i],return_inverse=True)
            a,ay,ayy=clamp(u-self.e,self.width);b,br,brr=clamp(self.right-u,self.width)
            w=a*b;wy=ay*b-a*br;wyy=ayy*b-2*ay*br+a*brr
            c,cy,cyy=(self.spline(u,j) for j in range(3))
            w,wy,wyy=(v[:,None,None] for v in (w,wy,wyy))
            coeff=(w*c,w*cy+wy*c,w*cyy+2*wy*cy+wyy*c)
            phase=np.exp(1j*p[i,None]*self.k);phase[:,1:]*=2
            for j,(r,t) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                ans[i,j]=np.einsum('nk,nkd->nd',phase*(1j*self.k)**t,coeff[r][ix]).real
        return ans


def build(old,q,ref,cfg,out):
    e=old.cfg['open_fraction'];ys=np.linspace(e,1-e,cfg['primitive_radii']);n=cfg['primitive_angles']
    if n%2==0:raise ValueError('an odd angular mesh is required')
    k=np.arange((n+1)//2);p=2*np.pi*np.arange(n)/n;D=np.sqrt(old.frozen(ys,ref)[:,1,1])
    modes=cfg['primitive_modes'];data=[[] for _ in modes];report=[[] for _ in modes]
    for y,radius in zip(ys,D):
        X=old.field('bridge',np.full(n,y),p,q)
        Z=np.fft.rfft(X[:,0],axis=0)/n
        tang=np.fft.rfft(normalize(X[:,2]),axis=0)
        for i,(freq,sx,sy,sz,wave) in enumerate(modes):
            V=np.fft.irfft(tang*np.exp(-(k/freq)**4)[:,None],n=n,axis=0)*[sx,sy,sz]
            V[:,2]+=wave*np.sin(2*p+.31)
            try:T,debt,margin=balanced(V)
            except (ValueError,np.linalg.LinAlgError):
                # Store and expose this failed row. The actual retained field is zero there.
                data[i].append(np.zeros_like(Z));report[i].append([float(y),None,None]);continue
            dest=Z.copy();raw=np.fft.rfft(T,axis=0)/n
            dest[1:]=radius*raw[1:]/(1j*k[1:,None])
            data[i].append(dest-Z);report[i].append([float(y),debt,margin])
    arrays=np.asarray(data)
    return [CircleField(ys,c,cfg['primitive_width']) for c in arrays],report,dict(y=ys,coefficients=arrays,width=cfg['primitive_width'])
