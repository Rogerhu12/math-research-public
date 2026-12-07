"""Optimize symmetric weights of genuine material witnesses and certify their full Euclidean-motion quotient."""
import hashlib,json,sys,time
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.sparse import csc_matrix
from scipy.optimize import minimize_scalar
import clarabel
from r940_evaluate_the_relative_signed_distance_smoothing_of_the_complete_initial_rolling_sphere_in_orthonormal_physical_tangent_charts import g
from r940_enclose_the_last_thirteen_time_boxes_of_the_return_witness_and_certify_one_jointly_short_vector_placement_on_every_frozen_edge import Longitude,point,q,arb
from flint import ctx
INIT=F(261125,262144)
SIGNS=[(1,1),(1,-1),(-1,1),(-1,-1)]
def model(a,b):
    n=len(a); rows=[np.r_[np.ones(n),0.],*np.column_stack((-np.eye(n),np.zeros(n)))]
    rhs=[1.]+[0.]*n
    for sx,sz in SIGNS:
        dz=b[:,1]-sz*a[:,1];df=b[:,0]-sx*a[:,0]
        e=np.r_[df*df+dz*dz,-1.];h=np.r_[dz,0.]
        # Slack = (E-t+1,2 mean(dz), E-t-1).
        rows.extend([-e,-2*h,-e]);rhs.extend([1.,0.,-1.])
    A=csc_matrix(np.stack(rows));c=np.r_[np.zeros(n),-1.]
    st=clarabel.DefaultSettings();st.verbose=False;st.max_threads=1;st.max_iter=180
    st.tol_feas=1.e-10;st.tol_gap_abs=1.e-10;st.tol_gap_rel=1.e-10
    ans=clarabel.DefaultSolver(csc_matrix((n+1,n+1)),c,A,np.array(rhs),[clarabel.ZeroConeT(1),clarabel.NonnegativeConeT(n)]+[clarabel.SecondOrderConeT(3) for _ in SIGNS],st).solve()
    w=np.maximum(0,np.array(ans.x[:-1]));w/=w.sum()
    return w,dict(status=str(ans.status),value=float(np.sqrt(max(ans.x[-1],0))),iterations=ans.iterations)
def upper(a,b):
    best=None
    for sx,sz in SIGNS:
        dx=b[:,0]-sx*a[:,0];dz=b[:,1]-sz*a[:,1]
        f=lambda t:float(np.max(dx*dx+(dz-t)**2))
        res=minimize_scalar(f,bounds=(dz.min()-1,dz.max()+1),method='bounded',options={'xatol':1.e-13})
        v=np.sqrt(f(res.x));entry=(v,sx,sz,res.x)
        if best is None or v<best[0]:best=entry
    return best
def extract(l,w):
    # Solve uses floating directions; the certificate uses rational nonnegative weights with exact sum 1.
    idx=np.flatnonzero(w>max(1.e-6,w.max()*1.e-4))
    if len(idx)>18:idx=idx[np.argsort(w[idx])[-18:]]
    counts=np.maximum(1,np.rint(1.e8*w[idx]/w[idx].sum()).astype(int))
    return [(F.from_float(float(l[j])),F(int(k),int(counts.sum()))) for j,k in zip(idx,counts)]
def certificate(weights,l,a,b,phase):
    obj0=Longitude(INIT);obj1=Longitude(phase)
    wt=[q(w) for _,w in weights]
    aa=[point(obj0,h) for h,_ in weights];bb=[point(obj1,h) for h,_ in weights]
    alternatives=[]
    for sx,sz in SIGNS:
        x=[t[0]-sx*v[0] for t,v in zip(bb,aa)];z=[t[1]-sz*v[1] for t,v in zip(bb,aa)]
        cost=sum(w*h*h for w,h in zip(wt,x))
        for i in range(len(wt)):
            for j in range(i):
                dz=z[i]-z[j];cost+=wt[i]*wt[j]*dz*dz
        alternatives.append(cost.lower())
    rms=min(alternatives).sqrt().lower()
    odds=(abs(b[:,None,0])+abs(b[None,:,0]))**2+(b[:,None,1]-b[None,:,1])**2
    i,j=np.unravel_index(odds.argmax(),odds.shape);p,t=[point(obj1,F.from_float(float(l[h]))) for h in (i,j)]
    dx=abs(p[0])+abs(t[0]);dz=p[1]-t[1];chord=(dx*dx+dz*dz).sqrt().lower()
    D=q(F(9978,1000))+q(F(4,10**18))
    return dict(phase=str(phase),labels_weights=[[str(l),str(w)] for l,w in weights],
        signed_costs=[str(x) for x in alternatives],marked_lower=str(rms),macro_margin=str((rms-3*D/10).lower()),
        diameter_lower=str(chord),diameter_orbit_l=[str(F.from_float(float(l[h]))) for h in (i,j)],unmarked_lower=str(((chord-D)/2).lower()))
def read(t,l):
    return g.Body(float(t)).eval(l,np.zeros_like(l))[0][:,[0,2]]
def main(src,out):
    start=time.perf_counter();ctx.prec=150
    field=np.load(src/'all-new-terminal-circles-and-upper-path-costs.npz');l0=field['l'];tt=field['lambda_grid'];world=field['physical'][:,:,[0,2]]
    a0=world[np.argmin(abs(tt-float(INIT)))];records=[];certs=[];allw=[]
    for t,b in zip(tt,world):
        if not .77-1.e-8<t<.99:continue
        weight,rep=model(a0,b);upper0=upper(a0,b);rec=dict(phase=float(t),fit=rep,upper_sample=upper0)
        allw.append(weight);records.append(rec)
    # Do not rely on a single preselected pair. Add true material points near the active sites
    # of the original 226-label optimal witness, then carry the retained sites to successive phases.
    keep=np.unique(np.concatenate([l0[np.argsort(w)[-15:]] for w in allw]));cycle=g.PERIOD
    l=np.unique(np.r_[l0,(keep[:,None]+np.linspace(-.19,.19,27)[None,:]).ravel()%cycle]);base=read(INIT,l)
    # Reduced endpoint grid for the local common-g search; no new initial metric.
    phases=[F(i,1000) for i in (812,813,814,815,816,817,818,819,820,821,822,824,826,830,840,850,860,880)]
    for t in phases:
        b=read(t,l)
        # Reuse the full dense physical reads but solve on the active support of all four diagonal registrations.
        ia=set(np.searchsorted(l,l0).tolist());old=upper(base,b)
        for sx,sz in SIGNS:
            dz=b[:,1]-sz*base[:,1];xx=(b[:,0]-sx*base[:,0])**2
            for sh in (old[3],0.):
                qv=xx+(dz-sh)**2;ia.update(np.argsort(qv)[-35:].tolist())
        ix=np.array(sorted(ia));wt,rep=model(base[ix],b[ix]);weights=extract(l[ix],wt)
        certified=certificate(weights,l,base,b,t)
        certified.update(fit=rep,sampled_motion_upper=old,dense_points=len(l));certs.append(certified)
        print('SYMMETRIC_RIGID_QUOTIENT',str(t),rep['value'],certified['marked_lower'],certified['macro_margin'],old[0],flush=True)
    fn=out/'full-symmetric-ring-witness-weights-and-owned-metric-placements.npz'
    np.savez_compressed(fn,actual_original_l=l0,weights=np.stack(allw),phases=np.array([v['phase'] for v in records]),dense_l=l,dense_initial=base)
    rec=dict(existing_read_points=len(l0),existing_phases=len(records),original=records,new_certificates=certs,files=[dict(name=fn.name,bytes=fn.stat().st_size,sha256=hashlib.sha256(fn.read_bytes()).hexdigest())],
        scientific_seconds=time.perf_counter()-start,scope='Uniform supremum dominates every certified weighted Procrustes RMS after translating. The hard-ring-only fitted upper comparison is sampled.')
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n');print('SYMMETRIC_RIGID_RETURN',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))
