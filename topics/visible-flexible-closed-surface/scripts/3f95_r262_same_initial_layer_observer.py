"""Observe the complete six jets and retained rays of an exact unchanged-initial family."""
import argparse, json, shutil, sys, os
from fractions import Fraction
from importlib import import_module as imp
from pathlib import Path
import numpy as np


class Frames:
    def __init__(self,g,f):
        self.alpha=0.
        self.shape=(*g.point_shape,6,3)
        self.family=f
        self.blocks=g.blocks
        self.u=g.u
        self.h=g.h.copy()
        self.index=None
        self.cached=None

    def pair(self,i):
        if i!=self.index:
            t=self.h[i]
            def frame(method):
                return np.concatenate([np.moveaxis(method(j,x,self.u,t),0,-2) for j,x in self.blocks])
            self.cached=(frame(self.family.parent.six),frame(self.family.delta))
            self.index=i
        return self.cached

    def __getitem__(self,key):
        key=key if isinstance(key,tuple) else (key,)
        first,rest=key[0],key[1:]
        def at(k):
            base,delta=self.pair(k)
            return base+self.alpha*delta
        if isinstance(first,(int,np.integer)):
            return at(first)[rest]
        indices=np.arange(len(self.h))[first]
        if first is Ellipsis:return np.stack([at(i) for i in range(len(self.h))])[key]
        return np.stack([at(i) for i in indices])[(slice(None),*rest)]

    def own_peaks(self, fractions):
        """Evaluate every scaled two-by-two Gram at its original physical labels."""
        initial,zero=self.pair(0)
        if np.any(zero != 0):
            raise ValueError('changed derivatives at initial time')
        def dot(a,b):return np.einsum('...c,...c->...',a,b)
        v0=initial[...,1,:]
        u0=initial[...,2,:]
        e0,f0,g0=dot(v0,v0),dot(v0,u0),dot(u0,u0)
        l=1/np.sqrt(e0);gtilde=g0-f0*f0/e0
        if np.min(gtilde)<=0:raise ValueError('singular initial form')
        m=1/np.sqrt(gtilde);b=-m*f0/e0
        peaks=np.zeros(len(fractions))
        for h in range(1,len(self.h)):
            base,delta=self.pair(h)
            v,u=base[...,1,:],base[...,2,:]
            dv,du=delta[...,1,:],delta[...,2,:]
            aa=(dot(v,v)-e0,2*dot(v,dv),dot(dv,dv))
            bb=(dot(v,u)-f0,dot(dv,u)+dot(v,du),dot(dv,du))
            dd=(dot(u,u)-g0,2*dot(u,du),dot(du,du))
            eval2=lambda row,a: row[0]+a*(row[1]+a*row[2])
            for k,alpha in enumerate(fractions):
                t=float(alpha);ee=eval2(aa,t);ff=eval2(bb,t);gg=eval2(dd,t)
                left=l*l*ee;off=l*(b*ee+m*ff);right=b*b*ee+2*b*m*ff+m*m*gg
                z=(np.abs(left+right)+np.hypot(left-right,2*off))*.5
                peaks[k]=max(peaks[k],float(z.max()))
        return peaks


def run(C,a,geom,ceiling):
    stage=imp('3f95_r262_near_physical_stage');L=imp('3f95_r262_same_initial_physical_layers')
    p=argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    for n in ('warm','shoulder','parent','out'):p.add_argument('--'+n,type=Path,required=True)
    for n in ('spans','modes','time-degree','radial','angles','phases','exchange-radial','exchange-angles','exchange-phases'):
        p.add_argument('--'+n,type=int,required=True)
    for n in ('diameter-search','curvature-search','material-floor','material-headroom'):p.add_argument('--'+n,type=float,required=True)
    p.add_argument('--offset-search',type=float,default=1.8)
    q,_=p.parse_known_args()
    s=C.R.Space(q.shoulder,q.parent,q.spans,q.modes,q.time_degree)
    for n in ('material_floor','material_headroom','diameter_search','curvature_search','offset_search'):setattr(s,n,getattr(q,n))
    c=C.R.load_field(q.warm,s,True)
    with np.load(a.rays,allow_pickle=False) as z:
        if str(z['base'])!=C.R.sha(c) or C.R.sha(z['direction'])!=str(z['direction_sha']):raise ValueError('foreign physical source')
        sig=str(z['grid_sha']);ret=z['retained'];d=z['direction'] if a.layer=='zero-time-Legendre' else None
    base=L.local('3f95_r262_frozen_discovery_family').load_family(a.original_factory,q.warm,q.shoulder,q.parent,*a.native_inputs)
    ref=base.original
    if base.space.parent.physical!=s.parent.physical or not np.array_equal(base.controls,c):
        raise ValueError('native canonical factory and current physical field differ')
    inputs=(a.original_factory,q.warm,q.shoulder,q.parent,*a.native_inputs)
    layers=imp('3f95_r262_frozen_physical_composition')
    native=base
    if a.continue_parent is not None:
        base=layers.chain(a.continue_parent,native,inputs)
        if base.original.metric_id!=ref.metric_id:raise ValueError('changed induced initial form')
    def family(alpha):return L.Family(layers.view(base,native),d,alpha,a.layer,a.width)
    if a.independent is not None:
        parent=layers.chain(a.independent,native,inputs)
        if parent.identity['native']!=base.physical:raise ValueError('different physical parent for comparison')
        if parent.original.metric_id!=ref.metric_id:raise ValueError('independent reconstruction changed initial metric')
        s.parent=parent
        g=C.R.B.Grid(s,q.radial+17,q.angles+31,q.phases+6,.137,'independent-restoration')
        # Directly compare the archived parent's and the reconstructed child's
        # jets on all six charts in the same sampling order. The reconstructed
        # definition supplies alpha, source archive and field digest.
        g.base=Frames(g,parent)
        if g.h[0]!=0:raise ValueError('missing independent initial phase')
        fixed=g.base.own_peaks([Fraction(0),parent.alpha]).tolist()
        out=[]
        for v in [Fraction(0),parent.alpha]:
            s.parent=base if v==0 else parent
            g.base.alpha=float(v);zero=np.zeros_like(c)
            r=g.evaluate(zero);m=s.material(zero)
            out.append(dict(peak=r['peak'],K=r['K'],maximum=r['coorientation_max_debt'],
                mean=r['positive_debt_sum_squared']/r['all_material_time_points'],material=m['material_lower'],
                minimum_area=r['minimum_area'],normal_pose=r['normal_pose_max_debt']))
        print(json.dumps(dict(stage='independent reopened physical layer',grid_points=g.npoints,
            material_grid=imp('3f95_r262_positive_branch_mean').grid_signature([g]),
            initial_metric=ref.metric_id,parent=base.physical,child=parent.physical,alpha=str(parent.alpha),
            fixed_parent=fixed[0],fixed_child=fixed[1],old_units_and_geometry=out),allow_nan=False),flush=True)
        return
    f=family(Fraction(0));s.parent=f
    specs=[(q.radial,q.angles,q.phases,.5),(q.radial+5,q.angles+13,q.phases+2,.231),
           (q.radial+11,q.angles+25,q.phases+4,.137),(q.exchange_radial,q.exchange_angles,q.exchange_phases,.137)]
    def save(f,alpha):
        q.out.mkdir(parents=True,exist_ok=True)
        rec=dict(method=a.layer,alpha=[alpha.numerator,alpha.denominator],width=[a.width.numerator,a.width.denominator],
                 parent_archive=stage.digest(q.warm),parent_physical=base.physical,physical=f.physical)
        if a.continue_parent is not None:
            rec.update(parent_definition=os.path.relpath(a.continue_parent.resolve(),q.out.resolve()),
                       parent_definition_sha=stage.digest(a.continue_parent))
        if d is not None:
            rec.update(layer_file='physical-layer.npz',layer_archive=stage.digest(a.rays))
            tmp=q.out/'physical-layer.new.npz'
            shutil.copyfile(a.rays,tmp)
            if stage.digest(tmp)!=rec['layer_archive']:raise ValueError('incomplete archived direction')
            tmp.replace(q.out/'physical-layer.npz')
        tmp=q.out/'physical-layer.new.json'
        tmp.write_text(json.dumps(rec,sort_keys=True)+'\n');tmp.replace(q.out/'physical-layer.json')
    if a.sequential_scalar is not None:
        import gc
        from types import SimpleNamespace
        alpha=a.sequential_scalar
        if not 0<alpha<=1 or not a.fixed_gram:raise ValueError('fixed-metric dyadic scalar required')
        zero=np.zeros_like(c);obs=[];grids=[];guards=[];rows=[[],[]]
        child=family(alpha)
        for i,(v,u,t,o) in enumerate(specs):
            s.parent=base
            g=C.R.B.Grid(s,v,u,t,o,'physical-layer-'+str(i))
            grids.append(SimpleNamespace(h=g.h,u=g.u,blocks=g.blocks))
            g.base=Frames(g,f)
            obs.append(g.base.own_peaks([Fraction(0),alpha]).tolist())
            for k,(weight,physical) in enumerate(((0,base),(alpha,child))):
                s.parent=physical;g.base.alpha=float(weight)
                rows[k].append(g.evaluate(zero))
            for ag,ih,ix,iu,sg,pv,pw,floor in ret:
                if int(ag)==i:
                    if ih!=0:raise ValueError('changed initial ray')
                    jets=g.base[0,int(ix),int(iu)]
                    guards.append(C.curvature_functional(jets,np.array([pv,pw]),sg)-floor)
            del g
            gc.collect()
        if imp('3f95_r262_positive_branch_mean').grid_signature(grids)!=sig or len(guards)!=len(ret):
            raise ValueError('lost physical grid or retained ray')
        s.parent=child;m=s.material(zero);r=rows[1]
        prior,after=np.array(obs).T
        ok=(max(after)<max(prior)*(1-1e-9) and max(z['peak'] for z in r)<=ceiling and geom(s,r,m)
            and all(z['normal_pose_max_debt']<=1e-8 and z['minimum_area']>1e-4 for z in r)
            and min(guards)>=0 and m['material_lower']>=s.material_floor+s.material_headroom)
        if a.require_paired_decrease:
            ok=ok and max(z['peak'] for z in r)<max(z['peak'] for z in rows[0])*(1-1e-8)
        print(json.dumps(dict(stage='sequential true four-grid physical step',initial_metric=ref.metric_id,
            parent=base.physical,child=child.physical,alpha=str(alpha),material_grid=sig,retained=len(guards),
            retained_min=min(guards),fixed_parent=prior.tolist(),fixed_child=after.tolist(),accepted=bool(ok),
            K=max(z['K'] for z in r),material=m['material_lower'],pose=max(z['normal_pose_max_debt'] for z in r),
            worst=max(z['coorientation_max_debt'] for z in r),points=sum(z['all_material_time_points'] for z in r),
            mean=sum(z['positive_debt_sum_squared'] for z in r)/sum(z['all_material_time_points'] for z in r))),flush=True)
        if ok:save(child,alpha)
        return
    gs=[C.R.B.Grid(s,v,u,t,o,'physical-layer-'+str(i)) for i,(v,u,t,o) in enumerate(specs)]
    if imp('3f95_r262_positive_branch_mean').grid_signature(gs)!=sig:raise ValueError('foreign material grid')
    zero=np.zeros_like(c)
    for g in gs:g.base=Frames(g,f)
    def evaluate(alpha):
        f=family(alpha);s.parent=f
        for g in gs:g.base.alpha=float(alpha)
        r=[g.evaluate(zero) for g in gs];m=s.material(zero);margins=[]
        for ag,ih,ix,iu,sg,v,w,floor in ret:
            if ih!=0:raise ValueError('only actual initial rays can be transferred')
            jets=gs[int(ag)].base[0,int(ix),int(iu)]
            margins.append(C.curvature_functional(jets,np.array([v,w]),sg)-floor)
        return f,dict(peaks=[v['peak'] for v in r],K=max(v['K'] for v in r),worst=max(v['coorientation_max_debt'] for v in r),
                  mean=sum(v['positive_debt_sum_squared'] for v in r)/sum(v['all_material_time_points'] for v in r),
                  material=m['material_lower'],retained_min=min(margins),pose=max(v['normal_pose_max_debt'] for v in r),
                  physical=bool(geom(s,r,m) and all(v['normal_pose_max_debt']<=1e-8 and v['minimum_area']>1e-4 for v in r)
                    and min(margins)>=0 and m['material_lower']>=s.material_floor+s.material_headroom))
    fractions=[Fraction(v) for v in a.fractions]
    if len(set(fractions))!=len(fractions) or any(v<=0 or v>1 for v in fractions):
        raise ValueError('distinct positive physical fractions required')
    for g in gs:
        if g.h[0]!=0:raise ValueError('missing literal initial phase')
    all_fractions=[Fraction(0),*fractions]
    own=dict(zip(all_fractions,np.stack([g.base.own_peaks(all_fractions) for g in gs],axis=1).tolist()))
    C.R.emit('fixed-induced-physical-Gram-lines',own_initial_metric=ref.metric_id,
             physical_parent=base.physical,grid=sig,peaks={str(k):vals for k,vals in own.items()})
    if a.fixed_gram:
        fractions=sorted([v for v in fractions if max(own[v])<max(own[Fraction(0)])*(1-1e-9)],key=lambda v:max(own[v]))
    _,prior=evaluate(Fraction(0))
    C.R.emit('physical-layer-zero',field=C.R.sha(c),own_initial_metric=ref.metric_id,grid=sig,old=prior)
    q.out.mkdir(parents=True,exist_ok=True)
    for alpha in fractions:
        f,r=evaluate(alpha)
        ok=r['physical'] and max(r['peaks'])<=ceiling and r['worst']<=prior['worst'] and r['mean']<prior['mean']*(1-1e-8)
        if a.fixed_gram:
            ok=r['physical'] and max(r['peaks'])<=ceiling and max(own[alpha])<max(own[Fraction(0)])*(1-1e-9)
        if a.require_paired_decrease:ok=bool(ok and max(r['peaks'])<max(prior['peaks'])*(1-1e-8))
        C.R.emit('new-physical-layer-observation',method=a.layer,alpha=[alpha.numerator,alpha.denominator],
                 field=f.physical,accepted=bool(ok),ranking=('fixed induced Gram' if a.fixed_gram else 'paired mean discovery'),
                 actual_fixed_peaks=own[alpha],own_initial_metric=ref.metric_id,**r)
        if ok:
            save(f,alpha)
            return


def main():
    p=argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    p.add_argument('--layer',choices=('zero-time-Legendre','stationary-shoulders'),required=True)
    p.add_argument('--rays',required=True,type=Path)
    p.add_argument('--fractions',nargs='+',required=True)
    p.add_argument('--width',type=Fraction,default=Fraction(1,2))
    p.add_argument('--require-paired-decrease',action='store_true')
    p.add_argument('--fixed-gram',action='store_true')
    p.add_argument('--independent',type=Path)
    p.add_argument('--continue-parent',type=Path)
    p.add_argument('--sequential-scalar',type=Fraction)
    a,rest=p.parse_known_args()
    reg=argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    reg.add_argument('--family-factory',dest='original_factory',type=Path,required=True)
    reg.add_argument('--family-inputs',dest='native_inputs',nargs='+',type=Path,required=True)
    reg.parse_known_args(rest,namespace=a)
    e=imp('3f95_r262_corotating_registered');source=e.load
    def load(n):
        m=source(n)
        if n=='3f95_r262_near_metric_discovery':
            original=m.install
            def install(C,restore,pricing,geom,ceiling,*args,**kw):
                result=original(C,restore,pricing,geom,ceiling,*args,**kw)
                restore.main=lambda active:run(active,a,geom,ceiling)
                return result
            m.install=install
        return m
    e.load=load;sys.argv[1:]=rest;e.main()


if __name__=='__main__':main()
