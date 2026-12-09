"""Invert the actual material map and price its full orbitwise Chebyshev matrix at each radius."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import r940_bend_the_actual_high_excess_annulus_at_finite_amplitude_and_fit_all_three_metric_entries_on_its_world as core
import r940_continue_the_actual_finite_high_excess_annulus_with_a_free_pose_and_its_own_diameter as free
from r940_release_both_material_coordinates_of_the_actual_77th_outward_world_at_its_frozen_metric import Layer,metric_profile


class FastProfile(core.FrozenProfile):
    def data(self,r):
        if hasattr(self,'last') and np.array_equal(self.last[0],r):return self.last[1]
        obj=np.asarray(r);shape=obj.shape;v=obj.reshape(-1)
        idx=np.clip(np.searchsorted(self.r,v,side='right')-1,0,len(self.r)-1)
        low=self.r[idx];height=self.z[idx].copy()
        for w,x in zip(self.weights,self.nodes):
            q=low+x*(v-low)
            nu,_=metric_profile(self.true,q,raw=True)
            height-=w*(v-low)*nu/np.sqrt(1-nu*nu)
        nu,dn=metric_profile(self.true,v,raw=True);E=1/(1-nu*nu)
        z=np.stack((height,-nu*np.sqrt(E),-dn*E**1.5),axis=1).reshape(shape+(3,))
        self.last=(obj.copy(),z);return z


def inverse(layer,co,R,T):
    f,g=np.split(co,2)
    t=T.copy();r=R.copy()
    for _ in range(12):
        v,_,dv=layer.field(R,t,g,True)
        dt=(T-t-v)/(1+dv);t+=dt
        if abs(dt).max()<1.e-13:break
    for _ in range(12):
        v,dv,_=layer.field(r,t,f,False)
        dr=(R-r-v)/(1+dv);r+=dr
        if abs(dr).max()<1.e-13:break
    return r,t


def center(G,tol):
    angles=np.pi*np.arange(20)/20;v=np.stack((np.cos(angles),np.sin(angles)),axis=1)
    val,U=np.linalg.eigh(G);iv=(U*val[:,None,:]**-.5)@U.transpose(0,2,1)
    objective=[0,0,0,1]
    for n in range(25):
        a=np.einsum('qi,nij,qj->qn',v,G,v);lo=a.min(axis=1);hi=a.max(axis=1)
        P=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1)
        mat=np.vstack((np.c_[-P,-hi],np.c_[P,-lo]))
        sol=linprog(objective,A_ub=mat,b_ub=np.r_[-hi,lo],bounds=[(None,None)]*3+[(0,1)],
                    method='highs',options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
        if not sol.success:raise ArithmeticError(sol.message)
        a,b,c,e=sol.x;X=np.array([[a,b],[b,c]])
        lam,W=np.linalg.eigh(iv@X@iv)
        worst=max(1-lam[:,0].min(),lam[:,1].max()-1)
        if worst<=e+tol:return e,worst,X/(1-e*e),n+1
        imin=lam[:,0].argmin();imax=lam[:,1].argmax()
        new=np.stack((iv[imin]@W[imin,:,0],iv[imax]@W[imax,:,1]))
        v=np.vstack((v,new/np.linalg.norm(new,axis=1)[:,None]))
    raise ArithmeticError('orbit exchange did not close')


def main():
    cfgp,refp,wp,chartp,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgp.read_text());out.mkdir(exist_ok=True)
    for pp,k in [(wp,'world_sha'),(chartp,'chart_sha')]:
        if hashlib.sha256(pp.read_bytes()).hexdigest()!=cfg[k]:raise ValueError(k)
    ref=FastProfile(refp,cfg['reference_parameters']);raw=np.load(wp)
    sd=np.load(chartp);layer=Layer(len(sd['knot'])-7,int(sd['modes']));layers=sd['layers']
    rings=np.unique(np.r_[np.linspace(.02,1,cfg['radial']),ref.true.breakpoints,
                       np.linspace(.42,.60,26)])
    rings=rings[rings>=.02]
    M=cfg['angles'];R=np.repeat(rings,M);T=np.tile(np.arange(M)*2*np.pi/M,len(rings))
    r,t=R.copy(),T.copy()
    for step in reversed(layers):r,t=inverse(layer,step,r,t)
    rr,tt=r.copy(),t.copy();J=np.tile(np.eye(2),(len(r),1,1))
    for step in layers:rr,tt,J=layer.apply(rr,tt,J,step)
    inv_err=max(abs(rr-R).max(),abs(tt-T).max())
    if inv_err>1.e-10:raise ArithmeticError('true inverse composition')
    # Use the two actual position banks on the same nonuniform source coordinates.
    w=free.World(ref,r,t,cfg);F=w.evaluate(raw['pose'],raw['coefficients'])
    if 'base_coefficients' in raw:
        old=core.make_columns(ref,r,t,16,6)
        F+=core.delta(F,old,raw['base_coefficients'])
    D=np.linalg.inv(J);V=np.einsum('nki,nkj->nij',D,F[:,1:3,:])
    ss=np.stack((np.sqrt(metric_profile(ref.true,R)[0]),R),axis=1)
    V/=ss[:,:,None];G=V@V.transpose(0,2,1)
    lam=np.linalg.eigvalsh(G);before=max(lam[:,1].max()-1,1-lam[:,0].min())
    low=[];high=[];cent=[];niter=[]
    for block in G.reshape(len(rings),M,2,2):
        e,h,S,n=center(block,cfg['tol'])
        low.append(e);high.append(h);cent.append(S);niter.append(n)
    bad=np.argmax(high)
    print('FULL_TANGENT_ORBIT_CHEBYSHEV',len(rings),M,inv_err,'frozen',before,
          'orbit interval',max(low),max(high),'worst radius',rings[bad],
          'median',np.median(high),'maximum cuts',max(niter),flush=True)
    np.savez_compressed(out/'full-orbit-center-diagnostic-on-the-registered-physical-world.npz',
                        rings=rings,relative_center=cent,lower=low,upper=high,world=cfg['world_sha'],chart=cfg['chart_sha'])
if __name__=='__main__':
    main()
