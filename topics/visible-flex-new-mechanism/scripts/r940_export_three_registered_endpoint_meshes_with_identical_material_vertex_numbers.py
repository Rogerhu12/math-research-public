"""Write three closed meshes of the released comparison input using identical material indices."""
from pathlib import Path
import hashlib
import json
import numpy as np


def sha(data):
    return hashlib.sha256(data).hexdigest()


def material_vertices(octant):
    xyz=octant.transpose(1,2,0).copy()
    nr,na,_=xyz.shape
    n=4*(na-1)
    axis_err=max(np.max(abs(xyz[:,0,1])),np.max(abs(xyz[:,-1,0])),
                 np.max(abs(xyz[0,:,2])),np.max(abs(xyz[-1,:,:2])),
                 np.ptp(xyz[-1,:,2]))
    assert axis_err<1.e-8 and np.isfinite(xyz).all()
    xyz[:,0,1]=0.;xyz[:,-1,0]=0.;xyz[0,:,2]=0.
    quad,v=np.divmod(np.arange(n),na-1)
    ip=np.where((quad==0)|(quad==2),v,na-1-v)
    sign=np.column_stack((np.where((quad==0)|(quad==3),1.,-1.),
                          np.where(quad<2,1.,-1.),np.ones(n)))
    upper=xyz[:-1,ip]*sign[None,:,:]
    lower=upper[1:][::-1]*np.array([1.,1.,-1.])
    z=xyz[-1,:,2].mean()
    vertices=np.vstack(([0.,0.,-z],lower.reshape(-1,3),upper.reshape(-1,3),[0.,0.,z]))
    return vertices.astype('<f4'),n,2*nr-3,float(axis_err)


def oriented_faces(n,rings):
    j=np.arange(n,dtype=np.int32);nxt=(j+1)%n
    root=1
    faces=[np.stack((j*0,root+nxt,root+j),axis=1)]
    for row in range(rings-1):
        low=1+n*row
        faces.extend((np.stack((low+j,low+nxt,low+n+nxt),axis=1),
                      np.stack((low+j,low+n+nxt,low+n+j),axis=1)))
    low=1+n*(rings-1);tip=1+rings*n
    faces.append(np.stack((low+j,low+nxt,j*0+tip),axis=1))
    faces=np.vstack(faces).astype('<i4')
    oriented=np.vstack([faces[:,pair] for pair in ([0,1],[1,2],[2,0])])
    direction=np.where(oriented[:,0]<oriented[:,1],1,-1)
    undirected=np.sort(oriented,axis=1)
    cost=np.lexsort((undirected[:,1],undirected[:,0]))
    ordered=undirected[cost].reshape(-1,2,2)
    assert np.all(ordered[:,0,:]==ordered[:,1,:])
    assert np.all(np.any(ordered[1:,0,:]!=ordered[:-1,0,:],axis=1))
    assert np.all(direction[cost].reshape(-1,2).sum(1)==0)
    assert tip+1-len(ordered)+len(faces)==2
    return faces


def export(octant,clock,faces):
    vertices,n,rings,axis_err=material_vertices(octant)
    if faces is None:
        faces=oriented_faces(n,rings)
    assert faces.max()==len(vertices)-1
    # Recheck after the 32-bit serialization conversion.
    tri=vertices[faces].astype(float)
    normals=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
    double_areas=np.linalg.norm(normals,axis=1)
    volume=np.sum(np.einsum('ij,ij->i',tri[:,0],normals))/6.
    assert double_areas.min()>0 and volume>0
    header=('ply\nformat binary_little_endian 1.0\n'
            f'element vertex {len(vertices)}\nproperty float x\nproperty float y\nproperty float z\n'
            f'element face {len(faces)}\nproperty list uchar int vertex_indices\nend_header\n').encode()
    body=np.empty(len(faces),dtype=np.dtype([('n','u1'),('ids','<i4',3)],align=False))
    body['n']=3;body['ids']=faces
    output=header+vertices.tobytes()+body.tobytes()
    assert len(output)<5_000_000
    name=f'calibrated-sphere-{clock:03}.ply'
    Path(name).write_bytes(output)
    return faces,dict(clock=clock,filename=name,bytes=len(output),sha256=sha(output),
                      vertices=len(vertices),triangles=len(faces),euler=2,
                      smallest_triangle_double_area=float(double_areas.min()),
                      signed_volume=float(volume),axis_snap_max=axis_err)


def main():
    data=np.load('three-complete-spheres.npz',allow_pickle=False)
    registered=data['registered']
    assert registered.shape==(3,6,3,112,121) and np.array_equal(data['clocks'],[0,71,142])
    assert np.max(abs(data['v'][-1]-1))<1.e-14 and data['v'][0]==0.
    out=[];faces=None
    for octant,clock in zip(registered[:,0],data['clocks']):
        faces,record=export(octant,int(clock),faces)
        print('CLOSED_MESH',json.dumps(record),flush=True)
        out.append(record)
    Path('calibrated-sphere-index.json').write_text(json.dumps(out,indent=2))

if __name__=='__main__':
    main()
