"""R938 spatial overhang and azimuthal turn on the complete one-tenth long material."""
from functools import lru_cache
import numpy as np
from r859_material_two_jets_with_variations import Jet,variable
from r938_half_radius_disk_and_the_translated_wider_parallel_wall import (
        ZTOP,EDGE,END,FLAT,SIX,clipped,smooth)
from r938_marked_half_disk_mesh_and_the_interior_ball_diameter import Grid as LongGrid,check as check_mesh
import r938_two_mesh_spatial_steps_with_interior_and_exterior_ball_centers as run

FOLD_ID='R938-half-radius-Enneper-one-tenth-wall-137-minus-13-over-10-overhang-51-v1'


def cutoff(x):
    return smooth(clipped(x))


def lifted(a):
    return Jet(coefficients={(i,j,0):a[...,k]/(2 if i==2 or j==2 else 1)
                             for k,(i,j) in enumerate(SIX)})


class OverhangGrid(LongGrid):
    def __init__(self,nr,na):
        super().__init__(nr,na)
        x,y,z=[lifted(self.six[...,k]) for k in range(3)]
        r=(x*x+y*y).sqrt()
        self.r=r; self.ex=x/r; self.ey=y/r; self.z=z
        s=variable(self.s[:,None],(1,0,0))
        phi=variable(self.phi[None,:],(0,1,0))
        u=clipped((s-EDGE)/(END-EDGE-FLAT))
        self.f=cutoff(10*u)*cutoff(4*(1-u))
        self.transfer=cutoff((u-.22)/.28)
        self.si,self.co=(2*phi).sincos()
        self.cos2theta=self.ex*self.ex-self.ey*self.ey

    @lru_cache(maxsize=3)
    def folded(self,key):
        h=np.frombuffer(key,dtype='<f8')
        factor=1+self.f*((.30+h[0])*self.co+h[1]*self.si-.30)
        z=ZTOP+(self.z-ZTOP)*factor
        r=self.r+.53*(h[2]+h[3]*self.cos2theta).exp()*cutoff((z-ZTOP)/.72)*self.transfer
        gate=cutoff((r-.91)/.22)*cutoff((z-ZTOP)/.70)
        angle=(np.pi/5+h[4])*gate+h[5]*gate*gate
        si,co=angle.sincos()
        out=(r*(self.ex*co-self.ey*si),r*(self.ey*co+self.ex*si),z)
        dims=self.six.shape[:2]
        return np.stack([np.stack([np.broadcast_to(a.at(i,j),dims) for i,j in SIX],axis=-1)
                         for a in out],axis=-1)

    def jets(self,q):
        key=np.ascontiguousarray(q[:6],dtype='<f8').tobytes()
        return self.folded(key)+np.einsum('...ij,jk->...ik',self.basis,q[6:].reshape(15,3))


def check(g,q):
    report=check_mesh(g,q)
    P=g.state(q,0.)[0][:g.active_stop]
    r=np.linalg.norm(P[:,:2],axis=1);z=P[:,2]
    # The active and marked stationary proofs use the same physical cylinder.
    # For perturbed z outside its original range, take both actual cylinder end heights.
    far=np.maximum(abs(z+1.75),abs(z+1.69))
    cap=np.hypot(r+1.38,far)
    report['original_graph_envelope']=report['diameter_envelope']
    report['diameter_envelope']=float(max(np.max(np.hypot(r,z+.90))/1.95,np.max(cap)/3.599))
    report['fold_outside_rim']=float(np.max(r)-1.37)
    report['six_global_fold_controls']=q[:6].tolist()
    return report


if __name__=='__main__':
    # Bind the existing in-process solver to this new world, vector dimension and identity.
    # It uses the original four-phase stage, full opposing triangles and both full meshes.
    run.Grid=OverhangGrid
    run.check=check
    run.ID=FOLD_ID
    run.N=51
    run.main()
