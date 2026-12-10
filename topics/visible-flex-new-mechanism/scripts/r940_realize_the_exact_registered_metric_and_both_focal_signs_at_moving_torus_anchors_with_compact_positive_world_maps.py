"""Compact ambient diffeomorphisms with an exact prescribed positive derivative at their moving centers."""
import numpy as np


def power(matrix, exponent):
    value, basis = np.linalg.eigh((matrix + matrix.T)/2)
    if value[0] <= 0:
        raise ArithmeticError('positive definite frame required')
    return (basis * value**exponent) @ basis.T


def prescribed(T, n, N, target, r, reserve):
    G = T @ T.T
    U = power(G, -.5) @ T
    M = power(power(G, -.5) @ target @ power(G, -.5), .5)
    b = -T @ N.T
    ih = power(target, -.5)
    k = np.max(abs(np.linalg.eigvalsh(ih @ ((b+b.T)/2) @ ih)))
    eta = min(1., (1.-reserve)/max(r*k, 1e-150))
    L = U.T @ M @ U + eta*np.outer(n,n)
    if np.max(abs(T @ L @ L.T @ T.T - target)) > 4e-10 * np.max(abs(target)):
        raise ArithmeticError('incorrect center tensor')
    return (L+L.T)/2, eta


class PositiveJet:
    """y -> y exp(tau(|y|) A) in coordinates relative to a center, with A symmetric."""
    def __init__(self, center, radius, L, gain=1.):
        self.center = np.asarray(center)
        self.radius = float(radius)
        values, self.e = np.linalg.eigh(L)
        if values[0] <= 0 or self.radius <= 0:
            raise ArithmeticError('singular compact prescription')
        self.a = gain*np.log(values)
        self.width = max(.7, 2.25*self.a[-1])

    def jets(self, X, T):
        y = X-self.center
        rr = np.linalg.norm(y, axis=1)
        rr_safe = np.maximum(rr, self.radius*np.exp(-min(self.width,600.))*.5)
        z = np.clip(np.log(self.radius/rr_safe)/self.width, 0., 1.)
        tau = z**3*(10.+z*(-15.+6.*z))
        middle = (rr>0.) & (z>0.) & (z<1.)
        first = 30*z**2*(1-z)**2
        second = 60*z*(1-z)*(1-2*z)
        d = np.zeros(len(rr)); dd = d.copy()
        d[middle] = -first[middle]/(self.width*rr[middle])
        dd[middle] = (second[middle]/self.width**2+first[middle]/self.width)/rr[middle]**2
        v = y/rr_safe[:,None]; grad = d[:,None]*v
        tangent = np.einsum('nia,na->ni', T,v)
        dg = (dd-d/rr_safe)[:,None,None]*tangent[:,:,None]*v[:,None,:]+(d/rr_safe)[:,None,None]*T
        eig = np.exp(tau[:,None]*self.a)
        def mat(mult):
            return (self.e[None,:,:]*(eig*mult)[:,None,:]) @ self.e.T
        B = mat(1.); C = mat(self.a); D = mat(self.a*self.a)
        yc = np.einsum('ni,nij->nj',y,C)
        yd = np.einsum('ni,nij->nj',y,D)
        prime = d[:,None]*tangent
        J = B + grad[:,:,None]*yc[:,None,:]
        dJ = (prime[:,:,None,None]*C[:,None,:,:]+dg[:,:,:,None]*yc[:,None,None,:]
              +grad[:,None,:,None]*((T @ C)+prime[:,:,None]*yd[:,None,:])[:,:,None,:])
        F = self.center+np.einsum('ni,nij->nj', y,B)
        return F,J,dJ

    def apply(self, F, T, n, N):
        mask = np.linalg.norm(F-self.center,axis=1)<self.radius
        if not np.any(mask):
            return F,T,n,N
        x,J,dJ = self.jets(F[mask],T[mask])
        inv = np.linalg.inv(J).swapaxes(1,2)
        nr = np.einsum('ni,nij->nj',n[mask],inv)
        length = np.linalg.norm(nr,axis=1)
        nu = nr/length[:,None]
        dn = (N[mask]-np.einsum('na,niba->nib',nr,dJ)) @ inv
        DN = (dn-np.einsum('nia,na->ni',dn,nu)[:,:,None]*nu[:,None,:])/length[:,None,None]
        Y,U,m,P = [a.copy() for a in (F,T,n,N)]
        Y[mask],U[mask],m[mask],P[mask] = x,T[mask] @ J,nu,DN
        return Y,U,m,P
