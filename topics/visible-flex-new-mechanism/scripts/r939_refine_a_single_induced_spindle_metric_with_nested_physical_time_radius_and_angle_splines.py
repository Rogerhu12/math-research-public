"""Nested corrections of one frozen, physical, middle-frame metric on the material sphere."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline

import r939_assemble_the_joint_finite_metric_bands_for_a_true_middle_deformation_and_two_actual_endpoint_spindle_fields as lib
import r939_exchange_the_closed_ring_and_center_displacements_on_fourteen_spindle_layouts_and_a_new_independent_world as closed

ORD=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
tr=lib.tr


class Level:
    def __init__(self,cfg,grid):
        self.nt,self.nr,self.na=grid
        self.knots=lib.knots(dict(deform_end=cfg['deform_end'],deform_cells=self.nr))
        edge=np.linspace(0.,1.,self.nt+1)
        self.tk=np.r_[[0.]*3,edge,[1.]*3]
        self.clock=BSpline(self.tk,np.eye(len(self.tk)-4),3)
        self.middle=self.clock(.5)
        self.spatial=(len(self.knots)-11)*self.na
        self.num=len(self.middle)*self.spatial*3

    def time(self,t):
        return self.clock(t)-self.middle

    def basis(self,s,u):
        return lib.material_basis(s,u,self.knots,self.na,ORD)


class Site:
    def __init__(self,t,s,u,Y,H,poles,normals,cfg):
        self.t,self.s,self.u,self.Y,self.H=t,s,u,Y,H
        self.poles,self.normals=poles,normals
        self.C=tr(np.linalg.inv(np.linalg.cholesky(H)))
        shifted=Y.copy()
        shifted[0]-=np.array([2433437,-159725,-75724])/1048576.
        b=lib.patch.taper(lib.patch.square(shifted),cfg['initial_mask_flat']**2,cfg['refine_mask_stop']**2)
        # All levels use the same source in this mask, including when earlier levels move it.
        w=1-lib.patch.smooth(min(2*t,1.))
        self.gate=w*b
        self.gate[0]+=1-w

    def setup(self,level,B):
        self.level=level;self.clock=level.time(self.t);self.B=B
        self.dim=level.num

    def jets(self,x):
        if self.t==.5 or not np.any(x):return self.Y
        c=x.reshape(len(self.clock),3,self.level.spatial)
        c=np.tensordot(self.clock,c,axes=(0,0)).T
        raw=np.stack([b@c for b in self.B])
        g=self.gate[...,None]
        correction=np.stack((raw[0]*g[0],raw[1]*g[0]+raw[0]*g[1],raw[2]*g[0]+raw[0]*g[2],
            raw[3]*g[0]+2*raw[1]*g[1]+raw[0]*g[3],
            raw[4]*g[0]+raw[1]*g[2]+raw[2]*g[1]+raw[0]*g[4],
            raw[5]*g[0]+2*raw[2]*g[2]+raw[0]*g[5]))
        return self.Y+correction

    def row(self,ids,terms):
        B=lib.mixed_basis([b[ids] for b in self.B],self.gate[:,ids])
        short=sparse.csr_matrix((len(ids),3*self.level.spatial))
        for which,v in terms:short+=lib.columns(which(B),v)
        return sparse.kron(self.clock[None,:],short,format='csr')

    def modes(self,Y):
        P=lib.cap.tangent(Y)
        W=P@self.C
        eig,V=np.linalg.eigh(tr(W)@W)
        return P,eig-1,self.C@V

    def assemble(self,e_target,cfg):
        if self.t==.5:return []
        Y=self.Y;P,e,v=self.modes(Y)
        rows=[]
        for j,sign in ((0,-1),(1,1)):
            value=sign*e[:,j]
            rank=np.argsort(value)
            ids=np.unique(np.r_[rank[-cfg['refine_cut_metric']:],rank[-4*cfg['refine_cut_metric']::4]])
            vv=v[ids,:,j];Pvv=(P[ids]@vv[:,:,None])[:,:,0]
            A=self.row(ids,[(lambda b:lib.derivative(b,vv),2*sign*Pvv)])
            rows.append((A,e_target-value[ids],0))
        k,V,_,I,N=lib.md.core.prev.shape.principal(Y)
        for j,sign in ((0,-1),(1,1)):
            value=sign*k[:,j]
            ids=np.argsort(value)[-cfg['refine_cut_bend']:]
            ids=ids[value[ids]>cfg['refine_bend_start']]
            if not len(ids):continue
            a,b=V[ids,:,j].T;vv=np.column_stack((a,b))
            Pv=(P[ids]@vv[:,:,None])[:,:,0]
            acc=a[:,None]**2*Y[3,ids]+2*(a*b)[:,None]*Y[4,ids]+b[:,None]**2*Y[5,ids]
            T=np.linalg.solve(I[ids],tr(P[ids])@acc[:,:,None])[:,:,0]
            def second(m):
                return lib.scale(m[3],a*a)+lib.scale(m[4],2*a*b)+lib.scale(m[5],b*b)-lib.derivative(m,T)
            A=self.row(ids,[(second,sign*N[ids]),(lambda m:lib.derivative(m,vv),-2*value[ids,None]*Pv)])
            rows.append((A,cfg['refine_bend_gate']-value[ids],1))
        return rows

    def score(self,x,balls=False):
        Y=self.jets(x);_,e,_=self.modes(Y);k=lib.md.core.prev.shape.principal(Y)[0]
        i,j=np.unravel_index(np.argmax(abs(e)),e.shape)
        a,b=np.unravel_index(np.argmax(abs(k)),k.shape)
        gap=None
        if balls and self.poles is not None:
            gap=float(lib.md.core.prev.prev.pair_gap(Y,self.poles,self.normals,.716))
        return dict(e=float(abs(e[i,j])),k=float(abs(k[a,b])),point=[self.t,self.s[i],self.u[i]],
                    kpoint=[self.t,self.s[a],self.u[a]],ball=gap)


def cells(groups,grid,end):
    nt,nr,na=grid
    counts=np.zeros((nt,nr,na),dtype=np.int64)
    for group in groups:
        for f in group:
            ok=abs(f.s)<end
            ir=np.clip(np.floor((f.s[ok]+end)*nr/(2*end)).astype(int),0,nr-1)
            ia=np.floor((f.u[ok]%(2*np.pi))*na/(2*np.pi)).astype(int)%na
            it=min(nt-1,int(np.floor(f.t*nt)))
            np.add.at(counts[it],(ir,ia),1)
    return dict(grid=grid,empty=int(np.count_nonzero(counts==0)),min=int(counts.min()),
                max=int(counts.max()),total=int(counts.sum()),cells=int(counts.size))


def scores(groups,x,balls):
    rows=[]
    for group in groups:
        v=[f.score(x,balls) for f in group]
        g=[a['ball'] for a in v if a['ball'] is not None]
        rows.append(dict(e=max(v,key=lambda a:a['e'])['e'],k=max(v,key=lambda a:a['k'])['k'],
              point=max(v,key=lambda a:a['e'])['point'],kpoint=max(v,key=lambda a:a['k'])['kpoint'],
              ball=max(g) if g else None))
    return rows


def setup(groups,level):
    for group in groups:
        shared=None
        for frame in group:
            if shared is None or not (np.array_equal(shared[0],frame.s) and np.array_equal(shared[1],frame.u)):
                shared=(frame.s,frame.u,level.basis(frame.s,frame.u))
            frame.setup(level,shared[2])


def directions(A,b,category,box,steps):
    # Diagonal preconditioning makes ||Sigma^(1/2) A Tau^(1/2)|| <= .97 by weighted Cauchy.
    absA=abs(A)
    sigma=.97/np.maximum(np.asarray(absA.sum(axis=1)).ravel(),1e-10)
    tau=.97/np.maximum(np.asarray(absA.sum(axis=0)).ravel(),1e-10)
    x=np.zeros(A.shape[1]);extra=x.copy();y=np.zeros(len(b))
    total=np.zeros_like(x)
    for i in range(1,max(steps)+1):
        y=np.maximum(0.,y+sigma*(A@extra-b))
        nx=np.clip((x-tau*(A.T@y))/(1+.008*tau),-box,box)
        extra=2*nx-x;x=nx;total+=x
        if i in steps:
            for tag,v in [('last',x),('average',total/i)]:
                error=A@v-b
                yield i,tag,v.copy(),[float(error[category==j].max()) if np.any(category==j) else None for j in (0,1)]


def restore(cfg):
    groups=[];arc=[]
    for path in sorted(Path('nestedparent').glob('three-section-middle-spindle-*.npz'),key=lambda p:int(p.stem.split('-')[-1])):
        z=lib.ray.patch.portable.arrays(path)
        g=tr(z['label_jac'])@z['fixed_anchor_at_mapped_point']@z['label_jac']
        groups.append([Site(t,z['s'],z['u'],y,h,p,n,cfg) for t,y,h,p,n in
            zip(z['times'],z['physical_world'],g,z['poles'],z['pole_normals'])]);arc.append(z)
    nfull=len(groups)
    for tag in ('known','south','north'):
        z=lib.ray.patch.portable.arrays(f'nestedparent/three-section-middle-sector-{tag}.npz');group=[]
        for t in np.unique(z['t']):
            ids=np.flatnonzero(z['t']==t)
            group.append(Site(t,z['s'][ids],z['u'][ids],z['physical_world'][:,ids],z['fixed_metric'][ids],None,None,cfg))
        arc.append(z);groups.append(group)
    return groups,arc,nfull


def run(cfg,out):
    groups,archives,nfull=restore(cfg)
    if nfull<15:raise ValueError('incomplete fixed-reference source')
    report=dict(frozen_source=cfg['nested_parent_run'],full=nfull,levels=[])
    def save():
        (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    for ix,grid in enumerate(cfg['nested_grids']):
        level=Level(cfg,grid);setup(groups,level);zero=np.zeros(level.num)
        before=scores(groups,zero,False);peak=max(a['e'] for a in before)
        r=dict(grid=grid,dim=level.num,before=before,solves=[],trials=[],chosen=None)
        r['training_cells']=cells(groups,grid,cfg['deform_end'])
        r['octants']=cells(groups,[2*j for j in grid],cfg['deform_end'])
        report['levels'].append(r);save()
        parts=[item for group in groups for f in group for item in f.assemble(peak-cfg['refine_requested'],cfg)]
        A=sparse.vstack([a[0] for a in parts],format='csr');b=np.concatenate([a[1] for a in parts])
        tag=np.concatenate([np.full(len(a[1]),a[2]) for a in parts])
        sparse.save_npz(out/f'nested-constraints-{ix}.npz',A)
        np.savez_compressed(out/f'nested-rhs-{ix}.npz',rhs=b,kind=tag)
        r.update(rows=A.shape[0],nonzero=A.nnz);save()
        picked=zero.copy();best=peak
        start_k=max(a['k'] for a in before);best_k=start_k
        threshold=max(cfg['verify_k'],start_k-cfg['minimum_bend_repair'])
        for it,kind,v,violation in directions(A,b,tag,cfg['nested_boxes'][ix],cfg['nested_iterations']):
            r['solves'].append(dict(iteration=it,kind=kind,residual=violation))
            np.savez_compressed(out/f'nested-direction-{ix}-{it}-{kind}.npz',x=v)
            best_amp=None
            for amp in cfg['refine_scales']:
                x=amp*v;vals=scores(groups,x,False)
                e=max(a['e'] for a in vals);k=max(a['k'] for a in vals)
                test=dict(it=it,kind=kind,amp=amp,e=e,k=k);r['trials'].append(test);save()
                if e>=best-1e-8 or k>min(threshold,max(best_k,cfg['verify_k'])):continue
                gaps=[f.score(x,True)['ball'] for g in groups for f in g if f.poles is not None]
                test['ball']=max(gaps);save()
                if max(gaps)>0:continue
                picked=x.copy();best=e;best_k=k;best_amp=amp;r['chosen']=test
                test['passes_finite_curvature_target']=bool(k<=cfg['verify_k']);break
            if best_amp==1:break
        np.savez_compressed(out/f'nested-selected-{ix}.npz',x=picked,grid=grid,spatial_knots=level.knots,time_knots=level.tk)
        r['after']=scores(groups,picked,True)
        for group in groups:
            for f in group:f.Y=f.jets(picked)
        save();print('ACTUAL_FROZEN_REFINEMENT_LEVEL',json.dumps(r),flush=True)
    # The parent reference, original labels and all corrections are preserved independently.
    for i,(a,g) in enumerate(zip(archives,groups)):
        if i<nfull:a['physical_world']=np.stack([f.Y for f in g])
        else:a['physical_world']=np.concatenate([f.Y for f in g],axis=1)
        np.savez_compressed(out/f'refined-spindle-{i}.npz',**a)
    # This layout is evaluated only after all levels and all accepted controls have been fixed.
    world=closed.rings.SavedWorld(cfg)
    with np.load('rings/closed-latitudes-and-centers.npz') as z:
        ring_model=(z['times'],z['knots'],z['coeff'])
    with np.load('rings/accepted-latitude-and-center-update.npz') as z:ring_x=z['x']
    with np.load('nestedparent/three-actual-time-section-controls.npz') as z:parent_x=z['controls']
    z=closed.bd.independent(world.world,cfg)
    s=z['s'];u=z['u']
    base=lib.material_basis(s,u,lib.knots(cfg),cfg['deform_angles'],ORD)
    new=[]
    for it,t in enumerate(z['times']):
        J=z['label_jac'][it]
        G=z['fixed_anchor_at_mapped_point'][it]
        H=tr(J)@G@J
        raw=world.from_meridian(t,s,u,z['physical_world'][it],H)
        y=closed.Frame(t,s,u,raw,H,None,None,ring_model,cfg).change(ring_x)
        if np.any(parent_x):
            f=lib.Frame(world.world.model,cfg,t,s,u,y,z['mapped_material'][it],J,G,z['poles'][it],
                       z['pole_normals'][it],base)
            y=f.moved(parent_x,range(6))
            B=f.tangents(parent_x)[1]
            H=tr(B)@B
            R=B@np.linalg.inv(J)
            z['fixed_anchor_at_mapped_point'][it]=tr(R)@R
        new.append(Site(t,s,u,y,H,z['poles'][it],z['pole_normals'][it],cfg))
    report['held']=[]
    for ix,grid in enumerate(cfg['nested_grids']):
        level=Level(cfg,grid);setup([new],level)
        with np.load(out/f'nested-selected-{ix}.npz') as a:v=a['x']
        before=scores([new],np.zeros_like(v),True)[0]
        after=scores([new],v,True)[0]
        report['held'].append(dict(grid=grid,before=before,after=after,cells=cells([new],grid,cfg['deform_end']),
                                   octants=cells([new],[2*j for j in grid],cfg['deform_end'])))
        for f in new:f.Y=f.jets(v)
        save()
    z['physical_world']=np.stack([f.Y for f in new])
    np.savez_compressed(out/'new-independent-fixed-metric-field.npz',**z)
    print('NEW_LAYOUT_FIXED_REFINEMENT_LEVELS',json.dumps(report['held']),flush=True)
    from flint import arb,ctx
    ctx.prec=130
    bound=2*arb(3).sqrt()*sum(arb(float(z)) for z in cfg['nested_boxes'])
    reached=arb(float(cfg['refine_mask_stop']))+bound
    if not reached<arb('3.570956612'):raise ArithmeticError('initial radius budget')
    report['initial_support']=dict(correction_sup=str(bound),destination=str(reached),
        D0='7.156447804',final_cap_diameter_lower='8.04042075',marked='2.2889031645006488')
    save();print('FIXED_REFINEMENT_FINAL',json.dumps(report['initial_support']),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
