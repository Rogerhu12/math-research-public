"""Full two-sided physical jets, closed-mesh self contacts, material grip and both images."""
import numpy as np
from scipy.spatial import cKDTree
import closed_body_mesh_geometry as geom
import closed_body_mesh_terminal as terminal
from r1034_cartesian_torus import CHARTS, Z0, DISP, R, RGRIP
from r1034_closed_field_space import gram, normframe, shape, add_field
from r1034_physical_step import REACH


def jets_in_common_frame(j,j0):
    base=j0[:,1:3]
    inv=np.linalg.inv(gram(j0))
    normal=np.cross(base[:,0],base[:,1])
    normal/=np.linalg.norm(normal,axis=1)[:,None]
    e=base[:,0]/np.linalg.norm(base[:,0],axis=1)[:,None]
    frame=np.stack([e,np.cross(normal,e)],axis=-1)
    pull=(inv@base)@frame
    d=pull.transpose(0,2,1)@j[:,1:3]
    gamma=(inv@base)@j0[:,3:].transpose(0,2,1)
    second=j[:,3:]-gamma.transpose(0,2,1)@j[:,1:3]
    d2=np.stack([second[:,0],second[:,1],second[:,1],second[:,2]],
                axis=1).reshape(-1,2,2,3)
    h=np.einsum('nai,nabk,nbj->nijk',pull,d2,pull)
    return np.stack([j[:,0],d[:,0],d[:,1],h[:,0,0],h[:,0,1],h[:,1,1]],axis=1)


class Points:
    def __init__(self,body,space,k,u,v):
        u,v=np.broadcast_arrays(u,v)
        self.chart=k
        self.u,self.v=u,v
        self.ref=body.field(k,u,v,0)
        local=space.shoulder(body,k,u,v)
        self.basis=space.join(self.ref,local)

    def field(self,body,t,c):
        return add_field(body.field(self.chart,self.u,self.v,t),self.basis,c)


class Boundaries:
    def __init__(self,body,space,angles):
        self.angle=angles
        self.seams=[]
        for k in range(len(CHARTS)):
            self.seams.append((Points(body,space,k,angles,np.ones(len(angles))),
                     Points(body,space,(k+1)%len(CHARTS),angles,np.zeros(len(angles)))))
        self.period=[]
        for k in range(len(CHARTS)):
            v=np.linspace(0,1,21)
            self.period.append((Points(body,space,k,0*v,v),Points(body,space,k,0*v+2*np.pi,v)))
        g,z=np.meshgrid(np.linspace(DISP/2-.008,DISP/2+.008,9)/R,np.linspace(0,1,25))
        self.grip=Points(body,space,0,g.ravel(),z.ravel())
        self.nose=Points(body,space,7,np.array([np.pi/2+DISP*(1/R+1/RGRIP)]),np.array([.5]))

    def compare(self,body,pairs,t,c):
        out=[]
        for s,q in pairs:
            a=jets_in_common_frame(s.field(body,t,c),s.ref)
            b=jets_in_common_frame(q.field(body,t,c),q.ref)
            delta=np.linalg.norm(a-b,axis=2)
            i,k=np.unravel_index(delta.argmax(),delta.shape)
            out.append(dict(first=CHARTS[s.chart],second=CHARTS[q.chart],
                    components=delta.max(axis=0).tolist(),max=float(delta[i,k]),
                    first_address=[float(s.u[i]),float(s.v[i])],jet=int(k)))
        return out

    def read(self,body,t,c):
        seams=self.compare(body,self.seams,t,c)
        period=self.compare(body,self.period,t,c)
        g=self.grip.field(body,t,c)
        q=self.nose.field(body,t,c)[0,0]
        return dict(grip_position=float(np.linalg.norm(g[:,0]-self.grip.ref[:,0],axis=1).max()),
                grip_jet=float(np.abs(g-self.grip.ref).max()),grip_diameter_witness=2*Z0,
                nose_position=q.tolist(),nose_minus_y_held=max(0.,float(-q[1]-4.30-.024*14.2/2-.05)),
                maximum_seam_jet=max(v['max'] for v in seams),
                maximum_period_jet=max(v['max'] for v in period),seams=seams,period=period)


def e3_upper(p,p0,edge,edge0):
    # Both components of O(3), using several real rigid alignments. Each
    # resulting full point/edge bound is a quotient upper bound, not a minimum.
    a=p.mean(axis=0); b=p0.mean(axis=0)
    ac=p-a;bc=p0-b
    U,_,V=np.linalg.svd(ac.T@bc)
    tree=cKDTree(p0)
    best=None
    for sign in (1.,-1.):
        K=np.eye(3)
        K[2,2]=sign*np.linalg.det(U@V)
        Q=U@K@V
        dst=b-a@Q
        for _ in range(3):
            moved=p@Q+dst
            _,ix=tree.query(moved)
            m=p0[ix].mean(axis=0)
            X,_,Y=np.linalg.svd(ac.T@(p0[ix]-m))
            D=np.eye(3)
            D[2,2]=sign*np.linalg.det(X@Y)
            Q=X@D@Y;dst=m-a@Q
        moved=p@Q+dst
        bound=terminal.held_distance(moved,p0,tree,edge,edge0)
        if best is None or bound['finite_mesh_upper']<best['finite_mesh_upper']:
            best=dict(finite_mesh_upper=bound['finite_mesh_upper'],det=float(np.linalg.det(Q)),
                  translation=dst.tolist(),matrix=Q.tolist(),vertex_hausdorff=bound['vertex_hausdorff'])
    return best


class Diagnostics:
    def __init__(self,grid):
        self.grid=grid;self.g0=gram(grid.field0);self.S=normframe(self.g0)
        p=grid.field0[:,0]
        self.tree=cKDTree(p)
        self.d0=geom.diameter(p)
        self.edge0=self.edge(p)

    def edge(self,p):
        a,b=self.grid.edges.T
        return float(np.max(np.linalg.norm(p[a]-p[b],axis=1)))

    def read(self,j,t,ports,history):
        grid=self.grid
        g,inv,n,ii,eig=shape(j)
        err=self.S.transpose(0,2,1)@(g-self.g0)@self.S
        norm=np.abs(np.linalg.eigvalsh(err)).max(axis=1)
        k=np.abs(eig).max(axis=1);p=j[:,0]
        i=int(norm.argmax());m=int(k.argmax())
        chord=geom.ordered_chords(p,n,grid.edges)
        diameter=geom.diameter(p)
        contacts=geom.triangle_contacts(p,grid.faces)
        edge=self.edge(p)
        held=terminal.held_distance(p,grid.field0[:,0],self.tree,edge,self.edge0)
        rb=chord['nonzero_witness_proxy']
        finite_radius=min(1/float(k.max()),float('inf') if rb is None else rb)
        if chord['distinct_material_coincident_pairs'] or any(contacts['possible_contacts_by_shared_vertex_count']):
            finite_radius=0.
        arm=[]
        for a in range(len(CHARTS)):
            rows=np.flatnonzero(grid.ids==a)
            u=rows[norm[rows].argmax()]
            v=rows[k[rows].argmax()]
            arm.append(dict(chart=CHARTS[a],gram=float(norm[u]),gram_address=grid.addr(u),
                   curvature=float(k[v]),curvature_address=grid.addr(v),
                   rows=np.max(np.abs(err[rows][:,[0,0,1],[0,1,1]]),axis=0).tolist(),
                   det_Gram_min=float(np.linalg.det(g[rows]).min())))
        gauss=np.linalg.det(ii)/np.linalg.det(g)
        e3=e3_upper(p,grid.field0[:,0],edge,self.edge0)
        return (dict(relative_gram=float(norm[i]),gram_address=grid.addr(i),
               max_abs_principal=float(k[m]),curvature_address=grid.addr(m),
               initial_mesh_diameter=self.d0['value'],min_area_ratio=float(np.sqrt(
                 np.linalg.det(g)/np.linalg.det(self.g0)).min()),finite_radius=finite_radius,
               finite_radius_ratio=finite_radius/self.d0['value'],target_radius=REACH,
               true_normal_chord=chord,finite_contacts=contacts,
               curvature_sign_range=[float(gauss.min()),float(gauss.max())]),
               dict(chart_extrema=arm,normal_pair_addresses=(None if chord['ordered_vertices'] is None
                   else [grid.addr(v) for v in chord['ordered_vertices']]),
                   last_step=history[-1] if history else None,optimization_steps=history),
               dict(held=held,held_ratio=held['finite_mesh_lower']/self.d0['value'],
                    supporting_mark_lower=ports['nose_minus_y_held'],
                    e3_mesh_lower=abs(diameter['value']-self.d0['value'])/2,
                    e3_rigid_alignment=e3,diameter=diameter,orientation_count=2,
                    hand_diameter=ports['grip_diameter_witness']))
