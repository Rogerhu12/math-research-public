"""Primal and conjugate high-order trial energies for the physically area-regulated curved-spine torus."""
import json,time
from pathlib import Path
import numpy as np
from numpy.polynomial import Legendre
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BarycentricInterpolator
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.optimize import brentq
import sleeves as S
import fiber as F
import harmonic as H


def lagrange(p,q):
    x=np.r_[-1.,Legendre.basis(p).deriv().roots(),1.]/2+.5
    z,weights=leggauss(q);z=(z+1)/2;weights/=2
    poly=BarycentricInterpolator(x,np.eye(p+1))
    f=poly(z);d=poly.derivative(z)
    outer=lambda a,b:np.einsum('qi,rj->qrij',a,b).reshape(q*q,(p+1)**2)
    return z,np.outer(weights,weights).ravel(),outer(f,f),outer(d,f),outer(f,d)


def breaks(sp,depth):
    x=[]
    for half in (0,sp.half):
        x.extend(half+np.linspace(0,sp.side,2*depth+1))
        for off,kind,width,_,_ in sp.segments:
            sub=4*depth if kind=='turn' else 1
            x.extend(half+sp.side+off+np.linspace(0,width,sub+1))
    x=np.unique(np.round(np.asarray(x)/sp.V,13))
    cuts=np.r_[0.,.028,.065,.13,.23,.45,.85,1.25,np.pi/2]
    cuts=np.unique(np.r_[cuts,np.pi-cuts,np.pi+cuts,2*np.pi-cuts])
    u=np.r_[*[np.linspace(a,b,depth+1)[:-1] for a,b in zip(cuts[:-1],cuts[1:])],2*np.pi]/(2*np.pi)
    return x,np.unique(u)


class HighOrderEnergy:
    def __init__(self,radius,side,beta,p,depth):
        self.beta=beta;self.p=p
        F.configure(radius,side);self.a=F.BaseArea(beta,1024);b=S.L/self.a.P
        self.sp=S.Spine(F.ELL/b);self.sp.activate()
        self.x,self.y=breaks(self.sp,depth)
        nx,ny=len(self.x)-1,len(self.y)-1
        self.nx=nx*p;self.ny=ny*p
        i,j=np.indices((nx,ny));ii,jj=np.indices((p+1,p+1))
        self.ids=(((i[...,None,None]*p+ii)%self.nx)*self.ny+(j[...,None,None]*p+jj)%self.ny).reshape(nx*ny,-1)
        self.left=np.stack(np.meshgrid(self.x[:-1],self.y[:-1],indexing='ij'),axis=-1).reshape(-1,2)
        self.scale=np.stack(np.meshgrid(np.diff(self.x),np.diff(self.y),indexing='ij'),axis=-1).reshape(-1,2)
        self.field=object.__new__(H.Field)
        self.field.beta=beta

    def tiles(self,q,chunk=112):
        z,w,phi,d1,d2=lagrange(self.p,q)
        qos=np.stack(np.meshgrid(z,z,indexing='ij'),axis=-1).reshape(-1,2)
        for i in range(0,len(self.ids),chunk):
            sl=slice(i,min(i+chunk,len(self.ids)));offset=self.left[sl];sz=self.scale[sl]
            uv=offset[:,None,:]+sz[:,None,:]*qos
            T,_=self.field.raw_at(uv.reshape(-1,2),True)
            C=np.linalg.inv(T@T.swapaxes(-1,-2))
            den=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
            C=(C*den[:,None,None]).reshape(len(sz),q*q,2,2)
            yield sl,uv,sz,w,phi,d1,d2,C,den.reshape(len(sz),-1)

    def solve(self,order):
        nb=self.ids.shape[1];n=self.nx*self.ny
        blocks=np.empty((len(self.ids),nb,nb));right=np.zeros((n,2))
        for sl,uv,sz,w,phi,d1,d2,C,den in self.tiles(order):
            dx,dy=sz.T;weighted=C*w[None,:,None,None]
            g11=weighted[:,:,0,0]*(dy/dx)[:,None]
            g22=weighted[:,:,1,1]*(dx/dy)[:,None]
            g12=weighted[:,:,0,1]
            blocks[sl]=d1.T@(g11[:,:,None]*d1+g12[:,:,None]*d2)+d2.T@(g12[:,:,None]*d1+g22[:,:,None]*d2)
            rhs=-(d1.T@(weighted[:,:,0,:]*dy[:,None,None])+d2.T@(weighted[:,:,1,:]*dx[:,None,None]))
            np.add.at(right,self.ids[sl].ravel(),rhs.reshape(-1,2))
        i=np.broadcast_to(self.ids[:,:,None],blocks.shape)
        j=np.broadcast_to(self.ids[:,None,:],blocks.shape)
        K=coo_matrix((blocks.ravel(),(i.ravel(),j.ravel())),shape=(n,n)).tocsc()
        pot=np.zeros((n,2))
        pot[1:]=splu(K[1:,1:]).solve(right[1:])
        return pot,float(np.max(abs((K@pot-right)[1:])))

    def audit(self,pot,q,modes):
        E=np.zeros((2,2));area=0.;moments=np.zeros(len(modes),complex)
        for sl,uv,sz,w,phi,d1,d2,C,den in self.tiles(q):
            U=pot[self.ids[sl]];dx,dy=sz.T
            jac=np.stack([(d1@U)/dx[:,None,None],(d2@U)/dy[:,None,None]],axis=-1)+np.eye(2)
            wd=(dx*dy)[:,None]*w
            E+=np.einsum('eq,eqij->ij',wd,jac@C@jac.swapaxes(-1,-2))
            a=wd*den;area+=np.sum(a)
            coord=uv+phi@U
            for j,k in enumerate(modes):moments[j]+=np.sum(a*np.exp(2j*np.pi*(coord@k)))
        return E,area,moments/area

    def native_ho(self,modes,order=None):
        p=self.p;order=order or max(11,2*p+3)
        pot,r=self.solve(order)
        e,a,v=self.audit(pot,order+3,modes)
        e2,a2,v2=self.audit(pot,order+6,modes)
        det=np.linalg.det(e2)
        kE=np.einsum('mi,ij,mj->m',modes,e2,modes)
        bound=2*np.pi*np.sqrt(np.maximum(0,kE*(1-1/det))/(a2*.007))
        row=dict(primal=1/e2[0,0],dual=e2[1,1],trial_gap=e2[1,1]-1/e2[0,0],
                 energy=e2.tolist(),area=a2,residual=r,energy_quad=float(np.max(abs(e-e2))),area_quad=abs(a-a2),
                 moment_quad=float(np.max(abs(v-v2))),modes=modes.tolist(),moments=[v2.real.tolist(),v2.imag.tolist()],
                 nominal_mode_error=bound.tolist(),degrees_of_freedom=len(pot))
        return row,pot


def price(n,m,beta,radius,p,depth):
    a=F.BaseArea(beta,1024);b=S.L/a.P;target=n/b**2
    half=target/2-a.bend(radius)
    side=brentq(lambda x:a.side(x)-half,.14,.61,xtol=1e-14)
    obj=HighOrderEnergy(radius,side,beta,p,depth)
    row,pot=obj.native_ho(m)
    row.update(radius=radius,side=side,beta=beta,geometry=F.geometric_bounds(radius,side,beta,b),p=p,depth=depth)
    return row,pot,obj


def rigorous_geometry():
    from flint import arb,ctx
    ctx.prec=128
    a=arb;pi=a.pi();eps=a(3)/100000;d=a(26)/10;side=a(34)/100
    base=a(2106)/1000;R=a(1003)/1000;beta=a(48)/1000
    slope=4*pi*eps/side
    ell=2*base*((d+2*eps)/(2*base)).asin()*(1+slope*slope).sqrt()
    assert ell<pi*base/2 and 6*eps*(pi/side)**2<1/(a(2151)/1000)
    curvature=(1+2*eps/d)**2/base+2*slope*(1+2*eps/d)/d+4*eps/d**2
    spine=1/curvature
    core=(spine-(a(110340111)/100000000-R))*beta.cos()**2
    reach=core-R
    assert core>R and reach>a(9940391)/10000000
    D0=a(9903370)/1000000+a(1)/10000+2*(a(1)/10000)**2/(a(2148)/1000)+a(3)/100
    x=base+side/2-a(4)/10000;Y=a(418765550)/100000000
    diam=2*(R+((x+(Y-R)*beta.sin())**2+((Y-R)*beta.cos())**2).sqrt())
    assert D0<10*reach and diam>a(1000995)/100000
    return {k:str(v) for k,v in dict(near_arc_upper=ell,spine_reach_lower=spine,core_exterior=core,
            whole_reach_lower=reach,D0_upper=D0,Dend_lower=diam,reach_margin=reach-D0/10).items()}


def main():
    start=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    geom=rigorous_geometry()
    (out/'uniform-physical-torus-geometry-at-all-radius-roots.json').write_text(json.dumps(geom,indent=2)+'\n')
    print('SHARP_WHOLE_SPINE',json.dumps(geom),flush=True)
    with open('prior-fiber-record.json') as src:
        old=json.load(src)
    print('ORIGINAL_FIBER_END_LABELS',json.dumps({k:old[-1].get(k) for k in ('spectrum','actual_two_mark_half_change')}),flush=True)
    print('ORIGINAL_FIBER_END_MOMENT',json.dumps({k:old[-1]['fourier'].get(k) for k in ('worst_mode','worst_magnitude_difference','nominal_necessary_tolerance','largest_one_ppm_mode_ratio')}),flush=True)
    a0=F.BaseArea(0.,1024);base=2*(a0.side(F.SIDE0)+a0.bend(F.BASE_B))
    modes=np.array([[0,1],[0,2],[1,0],[1,1],[1,-1],[2,0],[1,2],[2,1],[0,4],[2,2]],int)
    # Distinct control brackets from the low-order originals, retaining its real radius trajectory.
    data=[];saves={}
    for p,depth in [(4,1),(7,1)]:
        target,p0,ref=price(base,modes,0.,F.BASE_B,p,depth)
        data.append(target)
        saves[f'base_p{p}']=p0
        for fraction in [0.,.25,.5,.75,1.]:
            for radius in ([2.106,2.151,old[-1]['radius']] if fraction==1. and p==7 else [2.106,2.151]):
                row,u,obj=price(base,modes,S.BETA*fraction,radius,p,depth)
                row['target_window']=[target['primal'],target['dual']]
                row['difference_window']=[row['primal']-target['dual'],row['dual']-target['primal']]
                data.append(row)
                print('SPECTRAL_TRUE_PERIOD_BRACKET',p,fraction,radius,row['difference_window'],row['trial_gap'],row['energy_quad'],flush=True)
                if fraction in (0.,1.):
                    key=f'p{p}_t{fraction:.2f}_B{radius:.3f}'
                    saves[key]=u;saves[key+'_x']=obj.x;saves[key+'_y']=obj.y
        (out/'high-order-primal-dual-period-trials.json').write_text(json.dumps(data,indent=2)+'\n')
        np.savez_compressed(out/'retained-period-trial-fields.npz',**saves)
    print('PRIMAL_DUAL_END',time.monotonic()-start,flush=True)


if __name__=='__main__':main()
