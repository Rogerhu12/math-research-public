"""Discover a common first form while following each candidate's own elliptic branch.

This is a finite search constraint, not a proof of exact Gaussian curvature
or a continuous domain cover. It recomputes the initial actual second form
after every trial. No old reference-metric curvature mask is imported.
"""
import gc
import hashlib
from pathlib import Path

import numpy as np

KG_SEARCH_MIN=1e-10
DEBT_TOLERANCE=1e-10


def invariants(V,U,A,M,D):
    cross=np.cross(V,U)
    area=np.linalg.norm(cross,axis=-1)
    if np.any(area<=0) or not np.isfinite(area).all():
        raise ArithmeticError('singular actual initial surface in branch selection')
    normal=-cross/area[...,None]
    E=np.sum(V*V,axis=-1)
    F=np.sum(V*U,axis=-1)
    p=1/np.sqrt(E)
    q=-F*p/area
    r=1/(area*p)
    L=np.sum(normal*A,axis=-1)
    mixed=np.sum(normal*M,axis=-1)
    N=np.sum(normal*D,axis=-1)
    aa=p*p*L
    bb=p*(q*L+r*mixed)
    dd=q*q*L+2*q*r*mixed+r*r*N
    trace=aa+dd
    gap=np.hypot(aa-dd,2*bb)
    gaussian=aa*dd-bb*bb
    if not all(np.isfinite(x).all() for x in (trace,gap,gaussian)):
        raise ArithmeticError('nonfinite actual curvature in branch selection')
    return trace,gap,gaussian


def install(C,sliced):
    R=C.R
    source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    previous_geometry=R.geometry_ok
    previous_space=R.Space
    previous_grid=sliced.Grid
    previous_contacts=C.Contacts

    class Space(previous_space):
        def identity(self):
            return dict(super().identity(),discovery_own_curvature_branch_source=source)

    class Grid(previous_grid):
        def cone_reference(self,c):
            self.initial()
            with self.slice(0):
                frame=self.base[0]
                six=[frame[...,k,:]+self.apply(c,k)[0]
                     for k in (1,2,3,4,5)]
                trace,gap,gaussian=invariants(*six)
            sliced.discard(self.base)
            return dict(trace=trace,gap=gap,gaussian=gaussian,
                        sign=np.where(trace>=0,1.,-1.),
                        mask=gaussian>KG_SEARCH_MIN)

        def cone_debts(self,c,details=False):
            reference=self.cone_reference(c)
            mask,sign=reference['mask'],reference['sign']
            count=int(np.count_nonzero(mask))
            storage=np.full(self.point_shape,-np.inf) if details else None
            worst,smallest,location=-np.inf,np.inf,None
            times=self.h.copy()
            if count:
                for ih,phase in enumerate(times):
                    with self.slice(ih):
                        frame=self.base[0]
                        six=[frame[...,k,:]+self.apply(c,k)[0]
                             for k in (1,2,3,4,5)]
                        trace,gap,_=invariants(*six)
                        lower=.5*(sign*trace-gap)
                    sliced.discard(self.base)
                    debt=np.where(mask,-lower,-np.inf)
                    if details:
                        storage[ih]=debt
                    smallest=min(smallest,float(np.min(lower[mask])))
                    ix,iu=np.unravel_index(int(np.argmax(debt)),debt.shape)
                    if float(debt[ix,iu])>worst:
                        worst=float(debt[ix,iu])
                        chart,x=self.labels[ix]
                        location=dict(chart=int(chart),x=float(x),u=float(self.u[iu]),
                            h=float(phase),actual_initial_gaussian=float(reference['gaussian'][ix,iu]),
                            initial_sign=float(sign[ix,iu]),signed_minimum=float(lower[ix,iu]))
            result=dict(coorientation_max_debt=max(0.,worst) if count else 0.,
                coorientation_signed_minimum=smallest if count else None,
                coorientation_worst=location,coorientation_positive_material_points=count,
                coorientation_time_slices=len(times),gaussian_search_minimum=KG_SEARCH_MIN,
                discovery_coorientation_dynamic_initial=True,
                initial_curvature_from_actual_corrected_position=True,
                fixed_reference_curvature_mask=False,exact_reference_sign_certified=False,
                whole_continuous_proof=False)
            return (result,storage,reference) if details else result

        def evaluate(self,c,details=False):
            value=super().evaluate(c,details)
            if details:
                value[0].update(self.cone_debts(c))
            else:
                value.update(self.cone_debts(c))
            return value

    class Contacts(previous_contacts):
        def __init__(self,*args,**kwargs):
            super().__init__(*args,**kwargs)
            self.own_branch_fixture_done=False

        def add(self,candidate):
            super().add(candidate)
            before=len(self.walls)
            checks,observations=[],[]
            for ig,grid in enumerate(self.gs):
                observation,debt,reference=grid.cone_debts(candidate,True)
                observations.append(observation)
                for at in C.sites(grid,debt,-.003,per_chart=3):
                    if at[0]==0:
                        continue
                    _,ix,iu=at
                    sign=float(reference['sign'][ix,iu])
                    current=C.actual_six(grid,self.c,at)
                    trial=C.actual_six(grid,candidate,at)
                    values,directions=C.principal(trial)
                    signed=sign*values
                    for index in np.flatnonzero(signed<=np.min(signed)+1e-10):
                        cov,value,pq=C.curvature_covectors(current,directions[:,index],-sign)
                        row=C.coefficient_row(grid,at,cov)
                        key=('own-initial-elliptic-branch',ig,*at,sign,
                             *np.round(np.outer(pq,pq).ravel(),10))
                        # The active sign is locally constant while the actual
                        # initial Gaussian curvature is strictly positive.
                        # Its derivative is therefore zero. Every nonlinear
                        # trial recomputes both the mask and sign from F_0.
                        self.walls[key]=row,value
                        if not self.own_branch_fixture_done and len(checks)<6:
                            checks.append(self.check(grid,at,row,
                                lambda six,p=pq,sg=-sign:C.curvature_functional(six,p,sg)))
                del debt
                gc.collect()
            if checks:
                self.own_branch_fixture_done=True
            R.emit('actual-discovery-own-initial-branch-contacts',
                added_walls=len(self.walls)-before,differential_errors=checks,
                observations=observations,initial_surface_coefficients_free=True,
                whole_continuous_proof=False)

    def geometry_ok(space,rows,material):
        return previous_geometry(space,rows,material) and all(
            np.isfinite(row['coorientation_max_debt']) and
            row['coorientation_max_debt']<=DEBT_TOLERANCE for row in rows)

    R.Space=Space
    sliced.Grid=Grid
    R.B.Grid=Grid
    C.Contacts=Contacts
    R.geometry_ok=geometry_ok


def fixture(C,grid,c):
    actual=grid.cone_reference(c)
    zero=grid.cone_reference(np.zeros_like(c))
    maximum=0.
    checked=0
    for chart in range(6):
        indices=[i for i,(j,_) in enumerate(grid.labels) if j==chart]
        for k in range(3):
            ix=indices[(k*7+len(indices)//2)%len(indices)]
            iu=(chart*7+k*5+1)%len(grid.u)
            values,_=C.principal(C.actual_six(grid,c,(0,ix,iu)))
            checks=(abs(float(values.sum())-actual['trace'][ix,iu]),
                    abs(float(values.prod())-actual['gaussian'][ix,iu]),
                    abs(float(values[1]-values[0])-actual['gap'][ix,iu]))
            maximum=max(maximum,*checks)
            checked+=3
    changed=float(np.max(abs(actual['gaussian']-zero['gaussian'])))
    if maximum>2e-9 or changed<=1e-9:
        raise ArithmeticError(('actual initial-branch reference fixture',maximum,changed))
    return dict(field=C.R.sha(c),independent_eigenvalue_checks=checked,
        maximum_invariant_difference=maximum,
        nonzero_initial_gaussian_change=changed,
        positive_material_points=int(np.count_nonzero(actual['mask'])),
        observation=grid.cone_debts(c),
        initial_mask_recomputed_from_all_actual_time_controls=True,
        reference_mask_borrowed=False,whole_continuous_proof=False)
