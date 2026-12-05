"""Build affine finite-cone data for real normal polynomial world columns.
The current world is frozen only for the connection and tangent chord foot;
both endpoints and all six true world derivatives use the actual new columns.
"""
import numpy as np
from r938_control_finite_cartesian_shape_changes_with_the_actual_covariant_accelerations_and_two_moving_normal_ball_tests import Bends

def separated_sites(X,scores,allowed,count,spacing,fraction):
    scores=np.where(allowed,np.asarray(scores,dtype=float),-np.inf)
    if not np.any(allowed):raise ArithmeticError('No movable actual finite-curvature site')
    floor=fraction*float(np.max(scores));selected=[]
    for unused in range(count):
        point=int(np.argmax(scores))
        if not np.isfinite(scores[point]) or scores[point]<floor:break
        selected.append(point)
        scores[np.linalg.norm(X-X[point],axis=1)<spacing]=-np.inf
    if not selected:raise ArithmeticError('Empty actual finite-curvature selection')
    return np.asarray(selected,dtype=int)

def normal_bending_block(W,B,normals,sites,radius):
    """B has six scalar material jets, and each coefficient displaces along normals[m]."""
    sites=np.asarray(sites,dtype=int);curves=Bends(W[:,sites],radius,np.array([0.,np.pi/4,np.pi/2]))
    columns=len(normals);D=np.empty((len(curves.base),3,columns));dL=np.empty((len(curves.base),columns))
    for m in range(columns):
        derivative=B[:,sites,m,None]*normals[m][None,None,:]
        D[:,:,m],dL[:,m]=curves.column(derivative)
    return curves.base,D,np.ones(len(curves.base)),dL,'curvature'

def select_ordered_chords(W,N,hard,pairs,radius,minimum_distance,count,spacing):
    X=np.vstack((W[0],hard[0]));normal=np.vstack((N,hard[1]))
    indices=np.asarray(pairs)[:,:2].astype(int)
    indices=np.asarray(list(dict.fromkeys(map(tuple,indices))),dtype=int).reshape(-1,2)
    D=X[indices[:,1]]-X[indices[:,0]];d2=np.sum(D*D,axis=1)
    score=np.where(d2>minimum_distance**2,
        2*radius*abs(np.sum(normal[indices[:,0]]*D,axis=1))/np.maximum(d2,1e-300)-1,-np.inf)
    selected=[];reads=[]
    for index in np.argsort(score)[::-1]:
        if not np.isfinite(score[index]):break
        i,j=map(int,indices[index])
        if any((i,j)!=(q,p) and np.linalg.norm(X[i]-X[p])+np.linalg.norm(X[j]-X[q])<spacing for p,q in selected):continue
        selected.append((i,j));reads.append(float(score[index]))
        if len(selected)>=count:break
    if not selected:raise ArithmeticError('No separated nonzero ordered chord')
    return np.asarray(selected,dtype=int),np.asarray(reads)

def normal_ordered_chord_block(W,N,B,normals,hard,pairs,radius,name):
    """No fabricated hard second jets: a fixed hard source needs only its true tangent plane."""
    X=np.vstack((W[0],hard[0]));normal=np.vstack((N,hard[1]));nodes=len(W[0]);columns=len(normals)
    pairs=np.asarray(pairs,dtype=int);base=[];derivative=[];linear=[]
    zero=np.zeros((columns,3))
    for i,j in pairs:
        chord=X[j]-X[i];d2=float(chord@chord)
        if d2<=0:raise ArithmeticError('Zero ordered chord')
        foot=chord-normal[i]*float(normal[i]@chord)
        source=B[0,i,:,None]*normals if i<nodes else zero
        target=B[0,j,:,None]*normals if j<nodes else zero
        delta=target-source
        if i<nodes:
            P=W[1:3,i];eta=np.linalg.solve(P@P.T,P@chord)
            moving_foot=(eta[0]*B[1,i]+eta[1]*B[2,i])[:,None]*normals
        else:moving_foot=zero
        base.append(2*radius*(chord-foot)/d2)
        derivative.append((2*radius*(delta-moving_foot)/d2).T)
        linear.append(2*(delta@chord)/d2)
    return np.asarray(base),np.asarray(derivative),np.ones(len(base)),np.asarray(linear),name

def scale_blocks(blocks,scale):
    scale=np.asarray(scale)
    return [(A,D*scale[None,None,:],L,dL*scale[None,:],name) for A,D,L,dL,name in blocks]
