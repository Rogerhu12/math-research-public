"""Two clamped Cartesian quintics share the position, tangent and acceleration of a new entire interior latitude."""
import numpy as np
from r938_construct_nonconvex_wide_meridians_at_one_common_physical_length_from_the_two_true_hard_graphs import basis, Port, const
from r938_choose_the_actual_nonround_cap_height_and_cut_from_bounded_turning_fields_on_an_earlier_wide_shoulder import build


def left_traces(source, t, u, length):
    coefficients = [v[0] for v in source.coefficients(np.array([t]))]
    modes = np.arange(len(coefficients[0]))
    phase = np.exp(1j * np.outer(u, modes))
    return np.array([[(phase @ (v * (1j * modes[:, None])**j)).real / length**i
                      for j in range(3)] for i, v in enumerate(coefficients)])


def right_traces(cap, t, u):
    radial = const(np.full_like(u, t))
    angular = const(u)
    radial[1, 0] = angular[0, 1] = 1.
    arr = Port(None, t, cap).raw(radial, angular)
    facts = np.array([1., 1., 2.])
    return arr * (facts / cap[-1]**np.arange(3))[:, None, None, None] * facts[None, :, None, None]


def product(a, b):
    return np.stack((a[0]*b[0], a[0]*b[1]+a[1]*b[0],
                     a[0]*b[2]+2*a[1]*b[1]+a[2]*b[0]))


def wave(q):
    z = np.exp(1j*q[0])
    return np.stack((z, 1j*q[1]*z, (1j*q[2]-q[1]**2)*z))


def azimuth(W, u):
    c = W[0, :, :, 0] + 1j*W[0, :, :, 1]
    if min(abs(c[0])) <= .05:
        raise ValueError('An endpoint circumference meets the axis')
    z = c[1]/c[0]
    return np.stack((u+np.angle(c[0]*np.exp(-1j*u)), z.imag, (c[2]/c[0]-z*z).imag))


def controls(A, C, length):
    p, v, a = A
    q, w, b = C
    return np.stack((p, p+length*v/5, p+2*length*v/5+length**2*a/20,
                     q-2*length*w/5+length**2*b/20, q-length*w/5, q))


class Bridge:
    def __init__(self, source, cap, lo, hi, u):
        self.L = cap[-1]*(hi-lo)
        self.left = left_traces(source, lo, u, cap[-1])
        self.right = right_traces(cap, hi, u)
        self.ua = azimuth(self.left, u)
        self.ub = azimuth(self.right, u)
        self.cos = np.stack((np.cos(2*u), -2*np.sin(2*u), -4*np.cos(2*u)))
        self.sin = np.stack((np.sin(2*u), 2*np.cos(2*u), -4*np.sin(2*u)))
        self.one = np.zeros_like(self.cos)
        self.one[0] = 1.

    def middle(self, p):
        frac, r, rh, z, beta, bh, speed, bend, kh, drift = p
        phi = (1-frac)*self.ua + frac*self.ub + drift*self.sin
        er = wave(phi)
        heading = wave(beta*self.one + bh*self.cos)
        rad = r*self.one + rh*self.cos
        curvature = bend*self.one + kh*self.cos
        def spatial(horizontal, vertical):
            h = product(horizontal, er)
            return np.stack((h.real, h.imag, vertical), axis=-1)
        M = spatial(rad, z*self.one)
        T = spatial(speed*heading.imag, speed*heading.real)
        A = spatial(speed**2*product(curvature,heading.real),
                    -speed**2*product(curvature,heading.imag))
        return np.stack((M,T,A))

    def field(self, p, y):
        frac = p[0];mid = self.middle(p)
        fields=[];coords=[]
        for width,start,A,C in ((frac,0.,self.left,mid),(1-frac,frac,mid,self.right)):
            ell=width*self.L
            B=controls(A,C,ell)
            v=[np.einsum('xh,hjni->jxni',basis(y,5,i),B)/ell**i for i in range(3)]
            F=np.stack((v[0][0],v[1][0],v[0][1],v[2][0],v[1][1],v[0][2]))
            fields.append(F if not fields else F[:,1:])
            coords.append(start+width*(y if not coords else y[1:]))
        return np.concatenate(coords), np.concatenate(fields,axis=1)


def measurements(W):
    X,T,U,tt,tu,uu=W
    E=np.sum(T*T,axis=-1);F=np.sum(T*U,axis=-1);G=np.sum(U*U,axis=-1)
    raw=np.cross(U,T);area=np.linalg.norm(raw,axis=-1)
    N=raw/np.maximum(area,1e-12)[:,:,None]
    b=np.stack([np.sum(N*q,axis=-1) for q in (tt,tu,uu)])
    det=np.maximum(area**2,1e-18)
    half=(G*b[0]-2*F*b[1]+E*b[2])/(2*det)
    delta=np.sqrt(np.maximum(0.,half**2-(b[0]*b[2]-b[1]**2)/det))
    k=np.stack((half+delta,half-delta))
    rxy=np.linalg.norm(X[:,:,:2],axis=-1)
    phixu=(X[:,:,0]*U[:,:,1]-X[:,:,1]*U[:,:,0])/np.maximum(rxy**2,1e-10)
    phixs=(X[:,:,0]*T[:,:,1]-X[:,:,1]*T[:,:,0])/np.maximum(rxy**2,1e-10)
    return E,F,G,k,area/np.maximum(np.sqrt(G),1e-10),T[:,:,2]*phixu-U[:,:,2]*phixs


def spectral(E,F,G,P):
    a,b,c=E,F/P[:,None],G/P[:,None]**2
    center=(a+c)/2
    gap=np.hypot((a-c)/2,b)
    return np.maximum(abs(center+gap-1),abs(center-gap-1))


def loss(bridge, refP, z, y, H):
    t,W=bridge.field(z,y)
    E,F,G,k,trans,jac=measurements(W)
    P=refP(t)
    radius=max(H,np.linalg.norm(W[0],axis=-1).max())/5
    positive=lambda x:np.maximum(0.,x)
    blocks=[.9*(E-1),1.3*F/P[:,None],.9*(G/P[:,None]**2-1),
            2.8*positive(abs(k)*radius-.93),2.6*positive(.98-trans),
            4.*positive(.13-jac),1.4*positive(np.linalg.norm(W[0],axis=-1)-1.47)]
    return np.concatenate([b.ravel() for b in blocks])


def chains(X, radius, nrows=9):
    from scipy.spatial.distance import cdist
    rows=np.unique(np.rint(np.linspace(0,len(X)-1,nrows)).astype(int))
    score=np.zeros(X.shape[1]);previous=[]
    for i,j in zip(rows,rows[1:]):
        d=cdist(X[i],X[j]);q=d/(2*radius)
        cost=np.where(q<1.,2*radius*np.arcsin(np.minimum(q,1.)),np.inf)
        table=score[:,None]+cost;pred=table.argmin(axis=0)
        score=table[pred,np.arange(len(pred))];previous.append(pred)
    if not np.isfinite(score).any():return None
    curr=int(score.argmin());value=float(score[curr]);ids=[curr]
    for pred in previous[::-1]:
        curr=int(pred[curr]);ids.append(curr)
    path=np.column_stack((rows,ids[::-1]))
    return dict(value=value,indices=path.tolist(),points=X[path[:,0],path[:,1]].tolist())
