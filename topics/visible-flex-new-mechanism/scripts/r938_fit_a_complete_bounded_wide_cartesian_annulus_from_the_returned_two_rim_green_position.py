"""Fit the stored all-frequency wide Green world as a whole Cartesian annulus with verified graph and radius."""
import argparse,hashlib,json,time,traceback
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import ctx
import r938_fit_the_actual_wide_sphere_to_its_repaired_metric_by_full_ball_diffeomorphisms_fixing_both_donors as parent
import r938_recover_one_cartesian_green_position_from_all_primary_fields_of_the_two_wide_hard_rims as harmonic
import r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants as bounded
import r938_fit_full_cartesian_wide_harmonics_by_both_moving_normal_contacts_and_a_global_graph_budget as opt
fit=parent.fit;sphere=parent.sphere
def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='enter',old_green_integrations=0,old_spatial_directions=0,old_world_amplitudes=0,stages=[],initial_seeds=[])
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

    try:
        ctx.prec=144;save();paid=read('green','summary');state=read('green','position')
        metric=read('new_metric','selected');prior=read('new_metric','summary');edge=read('chart','definition')
        if (paid['status']!='complete' or paid['green_position']!=cfg['green']['position'] or
            paid['source']['metric']!=cfg['new_metric']['selected'] or paid['selected']!=cfg['green']['protected_position'] or
            prior['metric']!=paid['source']['metric'] or metric['Fourier_rims']!=cfg['chart']['definition']):
            raise ValueError('Stored position or frozen meridian differs from the source')
        H=read('ambient','summary')['regime'];Rq=F(H['radius']);R=float(Rq);b=R/5
        hard,_,finite=parent.endpoints(edge,H['pole_height'],o['boundary_samples'])
        ref=harmonic.Metric(metric,prior);raw=bounded.reconstruct(state,metric['length'],edge)
        space=opt.Basis(raw,o['free_knot_indices'],o['free_frequency'])
        c=np.zeros(len(space.terms));lam=float(F(o['flow_lambda']))
        tables=[bounded.TrigTable(n,len(raw.modes)) for n in o['certificate_angles']]
        def certify(Y):
            check=[]
            for tab in tables:
                p=bounded.proof(Y,tab,lam,Rq);check.append(p)
                if p['graph'] and p['within_ball']:break
            return check
        layout=[]
        full=[False,False,True]
        for i,(nx,nu,s,t) in enumerate(o['grids']):
            x=np.unique(np.r_[0.,1.,(np.arange(nx)+s)/nx])
            span=2*np.pi if full[i] else np.pi/2
            u=(np.arange(nu)+t)*span/nu
            if not full[i]:u=np.unique(np.r_[0,np.pi/2,u])
            layout.append((x,u,parent.model(metric,prior,x)))
        def geometry(Y,which):
            gs=[]
            for i in which:
                x,u,abc=layout[i];X=Y.field(x,u)
                g=fit.geometry(X,*abc,hard,b)
                p=g['X'][0];T,U=g['X'][1:3]
                az=np.cross(p,U)[:,2];j=fit.dot(np.cross(U,T),p*[1,1,lam])
                g['az']=float(az.min());g['transverse']=float(j.min());g['rad']=float(sphere.norm(p).max())
                gs.append(g)
            return gs
        def summary(g):
            return dict(**fit.summary(g),azimuth_numerator=g['az'],transverse_flow_numerator=g['transverse'])
        def value(gs):
            vals=np.array([max(g['metric'].max() for g in gs),max(g['curvature'].max() for g in gs)*b,
                 max(max(w[-1] for w in g['phase'])-1 for g in gs),*[max(q['penetration'] for g in gs for q in g['balls'] if q['sign']==s)/o['ball_scale'] for s in (-1,1)],
                 max(0.,max(g['rad'] for g in gs)-R+o['radius_margin'])/o['radius_scale'],
                 max(0.,o['graph_margin']-min(min(g['transverse'],g['az']) for g in gs))/o['graph_margin']])
            return vals
        def certificate_pass(certificate):return certificate[-1]['graph'] and certificate[-1]['within_ball']
        doc.update(parent_Green=cfg['green']['position'],existing_protected_field=cfg['green']['protected_position'],
            fixed_metric=cfg['new_metric']['selected'],finite_rim_bounds=finite,pole_height=H['pole_height'],
            radius=str(Rq),L=metric['length'],open_controls=len(c),full_angle_grid=list(o['grids'][-1]));save()
        baseline=geometry(raw,[0,1]);r0=value(baseline);sc=np.maximum(r0,o['score_floors']);ww=np.asarray(o['score_weights'])
        best=None;selected_cert=None
        for dz in o['inward_initial']:
            z=c.copy()
            for j,(d,k,i) in enumerate(space.terms):
                if d==2 and k==0:z[j]=-dz
            Y=space.field(z);gs=geometry(Y,[0,1]);vals=value(gs)
            doc['initial_seeds'].append(dict(z_change=dz,measured=vals.tolist(),charts=[summary(g) for g in gs]))
            check=certify(Y);doc['initial_seeds'][-1]['all_cells']=check;save()
            score=float(ww@(vals/sc));valid=certificate_pass(check)
            # A true global graph inside the old ball is preferred to
            # any graph with an unresolved determinant or global radius.
            key=(not valid,score)
            if best is None or key<best[0]:best=(key,z,Y,gs,check)
        _,c,Y,gs,selected_cert=best
        def store_state():
            path=out/'complete-canonical-wide-cartesian-annulus.npz'
            np.savez_compressed(path,x=Y.x,L=metric['length'],nodes=Y.nodes,original_profile=cfg['new_metric']['selected']['sha256'],
                parent_green=cfg['green']['position']['sha256'],free_controls=c,radial_indices=o['free_knot_indices'],frequencies=o['free_frequency'])
            with path.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
            doc['selected']=dict(name=path.name,bytes=path.stat().st_size,sha256=sha)
            doc['global_certificate']=selected_cert;save()
        store_state()
        for it in range(o['new_steps']):
            systems=[opt.active(g,*layout[i][:2],hard,R,b,lam,space,o) for i,g in enumerate(gs)]
            direction,diag=opt.choose(systems,o);v0=value(gs);initial=float(ww@(v0/sc))
            row=dict(stage=it,solve=diag,direction=dump('direct-wide-harmonic-direction-%d.json'%it,direction.tolist()),trials=[],accepted=0)
            doc['stages'].append(row);candidates=[]
            for delta in o['fractions']:
                v=c+delta*direction;Z=space.field(v)
                try:g=geometry(Z,[0,1]);r=value(g)
                except (ValueError,np.linalg.LinAlgError) as err:
                    row['trials'].append(dict(fraction=delta,error=str(err)));save();continue
                score=float(ww@(r/sc));row['trials'].append(dict(fraction=delta,score=score,peaks=r.tolist(),charts=[summary(t) for t in g]));save()
                if score<initial-o['gain'] and np.all(r[:5]<=np.maximum(o['score_floors'][:5],v0[:5])*o['trial_slack']):
                    candidates.append((score,v,Z,g,delta,len(row['trials'])-1))
            chosen=None;current=certificate_pass(selected_cert)
            for score,v,Z,g,delta,j in sorted(candidates,key=lambda z:z[0]):
                check=certify(Z);row['trials'][j]['all_cells']=check;save()
                if certificate_pass(check):
                    chosen=(v,Z,g,check,delta);break
                if not current and chosen is None:chosen=(v,Z,g,check,delta)
            if chosen is None:break
            c,Y,gs,selected_cert,delta=chosen;row['accepted']=delta;store_state()
        doc['held']=[]
        for i,g in enumerate(geometry(Y,[0,1,2])):
            x,u,p=layout[i];X=Y.field(x,u)
            obj=parent.save_npz(out,'physical-canonical-wide-harmonic-grid-%d.npz'%i,x=x,u=u,X=X,A=p[0],Q=p[1],K=p[2])
            doc['held'].append(dict(file=obj,read=summary(g)));save()
        u=layout[-1][1];doc['full_rim_six_errors']=[]
        for i,k in enumerate(('original_left','original_right')):
            c0=edge[k];m=np.arange(c0.shape[1]);wave=np.exp(1j*np.outer(m,u))
            true=np.stack([((c0[a]*(1j*m[:,None])**j).T@wave).T.real for a,j in bounded.ORD])
            dg=Y.field(np.array([float(i)]),u)[:,0]-true
            doc['full_rim_six_errors'].append(sphere.norm(dg).max(axis=1).tolist())
        doc.update(status='complete',scope='The primary knots and dyadic radial jets define one canonical C2 finite angular surface. Global radius and both determinants are certified only where the reported integer/interval checks are strictly positive. The fixed rim data are the archived complete Fourier traces. The analytic rims have independent accuracy requirements. Sampled contacts include the two hard sets and extra reflected copies; continuous reach, joined hard compatibility and true target accuracy remain open.');save()
    except Exception as err:
        doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
