"""Actual six-jet observations on Cartesian helical edges with spatially varying time and ambient motion."""
import numpy as np
from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import chart
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import parameter,bracket
from r938_nonlinear_helical_time_with_two_exact_endpoint_fields import position,raw_table,node

class SegmentField:
    def __init__(self,mesh,original,donor,controls):
        self.mesh=mesh
        self.nodes=np.asarray(donor['time_nodes'],dtype=float)
        self.controls=controls
        self.radius=donor['jet_support_radius']
        self.radius_for_observation=float(donor['radius'])
        self.centers=[tuple(v) for v in donor['localized_cartesian_jet_centers']]
        self.seed=tuple(donor['phase_seed'])
        self.angles=tuple(donor['angle_phases'])
        self.pose=donor['registered_pose']
        self.original=original
        self.grid=(mesh.f,mesh.rotated,mesh.b[:,:,:-6])
        self.short=[]
        for table in mesh.short.tables:
            # Raw material labels are reused before any differentiation or integration.
            # Each generated field can subsequently be evaluated on the same segment.
            base=table.base;pieces=[]
            for k in range(0,len(base.raw),384):
                v=base.raw[k:k+384]
                pieces.append((v,raw_table(mesh,v,original,self.seed,self.angles,self.pose,self.centers,self.radius)))
            self.short.append((base,pieces))
        self.nodesum={}
        self.zero=np.zeros((2,mesh.nvar,3))

    def set_controls(self,controls):
        if controls.shape!=self.controls.shape:
            raise ValueError('node coordinate shape changed')
        self.controls=controls
        self.nodesum.clear()

    def fetch_node(self,e):
        if e not in self.nodesum:
            if len(self.nodesum)>=4:
                del self.nodesum[next(iter(self.nodesum))]
            x=float(parameter(self.nodes[e]));q=self.controls[e]
            val=node(self.grid,x,q)
            short=[np.concatenate([node(p,x,q) for _,p in parts]) for _,parts in self.short]
            self.nodesum[e]=val,short
        return self.nodesum[e]

    def check(self):
        """Return measured agreement of raw near-segment fields with the original paid node evaluator."""
        result=[]
        ids=sorted(set((0,len(self.nodes)//2,len(self.nodes)-1)))
        for i in ids:
            time=float(self.nodes[i]);progress=float(parameter(time));z=self.controls[i]
            grid,small=self.fetch_node(i)
            self.mesh.select(time)
            packet=self.mesh.sample(np.stack((z,np.zeros_like(z))),1.,self.radius_for_observation)[1]
            rec=dict(node=i,maximum_six_slot_grid_difference=np.max(abs(grid-packet[0]),axis=(0,2)).tolist())
            differences=[]
            for table,(base,_),value in zip(self.mesh.short.tables,self.short,small,strict=True):
                table.progress=progress
                want=np.stack(table.moments(time,self.seed,np.zeros(18),z[:-6]),axis=1)
                differences.append(np.max(abs(base.reduce(value)-want),axis=(0,2)).tolist())
            rec['integrated_rows_at_both_original_orders']=differences
            result.append(rec)
        return result

    def evaluate(self,edge,h,params,clock,curvature_radius):
        mesh=self.mesh
        a,qa=self.fetch_node(edge);b,qb=self.fetch_node(edge+1)
        Y=position(a,b,mesh.material,h,params,clock)
        # The old observer expects actual position/tangent/second derivatives at every label
        # and moments on the true short connecting paths. It does not need any spatial
        # coefficient for this already evaluated candidate.
        intervals=[]
        for (base,pieces),z0,z1 in zip(self.short,qa,qb,strict=True):
            vals=[];k=0
            for material,_ in pieces:
                stop=k+len(material)
                vals.append(position(z0[k:stop],z1[k:stop],material,h,params,clock));k=stop
            intervals.append(base.reduce(np.concatenate(vals)))
        current=[]
        for m in intervals:
            class Moments:
                def __init__(self,value):self.value=value
                def moments(self,*args):return self.value[:,0],self.value[:,1],self.value[:,2]
            current.append(Moments(m))
        from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import interval_time
        time=float(self.nodes[edge] if h==0 else self.nodes[edge+1] if h==1 else interval_time(self.nodes[edge],self.nodes[edge+1],h))
        original_tables=mesh.short.tables
        try:
            mesh.phase=time
            mesh.fields={(time,mesh.seed):Y};mesh.primitives={time:Y}
            mesh.actual_key=None;mesh.derivative_key=None;mesh.cache=None
            mesh.frenet_key=None;mesh.registration_key=None
            mesh.short.tables=current
            r,p=mesh.sample(self.zero,1.,curvature_radius)
            return dict(r,time=time,edge=int(edge),fraction=float(h)),p
        finally:
            mesh.short.tables=original_tables
            # Force select() to rebuild the actual parent source on the next call.
            mesh.phase=None;mesh.actual_key=None;mesh.derivative_key=None;mesh.cache=None
            mesh.frenet_key=None;mesh.registration_key=None
