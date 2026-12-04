"""Reconstruct the entire two-rim Green field and compare genuine spatial changes on the same wide surface."""
import argparse,hashlib,json,time,traceback
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import ctx
import r938_fit_the_actual_wide_sphere_to_its_repaired_metric_by_full_ball_diffeomorphisms_fixing_both_donors as parent
import r938_compose_the_registered_ambient_ball_steps_on_the_actual_wide_world_at_new_spatial_labels as moving
import r938_recover_one_cartesian_green_position_from_all_primary_fields_of_the_two_wide_hard_rims as harmonic
import r938_project_the_two_rim_green_field_and_its_full_metric_laplacian_onto_wide_spatial_diffeomorphisms as shoot
sphere=parent.sphere;fit=parent.fit

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='enter',old_spatial_lps=0,old_profile_solves=0,old_trials=0,stages=[],green=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;f=out/'partial.tmp';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    def read(group,key):
        p=cfg[group][key];f=a.input/group/p['name'];s=f.read_bytes()
        if len(s)!=p['bytes'] or hashlib.sha256(s).hexdigest()!=p['sha256']:raise ValueError('Changed input '+key)
        if f.suffix=='.json':return json.loads(s)
        with np.load(f,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def dump(name,state):
        f=out/name;f.write_text(json.dumps(state,separators=(',',':'),allow_nan=False)+'\n')
        v=f.read_bytes();return dict(name=name,bytes=len(v),sha256=hashlib.sha256(v).hexdigest())
    def codecfg(name):
        pin=cfg[name];f=Path(__file__).resolve().parents[1]/pin['path'];s=f.read_bytes()
        if hashlib.sha256(s).hexdigest()!=pin['sha256']:raise ValueError('Different historical basis definition')
        return json.loads(s)

    try:
        ctx.prec=144;save()
        paid=read('flow','summary');st=read('flow','selected');orig=read('ambient','selected')
        metric=read('new_metric','selected');proof=read('new_metric','summary');edge=read('chart','definition');base=read('ambient','summary')
        if (paid['status']!='complete' or st['parent']!=cfg['ambient']['selected'] or st['metric']!=cfg['new_metric']['selected']
            or paid['retained_controls']!=cfg['flow']['selected'] or orig['metric']!=st['metric']
            or proof['metric']!=st['metric'] or metric['Fourier_rims']!=cfg['chart']['definition']):
            raise ValueError('Previous physical flow or two-ended metric changed')
        keyed=[read('flow',key) for key in ('coarse','fine','third')]
        if [v['file'] for v in paid['held']]!=[cfg['flow'][k] for k in ('coarse','fine','third')]:raise ValueError('Wrong inherited body grids')
        H=base['regime']['pole_height'];Rq=F(base['regime']['radius']);R=float(Rq);b=R/5
        hard,oldguard,directed=parent.endpoints(edge,H,o['boundary_samples'])
        # Unit-speed meridians bound the analytic disk by .485628 about its
        # pole; the whole true protected waist/shoulder has |z|<.312.
        guards=[max(.3125,directed[0]+.0001),max(.4862,directed[1]+.0001)]
        if not np.all(np.array(guards)<=oldguard):raise ValueError('Hard source differs from the protected body')
        ref=harmonic.Metric(metric,proof)
        refs=lambda x:parent.model(metric,proof,x)
        obj,z=moving.restore_world(codecfg('original_config'),codecfg('basis_config'),read,lambda x:np.sqrt(ref.Q(x)))
        previous=[(moving.BallStep(k['controls'],k['coefficients'],R),k.get('repeats',1)) for k in orig['stages']+st['stages']]
        def restore(x,u,w):
            X=obj.fields(x,u,z,w)[0]
            for step,repeat in previous:
                for _ in range(repeat):X=step(X)
            return X
        spots=paid['peak_searches']
        def neighborhood(n,lower,upper,peaks,width):
            baseline=np.linspace(lower,upper,n)
            return np.unique(np.clip(np.r_[baseline,*[v+width*np.array([-1,-.42,-.14,0,.14,.42,1]) for v in peaks]],lower,upper))
        x=neighborhood(o['peak_mesh'][0],0,1,[v['site'][0] for v in spots],.018)
        u=neighborhood(o['peak_mesh'][1],0,np.pi/2,[v['site'][1] for v in spots],.055)
        fresh=dict(x=x,u=u)
        for w in ('world','material'):fresh[w]=restore(x,u,w=='world')
        data=keyed+[fresh];rs=[refs(i['x']) for i in data]
        gs=parent.metrics(data,rs,hard,b)
        where=[]
        for i,p in enumerate(spots):
            name=p['chart'];g=gs[6+int(name=='world')];xi,ui=p['site']
            j=int(np.flatnonzero(x==xi)[0])*len(u)+int(np.flatnonzero(u==ui)[0])
            val=float(g['curvature'][j]);P=g['X'][0,j];disk=float(sphere.norm(P-[0,0,H]))
            if abs(val-p['sampled_max'])>2e-7:raise ValueError('Previous continuous curvature location was not recovered')
            where.append(dict(chart=name,site=p['site'],physical_point=P.tolist(),curvature=val,normal=g['N'][j].tolist(),
                distance_to_pole=disk,previous_guards=oldguard,new_guards=guards,movable_outside_new_guards=bool(abs(P[2])>guards[0] and disk>guards[1])))
        doc.update(source=dict(world=cfg['flow']['selected'],metric=st['metric'],original_rims=cfg['chart']['definition']),
            fixed_guards=guards,finite_rim_directed_bounds=directed,peak_locations=where,initial=[fit.summary(g) for g in gs],stages=[]);save()
        levels=[]
        for num,order in o['green_resolutions']:
            G=harmonic.ClampedGreen(ref,edge['original_left'],edge['original_right'],num,order)
            report=dict(G.info);levels.append(G)
            # Both design and necessary curvatures. The more permissive budget with
            # the actual pole distance applies to any closed carrier with these poles.
            v,w=np.polynomial.legendre.leggauss(order);kn=(G.x[:-1,None]+np.diff(G.x)[:,None]*(1+v)/2).ravel()
            weights=(np.diff(G.x)[:,None]*w/2).ravel();A,Q,K=refs(kn)
            report['trace_budget']={key:float(2*np.pi*ref.L*np.sum(weights*np.sqrt(A*Q)*(B+K/B)**2))
                for key,B in [('design',5/R),('fixed_poles',5/H)]}
            report['angular_end_checks']=[]
            for i,k in enumerate(('original_left','original_right')):
                raw=edge[k];m=np.arange(raw.shape[1]);wave=np.exp(1j*np.outer(m,u));val=G.field(np.array([float(i)]),u)[:,0]
                other=np.stack([((raw[d]*(1j*m[:,None])**a).T@wave).T.real for d,a in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
                report['angular_end_checks'].append(np.max(sphere.norm(val-other),axis=1).tolist())
            report['raw_data']=[]
            for d,p in zip((keyed[0],fresh),(rs[0],rs[3]),strict=True):
                Y=G.field(d['x'],d['u'])
                rawarea=sphere.norm(np.cross(Y[1],Y[2]))
                r=dict(area_min=float(rawarea.min()),maximum_origin=float(sphere.norm(Y[0]).max()))
                if r['area_min']>1e-10:
                    try:r['geometry']=fit.summary(fit.geometry(Y,*p,hard,b))
                    except (np.linalg.LinAlgError,ValueError) as err:r['unresolved_tangent_spectrum']=str(err)
                r['parent_vs_green_rms']=shoot.compare(d['material'],Y,ref,d['x'],d['u'])
                report['raw_data'].append(r)
            diagfield=dump('entire-wide-harmonic-forcing-%d.json'%num,report.pop('per_mode'))
            report['mode_energies']=diagfield
            doc['green'].append(report);save()
        coarse,deep=levels
        diff=coarse.field(x,u)-deep.field(x,u)
        doc['independent_green_six_jet_change']=np.amax(sphere.norm(diff),axis=(1,2)).tolist()
        # Archive the single real/imaginary Bernstein position defining the
        # selected fine transform at arbitrary subsequent material arguments.
        doc['green_position']=parent.save_npz(out,'all-frequency-clamped-wide-green-position.npz',
               x=deep.x,L=np.array(ref.L),modes=deep.modes,real=deep.re.c,imag=deep.im.c)
        targets=[deep.field(v['x'],v['u']) for v in data];extras=[]
        initial=parent.merit(gs,b,o);scale=np.maximum(o['objective_floor'],initial)
        def objective(ds,gs):
            p=parent.merit(gs,b,o)
            norms=np.array([shoot.compare(d['material'],Y,ref,d['x'],d['u']) for d,Y in zip(ds,targets,strict=True)])
            return p,norms.max(axis=0)
        _,green0=objective(data,gs);green0=np.maximum(.02,green0)
        def score(p,g):return float(np.asarray(o['objective_weights'])@(p/scale)+np.asarray(o['green_acceptance_weights'])@(g/green0))
        def keep():
            doc['selected']=dump('green-projected-wide-physical-controls.json',dict(parent=cfg['flow']['selected'],
                metric=st['metric'],forcing_position=doc['green_position'],stages=extras))
            save()
        keep()
        for it in range(o['green_stages']):
            work=[gs[j] for j in (0,1,6,7)];p0,g0=objective(data,gs);best=score(p0,g0);better=None
            controls=sphere.candidates(work,o,R,H,guards)
            grids=[(data[j]['material'],targets[j],data[j]['x'],data[j]['u'],ref) for j in (0,3)]
            direction,diag=shoot.projection(work,grids,controls,R,b,o)
            size,_=sphere.cap_size(controls,direction,Rq,H,guards);vec=direction*size
            cert=sphere.certificate(controls,vec,Rq,H,guards)
            if not cert['passed']:raise ArithmeticError('Ball-map certificate failed')
            plan=dict(controls=controls,coefficients=vec.tolist(),certificate=cert);step=moving.BallStep(controls,vec,R)
            row=dict(stage=it,least_squares=diag,scale=size,generator=dump('green-wide-generator-%d.json'%it,plan),trials=[],selected=0)
            doc['stages'].append(row);save();updated=data
            for n in range(1,max(o['amplitudes'])+1):
                updated=moving.applied(updated,step)
                if n not in o['amplitudes']:continue
                new=parent.metrics(updated,rs,hard,b)
                p,g=objective(updated,new);cost=score(p,g)
                valid=np.all(p<=np.maximum(o['objective_floor'],p0)*np.array(o['allowed_factors']))
                row['trials'].append(dict(repeats=n,score=cost,peaks=p.tolist(),green_rms=g.tolist(),physical_bounds=bool(valid),
                    charts=[fit.summary(v) for v in new]));save()
                if valid and cost<best-o['improvement']:better=(n,updated,new);best=cost
            if better is None:break
            n,data,gs=better;extras.append(dict(**plan,repeats=n));row['selected']=n;keep()
        doc['held']=[]
        for i,block in enumerate(data):
            doc['held'].append(dict(file=parent.save_npz(out,'green-projected-wide-six-jets-%d.npz'%i,**{k:block[k] for k in ('x','u','world','material')}),
                material=fit.summary(gs[2*i]),world=fit.summary(gs[2*i+1])))
        p,g=objective(data,gs);doc.update(status='complete',retained_peaks=p.tolist(),green_rms=g.tolist(),
            scope='Green forcing, its energy budget and the two finite quadratures are numerical. Each interpolant is a single full finite Cartesian map. The selected spatial world uses only the stated certified ball diffeomorphisms with the entire hard donors fixed; the harmonic field itself is a candidate without an embedding or reach assertion. The eight sampled geometries include the two previously optimized peak points. Continuous curvature and contacts between grid points still need separate bounds.');keep()
    except Exception as err:
        doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
