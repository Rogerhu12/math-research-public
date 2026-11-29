"""Whole-period material and moving-frame tangent words on both translated R834 lips."""
import numpy as np
from numpy.polynomial.chebyshev import chebvander
import travelling_cell_unit_tangent as core
import travelling_cell_world as previous_world
import travelling_cell_static_system as previous_tile


def size(spec):
    return (2, spec["radial_modes"], 1 + 2 * spec["angular_modes"], spec["time_modes"], 3)


def lift(word, spec):
    result = np.zeros(size(spec))
    _, radial, angular, temporal, _ = word.shape
    result[:, :radial, :angular, :temporal] = word
    return result


def temporal(alpha, count):
    # The entire zero-time field is a free static word. The other columns
    # vanish exactly at alpha=0, but their amplitudes are independent.
    result = np.ones(count)
    if count > 1:
        result[1:] = alpha * chebvander(np.array([2 * alpha - 1]), count - 2)[0]
    return result


def angular(q, alpha, world):
    shift = world.donor.shift * alpha
    if world.family == "moving-harmonics":
        angle = q - shift
    elif world.family == "warped-harmonics":
        angle = q + .16 * np.sin(q - shift) + .075 * np.sin(2 * q + .7 * alpha)
    else:
        angle = q
    k = np.arange(1, world.sp["angular_modes"] + 1)
    arg = angle[:, None] * k[None, :]
    a = np.empty((len(q), 1 + 2 * len(k)))
    a[:, 0] = 1.
    a[:, 1::2] = np.cos(arg)
    a[:, 2::2] = np.sin(arg)
    return a


class Beam(core.Beam):
    def __init__(self, world, side, q, alpha, positions, quad):
        self.full_angular = angular(np.asarray(q), alpha, world)
        self.temporal = temporal(alpha, world.sp["time_modes"])
        super().__init__(world, side, q, alpha, positions, quad)

    def evaluate(self, rr, word):
        coefficients = np.einsum("rktc,t->rkc", word, self.temporal, optimize=True)
        angular_values = np.einsum("rkc,qk->qrc", coefficients, self.full_angular, optimize=True)
        return np.einsum("nqr,qrc->nqc", rr, angular_values, optimize=True)

    def adjoint(self, rr, force):
        angular_force = np.einsum("nqr,nqc->qrc", rr, force, optimize=True)
        coefficients = np.einsum("qrc,qk->rkc", angular_force, self.full_angular, optimize=True)
        return coefficients[:, :, None, :] * self.temporal[None, None, :, None]


class World(previous_world.World):
    def grid(self,side,local,qs,alpha):
        e=(1,-1)[side];t=local if side==0 else 1-local
        v,vt,vtt=core.clock(t)
        h=self.step;dv=self.vstep
        v0=np.maximum(0.,v-dv);v1=np.minimum(core.L,v+dv)
        vs=np.r_[v,v0,v1];a=len(v)
        qq=np.concatenate([qs+j*h for j in (-2,-1,0,1,2)]);n=len(qs)
        p=Beam(self,side,qq,alpha,vs,self.radial_q)
        self.max_root=max(self.max_root,p.error);self.min_root_singular=min(self.min_root_singular,p.minimum_singular)
        f=p.pos[:a].reshape(a,5,n,3);u=p.tangent[:a].reshape(a,5,n,3)
        c=2;f0=f[:,c];v0t=u[:,c];fx=e*vt[:,None,None]*v0t
        fpp=(-f[:,4]+16*f[:,3]-30*f[:,2]+16*f[:,1]-f[:,0])/(12*h*h)
        fp=(f[:,0]-8*f[:,1]+8*f[:,3]-f[:,4])/(12*h)
        fxp=e*vt[:,None,None]*(u[:,0]-8*u[:,1]+8*u[:,3]-u[:,4])/(12*h)
        ss=(p.tangent[2*a:,c*n:(c+1)*n]-p.tangent[a:2*a,c*n:(c+1)*n])/(v1-v0)[:,None,None]
        ss[(v<1e-14)|(v>core.L-1e-14)]=0.
        fxx=vtt[:,None,None]*v0t+vt[:,None,None]**2*ss
        return np.stack((f0,fx,fp,fxx,fxp,fpp),axis=2)



class Tile(previous_tile.Tile):
    def __init__(self,world,side,q,v,alpha,Ds):
        self.b=Beam(world,side,q,alpha,v,world.radial_q);self.side=side
        self.D,self.E,self.V=Ds;self.t=self.b.t
        p=world.donor.values(q,alpha);self.dp=core.rotation(p[7],self.t,True);self.dd=core.rotation(p[8],self.t,True)
        self.tq=p[1][None,:,None];self.tqq=p[2][None,:,None];self.guide=self.make(self.b.local,self.b.U,True)

