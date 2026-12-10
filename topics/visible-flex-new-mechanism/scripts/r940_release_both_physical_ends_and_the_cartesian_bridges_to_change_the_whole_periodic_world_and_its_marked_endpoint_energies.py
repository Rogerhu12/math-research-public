"""Change the physical bridges and release both endpoints against the marked harmonic obstruction."""
from pathlib import Path
from functools import lru_cache
import json
import numpy as np
import osqp
from scipy.sparse import csc_matrix,triu,vstack,hstack,eye
from scipy.optimize import linprog
from positive_complete_target_on_the_quarter_world import Field
from flint import arb,ctx
from affine_conformal_rows import Basis,points,SH,DEN,time_row,coordinates,mix
from fixed_spatial_torus_full_Gram_Gauss_Newton import Frozen,digest,context_at,quadrature_weights,stats
from selected_embedded_reference import material,load_world
from registered_torus_changed_physical_proof import accepted
from actual_integrable_successor_validator import load_actual
from large_periodic_world_loads import Projector,Values
from off_knot_physical_rows import preserved
from scipy.linalg import eigh
from actual_preserved_endpoint_cartesian_bridges import Bridges as InteriorBridges, aligned, RawLoads, gram, StaticAddition, station_audit
from one_fixed_affine_metric_joint_world_and_shears import distances
from spatial_quadratic_world import class_directions
from real_quadratic_world_trial import sample_H,period_record
from continued_registered_periodic_world import unique_rows
from next_anisotropic_torus import price
from constant_area_parallel_repair import report

class Bridges(InteriorBridges):
    def __init__(self,K,times,parent):
        super().__init__(K,times)
        self.previous=parent;self.inner=InteriorBridges(K,times)
        self.interior=self.inner.nf;self.nf=self.interior+7;self.n=self.nf*len(self.node)
    @lru_cache(maxsize=9)
    def base(self,j):
        t=self.t[j];Q=self.K[j]/DEN;out=[]
        amp=max(0.,1-min(t,1-t)/.24)**2
        X=Q-Q.mean(axis=(0,1));axes=np.eye(3)
        factors=[np.diag([1.,-1.,0.]),np.diag([0.,1.,-1.])]
        factors.extend(np.outer(axes[i],axes[j])+np.outer(axes[j],axes[i]) for i,j in ((0,1),(0,2),(1,2)))
        out.extend(.12*amp*(X@a) for a in factors)
        out.append(2*amp*(Q-self.previous[j]/DEN))
        opposite=self.K[self.last if t<.5 else 0]/DEN
        out.append(.18*amp*(aligned(opposite,Q)-Q))
        edge=np.stack(out,axis=-2).reshape(-1,7,3)
        return np.concatenate((self.inner.base(j),edge),axis=1)
    def candidate(self,c):
        T=c.reshape(-1,self.nf);K=self.K.copy()
        for j,t in enumerate(self.t):
            u=sum(y*T[i] for i,y in self.partition(t));V=np.einsum('pnc,n->pc',self.base(j),u)
            K[j]+=np.rint(V.reshape(*SH,3)*DEN).astype(np.int64)
        return K

def qp(B,times,rows,ref,masses,diameter,motion):
    n=B.n;m=len(ref);em=n;hm=n+1;sp=n+2;endH=n+3;D0=n+4;lo=n+5;hi=lo+m;nv=hi+m
    P=np.eye(nv)*1e-8;c=np.zeros(nv);c[[em,hm,sp,endH]]=[.32,.48,.48,.85];mat=[];rhs=[]
    amax=max(e.max() for _,e,_,_,_,_,_,_,_ in rows);hmat=np.stack([x[5] for x in rows])
    maxh=abs(hmat-ref).max();spread=np.ptp(hmat,axis=0).max();geom=max(x[3].max() for x in rows)
    wt=np.diff(np.r_[0.,.5*(times[1:]+times[:-1]),1.])
    def stack(ids,J,tail,b):
        A=np.zeros((len(J),nv));A[:,ids]=J
        for j,v in tail:A[:,j]=v
        mat.append(A);rhs.append(np.broadcast_to(b,len(J)))
    for w,(ids,e,de,g,dg,h,dh,r,dr) in zip(wt,rows):
        W=np.repeat(masses*w,3);u=dr.reshape(-1,len(ids));v=r.ravel()
        P[np.ix_(ids,ids)]+=2*(u.T*W)@u;c[ids]+=2*u.T@(W*v)
        stack(ids,de,[(em,-1)],-e)
        stack(ids,dg,[(D0,g)],max(.99935,min(.99985,geom+1e-7))-g)
        stack(ids,dh,[(hm,-1)],ref-h);stack(ids,-dh,[(hm,-1)],h-ref)
        for j in range(m):
            stack(ids,dh[j:j+1],[(hi+j,-1)],-h[j])
            stack(ids,-dh[j:j+1],[(lo+j,1)],h[j])
    for j in range(m):stack([],np.zeros((1,0)),[(lo+j,-1),(hi+j,1),(sp,-1)],0.)
    a,c0=rows[0],rows[-1];delta=c0[5]-a[5]
    di=np.r_[a[0],c0[0]];dj=np.column_stack((-a[6],c0[6]))
    if len(set(di))!=len(di):raise ArithmeticError('overlapping endpoint parameter blocks')
    stack(di,dj,[(endH,-1)],-delta);stack(di,-dj,[(endH,-1)],delta)
    dd,dr,idx=diameter;db=dd.max()
    stack(idx,dr/db,[(D0,-1)],1-dd/db)
    for v,d in motion:stack(np.arange(n),-d[None],[(D0,.301)],v-.301)
    for j in range(len(B.node)):
        ix=np.arange(B.interior)+B.nf*j;stack(ix,np.ones((1,len(ix))),[],.86);stack(ix,-np.eye(len(ix)),[],0.)
        jx=np.arange(B.interior,B.nf)+B.nf*j
        stack(jx,np.eye(len(jx)),[],.70);stack(jx,-np.eye(len(jx)),[],.70)
    stack([],np.zeros((1,0)),[(D0,1)],.035);stack([],np.zeros((1,0)),[(D0,-1)],.035)
    for j,h in ((em,amax+1e-6),(hm,maxh+1e-6),(sp,spread+1e-6),(endH,abs(delta).max()+1e-6)):
        stack([],np.zeros((1,0)),[(j,1)],h);stack([],np.zeros((1,0)),[(j,-1)],0.)
    A=np.vstack(mat);b=np.concatenate(rhs);s=osqp.OSQP()
    s.setup(P=triu(csc_matrix(P),format='csc'),q=c,A=csc_matrix(A),l=np.full(len(b),-np.inf),u=b,verbose=False,max_iter=25000,eps_abs=1e-7,eps_rel=1e-7,polishing=True)
    z=s.solve();x=z.x
    if x is None or not np.all(np.isfinite(x)) or np.max(np.abs(x))>1e4:
        x=np.zeros(nv);x[[em,hm,sp,endH]]=[amax,maxh,spread,abs(delta).max()]
        x[lo:hi]=hmat.min(0);x[hi:]=hmat.max(0)
    origin=x.copy();raw_violation=float((A@x-b).max());repair=None
    if raw_violation>2e-8:
        # Nearest feasible point in a scaled Linfinity box.
        scale=np.ones(nv);scale[em:lo]=[.1,.1,.1,.1,.02]
        pad=csc_matrix(-scale[:,None]);I=eye(nv,format='csc')
        C=vstack((hstack((csc_matrix(A),csc_matrix((len(b),1)))),hstack((I,pad)),hstack((-I,pad))),format='csc')
        lp=linprog(np.r_[np.zeros(nv),1.],A_ub=C,b_ub=np.r_[b,x,-x],
                   bounds=[(None,None)]*nv+[(0,None)],method='highs',
                   options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
        repair={'success':bool(lp.success),'status':str(lp.message)}
        if lp.success:
            x=lp.x[:-1];repair['relative_distance']=float(lp.x[-1])
    viol=float((A@x-b).max());v=x[:n].reshape(-1,B.nf).copy()
    vi=np.maximum(0.,v[:,:B.interior]);v[:,:B.interior]=vi/np.maximum(1.,vi.sum(axis=1)[:,None]/.86)
    v[:,B.interior:]=np.clip(v[:,B.interior:],-.70,.70);x=x.copy();x[:n]=v.ravel()
    projected=float((A@x-b).max());ok=projected<2e-7
    return (v.ravel() if ok else np.zeros(n)),dict(status=z.info.status,initial_violation=raw_violation,repair=repair,violation=viol,projected_violation=projected,full_unprojected_model=origin.tolist(),checked_model=x.tolist(),rows=len(b),spectrum=x[em],harmonic=x[hm],spread=x[sp],endpoint_period=x[endH],relative_diameter=x[D0],baseline=[amax,maxh,spread,geom,abs(delta).max()])

class JointTarget(StaticAddition):
    def __init__(self,base,path,astar,selector):
        with np.load(path) as z:
            if str(z['fixed_base_sha'])!=base.sha:raise ArithmeticError('fixed comparison tensor')
            den=int(z['denominator']);self.ix=int(selector);ticks=z['all_controls'][self.ix]
            q=ticks[:-1].reshape(-1,3)
            if np.min(q[:,[0,2]]-abs(q[:,1,None]))<0 or not 0<=4*int(ticks[-1])<=den:raise ArithmeticError('static positive cone')
            self.frames=z['frames']/den;self.c=ticks/den
        self.base=base;self.sha=digest(ticks)
        h=Field(base,points((113,127),.433),self.frames).state(self.c)[0]
        self.s=astar/np.sqrt(np.linalg.det(h)).mean()

def terminal_data(B,K,ts,t,ctx,p,v,ids,proof):
    src=points((25,29))
    all_ids=sorted(set(j for item in proof['signed'] for j in item['labels']))
    addr={j:i for i,j in enumerate(all_ids)};q=src[all_ids]
    y,_=material(q,t,ctx);b=Basis(y,*SH,0)
    X=b.jets(mix(ts,t,K)/DEN)[:,0];V=RawLoads(b,p).B[0]
    w=(1-2*X@v.b+v.b2*np.sum(X*X,axis=1))
    T=v.s/w;Y=T[:,None]*(X-np.sum(X*X,axis=1)[:,None]*v.b)
    dot=np.einsum('pc,pnc->pn',X,V)
    dw=2*np.einsum('pc,pnc->pn',v.b2*X-v.b,V)/w[:,None]
    dY=T[:,None,None]*(V-2*dot[:,:,None]*v.b)-Y[:,None,:]*(dw+.5*v.da[None])[:,:,None]
    return Y,dY,ids,addr

def signed_rows(B,initial,terminal,proof,D):
    X,dX,ix,addr=initial;Y,dY,iy,loc=terminal;result=[]
    for sign,s in zip((1,-1),proof['signed']):
        j=[addr[a] for a in s['labels']];k=[loc[a] for a in s['labels']];w=np.array(s['weights']);w=w/w.sum()
        A=X[j]-w@X[j];C=Y[k]-w@Y[k];U,_,V=np.linalg.svd((w[:,None]*A).T@C)
        U[:,-1]*=sign*np.sign(np.linalg.det(U@V));R=U@V
        E=A@R-C;val=np.sqrt(w@np.sum(E**2,axis=1));d=np.zeros(B.n)
        d[ix]=np.einsum('p,pi,pni->n',w,E,dX[j]@R)/(val*D)
        d[iy]-=np.einsum('p,pi,pni->n',w,E,dY[k])/(val*D)
        result.append((val/D,d))
    return result

def endpoint_audit(B,K,ts,g,layers,proof,D,motion):
    rng=np.random.default_rng(14312)
    w=rng.normal(size=B.n);w/=max(1.,np.max(np.abs(w)))
    eps=2e-6;sides=[]
    for t in (0.,1.):
        ids,p=B.station(t);c=context_at(g,ts,t,layers);Q=mix(ts,t,K)
        delta=np.einsum('pnc,n->pc',p.directions,w[ids]).reshape(*SH,3)
        m=[]
        src=points((25,29));all_ids=sorted(set(j for a in proof['signed'] for j in a['labels']))
        y,_=material(src[all_ids],t,c);bm=Basis(y,*SH,0)
        for sign in (-1,1):
            raw=(Q+sign*eps*DEN*delta)/DEN
            j,a=time_row(c['maps']['knots'],t);bt=a@(c['maps']['centers'][j:j+2]/int(c['maps']['denominator']))
            Z=c['BA'].jets(raw);T=Z[:,1:3];v,_=coordinates(bt,Z[:,0])
            scale=np.sqrt(c['astar']/np.mean(np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)/v**2))
            X=bm.jets(raw)[:,0];v,_=coordinates(bt,X)
            m.append(scale*(X-(X*X).sum(1)[:,None]*bt)/v[:,None])
        sides.append((m,dict(zip(all_ids,range(len(all_ids))))))
    out=[]
    for k,(sg,p) in enumerate(zip((1,-1),proof['signed'])):
        labels=p['labels'];wgt=np.array(p['weights'],float);wgt/=wgt.sum();pair=[]
        for j in (0,1):
            P,Q=[a[j][[idx[i] for i in labels]] for a,idx in sides]
            P=P-wgt@P;Q=Q-wgt@Q
            U,_,V=np.linalg.svd(P.T@(wgt[:,None]*Q))
            U[:,-1]*=sg*np.sign(np.linalg.det(U@V))
            pair.append(np.sqrt(wgt@np.sum((P@(U@V)-Q)**2,axis=1))/D)
        err=abs((pair[1]-pair[0])/(2*eps)-motion[k][1]@w)
        if err>2e-5:raise ArithmeticError(('endpoint motion derivative',sg,err))
        out.append(dict(sign=sg,normalized=motion[k][0],rigorous_lower=p['lower'],derivative_error=err))
    return out

def main():
    ctx.prec=180;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    seed,ts,g,okt=load_world();old,_,_,_,_=accepted();(half,_,_,_),_,_=load_actual()
    prior=np.load(p/'integrable_physical_controls_against_the_fixed_affine_embedded_metric_and_its_true_marked_periods.npz')['material_ticks']
    P=Projector();f=np.load(p/'new_physical_and_material_controls_of_the_integrable_torus_against_the_immutable_product_target.npz')
    info=json.loads((p/'the_joint_integrable_world_and_material_step_using_the_frozen_fourth_product_section_target.json').read_text())
    if info['selected']!=2:raise ArithmeticError('not the accepted product quarter')
    K=P.world(half,f['selected_ticks']);layers=[prior,f['material_ticks']];proof=info['actual_new_endpoint']
    gn=json.loads((p/'the_physical_full_three_gram_gauss_newton_correction_relative_to_one_fixed_positive_spatial_section_metric.json').read_text())
    G=np.load(p/'true_full_three_component_gauss_newton_torus_world_and_registered_shear_directions.npz')
    if gn['previous_world_sha']!=digest(K) or gn['previous_selection']!=2:raise ArithmeticError('full Gram predecessor')
    if gn['chosen'] is not None:
        K=P.world(K,G['selected_ticks']);layers.append(G['material_ticks']);proof=gn['endpoint']
        if str(G['world_sha'])!=digest(K):raise ArithmeticError('selected full Gram world hashes')
    g['D']=float(arb(proof['initial_physical_diameter']).upper())
    base=Frozen(p,seed,old,half,ts,g,prior)
    addpath=p/'full_positive_additive_static_tensor_on_the_accepted_registered_quarter_step.npz'
    with np.load(addpath) as sf:
        htab=sf['held'];initial_world=G['previous_sha'].item()
        if str(sf['world_sha'])!=str(initial_world):raise ArithmeticError('static target physical origin')
        candidates=[i for i,z in enumerate(htab) if z[0]<=htab[0,0]+.002 and z[1]<htab[0,1] and z[2]<.77 and z[3]>4*np.pi+.25]
        selector=min(candidates,key=lambda i:htab[i,1]) if candidates else 0
    add=JointTarget(base,addpath,g['astar'],selector)
    A=Basis(points((99,107),.353),*SH,1);g['BA']=A
    qq=unique_rows(np.vstack((points((29,35),.361),G['work_material'],g['q'][::3])))
    g['held_quadrature_weights']=quadrature_weights(qq,points((29,35),.361))
    tscr=np.unique(np.r_[ts[::11],ts[[0,1,2,3,24,140,144,164,192,193,194,227,292,-1]],(np.arange(33)+.379)/33])
    hh=sample_H(K,ts,tscr,g['BH'],g['hgrid']);choices=[];target=base
    for name,ref in [('from the 21 time sections',base)]+([('full positive additive field',add)] if add.ix else []):
        L=np.linalg.inv(np.linalg.cholesky(ref.at(qq)));s,_,_=stats(K,ts,g,layers,tscr,qq,A,L)
        h=float(distances(hh,ref.period(g['hgrid'])).max());choices.append((name,s['peak'],s['rms'],h))
    if len(choices)>1 and choices[1][1]+.45*choices[1][3]<choices[0][1]+.45*choices[0][3]:target=add
    g['Hinv']=np.linalg.inv(np.linalg.cholesky(target.at(qq)));g['q']=qq
    spots=f['actual_hotspots'];g['BG']=Basis(unique_rows(np.vstack((g['BG'].x,points((43,49),.682),spots[:,1:3]))),*SH,2)
    B=Bridges(K,ts,half);ht=target.period(g['hgrid']);vs=class_directions(hh,ht)
    _,extra=eigh(hh[-1],hh[0]);vs=np.vstack((vs,extra.T));vs/=np.linalg.norm(vs,axis=1)[:,None]
    vr=np.log(np.einsum('ij,jk,ik->i',vs,ht,vs))
    work=np.unique(np.r_[tscr,ts[::8],spots[np.argsort(-spots[:,3])[:9],0]])
    mass=g['held_quadrature_weights']/np.linalg.det(g['Hinv']);mass/=mass.sum()
    rows=[];audits=[];endpoints=[]
    for i,t in enumerate(work):
        context=context_at(g,ts,t,layers);ids,project=B.station(t);v=Values(mix(ts,t,K),t,context,project)
        ee,de,_=v.spectral();gg,dg,_,_=v.geometric();h,dh=v.periods(vs);r,dr=gram(v,g['Hinv'])
        rows.append((ids,ee,de,gg,dg,h,dh,r,dr))
        if i in (0,len(work)-1):endpoints.append(terminal_data(B,K,ts,t,context,project,v,ids,proof))
        if i==0:
            dd,ddr,_=v.diam();diam=(dd,ddr,ids)
        if i in (len(work)//3,2*len(work)//3):audits.append(station_audit(K,ts,t,context,B,vs))
    motion=signed_rows(B,*endpoints,proof,g['D']);anchor_test=endpoint_audit(B,K,ts,g,layers,proof,g['D'],motion)
    dx,program=qp(B,work,rows,vr,mass,diam,motion);del rows
    print('real complete physical bridge derivative and program',audits,{k:v for k,v in program.items() if 'model' not in k},choices,flush=True)
    heldq=unique_rows(np.vstack((qq,points((51,59),.713),g['q'][::3])))
    g['held_quadrature_weights']=quadrature_weights(heldq,points((51,59),.713));L=np.linalg.inv(np.linalg.cholesky(target.at(heldq)))
    heldtime=np.unique(np.r_[ts,okt,(np.arange(81)+.614)/81]);hshape=(43,47);BH=Basis(points(hshape),*SH,1);H=target.period(hshape)
    gt=np.unique(np.r_[work,ts[::4],spots[:,0],(np.arange(49)+.466)/49])
    bg=Basis(unique_rows(np.vstack((g['BG'].x,points((61,67),.642)))),*SH,2)
    wide=dict(g,BG=bg,Hinv=L,q=heldq,material_map=lambda q,t:material(q,t,context_at(g,ts,t,layers)))
    def hscore(X):
        z=sample_H(X,ts,gt,BH,hshape);dif=distances(z,H)
        return [float(dif.max()),*period_record(z,gt,ts),float(np.sqrt(np.mean(dif*dif))),float(distances(z[-1:],z[0])[0])]
    before=stats(K,ts,g,layers,heldtime,heldq,A,L)[0];hb=hscore(K);gb=price(K,ts,gt,wide,())[0]
    Lbase=np.linalg.inv(np.linalg.cholesky(base.at(heldq))) if target is not base else L
    original_check=stats(K,ts,g,layers,heldtime,heldq,A,Lbase)[0] if target is not base else before
    marks=np.load(p/'feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')['weights']
    rows=[];take=None;ep=None;raw=dict(full_path_controls=dx.reshape(len(B.node),B.nf),time_nodes=B.node,
        raw_program=np.asarray(program.pop('full_unprojected_model',[])),checked_program=np.asarray(program.pop('checked_model',[])),
        physical_parent=digest(K),target=target.sha,geometry_time=gt,baseline_geometry=gb,work_times=work)
    for gain in (1.,.5,.25,.125,.0625,.03125):
        if abs(dx).max()<1e-8:break
        Y=B.candidate(gain*dx);sc=stats(Y,ts,g,layers,tscr,heldq,A,L)[0];h=hscore(Y);qd=dict(gain=gain,quick=sc,period=h);rows.append(qd)
        if sc['peak']>before['peak']+2e-6 or h[0]>hb[0]+1e-6 or h[1]>hb[1]+1e-6 or h[-2]>=hb[-2] or (hb[-1]>1e-6 and h[-1]>=hb[-1]-1e-7):continue
        sv=stats(Y,ts,g,layers,heldtime,heldq,A,L)[0];qd['held']=sv
        if sv['peak']>=before['peak']-2e-7 or sv['rms']>=before['rms']-1e-7:continue
        other=stats(Y,ts,g,layers,heldtime,heldq,A,Lbase)[0] if target is not base else sv
        qd['original_fixed_tensor']=other
        if other['peak']>original_check['peak']+1e-7:continue
        ep1=preserved(Y,g['source'],g['f'],g['c'],g['ix'],g['chart'],g['maps']['centers'][[0,-1]],marks,proof)
        dd=float(arb(ep1['initial_physical_diameter']).upper());sm=[float(arb(z['lower']).lower()) for z in ep1['signed']]
        geo=price(Y,ts,gt,wide,())[0];maximum=float(geo[:,2:4].max()*dd/g['D'])
        qd.update(geometry=maximum,diameter=dd,signed=sm,image=ep1['image_motion'])
        if maximum<1 and min(sm)>.3 and arb(ep1['image_motion'])>0:
            ep=ep1;take=len(rows)-1;raw.update(selected_full_integer_world=Y,selected_world_sha=digest(Y),geometry=geo);break
    np.savez_compressed(out/'the_changed_torus_bridges_and_both_released_endpoints_with_the_complete_accepted_integer_world_if_any.npz',**raw)
    rec=dict(physical_parent=digest(K),gauss_newton_parent_selection=gn['chosen'],candidate_joint_target_index=selector,original_fixed_tensor=original_check,target_choices=choices,frozen_target=target.sha,
       actual_initial_diameter=proof['initial_physical_diameter'],signed=proof['signed'],image=proof['image_motion'],
       derivative_tests=audits,endpoint_derivative_tests=anchor_test,program=program,base=before,baseline_H=hb,baseline_geometry=float(gb[:,2:4].max()),trials=rows,
       selected=take,accepted_endpoint=ep,selected_sha=raw.get('selected_world_sha'),held_sites=len(heldq),held_times=len(heldtime))
    report(out,'prices_of_the_genuinely_changed_cartesian_bridges_with_two_released_physical_endpoints.json',rec)
    print('physical bridges with separately moved and repriced initial and terminal immersions',before,hb,rows,take,flush=True)

if __name__=='__main__':main()
