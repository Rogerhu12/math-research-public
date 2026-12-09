"""Price surface paths between actual close materials by curvature and rotation of the surface normal."""
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
from flint import ctx
from scipy.integrate import cumulative_simpson, simpson
import r940_rebuild_every_intervening_time_and_an_independent_spatial_grid_on_the_true_inverse_shear_torus_world as fine
import r940_release_the_joined_torus_world_again_in_its_true_inverse_shear_chart_under_all_registered_normals_and_the_cross_time_metric_load as pre

OUT="actual-material-arcs-and-integrated-normal-rotation-at-the-still-unresolved-inverse-shear-middle-feet"
R=.955
def normals(w):
    a=np.cross(w[...,1,:],w[...,2,:])
    return a/np.linalg.norm(a,axis=-1,keepdims=True)
def second(w,v):
    return v[...,0,None]**2*w[...,3,:]+2*v[...,0,None]*v[...,1,None]*w[...,4,:]+v[...,1,None]**2*w[...,5,:]
def contract(v,t):
    return np.einsum("...i,...ia->...a",v,t)
def connection(w,v):
    T=w[...,1:3,:]
    return np.linalg.solve(T@np.swapaxes(T,-1,-2),(T@second(w,v)[...,None]))[...,0]
def coefficients(kind,w0,w1,wm,d):
    if kind=="straight":
        return np.zeros_like(d),np.zeros_like(d)
    if kind=="quadratic":
        k=connection(wm,d)
        return k,k
    k0,k1=connection(w0,d),connection(w1,d)
    for _ in range(5):
        v0=d+(2*k0+k1)/6
        v1=d-(k0+2*k1)/6
        a,b=connection(w0,v0),connection(w1,v1)
        k0,k1=(k0+a)/2,(k1+b)/2
    return k0,k1
def arc(model,points,pairs,endpoint,kind,wm,ns):
    i,j=pairs.T
    x=points[i];d=(points[j]-x+.5)%1-.5
    k0,k1=coefficients(kind,endpoint[i],endpoint[j],wm,d)
    s=np.linspace(0,1,ns);u=s[None,:,None]
    A=(2*k0+k1)/6
    z=x[:,None]+u*(d+A)[:,None]-.5*u**2*k0[:,None]+u**3*(k0-k1)[:,None]/6
    v=(d+A)[:,None]-u*k0[:,None]+.5*u**2*(k0-k1)[:,None]
    a=-k0[:,None]+u*(k0-k1)[:,None]
    if np.max(np.abs((z[:,-1]-points[j]+.5)%1-.5))>1e-12:
        raise ArithmeticError("the actual path fails to end at its other material")
    flat=z.reshape(-1,2)%1
    w=np.concatenate([model(Q(1,2),flat[l:l+350]) for l in range(0,len(flat),350)]).reshape(len(i),ns,6,3)
    T=w[:,:,1:3];n=normals(w)
    vel=contract(v,T);acc=second(w,v)+contract(a,T)
    speed=np.linalg.norm(vel,axis=-1)
    if np.any(speed<1e-11):raise ArithmeticError("a material path stopped")
    curvature=np.linalg.norm(np.cross(vel,acc),axis=-1)/speed**3
    II=np.einsum("pskc,psc->psk",w[:,:,3:6],n)
    II=II[:,:,[0,1,1,2]].reshape(len(i),ns,2,2)
    normal_rate=contract(np.linalg.solve(T@np.swapaxes(T,-1,-2),(II@v[...,None]))[...,0],T)
    angular=np.linalg.norm(normal_rate,axis=-1)
    diff=endpoint[j,0]-endpoint[i,0];dd=np.einsum("ia,ia->i",diff,diff)
    initial=normals(endpoint[i]);final=normals(endpoint[j])
    direct=2*R*np.stack((np.abs(np.sum(diff*initial,axis=1)),np.abs(np.sum(diff*final,axis=1))),axis=1)/dd[:,None]
    avg=simpson(speed,x=s,axis=1)
    def priced(stride):
        ss=s[::stride];f=angular[:,::stride];sv=speed[:,::stride];am=acc[:,::stride]
        # Each direction has its own cumulative variation of the surface normal.
        l=cumulative_simpson(f,x=ss,axis=1,initial=0)
        r=cumulative_simpson(f[:,::-1],x=ss,axis=1,initial=0)[:,::-1]
        ap=np.stack([simpson(sv*np.sin(np.minimum(ent,np.pi/2)),x=ss,axis=1) for ent in (l,r)],axis=1)
        signed=2*R*np.stack([np.abs(simpson(weight*(np.einsum("pa,psa->ps",nn,am)),x=ss,axis=1))
                         for nn,weight in ((initial,1-ss),(final,ss))],axis=1)/dd[:,None]
        return 2*R*ap/dd[:,None],signed
    estimate,taylor=priced(1);coarse,_=priced(2)
    unit_rate=R*curvature.max(axis=1)
    return dict(points=z,length=avg,curvature_times_radius=unit_rate,normal_rotation_bound=estimate,
                signed_Taylor_ratios=taylor,direct=direct,rotation_quadrature_difference=np.abs(estimate-coarse),
                signed_Taylor_direct_difference=np.abs(taylor-direct),schur_eligible=(unit_rate<1)&(avg<np.pi*R/2))
def main():
    ctx.prec=166
    j=np.load(pre.one(pre.join.OUT+".npz"));co=np.load(pre.one(pre.OUT+".npz"))["physical_material_coefficients"]
    z=j["material"];acts=j["physical_layers"];shears=j["material_shear_coefficients"]
    bank=json.loads(pre.one(pre.full.NAME+".json").read_text())
    oracle=pre.NewContacts(bank,acts,shears,z[:2])
    cand=pre.previous_solver.move_six(oracle.sites,co)
    ns=[oracle.change_normal(w,n,b,co) for (_,b,w),n in zip(oracle.sites,oracle.normals,strict=True)]
    unresolved={}
    for i,_,w in cand:
        for j0,_,u in cand:
            if i==j0:continue
            v=[b-a for a,b in zip(w[0],u[0])];dd=pre.core.dot(v,v)
            rate=2*pre.old.A(pre.R)*abs(pre.core.dot(v,ns[i]))/dd
            if rate<1:continue
            key=tuple(sorted((i,j0)))
            entry=unresolved.setdefault(key,[])
            entry.append((i,j0,float(rate.upper()),float(rate.lower()),float(dd.sqrt().lower())))
    if sum(map(len,unresolved.values()))!=1542:raise ArithmeticError("the independently reconstructed C36 middle-contact bank differs")
    peaks=sorted(unresolved,key=lambda k:-max(r[2] for r in unresolved[k]))
    short=sorted(unresolved,key=lambda k:min(r[4] for r in unresolved[k]))
    ids=list(dict.fromkeys([*peaks[:42],*short[:20],*(peaks[k] for k in np.linspace(0,len(peaks)-1,31,dtype=int))]))
    pairs=np.array(ids)
    anchors=pre.shear.TwoAnchors(z[:2]);full=anchors.M@np.vectorize(pre.exact.exact,otypes=[object])(shears[6])
    bounds=anchors.positive(shears)
    points=[]
    for row in bank["sources"]:
        q=[pre.core.Jet(a) for a in pre.full.arr(row["registered_material_twojet"])]
        inv=pre.inverse_material(q,full,bounds)
        points.append([float(x.a[0].mid()) for x in inv])
    points=np.array(points)%1
    model=fine.SelectedWorld(acts,shears,z[:2],co)
    w=model(Q(1,2),points)
    pbox=np.array([[float(a.mid()) for a in ww[0]] for _,_,ww in cand])
    err=np.linalg.norm(w[:,0]-pbox,axis=1)
    if max(err)>.015:raise ArithmeticError(("different middle material registry",float(max(err))))
    d=(points[pairs[:,1]]-points[pairs[:,0]]+.5)%1-.5
    wm=model(Q(1,2),(points[pairs[:,0]]+.5*d)%1)
    report={};stash={};np.savez_compressed(OUT+"-registry.npz",material=points,pairs=pairs,six=w)
    for kind in ("straight","quadratic","cubic"):
        prices=arc(model,points,pairs,w,kind,wm,33)
        eligible=prices["normal_rotation_bound"]<1
        direct=prices["direct"]
        incoming=np.array([[(j0,k) in {(a,b) for a,b,*_ in unresolved[key]} for j0,k in (key,key[::-1])] for key in ids])
        report[kind]=dict(count=len(ids),ordered_unresolved_selected=int(incoming.sum()),
           schur_sufficient_pairs_on_nodes=int(np.count_nonzero(prices["schur_eligible"])),
           normal_rotation_sufficient_ordered_on_nodes=int(np.count_nonzero(eligible&incoming)),
           largest_true_chord_ratio_sampled=float(direct.max()),largest_path_length=float(prices["length"].max()),
           largest_rotation_grid_difference=float(prices["rotation_quadrature_difference"].max()),
           largest_Taylor_identity_error=float(prices["signed_Taylor_direct_difference"].max()))
        for n,v in prices.items():stash[kind+"_"+n]=v
        print("ACTUAL PATH",kind,report[kind],flush=True)
    np.savez_compressed(OUT+".npz",endpoints=points,source_pairs=pairs,**stash)
    out=dict(physical_run=48234142864,middle_Q="1/2",working_radius=R,registry_position_midpoint_difference=float(err.max()),
             unresolved_ordered_source=sum(map(len,unresolved.values())),unresolved_distinct_pairs=len(unresolved),
             selected_pairs=ids,results=report,scope="numerical evaluation on actual material paths, no continuous new inequalities certified")
    Path(OUT+".json").write_text(json.dumps(out,separators=(",",":")))
if __name__=="__main__":main()
