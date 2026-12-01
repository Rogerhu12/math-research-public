"""Two-dimensional supported material charts on the actual rounded sphere, including ambient second derivatives."""
from fractions import Fraction
import numpy as np
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import constant,compose,prod
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import SCALE,radial
from r938_independent_temporal_bands_for_the_physical_extrema_of_the_selected_sphere import TimeBands


def reciprocal(x):
    y=1./x[:,0]
    return compose(x,y,-y*y,2*y**3)


def positive_bump(x):
    v=x[:,0];w=np.maximum(0.,1.-v*v)
    return compose(x,w**4,-8*v*w**3,48*v*v*w*w-8*w**3)


def radial_cut(x):
    # Identically one on a neighborhood of the physical material level gamma=1.
    w=4*(x-constant(np.ones(len(x))))
    sign=np.sign(w[:,0]);a=np.abs(w[:,0])-1.
    s=np.clip(a,0.,1.);val=1.-s**3*(10.-15.*s+6.*s*s)
    ds=-30*s*s*(1.-s)**2*sign
    dds=-60*s*(1.-s)*(1.-2.*s)
    return compose(w,val,ds,dds)


def rational_box(desc,locked):
    axis,side,c,d=desc['label'];a,b=map(Fraction,(c,d))
    m=[[Fraction(x) for x in row] for row in desc['basis']]
    det=m[0][0]*m[1][1]-m[0][1]*m[1][0]
    if not det or abs(a)+sum(map(abs,m[0]))>=1 or abs(b)+sum(map(abs,m[1]))>=1:
        return False
    for k,s,x,y in locked:
        if k!=axis or s!=side:continue
        dx=Fraction(x)-a;dy=Fraction(y)-b
        if not dx and not dy:continue
        u=m[1][1]*dx-m[0][1]*dy;v=m[0][0]*dy-m[1][0]*dx
        if max(abs(u),abs(v))<=abs(det):return False
    return True


def descriptor(label,wide,physical,locked,radius):
    axis,side,x,y=label
    W=wide[1:3];T=physical[1:3]
    L=np.linalg.cholesky(W@W.T);Z=np.linalg.solve(L,T)
    vals,U=np.linalg.eigh(Z@Z.T)
    if min(vals)<=0:return None
    axes=np.linalg.solve(L.T,U)
    widths=np.minimum(radius,.85*(1.-np.abs([x,y])))
    if min(widths)<=1.e-8:return None
    basis=.45*axes/np.max(abs(axes)/widths[:,None],axis=0)
    for _ in range(30):
        desc=dict(label=list(label),basis=basis.tolist(),spectrum=vals.tolist(),
                  gain=np.clip(1./np.sqrt(vals)-1.,-.85,1.5).tolist())
        if rational_box(desc,locked):return desc
        basis*=.7
    return None


def map_material(M,desc,amount):
    if amount==0:return M,np.zeros(len(M),dtype=bool)
    if not 0.<amount<=1.:raise ValueError('invalid phase or line amplitude')
    axis,side,x0,y0=desc['label'];j,k=[i for i in range(3) if i!=axis]
    center=np.array([x0,y0]);A=np.asarray(desc['basis']);Ai=np.linalg.inv(A)
    shell=side*M[:,0,axis]/SCALE[axis]
    # At this box, the level root is at least R/|SCALE|>.19. Gamma<=.27
    # on the excluded inner portion, where the radial extension is the identity.
    idx=np.flatnonzero(shell>.05)
    chosen=np.zeros(len(M),dtype=bool)
    if not len(idx):return M,chosen
    coords=M[idx,0][:,[j,k]]/SCALE[[j,k]]/shell[idx,None]
    ids=idx[np.all(abs((coords-center)@Ai.T)<1.,axis=1)]
    if not len(ids):return M,chosen
    z=M[ids];a=side*z[:,:,axis]/SCALE[axis]
    uv=np.stack([prod(z[:,:,i]/SCALE[i],reciprocal(a)) for i in (j,k)],axis=-1)
    d=np.zeros_like(z);d[:,0,axis]=side*SCALE[axis]
    d[:,:,j]=SCALE[j]*uv[:,:,0];d[:,:,k]=SCALE[k]*uv[:,:,1]
    old=radial(d.transpose(2,0,1))
    gamma=prod(z[:,:,axis],reciprocal(old[:,:,axis]));cut=radial_cut(gamma)
    if np.all(cut==0):return M,chosen
    v=uv.copy();v[:,0]-=center;v=v@Ai.T
    factors=amount*np.asarray(desc['gain'])
    if np.min(factors)<=-1. or np.max(factors)>=27./16.:
        raise ValueError('chart loses its guaranteed positive slope')
    for i in (0,1):
        f=prod(v[:,:,i],positive_bump(v[:,:,i]))
        v[:,:,i]+=factors[i]*prod(cut,prod(f,positive_bump(v[:,:,1-i])))
    uv=v@A.T;uv[:,0]+=center
    d[:,:,j]=SCALE[j]*uv[:,:,0];d[:,:,k]=SCALE[k]*uv[:,:,1]
    new=radial(d.transpose(2,0,1))
    changed=ids[np.any(cut!=0.,axis=1)]
    chosen[changed]=True
    ans=M.copy()
    ans[changed]=np.stack([prod(gamma,new[:,:,i]) for i in range(3)],axis=-1)[np.any(cut!=0.,axis=1)]
    return ans,chosen


class Recharted(TimeBands):
    def __init__(self,*args):
        super().__init__(*args);self.changes=[]

    def rechart(self,M,t):
        used=np.zeros(len(M),dtype=bool);w=self.weights(t)
        for desc in self.changes:
            amount=float(desc['fraction'])*float(w[desc['node']])
            M,hit=map_material(M,desc,amount);used|=hit
        return M,used

    def field(self,setup,t,cached_parent=None,grad=False):
        M,_,_,_=setup
        value=super().field(setup,t,cached_parent,grad=False)
        Z,used=self.rechart(M,t);B=setup[3]
        if np.any(used):
            local=self.static(Z[used])
            value[used]=super().field(local,t,grad=False)
            if grad:
                B=B.copy();B[used]=local[3]
        if grad:return value,np.zeros((len(M),2,0,3)),B
        return value

    def shape_basis(self,setup,t):
        M,_,_,B=setup;Z,used=self.rechart(M,t)
        if np.any(used):
            B=B.copy();B[used]=self.static(Z[used])[3]
        return B
