"""A full moving world with a general reference tensor and all six material frame freedoms."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist

import r939_compare_and_change_the_full_material_tensors_at_the_same_marked_sphere_points_after_a_six_parameter_registration as model

TAU=model.TAU


def fit_and_compare(G,ids):
    # At every independent point only the original nine DEFINED time sections build the one field.
    ref,e,V=model.one_reference(G[ids])
    direct=model.report(G,ref)
    rnd=np.log(np.linalg.eigvalsh(G))
    logscale=model.patches.common_scale(rnd[ids])
    conformal=np.eye(2)*np.exp(logscale)[...,None,None]
    return direct,model.report(G,conformal),ref


def deformed_cloud(d,ts,coef,n,m,actual,phase,rtest,diameter_floor):
    c=d.movie.files.cylinder;far=c.end+2.3
    T=np.r_[np.linspace(-far,far,n)+.022*phase,[-far-.99,far+.99]]
    A=TAU*(np.arange(m)+phase)/m
    TT,AA=np.broadcast_arrays(T[:,None],A)
    states=[];Ds=[];max_k=0.;worst=[-1.,-1.];all_cap=[]
    for t in ts:
        j,_=d.native(t,TT,AA,coef,actual)
        x,v,u,vv,vu,uu=j;nrm=np.cross(u,v)
        nrm/=np.linalg.norm(nrm,axis=-1)[...,None]
        P=np.stack([v,u],axis=-1)
        I=P.swapaxes(-1,-2)@P
        II=np.einsum('...d,...dij->...ij',nrm,np.stack([np.stack([vv,vu],axis=-1),np.stack([vu,uu],axis=-1)],axis=-1))
        LL=np.linalg.inv(np.linalg.cholesky(I));k=np.linalg.eigvalsh(LL@II@LL.swapaxes(-1,-2))
        max_k=max(max_k,float(np.max(abs(k))))
        pole=d.movie.pole_jets(t,actual);N=np.cross(pole[1],pole[2]);N/=np.linalg.norm(N,axis=1)[:,None];N*=np.array([[-1],[1]])
        cloud=np.vstack([x.reshape(-1,3),pole[0]]);norm=np.vstack([nrm.reshape(-1,3),N])
        if len(states)==0 or t==ts[-1]:
            hull=ConvexHull(cloud);Ds.append(float(pdist(cloud[hull.vertices]).max()))
        states.append((cloud,norm))
    radius=max(rtest,max(diameter_floor,Ds[0])/10)
    for cloud,norm in states:
        tr=cKDTree(cloud)
        for k,side in enumerate([-1,1]):
            z=cloud+side*radius*norm
            dis,ix=tr.query(z,k=2);dst=np.where(ix[:,0]==np.arange(len(ix)),dis[:,1],dis[:,0])
            worst[k]=max(worst[k],float(radius-dst.min()))
    return dict(sampled_k=max_k,r=radius,ordered_ball_residual=worst,diameters=Ds)


def area_volume_changes(d,ts,coef,order,m):
    edges=np.unique(np.concatenate([np.linspace(o[0]-o[2],o[0]+o[2],7) for o in d.packets]))
    q,w=np.polynomial.legendre.leggauss(order);mid=.5*(edges[1:]+edges[:-1]);h=.5*np.diff(edges)
    T=(mid[:,None]+h[:,None]*q).ravel();ws=(h[:,None]*w).ravel()
    A=TAU*(np.arange(m)+.29)/m
    TT,AA=np.broadcast_arrays(T[:,None],A)
    values=[]
    for t in ts:
        X=d.movie.jets(t,TT,AA,True)
        C=model.patches.columns(X,model.patches.patch_jets(TT,AA,t,d.packets),d.fixed_centers(t,True))
        Y=X+C@coef
        def integrand(J):
            n=np.cross(J[2],J[1])
            return np.stack([np.linalg.norm(n,axis=-1),np.sum(J[0]*n,axis=-1)/3])
        delta=integrand(Y)-integrand(X)
        values.append((TAU*(delta.mean(axis=-1)@ws)).tolist())
    return values


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    movie=model.driver.Movie('previous',cfg['original_parameters'],angular_nodes=cfg['true_order'])
    d=model.Deformation(movie);ts=movie.times;idx=np.arange(len(ts))
    base=[np.zeros((6,2))];c=np.zeros(0)
    y=model.lattice(movie.files.cylinder,*cfg['work'])
    raw=model.all_data(d,ts,base,y,c);initial_g=np.stack([v[2] for v in raw])
    initial_full,initial_scalar,_=fit_and_compare(initial_g,idx)
    model.choose_packets(d,ts,base,y,raw,cfg['packet_width'],cfg['packets'])
    c=np.zeros(len(d.packets));stages=[];held=[];geom=[];delta=[];start={}
    def save():
        (out/'summary.json').write_text(json.dumps(dict(initial_general=initial_full,initial_scalar=initial_scalar,
            cap_support_limit=model.limits_for_caps(movie),packets=d.packets,steps=stages,held=held,geometry=geom,
            baseline_true=start,physical_area_volume_increment=delta),indent=2)+'\n')
        np.savez_compressed(out/'recover.npz',packets=d.packets,amplitudes=c,lorentz_generators=np.stack(base),times=ts)
    save();print('MOBIUS_AND_DILATIONS_START',json.dumps([initial_full,initial_scalar,len(d.packets)]),flush=True)
    guard=model.lattice(movie.files.cylinder,*cfg['guard'])
    def active_score(state,ref,subset):
        q=model.report(state,ref);return q['max']
    for it in range(cfg['stages']):
        all_true=model.all_data(d,ts,base,y,c);G=np.stack([v[2] for v in all_true]);R,eg,V=model.one_reference(G)
        e,_,_=model.patches.spectral_range(eg)
        hot=np.unique(np.r_[np.argsort(e)[-180:],np.arange(0,len(e),max(1,len(e)//85))])
        dc,dm,lp=model.variation(d,ts,base,y,c,hot)
        old=model.all_data(d,ts,base,guard,c);oldG=np.stack([v[2] for v in old])
        direct,_,_=fit_and_compare(oldG,idx);best=direct['max'];save_step=None;trial=[]
        for a in [1.,.55,.24,.10]:
            cc=c+a*dc;ss=base+[a*dm]
            q=model.all_data(d,ts,ss,guard,cc);Q=np.stack([v[2] for v in q])
            val,iso,_=fit_and_compare(Q,idx)
            marks=model.witness(q[0][0],q[-1][0]);guardvalue=val['max']
            trial.append(dict(a=a,g=guardvalue,scalar=iso['max'],macro=marks['chord'],physical_change=float(np.linalg.norm(cc-c))))
            if guardvalue<best and marks['chord']>.29*marks['diameter_samples'][0]:
                best=guardvalue;save_step=ss,cc
        if save_step is not None:base,c=save_step
        stages.append(dict(stage=it,lp_log_ratio=lp,proposed_spatial=float(np.linalg.norm(dc)),guard_before=direct,
                           trials=trial,accepted=save_step is not None,guard_after=best))
        save();print('MOBIUS_AND_DILATIONS_STEP',it,json.dumps(stages[-1]),flush=True)
    for j,layout in enumerate(cfg['held']):
        h=model.lattice(movie.files.cylinder,*layout);times=np.linspace(0.,1.,17)
        # Direct true shape, two material derivatives, the exact matrix of each Mobius map and the same reference recipe.
        original=model.all_data(d,ts,[np.zeros((6,2))],h,np.zeros_like(c),actual=True)
        OG=np.stack([v[2] for v in original]);gone,isone,_=fit_and_compare(OG,idx)
        start[str(j)]=dict(g=gone,scalar=isone,material=model.witness(original[0][0],original[-1][0]))
        H=model.all_data(d,times,base,h,c,actual=True);G=np.stack([v[2] for v in H])
        gfull,giso,ref=fit_and_compare(G,np.arange(0,17,2))
        entry=dict(g=gfull,scalar=giso,material=model.witness(H[0][0],H[-1][0]),size=len(h))
        held.append(entry)
        np.savez_compressed(out/f'common-material-surface-{j}.npz',points=h,positions=np.stack([v[0] for v in H]),
                     physical_tensors=G,one_reference=ref,times=times)
        save();print('MOBIUS_AND_DILATIONS_HELD',j,json.dumps(entry),json.dumps(start[str(j)]),flush=True)
    for n,m,phase in cfg['clouds']:
        geom.append(deformed_cloud(d,ts,c,n,m,True,phase,.72,7.20))
        print('MOBIUS_AND_DILATIONS_CLOUD',json.dumps(geom[-1]),flush=True);save()
    if np.any(c):
        for order,m in cfg['integration']:
            delta.append(dict(order=order,m=m,values=area_volume_changes(d,ts,c,order,m)))
            save();print('MOBIUS_AND_DILATIONS_MOMENTS',order,m,json.dumps(delta[-1]),flush=True)


if __name__=='__main__':main()
