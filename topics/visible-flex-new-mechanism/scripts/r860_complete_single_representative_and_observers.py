"""R860. One cached Cartesian world field, full curvature and displacement, and both true grid gates."""
import numpy as np
from fractions import Fraction as Q
from r851_native_paid_book import aid
from r860_actual_cap_clocks_and_full_Cartesian_tensor import T0,RATE_OUT
from r860_full_cartesian_trial_and_material_forms import Trial
from r860_marked_shell_and_world_constraints import complete_mesh,physical_read,TAU
from r860_all_physical_gram_curvature_and_geometry_columns import selector,rows
from r860_whole_infinite_end_gram_and_curvature import full_tail
from r860_enclosed_material_metric_and_hard_traces import design_error,exact_directions
from r860_shared_exact_hard_seam import OUT

class FrozenRead:
    def __init__(self,base,entries):
        self.base=base;self.entries=entries
    def __getattr__(self,name):return getattr(self.base,name)
    def field(self,d):return self.entries[d]

class Reader:
    def __init__(self,book,world,collar,identity,degree,design,spec,shared):
        self.book,self.collar,self.degree,self.design=book,collar,degree,design
        nc,nd,n,offset=spec
        # Add the true cut at which the infinite analytic end estimate takes over.
        k=3
        while (Q(1,512)*Q(1,2**k)/(1-Q.from_float(T0)))>collar.d0:k+=1
        self.U=2.**-k
        master=np.asarray(world['t'])
        radial=list(master)
        for value in np.unique(np.r_[np.linspace(0,T0,nc),np.linspace(T0,1,nd),1.-2.**-np.arange(1,k+1),1.]):
            if min(abs(float(value)-x) for x in radial)>8*np.finfo(float).eps:
                radial.append(float(value))
        self.t=np.sort(np.asarray(radial))
        self.phi=(np.arange(n)+offset)*(2*np.pi/n)
        self.key=[identity,self.t.tolist(),self.phi.tolist(),list(degree),design]
        self.skey=[identity,self.t.tolist(),self.phi.tolist()]
        entries={}
        for t in self.t[self.t>T0]:
            d=(1-Q.from_float(float(t)))*Q(1,512)/(1-Q.from_float(T0))
            if d not in shared:
                # cell primitives have their own receipts. Obtain them before
                # booking the point so that no parent unit counts nested work.
                if d>Q(1,512)/(2**(collar.first+collar.depth)) and d!=Q(1,512):
                    collar.integral_raw(min(d,2*collar.d0))
                shared[d]=book.unit('r860_true_positive_raw_point_and_integral',
                    [identity,hex(d.numerator),hex(d.denominator)],lambda d=d:collar.field(d))
            entries[d]=shared[d]
        def prime():
            tmp=Trial(world,FrozenRead(collar,entries),self.t,self.phi,(0,0,0),0)
            return dict(source=tmp.source,m=tmp.m,D=tmp.D,cap_errors=tmp.cap_errors,
                        material=tmp.material,coefficient_interval=tmp.coefficient_interval,old_m_D=tmp.old_m_D,
                        old_minus_true_midpoint=tmp.old_minus_true_midpoint)
        fixed=book.unit('r860_joint_actual_material_and_two_cap_world_lattice',self.skey,prime)
        def make_basis():
            from r860_full_cartesian_trial_and_material_forms import radial_table,angular,DESIGN
            from numpy.polynomial import Chebyshev
            r=radial_table(self.t,degree)
            aa={(j,k):angular(self.phi,j,k) for j in range(degree[1]+1)
                for k in (('c',) if j==0 else ('c','s'))}
            u=np.clip(self.t/T0,0.,1.)
            win=DESIGN*64*(self.t*(1-self.t))**3*(1-u**3*(10-15*u+6*u*u))
            dt=exact_directions(self.t,design)
            return dict(rad=[[list(a),v] for a,v in r.items()],ang=[[list(a),v] for a,v in aa.items()],dt=dt)
        basis=book.unit('r860_all_actual_cartesian_and_material_directions',self.key,make_basis)
        t=self.trial=Trial.__new__(Trial)
        from r860_full_cartesian_trial_and_material_forms import labels
        t.t,t.phi,t.degree,t.design,t.labels=self.t,self.phi,degree,design,labels(degree,design)
        for k,v in fixed.items():setattr(t,k,v)
        t.dt=basis['dt'];t.rad={tuple(a):b for a,b in basis['rad']};t.ang={tuple(a):b for a,b in basis['ang']}
        self.geometry_options=dict(order=32,core_count=max(12,n//4),static_count=max(12,n//5))
        self.template=book.unit('r860_fixed_core_marked_body_and_true_mesh_connectivity',self.skey+[self.geometry_options],
                lambda:complete_mesh(fixed['source'],self.phi,self.t,**self.geometry_options))
        self.cache={}

    def keyq(self,q):return self.key+[aid(q)]
    def field(self,q):
        key=aid(q)['sha256']
        if key not in self.cache:
            self.cache.clear()
            self.cache[key]=self.book.unit('r860_literal_full_world_and_complete_target',self.keyq(q),lambda:self.trial.read(q))
        return self.cache[key]

    def observe(self,q):
        field=self.field(q)
        geom_key=self.skey+[list(self.degree),aid(q[:-2*(self.design+1)]),self.geometry_options]
        geom=self.book.unit('r860_complete_two_material_meshes_and_all_geometric_queries',geom_key,
                            lambda:physical_read(field[0],self.t,self.phi,template=self.template,
                                unchanged=not np.any(q[:-2*(self.design+1)]),**self.geometry_options))
        design_q=q[-2*(self.design+1):]
        target_error=self.book.unit('r860_true_designed_metric_enclosures_against_actual_binary_read',
                  self.key+[aid(design_q)],lambda:design_error(self.t,self.design,design_q,self.trial.material,field[1],field[2]))
        def measure():
            sel=selector(geom)
            b,J,raw=rows(self.trial,q,sel,field=field)
            cap=full_tail(self.collar,self.degree,self.design,q,self.U)
            dia=geom['finite_all_azimuth_diameter_upper']
            gap=geom['diameter_normalized_finite_PL_lower']
            wall=geom['mesh']['profile']
            grip=2*min(.7,.85*wall['radial'][-1])
            marks=[v['nodes'] for v in geom['stationary_mark_samples']]
            worst=max(x[0] for x in geom['ordered_nodes']['peak'])
            rev=geom['revolved']
            sr=min(x['squared_gap'] for x in rev.values())
            # For a real enclosed collar point, use the full raw z_R enclosure
            # both for the tangents and for the reference orthonormal scaling.
            m,D=field[1:];rel=np.max(target_error,axis=0)
            if np.max(rel)>=1:raise ValueError('material enclosure crosses zero')
            sigma=np.sqrt(1+raw['eta'])
            extra=np.zeros(len(m))
            for i,t in enumerate(self.t):
                piece=self.trial.cap_errors.get(float(t).hex())
                if piece:extra[i]=float(OUT)*piece['width'][1]/m[i]
            scale=(1/(1-rel))**2
            # The upper bound is uniform over the observed angular grid.
            eta=raw['eta']+float(np.max((scale-1)*(1+raw['eta'])+scale*(2*sigma*extra+extra**2)))
            eta=max(eta,cap['metric'])
            curvature=max(geom['maximum_abs_surface_curvature'],cap['curvature'] if cap['regular'] else 1e99)
            score=[eta,max(0.,TAU*curvature-1),max(0.,worst-1),max(0.,-sr/TAU**2),
                   max(0.,.03*dia/TAU-1),max(0.,.3-gap),max(0.,.2-grip/dia)]
            return dict(rows=b,selector=sel,summary=dict(eta=eta,ordinary_node_eta=raw['eta'],
                        metric_enclosure_padding=eta-raw['eta'],curvature=curvature,world_D=dia,
                        finite_two_direction_distance_ratio=gap,finite_PL_distance=geom['finite_PL_distance_lower'],
                        signed_ordered_ratio=worst,revolved_min_squared_gap=sr,grip_diameter=grip,
                        distinct_mark_sample_counts=marks,all_marks_sampled=all(z>0 for z in marks),
                        score=score,merit=float(b@b),whole_infinite_end=cap,
                        actual_finite_pair_count=geom['ordered_nodes']['candidate_pairs'],
                        finite_geometry_rows=raw['physical_features'].tolist(),
                        continuous_global_certified=False))
        return self.book.unit('r860_all_ordinary_physical_rows_and_finite_whole_shell_observation',self.keyq(q),measure)
