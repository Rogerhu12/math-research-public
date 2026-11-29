"""Incident ordered normal-ball constraints on both caps and the entire Cartesian shoulder."""
import numpy as np
from scipy.spatial import cKDTree
from r1028_elliptic_grip_and_registered_caps import rigid_rings
from r1028_registered_two_height_annulus import rot_y
from r1028_whole_registered_static_sphere import geom


def dot(x,y):
    return np.einsum("...i,...i->...", x,y)


class Cloud:
    def __init__(self, donor, q, alpha, cap_level):
        inside, ns, outside, no, pole, pn, self.cap = rigid_rings(q,cap_level)
        inner = rot_y(donor.d.theta)
        align,_ = donor.pose(alpha)
        pin = np.vstack(([[0.,0.,0.]],inside.reshape(-1,3))) @ inner.T
        nin = np.vstack(([[0.,0.,1.]],ns.reshape(-1,3))) @ inner.T
        pout = np.vstack((outside.reshape(-1,3),pole)) @ align.T
        nout = np.vstack((no.reshape(-1,3),pn)) @ align.T
        self.fixed_points,self.fixed_normals = np.vstack((pin,pout)),np.vstack((nin,nout))
        self.inner = len(pin)

    def assemble(self, j, n):
        npanel = n.shape[0]*n.shape[1]
        i = self.inner
        self.active = slice(i,i+npanel)
        return (np.vstack((self.fixed_points[:i],j[:,:,0].reshape(-1,3),self.fixed_points[i:])),
                np.vstack((self.fixed_normals[:i],n.reshape(-1,3),self.fixed_normals[i:])))

    def diameter(self, j, n):
        p,_ = self.assemble(j,n)
        return geom.diameter(p)


class PairRows:
    """Two signed tangent balls per vertex. Nearest other point detects every occupied ball."""
    def __init__(self, cloud,j,n,gi,limit):
        self.j,self.n,self.gi = j,n,gi
        p,nm = cloud.assemble(j,n)
        self.active = cloud.active
        self.count = len(p)
        tree = cKDTree(p)
        owners = []
        targets = []
        signs = []
        for sign in (-1.,1.):
            center = p + sign*nm/limit
            distance,near = tree.query(center,k=2)
            ids = np.arange(len(p))
            other = np.where(near[:,0] != ids,near[:,0],near[:,1])
            owners.append(ids)
            targets.append(other)
            signs.append(np.full(len(p),sign))
        self.i,self.k,self.sign = map(np.concatenate,(owners,targets,signs))
        d = p[self.k]-p[self.i]
        ds = dot(d,d)
        if np.min(ds) <= 0.:
            raise ArithmeticError("distinct material samples coincide in the signed normal-ball solve")
        v = 2*self.sign*dot(d,nm[self.i])/ds
        active = self.active
        adjust = ((self.i>=active.start)&(self.i<active.stop))|((self.k>=active.start)&(self.k<active.stop))
        self.max_value = float(np.max(v))
        self.occupied = int(np.count_nonzero(v>limit))
        iw = int(np.argmax(v))
        self.witness = [int(self.i[iw]),int(self.k[iw]),int(self.sign[iw])]
        # Rows with no adjustable vertex are audited but have identically zero Jacobian.
        use = (v > limit) & adjust
        self.i,self.k,self.sign = self.i[use],self.k[use],self.sign[use]
        d,ds,v = d[use],ds[use],v[use]
        self.residual = v-limit
        self.dp = (2*self.sign[:,None]*nm[self.i]-2*v[:,None]*d)/ds[:,None]
        self.dn = (2*self.sign/ds)[:,None]*d

    def mat(self,v):
        ans = np.zeros((self.count,3))
        ans[self.active] = v[:,:,0].reshape(-1,3)
        pos = dot(self.dp,ans[self.k]-ans[self.i])
        N = self.n
        co = np.stack((dot(N,v[:,:,1]),dot(N,v[:,:,2])),axis=-1)
        c = -np.einsum("...ab,...b->...a",self.gi,co)
        dn = c[...,0,None]*self.j[:,:,1]+c[...,1,None]*self.j[:,:,2]
        ans[self.active] = dn.reshape(-1,3)
        return pos + dot(self.dn,ans[self.i])

    def adj(self,v):
        fp = np.zeros((self.count,3))
        fn = np.zeros_like(fp)
        np.add.at(fp,self.k,v[:,None]*self.dp)
        np.add.at(fp,self.i,-v[:,None]*self.dp)
        np.add.at(fn,self.i,v[:,None]*self.dn)
        raw = np.zeros_like(self.j)
        raw[:,:,0] = fp[self.active].reshape(self.n.shape)
        fn = fn[self.active].reshape(self.n.shape)
        f = np.stack((dot(fn,self.j[:,:,1]),dot(fn,self.j[:,:,2])),axis=-1)
        c = -np.einsum("...ab,...b->...a",self.gi,f)
        raw[:,:,1] = c[...,0,None]*self.n
        raw[:,:,2] = c[...,1,None]*self.n
        return raw
