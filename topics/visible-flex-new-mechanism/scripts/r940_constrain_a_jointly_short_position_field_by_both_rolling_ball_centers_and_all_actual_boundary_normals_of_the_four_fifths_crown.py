"""Joint finite reach and metric compatibility at hard circles of the cropped rolling crown."""
import hashlib,json,sys,time
from pathlib import Path
import clarabel
import numpy as np
from scipy.sparse import csc_matrix,diags
from r940_evaluate_the_relative_signed_distance_smoothing_of_the_complete_initial_rolling_sphere_in_orthonormal_physical_tangent_charts import g
from r940_couple_interior_crown_positions_to_all_three_true_terminal_circles_with_the_complete_retained_initial_distance_budgets_and_equilibrium_stresses import Joint,norm
R=.9978
def capsule_displacements(Y,centre):
    v=Y[:,None,:]-centre[None,:,:]
    v[:,:,1]-=np.clip(Y[:,1],-.30,.30)[:,None]
    return v

def audit(Y,J,hard,normals,centre):
    d=J.d(Y);m=norm(d)/J.u
    fixed=d[:len(Y)*len(hard)].reshape(len(Y),len(hard),3)
    h=abs(np.einsum('nmi,mi->nm',fixed,normals))
    slab=2*R*h-J.u[:h.size].reshape(h.shape)**2
    shapes=capsule_displacements(Y,centre);rad=norm(shapes)
    ind=np.unravel_index(rad.argmin(),rad.shape)
    return dict(metric=float(m.max()),necessary_slab_excess=float(slab.max()),min_hard_ball_distance=float(rad.min()),worst_sphere=list(map(int,ind)),inside_count=int((rad<R).sum())),m,slab,rad
def assemble(Y,reference,J,centre,normals,hard,ei,pi,bi,li,lower,mode):
    n,mh=len(Y),len(hard);nc=len(ei);ns=len(pi);nb=len(bi);nv=3*n+1
    # One scalar deficit is used only in the chosen sufficient separating planes.
    i,j=np.divmod(pi,mh);pidx=i;normal=normals[j];fixed=np.einsum('ij,ij->i',normal,hard[j])
    half=J.u[pi]**2/(2*R);orth=1+2*ns+nb+len(li)
    ci,cj=np.divmod(bi,len(centre));v=Y[ci]-centre[cj];v[:,1]-=np.clip(Y[ci,1],-.30,.30);nl=norm(v)
    v=v/np.maximum(nl,1.e-30)[:,None];v[nl<1.e-20]=[0,1,0]
    row=[np.array([0])];col=[np.array([nv-1])];val=[np.array([-1.])]
    b=np.zeros(orth+4*nc)
    for k,sg in enumerate((1.,-1.)):
        start=1+k*ns;rid=start+np.arange(ns)
        row.append(np.repeat(rid,3));col.append((3*pidx[:,None]+np.arange(3)).ravel());val.append((sg*normal).ravel())
        b[rid]=half+sg*fixed
    rid=1+2*ns+np.arange(nb)
    row.extend((np.repeat(rid,3),rid));col.extend(((3*ci[:,None]+np.arange(3)).ravel(),np.full(nb,nv-1)))
    val.extend((-v.ravel(),-np.ones(nb)));b[rid]=-R-np.einsum('ij,ij->i',v,centre[cj])-.30*abs(v[:,1])
    # Select a supporting halfspace for every active lower-distance exterior.
    # Both endpoints may move or be reflections of the same upper point.
    left=J.i[li];right=J.j[li];moving=right<n
    dl=J.d(Y,li);sl=norm(dl);ldir=dl/np.maximum(sl,1.e-30)[:,None];ldir[sl<1.e-20]=[0,1,0]
    rid=1+2*ns+nb+np.arange(len(li))
    row.extend((np.repeat(rid,3),np.repeat(rid[moving],3),rid));col.extend(((3*left[:,None]+np.arange(3)).ravel(),(3*right[moving,None]+np.arange(3)).ravel(),np.full(len(li),nv-1)))
    val.extend((-ldir.ravel(),(ldir[moving]*J.ref[li][moving]).ravel(),-np.ones(len(li))))
    b[rid]=-lower[li]-np.einsum('ij,ij->i',ldir,J.hfix[li])
    i=J.i[ei];j=J.j[ei];u=J.u[ei];free=j<n;t=orth+4*np.arange(nc);vec=t[:,None]+np.arange(1,4)
    row.extend((vec.ravel(),vec[free].ravel()));col.extend(((3*i[:,None]+np.arange(3)).ravel(),(3*j[free,None]+np.arange(3)).ravel()))
    val.extend((np.repeat(-1/u,3),(J.ref[ei][free]/u[free,None]).ravel()))
    b[t]=1.;b[vec]=-J.hfix[ei]/u[:,None]
    ridge=.00002 if mode=='relaxed' else 1.
    P=diags(np.r_[np.full(3*n,ridge),0.],format='csc');c=np.r_[-ridge*reference.ravel(),1. if mode=='relaxed' else 500.]
    A=csc_matrix((np.concatenate(val),(np.concatenate(row),np.concatenate(col))),shape=(len(b),nv))
    cones=[clarabel.NonnegativeConeT(orth)]+[clarabel.SecondOrderConeT(4)]*nc
    opt=clarabel.DefaultSettings();opt.verbose=False;opt.time_limit=100.;opt.max_iter=180;opt.max_threads=1
    opt.tol_feas=8.e-10;opt.tol_gap_abs=8.e-10;opt.tol_gap_rel=8.e-10
    sol=clarabel.DefaultSolver(P,c,A,b,cones,opt).solve()
    x=np.array(sol.x);dual=np.array(sol.z);sl=np.array(sol.s)
    rep=dict(status=str(sol.status),iterations=sol.iterations,deficit=x[-1],stationarity=float(abs(P@x+c+A.T@dual).max()),
            primal_equation=float(abs(A@x+sl-b).max()),objective=sol.obj_val)
    return x[:-1].reshape(n,3),rep,dict(x=x,dual=dual,slack=sl,edges=ei,slabs=pi,balls=bi,unit_separators=v,lower_rows=li,lower_directions=ldir)
def pick(allbad,keys,number):
    return allbad[np.argsort(keys[allbad])[-number:]] if len(allbad)>number else allbad
def main(src,out):
    tic=time.perf_counter();z=np.load(src/'physical-vertices-and-every-original-labelled-edge-budget.npz')
    es=np.load(src/'minimum-scale-primal-dual-active-edges-and-full-violations.npz')
    ef=np.load(src/'closest-short-spatial-extension-primal-dual-active-edges-and-full-violations.npz')
    Y=.996*ef['Y']+.004*es['Y'];reference=Y.copy()
    i,j,u,sy=[z[k] for k in ['i','j','U','mirror_y']];hard=z['hard'];l=z['l']
    J=Joint((i,j,u,sy),hard,z['seed']);W=g.Body(.8).eval(l,np.zeros_like(l))
    assert np.max(abs(W[0]-hard[:len(l)]))<2.e-10
    n0=np.stack((W[1,:,2],0*l,-W[1,:,0]),axis=1);assert np.max(abs(norm(n0)-1))<2.e-11
    normals=np.tile(n0,(3,1));centre=np.vstack((W[0]+R*n0,W[0]-R*n0))
    prev=np.load(src/'all-circle-augmented-nodes.npz');base=prev['xyz'][prev['selected']]
    H0=np.vstack((base,base+[0,.30,0],base-[0,.30,0]))
    J0=Joint((i,j,u,sy),H0,z['initial']);c0=norm(J0.d(z['initial']))
    k=np.sqrt(1.000001/.999999);lower=2*R*np.sin(np.minimum(np.pi/2,np.maximum(0.,c0-1.e-9)/(2*R*k)))
    def lo(y):return lower-norm(J.d(y))
    r0,m,s,d=audit(Y,J,hard,normals,centre);short=lo(Y);r0['reverse_reach_excess']=float(short.max());r0['reverse_violations']=int((short>0).sum());print('NORMAL_SHORT_REFERENCE',json.dumps(r0),flush=True)
    edges=np.union1d(es['selected_edges'],ef['selected_edges']);slabs=np.array([],int);balls=np.array([],int);lower_ids=np.array([],int);hist=[]
    best_score=max(0.,R-d.min())+4*max(0.,m.max()-1)+max(0.,s.max())+max(0.,short.max());best=Y.copy()
    for stage in range(18):
        if stage==0 and r0['min_hard_ball_distance']>=R and m.max()<=1 and s.max()<=0 and short.max()<=0:break
        ee=np.setdiff1d(np.flatnonzero(m>1+1.e-9),edges)
        pp=np.setdiff1d(np.flatnonzero(s.ravel()>-5.e-8),slabs)
        bb=np.setdiff1d(np.flatnonzero(d.ravel()<R+.003),balls)
        edges=np.union1d(edges,pick(ee,m,700));slabs=np.union1d(slabs,pick(pp,s.ravel(),450));balls=np.union1d(balls,pick(bb,-d.ravel(),650))
        ll=np.setdiff1d(np.flatnonzero(short>-5.e-8),lower_ids)
        lower_ids=np.union1d(lower_ids,pick(ll,short,700))
        y,res,raw=assemble(Y,reference,J,centre,normals,hard,edges,slabs,balls,lower_ids,lower,'relaxed')
        informed=res['status'] in ('Solved','AlmostSolved')
        if not informed:
            np.savez_compressed(out/'stop-infeasible-separating-plane-model.npz',**raw);hist.append(res);break
        rep,m,s,d=audit(y,J,hard,normals,centre);short=lo(y);rep.update(res,stage=stage,reverse_reach_excess=float(short.max()),reverse_violations=int((short>0).sum()),counts=[len(edges),len(slabs),len(balls),len(lower_ids)])
        hist.append(rep);print('NORMAL_SHORT_MODEL',json.dumps(rep),flush=True)
        np.savez_compressed(out/f'hard-normal-joint-placement-{stage}.npz',Y=y,**raw)
        score=max(0.,R-d.min())+4*max(0.,m.max()-1)+max(0.,s.max())+max(0.,short.max())
        if score<best_score:best_score=score;best=y.copy()
        motion=norm(y-Y).max();Y=y
        if m.max()<1+2.e-9 and s.max()<2.e-9 and d.min()>R-2.e-9 and short.max()<2.e-9:break
        if stage>1 and not len(ee)+len(pp)+len(bb)+len(ll) and motion<2.e-8:break
    rr,m,s,d=audit(best,J,hard,normals,centre)
    short=lo(best);rr['reverse_reach_excess']=float(short.max());rr['reverse_violations']=int((short>0).sum())
    path=out/'joint-physical-placement-and-all-true-hard-normal-checks.npz'
    np.savez_compressed(path,initial=z['initial'],Y=best,hard=hard,hard_l=l,hard_N=normals,parallel_center_lines=centre,free_indices=z['free_indices'],part=z['part'],p1=z['p1'],p2=z['p2'],metric_ratio=m,necessary_slab_excess=s,hard_center_dist=d,initial_chord=c0,reverse_lower_bound=lower,reverse_excess=short,radius=R)
    rep=dict(before=r0,after=rr,checked_metric=len(m),checked_slabs=s.size,checked_vertical_center_segments=d.size,nonlinear_updates=hist,payload=path.name,
        bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),scientific_seconds=time.perf_counter()-tic,
        scope='Finite normal constraints at the three actual hard circles. Halfspaces using initial path lengths are necessary. The support bound -.30 |v_y| includes the entire continuously varying vertical interval for each selected true longitude. Exterior ball separation directions are sufficient for this finite target placement. No smooth interpolation or global reach follows.')
    (out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n');print('NORMAL_SHORT_RETURN',json.dumps(rep),flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))
