"""Repair finite spindle focal peaks with quadratic ellipsoids compressed toward the actual nearby polar patch."""
import json,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
import r940_correct_the_lower_focal_bands_and_the_actual_closed_area_on_three_spindle_frames_with_flattened_quadratics_and_independent_low_curvature_displacements as original
import r940_bound_all_sampled_normal_chords_of_the_complete_spindle_in_one_cloud_including_both_ends_of_every_short_pair as chord_union

core,ordered,area=original.core,original.ordered,original.area
Carrier,propose,read_anchor,overlap_graph=original.Carrier,original.propose,original.read_anchor,original.overlap_graph


def transformed_lower(cover,center,axis,gamma,limit):
    """Compute a continuous capped lower distance to the transformed true hard cap."""
    if gamma<1 or np.dot(axis,axis)<=0:raise ValueError("Degenerate oblique profile")
    axis=axis/np.linalg.norm(axis)
    error=gamma*cover.remainder
    ids=cover.tree.query_ball_point(center,limit+error+float(max(cover.envelope))+3e-8)
    if not ids:return limit
    ids=np.asarray(ids)
    vertices=cover.vertices[ids]-center
    corners=vertices+(gamma-1)*(vertices@axis)[:,:,None]*axis
    # This Euclidean lower bound remains valid because the transform expands all vectors.
    # It reaches the clipping limit before a cell leaves the acceleration search.
    best=np.linalg.norm(cover.middle[ids]-center,axis=1)-cover.envelope[ids]
    for weights in cover.bary:
        delta=np.einsum("c,ncd->nd",weights,corners)
        direction=delta/np.sqrt(np.sum(delta*delta,axis=1)+1.e-20)[:,None]
        projection=np.einsum("ncd,nd->nc",corners,direction).min(axis=1)
        best=np.maximum(best,projection)
    return min(limit,float(np.min(best))-error-2e-8)


class Oblique(Carrier):
    def __init__(self,C,e,v,R,axis,gamma):
        super().__init__(C,e,v,R,'focal',R)
        self.axis=np.asarray(axis);self.gamma=float(gamma)
        self.form=(np.eye(3)+(self.gamma**2-1)*np.outer(self.axis,self.axis)/(self.axis@self.axis))/(self.r**2)

    def read(self,X,order=2):
        delta=X-self.C
        d=delta@self.form
        q=np.maximum(0.,1.-np.einsum("ni,ni->n",d,delta))
        a=delta@self.v
        f=.5*a*a*q**5
        if order==0:return (f,)
        g=(a*q**5)[:,None]*self.v-(5*a*a*q**4)[:,None]*d
        if order==1:return f,g
        cross=self.v[None,:,None]*d[:,None,:]+d[:,:,None]*self.v[None,None,:]
        H=q[:,None,None]**5*np.outer(self.v,self.v)-(10*a*q**4)[:,None,None]*cross
        H+=(a*a)[:,None,None]*(40*q[:,None,None]**3*d[:,:,None]*d[:,None,:]-5*q[:,None,None]**4*self.form)
        return f,g,H


def lip(f):
    if not isinstance(f,Oblique):return original.lip(f)
    v=list(map(lambda q:Fraction(float(q)),f.v))
    axis=list(map(lambda q:Fraction(float(q)),f.axis))
    gamma=Fraction(f.gamma);R=Fraction(f.r);dot=sum(a*b for a,b in zip(v,axis))
    norm=sum(a*a for a in axis)
    inverse_v=sum(a*a for a in v)-(1-1/gamma**2)*dot**2/norm
    if Fraction(float(f.C[2]))-R<=Fraction(1,20):raise ArithmeticError("An oblique support entered the lower hard shoulder")
    return original.chord.upper_norm(f.e)*R*gamma*inverse_v*Fraction(3,16)


def maximum_active_gradient(fs,coeff,links):
    bound=[abs(Fraction(float(c)))*lip(f) for f,c in zip(fs,coeff)]
    return max((sum((bound[j] for j in row),Fraction(0)) for row in links),default=Fraction(0))


def physical_sites(states,rows,cover,settings,r):
    fs,owner,sites=original.physical_sites(states,rows,cover,settings,r)
    count=0
    for group,record in enumerate(sites):
        if record['kind']!='focal':continue
        idx=np.flatnonzero(owner==group)
        old=fs[idx[0]]
        if old.C[2]<1.15 or old.r>.16 or old.rz!=old.r:continue
        _,nearest=cover.nodes.query(old.C)
        direction=cover.nodes.data[nearest]-old.C
        if np.linalg.norm(direction)<1e-9:continue
        target=min(settings['focal_radius'],.84*(old.C[2]-.05))
        choices=[]
        for gamma in settings['compression']:
            room=transformed_lower(cover,old.C,direction,gamma,target+.009)
            radius=min(target,room-.003)
            if radius<1.15*old.r:continue
            # Prefer actual tangent-plane footprint along both independent curvature rays.
            first=fs[idx[0]].v;second=fs[idx[1]].v;a=direction/np.linalg.norm(direction)
            footprint=radius/np.sqrt(1+(gamma**2-1)*sum((a@t)**2 for t in (first,second)))
            choices.append((footprint,radius,-gamma,room))
        if not choices:continue
        _,R,ng,room=max(choices);gamma=-ng
        for i in idx:
            f=fs[i];fs[i]=Oblique(f.C,f.e,f.v,R,direction,gamma)
        count+=1
        record.update(oblique=True,axis=direction.tolist(),compression=gamma,euclidean_base_radius=old.r,
                      transformed_radius=R,transformed_lower=room)
    if not count:raise ArithmeticError("No near-cap peak acquired a different true spatial support")
    return fs,owner,sites


def basis_audit():
    f=Oblique(np.array([.48,-.14,1.32]),np.array([.8,.6,0.]),np.array([.9,0.,.31]),.164,np.array([.5,-.4,.7]),2.4)
    X=f.C+np.array([[0.,0.,0.],[.048,-.018,-.037],[.012,.074,-.018],[.16,.1,.03]])
    val,g,H=f.read(X)
    error=0.
    for k,d in enumerate(np.eye(3)):
        vp,gp=f.read(X+8e-7*d,1);vm,gm=f.read(X-8e-7*d,1)
        error=max(error,float(max(abs((vp-vm)/1.6e-6-g[:,k]))),float(np.max(abs((gp-gm)/1.6e-6-H[:,:,k]))))
    if error>3e-7 or np.max(abs(H[0]-np.outer(f.v,f.v)))>2e-15 or float(lip(f))<np.linalg.norm(g,axis=1).max()*np.linalg.norm(f.e):
        raise ArithmeticError(("Oblique physical second derivative or bound",error))
    return [error]


def all_chords(states,D,hard,r,out,name):
    worlds=[dict(W=[p[0]['X']],N=p[0]['N'],x=d['x']) for p,d in zip(states,D)]
    record=chord_union.ordered_chords(worlds,hard,r)
    (out/(name+'.json')).write_text(json.dumps(record,allow_nan=False))
    near=np.array([[v['reciprocal_radius'] for v in q['signed']] for q in record['near']])
    far=np.array([v['max_or_negative_search_cutoff'] for v in record['far']])
    return near,far


def main(cfg,src,out):
    start=time.perf_counter();history=[];r=cfg["radius"]
    def emit(tag,**values):
        row=dict(tag=tag,seconds=time.perf_counter()-start,**values)
        history.append(row);(out/"summary.json").write_text(json.dumps(history,allow_nan=False))
        print("REGISTERED_JOINT_BENDING_AREA_CONTACT",tag,json.dumps(row,allow_nan=False),flush=True)
    emit("actual_spatial_basis",errors=basis_audit())
    for jj,settings in cfg["anchors"].items():
        j=int(jj);hard,D,M,states,fixed=read_anchor(cfg,src,out,j)
        cloud=hard["X"],hard["N"]
        if max(cloud[0][:192*29,2])>=.049:raise ArithmeticError("The physical radius gate would enter the lower donor")
        cover=ordered.hard_cover.Cover(cloud)
        close,far=all_chords(states,D,hard,r,out,"oblique-original-full-chords")
        for step in range(cfg["max_steps"]):
            rows=ordered.source_contacts(states,cloud,r,settings["pair_count"])
            old_ball=core.contacts([p[0] for p in states],cloud,r)
            saved_losses=np.array([float(row["loss"].max()) for row in rows])
            if max(abs(np.sort(old_ball.ravel())-np.sort(saved_losses)))>5e-10:
                raise ArithmeticError("The derivative contact witness list disagrees with the independent full ordered read")
            oldK=np.array([abs(p[0]["K"]).max() for p in states]);oldG=np.array([abs(p[3]).max() for p in states])
            oldS=np.array([max(m["ratios"]) for m in M])
            fs,owner,sites=physical_sites(states,rows,cover,settings,r)
            np.savez_compressed(out/f"joint-original-chords-{j}-{step}.npz",**{f"{key}_{i}":v for i,row in enumerate(rows) for key,v in row.items()})
            emit("base",index=j,step=step,curvature=oldK.tolist(),metric=oldG.tolist(),ordered=old_ball.tolist(),sites=sites)
            if not fs:break
            z,A,area_active=propose(D,M,states,rows,fs,r,settings,out,j,step)
            emit("proposal",index=j,step=step,target_fraction=float(z[-1]) if len(z) else None,areas=A.tolist(),area_active=bool(area_active))
            if not len(z) or z[-1]<1e-5:break
            accepted=False;links=overlap_graph(fs)
            for amplitude in cfg["amplitudes"]:
                c=amplitude*z[:-1]
                L=maximum_active_gradient(fs,c,links)
                if L>=1:continue
                wn=[core.apply(d["W"],p[0]["N"],fs,owner,c) for d,p in zip(D,states)]
                nxt=[core.physical(w,n,d["reference_G"]) for (w,n),d in zip(wn,D)]
                K=np.array([abs(p[0]["K"]).max() for p in nxt]);G=np.array([abs(p[3]).max() for p in nxt])
                ok=K.max()<=max(1/r,oldK.max()-max(3e-6,.025*amplitude*z[-1]*(oldK.max()-1/r)))
                ok=ok and np.all(K<=np.maximum(oldK,1/r)+.0009) and np.all(G<=oldG+.00020)
                gaps=av=sv=None
                if ok:
                    xyz=[core.mesh_step(m,fs,owner,c) for m in M]
                    av=np.array([core.measured(d,dict(X=x[0],F=x[2]),p[4]) for d,x,p in zip(D,xyz,nxt)])
                    ok=np.all(abs(av)<=abs(A)+.000015)
                    if ok and area_active:
                        ii=[1,len(D)-1]
                        ok=np.all(abs(av[ii,1])<=abs(A[ii,1])*(1.-.02*amplitude*z[-1]*settings["area_fraction"]))
                if ok:
                    gaps=core.contacts([p[0] for p in nxt],cloud,r)
                    old_max=old_ball.max()
                    ok=gaps.max()<=max(0.,old_max*(1.-.04*amplitude*z[-1]))
                    ok=ok and np.all(gaps<=np.maximum(0.,old_ball+4e-8))
                if ok:
                    systems=core.old.middle.systems(xyz,fixed,cfg["loads"])
                    sv=np.array([max(m["ratios"]) for m in systems])
                    ok=np.all(sv<=oldS+.00010) and sv.max()<=oldS.max()+.00008
                if ok:
                    cn,fn=all_chords(nxt,D,hard,r,out,f"oblique-all-chords-trial-{step}-{amplitude}")
                    ok=bool(np.all(cn<=np.maximum(1/r,close)+2e-5) and np.all(fn<=np.maximum(0.,far)+2.e-9))
                    emit("all_chord_trial",index=j,step=step,amplitude=amplitude,close=cn.tolist(),far=fn.tolist(),passed=ok)
                def vector(v):return None if v is None else v.tolist()
                emit("trial",index=j,step=step,amplitude=amplitude,accepted=bool(ok),lipschitz=float(L),curvature=K.tolist(),
                     metric=G.tolist(),area=vector(av),ordered=vector(gaps),spectrum=vector(sv))
                if not ok:continue
                np.savez_compressed(out/f"accepted-joint-bending-area-contact-{j}-{step}.npz",center=[f.C for f in fs],
                    normal=[f.e for f in fs],source=[f.source for f in fs],tangent=[f.v for f in fs],radius=[f.r for f in fs],
                    kinds=["oblique" if isinstance(f,Oblique) else f.kind if type(f) is Carrier else "chord" for f in fs],
                    cap_axis=[getattr(f,"axis",np.zeros(3)) for f in fs],compression=[getattr(f,"gamma",1.) for f in fs],vertical_radius=[getattr(f,"rz",f.r) for f in fs],owner=owner,coeff=c,lower=str(1-L),
                    index=j,time=settings["time"])
                for k,(d,p,(w,n),m) in enumerate(zip(D,nxt,wn,systems)):
                    d.update(W=w,**{key:p[0][key] for key in ("G","K","II","N")})
                    np.savez_compressed(out/f"joint-bending-area-world-{j}-{step}-{k}.npz",**{key:value for key,value in d.items() if key!="pl_reference"})
                    np.savez_compressed(out/f"joint-bending-area-mesh-{j}-{step}-{k}.npz",**m)
                states,M,close,far=nxt,systems,cn,fn;accepted=True;break
            if not accepted:break
    emit("complete",accepted=[v.name for v in sorted(out.glob("accepted-joint-bending-area-contact-*.npz"))])


if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
