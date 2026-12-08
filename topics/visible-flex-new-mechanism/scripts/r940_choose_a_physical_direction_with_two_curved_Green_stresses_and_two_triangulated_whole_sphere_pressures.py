"""Complete physical update for four finite sphere objectives on one fixed chart and one film seat."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree

from arclength_eighteenth import ArcAtlas, Windows, geometry_only
from complete_frozen_world import CompoundedCarrier,read
from curved_material_quadratic import Atlas, ReciprocalDerivatives, angular_mesh, radial_mesh, make_rows
from curved_green_stress import independent_adjoint, physical_stress, field_derivatives, physical_gate, new_price
from joined_material import member
from open_orbit_green import OrbitFields
from two_closed_physical_prices import geometry,choose
from persistent_physical_steps import cluster,add_contact_columns
from whole_round_green import closed_test
import complete_geometry_proposal as old


class Capture(ArcAtlas):
    def __init__(self,model,ns):
        super().__init__(model,ns,Windows())
        self.rows=[]
    def tensors(self,kind,x,t):
        if kind=='side': y,yx,yt=self.labels(x,t)
        else: y=x
        tmp=[]
        self.observer=lambda kk,q,z,W,A,B:tmp.append((W,A,B))
        Atlas.tensors(self,kind,y,t)
        self.observer=None
        W,E1,E2=tmp[0]
        if kind=='side':E2=E2+E1*yt[:,None];E1=E1*yx[:,None]
        E=np.stack((E1,E2),axis=1)
        ar=np.linalg.norm(np.cross(E1,E2),axis=1)
        a=np.empty((len(x),2,2))
        a[:,0,0]=np.einsum('ni,ni->n',E2,E2)/ar
        a[:,1,1]=np.einsum('ni,ni->n',E1,E1)/ar
        a[:,0,1]=a[:,1,0]=-np.einsum('ni,ni->n',E1,E2)/ar
        ix=['waist','strip','side','outer_top','inner_top','pole'].index(kind)
        self.rows.append((ix,x.copy(),t,W,E))
        return a,ar,[0.,0.,0.]


def sample_metrics(W):
    X=W[:,0];N=-np.cross(W[:,1],W[:,2])
    area=np.linalg.norm(N,axis=1);N/=area[:,None]
    g=W[:,1:3]@W[:,1:3].transpose(0,2,1)
    l,m,n=np.einsum('nki,ni->nk',W[:,3:],N).T
    h=(l*g[:,1,1]+n*g[:,0,0]-2*m*g[:,0,1])/(2*area**2)
    k=abs(h)+np.sqrt(np.maximum(0.,h*h-(l*n-m*m)/area**2))
    AX=N*np.array([1.,.116,4.])
    return N,k,np.einsum('ni,ni->n',AX,X),np.einsum('ni,ni->n',AX,N),2*np.linalg.norm(X,axis=1)


def margins(g,d):
    n,k,p,q,diam=g
    return np.stack((10/d-k,p-d/10*q-.005,d-diam),axis=1)


def window(gs):
    low=max(g[-1].max() for g in gs)
    up=min(min(10/g[1].max(),np.min(10*(g[2]-.005)/g[3])) for g in gs)
    return float(low),float(up)


def transform(W,work,L,c):
    return np.concatenate([W[j:j+16000]+work.move(W[j:j+16000],L,c) for j in range(0,len(W),16000)])


def gradient_columns(bank,level):
    X,M=level['X'],level['M']
    tree=cKDTree(X);mask,dm=physical_gate(X,level['L'])
    work=[]
    for j,k in enumerate(bank.components):
        _,p=field_derivatives(bank,j,X,tree,mask,dm)
        work.append(np.einsum('ni,ni->',M[:,k],p))
    return np.array(work)


def quadrature_breakdown(rows,regs,green,angle,stream):
    """The certificate is conditional on true integrals; this routine prices the same expressions discretely."""
    gap2=0.;active_m=[];capacity=[];names=['waist','strip','side','outer_top','inner_top','pole']
    stats=np.zeros((6,4));cells=[]
    for (ids,V,B,w,A,area),reg in zip(rows,regs):
        def derivative(a):
            return np.einsum('nqik,ni->nqk',B,a[ids]-a[ids][:,:1],optimize=True)
        u=green[ids]@V.T;gu=derivative(green);dh=derivative(angle);dh[:,:,0]+=1
        rot=np.einsum('nqij,nqj->nqi',A,dh);rot=np.stack((-rot[:,:,1],rot[:,:,0]),axis=2)
        diff=gu-rot
        ga=np.einsum('nqi,nqij,nqj,nq->nq',diff,A,diff,w)
        speed=np.einsum('nqi,nqij,nqj->nq',gu,A,gu)/area;f=1/np.cosh(u)
        dm=(w*area*f*f).ravel();ds=(w*area*speed).ravel()
        active_m.append(dm);capacity.append(ds);k=reg[0];gap2+=ga.sum()
        dr=derivative(stream)-(f/np.sqrt(speed))[:,:,None]*gu
        err=np.einsum('nqi,nqij,nqj,nq->nq',dr,A,dr,w)
        stats[k]+=[ga.sum(),err.sum(),dm.sum(),(w*area).sum()]
        for j in np.argsort(-ga.sum(axis=1))[:3]:
            cells.append((float(ga[j].sum()),names[k],float(reg[1].reshape(ga.shape)[j].mean()),float(reg[2])))
    m=np.concatenate(active_m);cap=np.concatenate(capacity);rank=np.argsort(-(m/cap))
    cc=np.cumsum(cap[rank]);cm=np.cumsum(m[rank])
    j=int(np.searchsorted(cc,gap2));used=0. if j==0 else float(cc[j-1]);benefit=0. if j==0 else float(cm[j-1])
    if j<len(rank):benefit+=(gap2-used)*m[rank[j]]/cap[rank[j]]
    return dict(per_chart={name:row.tolist() for name,row in zip(names,stats)},
                chart_columns=['squared_primal_flux_mismatch','squared_stream_mismatch','sech_squared_mass','area'],
                squared_green_flux_budget=float(gap2),sampled_bathtub_angular_norm_bound=float(2*np.sqrt(benefit)),
                largest_angular_cells=sorted(cells,reverse=True)[:16])


def reprice(level,W):
    out=[];beg=0
    for row,B in zip(level['rows'],level['frames']):
        ids,V,grad,weights,A0,area0=row
        n=len(B);F=B@W[beg:beg+n,1:3];beg+=n
        X,T=F[:,0],F[:,1];area=np.linalg.norm(np.cross(X,T),axis=1)
        A=np.empty((n,2,2))
        A[:,0,0]=np.einsum('ni,ni->n',T,T)/area
        A[:,1,1]=np.einsum('ni,ni->n',X,X)/area
        A[:,0,1]=A[:,1,0]=-np.einsum('ni,ni->n',X,T)/area
        out.append((ids,V,grad,weights,A.reshape(A0.shape),area.reshape(area0.shape)))
    if beg!=len(W):raise ValueError('incomplete chart at deformed points')
    return new_price(out,level['n'],level['waist'],level['tail'])


def reciprocal_four_feet(model,record,dmin):
    """Four physical neighbours remove both the normal and the second derivatives from the final test."""
    import itertools
    from scipy.linalg import eigh
    results=[];seen=[]
    for tag,row in record['windows'].items():
        if 'd_max_focal' not in row:continue
        bound,hit=row['d_max_focal']
        kind=hit['block']
        if kind not in ('strip','side'):continue
        center=np.array([model.base.waist.period*hit['raw_angular_argument']/(2*np.pi),hit['second_parameter']])
        if any(kind==k and np.linalg.norm(p-center)<1e-8 for k,p in seen):continue
        seen.append((kind,center.copy()))
        def jets(uv):
            if kind=='strip':Q=model.base.strip_patch(uv[:,0],uv[:,1])
            else:Q=model.base.side_patch(uv[:,0],uv[:,1])
            return model.move(Q)
        W=jets(center[None,:])[0];E=W[1:3];n=-np.cross(*E);n/=np.linalg.norm(n);g=E@E.T
        l,m,k=W[3:]@n;ev,evec=eigh([[l,m],[m,k]],g)
        order=np.argsort(-abs(ev));four=[]
        for h in (.004,.002,.001,.0005):
            uv=[]
            for j in order:
                v=evec[:,j]
                acceleration=v[0]**2*W[3]+2*v[0]*v[1]*W[4]+v[1]**2*W[5]
                correction=np.linalg.solve(g,E@acceleration)
                uv.extend([center+h*v-.5*h*h*correction,center-h*v-.5*h*h*correction])
            uv=np.array(uv)
            if uv[:,1].min()<=0 or uv[:,1].max()>= (.03 if kind=='strip' else 1.):continue
            X=jets(uv)[:,0];chord=X-W[0];length=np.linalg.norm(chord,axis=1)
            a=chord/length[:,None]**2
            M=np.array([.5*(a[0]+a[1]),.5*(a[0]-a[1]),.5*(a[2]-a[3])])
            inverse=np.linalg.inv(M);signs=np.array(list(itertools.product((-1.,1.),repeat=3)))
            upper=.5*np.max(np.linalg.norm(signs@inverse.T,axis=1))
            eps=2e-12
            err=eps/(length*(length-eps))
            er=np.array([.5*(err[0]+err[1]),.5*(err[0]+err[1]),.5*(err[2]+err[3])])
            unitmax=np.max(np.linalg.norm((signs*(5/dmin+er))@inverse.T,axis=1))
            four.append(dict(h=h,material=uv.tolist(),positions=X.tolist(),upper=float(upper),
                             hypothetical_true_position_errors_1e12_at_required_diameter_max_normal=float(unitmax)))
        results.append(dict(tag=tag,kind=kind,center= center.tolist(),P=W[0].tolist(),approx_shape_radius=float(1/max(abs(ev))),four=four))
    return results


def linproblem(A,b,work,bank,d,phase):
    n=len(bank.radii);m=len(work)
    mat=np.vstack((np.column_stack((A[:,:n],-A[:,:n],A[:,-1],np.zeros(len(A)),-np.ones(len(A)))),
                   np.column_stack((work,-work,np.zeros(m),-np.ones(m),np.zeros(m))),
                   np.r_[1+1/bank.radii,1+1/bank.radii,0.,0.,0.][None,:]))
    lim=.042*np.minimum(1.,(bank.radii/.55)**2)
    bounds=[(0.,float(x)) for x in lim]*2+[(max(-.055,9.091-d),min(.055,9.58-d)),(-1.,.25),(0.,None) if phase else (0.,0.)]
    rs=linprog(np.r_[np.zeros(2*n+1),.0001 if phase else 1.,1000.],
               A_ub=mat,b_ub=np.r_[b,np.zeros(m),.53],bounds=bounds,method='highs')
    if not rs.success:return None,None,dict(message=rs.message)
    return rs.x[:n]-rs.x[n:2*n],float(rs.x[-3]),dict(upper=float(rs.x[-2]),slack=float(rs.x[-1]),work=(work@(rs.x[:n]-rs.x[n:2*n])).tolist())


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root,cfg['parent_member'])) as f: base={k:f[k] for k in f.files}
    model=CompoundedCarrier(base,base);L=float(base['L'])
    model.base.waist.inverse_k=ReciprocalDerivatives(model.base.waist)
    enda=cfg['end_archive'];chartart=cfg['chart_archive']
    for k in range(1,5):
        q=read(root,enda,f'accepted-single-model-three-screen-step-{k:02d}.npz')
        model.orbits.append((OrbitFields(q['centers'],q['radii'],q['components']),q['c']))
    d=float(q['d']);z=[read(root,enda,f'single-frozen-sphere-most-recent-closed-state-{j}.npz') for j in range(2)]
    shift=read(root,enda,'last-shifted-physical-guard-and-contact-stations.npz')
    other=dict(W6=shift['W6'],V=shift['W6'][:,0],L=L)
    z.append(other)
    feet=[]
    for file in (root/str(chartart)).rglob('eighteenth-limiting-world-and-material-feet-*.npz'):
        with np.load(file) as data:feet.append(data['W6'])
    if not feet:raise FileNotFoundError('all independent quadrature and material cutoff feet are required')
    wf=np.concatenate(feet)
    z.append(dict(W6=wf,V=wf[:,0],L=L))
    levels=[];cost=[float(z[j]['J']) for j in (0,1)]
    for j,nx in enumerate(cfg['angular_intervals']):
        atlas=Capture(model,cfg['speed_coefficients']);angles=angular_mesh(atlas.P,nx);radial=radial_mesh(j>0)
        data=read(root,chartart,f'eighteenth-arclength-complete-curved-sphere-fields-{j}.npz')
        if not np.array_equal(data['angles'],angles) or any(not np.array_equal(a,data[k]) for k,a in radial):
            raise ArithmeticError('the actual end-state material chart has changed')
        rows,n,waist,tail,summary=make_rows(atlas,angles,radial,3)
        g,p,theta=data['green'],data['test'],data['theta']
        quality=quadrature_breakdown(rows,atlas.rows,g,theta,data['stream'])
        (out/f'eighteenth-independent-primal-and-flux-cell-errors-{j}.json').write_text(json.dumps(quality,indent=2))
        print('EIGHTEENTH_Q2_LOCAL_DECOMPOSITION',j,json.dumps(quality),flush=True)
        lam,J=independent_adjoint(rows,n,waist,g,p)
        X,M,labels,hard,gauge=physical_stress(rows,atlas.rows,g,p,lam,theta)
        if abs(np.trace(M,axis1=1,axis2=2).sum()-2*J)>5e-8:raise ArithmeticError('dilation work')
        W=np.concatenate([reg[-2] for reg in atlas.rows]);frames=[];worst=0.
        for reg in atlas.rows:
            U=reg[-2][:,1:3];E=reg[-1]
            scale=np.linalg.norm(U,axis=2)
            Wn=U/scale[:,:,None]
            B=np.linalg.solve(Wn@Wn.transpose(0,2,1),Wn@E.transpose(0,2,1)).transpose(0,2,1)/scale[:,None,:]
            worst=max(worst,float(np.max(abs(B@U-E))))
            frames.append(B)
        if worst>1e-7:raise ArithmeticError(('fixed material tangent basis',worst))
        levels.append(dict(rows=rows,frames=frames,n=n,waist=waist,tail=tail,J=J,X=X,M=M,L=L))
        np.savez_compressed(out/f'restored-eighteenth-chart-physical-stress-{j}.npz',
                            X=X,M=M,labels=labels,green_adjoint=lam,J=J,hard=hard,raw=W)
        z.append(dict(W6=W,V=W[:,0],L=L));cost.append(J)
        print('ACTUAL_EIGHTEENTH_WORLD_STRESS',j,J,len(X),worst,flush=True)
    # Restore both old-coordinate Gauss-3 clouds through exactly the last four physical maps.
    for j in range(2):
        raw=read(root,cfg['old_stress_archive'],f'actual-curved-material-sphere-world-stress-{j}.npz',['physical_raw_six'])['physical_raw_six']
        for bank,c in model.orbits[-4:]:
            raw=transform(raw,bank,L,c)
        z.append(dict(W6=raw,V=raw[:,0],L=L))
    # All Gauss-4 guard points on the two actual radial charts. Only world jets are computed here.
    for adaptive in (False,True):
        boxes=[]
        class KeepWorld:
            def add(self,name,x,t,W,original):
                boxes.append(W)
        gcheck=ArcAtlas(model,cfg['speed_coefficients'],KeepWorld());gcheck.adapt=adaptive
        geometry_only(gcheck,angular_mesh(gcheck.P,cfg['angular_intervals'][1]),radial_mesh(True),4)
        raw=np.concatenate(boxes)
        z.append(dict(W6=raw,V=raw[:,0],L=L))
        print('RESTORED_COMPLETE_GAUSS4_PHYSICAL_GUARD',adaptive,len(raw),flush=True)
        del boxes,gcheck
    gs=[sample_metrics(v['W6']) for v in z]
    dlow,dup=window(gs)
    if dlow<dup:d=float(np.clip(d,dlow+.08*(dup-dlow),dup-.08*(dup-dlow)))
    else:d=.5*(dlow+dup)
    record=json.loads(member(root/str(chartart),'eighteenth-curved-geometry-and-diameter-window.json').read_text())
    point_checks=reciprocal_four_feet(model,record,dlow)
    (out/'eighteenth-position-only-reciprocal-chord-foot-windows.json').write_text(json.dumps(point_checks,indent=2))
    print('POSITION_ONLY_UPPER_RADII',[(r['kind'],r['approx_shape_radius'],[x['upper'] for x in r['four']]) for r in point_checks],flush=True)
    initial_budget=d
    np.savez_compressed(out/'eighteenth-joint-finite-geometric-window-before-any-world-movement.npz',
                        original_d=float(q['d']),sampled_low=dlow,sampled_high=dup,selected_d=d,
                        counts=np.array([len(v['W6']) for v in z]))
    mm=[margins(s,d) for s in gs]
    worst0=min(m.min() for m in mm)
    active=[];extra=[]
    for Q,g,m in zip(z,gs,mm):
        ids=[]
        for k in range(3):
            worst=np.argsort(m[:,k])[:min(1400,len(m))]
            picked=cluster(Q,worst,m[worst,k],32,.06);ids.extend(picked)
            if k==0:extra.extend((Q['V'][i],g[0][i]) for i in picked[:6])
        active.append(np.unique(ids))
    full=OrbitFields.cover(z[0],cfg['centers'])
    def load(bank):
        return np.array([bank.work(v,[v['world_load']/float(v['J'])])[0] for v in z[:2]]+
                        [gradient_columns(bank,l)/l['J'] for l in levels])
    raw=load(full);indices=np.union1d(choose(full,raw[:2],26),choose(full,raw[2:],30))
    bank=add_contact_columns(full.subset(indices),extra);ww=load(bank)
    np.savez_compressed(out/'eighteenth-four-physical-prices-and-common-world-basis.npz',
                        centers=bank.centers,radii=bank.radii,components=bank.components,normalized_work=ww,prices=cost,d=d,
                        sampled_d_window=[dlow,dup])
    print('TRUE_FOUR_OBJECTIVE_BASE',d,dlow,dup,worst0,cost,'columns',len(bank.radii),flush=True)
    hist=[]
    for attempt in range(cfg['exchanges']):
        blocks=[geometry(v,g[0],idx,bank,d) for v,g,idx in zip(z,gs,active)]
        A=np.vstack([a for a,b in blocks]);b=np.concatenate([b for a,b in blocks])
        c,dd,info=linproblem(A,np.where(b>=0,.96*b,b),ww,bank,d,worst0< -5e-9)
        hist.append(dict(exchange=attempt,pred=info))
        (out/'actual-four-curved-and-linear-price-step-history.json').write_text(json.dumps(hist,indent=2))
        if c is None:break
        ds=[transform(v['W6'],bank,L,c)-v['W6'] for v in z]
        new_ids=False
        for alpha in (1.,.61,.37,.23,.14,.085,.052,.032,.019,.012,.007,.004,.0024,.0014,.0008):
            trial=[v['W6']+alpha*dx for v,dx in zip(z,ds)]
            dg=d+alpha*dd;metrics=[sample_metrics(Q) for Q in trial];mg=[margins(r,dg) for r in metrics]
            worst=min(m.min() for m in mg);record=dict(alpha=alpha,d=dg,worst=float(worst))
            hist.append(record)
            if worst< -1e-10:
                for j,(v,m) in enumerate(zip(z,mg)):
                    for k in range(3):
                        ids=np.flatnonzero(m[:,k]<-1e-10)
                        if len(ids):
                            idx=cluster(v,ids,m[ids,k],25,.035);outidx=np.union1d(active[j],idx)
                            if len(outidx)>len(active[j]):new_ids=True
                            active[j]=outidx
                if new_ids and alpha>=.1:break
                continue
            curved=[reprice(l,w) for l,w in zip(levels,trial[4:])]
            record['new_curved']=curved
            if max(np.array(curved)/cost[2:])>=1-1e-9:continue
            pcs=[]
            for j in (0,1):
                nv=old.new_objectives(z[j],trial[j])
                J,_,_,_=closed_test(dict(z[j],**nv),cfg['rows'][j],8.,cfg['aliases'][j],True)
                pcs.append(float(J))
            record['new_all']=pcs+curved
            print('ACTUAL_FOUR_WORLD_TRIAL',json.dumps(record),flush=True)
            if max(np.array(pcs)/cost[:2])>=1-1e-9:continue
            nonzero=abs(c)>0
            np.savez_compressed(out/'accepted-joint-four-objective-nineteenth-world-map.npz',
                                centers=bank.centers[nonzero],radii=bank.radii[nonzero],components=bank.components[nonzero],
                                c=alpha*c[nonzero],d=dg,parent_d=d,oldJ=cost,newJ=pcs+curved)
            record['accepted']=True
            (out/'actual-four-curved-and-linear-price-step-history.json').write_text(json.dumps(hist,indent=2))
            print('ACCEPTED_JOINT_CURVED_AND_TRIANGULAR_PHYSICAL_STEP',dg,pcs+curved,flush=True)
            return
        (out/'actual-four-curved-and-linear-price-step-history.json').write_text(json.dumps(hist,indent=2))
        if not new_ids:break
    print('NO_ACCEPTED_FOUR_OBJECTIVE_STEP_IN_THIS_BASIS',len(hist),flush=True)


if __name__=='__main__':
    main()
