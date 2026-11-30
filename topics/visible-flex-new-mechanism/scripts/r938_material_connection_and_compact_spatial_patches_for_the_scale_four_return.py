"""Localized Cartesian functions on both pieces of the return with the scale-four initial Levi-Civita connection."""
import numpy as np
from r938_an_independent_upper_rigid_motion_inside_the_full_shoulder import PoseMesh
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import EXT,layout,ORD
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import norm

def bump(x):
    z=np.maximum(0.,1-x*x)
    return z**4,-8*x*z**3,-8*z**3+48*x*x*z*z

def patch(s,p):
    k0,k1,k2,k3,end=layout()
    radial=((EXT+.43,.34),(k0+.075,.22),((k1+k2)/2,.30),
            (k2-.04,.28),(2.147748596295272,.18),(k3-.13,.12))
    angle=((0.,.74),(.3490658503988659,.72),(-.3490658503988659,.72),
           (np.pi/2,.86),(-np.pi/2,.86),(np.pi,1.1))
    blocks=[[] for _ in ORD]
    for a,h0 in radial:
        h=min(h0,a-EXT,k3-a)
        if h<=0:raise ValueError('patch center outside the moving return')
        x=(s-a)/h;rad=[v/h**k for k,v in enumerate(bump(x))]
        for theta,width in angle:
            x=((p-theta+np.pi)%(2*np.pi)-np.pi)/width
            uv=[v/width**k for k,v in enumerate(bump(x))]
            for view,(i,j) in zip(blocks,ORD,strict=True):
                view.append((rad[i][:,None]*uv[j]).ravel())
    return np.stack([np.stack(block,axis=1) for block in blocks],axis=1)

class ConnectionMesh(PoseMesh):
    def __init__(self,nr,na,refine=False):
        # Include the actual attained near-collapse and the worst two ordered contacts at every resolution.
        from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import lift_nodes
        import r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk as base
        def with_points(nr,na):
            s,p=lift_nodes(nr,na)
            offsets=np.array([-.023,0.,.023]) if refine else np.array([0.])
            s=np.unique(np.r_[s,*(x+offsets for x in (1.706483396662448,2.147748596295272,2.0119928397128524,2.3563822311689013))])
            p=np.unique(np.r_[p,*((x+offsets)%(2*np.pi) for x in (0.,.3490658503988659))])
            return s,p
        base.lift_nodes=with_points
        try:super().__init__(nr,na)
        finally:base.lift_nodes=lift_nodes
        original=self.b.shape[-1]
        self.b=np.concatenate([self.b,patch(self.s,self.p)],axis=2);self.nvar=self.b.shape[-1]
        self.original_scalar_count=original;Y=self.fixed
        self.gamma=np.einsum('nki,npi->npk',np.linalg.solve(self.gram0,Y[:,1:3]),Y[:,3:])
        cross=np.cross(Y[:,1],Y[:,2]);a=norm(cross);n=cross/a[:,None]
        H=np.einsum('nri,ni->nr',Y[:,3:],n)
        self.K=(H[:,0]*H[:,2]-H[:,1]**2)/(a*a)
        W=self.white;self.cov=np.zeros((len(Y),5,6))
        self.cov[:,:2,1:3]=W
        for j,(i,k) in enumerate(((0,0),(0,1),(1,1))):
            h=np.stack((W[:,i,0]*W[:,k,0],W[:,i,0]*W[:,k,1]+W[:,i,1]*W[:,k,0],
                        W[:,i,1]*W[:,k,1]),axis=1)
            self.cov[:,2+j,3:]=h
            self.cov[:,2+j,1:3]=-np.einsum('nr,nrm->nm',h,self.gamma)
        ring=np.repeat((self.s>EXT)&(self.s<layout()[3]),self.na)
        self.moving=np.flatnonzero(ring)
        ds=np.gradient(self.s);dp=(np.roll(self.p,-1)-np.roll(self.p,1))%(2*np.pi)
        self.area_weights=np.repeat(ds,self.na)*np.tile(dp/2,self.ns)*a
