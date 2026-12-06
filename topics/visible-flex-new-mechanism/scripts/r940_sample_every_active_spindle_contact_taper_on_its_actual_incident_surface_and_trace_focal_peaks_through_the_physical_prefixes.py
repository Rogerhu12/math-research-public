"""Locate the transition of each accepted contact map on the true input surface of that map."""
from fractions import Fraction
from pathlib import Path
import json
import sys
import time

import numpy as np

import r940_replay_the_joint_endpoint_rotations_translations_and_dilations_on_the_complete_material_spindle_movie as live
import r940_recover_the_actual_bare_material_parameters_of_spindle_ball_ends_and_focal_peaks_and_sample_their_physical_tangent_disks as ring

full = live.full
Q = Fraction


def read(path):
    with np.load(path) as z:
        return {k:z[k] for k in ('W','N','K','coordinate')}


def combine(parts):
    q = np.vstack([a['coordinate'] for a in parts])
    index = np.unique(q,axis=0,return_index=True)[1]
    return dict(coordinate=q[index],W=np.concatenate([a['W'] for a in parts],axis=1)[:,index],
                N=np.vstack([a['N'] for a in parts])[index],K=np.vstack([a['K'] for a in parts])[index])


def fresh_jets(parent,t,q):
    W,N,K=ring.jets(parent,t,q)
    return dict(W=W,N=N,K=K,coordinate=q)


def seed_initial(src,j,M,t,out):
    old = [read(src/f'actual-depth-strain-{s}-{j}.npz') for s in ('patch','independent')]
    old.append(read(src/f'additional-physical-true-rings-{j}.npz'))
    # Cover the rest of the free annulus as well as the already measured local charts.
    x=np.r_[np.linspace(0.,.22,22,endpoint=False),np.linspace(.22,.84,16,endpoint=False),np.linspace(.84,1.,11)]
    a=2*np.pi*(np.arange(80)+.31)/80
    xx,uu=np.meshgrid(x,a,indexing='ij')
    uniform=fresh_jets(M.parent,t,np.column_stack([xx.ravel(),uu.ravel()]))
    np.savez_compressed(out/f'pre-contact-complete-periodic-seed-{j}.npz',**uniform)
    return combine(old+[uniform])


def proposals(q,W,F,phi):
    D=W[0]-F.center
    radii=np.sqrt(np.maximum(np.sum((D@F.form)*D,axis=1),0.))
    coarse=np.argsort(radii)[:min(480,len(radii))]
    centers=[]
    for i in coarse:
        if not centers or all(np.linalg.norm(((W[0,i]-W[0,k])@F.rotation.T)/F.widths)>.38 for k in centers):
            centers.append(i)
        if len(centers)==2:break
    target=np.array([F.flat,.52,.61,.70,.78,.865,.94,.983,1.018])
    pts=[];levels=[]
    for k in centers:
        T=W[1:3,k]
        L=np.linalg.cholesky(T@F.form@T.T)
        grad=T@F.form@D[k]
        bias=np.linalg.solve(L.T,np.linalg.solve(L,grad))
        closest=D[k]-T.T@bias
        mu=max(0.,float(closest@F.form@closest))
        for rid,s in enumerate(target):
            if s*s<=mu+2e-10:continue
            angles=phi+2*np.pi*(np.arange(18)+rid*.217)/18.
            v=np.stack([np.cos(angles),np.sin(angles)])
            shift=-bias[None,:]+np.sqrt(s*s-mu)*np.linalg.solve(L.T,v).T
            choose=(q[k,0]+shift[:,0]>=0)&(q[k,0]+shift[:,0]<=1)&(np.abs(shift[:,0])<.16)&(np.abs(shift[:,1])<1.15)
            coords=q[k]+shift[choose]
            coords[:,1]%=2*np.pi
            pts.extend(coords);levels.extend([float(s)]*len(coords))
    return np.asarray(pts,float).reshape(-1,2),np.asarray(levels),float(radii.min())


def curvature(W,N):
    T=W[1:3].transpose(1,0,2)
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    n*=np.where(np.sum(n*N,axis=1)<0.,-1.,1.)[:,None]
    b=-np.einsum('ani,ni->an',W[3:],n)
    G=T@T.transpose(0,2,1);L=np.linalg.cholesky(G)
    a=np.stack((b[0],b[1],b[1],b[2]),axis=-1).reshape(-1,2,2)
    m=np.linalg.solve(L,a);m=np.linalg.solve(L,m.transpose(0,2,1))
    return np.linalg.eigvalsh(m),n


def shell_bounds(F,c):
    # Each bound is rational for the exact normalized geometric frame and
    # the binary-rational control, semiaxes and plateau width. Its ray factor
    # dominates all smaller time/clearance-weighted control magnitudes.
    rmin,rmax=map(Q,(float(min(F.widths)),float(max(F.widths))))
    flat=Q(float(F.flat));mag=abs(Q(float(c))); one=Q(1)
    edges=[flat+(1-flat)*Q(i,16) for i in range(17)]
    bounds=[]
    for a,b in zip(edges,edges[1:]):
        lo,hi=(1-b)/(1-flat),(1-a)/(1-flat)
        ds=min(Q(15,8),30*hi**2*(1-lo)**2)/(1-flat)
        dds=min(Q(6),60*hi*(1-lo)*max(abs(1-2*lo),abs(1-2*hi)))/(1-flat)**2
        g=ds/rmin;h=(dds+ds/a)/rmin**2
        R=b*rmax
        if F.kind=='translation':
            z=mag*g
            if z>=1:raise ArithmeticError('Translation infeasible in the isotropic Lipschitz bound')
            lip=1+z;inverse=1/(1-z);second=mag*h
        elif F.kind=='scale':
            fac=1-mag
            radial=1-mag*(1+ds*b)
            if min(fac,radial)<=0:raise ArithmeticError('Dilation loses positive radial speed')
            lip=1+mag+mag*R*g;inverse=(1+mag*R*g/radial)/fac
            second=mag*(2*g+R*h)
        else:
            lip=1+mag*R*g;inverse=lip
            second=mag*(2*g+R*h)+mag**2*R*g*g
        # If |k_i| <= B on input, output is bounded by first * B + constant.
        bounds.append(dict(radius_range=[str(a),str(b)],first=str(lip*inverse**2),constant=str(second*inverse**2)))
    return bounds


def closer_chart(parent,t,uv,f,history):
    # Locate the nearest true prefix point in the ellipsoidal norm. The
    # subsequent rings are still independently re-evaluated in the true chart.
    q=uv.copy()
    for k in range(5):
        data=fresh_jets(parent,t,q);W=data['W']
        for other,c in history:
            W=full.height(W,c) if other is None else other.apply(W,c)
        if k==4:return q,W
        T=W[1:3].transpose(1,0,2);diff=(W[0]-f.center)@f.form
        g=T@f.form@T.transpose(0,2,1)
        step=np.linalg.solve(g,np.einsum('nij,nj->ni',T,diff)[:,:,None])[:,:,0]
        scale=np.minimum.reduce([np.ones(len(q)),.04/np.maximum(abs(step[:,0]),1e-15),.15/np.maximum(abs(step[:,1]),1e-15)])
        q-=scale[:,None]*step;q[:,0]=np.clip(q[:,0],0.,1.);q[:,1]%=2*np.pi


def evaluate(params,M,t,out,j):
    seed=seed_initial(params,j,M,t,out)
    ops,_=M.layers(t)
    W=seed['W'].copy()
    proposed=[];indices=[];wanted=[];descriptions=[];bounds=[]
    fields=0;history=[]
    for group,(fs,dz) in enumerate(ops):
        for slot,(f,c) in enumerate(fs):
            q,s,minr=proposals(seed['coordinate'],W,f,fields*.349)
            if not len(q):
                delta=(W[0]-f.center)@f.rotation.T/f.widths
                best=np.argsort(np.sum(delta*delta,axis=1))[:3]
                small,short=closer_chart(M.parent,t,seed['coordinate'][best],f,history)
                q,s,minr=proposals(small,short,f,fields*.349)
            proposed.extend(q);wanted.extend(s.tolist());indices.extend([fields]*len(s))
            descriptions.append(dict(field=fields,group=group,slot=slot,kind=f.kind,center=f.center.tolist(),
                                widths=f.widths.tolist(),control=float(c),seed_min_radius=minr,shell_proposals=len(q)))
            bounds.append(dict(field=fields,subshells=shell_bounds(f,c)))
            W=f.apply(W,c);history.append((f,c));fields+=1
        W=full.height(W,dz);history.append((None,dz))
    p0=np.asarray(proposed);which=np.asarray(indices,int);levels=np.asarray(wanted)
    if not len(which):raise ArithmeticError('No true incident contact taper could be located')
    evaluations=0
    def measure(p,correct):
        nonlocal evaluations
        # Rounded decimal locations are explicit input parameters. Associations
        # of several operators with one measured material point remain separate.
        u=np.round(p,12);u[:,1]%=2*np.pi
        uv,inverse=np.unique(u,axis=0,return_inverse=True)
        raw=fresh_jets(M.parent,t,uv);evaluations+=len(uv)
        W=raw['W'].copy();radius=np.empty(len(p))
        step=np.zeros_like(p);i=0
        for fs,dz in ops:
            for f,c in fs:
                rows=np.flatnonzero(which==i);k=inverse[rows]
                D=W[0,k]-f.center;T=W[1:3,k].transpose(1,0,2);H=D@f.form
                r=np.sqrt(np.maximum(np.sum(H*D,axis=1),0.));radius[rows]=r
                if correct:
                    # Minimum physical-length material correction for the TRUE prefix radius.
                    a=np.einsum('nai,ni->na',T,H)/np.maximum(r,1e-12)[:,None]
                    G=T@T.transpose(0,2,1);n=np.linalg.solve(G,a[:,:,None])[:,:,0]
                    size=np.einsum('ni,ni->n',a,n)
                    delta=levels[rows]-r
                    active=(abs(delta)>.006)&(abs(delta)<.65)&(size>1.e-9)
                    gain=np.where(active,np.clip(delta,-.17,.17)/np.maximum(size,1e-9),0.)
                    v=n*gain[:,None]
                    good=(p[rows,0]+v[:,0]>0)&(p[rows,0]+v[:,0]<1)&(abs(v[:,0])<.06)&(abs(v[:,1])<.31)
                    step[rows[good]]=v[good]
                W=f.apply(W,c);i+=1
            W=full.height(W,dz)
        K,N=curvature(W,raw['N'])
        final=dict(W=W,K=K,N=N,coordinate=uv)
        return raw,final,inverse,radius,step

    raw,cur,inv,radii,step=measure(p0,True)
    first=float(abs(cur['K']).max())
    np.savez_compressed(out/f'true-surfaces-of-every-contact-taper-{j}-0.npz',
                        **cur,parent_W=raw['W'],parent_N=raw['N'],parent_K=raw['K'],
                        field_index=which,target=levels,measured=radii,association=inv)
    p1=p0+step
    p1[:,1]%=2*np.pi
    changed=np.any(step!=0,axis=1)
    parts=[cur]
    if np.any(changed):
        retain_which,retain_level=which,levels
        which,levels=which[changed],levels[changed]
        raw2,cur2,inv2,r2,_=measure(p1[changed],False)
        np.savez_compressed(out/f'true-surfaces-of-every-contact-taper-{j}-1.npz',
                            **cur2,parent_W=raw2['W'],parent_N=raw2['N'],parent_K=raw2['K'],
                            field_index=which,target=levels,measured=r2,association=inv2)
        actual=radii.copy();actual[changed]=r2;which,levels=retain_which,retain_level
        parts.append(cur2)
    else:
        actual=radii
    seedK,seedN=curvature(W,seed['N'])
    parts.append(dict(W=W,K=seedK,N=seedN,coordinate=seed['coordinate']))
    allpoints=combine(parts)
    peak=np.max(abs(allpoints['K']),axis=1)
    top=[]
    for k in np.argsort(peak)[::-1]:
        if all(np.linalg.norm(allpoints['W'][0,k]-allpoints['W'][0,s])>.017 for s in top):top.append(int(k))
        if len(top)==14:break
    uv=allpoints['coordinate'][top];snapshots={};nodes=[];seen=set();current=M.parent
    while current is not None and id(current) not in seen and hasattr(current,'eval'):
        seen.add(id(current));nodes.append(current);current=getattr(current,'parent',None)
    original=[]
    for i,node in enumerate(nodes):
        own=getattr(node,'__dict__',{}).get('eval');call=node.eval;original.append(own)
        def watch(*a,_call=call,_i=i,**kw):
            f=_call(*a,**kw)
            if 'K' in f and np.shape(f['K'])==(len(uv),2):
                snapshots[f'prefix_{_i}_K']=f['K'].copy()
                snapshots[f'prefix_{_i}_X']=f['X'].copy()
            return f
        node.eval=watch
    try:bare=fresh_jets(M.parent,t,uv)
    finally:
        for node,own in zip(nodes,original):
            if own is None:del node.eval
            else:node.eval=own
    traced=bare['W'].copy();line=[bare['K']];ids=[-1];i=0
    for fs,dz in ops:
        for f,c in fs:
            traced=f.apply(traced,c)
            line.append(curvature(traced,bare['N'])[0]);ids.append(i);i+=1
        traced=full.height(traced,dz);line.append(curvature(traced,bare['N'])[0]);ids.append(-2)
    err=float(abs(traced-allpoints['W'][:,top]).max())
    if err>1e-6:raise ArithmeticError(('The true prefix reconstruction changed a retained peak',err))
    np.savez_compressed(out/f'full-focal-history-at-separated-contact-shell-witnesses-{j}.npz',UV=uv,
                        W=traced,stages=ids,curvatures=np.stack(line),**snapshots)
    diagnostic=[]
    for i0,d in enumerate(descriptions):
        ix=which==i0
        for key,val in [('hits_within_0p025',int(np.sum(abs(actual[ix]-levels[ix])<.025))),
                        ('maximum_final_radial_error',float(np.max(abs(actual[ix]-levels[ix]))) if np.any(ix) else None)]:d[key]=val
        diagnostic.append(d)
    (out/f'whole-space-Hessian-amplification-for-every-contact-map-and-shell-{j}.json').write_text(json.dumps(bounds))
    (out/f'measured-spheroidal-transition-coverage-{j}.json').write_text(json.dumps(diagnostic))
    return dict(index=j,fields=fields,proposals=len(p0),corrected=int(changed.sum()),new_parent_points=evaluations,
                unique_total=len(peak),matched_pre=int(np.sum(abs(radii-levels)<.025)),
                matched_post=int(np.sum(abs(actual-levels)<.025)),minimum_matches_per_field=min(d['hits_within_0p025'] for d in diagnostic),reached_fields=sum(d['hits_within_0p025']>0 for d in diagnostic),
                first_curvature_peak=float(first),final_signed=[float(allpoints['K'].min()),float(allpoints['K'].max())],
                witnesses=[dict(q=uv[n].tolist(),X=traced[0,n].tolist(),start=bare['K'][n].tolist(),end=line[-1][n].tolist()) for n in range(len(uv))],
                ancestor_names=[type(d).__module__ for d in nodes],comparison_error=err,
                ancestor_peak_profiles={k:[float(vv.min()),float(vv.max())] for k,vv in snapshots.items() if k.endswith('_K')})


def main(cfg,src,out):
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=live.Movie(pc,src);rows=[];tic=time.perf_counter()
    for j in (3,8):
        rows.append(evaluate(src,M,M.ts[j],out,j))
        report=dict(anchors=rows,seconds=time.perf_counter()-tic)
        (out/'summary.json').write_text(json.dumps(report,allow_nan=False))
        print('REGISTERED_ALL_CONTACT_SHELLS',json.dumps(report['anchors'][-1],allow_nan=False),flush=True)
        
if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
