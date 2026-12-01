"""Inner balls about a genuine terminal surface point, with jointly moving surface partners."""
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,total
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import material_label
from r938_certified_inner_hull_volumes_and_complete_target_mixed_supports_of_the_real_helical_endpoints import upnorm
from r938_simultaneous_upper_and_lower_gram_supports_for_four_cubic_cartesian_controls import weights


def normal_triangles(order):
    """Every ray hits a face of the integer cube. Each face is completely triangulated."""
    if order<1:raise ValueError('positive cube subdivision required')
    normals=[];indices={};triangles=[]
    for axis in range(3):
        u,v=[j for j in range(3) if j!=axis]
        for sign in (-1,1):
            grid=np.empty((order+1,order+1),dtype=int)
            for i in range(order+1):
                for j in range(order+1):
                    n=[0,0,0];n[axis]=sign*order;n[u]=2*i-order;n[v]=2*j-order
                    key=tuple(n)
                    if key not in indices:
                        indices[key]=len(normals);normals.append(key)
                    grid[i,j]=indices[key]
            for i in range(order):
                for j in range(order):
                    a,b,c,d=grid[i,j],grid[i+1,j],grid[i,j+1],grid[i+1,j+1]
                    triangles.extend(((a,b,d),(a,d,c)))
    return np.asarray(normals,dtype=int),np.asarray(triangles,dtype=int)


def select_support(points,normals,triangles,count):
    """Sampled search only. One partner serves all three rays of its triangle."""
    unit=normals/np.linalg.norm(normals,axis=1)[:,None]
    projected=points@unit.T
    ranking=np.argsort(-np.min(projected.max(axis=0)-projected,axis=1),kind='stable')
    diameter=np.linalg.norm(np.ptp(points,axis=0));candidates=[]
    for i in ranking:
        if all(np.linalg.norm(points[i]-points[j])>diameter*.025 for j in candidates):
            candidates.append(int(i))
            if len(candidates)>=count:break
    best=None
    for i in candidates:
        partner=[];scores=[];centered=projected-projected[i]
        for k in range(0,len(triangles),24):
            faces=triangles[k:k+24]
            values=np.min(centered[:,faces],axis=2)
            values[i]=-np.inf
            j=np.argmax(values,axis=0)
            partner.extend(j.tolist());scores.extend(values[j,np.arange(len(j))].tolist())
        score=min(scores)
        if best is None or score>best[0]:best=(score,i,np.asarray(partner),np.asarray(scores))
    return best


def label_at(mesh,i):
    a,s,x,y=mesh.label(int(i))
    return (int(a),int(s),float(x),float(y))


def proposed_centers(mesh,points,order,count,limit):
    n,f=normal_triangles(order)
    _,i,partners,scores=select_support(points,n,f,count)
    labels=[label_at(mesh,i)]
    for k in np.argsort(scores):
        label=label_at(mesh,partners[k])
        if label not in labels:labels.append(label)
        if len(labels)>=limit:break
    return labels


def pack_columns(columns,count):
    columns=[v if isinstance(v,Box) else Box(v) for v in columns]
    return Box(np.column_stack([np.broadcast_to(v.lo,(count,)) for v in columns]),
               np.column_stack([np.broadcast_to(v.hi,(count,)) for v in columns]))


class TerminalDepth:
    def __init__(self,shell,proof,endpoint,order,candidates,initial_upper):
        self.order=order;self.initial_upper=Fraction(initial_upper)
        self.N,self.faces=normal_triangles(order)
        points=shell.end[:,0]+shell.B[:,0]@endpoint
        self.sampled,src,partners,_=select_support(points,self.N,self.faces,candidates)
        # Keep exactly the labels sent to the interval expressions, including
        # the source. No sampled position enters a certified scalar product.
        used,inverse=np.unique(np.r_[src,partners],return_inverse=True)
        self.src=int(inverse[0]);self.partner=inverse[1:]
        self.labels=[label_at(shell.mesh,j) for j in used]
        G=[];B=[]
        for j in range(0,len(used),32):
            sites=[material_label(label) for label in self.labels[j:j+32]]
            M=[Box(np.array([p[k].lo for p in sites]),np.array([p[k].hi for p in sites])) for k in range(3)]
            _,g,b=proof.values(M)
            G.append(pack_columns(g,len(sites)));B.append(pack_columns(b,len(sites)))
        def join(xs):return Box(np.concatenate([v.lo for v in xs]),np.concatenate([v.hi for v in xs]))
        self.G=join(G);self.B=join(B)
        self.normhi=np.nextafter(np.array([float(upnorm(v)) for v in self.N]),np.inf)
        self.rays=self.N[self.faces]
        self.db=self.B[self.partner]-self.B[self.src]
        self.direction_norm=self.normhi[self.faces]

    def point_rows(self,c):
        x=self.G+total(self.B[:,:,None]*c[None,:,:],axis=1)
        return total((x[self.partner]-x[self.src])[:,None,:]*self.rays,axis=2)

    def report(self,c):
        values=self.point_rows(c).lo
        if not np.all(np.isfinite(values)):raise ArithmeticError('nonfinite outward support boxes')
        # Divide only positive lower bounds by upper norms. Depth itself is
        # nonnegative, including when the selected fan gives a negative row.
        ratios=(Box(np.maximum(values,0.))/Box(self.direction_norm)).lo
        k,j=np.unravel_index(int(np.argmin(ratios)),ratios.shape)
        depth=max(Fraction(0),Fraction(float(ratios[k,j])))
        return dict(terminal_depth_lower=str(depth),initial_depth_upper=str(self.initial_upper),
                    unpaired_image_lower=str(max(Fraction(0),(depth-self.initial_upper)/2)),
                    worst_triangle=int(k),worst_ray=self.rays[k,j].tolist(),
                    minimum_signed_support=float(np.min(values/self.direction_norm)))

    def marked_fan(self):
        return dict(cube_order=self.order,triangle_count=len(self.faces),source=self.labels[self.src],
                    partner_labels=self.labels,partner_index_per_triangle=self.partner.tolist(),
                    rule='both integer triangles of every cell of all six cube faces; a distinct support point per triangle',
                    selection_grid_margin=self.sampled)


def depth_direction(q,gram,physical,peaks,fan,limit,arcs,weight):
    """All Cartesian columns at once, with the same endpoint source and partners."""
    k=q.shape[1];dim=3*k
    ramp=np.clip((np.arange(len(q))-(len(q)-1-3*arcs))/(3*arcs),0.,1.)
    ramp=ramp*ramp*(3.-2.*ramp)
    a=[];rhs=[]
    def add(group,value,J):
        v=np.zeros(2*dim+5);w=J.ravel()/peaks[group]
        v[:dim]=w;v[dim:2*dim]=-w;v[2*dim+group]=-1.
        a.append(v);rhs.append(-value/peaks[group])
    for value,e,sign,J,origin in gram:
        jac=np.einsum('h,hij->ij',ramp[3*e:3*e+4],J)
        add(0 if sign==1 else 3,value-np.sum(J*origin),jac)
    for group,value,e,h,J in physical:
        if group in (1,2):add(group,value,float(weights(h)@ramp[3*e:3*e+4])*J)
    initial=fan.point_rows(q[-1]).lo
    grad=fan.db[:,None,:,None]*fan.rays[:,:,None,:]
    for f in range(len(fan.faces)):
        for j in range(3):
            v=np.zeros(2*dim+5);v[:dim]=-grad.lo[f,j].ravel();v[dim:2*dim]=grad.hi[f,j].ravel()
            v[-1]=fan.direction_norm[f,j];a.append(v);rhs.append(initial[f,j])
    objective=np.r_[np.full(2*dim,.0003),1.,.42,.52,.38,-weight/.1]
    fit=linprog(objective,A_ub=np.asarray(a),b_ub=rhs,bounds=[(0.,limit)]*(2*dim)+[(0.,1.07)]*4+[(-.2,.25)],method='highs')
    info=dict(status=int(fit.status),message=fit.message,inner_product_rows=3*len(fan.faces),
              centroid_or_alignment_used=False,all_cartesian_components=dim,terminal_arcs=arcs)
    if not fit.success:return None,info
    delta=(fit.x[:dim]-fit.x[dim:2*dim]).reshape(k,3)
    info.update(proposed_depth=float(fit.x[-1]),physical_epigraphs=fit.x[-5:-1].tolist())
    return ramp[:,None,None]*delta,info
