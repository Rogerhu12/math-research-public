"""Construct three long-front objects and check full physical curvature and actual short-chord chains."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
import r938_extend_a_plane_crossing_skew_polar_sphere_by_a_long_horizontal_front_between_two_rounded_wedge_cuts as f

def eval_blocks(body,ds):
    packs=[body.ray(ds[j:j+64]) for j in range(0,len(ds),64)]
    return [np.concatenate([p[i] for p in packs]) for i in range(4)]

def diameter(tip,wings):
    extra=[(np.array([tip,0.,0.]),f.TIP_RADIUS)]
    for x,y,r in wings:extra.extend([(np.array([x,sg*y,0.]),r) for sg in (-1,1)])
    D=2*f.H+f.ROOT*(f.B-f.RHO)
    for P,r in extra:
        for C,s in extra:D=max(D,float(np.linalg.norm(P-C)+r+s))
        for sign,n in ((1,f.NORTH),(-1,f.SOUTH)):
            d=P-(sign*f.H*f.EZ-f.RHO*n)
            D=max(D,float(np.sqrt(d@d+f.B**2+2*f.B*np.linalg.norm(d-(d@n)*n))+r))
    # Straight interpolation in latitude-longitude has speed at most the Euclidean chart speed.
    return dict(reference_center_diameter=D,upper=(D+2*f.PAD)/np.cos(np.pi*np.sqrt(2)/64)+2*f.RHO)

def hard(u,n,sg):
    e=np.array([1.,0.,-sg])/f.ROOT
    return sg*f.H*f.EZ+f.A*(np.cos(u)[:,None]*e+np.sin(u)[:,None]*f.EY)

def chord_network(X,ring_n):
    r=.455;N=len(X);tree=cKDTree(X)
    # Add near neighbors and contacts in successively sparser nets. Every resulting
    # edge is certified conditionally on reach >= r, independent of chart topology.
    rows=[];cols=[]
    for stride,k in ((1,36),(5,25),(19,28),(61,28),(123,20)):
        ids=np.unique(np.r_[np.arange(0,N,stride),np.arange(2*ring_n)])
        near=cKDTree(X[ids]).query(X,k=min(k,len(ids)))[1]
        rows.append(np.repeat(np.arange(N),near.shape[1]));cols.append(ids[near.ravel()])
    rr=np.concatenate(rows);cc=np.concatenate(cols);a=np.minimum(rr,cc);b=np.maximum(rr,cc)
    edges=np.unique(a.astype(np.int64)*N+b);a,b=edges//N,edges%N
    d=np.linalg.norm(X[a]-X[b],axis=1);good=(a!=b)&(d<2*r-1e-10)
    a,b,d=a[good],b[good],d[good];ell=2*r*np.arcsin(d/(2*r))
    net=coo_matrix((np.r_[ell,ell],(np.r_[a,b],np.r_[b,a])),shape=(N,N)).tocsr()
    cost,prev=dijkstra(net,directed=False,indices=np.arange(ring_n),return_predecessors=True)
    whole=cost[:,ring_n:2*ring_n];shift=(np.arange(ring_n)+ring_n//2)%ring_n
    far=np.linalg.norm(X[shift,None,:]-X[None,ring_n+shift,:],axis=-1)
    phase_quanta=np.arange(2*ring_n)*np.pi/ring_n
    angles=2*np.pi*np.arange(ring_n)/ring_n
    for sh in phase_quanta:
        up=hard(angles+sh,f.NORTH,1);low=hard(angles+sh,f.SOUTH,-1)
        far=np.maximum(far,np.linalg.norm(up[:,None]-low[None,:],axis=-1))
    gap=far/np.sqrt(1.000001/.999999)-whole
    i,j=np.unravel_index(int(gap.argmax()),gap.shape);it=int(ring_n+j);path=[it]
    while it!=i:
        it=int(prev[i,it]);assert it>=0;path.append(it)
    return dict(chords=len(a),finite_cross_pairs=int(np.isfinite(whole).sum()),max_sampled_phase_deficit=float(gap[i,j]),
        indices=[int(i),int(j)],chain_upper=float(whole[i,j]),opposite_chord=float(far[i,j]),
        all_shared_phase_samples=len(phase_quanta),near_tip_chain_upper=float(whole[0,0]),winning_chain_X=X[path[::-1]].tolist())

def run(cfg,out):
    start=time.perf_counter_ns();doc=dict(status='entered',cases=[],artifacts=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        tmp=out/'pending.json';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    try:
        save()
        for obj in cfg['cases']:
            body=f.Body(obj['tip'],obj['wings'])
            budget=diameter(obj['tip'],obj['wings'])
            case=dict(definition=obj,budget=budget,grids=[]);doc['cases'].append(case);save()
            for index,(az,lat,nm,phase) in enumerate(cfg['grids']):
                u=f.TWO*np.arange(nm)/nm;ax=f.fan(lat,az)
                cs,sn=np.cos(phase/az),np.sin(phase/az)
                ax[:,:2]=ax[:,:2]@np.array([[cs,sn],[-sn,cs]])
                th=(np.arange(az)+phase/f.TWO)*f.TWO/az
                special=np.array([-.1,-.065,-.035,-.015,0,.015,.035,.065,.1])
                el,t=np.meshgrid(special,th,indexing='ij')
                ax=np.r_[ax,np.stack((np.cos(el)*np.cos(t),np.cos(el)*np.sin(t),np.sin(el)),axis=-1).reshape(-1,3)]
                X,N,S,diagnostics=eval_blocks(body,ax)
                radial=np.array([f.A/f.ROOT-f.RHO/f.ROOT,0.,f.H-(f.A+f.RHO)/f.ROOT])-f.O
                ang=np.arctan2(radial[2],radial[0]);phi=np.linspace(-ang,ang,cfg['front_segs'][index]+1)
                front_dirs=np.column_stack((np.cos(phi),np.zeros(len(phi)),np.sin(phi)))
                front,nf,sf,data=eval_blocks(body,front_dirs)
                dl=np.linalg.norm(np.diff(front,axis=0),axis=1)
                front_len=float(dl.sum());front_ub=float(np.sum(2*.455*np.arcsin(dl/(2*.455)))) if dl.max()<.91 else None
                ring=np.r_[hard(u,f.NORTH,1),hard(u,f.SOUTH,-1)]
                ringsN=np.r_[np.tile(f.NORTH,(nm,1)),np.tile(f.SOUTH,(nm,1))]
                allX=np.r_[ring,front,X];allN=np.r_[ringsN,nf,N];tree=cKDTree(allX)
                cut=np.maximum(f.hard_distance(allX,f.NORTH,1),f.hard_distance(allX,f.SOUTH,-1)).min()
                stress=chord_network(allX,nm)
                r=budget['upper']/10
                intr=[float(np.maximum(0,r-tree.query(allX+sg*r*allN)[0]).max()) for sg in (-1,1)]
                diam=0.
                for block in np.array_split(allN[::max(1,len(allN)//320)],8):
                    diam=max(diam,float(np.ptp(allX@block.T,axis=0).max()))
                core=X-f.RHO*N
                ratios=[];norms=[]
                for j in range(0,len(core),64):
                    pts=core[j:j+64];outer=body.cage(pts,0);inner=f.maximum(f.wedge(pts,1,0),f.wedge(pts,-1,0),0)
                    from scipy.special import betainc
                    w=betainc(5,5,np.clip((1+(inner-outer)/f.ETA)/2,0,1))
                    norms.extend(w);ratios.extend(diagnostics[j:j+len(pts),2]/np.maximum(w,1e-30))
                rr=int(np.argmin(ratios))
                row=dict(curvature_certificate_gradient_ratio=float(ratios[rr]),roof_weight_at_ratio=float(norms[rr]),ratio_location=core[rr].tolist(),n=az,lats=lat,points=len(allX),hard_labels_per_cap=nm,largest_abs_k=float(max(abs(S).max(),abs(sf).max())),diameter_lower=diam,
                    normal_ball_test_radius=r,two_sign_intrusions=intr,min_clearance_to_uniform_lens=float(cut-2*r),
                    front_contour_polyline_length=front_len,front_contour_BLW_upper=front_ub,front_chain_step=float(dl.max()),
                    front_X=front[len(front)//2].tolist(),isolevel_max=float(max(diagnostics[:,0].max(),data[:,0].max())),
                    minimum_ray_derivative=float(min(diagnostics[:,1].min(),data[:,1].min())),
                    minimum_parallel_jacobian_factor=float(1+f.RHO*min(diagnostics[:,3].min(),data[:,3].min())),
                    shortcut=stress,hard_front_trace_error=float(np.max(abs(front[[0,-1]]-ring[[nm,0]]))))
                case['grids'].append(row);save();print('SKEW_LONG_FRONT',json.dumps(dict(case=obj,**row)),flush=True)
                if index==len(cfg['grids'])-1:
                    name='full-skew-long-front-'+str(obj['case'])+'.npz';file=out/name
                    np.savez_compressed(file,case_parameters=json.dumps(obj),directed_diameter_budget=budget['upper'],world_X=allX,world_N=allN,
                        radial_chart_directions=ax,actual_principal=S,front_dirs=front_dirs,front_X=front,front_N=nf,front_principal=sf,hard_labels=u)
                    raw=file.read_bytes();doc['artifacts'].append(dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()));save()
        doc['status']='complete';save()
    except BaseException as exc:
        doc.update(status='partial',error=repr(exc),trace=traceback.format_exc());save();raise
if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
