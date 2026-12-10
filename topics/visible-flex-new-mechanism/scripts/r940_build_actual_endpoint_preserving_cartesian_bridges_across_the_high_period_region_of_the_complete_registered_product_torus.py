"""Replace physical interior torus knots by measured Cartesian bridges, with both complete endpoint surfaces fixed."""
from pathlib import Path
from functools import lru_cache
import json
import numpy as np
import osqp
from scipy.sparse import csc_matrix,triu
from flint import arb,ctx
from affine_conformal_rows import Basis,points,SH,DEN,time_row,coordinates,mix
from fixed_spatial_torus_full_Gram_Gauss_Newton import Frozen,digest,context_at,quadrature_weights,stats
from selected_embedded_reference import material,load_world
from registered_torus_changed_physical_proof import accepted
from actual_integrable_successor_validator import load_actual
from large_periodic_world_loads import Projector,Values
from positive_complete_target_on_the_quarter_world import Field,DEN as TARGET_DEN
from one_fixed_affine_metric_joint_world_and_shears import distances
from spatial_quadratic_world import class_directions
from real_quadratic_world_trial import sample_H,period_record
from continued_registered_periodic_world import unique_rows
from next_anisotropic_torus import price
from spatially_weighted_true_section_reference import period_table
from constant_area_parallel_repair import report

def signed_time(t):
    return min(1.,t/.12,(1-t)/.12)

def aligned(P,Q):
    # A rigid fit of saved control nets only defines one new trial direction.
    # The accepted integer nets themselves are retained for independent replay.
    X=P.reshape(-1,3)[::17];Y=Q.reshape(-1,3)[::17];a=X.mean(0);b=Y.mean(0)
    U,_,V=np.linalg.svd((X-a).T@(Y-b));U[:,-1]*=np.sign(np.linalg.det(U@V))
    return (P-a)@(U@V)+b

class RawLoads:
    def __init__(self,basis,project):
        n,d=project.directions.shape[1:];self.B=[(B@project.directions.reshape(-1,n*d)).reshape(len(basis.x),n,d) for B in basis.b]
    def local(self,ids,loads):
        out=0
        for b,w in zip(self.B,loads):
            if w is not None:out=out+np.einsum('pnc,pc->pn',b[ids],w)
        return out
    def global_row(self,loads):
        out=0
        for b,w in zip(self.B,loads):
            if w is not None:out=out+np.einsum('pnc,pc->n',b,w)
        return out

class PhysicalDirections:
    weights=RawLoads
    def __init__(self,d):self.directions=d

class Bridges:
    def __init__(self,K,times):
        self.K=K;self.t=times;self.last=len(K)-1
        self.node=np.linspace(0.,1.,10)
        self.anchor=[np.array([0,self.last]),np.unique([0,140,self.last]),np.unique([0,24,292,self.last])]
        self.nf=7;self.n=self.nf*len(self.node)
    @lru_cache(maxsize=9)
    def base(self,j):
        t=self.t[j];Q=self.K[j]/DEN;out=[]
        for ai,inds in enumerate(self.anchor):
            k=max(0,min(len(inds)-2,np.searchsorted(self.t[inds],t,side='right')-1))
            lo,hi=inds[k:k+2];z=(t-self.t[lo])/(self.t[hi]-self.t[lo])
            A=self.K[lo]/DEN;B=self.K[hi]/DEN
            if ai<2:out.append((1-z)*A+z*B-Q)
            out.append((1-z)*aligned(A,Q)+z*aligned(B,Q)-Q)
        for width in (.14,.30):
            a=self.K[np.argmin(abs(self.t-max(0.,t-width)))]/DEN
            b=self.K[np.argmin(abs(self.t-min(1.,t+width)))]/DEN
            out.append(.5*(aligned(a,Q)+aligned(b,Q))-Q)
        if len(out)!=self.nf:raise ArithmeticError('bridge family count')
        return signed_time(t)*np.stack(out,axis=-2).reshape(-1,self.nf,3)
    def partition(self,t):
        i=int(np.clip(np.searchsorted(self.node,t,side='right')-1,0,len(self.node)-2))
        a=(t-self.node[i])/(self.node[i+1]-self.node[i])
        return ((i,1-a),(i+1,a))
    def station(self,t):
        # mix(ts,t,K) is smoothstep, while bridge weights at the original
        # integer knots use piecewise linear values. Both factors belong here.
        k=int(np.clip(np.searchsorted(self.t,t,side='right')-1,0,self.last-1))
        a=(t-self.t[k])/(self.t[k+1]-self.t[k]);a=a*a*(3-2*a);cols={}
        for j,wt in ((k,1-a),(k+1,a)):
            for i,y in self.partition(self.t[j]):
                if wt*y==0:continue
                m=wt*y*self.base(j)
                cols[i]=cols.get(i,0)+m
        ids=np.array([i*self.nf+d for i in sorted(cols) for d in range(self.nf)],int)
        return ids,PhysicalDirections(np.concatenate([cols[i] for i in sorted(cols)],axis=1))
    def candidate(self,c):
        T=c.reshape(-1,self.nf);K=self.K.copy()
        for j,t in enumerate(self.t):
            u=sum(y*T[i] for i,y in self.partition(t));V=np.einsum('pnc,n->pc',self.base(j),u)
            K[j]+=np.rint(V.reshape(*SH,3)*DEN).astype(np.int64)
        if not np.array_equal(K[[0,-1]],self.K[[0,-1]]):raise ArithmeticError('physical endpoints moved')
        return K

def gram(v,L):
    Z=v.Zm;T=v.s/coordinates(v.b,Z[:,0])[0];A=L@v.J;P=T[:,None,None]*(A@Z[:,1:3]);G=P@P.swapaxes(-1,-2)
    wx=2*(v.b2*Z[:,0]-v.b)/coordinates(v.b,Z[:,0])[0][:,None]
    dS=-v.da[None]-2*np.einsum('pnc,pc->pn',v.bm.B[0],wx)
    dT=np.stack(v.bm.B[1:3],axis=1)
    dP=T[:,None,None,None]*np.einsum('pia,panc->pinc',A,dT)
    cross=np.einsum('pinc,pjc->pijn',dP,P)
    dG=cross+cross.swapaxes(1,2)+G[:,:,:,None]*dS[:,None,None]
    idx=(np.array([0,0,1]),np.array([0,1,1]))
    pack=np.array([1.,np.sqrt(2.),1.])
    return (G-np.eye(2))[:,idx[0],idx[1]]*pack,dG[:,idx[0],idx[1]]*pack[None,:,None]

def qp(B,times,rows,ref,masses):
    n=B.n;m=len(ref);em=n;hm=n+1;sp=n+2;lo=n+3;hi=lo+m;nv=hi+m
    P=np.eye(nv)*1e-8;c=np.zeros(nv);c[[em,hm,sp]]=[.32,.70,.55];mat=[];rhs=[]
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
        stack(ids,dg,[],max(.99935,min(.99985,geom+1e-7))-g)
        stack(ids,dh,[(hm,-1)],ref-h);stack(ids,-dh,[(hm,-1)],h-ref)
        for j in range(m):
            stack(ids,dh[j:j+1],[(hi+j,-1)],-h[j])
            stack(ids,-dh[j:j+1],[(lo+j,1)],h[j])
    for j in range(m):stack([],np.zeros((1,0)),[(lo+j,-1),(hi+j,1),(sp,-1)],0.)
    for j in range(len(B.node)):
        ix=np.arange(B.nf)+B.nf*j;stack(ix,np.ones((1,len(ix))),[],.86)
        stack(ix,-np.eye(len(ix)),[],0.)
    for j,h in ((em,amax+1e-6),(hm,maxh+1e-6),(sp,spread+1e-6)):
        stack([],np.zeros((1,0)),[(j,1)],h);stack([],np.zeros((1,0)),[(j,-1)],0.)
    A=np.vstack(mat);b=np.concatenate(rhs);s=osqp.OSQP()
    s.setup(P=triu(csc_matrix(P),format='csc'),q=c,A=csc_matrix(A),l=np.full(len(b),-np.inf),u=b,verbose=False,max_iter=25000,eps_abs=1e-7,eps_rel=1e-7,polishing=True)
    z=s.solve();x=z.x
    if x is None or not np.all(np.isfinite(x)):return np.zeros(n),dict(status=z.info.status)
    viol=float((A@x-b).max());v=np.maximum(0,x[:n].reshape(-1,B.nf));v=v/np.maximum(1.,v.sum(axis=1)[:,None]/.86)
    return (v.ravel() if viol<1e-5 else np.zeros(n)),dict(status=z.info.status,violation=viol,rows=len(b),spectrum=x[em],harmonic=x[hm],spread=x[sp],baseline=[amax,maxh,spread,geom])

class StaticAddition:
    def __init__(self,base,path,astar):
        with np.load(path) as z:
            if str(z['fixed_base_sha'])!=base.sha:raise ValueError('incorrect retained comparison base')
            den=int(z['denominator']);self.c=z['control']/den;self.frames=z['frames']/den;self.ix=int(z['selected'])
            self.sha=hashlib_of(z['control'])
        self.base=base
        h=Field(base,points((113,127),.433),self.frames).state(self.c)[0]
        self.s=astar/np.sqrt(np.linalg.det(h)).mean()
    def at(self,q):return self.s*Field(self.base,q,self.frames).state(self.c)[0]
    def period(self,shape):return period_table(self.at(points(shape)),shape).H

def hashlib_of(x):
    from hashlib import sha256
    return sha256(x.astype('<i8').tobytes()).hexdigest()

def station_audit(K,ts,t,g,B,vs):
    ids,P=B.station(t);w=np.random.default_rng(620).normal(size=len(ids));w/=max(1.,max(abs(w)))
    d=np.einsum('pnc,n->pc',P.directions,w).reshape(*SH,3)
    base=mix(ts,t,K);v=Values(base,t,g,P)
    ee,de,ei=v.spectral();gg,dg,gi,feet=v.geometric();hh,dh=v.periods(vs);gr,dr=gram(v,g['Hinv'])
    co=[];step=2e-6
    for a in (-1,1):
        z=Values(base+a*step*DEN*d,t,g,P);r,_=gram(z,g['Hinv'])
        co.append((z.spectral(ei)[0],z.geometric(gi,feet)[0],z.periods(vs)[0],r))
    e=[float(np.max(np.abs((b-a)/(2*step)-u@w))) for a,b,u in zip(co[0],co[1],(de,dg,dh,dr))]
    if max(e)>1e-4:raise ArithmeticError(('raw world bridges full derivatives',t,e))
    return [float(t),e]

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
    add=StaticAddition(base,addpath,g['astar'])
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
    B=Bridges(K,ts);ht=target.period(g['hgrid']);vs=class_directions(hh,ht);vr=np.log(np.einsum('ij,jk,ik->i',vs,ht,vs))
    work=np.unique(np.r_[tscr,ts[::8],spots[np.argsort(-spots[:,3])[:9],0]])
    mass=g['held_quadrature_weights']/np.linalg.det(g['Hinv']);mass/=mass.sum()
    rows=[];audits=[]
    for i,t in enumerate(work):
        context=context_at(g,ts,t,layers);ids,project=B.station(t);v=Values(mix(ts,t,K),t,context,project)
        ee,de,_=v.spectral();gg,dg,_,_=v.geometric();h,dh=v.periods(vs);r,dr=gram(v,g['Hinv'])
        rows.append((ids,ee,de,gg,dg,h,dh,r,dr))
        if i in (len(work)//3,2*len(work)//3):audits.append(station_audit(K,ts,t,context,B,vs))
    dx,program=qp(B,work,rows,vr,mass);del rows
    print('real complete physical bridge derivative and program',audits,program,choices,flush=True)
    heldq=unique_rows(np.vstack((qq,points((51,59),.713),g['q'][::3])))
    g['held_quadrature_weights']=quadrature_weights(heldq,points((51,59),.713));L=np.linalg.inv(np.linalg.cholesky(target.at(heldq)))
    heldtime=np.unique(np.r_[ts,okt,(np.arange(81)+.614)/81]);hshape=(43,47);BH=Basis(points(hshape),*SH,1);H=target.period(hshape)
    gt=np.unique(np.r_[work,ts[::4],spots[:,0],(np.arange(49)+.466)/49])
    bg=Basis(unique_rows(np.vstack((g['BG'].x,points((61,67),.642)))),*SH,2)
    wide=dict(g,BG=bg,Hinv=L,q=heldq,material_map=lambda q,t:material(q,t,context_at(g,ts,t,layers)))
    def hscore(X):
        z=sample_H(X,ts,gt,BH,hshape);dif=distances(z,H)
        return [float(dif.max()),*period_record(z,gt,ts),float(np.sqrt(np.mean(dif*dif)))]
    before=stats(K,ts,g,layers,heldtime,heldq,A,L)[0];hb=hscore(K);gb=price(K,ts,gt,wide,())[0]
    rows=[];take=None;raw=dict(full_path_controls=dx.reshape(len(B.node),B.nf),time_nodes=B.node,
        physical_parent=digest(K),target=target.sha,geometry_time=gt,baseline_geometry=gb,work_times=work)
    for gain in (1.,.5,.25,.125,.0625,.03125):
        if abs(dx).max()<1e-8:break
        Y=B.candidate(gain*dx);sc=stats(Y,ts,g,layers,tscr,heldq,A,L)[0];h=hscore(Y);qd=dict(gain=gain,quick=sc,period=h);rows.append(qd)
        if sc['peak']>before['peak']+2e-6 or h[0]>hb[0]+1e-6 or h[1]>hb[1]+1e-6 or h[-1]>=hb[-1]:continue
        sv=stats(Y,ts,g,layers,heldtime,heldq,A,L)[0];qd['held']=sv
        if sv['peak']>=before['peak']-2e-7 or sv['rms']>=before['rms']-1e-7:continue
        geo=price(Y,ts,gt,wide,())[0];maximum=float(geo[:,2:4].max());qd['geometry']=maximum
        if maximum<1:
            take=len(rows)-1;raw.update(selected_full_integer_world=Y,selected_world_sha=digest(Y),geometry=geo);break
    np.savez_compressed(out/'the_complete_endpoint_preserving_torus_bridges_and_the_accepted_integer_world_if_any.npz',**raw)
    rec=dict(physical_parent=digest(K),gauss_newton_parent_selection=gn['chosen'],target_choices=choices,frozen_target=target.sha,
       actual_initial_diameter=proof['initial_physical_diameter'],signed=proof['signed'],image=proof['image_motion'],
       derivative_tests=audits,program=program,base=before,baseline_H=hb,baseline_geometry=float(gb[:,2:4].max()),trials=rows,
       selected=take,selected_sha=raw.get('selected_world_sha'),held_sites=len(heldq),held_times=len(heldtime))
    report(out,'prices_of_the_genuinely_changed_interior_cartesian_bridges_with_the_same_complete_material_endpoints.json',rec)
    print('full physical bridges with identical initial and terminal immersions',before,hb,rows,take,flush=True)

if __name__=='__main__':main()
