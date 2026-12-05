"""Move an entire hard polar disk about its marked pole and follow the coupled circulation and the real spatial tube."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation

import r939_change_the_actual_spindle_rotation_field_by_active_period_flows_and_fit_a_single_integrable_physical_movie as cycles
import r939_certify_the_full_euclidean_position_period_of_the_saved_spindle_coframes_with_a_single_balanced_vector_flow_on_each_graph as verify

lie,lib,des=cycles.lie,cycles.lib,cycles.des


def profile(s,ends):
    width=ends[1]-ends[0];y=np.clip((s-ends[0])/width,0.,1.);z=1-y
    return y**3*(10-15*y+6*y*y),30*y*y*z*z/width,60*y*z*(1-2*y)/width**2


def plane(chord):
    e=chord/np.linalg.norm(chord);v=np.eye(3)[np.argmin(abs(e))]
    a=np.cross(e,v);a/=np.linalg.norm(a)
    return np.stack((a,np.cross(e,a)),axis=1)


def parameters(x,t,N):
    a=lie.temporal(t)@x.reshape(3,5)
    return a[:3],N@a[3:]


def map_jets(Y,p,nn,s,w,d,ends):
    h,hs,hss=profile(s,ends);R=Rotation.from_rotvec(h[:,None]*w).as_matrix()
    F=np.einsum('nij,knj->kni',R,Y)
    Y0=(R@(Y[0]-p)[:,:,None])[:,:,0];wx=np.cross(w,Y0)
    F[0]=p+Y0+h[:,None]*d
    F[3]+=2*hs[:,None]*np.cross(w,F[1])+hss[:,None]*(wx+d)+hs[:,None]**2*np.cross(w,wx)
    F[4]+=hs[:,None]*np.cross(w,F[2])
    F[1]+=hs[:,None]*(wx+d)
    return F,p+d,Rotation.from_rotvec(w).apply(nn)


def collect_graph(z,i,it,donor):
    with np.load(f'dualcoframe/actual-dual-coframe-{i}-{it}.npz') as f:
        g={k:f[k] for k in f.files}
    with np.load(f'vecs/coupled-vector-period-{i}-{it}.npz') as v:
        factor=int(v['flux_fraction_bits']);flow=v['integral_flux']*g['length'][:,None]/(2**factor)
        g['cost_bounds']=[float(v['lower']),float(v['upper'])]
    ids=g['ids'];g['W']=flow/np.linalg.norm(flow,axis=1).sum()
    g.update(s=z['s'][ids],u=z['u'][ids],p=np.zeros_like(g['A']),h=np.zeros_like(g['D']),B=(),
             Y=z['jets'][it][:,ids],pole=z['poles'][it,1],Npole=z['pole_normals'][it,1],it=it)
    delta=g['Y'][0]-donor['jets'][it,0,ids]
    if abs(delta[g['fixed']]).max()>2e-12:raise ArithmeticError('the inherited caps lost registration')
    g['a']=g['normalized']-(delta[g['right']]-delta[g['left']])/g['length'][:,None]
    return g


def form_change(g,w,d,ends):
    h,hs,_=profile(g['s'],ends)
    R=Rotation.from_rotvec(h[:,None]*w).as_matrix()
    A=np.einsum('nij,naj->nai',R,g['A'])
    D=np.einsum('nij,nabj->nabi',R,g['D']);D[:,0]+=hs[:,None,None]*np.cross(w,A)
    Y,p,npole=map_jets(g['Y'],g['pole'],g['Npole'],g['s'],w,d,ends)
    delta=Y[0]-g['Y'][0]
    edge=cycles.rotor.edge(g,A-g['A'],D-g['D'],g['left'],g['right'],False)[0]
    a=g['a']+(edge-delta[g['right']]+delta[g['left']])/g['length'][:,None]
    return dict(A=A,D=D,Y=Y,pole=p,Npole=npole,a=a)


def pairing(g,off):
    return float(np.sum(g['W']*off['a']))


def select(z,it,cfg):
    f=lie.repair.frame(z,it,cfg);m=cfg['pose_spatial_witnesses']
    rate=f['rate'];K=f['K'];d=f['gap'];opp=f['opp']
    high=np.argsort(rate[:,1])[-m:];low=np.argsort(rate[:,0])[:m]
    kp=np.argsort(K[:,1])[-m:];km=np.argsort(K[:,0])[:m]
    si=np.argsort(d)[-m:];ti=opp[si];n=len(rate)
    ids=np.unique(np.r_[high,low,kp,km,si[si<n],ti[ti<n]]);lookup=np.zeros(n+2,dtype=int)
    lookup[ids]=np.arange(len(ids));lookup[n:]=np.arange(2)+len(ids)
    return dict(it=it,t=float(z['times'][it]),Y=z['jets'][it][:,ids],s=z['s'][ids],
        pole=z['poles'][it],norm=z['pole_normals'][it],C=z['whiten'][ids],
        maps=[lookup[v] for v in (high,low,kp,km,si,ti)],tangent_count=len(ids))


def measures(f,w,d,window,cfg):
    y,p,n=map_jets(f['Y'],f['pole'][1],f['norm'][1],f['s'],w,d,window)
    P=lib.cap.tangent(y)@f['C'];la=np.linalg.eigvalsh(lie.tr(P)@P)
    K,_,_,_,normal=lib.md.core.prev.shape.principal(y)
    i,j,k,l,ii,jj=f['maps'];X=np.vstack((y[0],f['pole'][0],p));N=np.vstack((normal,f['norm'][0],n))
    r=cfg['radius'];gap=2*r-np.linalg.norm(X[ii]+r*N[ii]-X[jj]+r*N[jj],axis=1)
    return np.concatenate((la[i,1]-1,1-la[j,0],K[k,1],-K[l,0],gap))


def full(z,x,N,ends):
    Y=[];C=[];nn=[]
    for it,t in enumerate(z['times']):
        w,d=parameters(x,t,N)
        if t==0.:
            Y.append(z['jets'][it]);C.append(z['poles'][it]);nn.append(z['pole_normals'][it]);continue
        y,p,n=map_jets(z['jets'][it],z['poles'][it,1],z['pole_normals'][it,1],z['s'],w,d,ends)
        Y.append(y);C.append(np.stack((z['poles'][it,0],p)));nn.append(np.stack((z['pole_normals'][it,0],n)))
    return {**z,'jets':np.stack(Y),'poles':np.stack(C),'pole_normals':np.stack(nn)}


def physical(zs,cfg):
    return [lie.repair.maxima(z,cfg)[0] for z in zs]


def pose_model(zs,graphs,bas,N,ends,cfg):
    frames=[select(z,it,cfg) for z in zs[:3] for it in lie.select_times(z,cfg['cap_pose_times'])]
    gs=sum(graphs[:3],[]);g0=max(g['cost_bounds'][1] for g in gs)
    m=cfg['pose_spatial_witnesses'];scale=np.r_[np.full(2*m,max(bas['e']-.075,.015)),
           np.full(2*m,max(bas['k']-1/cfg['radius'],.02)),np.full(m,max(.001,bas['ball']))]
    goal=np.r_[np.full(2*m,.075),np.full(2*m,1/cfg['radius']),np.zeros(m)]
    orbit=np.eye(15);origin=np.zeros(15)
    def score(x):
        c=[pairing(g,form_change(g,*parameters(x,g['t'],N),ends))/g0 for g in gs]
        v=[(measures(f,*parameters(x,f['t'],N),ends,cfg)-goal)/scale for f in frames]
        return np.concatenate((c,*v))
    y=score(origin);ep=cfg['pose_fd_interval']
    J=np.stack([(score(ep*v)-score(-ep*v))/(2*ep) for v in orbit],axis=1)
    rot,trans=cfg['cap_pose_box'];bounds=[(-a,a) for a in np.tile([rot,rot,rot,trans,trans],3)]
    sol=linprog(np.r_[np.zeros(15),1.],A_ub=np.column_stack((J,-np.ones(len(J)))),b_ub=-y,
         bounds=bounds+[(0,None)],method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    # Distinct alternative using only genuine vector-circulation forces. The finite physical scan decides acceptance.
    H=J[:len(gs)];v=y[:len(gs)];fac=(H.T@H)+.08*np.eye(15);dx=-np.linalg.solve(fac,H.T@v)
    lim=np.array([b for a,b in bounds]);dx/=max(1.,np.max(abs(dx)/lim))
    return dict(pointwise=sol.x[:-1],circulation=dx),dict(normalized=y,matrix=J,objective=sol.fun,
                  net_flow_geometry_rank=int(np.linalg.matrix_rank(H)),cap_pose_scales=lim)


def recertify(graphs,dx,N,ends,cfg,out,step):
    path=out/f'physical-cap-pose-{step}';path.mkdir(exist_ok=True);info=[]
    for i,fs in enumerate(graphs):
        group=[]
        for g in fs:
            w,d=parameters(dx,g['t'],N);r=form_change(g,w,d,ends)
            key=path/f'actual-dual-coframe-{i}-{g["it"]}.npz'
            aux={k:g[k] for k in ('ids','t','left','right','length','fixed','eta')}
            np.savez_compressed(key,**aux,A=r['A'],D=r['D'],normalized=r['a'])
            rec=verify.solve(key,path,cfg);rec.pop('old_component_max');rec.pop('old_component_quadrature')
            with np.load(path/(rec['file']+'.npz')) as a:
                wv=a['integral_flux']*g['length'][:,None]/(2**int(a['flux_fraction_bits']))
            g.update(r);g['W']=wv/np.linalg.norm(wv,axis=1).sum();g['cost_bounds']=(rec['lower'],rec['upper'])
            group.append(rec)
        info.append(group)
    return info


def run(cfg,out):
    rep=dict(parent=47540045443,vector_source=47540372047,stages=[],complete=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    zs=[des.arrays(f'direct/direct-common-metric-physical-{i}.npz') for i in range(5)]
    groups=[]
    for i,z in enumerate(zs):
        z['whiten']=des.whiten(z['jets'][0])
        with np.load(f'periods/anchored-period-physical-spindle-{i}.npz') as table:previous={'jets':table['jets']}
        fs=[collect_graph(z,i,it,previous) for it in lie.select_times(z,cfg['rotation_times'])]
        groups.append(fs)
    chord=zs[0]['poles'][-1,1]-zs[0]['poles'][-1,0];N=plane(chord)
    rep['initial_pole_chord']=np.linalg.norm(zs[0]['poles'][0,1]-zs[0]['poles'][0,0])
    rep['terminal_pole_chord_before']=float(np.linalg.norm(chord))
    rep['reference_direction_spread']=max(float(np.linalg.norm(z['poles'][-1,1]-z['poles'][-1,0]-chord)) for z in zs)
    rep['old']=[{k:u[k] for k in ('e','k','ball','k0')} for u in physical(zs,cfg)]
    accepted=[]
    for k,ends in enumerate(cfg['cap_pose_windows']):
        start=lie.repair.compact(physical(zs[:3],cfg));g0=max(g['cost_bounds'][1] for fs in groups[:3] for g in fs)
        ds,mat=pose_model(zs,groups,start,N,ends,cfg)
        np.savez_compressed(out/f'cap-rigid-and-waist-rows-{k}.npz',**ds,**mat)
        rec=dict(ends=ends,old=start,old_vector=g0,model=float(mat['objective']),rank=mat['net_flow_geometry_rank'],trials=[])
        rep['stages'].append(rec);save()
        choices=[]
        for name,direction in ds.items():
            if np.linalg.norm(direction)<1e-9:continue
            for a in cfg['cap_pose_scales']:
                x=a*direction;new=[full(z,x,N,ends) for z in zs[:3]];cur=lie.repair.compact(physical(new,cfg))
                test=max(pairing(g,form_change(g,*parameters(x,g['t'],N),ends)) for fs in groups[:3] for g in fs)
                wr,dt=parameters(x,1.,N)
                row=dict(direction=name,scale=a,vector_lower_estimate=test,angle=float(np.linalg.norm(wr)),
                      shift=float(np.linalg.norm(dt)),**cur);rec['trials'].append(row)
                score=(cur['e']-start['e'])+.30*(cur['k']-start['k'])+3.1*(cur['ball']-start['ball'])+.14*(test-g0)
                if name=='pointwise' and a==1:
                    np.savez_compressed(out/f'complete-first-hard-pose-{k}.npz',jets=new[0]['jets'],poles=new[0]['poles'],
                        pole_normals=new[0]['pole_normals'],t=new[0]['times'],s=new[0]['s'],u=new[0]['u'],coefficients=x)
                choices.append((score,row,x))
            save()
        winning=None
        for h,(sc,row,x) in enumerate(sorted(choices,key=lambda v:v[0])[:cfg['cap_pose_full_candidates']]):
            forms=[[dict(g) for g in fs] for fs in groups]
            result=recertify(forms,x,N,ends,cfg,out,10*k+h)
            achieved=max(v['upper'] for fs in result[:3] for v in fs)
            allnew=[full(z,x,N,ends) for z in zs];val=physical(allnew,cfg)
            tag=dict(candidate=h,direction=row['direction'],scale=row['scale'],angle=row['angle'],shift=row['shift'],
                  true_vector_max=achieved,vector_certificates=result,
                  geometry=[{n:u[n] for n in ('e','k','ball','k0')} for u in val],
                  terminal_pole_chord=float(np.linalg.norm(allnew[0]['poles'][-1,1]-allnew[0]['poles'][-1,0])))
            rec.setdefault('certified_candidates',[]).append(tag);save()
            if (achieved<=g0+3e-6 and row['e']<=start['e']+5e-5 and row['k']<=start['k']+.00065
                    and row['ball']<=start['ball']+.000020 and sc< -1e-6):
                winning=(tag,x,allnew,forms);break
        if winning is None:
            print('CAP_POSE_EXCHANGE',json.dumps(dict(stage=k,status='no admitted physical pose',
                  rank=rec['rank'],model=rec['model'],candidates=[{q:v for q,v in s.items() if q!='vector_certificates'}
                  for s in rec.get('certified_candidates',[])])),flush=True);break
        tag,x,zs,groups=winning;accepted.append(x);np.save(out/'accepted-whole-cap-poses.npy',np.stack(accepted))
        rec['accepted']=tag['candidate'];save()
        print('CAP_POSE_EXCHANGE',json.dumps(dict(stage=k,**{a:v for a,v in tag.items() if a!='vector_certificates'})),flush=True)
        for i,z in enumerate(zs):
            np.savez_compressed(out/f'new-relative-cap-spindle-{i}.npz',**{a:b for a,b in z.items() if a!='whiten'})
    for i,val in enumerate(physical(zs,cfg)):
        rec={key:val[key] for key in ('e','k','ball','k0')}
        rep['complete'].append(rec);save();print('CAP_POSE_END',i,json.dumps(rec),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
