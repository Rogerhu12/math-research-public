"""Simultaneous temporal and material directions for an exact restored whole-sphere Bernstein position."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from r935_affine_reproduction_and_normalized_spherical_controls_for_the_returned_octic_paths import AveragedPath,bernstein
from r935_all_returned_octic_curvatures_and_ordered_partners_at_their_original_material_times import historical_grid


class Path(AveragedPath):
    def __init__(self,b):
        self.seed=np.array(b['coefficients']);self.axes=list(map(np.asarray,b['sites']))
        self.K=self.seed.shape[1]-1;self.lam=b['choice']['lambda'];self.degree=b['choice']['degree']
        self.slope=list(map(np.asarray,b['source_velocity']));self.cache={}

    def spatial_columns(self,source,grams,side,rows,cols,ridge):
        P=self.design(source);g=source.L@P[:,1:3];w=np.sqrt(source.weights+1/(5*len(P)))
        design=np.concatenate((w[:,None]*P[:,0],(.6*w[:,None,None]*g).reshape(-1,P.shape[2]),
                               (.13*w[:,None,None]*P[:,3:]).reshape(-1,P.shape[2])))
        H=design.T@design;scale=np.maximum(.004,np.sqrt(np.diag(H)))
        chol=cho_factor(H/scale[:,None]/scale[None,:]+ridge**2*np.eye(len(scale)),lower=True)
        rhs=[np.eye(P.shape[2])[j] for j in range(3)]
        J=self.design(grams[side])
        for material,derivative in rows:
            rhs.append(J[material,derivative])
        resp=cho_solve(chol,np.array(rhs).T/scale[:,None])/scale[:,None]
        # Preserve the span of the actual value/derivative directions on the entire old dictionary.
        u,sv,_=np.linalg.svd(resp/np.maximum(1.e-10,np.linalg.norm(resp,axis=0)),full_matrices=False)
        basis=u[:,:cols];return basis,sv.tolist()

    def piece(self,c,p,q,keep,t,order,ix):
        z=super().piece(c,p,q,keep,t,None,None)
        if order is not None:
            times=bernstein(self.K,t)@self.time[c.patch_leg]
            raw=(self.design(c)@self.U[c.patch_leg])[:,:,:,None]*times
            v=raw.reshape(*raw.shape[:2],-1);zero=np.zeros_like(v)
            z.P=np.concatenate((v,zero) if c.patch_leg==0 else (zero,v),axis=2)
            z.V=np.zeros_like(c.V);z.dim=1+3*z.P.shape[2]
        return z


def named(w,parent,held,stride,angle):
    data={'historical_labels':list(parent['previous_history_labels']),'historical_requests':list(parent['previous_history_requests']),'branches':[]}
    key=lambda n:tuple(map(float,n))
    ids={key(n):i for i,n in enumerate(data['historical_labels'])}
    def add(n,side):
        z=np.asarray(n,float)
        if side:z=z*np.array([-1,-1,1])
        k=key(z)
        if k not in ids:
            ids[k]=len(data['historical_labels']);data['historical_labels'].append(z.tolist())
        return ids[k]
    def rotate(n,a,sa,ca):
        return ca*n+sa*np.cross(a,n)+(1-ca)*(n@a)*a
    extra=[]
    for idx,b in enumerate(parent['branches']):
        old=b['whole'];data['branches'].append({'held':dict(anchor=old['anchor'],phases=[]),'at_whole_D':old})
        for leg in (0,1):
            phases=[r for r in old['phases'] if r['leg']==leg]
            worst=[max(phases,key=lambda r:r['eta']),max(phases,key=lambda r:r['curvature_ratio']),min(phases,key=lambda r:r['ball_gap'])]
            for r in worst:
                sign,src,tgt=r['ball_pair'];ns=[np.array(v) for v in (r['curvature_label'],src,tgt)]
                gs=[(np.array(j['label']),j['spectrum']) for j in r['worst_grams']]
                center=ns[0];u=np.eye(3)[np.argmin(abs(center))];u-=u@center*center;u/=np.linalg.norm(u)
                for axis in (u,np.cross(center,u)):
                    for step in (-angle,angle):
                        rot=lambda v:rotate(v,axis,np.sin(step),np.cos(step))
                        extra.append(dict(parent=idx,origin='neighbor of returned extremum',side=leg,load=r['load'],
                           old_tau=old['tau'],grams=[(add(rot(n),leg),s) for n,s in gs],curvature=add(rot(ns[0]),leg),
                           old_curvature_ratio=r['curvature_ratio'],sign=int(sign),source=add(rot(ns[1]),leg),
                           target=add(rot(ns[2]),leg),old_gap=r['ball_gap']))
    data['historical_requests']+=extra
    g,r=historical_grid(w,data,held,stride)
    for s,c in enumerate(g[:2]):c.patch_leg=s
    return g,r


def directions(path,grid,named,req,last,keep,it,cfg):
    rows=last['rows'];focus=it%3
    keys=[lambda r:max(np.max(abs(np.asarray(x)-1)) for x in r['current_gram_spectra']),
          lambda r:np.max(abs(r['current_signed_curvatures'])),lambda r:-min(r['both_orders_and_signs'])]
    U=[];info=[]
    for side in (0,1):
        relevant=[r for r in rows if req[r['request']]['side']==side]
        tags=[]
        for keyidx in (focus,(focus+1)%3,(focus+2)%3):
            for obs in sorted(relevant,key=keys[keyidx],reverse=True)[:cfg['hot_count']]:
                r=req[obs['request']]
                if keyidx==0:tags.extend((j,d) for j,_ in r['grams'] for d in (1,2))
                if keyidx==1:tags.extend((r['curvature'],d) for d in (3,4,5,1,2))
                if keyidx==2:tags.extend((j,d) for j in (r['source'],r['target']) for d in (0,1,2))
        mat,sv=path.spatial_columns(grid[side],named,side,list(dict.fromkeys(tags)),cfg['spatial_rank'],cfg['spatial_ridge'])
        U.append(mat);info.append(sv)
    n=min(u.shape[1] for u in U);path.U=[u[:,:n] for u in U]
    t=np.arange(path.K+1)/path.K
    phase=req[max(rows,key=keys[focus])['request']]['load']
    t0=max(.1,phase);waves=np.column_stack((t,t*t,t*(1-t)*np.exp(-((t-t0)/.25)**2)))
    if keep:waves[1]=0
    path.time=[waves.copy(),waves.copy()]
    if keep:path.time[0][-1]=0.
    return n,dict(temporal_control_vectors=path.time,material_columns=path.U,singular_values=info,focus=focus)


def update(path,q,step):
    n=path.U[0].shape[1];d=step.reshape(2,n,path.time[0].shape[1],3);v=q.copy()
    for s in (0,1):v[s]+=np.einsum('tc,bj,jcd->tbd',path.time[s],path.U[s],d[s],optimize=True)
    return v
