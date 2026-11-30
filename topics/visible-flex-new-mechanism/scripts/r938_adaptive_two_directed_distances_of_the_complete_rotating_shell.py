"""Certificates for both ordered all-time distances of a stationary plus rotating PL shell."""
from fractions import Fraction
from math import isqrt
import numpy as np
from scipy.spatial import cKDTree
from r893_complete_directed_vertices_and_opposite_triangles import SCALE,integer_mesh,nearest

DEN=1<<16


def ceil_norm(d):
    n=np.sum(d*d,axis=-1)
    r=np.sqrt(n).astype(np.int64)
    r-=r*r>n
    r=r+(r*r<n)
    if np.any(r*r<n) or np.any((r>0)&((r-1)*(r-1)>=n)):
        raise ArithmeticError('squared norm rounding is not outward')
    return r


def yaw(p,quadrant,j,n):
    c=n*n-j*j;s=2*j*n;den=n*n+j*j
    for _ in range(quadrant):
        c,s=-s,c
    if (abs(c)+abs(s))*int(np.max(np.abs(p))) >= (1<<61):
        raise ArithmeticError('rotation exceeds the exact integer range')
    out=p.copy()
    out[...,0]=(2*(c*p[...,0]-s*p[...,1])+den)//(2*den)
    out[...,1]=(2*(s*p[...,0]+c*p[...,1])+den)//(2*den)
    return out


def mids(p):
    a,b,c=p[:,0],p[:,1],p[:,2]
    ab=(a+b+1)//2;bc=(b+c+1)//2;ca=(c+a+1)//2
    return [np.stack(t,axis=1) for t in ((a,ab,ca),(ab,b,bc),(ca,bc,c),(ab,bc,ca))]


class Targets:
    def __init__(self,points,faces,ids):
        self.ids=np.asarray(ids,dtype=np.int64)
        self.mesh=integer_mesh(dict(mesh=(points,None,None,None,faces[self.ids])))
        self.tri=self.mesh['vertices'][self.mesh['faces']]
        coords=[self.tri[:,k] for k in range(3)]
        coords.extend((self.tri[:,k]+self.tri[:,(k+1)%3]+1)//2 for k in range(3))
        coords.append((self.tri.sum(axis=1)+1)//3)
        self.points=np.concatenate(coords);self.tree=cKDTree(self.points)

    def upper(self,cloud,goal,extra):
        # All hints only select feasible points. The ultimate upper is an integer test.
        center=cloud.mean(axis=1)
        _,idx=self.tree.query(center,k=1)
        face=idx%len(self.tri)
        ans=ceil_norm(cloud-self.points[idx,None,:]).max(axis=1)+extra
        improve=np.flatnonzero(ans>goal)
        if len(improve):
            for which in range(1+cloud.shape[1]):
                if not len(improve):
                    break
                z=cloud[improve]
                if which==0:
                    new=face[improve].copy()
                else:
                    _,k=self.tree.query(z[:,which-1],k=1)
                    new=k%len(self.tri)
                upper=self.face_bound(z,self.tri[new])+extra[improve]
                hit=upper<ans[improve]
                ans[improve[hit]]=upper[hit]
                face[improve[hit]]=new[hit]
                improve=improve[ans[improve]>goal]
        return ans,self.ids[face]

    @staticmethod
    def face_bound(z,t):
        # Choose a barycentric point for each corner in one common closed face.
        tf=t.astype(float);zf=z.astype(float)
        a,b,c=tf[:,0,None],tf[:,1,None],tf[:,2,None]
        u=b-a;v=c-a;d=zf-a
        dot=lambda x,y:np.sum(x*y,axis=-1)
        uu=dot(u,u);vv=dot(v,v);uv=dot(u,v);du=dot(d,u);dv=dot(d,v)
        det=uu*vv-uv*uv
        safe=np.where(det>0,det,1.)
        raw=np.stack((np.maximum(0,(vv*du-uv*dv)/safe),np.maximum(0,(uu*dv-uv*du)/safe)),axis=-1)
        raw/=np.maximum(1.,raw.sum(axis=-1,keepdims=True))
        w1=np.clip(np.rint(DEN*raw[...,0]),0,DEN).astype(np.int64)
        w2=np.minimum(DEN-w1,np.clip(np.rint(DEN*raw[...,1]),0,DEN).astype(np.int64))
        def feasible(weights):
            x=sum(t[:,j,None,:]*w[...,None] for j,w in enumerate(weights))
            return ceil_norm(z-(x+DEN//2)//DEN)
        best=feasible([DEN-w1-w2,w1,w2])
        for i in range(3):
            j=(i+1)%3
            v=tf[:,j,None]-tf[:,i,None]
            v2=dot(v,v)
            w=np.clip(np.rint(DEN*dot(zf-tf[:,i,None],v)/np.where(v2>0,v2,1.)),0,DEN).astype(np.int64)
            weights=[np.zeros_like(w) for _ in range(3)]
            weights[i]=DEN-w;weights[j]=w
            best=np.minimum(best,feasible(weights))
        return best.max(axis=1)

    def exact(self,p):
        _,k=self.tree.query(p,k=1)
        (n,d,b,bd,fi),opened,skip=nearest(p.tolist(),self.mesh,int(k%len(self.tri)))
        return dict(num=int(n),den=int(d),face=int(self.ids[fi]),bary_numerators=list(b),
                    bary_denominator=bd,faces_visited=opened,subtrees_skipped=skip)


def assess(order,targets,p,quadrant,j,n,depth,goal):
    # Both ordered maxima cover every yaw. Reverse uses the negative of the physical yaw.
    stack=np.concatenate([yaw(p,quadrant,h,n) for h in (j,j+1)],axis=1)
    radius=ceil_norm(p[:,:,:2]).max(axis=1)+1+depth
    debt=(radius+2*n*n-1)//(2*n*n)
    body,active,static=targets
    upper,which=(body if order==0 else active).upper(stack,goal,depth+4+debt)
    mode=np.full(len(p),order,dtype=np.int64)
    if order:
        fixed,face=static.upper(p,goal,np.full(len(p),depth+3,dtype=np.int64))
        use=fixed<upper
        upper[use]=fixed[use];which[use]=face[use];mode[use]=2
    edges=ceil_norm(p-np.roll(p,1,axis=1)).max(axis=1)+2*(1+depth)
    return upper,which,mode,radius,edges


def witness(order,targets,p,quadrant,j,n,depth,origin,address):
    center=(p.sum(axis=0)+1)//3
    moved=yaw(center,quadrant,2*j+1,2*n)
    body,active,static=targets
    results=[(body if not order else active).exact(moved)]
    if order:
        results.append(static.exact(center))
    distances=[Fraction(z['num'],z['den']) for z in results]
    sq=min(distances)
    lb=max(0,isqrt(sq.numerator//sq.denominator)-depth-4)
    return dict(lower_units=lb,face=int(origin),triangle_depth=depth,base4_children=int(address),
                source='centroid of dyadic source subtriangle on original binary mesh',
                rotated_angle_quadrant=quadrant,tan_parameter_fraction=[2*j+1,2*n],
                rotation_is_negative_physical_yaw=bool(order),attaining_opposite_results=results)


def certify(points,faces,piece,prior,order,config,path):
    faces=np.asarray(faces,dtype=np.int64);points=np.asarray(points,dtype=float)
    if not np.isfinite(points).all() or np.max(abs(points))>=8:
        raise ValueError('vertices exceed the checked integer products')
    if piece.shape!=(len(points),) or set(np.unique(piece))!={0,1,2,3,4}:
        raise ValueError('wrong registered shell labels')
    mask=np.all(piece[faces]<=1,axis=1)
    ids=np.flatnonzero(mask);st=np.flatnonzero(~mask)
    if not len(ids) or not len(st):
        raise ValueError('stationary or rotating face set is empty')
    body,active,static=targets=[Targets(points,faces,k) for k in (np.arange(len(faces)),ids,st)]
    source=body.tri[ids]
    dlo=Fraction(prior['reference_PL_D_lower']);dup=Fraction(prior['reference_PL_D_upper'])
    old=Fraction(prior['lower']) if not order else Fraction(0)
    # Integer goal strictly below the ratio cutoff times the lower diameter.
    ratio=Fraction(config['ratio_threshold']);cut=ratio*dlo*SCALE
    goal=(cut.numerator-1)//cut.denominator
    root_n=config['initial_yaw_subdivisions_per_quadrant']
    limit=config['extra_cells_per_root_yaw'];max_s=config['source_depth'];max_y=config['yaw_doublings']
    records=[];probes=[];visited=0;budget_stops=0
    for quadrant in range(4):
        for initial_j in range(root_n):
            stack=[(source,ids,np.zeros(len(ids),dtype=np.int64),initial_j,root_n,0)]
            charged=0;worst=-1;probe=None
            while stack:
                p,who,word,j,n,depth=stack.pop()
                upper,face,mode,radius,edges=assess(order,targets,p,quadrant,j,n,depth,goal)
                visited+=len(who)
                need=upper>goal
                yl=n<root_n*(1<<max_y);sl=depth<max_s
                split_y=need & yl & ((radius>n*edges) | (not sl))
                split_s=need & sl & ~split_y
                # Spend at most the declared number of additional cells in this initial yaw interval.
                # Unexpanded cells retain their genuine single-target-face bound.
                eligible=np.flatnonzero(split_y|split_s)
                if len(eligible):
                    costs=np.where(split_y[eligible],2,4)
                    allowed=np.cumsum(costs)<=limit-charged
                    rejected=eligible[~allowed]
                    budget_stops+=len(rejected)
                    split_y[rejected]=False;split_s[rejected]=False
                    charged+=int(costs[allowed].sum())
                if np.any(split_y):
                    y=split_y
                    for k in (0,1):
                        stack.append((p[y],who[y],word[y],2*j+k,2*n,depth))
                if np.any(split_s):
                    y=split_s
                    for k,part in enumerate(mids(p[y])):
                        stack.append((part,who[y],4*word[y]+k,j,n,depth+1))
                keep=~(split_y|split_s)
                if keep.any():
                    take=np.flatnonzero(keep)
                    one=take[np.argmax(upper[take])]
                    if int(upper[one])>worst:
                        worst=int(upper[one]);probe=(p[one].copy(),quadrant,j,n,depth,int(who[one]),int(word[one]))
                    records.append(np.column_stack([who[take],word[take],np.full(len(take),depth),np.full(len(take),quadrant),
                        np.full(len(take),j),np.full(len(take),n),mode[take],face[take],upper[take]]))
            if probe is None:raise ArithmeticError('missing terminal full-cover cell')
            probes.append(witness(order,targets,*probe))
    arr=np.concatenate(records)
    # Independently total each original material face and each initial yaw interval.
    unit=1<<(2*max_s+max_y)
    mass=np.zeros((4,root_n,len(faces)),dtype=np.int64)
    for level in range(max_y+1):
        m=arr[:,5]==(root_n<<level)
        if np.any(m):
            row=arr[m]
            w=1<<(2*(max_s-row[:,2])+max_y-level)
            np.add.at(mass,(row[:,3],row[:,4]>>level,row[:,0]),w)
    if np.any(mass[:,:,ids]!=unit) or np.any(mass[:,:,st]!=0):
        raise ArithmeticError('incomplete material triangle or yaw-cell partition')
    ub=Fraction(int(arr[:,-1].max()),SCALE)
    w=max(probes,key=lambda a:a['lower_units']);lb=max(old,Fraction(w['lower_units'],SCALE))
    if ub<lb:raise ArithmeticError('inconsistent ordered bounds')
    np.savez_compressed(path,cells=arr)
    return dict(order='base to rotated shell' if order else 'rotated shell to base',lower=str(lb),upper=str(ub),
        ratio_lower=str(lb/dup),ratio_upper=str(ub/dlo),below_threshold=ub<ratio*dlo,
        above_threshold=lb>=ratio*dup,cell_visits=visited,leaf_cells=len(arr),budget_stops=budget_stops,
        unresolved_at_requested_threshold=int(np.sum(arr[:,-1]>goal)),integer_strict_upper_goal=goal,
        original_faces=len(faces),active_faces=len(ids),stationary_faces=len(st),
        previous_lower=str(old),strongest_new_lower=w,all_new_probes=probes,
        all_original_face_by_root_yaw_area_fractions_equal_one=True,table_columns=['source_face','base4_children','triangle_depth','quadrant','j','n','target_mode','target_face','upper_units'])
