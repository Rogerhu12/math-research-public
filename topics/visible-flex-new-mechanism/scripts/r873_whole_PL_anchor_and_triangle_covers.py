"""R873. Cover a whole retained PL surface by triangles and record actual unlabelled anchors."""
from functools import lru_cache

import numpy as np


SCALE = 1 << 28


def integer_vertices(points):
    points = np.asarray(points)
    if points.dtype != np.dtype('float64') or points.ndim != 2 or points.shape[1] != 3:
        raise ValueError('the original binary64 Cartesian vertices are required')
    if not np.isfinite(points).all() or np.max(np.abs(points)) >= 16:
        raise ValueError('outside the documented exact integer range')
    # Multiplication by this power of two is exact for the admitted binary64 coordinates.
    grid = np.ldexp(points, 28)
    return np.floor(grid).astype('<i8'), np.ceil(grid).astype('<i8')


def make_tree(mesh):
    lo, hi = integer_vertices(mesh['points'])
    faces = np.asarray(mesh['faces'])
    if faces.dtype.kind not in 'iu' or faces.ndim != 2 or faces.shape[1] != 3 or len(faces) == 0:
        raise ValueError('the whole original triangle inventory is required')
    if faces.min() < 0 or faces.max() >= len(lo):
        raise ValueError('face outside the received mesh')
    lower = lo[faces].min(axis=1)
    upper = hi[faces].max(axis=1)
    mid = lower + upper
    nodes, links = [], []

    def branch(ids):
        idx = len(links)
        a, b = lower[ids].min(axis=0), upper[ids].max(axis=0)
        nodes.append(np.stack((a,b)))
        links.append((-1,-1,-1))
        if len(ids) == 1:
            links[idx] = (-1,-1,int(ids[0]))
        else:
            axis = int(np.argmax(np.ptp(mid[ids],axis=0)))
            order = ids[np.lexsort((ids, mid[ids,axis]))]
            m = len(order)//2
            links[idx] = (branch(order[:m]),branch(order[m:]),-1)
        return idx

    branch(np.arange(len(faces)))
    return dict(nodes=np.asarray(nodes,dtype='<i8'), links=np.asarray(links,dtype='<i8'),
                faces=np.asarray(faces,dtype='<i8'), low=lo, high=hi)


def marked_vertices(mesh, sites):
    points, labels = np.asarray(mesh['points']), np.asarray(mesh['label'])
    if len(points) != len(labels):
        raise ValueError('the material labels do not match the actual vertices')
    used=np.zeros(len(points),dtype=bool)
    faces=np.asarray(mesh['faces'])
    if faces.dtype.kind not in 'iu' or faces.ndim!=2 or faces.shape[1]!=3 or (
            faces.size==0 or faces.min()<0 or faces.max()>=len(points)):
        raise ValueError('invalid original face index for anchor selection')
    used[faces.ravel()]=True
    groups = [(labels <= 1,2,-1),(labels <= 1,2,1),
              ((labels == 4) & (points[:,1] < 0),2,-1),
              ((labels == 4) & (points[:,1] > 0),2,-1),
              (labels == 2,0,1),(labels == 2,1,1)]
    indices=[]
    for mask,axis,sign in groups:
        ii=np.flatnonzero(mask & used)
        if len(ii)==0:raise ValueError('missing an actual R865 anchor class')
        index=int(ii[np.argmax(sign*points[ii,axis])])
        if index not in indices:indices.append(index)
    if len(indices)<4:raise ValueError('too few distinct actual vertices')
    lo,hi=integer_vertices(points[indices])
    boxes=list(np.stack((lo,hi),axis=1))
    full_lo,full_hi=integer_vertices(points) if sites else (None,None)
    for face,a,b,den in sites:
        if any(type(v) is not int for v in (face,a,b,den)) or not (
                0<=face<len(mesh['faces']) and 1<=den<=2**18 and a>=0 and b>=0 and a+b<=den):
            raise ValueError('invalid whole-face barycentric anchor')
        vertices=np.asarray(mesh['faces'][face])
        weights=np.array([a,b,den-a-b],dtype='<i8')[:,None]
        # |coord|<16 and den<=2**18 keep every sum within signed int64.
        lower=(weights*full_lo[vertices]).sum(axis=0)//den
        upper=-((-(weights*full_hi[vertices]).sum(axis=0))//den)
        boxes.append(np.stack((lower,upper)))
    return dict(vertices=np.asarray(indices,dtype='<i8'), positions=points[indices].copy(),
                additional_barycentric_sites=sites,boxes=np.stack(boxes))


def cell_reader(tree,max_depth):
    if type(max_depth) is not int or not 0<=max_depth<=24:
        raise ValueError('invalid local triangle bisection depth')
    nodes,links,faces,lo,hi=(tree[k] for k in ('nodes','links','faces','low','high'))

    @lru_cache(maxsize=4096)
    def triangle(face,path):
        if path==1:
            return np.stack((lo[faces[face]],hi[faces[face]]),axis=1)
        parent=triangle(face,path//2)
        center=parent[:,0]+parent[:,1]
        # Choose a genuine edge. Its approximate length only controls split order.
        edges=((0,1,2),(1,2,0),(2,0,1))
        i,j,k=max(edges,key=lambda e:sum(int(v)**2 for v in center[e[0]]-center[e[1]]))
        mid=np.stack(((parent[i,0]+parent[j,0])//2,
                      -((-parent[i,1]-parent[j,1])//2)))
        return np.stack((parent[i if path%2==0 else j],mid,parent[k]))

    @lru_cache(maxsize=8192)
    def read(node,path):
        left,right,face=(int(x) for x in links[node])
        if path<1 or path.bit_length()-1>max_depth:
            raise ValueError('bad triangle address')
        if face<0:
            if path!=1:raise ValueError('triangle address at internal tree node')
            return nodes[node],((left,1),(right,1))
        tri=triangle(face,path)
        box=np.stack((tri[:,0].min(axis=0),tri[:,1].max(axis=0)))
        children=() if path.bit_length()-1==max_depth else ((node,path*2),(node,path*2+1))
        return box,children

    return read
