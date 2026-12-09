"""Fit an intrinsically realizable comparison metric. Each candidate is the
induced metric of an explicit embedded circular torus, with an integer
marking, one latitude shift, and the measured area scale."""
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from complete_registered_tensor import Base,Controls,spatial
from registered_period_return import chart,mix
from canonical_joint_normal import material,report
from actual_coupled_area_physics import patches_at

def tensor(z,a,L,beta):
    f=(a*a-1)**2/(a*(a-np.cos(2*np.pi*(z@L[1]+beta)))**2)
    B=L.T@np.diag([1.,1/(a*a-1)])@L
    return f[:,None,None]*B

def flat_eig(G,a,L):
    B=L.T@np.diag([1.,1/(a*a-1)])@L
    inv=np.linalg.inv(B);tr=G[:,0]*inv[0,0]+2*G[:,1]*inv[1,0]+G[:,2]*inv[1,1]
    det=(G[:,0]*G[:,2]-G[:,1]**2)*(a*a-1) # |det(L)|=1
    high=(tr+np.sqrt(np.maximum(0,tr*tr-4*det)))/2
    return det/high,high

class Fit:
    def __init__(self,p):
        self.w=Base(p);r=np.load(p/'complete_three_component_common_field_and_positive_two_coordinate_registration_with_exact_terminal_anchor_elimination.npz')
        self.w.extra_scale=float(r['extra_physical_scale'])
        self.cs=Controls(self.w.at['anchors'],tuple(r['material_shape']),tuple(r['target_shape']),len(r['time']))
        self.mat=self.cs.fields(r['free_coefficients'])[0]
        f=np.load(p/'bounded_ambient_world_and_the_complete_common_tensor_after_registered_material_elimination.npz')
        self.tk,self.c=f['knots'],f['world'];self.spec=list(zip(*(f[k] for k in ('kind','center','direction','quadratic_axis','width','axis'))))
    def fields(self,ts,shape,offset):
        q=material(shape,offset);n=len(q);world=[];labels=[];ar=[]
        for t in ts:
            W=self.w.raw(float(t),q)*self.w.scale(t)
            W=patches_at(W,mix(t,self.tk,self.c),self.spec)
            T=W[:,1:3];density=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
            u,J0=chart(q,mix(t,self.w.f.tp,self.w.f.R));u=(u-mix(t,self.w.f.tp,self.w.f.offset))%1
            B,Bx,By=spatial(u,self.cs.shape);c=mix(t,self.cs.tem,self.mat);z=(u+B@c)%1
            J=(np.eye(2)+np.stack((Bx@c,By@c),axis=-1))@J0
            S=np.linalg.solve(J.transpose(0,2,1),T);G=S@S.transpose(0,2,1)
            pack=np.column_stack((G[:,0,0],G[:,0,1],G[:,1,1]))
            labels.append(z);world.append(pack);ar.append(density.mean())
        return np.array(labels),np.array(world),np.array(ar)

def coarse(z,G):
    # Bound the variation of each cosine over an entire latitude bin. The
    # retained candidates are re-evaluated at the actual material coordinates.
    z=z.reshape(-1,2);G=G.reshape(-1,3);nb=128;beta=np.arange(24)/24;out=[]
    v=np.indices((5,5)).reshape(2,-1).T-2;v=[w for w in v if tuple(w)>tuple(-w)]
    for f in v:
        bins=(np.floor((z@f%1)*nb).astype(int))%nb
        ix=np.argsort(bins);keys,start=np.unique(bins[ix],return_index=True)
        cos=np.cos(2*np.pi*((keys[:,None]+.5)/nb+beta))
        for e in v:
            if abs(round(np.linalg.det(np.vstack((e,f)))))!=1:continue
            L=np.vstack((e,f))
            for a in np.linspace(1.5,4.,21):
                lo,hi=flat_eig(G,a,L);ll=np.minimum.reduceat(lo[ix],start);hh=np.maximum.reduceat(hi[ix],start)
                c=a/(a*a-1)**2
                top=(hh[:,None]*c*(a-np.maximum(-1,cos-np.pi/nb))**2).max(axis=0)
                low=(ll[:,None]*c*(a-np.minimum(1,cos+np.pi/nb))**2).min(axis=0)
                fit=np.maximum(1-low,top-1);j=np.argmin(fit)
                out.append((float(fit[j]),float(a),float(beta[j]),L.copy()))
    return sorted(out,key=lambda k:k[0])

def full(z,G,a,b,L):
    z=z.reshape(-1,2);G=G.reshape(-1,3)
    f=a*(a-np.cos(2*np.pi*(z@L[1]+b)))**2/(a*a-1)**2
    lo,hi=flat_eig(G,a,L);low=float(np.min(lo*f));top=float(np.max(hi*f))
    return float(max(1-low,top-1)),low,top

def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);w=Fit(p)
    ts=np.unique(np.r_[0,1,np.linspace(0,1,13),(np.arange(17)+.519)/17])
    z,G,A=w.fields(ts,(37,43),.681);unit=G/A[:,None,None]
    candidates=coarse(z,unit);keep=[];seen=set()
    for val,a,b,L in candidates:
        key=tuple(L.ravel())
        if key in seen:continue
        seen.add(key)
        def fun(x):return full(z,unit,x[0],x[1],L)[0] if 1.5<=x[0]<=4 else 1e4+abs(x[0])
        sol=minimize(fun,[a,b],method='Nelder-Mead',options=dict(maxiter=130,xatol=5e-7,fatol=3e-7))
        keep.append((float(sol.x[0]),float(sol.x[1]%1),L))
        if len(keep)>=5:break
    t=np.unique(np.r_[0,1,(np.arange(47)+.281)/47])
    zz,GG,AA=w.fields(t,(53,59),.396);real=GG/AA[:,None,None]
    cases=[]
    for a,b,L in keep:
        bare=full(zz,GG/AA[0],a,b,L);cert=full(zz,real,a,b,L)
        unit_radius=np.sqrt(AA[0]/(4*np.pi**2*a));r=unit_radius*min(1.,a-1);diam=2*unit_radius*(a+1)
        cases.append(dict(aspect=a,latitude=b,marking=L.tolist(),work=full(z,unit,a,b,L),independent_equal_area=cert,
           independent_unchanged_world=bare,actual_reference_area=AA[0],round_torus_minor=unit_radius,round_torus_diameter=diam,
           round_torus_tube=r,strict_aspect_only_tube_to_diameter=min(1.,a-1)/(2*(a+1)),sufficient_radius_comparison=r/.2632816509409))
    best=min(cases,key=lambda v:v['independent_equal_area'][0])
    np.savez_compressed(out/'full_three_grams_and_registered_coordinates_on_the_area_compared_four_step_torus_for_realizable_metric_design.npz',
        coord=zz,gram=GG,area=AA,time=t,best_aspect=best['aspect'],best_latitude=best['latitude'],best_mark=best['marking'])
    ans=dict(families=cases,best=best,finite_integral_mark_search='both rows primitive inside [-2,2]^2; orientation signs equivalent',
      independent_stations=len(t)*len(zz[0]),definition='exact analytic metric of a ring torus; exact physical normalized area and sampled quadrature are distinguished')
    report(out,'explicit_closed_embedded_ring_torus_targets_on_the_four_step_complete_registered_world.json',ans)
    print('actual embedded ring tori as realizable comparison tensors',ans,flush=True)
if __name__=='__main__':main()
