"""A moving, closed oriented inner facet chain built from actual cubic endpoint positions."""
from collections import Counter
from fractions import Fraction
from math import isqrt
import numpy as np
from scipy.spatial import ConvexHull,QhullError
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,total
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import material_label
from r938_certified_terminal_hull_depth_and_joint_cartesian_motion_of_its_inner_support_fan import label_at,pack_columns

def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])

def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))

def sub(a,b):
    return tuple(x-y for x,y in zip(a,b,strict=True))

class Facets:
    def __init__(self,shell,proof,c,source,count,limit,initial_upper):
        self.initial_upper=Fraction(initial_upper)
        mesh=shell.mesh;P=shell.end[:,0]+shell.B[:,0]@c
        # Give the hull the same actual 3D material points as the whole-position solver.
        normals=np.asarray([[a,b,d] for a in range(-4,5) for b in range(-4,5) for d in range(-4,5)
                            if max(abs(a),abs(b),abs(d))==4],dtype=float)
        labels=[label_at(mesh,i) for i in range(len(P))]
        source_id=labels.index(tuple(source))
        n=normals/np.linalg.norm(normals,axis=1)[:,None]
        H=P@n.T;rank=np.argsort(-np.min(H.max(axis=0)-H,axis=1),kind='stable')
        candidates=[source_id]
        for a in rank:
            if all(np.linalg.norm(P[a]-P[b])>.014 for b in candidates):candidates.append(int(a))
            if len(candidates)>=count:break
        # Duplicate maximizers cost no extra boxes. Extra exact contact vertices can change the hull.
        ids=set(np.argmax(H,axis=0).tolist())|set(candidates)
        hull=ConvexHull(P)
        if len(hull.vertices)<=limit:ids.update(map(int,hull.vertices))
        else:
            for i in np.linspace(0,len(hull.vertices)-1,limit,dtype=int):ids.add(int(hull.vertices[i]))
        selected=sorted(ids);self.labels=[labels[i] for i in selected]
        self.sources=[selected.index(i) for i in candidates]
        self.float_base=shell.end[selected,0]
        self.float_basis=shell.B[selected,0]
        G=[];B=[]
        for j in range(0,len(selected),32):
            sites=[material_label(p) for p in self.labels[j:j+32]]
            M=[Box(np.array([z[k].lo for z in sites]),np.array([z[k].hi for z in sites])) for k in range(3)]
            _,g,b=proof.values(M)
            G.append(pack_columns(g,len(sites)));B.append(pack_columns(b,len(sites)))
        def join(xs):
            return Box(np.concatenate([x.lo for x in xs]),np.concatenate([x.hi for x in xs]))
        self.G=join(G);self.B=join(B);self.last=None;self.chain=None

    def read(self,c):
        if self.last is not None and np.array_equal(c,self.last[0]):return self.last[1:]
        self.chain=None;self.last=None
        X=self.G+total(self.B[:,:,None]*c[None,:,:],axis=1)
        scale=1<<38;mid=(X.lo+X.hi)/2
        V=[tuple(map(int,row)) for row in np.rint(scale*mid)]
        err=[sum(max(abs(Fraction(float(l))-Fraction(z,scale)),abs(Fraction(float(h))-Fraction(z,scale)))
                 for l,h,z in zip(lo,hi,pt,strict=True)) for lo,hi,pt in zip(X.lo,X.hi,V,strict=True)]
        none=dict(terminal_depth_lower='0',initial_depth_upper=str(self.initial_upper),unpaired_image_lower='0',
                  selected_material_labels=len(V),source_count=len(self.sources),certified=False)
        try:simplex=ConvexHull(np.asarray(V,dtype=float)/scale).simplices
        except QhullError:
            return dict(none,reason='no proposed hull'),[]
        center=tuple(map(sum,zip(*V,strict=True)));nn=len(V)
        faces=[];edge=Counter()
        for triangle in simplex:
            a,b,d=map(int,triangle);N=cross(sub(V[b],V[a]),sub(V[d],V[a]))
            sign=dot(N,sub(tuple(nn*x for x in V[a]),center))
            if sign==0:return dict(none,reason='zero proposal orientation'),[]
            if sign<0:b,d=d,b;N=tuple(-v for v in N)
            n2=dot(N,N);root=isqrt(n2<<80);upper=root+int(root*root<n2<<80)
            faces.append((a,b,d,N,upper))
            for i,j in ((a,b),(b,d),(d,a)):
                edge[min(i,j),max(i,j)]+=1 if i<j else -1
        if not faces or any(edge.values()):return dict(none,reason='open proposal'),[]
        partner_error=max(err[i] for face in faces for i in face[:3])
        winner=None
        for src in self.sources:
            ds=[dot(N,sub(V[a],V[src])) for a,b,d,N,u in faces]
            if min(ds)<=0:continue
            candidates=[Fraction(x<<40,scale*face[4]) for x,face in zip(ds,faces,strict=True)]
            index=min(range(len(faces)),key=candidates.__getitem__)
            depth=max(Fraction(0),candidates[index]-err[src]-partner_error)
            if winner is None or depth>winner[0]:
                winner=(depth,src,index,candidates[index],candidates)
        if winner is None:return dict(none,reason='no inner source'),[]
        dep,src,k,raw,scores=winner;cut=[]
        P=self.float_base+self.float_basis@c
        for i in sorted(range(len(faces)),key=scores.__getitem__)[:96]:
            a,b,d=faces[i][:3];ids=[a,b,d]
            U=np.stack((P[b]-P[a],P[d]-P[a]),axis=1)
            norm=np.cross(U[:,0],U[:,1]);h=np.linalg.norm(norm)
            if h<=1.e-18:continue
            n=norm/h;distance=float(n@(P[a]-P[src]))
            beta2=np.linalg.lstsq(U,P[src]+distance*n-P[a],rcond=None)[0]
            beta=np.r_[1.-sum(beta2),beta2]
            J=(beta@self.float_basis[ids]-self.float_basis[src])[:,None]*n[None,:]
            cut.append((distance,J))
        report=dict(terminal_depth_lower=str(dep),initial_depth_upper=str(self.initial_upper),
                    unpaired_image_lower=str(max(Fraction(0),(dep-self.initial_upper)/2)),
                    certified=True,source=self.labels[src],limiting_face=[self.labels[i] for i in faces[k][:3]],
                    lattice_power=38,lattice_distance_lower=str(raw),source_error=str(err[src]),
                    partner_error=str(partner_error),triangles=len(faces),oriented_edge_residual=0,
                    selected_material_labels=len(V),source_count=len(self.sources))
        self.chain=dict(labels=self.labels,midpoints=V,lattice_power=38,source_index=src,
                        oriented_faces=[f[:3] for f in faces],source_error=str(err[src]),partner_error=str(partner_error))
        self.last=(c.copy(),report,cut)
        return report,cut
