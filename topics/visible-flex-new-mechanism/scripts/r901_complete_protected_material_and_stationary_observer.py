"""Complete R889 active material with independent R901 static and mixed physical records."""
import numpy as np

from r851_native_paid_book import aid,plain
from r860_actual_cap_clocks_and_full_Cartesian_tensor import T0
from r862_complete_physical_observer_and_true_tail import end_bounds
from r862_locate_original_signed_field_and_clock_discrepancies import MESH
from r889_protected_material_and_full_closed_physical_reads import Reader as ParentReader
from r901_deeper_stationary_closure_and_actual_world_mesh import CLOSURE,complete_mesh,physical_read
from r901_real_deep_world_features_and_both_finite_secants import physical_rows


class Reader(ParentReader):
    def __init__(self,world,spec,cfg):
        super().__init__(world,spec,cfg)
        self.active_key=self.key
        self.key=self.active_key+[CLOSURE]
        self.template=None

    def geometry(self,q,F,key):
        g=self.grid;w=self.world
        def read():
            if self.template is None:
                # Only the core prefix of an original mesh may survive the change
                # in stationary profile. The new template reassembles the rest.
                old=w.retained_meshes.get(plain([aid(g.t),aid(g.phi)]))
                core=None
                if old is not None:
                    if old['options']!=self.options:raise ValueError('different core sample specification')
                    core=w.retained_native.value(MESH,old['key'])['mesh']
                self.template=complete_mesh(F,g.phi,g.t,core_template=core,**self.options)
                unchanged=True
            else:unchanged=False
            return physical_read(F,g.t,g.phi,template=self.template,unchanged=unchanged,**self.options)
        return self.book.unit('r901_complete_marked_two_phase_shell_and_all_queries',key,read)


    def observe(self,q):
        import numpy as np
        from r851_native_paid_book import aid
        from r901_deeper_stationary_closure_and_actual_world_mesh import TAU
        from r860_shared_exact_hard_seam import OUT
        from r901_real_deep_world_features_and_both_finite_secants import selector
        from r860_enclosed_material_metric_and_hard_traces import midpoint
        from r889_protected_radius_and_full_material_design import design_error
        from r860_whole_positive_outer_collar import unpack
        F0=self.field(q);F,m,D=(F0[k] for k in ('physical','m','D'))
        key=self.key+[aid(q)]
        g=self.grid;world=self.world;d=world.stage['design']
        # Clock changes with the designed radial speed, so the actual finite
        # world, including the mixed material rows, is keyed by the full q.
        M=self.geometry(q,F,key)
        materr=self.book.unit('r862_labeled_material_enclosure_and_binary_read',
                              [world.key[0],g.key[1],d,aid(q[-2*(d+1):])],
                              lambda:design_error(g.t,d,q[-2*(d+1):],g.mtable,m,D))
        def make():
            sel=selector(M);b,unused,v=physical_rows(g,F,m,D,sel)
            cap=end_bounds(world,q)
            rel=float(np.max(materr))
            if rel>=1:raise ArithmeticError('target error cannot bound the normalized first form')
            e=F0['absolute_source_W_error'].copy()
            for i,x in enumerate(g.t):
                if x<=T0:continue
                item=g.cap[float(x).hex()]['source_enclosure']
                e[0,i]+=midpoint(unpack(item['z']))[1]
                e[1,i]+=float(OUT)*midpoint(unpack(item['z_R']))[1]
                e[3,i]+=float(OUT)**2*midpoint(unpack(item['z_RR']))[1]
            # Each scalar spatial enclosure sums the norms of its Cartesian components.
            delta=float(np.max(e[1]/m+e[2]/D))
            eta=max(cap['metric'],((v['eta']+1)+2*np.sqrt(1+v['eta'])*delta+delta**2)/(1-rel)**2-1,
                    v['eta']+(1+v['eta'])*(1-(1+rel)**-2))
            # Account for the supplied interval observations of the material in
            # both first derivatives and all three second derivatives. Trigonometric
            # binary evaluation and the unobserved central cells are still numerical.
            A=F[1]/m[:,None,None];B=F[2]/D[:,None,None]
            a=np.linalg.norm(A,axis=-1);b0=np.linalg.norm(B,axis=-1)
            sigma_big=np.sqrt(a*a+b0*b0)
            area=np.linalg.norm(np.cross(A,B),axis=-1)
            sigma_floor=area/sigma_big
            da=e[1,:,None]/m[:,None];db=e[2,:,None]/D[:,None]
            sig=sigma_floor-(da+db)
            if np.any(sig<=0):kinf=1.e99
            else:
                delta_n=np.minimum(2.,2*(b0*da+a*db+da*db)/area)
                H=(np.linalg.norm(F[3],axis=-1)/m[:,None]**2+2*np.linalg.norm(F[4],axis=-1)/(m*D)[:,None]
                   +np.linalg.norm(F[5],axis=-1)/D[:,None]**2)
                eH=(e[3]/m**2+2*e[4]/(m*D)+e[5]/D**2)[:,None]
                # Keep the exact observed curvature when no source enclosure is present.
                K=M['maximum_abs_surface_curvature']
                kinf=float(np.max(K*(sigma_floor/sig)**2+(delta_n*H+eH)/sig**2))
            kappa=max(kinf,cap['curvature'] if cap['regular'] else 1.e99)
            dia=M['finite_all_azimuth_diameter_upper'];gap=M['diameter_normalized_finite_PL_lower']
            grip=2*min(.7,.85*M['mesh']['profile']['radial'][-1]);sn=min(z['squared_gap'] for z in M['revolved'].values())
            order=max(z[0] for z in M['ordered_nodes']['peak'])
            marks=[v['nodes'] for v in M['stationary_mark_samples']]
            score=[eta,max(0.,TAU*kappa-1),max(0.,order-1),max(0.,-sn/TAU**2),max(0.,.03*dia/TAU-1),
                   max(0.,.3-gap),max(0.,.2-grip/dia)]
            return dict(summary=dict(eta=eta,ordinary_node_eta=v['eta'],curvature=kappa,world_D=dia,
                    score=score,merit=float(b@b),whole_infinite_end=cap,signed_ordered_ratio=order,
                    finite_two_direction_distance_ratio=gap,revolved_min_squared_gap=sn,all_marks_sampled=all(z>0 for z in marks),
                    finite_true_material_relative_error=rel,absolute_first_jet_source_error=delta,
                    second_jet_source_intervals=e[3:].tolist(),curvature_read_is_finite=True,
                    continuous_central_curvature_qualification=False,continuous_global_certified=False),
                    rows=b,selected=sel,branch=F0['chart'])
        return self.book.unit('r862_complete_true_material_gram_and_all_physical_readouts',key,make)
