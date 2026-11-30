"""Run153 material mesh: coalesce floating aliases before constructing its shared topology.

The continuous R1193 field, target, feature word, phase schedule and every
collision/normal-ball test remain the original Run152 definitions. This module
only constructs unique material sampling vertices before forming the triangles.
No current spatial pairs are dropped from a geometric query.
"""
import json
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree, Delaunay
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
import r1193_sparse_cartesian_world as original

native, carrier, physical = original.native, original.carrier, original.physical
digest = original.digest
EPS_FACTOR = 64.
AUDIT_PATH = None
_CONSTRUCTIONS = {}

def scalar_nodes(values, preferred=(), period=None):
    values=np.asarray(values,float).reshape(-1)
    preferred=np.asarray(preferred,float).reshape(-1)
    all_values=np.r_[preferred,values]
    if period is not None:
        all_values=np.mod(all_values,float(period))
    before=all_values.copy()
    scale=max(1.,float(np.max(abs(all_values))))
    tolerance=EPS_FACTOR*np.finfo(float).eps*scale
    if period is not None:
        all_values[np.minimum(all_values,float(period)-all_values)<=tolerance]=0.
    order=np.argsort(all_values,kind="stable")
    selected=[];inverse=np.empty(len(order),int);start=0
    while start<len(order):
        stop=start+1
        while stop<len(order) and all_values[order[stop]]-all_values[order[start]]<=tolerance:
            stop+=1
        group=order[start:stop]
        anchors=group[group<len(preferred)]
        chosen=int(anchors.min()) if len(anchors) else int(group[0])
        inverse[group]=len(selected);selected.append(float(all_values[chosen]))
        start=stop
    result=np.asarray(selected,float)
    delta=abs(before-result[inverse])
    if period is not None:
        delta=np.minimum(delta,float(period)-delta)
    report=dict(input_nodes=int(len(values)),preferred_nodes=int(len(preferred)),
        output_nodes=int(len(result)),merged_entries=int(len(all_values)-len(result)),
        maximum_displacement=float(delta.max(initial=0.)),tolerance=float(tolerance),
        original_scalar_sha256=digest(values.astype("<f8").tobytes()),
        resulting_scalar_sha256=digest(result.astype("<f8").tobytes()))
    return result,report

def point_union(raw,boundary_start,raw_priority=None):
    """Only pre-triangulation Cartesian material aliases, with exact rim priority.

    A representative absorbs only its direct roundoff neighbours. No transitive
    chain can merge a distant sample. All original sampling recipes remain.
    """
    raw=np.asarray(raw,float)
    unique,first,inverse=np.unique(raw,axis=0,return_index=True,return_inverse=True)
    tolerance=EPS_FACTOR*np.finfo(float).eps*max(1.,float(np.max(abs(raw))))
    pairs=cKDTree(unique).query_pairs(tolerance,output_type="ndarray")
    raw_priority=(np.ones(len(raw),int) if raw_priority is None else np.asarray(raw_priority,int).copy())
    raw_priority[boundary_start:]=0
    priority=np.full(len(unique),3,int)
    np.minimum.at(priority,inverse,raw_priority)
    neighbours={}
    for i,j in pairs:
        neighbours.setdefault(int(i),[]).append(int(j))
        neighbours.setdefault(int(j),[]).append(int(i))
    representative=np.arange(len(unique));used=np.zeros(len(unique),bool)
    for i in sorted(neighbours,key=lambda v:(int(priority[v]),v)):
        if used[i]:continue
        used[i]=True
        for j in neighbours[i]:
            if not used[j] and not (priority[i]==0 and priority[j]==0):
                representative[j]=i;used[j]=True
    kept=np.flatnonzero(representative==np.arange(len(unique)))
    index=np.searchsorted(kept,representative[inverse])
    result=unique[kept]
    shift=np.linalg.norm(raw-result[index],axis=1)
    report=dict(input_nodes=int(len(raw)),exact_unique_nodes=int(len(unique)),
        output_nodes=int(len(result)),exact_aliases=int(len(raw)-len(unique)),
        roundoff_aliases=int(len(unique)-len(result)),tolerance=float(tolerance),
        maximum_displacement=float(shift.max(initial=0.)),
        original_cartesian_sha256=digest(raw.astype("<f8").tobytes()),
        resulting_cartesian_sha256=digest(result.astype("<f8").tobytes()))
    return result,index,report,first[kept]

def angular_nodes(nq):
    angles,scalar_report=scalar_nodes(physical.angular_stations(nq),
        2*np.pi*np.arange(4)/4,2*np.pi)
    # Distinct retained angles remain on every side row. In particular no
    # small boundary chord is used as a reason to delete an angular station.
    return angles,dict(scalar=scalar_report)

def face_layout(name,nr,angles):
    boundary=carrier.support(angles)[0]
    points=[np.array([[0.,0.],[0.,.75]])]
    priorities=[np.ones(2,int)]
    rings=np.linspace(0.,1.,max(5,nr//2)+1)[1:-1]
    for radius in rings:
        xy=radius*boundary
        if name=="top":
            xy=xy[(abs(xy[:,0])>=.395)|(abs(xy[:,1])>=3*native.W)]
        points.append(xy);priorities.append(np.full(len(xy),2,int))
    report={}
    if name=="top":
        named_x=[-.395,-.3945,-.394,-.268,-.2675,-.267,-.141,-.1405,-.14,
                 -.13999,0.,.13999,.14,.1405,.141,.267,.2675,.268,.394,.3945,.395]
        named_y=np.r_[native.grid(1),native.GRIP_Y+np.array([-.00015,0.,.00015])]
        x,report["x"]=scalar_nodes(np.linspace(-.395,.395,2*nr+1),named_x)
        y,report["y"]=scalar_nodes(np.linspace(-3*native.W,3*native.W,2*nr+1),named_y)
        xx,yy=np.meshgrid(x,y,indexing="ij")
        grid=np.column_stack((xx.ravel(),yy.ravel()))
        points.append(grid);priorities.append(np.ones(len(grid),int))
    else:
        for x,y,r in carrier.MARKS:
            ang=np.arange(24)*2*np.pi/24
            points.append(np.array([[x,y]]));priorities.append(np.ones(1,int))
            for factor in (.5,1.):
                mark=np.column_stack((x+factor*r*np.cos(ang),y+factor*r*np.sin(ang)))
                points.append(mark);priorities.append(np.ones(len(mark),int))
    before=sum(len(a) for a in points);points.append(boundary)
    priorities.append(np.zeros(len(boundary),int))
    xy,index,report["cartesian"],_=point_union(np.vstack(points),before,np.concatenate(priorities))
    rim=index[before:]
    triangulation=Delaunay(xy)
    triangles=triangulation.simplices.copy()
    a,b,c=(xy[triangles[:,j]] for j in range(3))
    sign=(b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(b[:,1]-a[:,1])*(c[:,0]-a[:,0])
    wrong=sign<0
    triangles[wrong]=triangles[wrong][:,[0,2,1]]
    if name=="bottom":triangles=triangles[:,[0,2,1]]
    report["qhull_coplanar_entries"]=int(len(triangulation.coplanar))
    report["rim_repeated_indices"]=int(len(rim)-len(np.unique(rim)))
    return xy,triangles,rim,report

def record_mesh(nr,nq,facts):
    if AUDIT_PATH is None:return
    key=str(nr)+":"+str(nq)
    if key in _CONSTRUCTIONS:return
    _CONSTRUCTIONS[key]=dict(radial=nr,angular=nq,topology=facts)
    value=dict(schema="run153-actual-material-mesh-constructions-v1",
        scope="Only actual meshes constructed by the full original scientific schedule; no preflight.",
        epsilon_factor=EPS_FACTOR,constructions=list(_CONSTRUCTIONS.values()))
    target=Path(AUDIT_PATH);target.parent.mkdir(parents=True,exist_ok=True)
    temp=target.with_suffix(".partial")
    temp.write_text(json.dumps(value,sort_keys=True,separators=(",",":"))+"\n")
    temp.replace(target)

class Mesh(original.Mesh):
    def __init__(self,nr,nq,phases=(0.,1.)):
        nr,nq=int(nr),int(nq)
        angles,angular_report=angular_nodes(nq)
        top,ft,rt,top_report=face_layout("top",nr,angles)
        bottom,fb,rb,bottom_report=face_layout("bottom",nr,angles)
        labels=[np.full(len(top),"top"),np.full(len(bottom),"bottom")]
        aa=[top[:,0],bottom[:,0]];uu=[top[:,1],bottom[:,1]]
        faces=[ft,fb+len(top)]
        rows=[rt];offset=len(top)+len(bottom)
        meridians,meridian_report=scalar_nodes(
            physical.meridian_stations(max(16,nr//2)),
            np.r_[np.array([0.,carrier.ETA,1-carrier.ETA,1.])/2,
                  1-np.array([0.,carrier.ETA,1-carrier.ETA,1.])/2])
        for su in meridians[1:-1]:
            labels.append(np.full(len(angles),"side"))
            aa.append(np.full(len(angles),su));uu.append(angles)
            rows.append(offset+np.arange(len(angles)));offset+=len(angles)
        rows.append(rb+len(top))
        for a,b in zip(rows,rows[1:]):
            next_a=np.roll(a,-1);next_b=np.roll(b,-1)
            faces.extend((np.column_stack((a,b,next_b)),np.column_stack((a,next_b,next_a))))
        self.labels=np.concatenate(labels);self.a=np.concatenate(aa);self.u=np.concatenate(uu)
        self.faces=np.asarray(np.vstack(faces),dtype="<i4")
        self.sign=np.where(self.labels=="bottom",-1.,1.)
        edges=np.vstack((self.faces[:,:2],self.faces[:,1:],self.faces[:,[2,0]]))
        self.edges,index,count=np.unique(np.sort(edges,axis=1),axis=0,return_inverse=True,return_counts=True)
        balance=np.bincount(index,weights=np.sign(edges[:,1]-edges[:,0]))
        nv=len(self.a)
        graph=coo_matrix((np.ones(len(self.edges)),self.edges.T),shape=(nv,nv)).tocsr()
        self.q=angles
        self.tip_index=int(np.argmin(np.where(self.labels=="bottom",
            self.a**2+(self.u-.75)**2,np.inf)))
        self.facts=dict(vertices=nv,faces=len(self.faces),edges=len(self.edges),
            components=int(connected_components(graph,directed=False,return_labels=False)),
            euler=nv-len(self.edges)+len(self.faces),wrong_edge_incidence=int(np.sum(count!=2)),
            wrong_edge_orientation=int(np.count_nonzero(balance)),angular_nodes=len(self.q),
            face_i32_sha256=digest(self.faces.tobytes()),
            material_address_sha256=digest(("\n".join(self.labels)).encode()+self.a.astype("<f8").tobytes()+self.u.astype("<f8").tobytes()),
            actual_tip_sample=self.address(self.tip_index),
            pulse_and_taper_knots="Complete original central Cartesian product and all named original pulse/taper/grip/mark points; floating aliases coalesced before triangulation",
            roundoff_union=dict(epsilon_factor=EPS_FACTOR,angular=angular_report,
                meridian=meridian_report,top=top_report,bottom=bottom_report),
            scope="One complete indexed three-chart sphere, both Cartesian poles and common unique rims; original geometry guards unchanged")
        record_mesh(nr,nq,self.facts)
