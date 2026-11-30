"""Fit the circumference-protected R937 material by alternating true positive coordinate maps and full Cartesian updates."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import raw,put,sha,aid
from r935_circumference_protected_reference_on_the_true_open_wings import fixed_pair
from r935_contact_and_curvature_steps_on_the_circumference_reference import actual_added_candidates
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_true_core_Gram_and_complete_closed_shell_observations import Observations
from r935_postregistered_shell_and_clamped_spatial_jets import Shell,globals_at,perturb,bound,snapshot
from r935_true_point_polar_correction_and_full_step_gram_bounds import Grid,choose_centers,conditioned_widths,bundle,damped
from r935_public_whole_step_in_the_fixed_final_material import geometric as base_geometry,physical_ok as base_physical_ok
from r935_closed_r937_core_and_two_true_wings import assembly
from r935_positive_local_material_surgery_at_observed_metric_peaks import Registered,build,ring_at
from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate

FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


class Added:
    def __init__(self,parent,names,q):
        self.parent=parent;self.book=parent.book;self.base=parent.base;self.names=tuple(names);self.q=np.asarray(q,float)
        if len(names)!=len(q) or not np.isfinite(self.q).all():raise ValueError('bad new Cartesian controls')
        self._tag=['actual registered spatial step',parent.tag(),sha(raw([names,list(map(float,q))]))]
    def tag(self):return self._tag
    def original(self,*a):return self.parent.original(*a)
    def added_displacement(self):
        return self.parent.added_displacement()+sum(abs(x)*bound(l) for l,x in zip(self.names,self.q,strict=True))
    def orbit(self,y,p,beta):
        y,p=np.broadcast_arrays(np.asarray(y,float),np.asarray(p,float))
        def live():
            S=self.parent.orbit(y,p,beta)['six']
            A=S+rotate(perturb(self.names,self.q,y,p+beta),beta)
            return dict(six=A)
        return self.book.unit('R935 new whole surface after material and spatial steps',[self.tag(),aid(y),aid(p),beta],live)


def geometric(S,obs,phases):
    results=base_geometry(S,obs,phases)
    for o,result in zip(obs,results,strict=True):
        count=0
        for beta,phase in zip(phases,result['phases'],strict=True):
            def check():
                a=assembly(S,o.y,o.p,beta,max(4,o.order+3));v=a['V'][:,0]
                if not np.isfinite(v).all():raise ValueError('nonfinite complete vertex set')
                # The one waist row and the circular cap seams are shared by the incident faces.
                _,inv,m=np.unique(v,axis=0,return_inverse=True,return_counts=True)
                ids=np.flatnonzero(m>1)
                return dict(count=int(np.sum(m[ids]-1)),
                            pairs=[np.flatnonzero(inv==k).tolist() for k in ids[:10]])
            matches=S.book.unit('exact coincidences at distinct welded sampling vertices',
                                [S.tag(),aid(o.y),aid(o.p),o.order,beta],check)
            phase['coincident_vertex_witness']=matches;count+=matches['count']
        result['unidentified_vertex_coincidences']=count
    return results


def physical_ok(after,before):
    return base_physical_ok(after,before) and all(z['unidentified_vertex_coincidences']==0 for z in after)


def rows(G):
    z=G.B@G.B.swapaxes(1,2);z[:,0,0]-=1.;z[:,1,1]-=1.
    return np.stack((z[:,0,0],np.sqrt(2.)*z[:,0,1],z[:,1,1]),axis=-1).ravel()


def criteria(reports):
    return max(z['eta'] for z in reports),max(z['linewidth'] for z in reports)


def improve(new,old):
    a,b=criteria(new);c,d=criteria(old)
    tol=1.e-12*max(1.,c)
    return a<c-tol or (abs(a-c)<=tol and b<d-1.e-12*max(1.,d))


def observed(book,lev,old_y,old_p):
    out=[Observations(book,lev,flag) for flag in (False,True)]
    for i,o in enumerate(out):
        if i:continue
        # Old holdout points become training data. A different grid and different phases are retained for validation.
        o.y=np.unique(np.r_[o.y,old_y]);o.p=np.unique(np.r_[o.p,old_p])
        h=np.diff(o.y);o.wy=np.r_[h[0],h[:-1]+h[1:],h[-1]]/2
        o.id=['true points from the completed R935 run',o.id,aid(o.y),aid(o.p)]
    return out


def proposals(grids,lev):
    points=[]
    for g in grids:
        C=g.B@g.B.swapaxes(1,2);ev=np.linalg.eigvalsh(C)
        peak=np.max(abs(ev-1),axis=1)
        for j in np.argsort(peak)[::-1][:min(len(peak),300)]:
            if 1e-12<g.y[j]<1.-1e-12:points.append((float(peak[j]),g,int(j),C[j]))
    points.sort(key=lambda z:-z[0])
    for wy,wa in lev['support_widths']:
        for fraction in lev['map_fractions']:
            ps=[];rs=[]
            for _,g,i,c in points:
                y,p=float(g.y[i]),float(g.p[i]);rw=min(wy,.92*y,.92*(1.-y))
                if len(ps)<lev['centers'] and not any(
                         abs(y-q['center'][0])<rw+q['radii'][0] and
                         abs(np.arctan2(np.sin(p-q['center'][1]),np.cos(p-q['center'][1])))<wa+q['radii'][1] for q in ps):
                    ps.append(build((y,p),g.L[i],c,(wy,wa),fraction))
                if len(rs)<lev['rings'] and not any(abs(y-q['y'])<rw+q['width'] for q in rs):
                    row=i//g.shape[1];raws=g.actual.reshape(*g.shape,2,3)[row]
                    mean=np.einsum('j,jik,jlk->il',g.angular_weights,raws,raws)
                    rs.append(ring_at(y,wy,mean,g.L[i]@g.L[i].T,fraction))
                if len(rs)>=lev['rings'] and len(ps)>=lev['centers']:break
            for kind,items in [('patch',ps),('ring',rs)]:
                if not items:continue
                yield kind+'-single',items[:1]
                if len(items)>1:yield kind+'-batch',items


def spatial(S,G,obs,phases,lev,cfg,book,out,level,iteration,geometry):
    cut,polar,witness=choose_centers(G,lev['spatial_centers'],*lev['support_widths'][0])
    names=list(dict.fromkeys([*globals_at(*lev['global_modes']),*cut]));idx={l:i for i,l in enumerate(names)}
    B=np.concatenate([g.B for g in G]);blocks=[g.collect(names) for g in G]
    U=np.concatenate(blocks);nominal=np.array([.022 if l[0]=='global' else .11 for l in names])
    w=conditioned_widths(U,nominal,.65);least,s,J,r=damped(B,U,w)
    np.savez_compressed(out/('true-spatial-operator-%d-%d.npz'%(level,iteration)),J=J,singular_values=s,rows=r)
    checks=[]
    for seed in cfg['direction_seeds']:
        z=np.random.default_rng(seed).normal(size=len(names));z*=w/max(1.,np.linalg.norm(z));eps=cfg['fd_step']
        pm=[np.concatenate([rows(Grid(Added(S,names,sign*eps*z),o,phases)) for o in obs]) for sign in (1,-1)]
        v=(pm[0]-pm[1])/(2*eps);checks.append(float(np.linalg.norm(v-J@z)/max(1.,np.linalg.norm(v))))
    op=dict(names=names,spectrum=s.tolist(),signed_relative=checks,point_centers=witness,shape=J.shape)
    if max(checks)>cfg['jacobian_tolerance']:return [],op
    end=time.monotonic()+lev['cut_seconds']
    pred,h=bundle(B,U,w,lev['cut_iterations'],24,1e-8,lambda:time.monotonic()>end)
    if lev['normal_centers']>0:
        clock_limit=time.monotonic()+lev['contact_seconds']
        try:
            extra,contact=actual_added_candidates(S,G,names,w,B,U,witness,geometry,lev,lambda:time.monotonic()>clock_limit)
            pred.extend(extra);op['physical_convex_constraints']=contact
        except FAIL as exc:
            op['physical_convex_constraints_error']=str(exc)
    pp=np.zeros(len(names))
    for l,v in zip(cut,polar,strict=True):pp[idx[l]]=v
    op['cut_history']=h;pred.extend([(least,'true-damped-least-squares'),(pp,'true-point-polar')])
    cand=[];original=[g.report() for g in G]
    for vec,kind in pred:
        if not np.any(vec):continue
        for f in cfg['spatial_fractions']:
            x=f*vec
            after=[g.report(g.B+np.einsum('nijk,k->nij',block,x,optimize=True))
                   for g,block in zip(G,blocks,strict=True)]
            if improve(after,original):cand.append((criteria(after),kind,names,x))
    cand.sort(key=lambda a:a[0])
    selected=[];kinds=set()
    for item in cand:
        if item[1] not in kinds:selected.append(item);kinds.add(item[1])
    for item in cand:
        if len(selected)>=lev['spatial_shortlist']:break
        if not any(rec is item for rec in selected):selected.append(item)
    return selected,op


def run(cfg):
    out=Path(cfg['output']);out.mkdir(exist_ok=True,parents=True)
    book=PublicRun(cfg['seconds'],cfg['cache_mb']);ops=[]
    yy,pp=np.asarray(cfg['previously_observed_material_points'],float).T
    st=dict(provenance=cfg['previous_run'],history=ops,
            stages=[],operators=[],candidates=[],work=None,continuous_fixed_metric_established=False)
    def save():put(out/'summary.json',st)
    def save_stage(z):st['stages'].append(z);save()
    try:
        W,F=fixed_pair(book,cfg);S=Shell(W,[],[])
        st.update(frozen_sha256=sha(raw(F.desc)),frozen=F.desc,initial_physical_shape=W.desc)
        check=F.reference(yy)
        other=2*np.pi*(np.arange(193)+.5)/193
        other_speed=np.linalg.norm(F.raw(yy[:,None],other[None,:])[...,2,:],axis=-1)
        st['old_locations_in_new_material']=[dict(y=t,p=p,material=M.tolist(),radius=r,quadrature_radius=a,
              independent_193_reference_radius=c) for t,p,M,r,a,c in zip(yy,pp,check['M'],
              check['material_radius'],check['raw_quadrature_radius'],other_speed.mean(axis=1),strict=True)]
        save()
        for j,lev in enumerate(cfg['levels']):
            obs=observed(book,lev,yy,pp);physical_grids=[Observations(book,lev,k) for k in (False,True)]
            phases=np.linspace(0,np.pi,lev['phases']).tolist()
            for i in range(lev['iterations']):
                G=[Grid(S,o,phases) for o in obs];before=[g.report() for g in G]
                st['work']=dict(level=j,it=i,actual=before);save()
                physical=geometric(S,physical_grids,phases)
                st['work']['complete_geometry']=physical;save()
                print('measured',j,i,[(r['eta'],r['location'],r['physical_at_worst']) for r in before],flush=True)
                if criteria(before)[0]<=lev['goal']:break
                def inspect(T,record,scheduled):
                    try:
                        a=[Grid(T,o,phases).report() for o in obs]
                        info=dict(step=record['method'],parameters=record,actual=a,metric_improved=improve(a,before))
                        st['candidates'].append(info)
                        if info['metric_improved']:scheduled.append((criteria(a),T,record,info))
                    except FAIL as e:st['candidates'].append(dict(step=record['method'],unresolved=str(e)))
                scheduled=[]
                # Evaluate the untruncated spatial operator at each center, even if a map alone would move the peak.
                proposals3,op=spatial(S,G,obs,phases,lev,cfg,book,out,j,i,physical)
                st['operators'].append(op);save()
                for score,method,names,x in proposals3:
                    inspect(Added(S,names,x),dict(method=method,names=names,coeff=x.tolist()),scheduled)
                for kind,ds in proposals(G,lev):
                    inspect(Registered(S,ds),dict(method=kind,maps=ds),scheduled)
                save();scheduled.sort(key=lambda a:a[0]);accepted=False
                queue=[];kinds=set()
                for item in scheduled:
                    method=item[2]['method']
                    if method not in kinds:queue.append(item);kinds.add(method)
                for item in scheduled:
                    if len(queue)>=lev['replay']:break
                    if not any(a is item for a in queue):queue.append(item)
                for _,T,d,info in queue:
                    try:
                        geom=geometric(T,physical_grids,phases)
                        info['geometry']=geom;info['physical_passed']=physical_ok(geom,physical)
                    except FAIL as ex:info['geometry_error']=str(ex);info['physical_passed']=False
                    if not info['physical_passed']:
                        print('rejected',j,i,d['method'],info.get('geometry_error') or
                              [(a['max_violation'],a['max_seam'],a['unidentified_vertex_coincidences']) for a in info['geometry']],flush=True)
                    if info['physical_passed']:
                        ops.append(d);S=T;accepted=True
                        print('accepted',j,i,d['method'],criteria(info['actual']),flush=True);break
                save()
                if not accepted:break
            hold=Observations(book,dict(lev,ind=lev['holdout']),True)
            # This untouched material/time grid never enters proposal selection.
            extra=np.linspace(0.,np.pi,2*lev['phases']+1).tolist();grids=[];geom=[]
            for k,(o,p) in enumerate([*( (o,phases) for o in obs), (hold,extra)]):
                g=Grid(S,o,p);grids.append(g.report())
                geom+=geometric(S,[physical_grids[k] if k<2 else hold],p)
                np.savez_compressed(out/('true-grams-%d-%d.npz'%(j,k)),y=g.y,angle=g.p,
                    spatial=g.actual@g.actual.swapaxes(1,2),fixed=g.L@g.L.swapaxes(1,2))
            save_stage(dict(level=j,full_registered_grams=grids,full_geometry=geom,holdout=hold.id,
                            holdout_used_for_steps=False,target=st['frozen_sha256']))
            print('level',j,'peaks',[(v['eta'],v['location']) for v in grids],flush=True)
            st['frames']=write_meshes(S,physical_grids[1],phases,out,snapshot);save()
        st['status']='scheduled finite search complete'
    except Budget as e:st['status']='public budget at '+str(e)
    except FAIL as e:st['status']='unresolved '+str(e)
    finally:
        st['costs']=dict(book.work);st['calls']=dict(book.calls);save()
        print(st['status'],'accepted_count',len(ops),'archive_summary',hashlib.sha256((out/'summary.json').read_bytes()).hexdigest())


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--config',type=Path,required=True)
    args=ap.parse_args();run(json.loads(args.config.read_bytes()))
