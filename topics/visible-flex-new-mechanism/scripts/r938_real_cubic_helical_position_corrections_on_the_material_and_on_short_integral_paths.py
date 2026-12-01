"""The same spatial additions act on true helical positions and both oriented short-segment integrals."""
from types import SimpleNamespace
import numpy as np
from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import real_centers
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import (
    columns,frames,TerminalArc)
from r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction import lookup
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import bracket,interval_time,physical_time_for

def choose(donor,count):
    rows=sum(donor['measured'],[])
    keys=(lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0],lambda r:-r['minimum'][1])
    # Give each actually attained extremum its own entry before considering nearby partners.
    from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import chart
    labels=[];points=[]
    def add(label):
        p=chart([label])[0,0]
        if all(np.linalg.norm(p-q)>.014 for q in points):
            labels.append(tuple(label));points.append(p)
    for order,k in enumerate(keys):
        best=max(rows,key=k)
        if order==0:add(best['gram_peak'][0])
        elif order==1:add(best['curvature'][1])
        elif order==2:
            add(best['balls'][1]);add(best['balls'][2])
        else:add(best['minimum'][0])
    for v in real_centers(dict(selected=donor['measured'][0],independent=donor['measured'][1]),count*2):
        if len(labels)>=count:break
        add(v)
    return labels

class Physical:
    def __init__(self,mesh,nodes,table,centers,r,tau):
        self.mesh=mesh;self.nodes=nodes;self.old=table;self.tau=tau
        F=frames(centers);self.B=columns(mesh.material,F,r)
        self.old_n=mesh.parent_n
        self.small=[tab.base.reduce(columns(tab.base.raw,F,r)) for tab in mesh.short.tables]
        mesh.b=np.concatenate((mesh.b[:,:,:-6],self.B,mesh.b[:,:,-6:]),axis=2)
        for tab,B in zip(mesh.short.tables,self.small,strict=True):tab.B=np.concatenate((tab.B,B),axis=2)
        mesh.parent_n+=self.B.shape[2];mesh.nvar=mesh.parent_n+6
        mesh.phase=None;mesh.actual_key=None;mesh.derivative_key=None;mesh.cache=None
        mesh.frenet_key=None;mesh.registration_key=None
        self.adapter=SimpleNamespace(mesh=mesh,B=self.B,Bshort=self.small,radius_for_observation=tau)
        self.original=np.concatenate((table[:,:-6],np.zeros((len(table),self.B.shape[2],3)),table[:,-6:]),axis=1)

    def observe(self,t,table,diff=False):
        m=self.mesh;t=float(t);m.select(t)
        old=lookup(self.nodes,self.old,t);new=lookup(self.nodes,table,t)
        a=np.vstack((old[:-6],new,old[-6:]))
        row,packet=m.sample(np.stack((a,np.zeros_like(a))),1.,self.tau)
        e,h=bracket(self.nodes,t)
        row=dict(row,geometric_time=t,physical_time=physical_time_for(self.nodes,t),edge=e,fraction=h)
        if t==1.:row['both_parities']=m.parity(packet)
        cuts=[]
        if diff:
            moments=[np.stack(tab.moments(t,m.seed,a[-6:].ravel(),a[:-6]),axis=1) for tab in m.short.tables]
            cuts=[(k,float(v),e,h,J) for k,v,J in TerminalArc.cuts(self.adapter,packet,row,moments,1.) if k in (1,2)]
        return row,cuts

def observation_times(nodes,donor):
    # Use all previous named working and independent fractions on both grids, and
    # add distinct interior times. The time-cell Gram constraints are independent of this set.
    out=set(map(float,nodes))
    for rows in donor['measured']:
        out.update(float(r['geometric_time']) for r in rows)
    for a,b in zip(nodes[:-1],nodes[1:],strict=True):
        out.update(interval_time(a,b,h) for h in (.17,.43,.71))
    return sorted(out)

def signed_chords(rows):
    labels=set()
    for r in rows:
        if r['geometric_time']==1.:
            for k in ('chord_record','shortening_record'):labels.update(tuple(v) for v in r[k]['labels'])
            labels.update(tuple(v) for v in r['diameter'])
    return labels

def summary(rows):
    rank=(lambda r:r['operator'],lambda r:r['curvature'][0],lambda r:r['balls'][0],lambda r:-r['minimum'][1])
    a=[max(rows,key=f) for f in rank]
    return dict(values=[float(f(v)) for f,v in zip(rank,a,strict=True)],
                labels=[a[0]['gram_peak'][0],a[1]['curvature'][1],a[2]['balls'][1:3],a[3]['minimum'][0]],
                geometric_times=[r['geometric_time'] for r in a],physical_times=[r['physical_time'] for r in a],
                coincidences=sum(len(r['coincidences']) if isinstance(r['coincidences'],(tuple,list)) else int(r['coincidences']) for r in rows))
