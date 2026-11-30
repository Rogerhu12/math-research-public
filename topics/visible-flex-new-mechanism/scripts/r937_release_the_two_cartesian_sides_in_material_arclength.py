"""Keep the complete controlled R937 return during bridge descent, then release its physical arclength modes."""
from copy import copy
from types import SimpleNamespace
from pathlib import Path
import argparse, hashlib, io, json, zipfile
import numpy as np
from scipy.interpolate import BSpline,PchipInterpolator
from r859_material_two_jets_with_variations import lift,variable
from r912_displaced_circular_meridian_and_folded_sheet import smooth
from r932_released_two_hard_ports_and_whole_geometry import six_arrays
from r937_two_open_hard_collars_and_exact_material_coordinates import cutoff,product_six,T
from r937_terminal_strip_as_six_physical_boundary_values import EndCap,TerminalObserver,HIGH,LEFT
from r937_actual_fixed_target_and_whole_shell_principal_steps import target
from r937_fit_both_rims_and_replay_the_clamped_world import Original
from r937_curvature_and_two_ordered_contact_derivatives import Shape
from r937_repair_the_actual_bvp_contact_and_curvature import ActualCartesian,read_current,costs,put
from r937_continue_real_contact_and_fold_with_time_eliminated import recover,solve,measure,LongJoin,strict


class TaperToReturn:
    """Keep the actual parent shape to the prescribed material start and glue its full two-jet to the zero-control return."""
    def __init__(self,field,cap,start):
        self.parent=field;self.w=cap.w;self.start=start;self.orig=Original();self.cached={}
    def field(self,t,p):
        t,p=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float))
        key=(t.shape,t.tobytes(),p.tobytes())
        if key in self.cached:return self.cached[key].copy()
        result=self.orig.field(t,p);mask=t<T
        if mask.any():
            x=t[mask];a=p[mask];v=1-cutoff((variable(x,(1,0,0))-self.start)/(T-self.start))
            h=np.stack([v.at(i,0,0)+np.zeros_like(x) for i in range(3)],axis=-1)
            result[mask]+=product_six(self.parent.field(x,a)-result[mask],h)
        self.cached[key]=result.copy()
        return result


class ExactMiddleCircle:
    """Replace the common radial derivative by its unit component orthogonal to the true angular tangent."""
    def __init__(self,parent,widths):
        self.parent=parent;self.w=parent.w;self.left,self.right=widths
    def field(self,t,p):
        t,p=np.broadcast_arrays(t,p);y=self.parent.field(t,p)
        mask=(t>T-self.left)&(t<T+self.right)
        if not mask.any():return y
        s=variable(t[mask],(1,0,0));a=variable(p[mask],(0,1,0));sn,cs=a.sincos()
        x=(.72+.1+.105)*cs;ax=x.where(x.value>=0,-x)
        amp=smooth((ax-.31)/.22)
        phase=(-amp/400).where(x.value>=0,amp/640);si,co=phase.sincos()
        tangent=(-co*sn,cs,-si*sn);n=tangent[2];d=(1-n*n).sqrt()
        correction=[(-n*tangent[j])/d for j in range(2)]+[d-1]
        ds=s-T;w=ds.where(ds.value<0,0.)/self.left+ds.where(ds.value>=0,0.)/self.right
        factor=ds*(1-w*w)**3
        y[mask]+=six_arrays([factor*e for e in correction],t[mask].shape)
        return y


class PositiveMeridian:
    """A common positive C1 interpolation of the fixed speed, integrated to give a C2 spline coordinate."""
    def __init__(self,left,right,count,reference):
        self.left,self.right=left,right
        marks=np.asarray(reference,float);marks=marks[(marks>left)&(marks<right)]
        self.nodes=np.unique(np.r_[left,marks,np.linspace(left,right,4*count+1),right])
        _,m,_=target(self.nodes,np.zeros(3))
        if np.any(m<=0.) or not np.isfinite(m).all():raise ArithmeticError('nonpositive original material speed')
        self.speed=PchipInterpolator(self.nodes,m,extrapolate=False)
        self.primitive=self.speed.antiderivative();self.origin=self.primitive(left)
        self.total=float(self.primitive(right)-self.origin)
        if self.total<=0:raise ArithmeticError('nonpositive interpolated arclength')
        inner=np.linspace(0.,1.,count+1);knots=np.r_[[0.]*3,inner,[1.]*3];n=len(knots)-4
        self.columns=BSpline(knots,np.eye(n)[:,3:-3],3,axis=0,extrapolate=False)
        self.n=n-6
    def rows(self,t):
        x=np.clip(t,self.left,self.right)
        v=np.clip((self.primitive(x)-self.origin)/self.total,0.,1.)
        p=self.speed(x)/self.total;q=self.speed(x,1)/self.total
        if np.any(p<=0):raise ArithmeticError('interpolated physical coordinate lost monotonicity')
        C=self.columns;edge=((t>self.left)&(t<self.right))[...,None]
        return [np.where(edge,z,0.) for z in (C(v),C(v,1)*p[...,None],C(v,2)*(p*p)[...,None]+C(v,1)*q[...,None])]


class PhysicalArclength:
    def __init__(self,base,clocks,order,q=None):
        self.cap=base;self.clocks=clocks;self.modes=np.arange(-order,order+1)
        n=sum(c.n for c in clocks)*len(self.modes)
        self.q=np.zeros((n,3)) if q is None else np.asarray(q).reshape(n,3)
        self.rad=SimpleNamespace(t=np.concatenate([c.columns.t for c in clocks]))
    def with_q(self,q):
        f=copy(self);f.q=np.asarray(q).reshape(self.q.shape);return f
    def basis(self,t,p):
        t,p=np.broadcast_arrays(t,p)
        parts=[clock.rows(t) for clock in self.clocks]
        radial=[np.concatenate(z,axis=-1) for z in zip(*parts,strict=True)]
        k=abs(self.modes);a=p[...,None]*k
        trig=[k**i*np.where(self.modes<0,np.sin(a+i*np.pi/2),np.cos(a+i*np.pi/2)) for i in range(3)]
        blocks=[(radial[i][...,None]*trig[j][...,None,:]).reshape(t.shape+(self.q.shape[0],))
                for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        return np.stack(blocks,axis=-2)
    def field(self,t,p):return self.cap.field(t,p)+self.basis(t,p)@self.q


def collect(f,gs):
    # This is a direct return-only measurement at every angular phase, in the unchanged target.
    out=[]
    for g in gs:
        mask=g.t>=T;t=g.t[mask]
        c,m,D=target(t,np.zeros(3));worst=-1.;where=None
        for beta in np.linspace(0.,np.pi,9):
            y=f.field(*np.meshgrid(t,g.p+beta,indexing='ij'))
            x=(y[:,:,1]-c[:,None,None]*y[:,:,2])/m[:,None,None]
            z=y[:,:,2]/D[:,None,None];M=np.stack((x,z),axis=-2)
            e=np.linalg.eigvalsh(M@M.swapaxes(-1,-2)-np.eye(2))
            i,j,h=np.unravel_index(abs(e).argmax(),e.shape);v=float(abs(e[i,j,h]))
            if not np.isfinite(e).all():raise ArithmeticError('nonfinite complete return table')
            if v>worst:worst=v;where=[float(t[i]),float(g.p[j]),float(beta),int(h)]
        out.append(dict(eta=worst,label=where,n=len(g.p),nrad=len(t)))
    return out


def recover_swept(path,st,cap,knots,modes):
    raw=path.read_bytes()
    if len(raw)!=101805 or hashlib.sha256(raw).hexdigest()!='4a13b239943f119929fded62190999b2538d017fc75c8f2d985489cee6edde4c':
        raise ValueError('different natural full-rotation physical result')
    name='wide_physical_join_to_exact_2a_data'
    with zipfile.ZipFile(io.BytesIO(raw)) as f:
        paths=f.namelist()
        scopes=[k for k in paths if k.rsplit('/',1)[-1]=='summary.json']
        depth=min(k.count('/') for k in scopes);scope,=[k for k in scopes if k.count('/')==depth]
        summary=f.read(scope)
        if hashlib.sha256(summary).hexdigest()!='fba8ca1276e59153e0afec7ab19f5ab630292953889434a2c62897a7c4f4c056':
            raise ValueError('different full physical contact history')
        report=json.loads(summary);state=report['branches'][name]
        file,=[k for k in paths if k.endswith(name+'/final-swept-physical.npz')]
        with np.load(io.BytesIO(f.read(file)),allow_pickle=False) as z:
            q=z['q']
            if not np.array_equal(z['radial_knots'],knots) or not np.array_equal(z['angular_modes'],modes):
                raise ValueError('different original correction basis')
    chosen=[r['chosen'] for r in state['steps'] if r['chosen'] is not None]
    if not report['complete'] or report['error'] or not state['complete'] or len(chosen)!=6:
        raise ValueError('the actual completed six accepted steps are missing')
    live=Shape(LongJoin(st,cap,.785),7,3,q)
    live.w=cap.w
    return live,dict(chosen=chosen,final=state['final'],swept_final=state['swept_final'])


def main():
    ap=argparse.ArgumentParser();ap.add_argument('parameters',type=Path);ap.add_argument('cartesian',type=Path)
    ap.add_argument('contact',type=Path);ap.add_argument('swept',type=Path);ap.add_argument('out',type=Path);a=ap.parse_args()
    cfg=json.loads(a.parameters.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    st,prior=read_current(a.cartesian);q,knots,modes,_,previous=recover(a.contact)
    cap=EndCap(24);old=Shape(ActualCartesian(st,cap,False),7,3,q)
    if not np.array_equal(knots,old.rad.t) or not np.array_equal(modes,old.modes):raise ValueError('different live parent')
    old,actual_six=recover_swept(a.swept,st,cap,knots,modes)
    base=TaperToReturn(old,cap,cfg['taper_start'])
    full=TerminalObserver(9,43,True,cap);extra=TerminalObserver(7,37,False,cap)
    common=[extra,full];phase=np.linspace(0.,np.pi,5)
    old_score,old_swept=measure(old,common,phase)
    new_score,new_swept=measure(PhysicalArclength(base,[PositiveMeridian(LEFT,T,8,full.t)],3),common,phase)
    docs=dict(source_shape=prior,source_extra=previous['old_extra'],source_new_six=actual_six,actual_parent=costs(old_score),
              actual_clamped_bridge_start=costs(new_score),original_sweep=old_swept,clamped_sweep=new_swept,
              complete=False,whole_continuous_verified=False,stages={})
    err=None
    try:
        bridge=PositiveMeridian(LEFT,T,cfg['bridge_cells'],full.t)
        turn=PositiveMeridian(T,HIGH,cfg['return_cells'],full.t)
        seam=PositiveMeridian(cfg['cross_seam'][0],cfg['cross_seam'][1],cfg['cross_seam_cells'],np.r_[full.t,T])
        global_clock=PositiveMeridian(LEFT,HIGH,cfg['global_cells'],full.t)
        args=[bridge,turn,seam,global_clock]
        np.savez(out/'physical-clocks.npz',**{'nodes_'+str(i):c.nodes for i,c in enumerate(args)},
                 **{'positive_speed_poly_'+str(i):c.speed.c for i,c in enumerate(args)},
                 **{'knots_'+str(i):c.columns.t for i,c in enumerate(args)},phase0_contact_q=q,actual_six_accepted_swept_q=old.q)
        validation=[TerminalObserver(*v,bool(i),cap) for i,v in enumerate(cfg['validation'])]
        b0,v0=measure(old,validation,np.linspace(0.,np.pi,9))
        docs['actual_six_at_validation']=costs(b0)
        f=PhysicalArclength(base,[bridge],cfg['angular_order'])
        for key,clocks in [('bridge_with_original_entire_turn',[bridge]),('both_material_arclengths',[bridge,turn,seam]),
                           ('original_six_accepts_with_free_global_arclength',[global_clock,turn,seam])]:
            if key=='original_six_accepts_with_free_global_arclength':
                f=PhysicalArclength(old,clocks,cfg['angular_order'])
            elif key=='both_material_arclengths':
                path=out/'bridge_with_original_entire_turn'/'final-swept-physical.npz'
                with np.load(path,allow_pickle=False) as prev:qbridge=prev['q']
                f=PhysicalArclength(ExactMiddleCircle(base,cfg['exact_middle_widths']),clocks,cfg['angular_order'])
                f.q[:len(qbridge)]=qbridge
            folder=out/key;folder.mkdir(exist_ok=True);r=dict(steps=[],complete=False)
            docs['stages'][key]=r;r['return_before']=collect(f,common)
            put(out/'summary.json',docs)
            cc=dict(cfg);cc['levels']=[cfg['staged_settings'][key]]
            solve(f,cc,folder,r)
            with np.load(folder/'final-swept-physical.npz',allow_pickle=False) as fin:
                new=f.with_q(fin['q'])
            r['return_after']=collect(new,common)
            b1,v1=measure(new,validation,np.linspace(0.,np.pi,9))
            r['passes_against_original_six_accepts']=bool(strict(b1,b0,v1,v0))
            put(out/'summary.json',docs)
        docs['complete']=True
    except Exception as exc:err=type(exc).__name__+': '+str(exc);raise
    finally:
        docs['error']=err;put(out/'summary.json',docs)
        stages={}
        for name,record in docs['stages'].items():
            stages[name]=dict(adopted=[v['chosen'] for v in record['steps']],return_before=record.get('return_before'),
                              return_after=record.get('return_after'),final=record.get('final'),
                              improves_actual_six=record.get('passes_against_original_six_accepts'))
        result=dict(complete=docs['complete'],error=err,stages=stages,
                    sha256=hashlib.sha256((out/'summary.json').read_bytes()).hexdigest())
        print(json.dumps(result,separators=(',',':')),flush=True)


if __name__=='__main__':main()
