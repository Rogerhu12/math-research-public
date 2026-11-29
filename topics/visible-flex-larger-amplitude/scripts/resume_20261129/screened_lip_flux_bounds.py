"""Complementary whole-annulus flux spaces and finite primal-dual response comparisons."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve,eigh
from harmonic_lip_coordinates import Basis,TAU
from screened_lip_energy import energy_matrix,mass_matrix,traces,sym,integrated

def fluxes(b,x,q,screened):
    p=b.matrix(x,q);px=b.matrix(x,q,1);pq=b.matrix(x,q,0,1)
    if screened:
        z=np.zeros_like(p)
        v=np.stack((np.column_stack((p,z)),np.column_stack((z,p))),axis=1)
        return v,np.column_stack((px,pq))
    c=np.ones(len(x));zero=np.zeros(len(x))
    v=np.stack((np.column_stack((c,pq[:,1:])),np.column_stack((zero,-px[:,1:]))),axis=1)
    return v,None

class Flux:
    def __init__(self,grid,n,k,tr):
        self.grid=grid;b=Basis(n,k,"velocity");self.data={}
        for screened in {s>0 for s in grid.mu}:
            v,div=fluxes(b,grid.x.ravel(),grid.q.ravel(),screened)
            count=2*(tr+k)+7
            psi=TAU*np.arange(count)/count
            def rim(l):
                x=np.full(count,float(l));val,_,_=traces(x,psi,tr,screened)
                P,_=fluxes(b,x,psi,screened)
                return TAU/count*P[:,0].T@val
            self.data[screened]=v,div,rim(1)-rim(0)

    def lower(self,A,volume,s):
        g=self.grid;p,div,B=self.data[s>0]
        cost=energy_matrix(p,p,integrated(np.linalg.inv(A),g.w))
        if s:cost+=mass_matrix(div,div,g.w/(s*volume))
        cf=cho_factor(sym(cost),check_finite=False)
        W=g.flat[s];t=B@W.T
        return sym(t.T@cho_solve(cf,t,check_finite=False))

def eig_max(A):return float(np.linalg.eigvalsh(sym(A))[-1])
def eig_min(A):return float(np.linalg.eigvalsh(sym(A))[0])
def op(A):return max(eig_max(A),-eig_min(A))

def compare(now,initial,lower_t,lower_0,eps=1.e-6):
    by={}
    for (s,_,_,U),(_,_,_,U0) in zip(now.packets,initial.packets):
        L,L0=lower_t[s],lower_0[s]
        d=np.sqrt((1+eps)/(1-eps));c=1/d if s==0 else 1-eps
        largest=lambda left,right:float(eigh(left,right,eigvals_only=True,subset_by_index=[len(right)-1,len(right)-1],check_finite=False)[0])
        r1=max(1.,largest(L,U0));r0=max(1.,largest(L0,U))
        distortion=lambda r:(1-1/r**2)/(1+1/r**2)
        lower=max(distortion(r1),distortion(r0) if s==0 else 1-1/r0)
        by[str(s)]=dict(trace_count=len(U),finite_primal_change_norm=op(U-U0),
             finite_dual_change_norm=op(L-L0),finite_current_primal_dual_gap=op(U-L),
             finite_initial_primal_dual_gap=op(U0-L0),finite_current_minimum_gap=eig_min(U-L),
             finite_upper_excess_at_tolerance=eig_max(L-d*U0),
             finite_lower_excess_at_tolerance=eig_max(c*L0-U),
             finite_implied_relative_metric_floor=lower)
    return dict(zero_screening_derivative_change=op(now.mass_response-initial.mass_response),volume_ratio=float(now.area/initial.area),relative_area_excess=abs(now.area/initial.area-1.),
            screened=by,continuum_quadrature_enclosure=None)

def compare_registration(a,b,la,lb):
    out={}
    for (s,_,_,Ea),(_,_,_,Eb) in zip(a.packets,b.packets):
        out[str(s)]=dict(primal_change=op(Ea-Eb),dual_change=op(la[s]-lb[s]),
                finite_opposite_bracket_excess=max(eig_max(la[s]-Eb),eig_max(lb[s]-Ea)))
    return dict(relative_area_difference=float(abs(a.area/b.area-1)),zero_screening_derivative_change=op(a.mass_response-b.mass_response),forms=out)

def first_derivative_bounds(state,lower):
    grid=state.grid;E={s:e for s,_,_,e in state.packets}
    def complete_zero(A):
        tmp=np.zeros_like(state.mass_response);tmp[:-1,:-1]=A
        return grid.flat_mass@tmp@grid.flat_mass.T
    u0=complete_zero(E[0.]);l0=complete_zero(lower[0.])
    lam=np.pi**2*np.min(np.linalg.eigvalsh(state.A)[:,0])/np.max(state.vol)
    details={}
    for s,D in grid.mass_loads.items():
        low=(D.T@lower[s]@D-u0)/s
        high=(1+s/lam)*(D.T@E[s]@D-l0)/s
        details[str(s)]=dict(finite_upper_minus_lower_size=op(high-low),
             finite_direct_mass_above_upper=eig_max(state.mass_response-high),
             finite_direct_mass_below_lower=eig_max(low-state.mass_response))
    return dict(finite_dirichlet_eigenvalue_lower_expression=float(lam),
           maximum_direct_zero_screening_derivative_eigenvalue=eig_max(state.mass_response),
           same_actual_marked_load_basis=details,certified_continuum_eigenvalue_lower=None)
