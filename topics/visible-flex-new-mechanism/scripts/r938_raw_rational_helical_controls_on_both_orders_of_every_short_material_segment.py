"""Pointwise complete rational controls on both raw short material segments and the whole labelled helical grids."""
import numpy as np
from r938_nonlinear_helical_time_with_two_exact_endpoint_fields import raw_table
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import frames,columns
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import parameter
from r938_positive_rational_time_controls_and_fourteen_degree_relative_grams_of_the_full_helical_sphere import lifts
from r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction import world
from r938_independent_bounded_rational_cartesian_fields_and_the_three_received_polynomial_tails import independent_rate,position


class ReceivedField:
    def __init__(self,shell,endpoint,donor,native):
        self.shell=shell;self.endpoint=endpoint
        self.old=np.asarray(donor['original_controls'])
        self.adj=np.asarray(donor['received_changes'])
        self.affine=np.asarray(donor['received_affine'])
        self.last=np.asarray(donor['received_final_layer'])
        self.original=(donor['original_centers'],donor['original_radius'])
        self.layers=[(frames(donor[k+'_centers']),donor[k+'_radius'])
                     for k in ('received_adjacent','received_affine','received_final','new')]
        self.seed=tuple(donor['phase_seed']);self.angles=tuple(donor['angle_phases'])
        self.pose=donor['registered_pose'];self.native=native
        if np.any(self.old[:,-6:]):
            raise ValueError('the restored Cartesian parent has active unused nonlinear slots')
        if len(native)!=7*(len(shell.nodes)-1)+1:
            raise ValueError('the restored positional path needs its true seven-step stride')

    def grid(self,edge):
        shell=self.shell
        raw=world(shell.mesh,shell.nodes,shell.original,edge)
        return lifts(raw)+shell.B[None]@self.native[7*edge:7*edge+8,None]

    def raw(self,chart_points,edge,with_spatial_basis=False):
        x,y,raw=raw_table(self.shell.mesh,chart_points,self.endpoint,self.seed,self.angles,self.pose,*self.original)
        # The old nonlinear comparison contained seven extra translation/affine fields. The original
        # cubic record used in this branch has all seven coefficients zero and stores no columns for them.
        base=raw[:,:,:-7]
        i=3*edge;span=slice(i,i+4)
        t0,t1=map(parameter,self.shell.nodes[edge:edge+2])
        times=np.linspace(t0,t1,4)
        physical=np.stack([(1.-t)*x+t*y for t in times])+base[None]@self.old[span,None,:-6]
        end=y+base@self.old[-1,:-6]
        F,r=self.layers[0];c=columns(chart_points,F,r)
        physical+=c[None]@self.adj[span,None];end+=c@self.adj[-1]
        for changes,(F,r) in zip((self.affine,self.last),self.layers[1:3],strict=True):
            c=np.concatenate((x,end-x,columns(chart_points,F,r)),axis=2)
            physical+=c[None]@changes[span,None];end+=c@changes[-1]
        F,r=self.layers[3];c=np.concatenate((x,end-x,columns(chart_points,F,r)),axis=2)
        out=lifts(physical)+c[None]@self.native[7*edge:7*edge+8,None]
        return (out,c) if with_spatial_basis else out


class EdgeData:
    """The residual correction on each quadrature segment uses that segment's own material clock."""
    def __init__(self,parent,edge,centers,radius,spatial_indices):
        self.parent=parent;self.edge=edge;self.boost=np.zeros(3);self.grid=parent.grid(edge)
        F=frames(centers)
        def basis(m):
            # One constant and compact jet functions have a whole-material bound of one per column.
            vals=columns(m,F,radius)
            return np.concatenate((vals[:,:,:1],vals[:,:,4:]),axis=2)
        mesh=parent.shell.mesh
        self.den_axis=edge%3
        self.rate=independent_rate(mesh.material,self.den_axis)
        self.b=basis(mesh.material);self.spatial=parent.shell.B[:,:,spatial_indices]
        self.small=[]
        for table in mesh.short.tables:
            base=table.base
            pieces=[]
            # Bound temporary storage independently of material-grid and short-contact density.
            for first in range(0,len(base.raw),128):
                raw=base.raw[first:first+128]
                controls,spatial=parent.raw(raw,edge,True)
                pieces.append((controls,basis(raw),spatial[:,:,spatial_indices],independent_rate(raw,self.den_axis)))
            self.small.append((base,pieces))
        self.mesh=mesh

    def evaluate(self,h,q,spatial_q):
        value=position(self.grid,h,self.b,q,self.rate,self.boost,self.spatial,spatial_q,self.den_axis)
        moments=[]
        for base,pieces in self.small:
            values=[position(control,h,B,q,rate,self.boost,spatial,spatial_q,self.den_axis) for control,B,spatial,rate in pieces]
            moments.append(base.reduce(np.concatenate(values,axis=0)))
        return value,moments

    def grid_columns(self,ids,h,q,spatial_q):
        return position(self.grid[:,ids],h,self.b[ids],q,self.rate[ids],self.boost,self.spatial[ids],spatial_q,self.den_axis,True)

    def short_columns(self,index,h,q,spatial_q):
        # Only the selected physical segment needs new derivatives. The original four-panel
        # order-eight weights and both unequal end moments are used on that very same segment.
        base,pieces=self.small[-1];start=index*base.k;stop=start+base.k;lo=0
        blocks=[];cart=[]
        for control,B,spatial,rate in pieces:
            a=max(0,start-lo);b=min(len(B),stop-lo)
            if b>a:
                J,S=position(control[:,a:b],h,B[a:b],q,rate[a:b],self.boost,spatial[a:b],spatial_q,self.den_axis,True)
                blocks.append(J);cart.append(S)
            lo+=len(B)
            if lo>=stop:break
        def reduce(path):
            v=np.einsum('qj...,j->q...',path[:,1:3],base.e[index])
            a=np.einsum('qj...,j->q...',path[:,3:6],base.H[index])
            return np.stack([np.tensordot(base.weights,v,axes=(0,0)),
                 np.tensordot(base.weights*(1.-base.s),a,axes=(0,0)),
                 np.tensordot(base.weights*base.s,a,axes=(0,0))])
        return reduce(np.concatenate(blocks)),reduce(np.concatenate(cart))
