"""Renew the material chord and an actual inner endpoint hull as the terminal Cartesian controls move."""
from fractions import Fraction
import numpy as np
from r938_actual_inner_facet_chains_at_moving_material_points_of_the_cubic_helix import Facets
from r938_certified_terminal_hull_depth_and_joint_cartesian_motion_of_its_inner_support_fan import pack_columns
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import EndValues,material_label,cartesian,norm,dot
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import frames


def add_vector(six,q):
    return [dot(six,q[:,k]) for k in range(3)]


class CubicEnd:
    def __init__(self,mesh,endpoint,state,fresh,radius):
        old=np.asarray(state['original_controls'])[-1]
        table=np.concatenate((old[:-6],np.zeros((7,3)),old[-6:]))
        params=dict(state,jet_support_radius=state['original_radius'])
        self.core=EndValues(mesh,params,endpoint,table,frames(state['original_centers']),
                            frames(state['received_adjacent_centers']),state['received_adjacent_radius'])
        self.first=np.asarray(state['received_changes'])[-1]
        self.layers=[(frames(state[k+'_centers']),state[k+'_radius'],np.asarray(state[key])[-1])
                     for k,key in (('received_affine','received_affine'),('received_final','received_final_layer'),
                                   ('received_outer','received_outer_layer'),('new','new_controls'))]
        self.frames=frames(fresh);self.radius=radius;self.cache={}

    def point(self,label):
        label=tuple(label)
        if label in self.cache:return self.cache[label]
        M=material_label(label);f,g=self.core.positions(M,self.first)
        for frame,r,q in self.layers:
            b=f+[y-x for x,y in zip(f,g,strict=True)]+cartesian(M,frame,r)
            g=[y+d for y,d in zip(g,add_vector(b,q),strict=True)]
        self.cache[label]=(f,g,g+cartesian(M,self.frames,self.radius))
        return self.cache[label]

    def pair(self,labels,q):
        pts=[]
        for label in labels:
            f,g,b=self.point(label)
            pts.append((f,[y+d for y,d in zip(g,add_vector(b,q),strict=True)]))
        values=[norm([a-b for a,b in zip(pts[0][j],pts[1][j],strict=True)]) for j in (0,1)]
        a,b=values
        return max(Fraction(0),(Fraction(float(a.lo))-Fraction(float(b.hi)))/2,
                   (Fraction(float(b.lo))-Fraction(float(a.hi)))/2)


class MovingHull(Facets):
    def __init__(self,state,fresh,radius):
        current=state['current_facet_chain'];src=int(current['source_index'])
        use=sorted({src}|{i for face in current['oriented_faces'] for i in face})
        self.labels=[tuple(current['labels'][i]) for i in use]
        self.sources=[use.index(src)];self.last=None;self.chain=None
        self.initial_upper=Fraction(state['material_endpoint_comparisons'][-1]['bounds']['facet_chain']['initial_depth_upper'])
        if self.initial_upper!=Fraction(443,5000):
            raise ValueError('different whole initial depth bound')
        scale=1<<int(current['lattice_power'])
        es=Fraction(current['source_error']);ev=Fraction(current['partner_error'])
        lo=[];hi=[]
        for i in use:
            err=es if i==src else ev
            mid=[Fraction(int(z),scale) for z in current['midpoints'][i]]
            lo.append([np.nextafter(float(z-err),-np.inf) for z in mid])
            hi.append([np.nextafter(float(z+err),np.inf) for z in mid])
        self.G=Box(np.array(lo),np.array(hi));frame=frames(fresh);pieces=[]
        for start in range(0,len(use),32):
            labels=self.labels[start:start+32];ps=[material_label(l) for l in labels]
            m=[Box(np.array([p[j].lo for p in ps]),np.array([p[j].hi for p in ps])) for j in range(3)]
            n=len(ps);xy=[self.G[start:start+n,k] for k in range(3)]
            pieces.append(pack_columns(xy+cartesian(m,frame,radius),n))
        self.B=Box(np.concatenate([b.lo for b in pieces]),np.concatenate([b.hi for b in pieces]))
        self.float_base=(self.G.lo+self.G.hi)/2;self.float_basis=(self.B.lo+self.B.hi)/2


def read_end(end,hull,trial,old,labels):
    candidates=list(dict.fromkeys(tuple(map(tuple,pair)) for pair in [old['material_pair'],*labels] if pair))
    chord,witness=max(((end.pair(p,trial),p) for p in candidates),key=lambda v:v[0])
    fac,rows=hull.read(trial)
    image=Fraction(fac['unpaired_image_lower']);D=Fraction(old['initial_diameter_upper'])
    return dict(initial_diameter_upper=str(D),registered_material_lower=str(chord),material_pair=witness,
                material_proved=chord>=3*D/10,radius_097_suffices=Fraction(97,1000)>=D/10,
                image_lower=str(image),image_proved=image>0,depth=fac),rows


def load_rows(end,hull,trial,receipt,radius):
    pair=receipt['material_pair'];points=[];jac=[]
    for label in pair:
        f,g,b=end.point(label)
        def mid(box):return float((box.lo+box.hi)/2)
        x=np.array([mid(v) for v in f]);y=np.array([mid(v) for v in g]);B=np.array([mid(v) for v in b])
        points.append((x,y+B@trial));jac.append(B)
    a,b=points
    chord=b[1]-a[1];source=np.linalg.norm(b[0]-a[0]);length=np.linalg.norm(chord)
    D=float(Fraction(receipt['initial_diameter_upper']));rows=[]
    if length>0.:
        raw=.5*abs(source-length)
        der=.5*np.sign(length-source)*(jac[1]-jac[0])[:,None]*(chord/length)[None]
        rows.append((4,(.3*D-raw)/D,(-der/D).ravel()))
    depth,cut=hull.read(trial)
    for dist,grad in cut:
        rows.append((5,(float(hull.initial_upper)+2*radius-dist)/D,(-grad/D).ravel()))
    return rows


def area_move(block,rule,table,labels,gain):
    # This is an actual finite change of the shared terminal coefficient. The radius
    # and displacement certificates are subsequently recomputed on these coefficients.
    ids=np.asarray([block.index[tuple(l)] for l in rule[0]],int)
    q=table[-1];baseline=block.C[-1];B=block.basis.full
    x=baseline+B@q
    i,j=[block.index[tuple(k)] for k in labels]
    axis=x[j,0]-x[i,0];length=np.linalg.norm(axis)
    if length==0.:raise ArithmeticError('zero area axis')
    axis=axis/length;origin=x[i,0];P=np.eye(3)-axis[:,None]*axis[None,:]
    cross0=np.cross(block.mesh.f[ids,1],block.mesh.f[ids,2])
    cross=np.cross(x[ids,1],x[ids,2]);weight=rule[1]
    square=np.sum(cross**2,axis=1);parallel=(cross@axis)**2
    perpendicular=np.maximum(0.,square-parallel);target=float(weight@np.linalg.norm(cross0,axis=1))
    def area(lam):return float(lam*(weight@np.sqrt(perpendicular+lam**2*parallel)))
    lo,hi=0.,1.
    for _ in range(24):
        if area(hi)>=target:break
        hi*=2.
    if not area(hi)>=target:raise ArithmeticError('failed to bracket the positive finite area root')
    for _ in range(46):
        mid=(lo+hi)/2.
        if area(mid)<target:lo=mid
        else:hi=mid
    root=(lo+hi)/2.;lam=1.+gain*(root-1.);mat=np.eye(3)+(lam-1.)*P
    updated=table.copy();updated[-1]=q@mat
    updated[-1,:3]+=mat-np.eye(3)
    updated[-1,3]+=origin-origin@mat
    return updated,dict(rule_points=len(ids),starting_area=area(1.),reference=target,
                        positive_root=root,applied=lam,areas=(area(root),area(lam)),
                        source_label=labels[0],target_label=labels[1])


def area_observations(models,rules,table):
    result=[]
    for (_,blocks),rule in zip(models,rules,strict=True):
        block=blocks[max(blocks)];ids=np.asarray([block.index[tuple(l)] for l in rule[0]],int)
        first=block.mesh.f[ids,1:3]
        terminal=block.C[-1,ids,1:3]+block.basis.full[ids,1:3]@table[-1]
        def area(T):return float(rule[1]@np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1))
        a=area(first);b=area(terminal)
        result.append(dict(rule_points=len(ids),reference_area=a,physical_endpoint_area=b,
                           ratio=b/a,whole_surface_quadrature_error_enclosed=False))
    return result
