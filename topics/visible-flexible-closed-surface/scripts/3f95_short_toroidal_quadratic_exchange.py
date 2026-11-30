"""Price nonlinear positive stretch and a conservative negative stretch on the actual torus grids."""
import numpy as np
from scipy.optimize import linprog


def dot(a,b):
    return np.einsum("...i,...i->...",a,b,optimize=True)


def high(x,y,z):
    return .5*(x+z)+np.hypot(.5*(x-z),y)


class OriginalGrid:
    def __init__(self,mesh,c,scale):
        self.mesh,self.c,self.scale=mesh,c,scale
        if not np.isfinite(scale) or scale<=0:raise ValueError("Positive physical parent scale required")
        self.e=np.sqrt(mesh.g[:,0,None])
        self.g=np.sqrt(mesh.g[:,1,None])
        j=mesh.vals(c,[(1,0),(0,1)])
        self.v=j[1,0]/self.e[:,:,None]
        self.u=j[0,1]/self.g[:,:,None]
        self.base=(dot(self.v,self.v)-1,dot(self.v,self.u),dot(self.u,self.u)-1)

    def priced(self,delta,z,dirs,scales):
        m=self.mesh;v,u=self.v,self.u
        velocity=[]
        for key,root in (((1,0),self.e),((0,1),self.g)):
            r,a=m.fac[key]
            velocity.append(np.einsum("tk,uik->tui",r@delta,a,optimize=True)/root[:,:,None])
        dv,du=velocity
        linear=(2*dot(v,dv),dot(v,du)+dot(u,dv),2*dot(u,du))
        quad=(dot(dv,dv),dot(dv,du),dot(du,du))
        curves=[];cuts=[]
        for unit in scales:
            b=[x+unit*y for x,y in zip(self.base,linear)]
            q=[x+unit*unit*y for x,y in zip(b,quad)]
            pos=high(*q);neg=high(*[-x for x in b])
            curves.append(float(max(pos.max(),neg.max())/self.scale))
            if unit!=1.:continue
            for sign,M,eig,V,U in ((1,q,pos,v+dv,u+du),(-1,b,neg,v,u)):
                # The derivative of the affine negative branch uses the parent tangents.
                # One winning site in each radial group limits memory and includes the global winner.
                for subset in np.array_split(np.arange(len(m.t)),min(8,len(m.t))):
                    winner=np.unravel_index(np.argmax(eig[subset]),(len(subset),len(m.u)))
                    i,j=int(subset[winner[0]]),int(winner[1])
                    angle=.5*np.arctan2(sign*2*M[1][i,j],sign*(M[0][i,j]-M[2][i,j]))
                    a,d=np.cos(angle),np.sin(angle)
                    w=V[i,j]*a+U[i,j]*d
                    slope=np.zeros(len(z))
                    for key,vec in (((1,0),2*sign*a*w/self.e[i,0]),((0,1),2*sign*d*w/self.g[i,0])):
                        r,ang=m.fac[key]
                        slab=np.einsum("r,rcd->cd",r[i],dirs,optimize=True)
                        slope+=(vec@ang[j])@slab
                    value=eig[i,j]/self.scale
                    slope/=self.scale
                    intercept=value-slope@z
                    cuts.append((slope,float(intercept),float(value),m.name,i,j,sign))
        if not np.all(np.isfinite(curves)):raise ArithmeticError("Nonfinite physical spectral enclosure")
        return curves,cuts


def solve(grids,c,dirs,obs,mat,rhs,trust,emit,rounds=5):
    k=dirs.shape[-1]
    grid=[OriginalGrid(m,c,old[0]) for m,old in zip(grids,obs,strict=True)]
    objective=np.r_[np.zeros(k),1.]
    bounds=[(-trust,trust)]*k+[(0.,None)]
    scales=(1.,.5,.25,.125,.0625,.03125)
    incumbent=np.zeros(k);upper=1.;records=[]
    original=None;lower=0.
    for it in range(rounds):
        result=linprog(objective,A_ub=mat,b_ub=rhs,bounds=bounds,method="highs")
        if not result.success:raise ArithmeticError(("Zero displacements must remain feasible",result.message))
        if original is None:original=result
        z=result.x[:k];lower=result.fun
        delta=np.einsum("rcd,d->rc",dirs,z,optimize=True)
        curves=[];cuts=[]
        for g in grid:
            vals,extra=g.priced(delta,z,dirs,scales)
            curves.append(vals)
            cuts.extend(q for q in extra if q[2]>lower+2e-7)
        actual=np.max(curves,axis=0)
        j=int(actual.argmin())
        if actual[j]<upper:
            incumbent=scales[j]*z;upper=float(actual[j])
        records.append(dict(round=it,lower=float(lower),unit_upper=float(actual[0]),best_upper=upper,
                            active_cuts=len(cuts),highest_cut=max((q[2] for q in cuts),default=None)))
        if upper-lower<3e-6 or not cuts:break
        # All earlier directions and all their original parent intercepts remain in the LP.
        mat=np.vstack((mat,np.stack([np.r_[q[0],-1.] for q in cuts])))
        rhs=np.r_[rhs,[-q[1] for q in cuts]]
    fallback=upper>=1.
    emit("physical_seven_grid_quadratic_exchange",history=records,returned_original=fallback,returned_upper=upper)
    if fallback:return original
    original.x=np.r_[incumbent,upper];original.fun=upper
    return original


def fixture():
    # A genuine Cartesian patch P=(1.2s,u,0), with affine displacement dP=s(-.3,0,1).
    # Its largest stretch is exactly .44-.72z+1.09z² in the neighborhood of its minimum.
    class Mesh:
        name="physical-affine-patch"
        t=np.array([.2,.7]);u=np.array([.1,.4,.9])
        g=np.ones((2,2))
        fac={(1,0):(np.ones((2,1)),np.tile(np.array([-.3,0.,1.])[None,:,None],(3,1,1))),
             (0,1):(np.array([[.2],[.7]]),np.zeros((3,3,1)))}
        def vals(self,c,keys):
            v=np.array([1.2,0.,0.]);u=np.array([0.,1.,0.])
            return {key:np.broadcast_to(x,(2,3,3)) for key,x in zip(keys,(v,u),strict=True)}
    mesh=Mesh();c=np.zeros((1,1));dirs=np.ones((1,1,1))
    score=.44
    mat=np.array([[-.72/score,-1.],[.72/score,-1.],[0.,-1.]])
    rhs=np.array([-1.,1.,0.])
    hist=[]
    result=solve([mesh],c,dirs,[[score]],mat,rhs,1.,lambda s,**q:hist.append(q),rounds=13)
    z=float(result.x[0]);exact=.44-.72*z+1.09*z*z;minimum=.44-.72**2/(4*1.09)
    if abs(exact-minimum)>3e-6 or abs(result.fun*score-exact)>1e-13 or len(hist[0]["history"])<2:
        raise ArithmeticError(("Wrong true nonlinear physical minimizer",z,exact,minimum,hist))
    import json
    print(json.dumps(dict(stage="physical_quadratic_signed_exchange_fixture",z=z,physical=exact,
                          explicit_minimum=minimum,retained_rounds=len(hist[0]["history"])),separators=(",",":")))


if __name__=="__main__":fixture()
