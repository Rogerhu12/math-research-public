"""Normal component of the true frozen-material linearized metric, in native coordinates."""
import numpy as np
from scipy.interpolate import BSpline, make_interp_spline

def dot(x, y):
    return np.einsum('...i,...i->...', x, y)

def congruence(tensor, frame):
    return np.swapaxes(frame, -2, -1) @ tensor @ frame

def symmetric_components(a, b, c):
    return np.stack((a, b, b, c), axis=-1).reshape(a.shape + (2, 2))

def trace_coordinates(tensor):
    a = tensor[..., 0, 0]
    b = tensor[..., 1, 1]
    return (a+b)/2, np.stack(((a-b)/2, tensor[..., 0, 1]), axis=-1)

def normal_schur(residual, second, limit=np.inf):
    """Minimize ||residual-2*q*second||_op for each real symmetric 2x2 matrix pair."""
    a, p = trace_coordinates(residual)
    b, v = trace_coordinates(2*second)
    V = np.linalg.norm(v, axis=-1)
    x = np.zeros_like(V)
    np.divide(a, b, out=x, where=b!=0)
    anisotropic = V > abs(b)
    q0 = np.zeros_like(V)
    np.divide(dot(p, v), V*V, out=q0, where=anisotropic)
    cross = p[...,0]*v[...,1] - p[...,1]*v[...,0]
    shift = np.zeros_like(V)
    # For V>|b| the two smooth half-lines have these possible stationary points.
    den = V*V*np.sqrt(np.maximum(0., (V-abs(b))*(V+abs(b))))
    np.divide(b*abs(cross), den, out=shift, where=anisotropic)
    q = np.stack((np.zeros_like(x), x, np.where(anisotropic, q0+shift, x),
                  np.where(anisotropic, q0-shift, x)))
    q = np.clip(q, -limit, limit)
    val = abs(a[None,...]-q*b) + np.linalg.norm(p[None,...]-q[...,None]*v, axis=-1)
    i = val.argmin(axis=0)[None,...]
    return np.take_along_axis(q,i,axis=0)[0], np.take_along_axis(val,i,axis=0)[0]

def current(x, white):
    """Six Cartesian jets in order X, Xt, Xu, Xtt, Xtu, Xuu; white=M^{-1}."""
    _,t,u,tt,tu,uu=x
    N=np.cross(t,u)
    area=np.linalg.norm(N,axis=-1)
    if not np.all(np.isfinite(area)) or np.any(area<=0):
        raise ArithmeticError('singular physical chart')
    N=N/area[...,None]
    tangents=np.stack((t,u),axis=-1)
    first=np.swapaxes(tangents,-2,-1)@tangents
    second=symmetric_components(dot(N,tt),dot(N,tu),dot(N,uu))
    residual=congruence(first,white)-np.eye(2)
    second_w=congruence(second,white)
    q,rest=normal_schur(residual,second_w)
    Q=np.linalg.eigvalsh(residual)
    return dict(N=N,I=first,II=second,E=residual,II_w=second_w,q=q,remaining=rest,
                error=np.max(abs(Q),axis=-1))

class Carrier:
    """C2 spline with exact mirror parity; frozen binary coefficients define the carrier."""
    def __init__(self, knots, coefficients):
        self.basis=BSpline(knots,coefficients,3,axis=0,extrapolate=False)
        self.modes=coefficients.shape[-1]
    @classmethod
    def sample(cls, physical, nodes, modes=13):
        nodes=np.asarray(nodes,float)
        if (nodes.ndim!=1 or len(nodes)<4 or np.min(np.diff(nodes))<=0 or
                nodes[0]!=0. or nodes[-1]!=1.):
            raise ValueError('full ordered latitude samples expected')
        u=(np.arange(4*modes)+.5)*np.pi/(8*modes)
        k=2*np.arange(modes)
        T=[np.cos(u[:,None]*k),np.sin(u[:,None]*(k+1)),np.cos(u[:,None]*(k+1))]
        # Fixed linear maps to Xx/Xy/Xz Fourier coefficients. Nodes are mirror half-cells.
        project=[np.linalg.pinv(v,rcond=1e-13) for v in T]
        pieces=[]
        for i in range(0,len(nodes),4):
            X,W=physical(nodes[i:i+4],u)
            t,s=X[1:3];cross=np.cross(t,s)
            N=cross/np.linalg.norm(cross,axis=-1)[...,None]
            pieces.append(np.stack([N[...,ax]@project[ax].T for ax in range(3)],axis=1))
        spl=make_interp_spline(nodes,np.concatenate(pieces,axis=0),k=3,axis=0)
        return cls(spl.t.copy(),spl.c.copy())
    def on_tensor_grid(self,t,u,ds=0,du=0):
        radial=self.basis(t,ds)
        out=[]
        for j in range(3):
            k=2*np.arange(self.modes)+(j!=0)
            phase=u[:,None]*k+du*np.pi/2
            G=(np.sin(phase) if j==1 else np.cos(phase))*k**du
            out.append(radial[:,j]@G.T)
        return np.stack(out,axis=-1)

def variation_fields(x,white,Y):
    """Coefficients of delta I, delta II for psi, psi_t, psi_u, psi_tt, psi_tu, psi_uu.

    Derivatives are exact for X+d*psi*Y at d=0, for the supplied C2 carrier Y.
    All returned tensors are in the supplied target-orthonormal material frame.
    """
    _,t,u,tt,tu,uu=x
    y,yt,yu,ytt,ytu,yuu=Y
    normal=np.cross(t,u);normal/=np.linalg.norm(normal,axis=-1)[...,None]
    J=np.stack((t,u),axis=-1)
    GR=np.swapaxes(J,-2,-1)@J
    dual=np.linalg.solve(GR,np.swapaxes(J,-2,-1))
    T=[t,u];dY=[yt,yu];ddX=[tt,tu,uu];ddY=[ytt,ytu,yuu]
    shp=t.shape[:-1]+(2,2)
    dI=np.zeros((6,)+shp);dB=np.zeros_like(dI)
    nY=dot(normal,y);n_dY=np.stack((dot(normal,yt),dot(normal,yu)),axis=-1)
    for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):
        dI[0,...,i,j]=dot(T[i],dY[j])+dot(T[j],dY[i])
        dI[i+1,...,i,j]+=dot(y,T[j])
        dI[j+1,...,i,j]+=dot(y,T[i])
        gamma=(dual@ddX[k][...,None])[...,0]
        dB[0,...,i,j]=dot(normal,ddY[k])-dot(gamma,n_dY)
        dB[1,...,i,j]=-gamma[...,0]*nY
        dB[2,...,i,j]=-gamma[...,1]*nY
        dB[i+1,...,i,j]+=dot(normal,dY[j])
        dB[j+1,...,i,j]+=dot(normal,dY[i])
        dB[k+3,...,i,j]=nY
        dI[...,j,i]=dI[...,i,j];dB[...,j,i]=dB[...,i,j]
    return congruence(dI,white),congruence(dB,white)

def apply_q(x,Y,scalar,step):
    """Complete finite six-jet evaluation of X+step*psi*Y."""
    q,qt,qu,qtt,qtu,quu=[v[...,None] for v in scalar]
    y,yt,yu,ytt,ytu,yuu=Y
    return x+step*np.stack((q*y,qt*y+q*yt,qu*y+q*yu,qtt*y+2*qt*yt+q*ytt,
                             qtu*y+qu*yt+qt*yu+q*ytu,quu*y+2*qu*yu+q*yuu))
