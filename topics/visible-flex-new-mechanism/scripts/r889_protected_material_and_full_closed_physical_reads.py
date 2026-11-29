"""Use the R889 target on every registered material and keep already measured raw world operands."""
from copy import copy
import numpy as np
from r851_native_paid_book import aid,plain
from r862_complete_physical_observer_and_true_tail import Reader as OriginalReader,end_bounds,physical_rows
from r860_actual_cap_clocks_and_full_Cartesian_tensor import T0
from r862_two_real_signed_worlds_at_the_original_material_labels import target
from r862_locate_original_signed_field_and_clock_discrepancies import FIELD,MESH
from r876_whole_anchored_material_world import World as SmoothWorld,controls_digest
from r876_retain_the_actual_finite_center_and_search_every_shape_stage import Source as ParentSource
from r889_protected_radius_and_full_material_design import MATERIAL,material_table


class MaterialWorld:
    def __init__(self,original):
        self.original=original
        self.key=[[MATERIAL,original.key[0]],'all-original-shape-directions-new-protected-material',original.key]
        self.material_grids={};self.tables={}
        self.chart_base=self.grid(original.t,original.phi)
        self.quad_base=self.grid(original.read_t,np.array([0.]))

    def __getattr__(self,k):return getattr(self.original,k)

    def grid(self,t,phi):
        pin=aid(t);ang=aid(phi);pair=pin['sha256'],ang['sha256']
        if pair in self.material_grids:return self.material_grids[pair]
        old=self.original.grid(t,phi)
        k=pin['sha256'];degree=self.stage['design']
        if k not in self.tables:
            self.tables[k]=self.book.unit('r876_r889_true_material_and_all_design_enclosures',
                        [self.key[0],pin,degree],lambda:material_table(self.target,old.t,degree,old.mtable))
        material=self.tables[k]
        g=copy(old);g.parent=self;g.key=[self.key,pin,ang];g.mtable=material
        g.m,g.D,g.dt,g.dlog=[material[x] for x in ('m','D','dt','dlog')]
        # The reference speed and speed derivative are the original ones. All
        # variable-speed logarithmic derivatives use the new protected basis.
        self.material_grids[pair]=g
        return g


class Source(ParentSource):
    def raw(self,stage):return MaterialWorld(super().raw(stage))

    def retained_world(self,level,raw,q,tables,owner):
        fields={};meshes={}
        record=self.models[level];keys,qid,unused=record['key']
        if aid(q)!=qid or not all(k[0]==raw.original.key for k in keys):return fields,meshes
        original=self.native.value('r862_actual_accepted_or_last_retained_sync_controls',
                                    [keys[0][0],keys[0][1],qid])
        if controls_digest(tables)!=controls_digest(original):return fields,meshes
        for old in keys:
            wk,off,t,p,options=old
            if [wk,off]!=keys[0][:2]:raise ValueError('inconsistent original physical world')
            filekey=[wk,t,p,off,qid];f=self.native.value(FIELD,filekey)
            name=plain([t,p])
            fields[name]=dict(q=qid,t=t,phi=p,physical_parent=owner,
                  value=dict(physical=f['physical'],m=f['m'],D=f['D']),original_key=filekey)
            meshes[name]=dict(key=old+[qid],options=options)
        return fields,meshes


class World(SmoothWorld):
    def anchor_field(self,grid):
        k=plain([aid(grid.t),aid(grid.phi)])
        if k in self._anchor_f:return self._anchor_f[k]
        if k not in self.paid_fields:return super().anchor_field(grid)
        record=self.paid_fields[k]
        if (record['q']!=self.anchor_id or record['t']!=aid(grid.t) or record['phi']!=aid(grid.phi)
                or record['physical_parent']!=self.ownership):
            raise ValueError('different physical parent at the proposed chart anchor')
        old=record['value'];F=old['physical']
        if F.shape!=(7,len(grid.t),len(grid.phi),3):raise ValueError('incomplete original physical field')
        qp=np.asarray(self.anchor,dtype=np.longdouble)
        m,D,_=target(grid,qp,qp,np.longdouble(1))
        m,D=np.asarray(m.lo,float),np.asarray(D.lo,float)
        self.book.unit('r876_r889_original_world_and_new_center_material_at_registered_labels',
            [self.key,record['original_key'],aid(grid.t),aid(grid.phi)],lambda:dict(
                original_position_member=record['original_key'],full_seven_jets_sha256=aid(F),
                old_m=old['m'],old_D=old['D'],m=m,D=D,delta_m=m-old['m'],delta_D=D-old['D']))
        found=dict(physical=F,m=m,D=D);self._anchor_f[k]=found
        return found


class Reader(OriginalReader):
    def geometry(self,q,F,key):
        from r860_marked_shell_and_world_constraints import physical_read
        g=self.grid;w=self.world
        name=plain([aid(g.t),aid(g.phi)])
        if aid(q)==w.anchor_id and name in w.retained_meshes:
            old=w.retained_meshes[name]
            if old['options']!=self.options:raise ValueError('physical mesh settings changed')
            if not hasattr(self,'original_mesh'):self.original_mesh=w.retained_native.value(MESH,old['key'])
            return self.original_mesh
        return self.book.unit('r876_r889_complete_geometry_on_current_physical_input',key,
                              lambda:physical_read(F,g.t,g.phi,**self.options))


    def observe(self,q):
        import numpy as np
        from r851_native_paid_book import aid
        from r860_marked_shell_and_world_constraints import physical_read, TAU
        from r860_shared_exact_hard_seam import OUT
        from r860_all_physical_gram_curvature_and_geometry_columns import selector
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
