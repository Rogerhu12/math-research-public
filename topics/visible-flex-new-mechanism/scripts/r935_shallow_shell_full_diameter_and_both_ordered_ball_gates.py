"""Reference diameter and rolling-ball measurements on the entire shallow-capped shell."""
import numpy as np
from scipy.spatial import cKDTree

from r885_complete_named_scientific_operands import aid
from r925_complete_marked_shell_and_both_ordered_phase_balls import ordered_ball_min
from r930_complete_marked_whole_sphere_and_contacts import attach
from r930_registered_cartesian_surface_and_full_orbit import metric,covariance
from r935_shallow_stationary_relief_for_reach_one_tenth import fixed_geometry,ID as CAP
from r935_closed_r937_core_and_two_true_wings import parts,rim_jets,MIRROR
from r935_disconnected_hard_grips_and_bidirectional_whole_image_separation import separation
from r935_ordered_ball_and_reference_diameter_convex_cuts import diameter_pair
from r935_solve_the_actual_radial_peak_on_the_flat_wing_material import fitted
from r935_two_material_coordinates_on_the_actual_broad_shoulder_height import EarlierCloud
from r935_solve_the_full_two_coordinate_and_cartesian_material_on_the_broad_shoulder import geom_compact

RATIO=1/10
GRIP=47/20


def assembly(W,y,p,beta,n):
    def read():
        core=W.orbit(y[:,None],p[None,:],beta)
        exposed=parts(W,p,n,beta)
        caps=[fixed_geometry(W.book,p,n,sign) for sign in (1,-1)]
        rings=np.concatenate((exposed['low'],core['six'],exposed['high']))
        V,f,chi=attach(rings,*caps)
        return dict(core=core,known=exposed,caps=caps,V=V,faces=f,chi=chi)
    return W.book.unit('full shallow-capped sphere, same material reference at every phase',
        [CAP,W.tag(),aid(y),aid(p),float(beta),n],read)


class Phase:
    def __init__(self,shell,grid,beta):
        o=grid.observer
        self.beta=beta
        full=assembly(shell,o.y,o.p,beta,max(4,o.order+3))
        self.base=np.ascontiguousarray(full['V'][:,:3])
        low=len(full['known']['low']);core=len(o.y);high=len(full['known']['high'])
        nr=low+core+high;np0=len(o.p)
        # attach() flattens all upper rings, then the reflected rings after the single common waist.
        upper=(low+np.arange(core))[:,None]*np0+np.arange(np0)
        lower=nr*np0+upper-np0
        self.iy=np.full(len(self.base),-1,dtype=int);self.ip=self.iy.copy()
        self.sign=np.ones(len(self.base))
        yr,pr=np.indices(upper.shape)
        for indices in (upper,lower):
            self.iy[indices]=yr;self.ip[indices]=pr
        self.sign[lower]=-1.
        self.y=o.y;self.p=o.p
        self.upper=upper.ravel();self.lower=lower.ravel()
        self.grid=grid.observer.id



def closest_signed(Y,D):
    p=Y[:,0];t=Y[:,1:3];tau=RATIO*D
    n=np.cross(t[:,0],t[:,1]);area=np.linalg.norm(n,axis=1)
    if not np.isfinite(Y).all() or not np.all(area>0):raise ValueError('singular actual closed phase')
    n/=area[:,None];tree=cKDTree(p);i=np.arange(len(p));out=[]
    for sign in (-1,1):
        d,j=tree.query(p+sign*tau*n,k=2,workers=1)
        at=(j[:,0]==i).astype(int);idx=j[i,at]
        out.append((sign,idx,tau*tau-d[i,at]**2))
    return out




def snapshot(W,y,p,beta,order):
    n=max(4,order+3);book=W.book;key=[CAP,W.tag(),aid(y),aid(p),n]
    def read():
        z=assembly(W,y,p,0.,n);s=assembly(W,y,p,beta,n)
        D,pair=book.unit('entire phase-zero shallow-shell diameter',key,lambda:diameter_pair(z['V'][:,0]))
        tau=RATIO*D
        balls,k=ordered_ball_min(s['V'],tau)
        seams=rim_jets(W,p,beta,s['core']['six'])
        normals=[covariance(metric(s['known'][a]),metric(z['known'][a]))[0] for a in ('low','high')]
        hard=[float(np.max(abs(a))) for a in normals]
        for cap in s['caps']:
            expected=cap['six'][:,1:3]@cap['six'][:,1:3].swapaxes(1,2)
            if not np.isfinite(expected).all():raise ValueError('nonfinite shallow-cap induced metric')
        P=s['V'][:,0]
        if not np.isfinite(P).all() or s['chi']!=2:raise ValueError('incomplete closed finite body')
        _,inverse,counts=np.unique(P,axis=0,return_inverse=True,return_counts=True)
        bad=np.flatnonzero(counts>1)
        labels=[np.flatnonzero(inverse==i).tolist() for i in bad[:12]]
        violation=max(0.,.2*D-GRIP,k-1.,*hard,*[-v['squared_clearance']/tau**2 for v in balls])
        return dict(complete_six=s['V'],triangles=s['faces'],chi=s['chi'],diameter=D,
            diameter_extremal_vertices=list(pair),grip=GRIP,radius=tau,both_ordered_balls=balls,
            curvature_radius_product=k,hard_norm=hard,welded_six_peak=float(np.max(abs(seams))),
            coincident_vertex_witness=dict(count=int(np.sum(counts[bad]-1)),pairs=labels),
            maximum_physical_violation=violation,continuous_geometry_certified=False)
    return book.unit('both sampled ordered normal balls at one tenth of the same phase-zero diameter',
                     [key,float(beta),RATIO],read)


def geometric(W,nets,phases):
    out=[]
    for o in nets:
        rows=[]
        for beta in phases:
            full=snapshot(W,o.y,o.p,beta,o.order)
            rows.append({k:v for k,v in full.items() if k not in ('complete_six','triangles')})
        n=max(4,o.order+3);D=rows[0]['diameter'];req=.30*D
        best=0.;winning=None
        for ix in sorted(range(len(phases)),key=lambda i:-abs(phases[i])):
            beta=phases[ix]
            if not beta or best>=req:continue
            def read():
                return separation(assembly(W,o.y,o.p,0.,n),assembly(W,o.y,o.p,beta,n),req)
            box=W.book.unit('whole-body two-direction finite image lower witness for the new static disks',
                            [CAP,W.tag(),aid(o.y),aid(o.p),n,float(beta)],read)
            rows[ix]['whole_body_separation']=box
            if box['lower']>best:best=box['lower'];winning=dict(beta=beta,witness=box['witness'])
        out.append(dict(grid=o.id,phases=rows,whole_body_hold_lower=best,hold_required=req,
            max_violation=max(req-best,*[r['maximum_physical_violation'] for r in rows]),
            max_seam=max(r['welded_six_peak'] for r in rows),
            unidentified_vertex_coincidences=sum(r['coincident_vertex_witness']['count'] for r in rows),
            maximizing_observed=winning,grip_lower=GRIP))
    return out


def observe(S,nets,phases):
    grids,ordinary,log=fitted(S,nets,phases)
    return grids,dict(gram=ordinary,log=log,physical=geometric(S,nets,phases))


def collect(S,chain,nets,phases):
    data,m=observe(S,nets,phases);fixed=geom_compact(m['physical'])
    older=[geom_compact(geometric(EarlierCloud(z,chain[i+1:]),nets,phases)) for i,z in enumerate(chain[:-1])]
    whole=[]
    for j,row in enumerate(m['physical']):
        q=[fixed[j]]+[v[j] for v in older]
        whole.append(dict(row,max_violation=max(v[0] for v in q),max_seam=max(v[1] for v in q),
                          unidentified_vertex_coincidences=any(v[2] for v in q)))
    return data,m,dict(m,physical=whole),older+[fixed]
