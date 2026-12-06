"""Two transverse spectral changes and true Cartesian jets on their common-metric open pieces."""
import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
import fields

X_CUT, Y_CUT = 3.32, .9
P = np.tanh(fields.K * fields.X_SWITCH)
Q = (fields.EPS / fields.BETA) * np.tanh(fields.BETA * fields.Y_SWITCH)
B1, B2 = .25, .01
DROP1, DROP2 = .009, .004
WIDTH1, WIDTH2 = .25, .4
EY = np.array([0., 1., 0.])
NODES, WEIGHTS = leggauss(36)


def mul(x, v):
    return np.asarray(x)[..., None] * v


def donor_y(y, lam):
    by,bz,by1,bz1,by2,bz2 = fields.planar_generator(y,fields.Y_SWITCH,fields.BETA,fields.EPS/(fields.BETA*lam))
    return by,lam*bz,by1,lam*bz1,by2,lam*bz2


def axes(lam):
    if not .02 <= lam <= 1.:
        raise ValueError("phase outside [.02,1]")
    t = lam**-2
    m = np.sqrt(t-P*P)
    tangent = np.array([m*lam,0.,P*lam])
    normal = np.array([-P*lam,0.,m*lam])
    D1 = np.hypot(m,B1)
    Z1 = (B1*tangent + m*normal)/D1
    V1 = (m*tangent - B1*normal)/D1
    W = np.sqrt(1.+(B1**2-P**2)*Q**2)
    p = Q/W
    tau = 1./D1**2
    n = np.sqrt(tau-p**2)
    tangent2 = (n*EY+p*Z1)/np.sqrt(tau)
    normal2 = (-p*EY+n*Z1)/np.sqrt(tau)
    D2 = np.hypot(n,B2)
    Z2 = (B2*tangent2+n*normal2)/D2
    V2 = (n*tangent2-B2*normal2)/D2
    return D1,Z1,V1,W,p,D2,Z2,V2


def slope(s, start, drop, width):
    v = np.clip(s/width,0.,1.)
    step = v**3*(10.+v*(-15.+6.*v))
    return start-drop*step, -drop*30.*v**2*(1.-v)**2/width


def gen(s, scale, start, drop, width):
    s = np.asarray(s,dtype=float)
    k,kp = slope(s,start,drop,width)
    bounded = np.clip(s,0.,width)
    u = bounded/width
    primstep = width*u**4*(2.5+u*(-3.+u))
    f = start*s-drop*(primstep+np.maximum(s-width,0.))
    pts = (bounded[...,None]/2)*(1+NODES)
    kp0,_ = slope(pts,start,drop,width)
    hor = lambda v: np.sqrt((1-v/scale)*(1+v/scale))
    horizontal = (bounded/2)*np.sum(WEIGHTS*hor(kp0),axis=-1)
    horizontal += np.minimum(s,0.)*hor(start)+np.maximum(s-width,0.)*hor(start-drop)
    h1 = hor(k)
    return horizontal,f,h1,k,-k*kp/(scale**2*h1),kp


def start(lam):
    J,_ = fields.cartesian(X_CUT,0.,lam)
    return J[0]


def jets1(s, y, lam):
    s,y = np.broadcast_arrays(np.asarray(s,dtype=float),np.asarray(y,dtype=float))
    D,Z,V,_,_,_,_,_ = axes(lam)
    by,f,by1,q,by2,qp = donor_y(y,lam)
    a,h,as1,k,as2,kp = gen(s,D,B1,DROP1,WIDTH1)
    X = start(lam)+mul(by,EY)+mul(D*f+h/D,Z)+mul(a,V)
    Xs = mul(as1,V)+mul(k/D,Z)
    Xy = mul(by1,EY)+mul(D*q,Z)
    Xss = mul(as2,V)+mul(kp/D,Z)
    Xyy = mul(by2,EY)+mul(D*qp,Z)
    return np.stack((X,Xs,Xy,Xss,np.zeros_like(X),Xyy),axis=-2)


def jets2(s, zeta, lam):
    s,zeta = np.broadcast_arrays(np.asarray(s,dtype=float),np.asarray(zeta,dtype=float))
    D1,Z1,V1,_,_,D2,Z2,V2 = axes(lam)
    by,f,_,_,_,_ = donor_y(Y_CUT,lam)
    O = start(lam)+by*EY+D1*f*Z1
    a,h,as1,k,as2,kp = gen(s,D1,B1,DROP1,WIDTH1)
    b,f2,bz1,j,bz2,jp = gen(zeta,D2,B2,DROP2,WIDTH2)
    X = O+mul(a,V1)+mul(b,V2)+mul(D2*h+f2/D2,Z2)
    Xs = mul(as1,V1)+mul(D2*k,Z2)
    Xz = mul(bz1,V2)+mul(j/D2,Z2)
    Xss = mul(as2,V1)+mul(D2*kp,Z2)
    Xzz = mul(bz2,V2)+mul(jp/D2,Z2)
    return np.stack((X,Xs,Xz,Xss,np.zeros_like(X),Xzz),axis=-2)


def seam1(s,y,lam):
    _,f,_,q,_,qp = donor_y(y,lam)
    x = X_CUT+s-(P-B1)*f
    J,_ = fields.cartesian(x,y,lam)
    X,A,B,A2,_,B2j = np.moveaxis(J,-2,0)
    v = -(P-B1)*q
    return np.stack((X,A,B+mul(v,A),A2,mul(v,A2),B2j+mul(v*v,A2)-mul((P-B1)*qp,A)),axis=-2)


def seam2(s,zeta,lam):
    D,_,_,W,p,_,_,_ = axes(lam)
    _,f,_,k,_,kp = gen(s,D,B1,DROP1,WIDTH1)
    y = Y_CUT+(zeta-(p-B2)*f)/W
    J = jets1(s,y,lam)
    X,A,B,A2,_,B2j = np.moveaxis(J,-2,0)
    v = -(p-B2)*k/W
    return np.stack((X,A+mul(v,B),B/W,A2+mul(v*v,B2j)-mul((p-B2)*kp/W,B),mul(v/W,B2j),B2j/W**2),axis=-2)


def stats(J, g):
    A = np.stack((J[...,1,:],J[...,2,:]),axis=-2)
    gram = A@np.swapaxes(A,-1,-2)
    n = -np.cross(A[...,0,:],A[...,1,:])
    n /= np.linalg.norm(n,axis=-1,keepdims=True)
    L,M,N = (np.sum(J[...,i,:]*n,axis=-1) for i in (3,4,5))
    II = np.stack((np.stack((L,M),axis=-1),np.stack((M,N),axis=-1)),axis=-2)
    E = np.linalg.inv(np.linalg.cholesky(g))
    eig = lambda mat: np.linalg.eigvalsh(E@mat@np.swapaxes(E,-1,-2))
    return n,{"gram":float(np.max(np.abs(eig(gram-g)))),"kappa":float(np.max(np.abs(eig(II))))}


def ref(a,b,c):
    a,b,c = np.broadcast_arrays(a,b,c)
    return np.stack((np.stack((a,b),axis=-1),np.stack((b,c),axis=-1)),axis=-2)


def main():
    out = Path("result")
    out.mkdir(exist_ok=True)
    rows = []
    s,y = np.meshgrid(np.linspace(-.012,.26,79),np.linspace(-.90,.903,223),indexing="ij")
    v,k = np.meshgrid(np.linspace(-.012,.26,83),np.linspace(-.004,.41,91),indexing="ij")
    for i,lam in enumerate([1.,.8,.55,.35,.18,.09,.04,.02]):
        D,_,_,W,p,E,Z2,_ = axes(lam)
        J = jets1(s,y,lam)
        H = jets2(v,k,lam)
        _,_,_,q,_,_ = donor_y(y,lam)
        k1,_ = slope(s,B1,DROP1,WIDTH1)
        l1,_ = slope(v,B1,DROP1,WIDTH1)
        l2,_ = slope(k,B2,DROP2,WIDTH2)
        N,first = stats(J,ref(1.,k1*q,1.+(B1**2-P**2)*q*q))
        M,second = stats(H,ref(1.+(B2**2-p**2)*l1*l1,l1*l2,1.))
        so,yo = np.meshgrid(np.linspace(-.009,0.,4),np.linspace(-.90,.90,197),indexing="ij")
        vo,zo = np.meshgrid(np.linspace(-.012,.26,151),np.linspace(-.004,0.,4),indexing="ij")
        row = {"phase":lam,"new_axis_y":float(Z2[1]),"first":first,"second":second,
               "first_overlap":float(np.max(np.abs(jets1(so,yo,lam)-seam1(so,yo,lam)))),
               "second_overlap":float(np.max(np.abs(jets2(vo,zo,lam)-seam2(vo,zo,lam))))}
        if max(row["first_overlap"],row["second_overlap"],first["gram"],second["gram"])>2e-12:
            raise ArithmeticError(row)
        rows.append(row)
        np.savez_compressed(out/f"two-transverse-true-open-seams-{i}.npz",phase=lam,s=s,y=y,v=v,zeta=k,
                            first_jets=J,first_normals=N,second_jets=H,second_normals=M)
    (out/"summary.json").write_text(json.dumps(rows,indent=2))
    print(json.dumps(rows,indent=2))


if __name__ == "__main__":
    main()
