"""Retain each archived true load, bad material spectrum, signed principal curvature and ordered sphere contact."""
from collections import defaultdict
import numpy as np
from r935_actual_finite_tensors_and_two_material_registrations_on_the_quartic import rows
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import labels
from r935_globally_regular_transverse_fields_from_six_rotated_positions_of_the_actual_octic_sphere import at


def history_chart(world,source,feature_loads):
    n,weights=labels(3,9,.317);raw=list(n);wt=list(weights)
    index={tuple(v):i for i,v in enumerate(n)};R=np.diag([-1.,-1.,1.]);groups=defaultdict(list)
    def tag(v,side):
        v=np.asarray(v,float)
        if side:v=v@R
        key=tuple(v)
        if key not in index:index[key]=len(raw);raw.append(v);wt.append(0.)
        return index[key]
    for name in ('held','whole_radius_finite_reads'):
        view=source[name]
        for v in view['anchor']['diameter_material']+view['anchor']['explicit_pair']['material_labels']:tag(v,0)
        for z in view['phases']:
            i=z['physical_leg'];t=z['meridian_load'];s,p,q=z['ball_pair']
            groups[i,t].append(dict(scope=name,k=[tag(z['curvature_label'],i)],
                g=[tag(a['label'],i) for a in z['worst_grams']],e=[[tag(p,i),tag(q,i)]],old_sign=s,
                old_tau=view['radius'],old_k=z['curvature_ratio'],old_gap=z['ball_gap']))
    for i,z in enumerate(source['time_curvature_and_ordered_contacts']):
        ks=[tag(v,i) for v in z['material_labels']]
        pairs=[[tag(p,i),tag(q,i)] for p,q in z['pair_labels']]
        for t in feature_loads:groups[i,t].append(dict(scope='original time-cell contacts at feature load',k=ks,g=[],e=pairs))
    for i,leg in enumerate(source['time_bounds_on_held_materials']):
        for z in leg:
            j=tag(z['material'],i);a,b=z['interval']
            for t in (a,(a+b)/2,b):groups[i,t].append(dict(scope='original Gram time-cell label',g=[j],k=[],e=[]))
    grid=at(world,np.array(raw),np.array(wt))
    return grid,dict(groups)


def fixed_points(stage,tau,requests,cfg,dD=None,detail=False):
    Y=stage.X;T=Y[:,1:3];P=Y[:,0];Z=Y[:,3:];L0=stage.L
    W=np.cross(T[:,0],T[:,1]);areas=np.linalg.norm(W,axis=1)
    if min(areas)<1.e-11:raise ValueError('singular tangent at a retained source')
    N=W/areas[:,None];I=T@T.swapaxes(1,2);ii=np.linalg.inv(I);L=np.linalg.inv(np.linalg.cholesky(I))
    GT=L0@T;gv,gu=np.linalg.eigh(GT@GT.swapaxes(1,2))
    II=np.einsum('nkd,nd->nk',Z,N)[:,[0,1,1,2]].reshape(-1,2,2)
    kv,ku=np.linalg.eigh(L@II@L.swapaxes(1,2))
    kg=sorted({i for r in requests for i in r['g']})
    kk=sorted({i for r in requests for i in r['k']})
    pair=sorted({k for r in requests for a,b in r['e'] for k in ((a,b),(b,a))})
    gap=1.;gs=np.max(abs(gv[kg]-1)) if kg else 0.;cur=tau*np.max(abs(kv[kk])) if kk else 0.
    linear=dD is not None;rv=[];jj=[];pair_data=[]
    def add(val,indices,d,weight,radius=0.):
        grad=stage.bind(rows(stage,np.asarray(indices),np.asarray(d)).sum(axis=0))
        rv.append(weight*val);jj.append(weight*(grad+radius*.1*dD))
    if linear:
        for i in kg:
            for h in (0,1):
                z=gu[i,:,h];a=z@L0[i];v=z@GT[i];d=np.zeros((1,6,3));d[0,1:3]=2*a[:,None]*v
                add(gv[i,h]-1,[i],d,cfg['peak_weight']/max(1.,len(kg)**.5))
        for i in kk:
            for h,k in enumerate(kv[i]):
                if tau*abs(k)<=cfg['knee']:continue
                a=ku[i,:,h]@L[i];p=np.array([a[0]**2,2*a[0]*a[1],a[1]**2])
                d=np.zeros((1,6,3));gamma=ii[i]@T[i]@(p@Z[i])
                d[0,3:]=p[:,None]*N[i];d[0,1:3]=-gamma[:,None]*N[i]-2*k*a[:,None]*(a@T[i])
                add(tau*abs(k)-cfg['knee'],[i],tau*np.sign(k)*d,cfg['curvature_weight']/max(1.,len(kk)**.5),abs(k))
    for i,j in pair:
        v=P[j]-P[i];sq=v@v;nn=N[i]@v
        if sq<=1.e-22:raise ValueError('coincident historically distinct positions')
        signed=[]
        for sign in (-1,1):
            g=sq/tau**2-2*sign*nn/tau;gap=min(gap,g);signed.append(g)
            if linear and g<cfg['ball_margin']:
                a=ii[i]@T[i]@v;e=v-sign*tau*N[i];d=np.zeros((2,6,3))
                d[0,0]=2*e/tau**2;d[1,0]=-d[0,0];d[0,1:3]=-2*sign/tau*a[:,None]*N[i]
                add(cfg['ball_margin']-g,[i,j],d,cfg['ball_weight']/max(1.,len(pair)**.5),2*sq/tau**3-2*sign*nn/tau**2)
        if detail:pair_data.append([i,j,*signed])
    rec=dict(metrics=[float(gs),float(cur),float(gap)],counts=[len(kg),len(kk),len(pair)])
    if detail:rec.update(gram=[[i,*gv[i]] for i in kg],signed_physical_curvature=[[i,*kv[i]] for i in kk],ordered_pairs=pair_data)
    if not linear:return rec
    J=np.asarray(jj).reshape(-1,len(dD))
    return rec,J.T@J,-J.T@np.asarray(rv)
