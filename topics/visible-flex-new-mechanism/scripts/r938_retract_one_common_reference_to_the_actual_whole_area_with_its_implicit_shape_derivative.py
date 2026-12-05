"""Construction-only whole-area retraction and exact implicit joint Jacobian.
All grids see one actual reference. Retraction changes that reference during
construction; it is disabled when a later candidate is frozen for refinement.
"""
import numpy as np
from scipy.optimize import brentq
from scipy.sparse.linalg import LinearOperator

TAU=2*np.pi

class WholeAreaConstraint:
    def __init__(self,model,grids,labels,reference,c):
        self.model=model;self.grids=grids;self.labels=labels;self.reference=reference;self.c=c
        self.nc=model.nshape;self.nd=labels.size;self.size=self.nc+self.nd+3*model.ng
        self.cap_area=2*np.pi*c['hard_radius']**2
        self.world_weights=[]
        for grid in grids:
            q=np.asarray(grid.q);d=np.diff(q);w=np.zeros(len(q))
            w[:-1]+=d/2;w[1:]+=d/2
            if q[0]!=0 or q[-1]!=1 or np.any(d<=0):raise ArithmeticError('Incomplete area grid')
            self.world_weights.append(np.repeat(w*TAU/len(grid.u),len(grid.u)))
        breaks=np.unique(np.r_[0.,1.,c['hard_coordinate_width'],1-c['hard_coordinate_width'],
            reference.sp.t,np.linspace(0,1,c['area_reference_panels']+1),
            c['chart_radius_station'],1-c['chart_radius_station'],.5])
        z,w=np.polynomial.legendre.leggauss(c['area_gauss_order'])
        left=breaks[:-1];right=breaks[1:]
        q=((left[:,None]+right[:,None])/2+(right-left)[:,None]*z/2).ravel()
        qw=((right-left)[:,None]*w/2).ravel()
        R=reference.evaluate(q,np.zeros((model.ng,3)))
        self.B=R['B'][0];self.ref_weights=TAU*qw*R['lam']*R['p']
        self.mode=np.zeros((model.ng,3));self.mode[:,:2]=.5
        self.mode_vector=np.r_[np.zeros(self.nc+self.nd),self.mode.ravel()]
        self.H=self.B.sum(axis=1)
        if self.H.min()<-1e-12 or self.H.max()<=0:raise ArithmeticError('Invalid supported area mode')
        self.area_limit=(107*np.pi/75)*c['diameter_limit']**2/(1-c['target_metric_epsilon'])
        self.last_retraction=None

    def world(self,x,gradient=False):
        C=x[:self.nc].reshape(self.model.nr,1,3);areas=[];derivative=np.zeros(self.nc)
        for grid,w in zip(self.grids,self.world_weights):
            W=grid.W0+grid.geometry(C);cross=np.cross(W[1],W[2]);a=np.linalg.norm(cross,axis=1)
            if not np.all(np.isfinite(a)) or a.min()<=0:raise ArithmeticError('Actual area is singular')
            areas.append(self.cap_area+float(w@a))
            if gradient:
                N=cross/a[:,None];A=np.zeros_like(W)
                A[1]=w[:,None]*np.cross(W[2],N);A[2]=w[:,None]*np.cross(N,W[1])
                derivative+=grid.geometry_adjoint(A).ravel()/len(self.grids)
        return float(np.mean(areas)),areas,derivative

    def reference_area(self,G,gradient=False):
        e=np.exp(self.B@(G[:,0]+G[:,1]));mass=self.ref_weights*e
        area=self.cap_area+float(np.sum(mass));grad=np.zeros_like(G)
        if gradient:
            q=self.B.T@mass;grad[:,0]=q;grad[:,1]=q
        return area,grad

    def retract(self,x):
        y=np.asarray(x,dtype=float).copy();target,areas,unused=self.world(y)
        G=y[self.nc+self.nd:].reshape(self.model.ng,3)
        base=np.exp(self.B@(G[:,0]+G[:,1]));mass=self.ref_weights*base
        def f(t):return self.cap_area+float(np.sum(mass*np.exp(t*self.H)))-target
        initial=f(0.)
        if abs(initial)<=self.c['area_retraction_tolerance']*max(1.,target):shift=0.
        else:
            lo=-1.;hi=1.
            for unused in range(7):
                if f(lo)<=0<=f(hi):break
                lo*=2;hi*=2
            else:raise ArithmeticError('No supported reference area root')
            shift=float(brentq(f,lo,hi,xtol=5e-14,rtol=1e-14))
        G+=shift*self.mode
        actual,unused=self.reference_area(G)
        if abs(actual-target)>self.c['area_retraction_tolerance']*max(1.,target):
            raise ArithmeticError('The scalar area root did not close')
        record=dict(reference_area_before=target+initial,reference_area_after=actual,
            physical_area_mean=target,physical_area_by_layout=areas,
            selected_common_area_shift=shift,relative_area_mismatch=(actual-target)/target,
            same_reference_used_for_all_layouts=True,construction_changes_reference=True)
        self.last_retraction=record
        return y,record

    def differential(self,x):
        target,areas,dworld=self.world(x,True)
        G=x[self.nc+self.nd:].reshape(self.model.ng,3)
        ag,dg=self.reference_area(G,True)
        denom=float(np.sum(dg*self.mode))
        if denom<=0 or not np.isfinite(denom):raise ArithmeticError('Degenerate scalar area derivative')
        w=np.r_[dworld,np.zeros(self.nd),-dg.ravel()]
        v=w/denom;m=self.mode_vector
        if abs(float(v@m)+1)>2e-12:raise ArithmeticError('Area projection algebra failed')
        return m,v,dict(reference_area=ag,physical_area_mean=target,
            physical_area_by_layout=areas,relative_area_mismatch=(ag-target)/target,
            necessary_reference_area_ceiling=self.area_limit,
            area_mode_derivative=denom),dworld

    def project_direction(self,x,direction):
        m,v,unused,unused2=self.differential(x)
        d=np.asarray(direction).reshape(-1)
        return d+m*float(v@d)

    def read(self,x):
        physical,areas,unused=self.world(x)
        G=x[self.nc+self.nd:].reshape(self.model.ng,3);ag,unused=self.reference_area(G)
        return dict(reference_area=ag,physical_area_mean=physical,physical_area_by_layout=areas,
            relative_area_mismatch=(ag-physical)/physical,
            necessary_reference_area_ceiling=self.area_limit,
            numerical_quadrature_not_an_interval_certificate=True)


class JointWholeLayouts:
    def __init__(self,objectives):
        self.objectives=objectives;self.primary=objectives[0];self.scale=1/np.sqrt(len(objectives))
        self.cache=None
    def __getattr__(self,key):return getattr(self.primary,key)
    def prepare(self,x):
        if self.cache is not None and np.array_equal(x,self.cache['x']):return self.cache
        states=[o.prepare(x) for o in self.objectives]
        z=dict(states[0]);z['residual']=self.scale*np.concatenate([a['residual'] for a in states])
        z['whole_layout_states']=states;z['x']=x.copy();self.cache=z;return z
    def fun(self,x):return self.prepare(x)['residual']
    def jac(self,x):
        matrices=[o.jac(x) for o in self.objectives]
        lengths=[J.shape[0] for J in matrices];ends=np.cumsum([0]+lengths)
        def mv(v):return self.scale*np.concatenate([J@v for J in matrices])
        def rmv(v):
            return self.scale*sum((J.rmatvec(v[a:b]) for J,a,b in zip(matrices,ends[:-1],ends[1:])),
                np.zeros(matrices[0].shape[1]))
        return LinearOperator((int(ends[-1]),matrices[0].shape[1]),matvec=mv,rmatvec=rmv,dtype=float)
    def summary(self,x):
        rows=[o.summary(x) for o in self.objectives]
        largest=max(range(len(rows)),key=lambda j:rows[j]['maximum_relative_metric_error'])
        z=dict(rows[largest])
        for key in ('maximum_relative_metric_error','maximum_principal_curvature',
            'maximum_actual_reference_gauss_error','maximum_reference_gauss','maximum_real_world_displacement'):
            z[key]=max(a[key] for a in rows)
        z['minimum_material_jacobian']=min(a['minimum_material_jacobian'] for a in rows)
        z['metric_eigenvalue_range']=[min(a['metric_eigenvalue_range'][0] for a in rows),
            max(a['metric_eigenvalue_range'][1] for a in rows)]
        z['joint_whole_layout_reads']=[dict(points=o.grid.n,
            maximum_relative_metric_error=a['maximum_relative_metric_error'],
            metric_eigenvalue_range=a['metric_eigenvalue_range'],
            maximum_principal_curvature=a['maximum_principal_curvature'],
            curvature_worst_working=a['curvature_worst_working']) for o,a in zip(self.objectives,rows)]
        return z
    def maxima(self,x):
        z=self.summary(x)
        return z['maximum_relative_metric_error'],z['maximum_principal_curvature']


class AreaCoupledObjective:
    def __init__(self,base,constraint,weight):
        self.base=base;self.constraint=constraint;self.weight=weight;self.cache=None
    def __getattr__(self,key):return getattr(self.base,key)
    def prepare(self,x):
        if self.cache is not None and np.array_equal(x,self.cache['x']):return self.cache
        z=dict(self.base.prepare(x));read=self.constraint.read(x)
        excess=max(0.,read['physical_area_mean']/self.constraint.area_limit-1.)
        z['residual']=np.r_[z['residual'],self.weight*excess];z['area_read']=read
        z['x']=x.copy();self.cache=z;return z
    def fun(self,x):return self.prepare(x)['residual']
    def jac(self,x):
        J=self.base.jac(x);m,v,read,darea=self.constraint.differential(x)
        row=np.zeros(len(x))
        if read['physical_area_mean']>self.constraint.area_limit:
            row[:self.constraint.nc]=self.weight*darea/self.constraint.area_limit
        def project(d):
            d=np.asarray(d).reshape(-1);return d+m*float(v@d)
        def mv(d):
            p=project(d);return np.r_[J@p,float(row@p)]
        def rmv(r):
            r=np.asarray(r).reshape(-1);z=J.rmatvec(r[:-1])+row*r[-1]
            return z+v*float(m@z)
        return LinearOperator((J.shape[0]+1,J.shape[1]),matvec=mv,rmatvec=rmv,dtype=float)
    def summary(self,x):
        z=self.base.summary(x);z['whole_area']=self.constraint.read(x);return z
    def maxima(self,x):return self.base.maxima(x)
