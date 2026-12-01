"""Certified rotation-cube lower bounds and explicit upper poses for a complete finite material pool."""
from collections import deque
from fractions import Fraction
from itertools import product
import numpy as np
from scipy.spatial.transform import Rotation
from r938_rotation_cell_material_weights_and_their_cartesian_derivatives import (
    integer_coordinates,matrix,controls,pose_num,finite_upper,contacts,davenport,linear_controls,cell_data)

def rounded_pose(rotation):
    # Rotation instances here use active column-vector rotations, as in the homogeneous quadratic.
    q=Rotation.from_matrix(rotation).as_quat()
    x,y,z,w=[int(v) for v in np.rint(q*(1<<26))]
    n=w*w+x*x+y*y+z*z
    return n,[[n-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],
              [2*(x*y+z*w),n-2*(x*x+z*z),2*(y*z-x*w)],
              [2*(x*z-y*w),2*(y*z+x*w),n-2*(x*x+y*y)]]

def residuals(a,b,parity,pose):
    den,R=pose
    P=a.copy();P[:,0]*=parity
    return b-P@(np.asarray(R,dtype=float).T/den)

def sylvester(A):
    h=[r.copy() for r in A];prev=1
    for k in range(4):
        d=h[k][k]
        if d<=0:return False
        for i in range(k+1,4):
            for j in range(k+1,4):h[i][j]=(d*h[i][j]-h[i][k]*h[k][j])//prev
        prev=d
    return True

def fit_pool(x,y,threshold,budget,seeds=(),max_depth=14):
    # All returned indices refer to this actual supplied material pool.
    x=np.asarray(x,dtype=float);y=np.asarray(y,dtype=float)
    scale,A,B=integer_coordinates(x,y);threshold=Fraction(threshold)
    final=[]
    for parity in (1,-1):
        weights=[];matrices=[];cache={};upper=None;upperpose=None
        def weight(ids,mass):
            key=(tuple(map(int,ids)),tuple(map(int,mass)))
            j=cache.get(key)
            if j is None:
                if any(i<0 or i>=len(x) for i in key[0]):raise ValueError('cell points outside this pool')
                H=matrix(A,B,scale,*key,threshold,parity)
                j=len(weights);cache[key]=j;weights.append(key);matrices.append(H)
            return j
        def center_candidate(pose):
            nonlocal upper,upperpose
            z=residuals(x,y,parity,pose)
            ids,mass,c=contacts(z);j=weight(ids,mass)
            observed=float(np.max(np.sum((z-c)**2,axis=1)))
            if upper is None or observed<float(upper)*(1+1.e-10):
                u,bb=finite_upper(A,B,scale,parity,pose,c)
                if upper is None or u<upper:
                    upper=u;upperpose=dict(norm=pose[0],numerator=pose[1],translation_numerators=bb,translation_scale=scale)
            return j
        # Start with the registered rotation on all labels. One such orientation is a candidate upper pose.
        D=np.diag([parity,1,1]);a=(x-x.mean(axis=0))@D
        m,_,v=np.linalg.svd(a.T@(y-y.mean(axis=0)))
        sign=np.array([1.,1.,np.sign(np.linalg.det(m@v))]);proper=(m*sign)@v
        pose=rounded_pose(proper.T)
        tight=center_candidate(pose)
        qq=Rotation.from_matrix(proper.T).as_quat()[[3,0,1,2]]
        chart=int(np.argmax(abs(qq)));free=[i for i in range(4) if i!=chart]
        search_depth=10
        ix=np.clip(np.floor((qq[free]/qq[chart]+1.)*(1<<(search_depth-1))),0,(1<<search_depth)-1).astype(int)
        tight_cell=(chart,search_depth,tuple(map(int,ix)))
        for ids,mass in seeds:
            if len(ids) and sum(mass)>0:weight(ids,mass)
        # Reuse any single exact global weight first; per-cell weights remain available on both components.
        always=next((k for k,M in enumerate(matrices) if sylvester(M)),None)
        walk=deque((axis,0,(0,0,0)) for axis in range(4));leaves=[];front=[];near=[]
        visits=0;upper_passed=upper<threshold**2
        if always is not None:
            leaves=[(axis,0,(0,0,0),always,'sylvester') for axis in range(4)];walk.clear()
        while walk and visits<budget and not upper_passed:
            axis,depth,index=walk.popleft();visits+=1
            cell=(axis,depth,index);covered=None
            # Recently active witnesses and the initial few supports usually cover the easy rotation boxes.
            candidates=list(dict.fromkeys([*range(min(4,len(weights))),*range(max(0,len(weights)-6),len(weights))]))
            for j in candidates:
                if min(controls(matrices[j],*cell))>0:
                    covered=j;break
            if covered is None:
                j=center_candidate(pose_num(*cell));H=matrices[j]
                if min(controls(H,*cell))>0:covered=j
                else:
                    lo=min(controls(H,*cell))
                    mass=sum(weights[j][1])
                    den,_,_=cell_data(*cell)
                    normalized=float(Fraction(lo,4*den**2*scale**2*mass**2*threshold.denominator**2))
                    near.append((normalized,cell,j))
                    if depth>=max_depth:front.append(cell)
                    else:
                        for offset in product((0,1),repeat=3):
                            walk.append((axis,depth+1,tuple(2*i+o for i,o in zip(index,offset))))
                upper_passed=upper<threshold**2
            if covered is not None:leaves.append((*cell,covered,'bernstein'))
        front.extend(walk)
        local_near=sorted(near,key=lambda v:(-v[1][1],v[0]))[:15]
        local_near.insert(0,(0.,tight_cell,tight))
        final.append(dict(parity=parity,visits=visits,covered=not front and not upper_passed,
            pending=front,leaves=leaves,weights=[{'ids':i,'mass':w} for i,w in weights],
            near=local_near,exact_upper_squared=[upper.numerator,upper.denominator],
            explicit_upper_pose=upperpose,strict_upper_below_threshold=upper_passed))
    return dict(threshold=[threshold.numerator,threshold.denominator],parts=final,
                all_rotations_excluded=all(v['covered'] for v in final),
                finite_upper_below_threshold=any(v['strict_upper_below_threshold'] for v in final))

def witness_gradients(mesh,ids,packet,cover):
    x=mesh.f[ids,0];y=packet[0][ids,0];rows=[]
    target=float(Fraction(*cover['threshold']));Jlen=3*mesh.nvar
    for part in cover['parts']:
        p=part['parity']
        for _,cell,j in part['near'][:3]:
            weight=part['weights'][j];ii=list(weight['ids']);mass=weight['mass']
            b=mesh.b[ids[ii],0];dy=np.zeros((len(ii),3,Jlen))
            for axis in range(3):dy[:,axis,axis::3]=b
            w=np.asarray(mass,dtype=float);w/=w.sum()
            A=x[ii].copy();B=y[ii].copy();A[:,0]*=p
            A-=w@A;B-=w@B
            S=np.sum(w*(np.sum(A*A,axis=1)+np.sum(B*B,axis=1)))
            K=davenport((A*w[:,None]).T@B)
            H=[[(S-target**2 if i==j else 0.)-2*K[i][j] for j in range(4)] for i in range(4)]
            den,_,_=cell_data(*cell)
            scores=np.array(controls(H,*cell))/(4*den**2)
            G=linear_controls(x[ii],y[ii],np.zeros_like(dy),dy,p,list(range(len(ii))),mass,cell)
            worst=int(np.argmin(scores))
            rows.append((float(scores[worst]),G[worst].reshape(mesh.nvar,3),p,tuple(cell),ii))
    return rows
