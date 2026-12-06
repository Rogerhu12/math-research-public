"""Read the terminal spindle on its six retained layouts and its two newly accepted full material maps."""
import json,sys
from pathlib import Path
import numpy as np
import r940_correct_the_lower_focal_bands_and_the_actual_closed_area_on_three_spindle_frames_with_flattened_quadratics_and_independent_low_curvature_displacements as previous


def closed_mean_curvature(mesh):
    X=np.asarray(mesh["X"],float)
    F=np.asarray(mesh["F"],int).copy()
    faces=np.arange(len(F))
    edge=np.concatenate([F[:,[j,(j+1)%3]] for j in range(3)],axis=0)
    owner=np.tile(faces,3)
    lo=edge.min(axis=1);hi=edge.max(axis=1)
    order=np.lexsort((hi,lo));lo=lo[order];hi=hi[order]
    key=np.column_stack((lo,hi))
    starts=np.r_[0,np.flatnonzero(np.any(key[:-1]!=key[1:],axis=1))+1,len(key)]
    counts=np.diff(starts)
    if not np.all(counts==2):
        return dict(valid=False,unpaired=int(np.sum(counts!=2)))
    pair=order.reshape(-1,2)
    face=owner[pair]
    signs=np.where(edge[:,0]<edge[:,1],1,-1)
    ratio=-signs[pair[:,0]]*signs[pair[:,1]]
    if np.all(ratio==1):
        orientation=np.ones(len(F),dtype=np.int8)
    else:
        from scipy.sparse import coo_matrix
        from scipy.sparse.csgraph import breadth_first_order
        adj=coo_matrix((np.r_[ratio,ratio],(face.ravel(order='F'),face[:,::-1].ravel(order='F'))),
                       shape=(len(F),len(F))).tocsr()
        b,pred=breadth_first_order(adj,0,directed=False)
        if len(b)!=len(F):return dict(valid=False,disconnected=True)
        orientation=np.ones(len(F),dtype=np.int8)
        for child in b[1:]:
            parent=pred[child];orientation[child]=orientation[parent]*adj[child,parent]
        if np.any(orientation[face[:,0]]*orientation[face[:,1]]!=ratio):
            return dict(valid=False,oriented=False)
    a,b,c=X[F].transpose(1,0,2)
    normal=np.cross(b-a,c-a);double_area=np.linalg.norm(normal,axis=1)
    if np.min(double_area)<=0:return dict(valid=False,zero_faces=int(np.sum(double_area==0)))
    signed_volume=float(np.einsum("ij,ij,i->",a,normal,orientation)/6)
    if signed_volume<0:orientation=-orientation
    n=orientation[:,None]*normal/double_area[:,None]
    left,right=face.T
    e=X[edge[pair[:,0],1]]-X[edge[pair[:,0],0]]
    length=np.linalg.norm(e,axis=1)
    direction=e*orientation[left,None]/length[:,None]
    angle=np.arctan2(np.einsum("ij,ij->i",direction,np.cross(n[left],n[right])),np.einsum("ij,ij->i",n[left],n[right]))
    return dict(valid=True,outward_volume=abs(signed_volume),integral=float(.5*np.dot(length,angle)),edges=len(pair))

def diagnostic(world,mesh):
    X=world['W'][0]
    small=world['x']<=min(world['x'])+1e-10
    sign=np.sum(world['N'][small,:2]*X[small,:2],axis=1)
    K=world['K'];density=np.sqrt(np.linalg.det(world['G']))
    rule=previous.area.weights(world['x'],world['u'])
    if min(sign)*max(sign)>0:
        smooth=(np.sign(sign[0])*rule@(density*np.mean(K,axis=1))).tolist()
    else:smooth=None
    return dict(smooth_free_half=smooth,whole_dihedral=closed_mean_curvature(mesh))


def main(cfg,src,out):
    op=cfg['anchors']['8']
    maxima=[];measure=[]
    for item in op['inputs']:
        with np.load(src/item['world']) as f:maxima.append(float(np.max(abs(f['K']))))
    if abs(max(maxima[:6])-op['old_six_max'])>6e-8 or max(abs(np.array(maxima[6:])-op['new_two_max']))>6e-8:
        raise ArithmeticError(('The terminal curvature world or its two new material labels changed',maxima))
    op['curvature_audit']=maxima
    actual_read=previous.read_anchor
    def read(cfg,src,out,j):
        hard,data,meshes,states,reference=actual_read(cfg,src,out,j)
        cover=previous.ordered.hard_cover.Cover((hard['X'],hard['N']))
        records=[]
        for i,(d,p) in enumerate(zip(data,states)):
            frame,rays,_,mu,_=p
            ij=np.unravel_index(np.argmax(abs(frame['K'])),frame['K'].shape)
            point,direction=ij;P=frame['X'][point];U=rays[point,:,direction]@frame['T'][point]
            rr=dict(layout=i,material=[float(d['x'][point]),float(d['u'][point])],point=P.tolist(),normal=frame['N'][point].tolist(),
                    unit_principal_direction=(U/np.linalg.norm(U)).tolist(),signed_curvature=float(frame['K'][ij]),
                    metric_peak=float(np.max(abs(mu))),lower_support_room=float(P[2]-.05),
                    conservative_cap_clearance=float(cover.lower(P,.27)))
            if 'source_x' in d:rr['parent_material']=[float(d['source_x'][point]),float(d['source_u'][point])]
            records.append(rr)
            measure.append(dict(stage="before",layout=i,**diagnostic(d,meshes[i])))
        (out/'terminal-eight-signed-focal-points-and-room.json').write_text(json.dumps(records,allow_nan=False))
        print('REGISTERED_TERMINAL_EIGHT_LOCATIONS',json.dumps(records,allow_nan=False),flush=True)
        return hard,data,meshes,states,reference
    previous.read_anchor=read
    previous.main(cfg,src,out)
    last=sorted(out.glob("accepted-joint-bending-area-contact-8-*.npz"),key=lambda p:int(p.stem.split("-")[-1]))
    if last:
        j=int(last[-1].stem.split("-")[-1])
        for i in range(len(op["inputs"])):
            world=previous.area.read(out,f"joint-bending-area-world-8-{j}-{i}.npz")
            mesh=previous.area.read(out,f"joint-bending-area-mesh-8-{j}-{i}.npz")
            measure.append(dict(stage="final",layout=i,**diagnostic(world,mesh)))
    (out/"material-quadratures-and-full-oriented-dihedral-mean-curvatures.json").write_text(json.dumps(measure,allow_nan=False))
    print("REGISTERED_MEAN_CURVATURE_DIAGNOSTIC",json.dumps(measure,allow_nan=False),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
