"""Physical regression for a common-inward torus position step near three active integral walls."""
from pathlib import Path
from types import SimpleNamespace
import importlib.util
import json
import numpy as np
from scipy.optimize import linprog

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("torus_peak_inward_fixture",HERE/"3f95_short_toroidal_peak_stress.py")
peak=importlib.util.module_from_spec(spec)
spec.loader.exec_module(peak)


def main():
    length=1.47
    p=SimpleNamespace(port=SimpleNamespace(length=length,center=.6),frozen=lambda t:np.ones((len(t),2)))
    shape=(175,278)
    co=np.zeros(shape)
    co[:,0]=.003*np.sin(np.pi*np.arange(1,176)/176)**4
    direction=-co
    def field(_,t,u):
        z=np.zeros((len(t),len(u)))
        pack=lambda a,b,c:np.stack(np.broadcast_arrays(z+a,z+b,z+c),axis=-1)
        bare=[pack(1,0,length*t[:,None]),pack(0,0,1),pack(0,1,0),pack(0,0,0),pack(0,0,0),pack(-1,0,0)]
        delta=peak.X.eval_delta(co,length,t,u)
        return [v+delta[k] for v,k in zip(bare,peak.A.K,strict=True)]
    peak.X.field=field
    inv=peak.wall.Invariants(p,shape)
    zero=np.zeros(shape)
    base,jac=inv.values(zero,direction[...,None])
    hard=np.maximum(1.e-6,abs(base))
    if np.min(abs(base))<1e-5:raise ArithmeticError("Fixture needs all three actual integral walls")
    h=.0001
    fd=(inv.values(h*direction)-inv.values(-h*direction))/(2*h)
    error=float(np.max(abs(fd-jac[:,0])))
    if error>2e-8:raise ArithmeticError(("Physical integral derivative",error))
    t=np.linspace(0.,1.,257);u=np.array([.31])
    jets=field(p,t,u);d=peak.X.eval_delta(direction,length,t,u);g=p.frozen(t)
    current=peak.spec(jets[1],jets[2],g)
    peak0=max(float(np.max(q[0])) for q in current)
    plans=[];rhs=[]
    for values,v,w in current:
        j=peak.X.dot(v,d[1,0])+peak.X.dot(w,d[0,1])
        plans.append(np.column_stack((j.ravel()/peak0,-np.ones(values.size))))
        rhs.append(-values.ravel()/peak0)
    for sign in (1.,-1.):
        plans.append(np.column_stack((sign*jac[:,0]/hard,np.zeros(3))))
        rhs.append(1.-sign*base/hard)
    walls,limits=peak.inward_planes(base,jac,hard)
    plans.append(walls);rhs.append(limits)
    result=linprog([0.,1.],A_ub=np.vstack(plans),b_ub=np.concatenate(rhs),
                   bounds=[(0.,.75),(0.,None)],method="highs")
    if not result.success:raise ArithmeticError(result.message)
    value,epigraph=map(float,result.x)
    after=inv.values(value*direction)
    after_tabs=peak.spec(jets[1]+value*d[1,0],jets[2]+value*d[0,1],g)
    peak1=max(float(np.max(q[0])) for q in after_tabs)
    if not (value>.1 and epigraph<.95 and np.all(abs(after)<hard) and peak1<.9*peak0):
        raise ArithmeticError(("No true common progress",value,epigraph,base,after,peak0,peak1))
    frozen,frhs=peak.inward_planes(base,np.zeros_like(jac),hard)
    fixed=linprog([0.,1.],A_ub=frozen,b_ub=frhs,bounds=[(0.,1.),(0.,None)],method="highs")
    if not fixed.success or fixed.fun<1.-1e-11:raise ArithmeticError("A frozen active integral reported progress")
    inactive,unused=peak.inward_planes(base*0.,jac,hard)
    if inactive.shape!=(0,2) or unused.size:raise ArithmeticError("Inactive hard walls acquired a progress constraint")
    # Test the reported locations against three real failing geometric gates.
    # Moving the cylinder down changes only its Cartesian position.
    tt=np.linspace(0.,1.,19);uu=np.array([0.,.31,.47])
    j0=dict(zip(peak.A.K,field(p,tt,uu),strict=True))
    j0[0,0]=j0[0,0].copy();j0[0,0][...,2]-=.2
    trial=SimpleNamespace(t=tt,u=uu,g=p.frozen(tt),p=p,vals=lambda c,keys:{k:j0[k] for k in keys})
    localized=peak.failed_geometry(trial,zero,.5)
    if not {"upper_half_height","low_return_clearance","curvature_limit"}<=localized.keys():
        raise ArithmeticError(("Missing real geometric failures",localized))
    if abs(localized["upper_half_height"]["excess"]-.2)>1e-12 or localized["upper_half_height"]["at"][0]!=0.:
        raise ArithmeticError(("The genuine blocking material point was not located",localized))
    print(json.dumps(dict(stage="true_nonlinear_common_inward_position_fixture",physical_shape=list(shape),localized=localized,
        quadrature=[257,145],old=base.tolist(),selected=after.tolist(),maximum_before=peak0,maximum_after=peak1,
        epigraph=epigraph,physical_step=value,fd_error=error,unchangeable_epigraph=float(fixed.fun))),flush=True)


if __name__=="__main__":main()
