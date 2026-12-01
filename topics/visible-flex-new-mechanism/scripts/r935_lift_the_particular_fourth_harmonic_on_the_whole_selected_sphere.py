"""Lift the separated second-order meridian itself into one globally regular Cartesian position."""
import numpy as np
from numpy.polynomial.legendre import Legendre,leggauss
from scipy.linalg import solve
from r935_select_a_new_bernstein_meridian_by_its_twofold_ground_mode_and_cubic_stress import initial_sources,mul,deriv,jets
from r935_global_twofold_stresses_and_higher_spatial_corrections import basis,strains,tangents


def separated_position(mod,part,pos):
    z=pos[:,2];r=np.sqrt(np.maximum(0,1-z*z));good=r>1e-9
    axis,w=leggauss(140)
    def dz(z):
        r,s,a,c,A,D,B,E0=initial_sources(mod,z)
        return -E0[0]/2+r[1]*A[1]
    dh=dz(axis);degree=45
    cof=np.array([(2*j+1)*.5*np.sum(w*dh*Legendre.basis(j)(axis)) for j in range(degree+1)])
    h0=Legendre(cof).integ(lbnd=0.)(z)
    Y=np.zeros_like(pos);Y[:,2]=h0
    zz=z[good];r,s,a,c,A,D,B,E0=initial_sources(mod,zz)
    pf=Legendre(part['fourth_angular_particular']);s5=mul(mul(s,s),mul(mul(s,s),s))
    v=mul(s5[:3],jets(pf,zz,2));f=v-A/3;q=(A-f)/4
    h=(r[0]*A[1]-r[1]*A[0]-4*D[0]-r[0]*f[1]-15*r[1]*f[0])/16
    p=np.arctan2(pos[good,1],pos[good,0]);er=np.stack((np.cos(p),np.sin(p)),axis=1);et=np.stack((-np.sin(p),np.cos(p)),axis=1)
    Y[good,:2]=(-A[0]+f[0]*np.cos(4*p))[:,None]*er+(q[0]*np.sin(4*p))[:,None]*et
    Y[good,2]+=h*np.cos(4*p)
    return Y


def lift(mod,part,C,spaces,ridge):
    Q=spaces[0];D=basis(C,Q);T=C.L@C.X[:,1:3];V=C.L@C.V[:,1:3]
    k=Q.shape[1];L=strains(T,tangents(C,D)).reshape(-1,k)
    src=V@V.swapaxes(1,2)
    def mandel(Z):
        return np.column_stack((Z[:,0,0],np.sqrt(2)*Z[:,0,1],Z[:,1,1])).ravel()
    S=separated_position(mod,part,C.labels)
    h=np.vstack((L,2*D[:,0].reshape(-1,k)));rhs=np.r_[-mandel(src),2*S.ravel()]
    def system(A,r):
        norm=np.maximum(np.linalg.norm(A,axis=0),1e-7);g=A/norm
        return solve(g.T@g+ridge**2*np.eye(len(norm)),g.T@r,assume_a='pos')/norm
    q2=Q@system(h,rhs);w2=C.six(q2)-C.X;t2=C.L@w2[:,1:3]
    src3=V@t2.swapaxes(1,2)+t2@V.swapaxes(1,2)
    Q3=spaces[1];k3=Q3.shape[1];L3=strains(T,tangents(C,basis(C,Q3))).reshape(-1,k3)
    q3=Q3@system(L3,-mandel(src3));t3=C.L@(C.six(q3)-C.X)[:,1:3]
    src4=V@t3.swapaxes(1,2)+t3@V.swapaxes(1,2)+t2@t2.swapaxes(1,2)
    Q4=spaces[2];k4=Q4.shape[1];L4=strains(T,tangents(C,basis(C,Q4))).reshape(-1,k4)
    q4=Q4@system(L4,-mandel(src4));one=np.zeros(C.dim);one[0]=1.
    return [np.zeros(C.dim),one,q2,q3,q4],dict(separated_position_max_debit=float(np.max(np.linalg.norm(w2[:,0]-S,axis=1))),
              fixed_second_order_gram_peak=float(np.max(abs(mandel(src)+L@np.linalg.lstsq(Q,q2,rcond=None)[0]))))
