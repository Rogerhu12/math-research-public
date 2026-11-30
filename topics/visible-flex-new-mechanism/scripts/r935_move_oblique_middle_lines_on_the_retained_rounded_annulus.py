"""Continue a saved rounded shell on exactly its selected H37 metric, using oblique ruled strips and full Cartesian controls."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r935_free_rotational_profile_on_an_annulus_between_two_actual_planar_ports import signature
from r935_spatially_rounded_meridians_between_a_tilted_disk_and_a_round_rim import Rotor,MeridianField
from r935_two_positive_spatial_turn_handles_between_the_actual_material_endpoint_frames import SpatialTurns
from r935_downward_spatial_meridians_with_a_positive_terminal_circle_map import SlopeRay,SpatialTable,vertical_section_reading
from r935_change_the_rounded_closed_annulus_on_its_budgeted_rotational_metric import MeasuredShell
from r935_freeze_the_selected_static_rotor_metric_and_refine_the_complete_physical_family import Ledger,save,weld,write_mesh
from r935_static_annulus_physical_shell_and_all_relative_cap_angles import measure
from r935_shared_material_chords_across_all_observed_rotations import extremal
from r935_separated_upright_disk_and_swept_circular_annulus import hard
from r935_round_sphere_trace_and_force_for_the_retained_tilted_annulus import force_step,trace_force
from r935_compact_cartesian_patches_on_the_independent_static_annulus_peaks import sites,bump
from r935_displacement_for_two_cartesian_endpoint_arrays_and_the_davenport_pencils import farthest


class CachedBearing(MeridianField):
    def __init__(self,body):
        super().__init__(body);self.cache={}
    def position(self,y,p,details=False):
        if details:return super().position(y,p,True)
        key=(np.asarray(y).shape,np.asarray(y).tobytes(),np.asarray(p).shape,np.asarray(p).tobytes())
        if key not in self.cache:self.cache[key]=super().position(y,p)
        return self.cache[key]


def restore(body,routes):
    if body['route']=='bearing':return Rotor(body)
    rec=next(v for v in routes if v['route']==body['route'])
    stats=rec['analytic_and_interpolated']['positive_handles']
    best=max(stats['fits'],key=lambda v:v['independent_floor'])
    out=SpatialTurns.__new__(SpatialTurns);MeridianField.__init__(out,body)
    out.degree=best['degree'];out.coef=np.asarray(best['coefficients']);out.floor=best['independent_floor'];out.stats=stats
    return Rotor(body,restored=out)


class FreeShell:
    def __init__(self,parent,tables,locations,fixed):
        self.parent=parent;self.tables=tables;self.sites=locations;self.cfg=parent.cfg;self.fixed=fixed
        self.a,self.b,self.gap=parent.a,parent.b,parent.gap
        self.first=parent.count;self.start_local=self.first+len(tables)
        self.count=self.start_local+3*len(locations);self.arrays={}
    def frozen(self,y,reference,columns=False):
        if columns or not np.array_equal(reference,self.fixed):raise ValueError('only the original unchanged fixed profile can be read')
        return self.parent.frozen(y,self.fixed)
    def field(self,kind,x,p,q,columns=False):
        x,p=np.broadcast_arrays(x,p);x=x.ravel();p=p.ravel()
        out=self.parent.field(kind,x,p,q[:self.first],columns)
        if columns:Y,old=out
        else:Y=out
        J=None
        if columns:
            J=np.zeros((*Y.shape,self.count));J[:,:,:,:self.first]=old
        if kind=='bridge':
            key=(x.shape,x.tobytes(),p.tobytes())
            if key not in self.arrays:
                slopes=[t.six(x,p) for t in self.tables]
                blocks=[]
                for yc,pc,wy,wp in self.sites:
                    v=(p-pc+np.pi)%(2*np.pi)-np.pi
                    a,b,c=bump((x-yc)/wy,wy);d,e,f=bump(v/wp,wp)
                    blocks.append(np.stack((a*d,b*d,a*e,c*d,b*e,a*f),axis=1))
                tangent=np.stack(slopes,axis=-1) if slopes else np.zeros((*Y.shape,0))
                patches=np.stack(blocks,axis=2) if blocks else np.zeros((len(x),6,0))
                if len(self.arrays)>=55:self.arrays.clear()
                self.arrays[key]=tangent,patches
            tangent,patches=self.arrays[key]
            Y=Y+(tangent@q[self.first:self.start_local])+(patches@q[self.start_local:].reshape(-1,3))
            if columns:
                J[:,:,:,self.first:self.start_local]=tangent
                for j in range(3):J[:,:,j,self.start_local+j::3]=patches
        return (Y,J) if columns else Y


def plane_score(report):
    return report['maximum_k_tau_lower']+5*max(0.,-report['minimum_gap'])/.16


def basis(body,cfg,book,out):
    raw=[]
    candidates=[[ip,radial,twist,0.,cfg['extra_straight'],0.,0.] for ip in cfg['slopes'] for radial in cfg['radial'] for twist in cfg['twist']]
    candidates.extend([[0.,0.,0.,0.,cfg['extra_straight'],flatten,spread]
                       for flatten in cfg['flatten'] for spread in cfg['spread']])
    for pars in candidates:
        try:
            def one():
                route=SlopeRay(body,pars)
                v=vertical_section_reading(route,cfg['plane_count'],.271,cfg['heights'])
                return {**v,'clock':route.reading}
            rec=book.call('select a genuine moving middle-line direction on horizontal sections',one)
            raw.append(dict(parameters=pars,score=plane_score(rec),reading=rec))
        except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
            raw.append(dict(parameters=pars,error=repr(ex)))
    # A diverse inexpensive section screen, with a second offset and more angular points.
    kept=[]
    for a in sorted((r for r in raw if 'score' in r),key=lambda r:r['score']):
        p=np.array(a['parameters'])
        if all(np.linalg.norm(p-np.array(r['parameters']))>=cfg['separation'] for r in kept):
            kept.append(a)
        if len(kept)>=cfg['number_tables']:break
    base=CachedBearing(body);tables=[];reports=[]
    for r in kept:
        pars=r['parameters']
        try:
            table=book.call('construct a full six-derivative spatial difference with unchanged planar ports',
                            lambda:SpatialTable(body,pars,base))
            recheck=book.call('independently shifted sectional curvatures and both signed pairs',
                              lambda:vertical_section_reading(SlopeRay(body,pars),cfg['second_plane_count'],.649,cfg['heights']))
            tables.append(table);reports.append(dict(params=pars,field=table.report,independent_sections=recheck))
        except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:reports.append(dict(params=pars,error=repr(ex)))
    save(out/'slope-fields.json',dict(screen=raw,tables=reports,calls=book.counts,exclusive_ns=book.ns))
    print('OBLIQUE_FIELDS',len(raw),len(kept),len(tables),[(r.get('params'),r.get('independent_sections',{}).get('maximum_k_tau_lower')) for r in reports],flush=True)
    return tables,reports


def proposals(q,R,inputs,w):
    names=('metric','curvature','ball','material','chord')
    rows=[r for group in inputs for r in group];v=np.asarray([r[1] for r in rows]);ik=np.array([names.index(r[0]) for r in rows])
    J=np.stack([r[2] for r in rows]);cfg=R.options
    freq=np.tile(np.r_[0.,np.repeat(np.arange(1,R.cfg['modes']+1),2)],R.parent.nr)
    scale=np.r_[cfg['pose_trust'],np.repeat(cfg['spatial_trust']/(1+.15*freq),3),
                np.full(len(R.tables),cfg['slope_trust']),np.repeat([min(cfg['spatial_trust'],1.8*a[2]**2) for a in R.sites],3)]
    n=len(q);S=J*scale;I=np.eye(n)
    limits=[(-1.,1.) for _ in range(n)]
    for i,(lo,hi) in enumerate(cfg['pose_ranges']):
        limits[i]=(max(-1.,(lo-q[i])/scale[i]),min(1.,(hi-q[i])/scale[i]))
    for i in range(R.first,R.start_local):
        limits[i]=(max(-1.,(-2-q[i])/scale[i]),min(1.,(2-q[i])/scale[i]))
    A=np.block([[S,-np.eye(5)[ik],np.zeros((len(v),n))],
                [I,np.zeros((n,5)),-I],[-I,np.zeros((n,5)),-I],[np.zeros((1,n+5)),np.ones((1,n))]])
    b=np.r_[-v,np.zeros(2*n),cfg['step_one_norm']]
    result=linprog(np.r_[np.zeros(n),w,np.full(n,.0005)],A_ub=A,b_ub=b,bounds=limits+[(0.,None)]*(n+5),
                   method='highs',options={'time_limit':14})
    directions=[]
    if result.x is not None:directions.append(('simultaneous oblique lines, all Cartesian coefficients and two disk poses',scale*result.x[:n]))
    weight=np.sqrt(w[ik]/np.bincount(ik,minlength=5)[ik]);Z=S*weight[:,None]
    for tag,ids in [('oblique fields with smooth compensation',np.arange(n)),('physically oblique rays alone',np.arange(R.first,R.start_local))]:
        if not len(ids):continue
        L=Z[:,ids];u=np.linalg.solve(L.T@L+cfg['ridge']**2*np.eye(len(ids)),-L.T@(weight*np.maximum(v,0.)))
        x=np.zeros(n);u=np.clip(u,[limits[j][0] for j in ids],[limits[j][1] for j in ids])
        x[ids]=scale[ids]*u/max(1.,np.sum(abs(u))/cfg['step_one_norm']);directions.append((tag,x))
    return directions,dict(lp=result.message,slacks=None if result.x is None else result.x[n:n+5].tolist())


def calculate(args):
    cfg=json.loads(args.config.read_text());parent=json.loads((args.parent/'summary.json').read_text())
    routes=json.loads((args.parent/'routes.json').read_text())['routes'];desc=parent['reference']['descriptor'];target=parent['reference']['sha256']
    if signature(desc)!=target or target!=cfg['frozen_target'] or parent['identity']!=cfg['parent_identity']:raise ValueError('wrong frozen H37 parent')
    fixed=np.array([float.fromhex(x) for x in desc['coefficients_hex']]);old=np.array(parent['controls'])
    original=desc['body'];body={**original,**cfg['table_settings']}
    out=args.output;out.mkdir(parents=True,exist_ok=True);book=Ledger()
    P=book.call('restore the retained original rotor from its true coefficients and selected meridian data',lambda:restore(original,routes))
    if len(old)!=P.count or len(fixed)!=P.count:raise ValueError('original controls or metric dimension mismatch')
    inherited=sum('accepted_controls' in a for k in ('design','fixed') for a in parent[k])
    if inherited!=cfg['parent_accepted']:raise ValueError('parent accepted-control history mismatch')
    tables,reports=basis(body,cfg,book,out)
    loc=sites(parent['independent'],body);R=FreeShell(P,tables,loc,fixed);R.options=cfg
    q=np.r_[old,np.zeros(R.count-len(old))]
    grids=[MeasuredShell(R,g) for g in cfg['training']];hold=MeasuredShell(R,cfg['validation'])
    # Carry the actual paid failed material/geometry labels into training even when they were independent before.
    probes=[parent['independent']['k_at']]+parent['independent']['ball_pair'][:2]
    y,pp,_,_,be=parent['independent']['metric_peak'];probes.append(['bridge',y,pp-be])
    for grid in grids:
        for kind,y,p in probes:
            if kind!='bridge':continue
            on=(grid.kind=='bridge')&(abs(grid.x-y)<1e-10)&(abs((grid.a-p+np.pi)%(2*np.pi)-np.pi)<1e-10)
            if not np.any(on):
                grid.kind=np.r_[grid.kind,np.repeat(kind,1)];grid.x=np.r_[grid.x,y];grid.a=np.r_[grid.a,p]
            grid.u=np.unique(np.r_[grid.u,y])
        grid.mobile=np.isin(grid.kind,['disk','bridge'])
    phase=np.pi*np.asarray(cfg['phases']);indphase=np.pi*np.asarray(cfg['validation_phases'])
    doc=dict(parent_steps=inherited,original_target=target,original_descriptor=desc,parent_controls=old.tolist(),
             parent_independent=parent['independent'],slopes=reports,compact_fields=loc,history=[],accepted=0,qualified=False,continuous_qualification=False)
    def cp():
        doc.update(controls=q.tolist(),calls=book.counts,exclusive_ns=book.ns);save(out/'summary.json',doc)
    cp()
    def read(x,g,ph,der=False):
        key=(x.tobytes(),id(g),tuple(ph),der)
        if key in book.cached:return book.cached[key]
        def one():
            v,rows=measure(g,x,fixed,ph,cfg,der);orig=v['registered_lower_over_sampled_D'];H=hard(R,x);D=v['D']
            height=H['hard_registered_absolute_lower'];v['stiff_ports']=H;v['original_swept_registered_over_sampled_D']=orig
            if height/D>orig:
                v['registered_lower_over_sampled_D']=height/D
                if der:
                    Y=g.evaluate(x)[:,0];ds,i,j=farthest(Y);_,J=g.evaluate(x,ids=[i,j],der=True)
                    dD=(Y[i]-Y[j])@(J[0,0]-J[1,0])/np.sqrt(ds);dH=np.zeros(len(x))
                    a,b=R.a,R.b;ang=x[0];z=a*a+b*b+2*a*b*np.cos(ang)
                    if H['proper_lower']<=H['improper_lower']:
                        dH[0]=2*a*b*(np.cos(ang)/np.sqrt(z)+a*b*np.sin(ang)**2/z**1.5)
                    elif H['improper_lower']<b:dH[3]=1.
                    rows=[r for r in rows if r[0]!='material']+[('material',1-height/(.3*D),-dH/(.3*D)+height*dD/(.3*D**2))]
            ch,rr=extremal(g,x,ph,D,cfg,der);v['shared_chord']=ch
            return v,rows+rr
        z=book.call('full fixed Gram, principal curvature, both ordered normal balls, rigid registration and two-time chords',one)
        if len(book.cached)>20:book.cached.clear()
        book.cached[key]=z;return z
    def score(v,w):
        return np.dot(w,[v['eta'],max(0.,v['k_tau']-1),max(0.,-v['all_angle_squared_ball_min'])/(.1*v['D'])**2,
                    max(0.,1-v['registered_lower_over_sampled_D']/.3),max(0.,v['shared_chord']['peak'])])
    for e in range(cfg['iterations']):
        if time.monotonic()-book.origin>cfg['seconds']-cfg['reserve']:break
        w=np.array(cfg['objectives'][e%len(cfg['objectives'])]);cur=[read(q,g,phase,True) for g in grids]
        baseline=[score(v,w) for v,_ in cur];directions,info=book.call('full spatial and oblique-middle-line physical proposals',
            lambda:proposals(q,R,[r for _,r in cur],w))
        force,fd=book.call('two-grid round-background trace and force plus its exact affine scalar quartic',lambda:force_step(R,q,cfg['force_grids'],cfg))
        directions.insert(0 if e%3==0 else 1,force);info['round_force']=fd
        rec=dict(base=[v for v,_ in cur],model=info,trials=[]);doc['history'].append(rec);ok=False
        for method,d in directions:
            for scale in cfg['steps']:
                x=q+scale*d
                if np.max(abs(x-q))<1e-12:continue
                try:vals=[read(x,g,phase)[0] for g in grids]
                except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
                    rec['trials'].append(dict(method=method,scale=scale,exception=repr(ex)));continue
                after=[score(v,w) for v in vals]
                ok=bool(all(a<b-1e-6 for a,b in zip(after,baseline)) and all(v['duplicates']==0 for v in vals)
                        and all(v['eta']<=a[0]['eta']+.015 for v,a in zip(vals,cur)))
                rec['trials'].append(dict(method=method,scale=scale,actual=vals,score=after,accepted=ok))
                if ok:q=x;doc['accepted']+=1;rec['accepted_controls']=q.tolist();break
            if ok:break
        cp();print('OBLIQUE_ROTOR_STEP',e,ok,[(v['eta'],v['k_tau'],v['all_angle_squared_ball_min']) for v,_ in cur],flush=True)
        if not ok:break
    v=read(q,hold,indphase)[0];doc['independent']=v;doc['seams']=book.call('all hard two-derivative interface fields',lambda:weld(R,q))
    n,k,off=cfg['force_holdout'];doc['independent_round_force']=book.call('actual independent terminal trace and force on the same fixed profile',
        lambda:trace_force(R,q,(np.arange(n)+off)/(n+1),2*np.pi*(np.arange(k)+off)/k))
    for i,ph in enumerate((0.,np.pi/2,np.pi)):
        book.call('export the complete changed body at this phase',lambda i=i,ph=ph:write_mesh(out/('phase-'+str(i)+'.ply'),hold,q,ph))
    cp();print('OBLIQUE_ROTOR_FINAL',target,inherited,doc['accepted'],sum(book.counts.values()),sum(book.ns.values()),
               {k:v[k] for k in ('eta','D','k_tau','k_at','all_angle_squared_ball_min','ball_pair','registered_lower_over_sampled_D')},
               v['shared_chord']['witnesses'][0],doc['seams'],flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for n in ['parent','config','output']:ap.add_argument('--'+n,type=Path,required=True)
    calculate(ap.parse_args())
