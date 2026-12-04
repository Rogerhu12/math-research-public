"""Replace the measured end-layer bend and use two true material coordinates on the same wide sphere."""
import argparse,hashlib,json,time,traceback
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import ctx
import r938_fit_the_actual_wide_sphere_to_its_repaired_metric_by_full_ball_diffeomorphisms_fixing_both_donors as parent
import r938_recover_one_cartesian_green_position_from_all_primary_fields_of_the_two_wide_hard_rims as green
import r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants as bound
import r938_pull_the_physical_wide_cartesian_variations_back_to_the_actual_harmonic_latitudes as angular
core=angular.core;body=core.body;fit=parent.fit;sphere=parent.sphere
def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='enter',old_green_integrations=0,old_spatial_directions=0,old_world_amplitudes=0,stages=[],height_trials=[],label_trials=[])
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
        ctx.prec=144;save()
        prev=read('canonical','summary');saved=read('canonical','selected');st=read('green','position')
        edge=read('chart','definition');metric=read('new_metric','selected');pr=read('new_metric','summary')
        if prev['status']!='complete' or prev['selected']!=cfg['canonical']['selected'] or prev['parent_Green']!=cfg['green']['position'] or prev['fixed_metric']!=cfg['new_metric']['selected']:
            raise ValueError('Wrong previous Cartesian annulus')
        if not (prev['global_certificate'][-1]['graph'] and prev['global_certificate'][-1]['within_ball']):raise ValueError('No previous whole world proof')
        L=F(metric['length']);Rq=F(prev['radius']);R=float(Rq);b=R/5;lam=float(F(prev['open_flow_lambda'])) if 'open_flow_lambda' in prev else float(F(o['flow_lambda']))
        hard,_,_=parent.endpoints(edge,prev['pole_height'],o['boundary_samples'])
        ref=green.Metric(metric,pr);raw=bound.reconstruct(st,L,edge)
        basis=body.Basis(raw,saved['radial_indices'],int(saved['frequencies']))
        c=saved['free_controls'].copy();parent_world=basis.field(c)
        if float(np.max(abs(parent_world.nodes-saved['nodes'])))>2e-13:raise ValueError('The five paid physical changes did not replay')
        seed=next(q for q in prev['initial_seeds'] if q['z_change']==o['old_inward'])
        if not seed['all_cells'][-1]['within_ball']:raise ValueError('Wrong former inward height field')
        for i,(d,k,j) in enumerate(basis.terms):
            if d==2 and k==0:c[i]+=o['old_inward']
        clean=basis.field(c);delta0=clean.nodes-parent_world.nodes
        doc['removed_height_primary_sup']=[float(np.max(abs(delta0[:,i]))) for i in range(3)]
        tab=[bound.TrigTable(n,len(raw.modes)) for n in o['certificate_angles']]
        def certify(Y):
            ch=[]
            for t in tab:
                z=bound.proof(Y,t,lam,Rq);ch.append(z)
                if z['graph'] and z['within_ball']:break
            return ch
        def admissible(ch):return ch[-1]['graph'] and ch[-1]['within_ball']
        lay=[]
        for i,(nx,nu,dx,du) in enumerate(o['grids']):
            x=np.unique(np.r_[0,1,(np.arange(nx)+dx)/nx])
            if i==2:u=2*np.pi*(np.arange(nu)+du)/nu
            else:u=np.unique(np.r_[0,np.pi/2,(np.arange(nu)+du)*np.pi/(2*nu)])
            lay.append((x,u,parent.model(metric,pr,x)))
        def measure(Y,i,register=None):
            x,u,p=lay[i];W=register.field(Y) if register else Y.field(x,u)
            g=angular.complete(fit.geometry(W,*p,hard,b),Y,R,lam)
            return g
        def compact(g):
            return dict(**fit.summary(g),azimuth=g['az'],flow=g['transverse'])
        def peak(gs):
            return np.array([max(g['metric'].max() for g in gs),b*max(g['curvature'].max() for g in gs),
                max(max(p[-1] for p in g['phase'])-1 for g in gs),
                *[max(q['penetration'] for g in gs for q in g['balls'] if q['sign']==s)/o['ball_scale'] for s in (-1,1)]])
        def objective(v,scale):return float(np.array(o['weights'])@(v/scale))
        G0=[measure(parent_world,i) for i in (0,1)];base=peak(G0);sc=np.maximum(o['score_floors'],base)
        doc.update(metric=cfg['new_metric']['selected'],previous_shape=cfg['canonical']['selected'],parent_read=[compact(g) for g in G0]);save()
        # Start from the actual accepted physical corrections, with only
        # the known, thin height seed removed. The new vertical freedom
        # is registered on a coarser knot dictionary spanning both ends.
        sm=body.Basis(clean,o['knots'],o['frequency'])
        meshx=np.unique(np.r_[np.linspace(0,1,o['height_grid'][0]),raw.x]);meshu=np.linspace(0,np.pi/2,o['height_grid'][1])
        height,lp=core.smoother_height(clean,sm,(meshx,meshu),R,lam,o)
        doc['height_lp']=lp;doc['height_direction']=dump('wide-convex-physical-height.json',height.tolist());save()
        Y=parent_world;certificate=prev['global_certificate'];gs=G0
        best=objective(base,sc)
        if lp['success']:
            for amp in o['height_fractions']:
                Y1=sm.field(amp*height);g=[measure(Y1,i) for i in (0,1)];v=peak(g);score=objective(v,sc)
                ch=certify(Y1);doc['height_trials'].append(dict(fraction=amp,scores=v.tolist(),objective=score,
                        full_curve=ch,read=[compact(w) for w in g]));save()
                if admissible(ch) and score<best:
                    best=score;Y,certificate,gs=Y1,ch,g;doc['chosen_height']=amp
        neutral=Y;shape=body.Basis(Y,o['knots'],o['frequency']);reg=core.Labels(shape,o['label_modes'])
        cshape=np.zeros(len(shape.terms));cz=np.zeros(2*reg.n)
        def state():
            f=out/'complete-wide-height-and-two-harmonic-labels.npz'
            np.savez_compressed(f,x=Y.x,L=str(L),nodes=Y.nodes,labels=cz,reference=cfg['new_metric']['selected']['sha256'],
                original=cfg['canonical']['selected']['sha256'],shape_controls=cshape,neutral_nodes=neutral.nodes,knots=o['knots'],
                frequency=o['frequency'],label_modes=o['label_modes'],flow_lambda=o['flow_lambda'])
            with f.open('rb') as fd:sha=hashlib.file_digest(fd,'sha256').hexdigest()
            doc.update(selected=dict(name=f.name,bytes=f.stat().st_size,sha256=sha),whole_graph=certificate,label_guard=reg.guard(cz));save()
        state()
        d1,f1=core.harmonic_coordinates(Y,reg,ref,o['ritz'][0][0],o['ritz'][0][1],o['ritz_regularizer'])
        d2,f2=core.harmonic_coordinates(Y,reg,ref,o['ritz'][1][0],o['ritz'][1][1],o['ritz_regularizer'])
        doc.update(ritz_assemblies=[f1,f2],coarse_fine_control_sup=float(max(abs(d1-d2))))
        size=np.sqrt(float(F(reg.guard(d2)['frobenius_squared_upper'])))
        alpha=min(1.,o['label_trust']/max(size,1e-14));best=float(peak(gs)[0]+o['phase_weight']*peak(gs)[2]);registered=None
        for fraction in o['label_fractions']:
            cc=alpha*fraction*d2;proof=reg.guard(cc)
            if not proof['passed']:raise ArithmeticError('Label contraction unavailable')
            rr=[angular.Registered(x,u,shape,reg,cc) for x,u,_ in lay[:2]]
            g=[measure(Y,i,v) for i,v in enumerate(rr)];v=peak(g);cost=float(v[0]+o['phase_weight']*v[2])
            energy=angular.harmonic_energy(Y,reg,ref,cc,*o['ritz'][0])
            doc['label_trials'].append(dict(fraction=fraction,scale=float(alpha),chart=proof,inverse_error=max(r.error for r in rr),
                exact_target_energy_quadrature=energy,objectives=v.tolist(),fixed_image=True));save()
            if cost<best-o['gain']:cz=cc;best=cost;registered=rr;doc['chosen_label_fraction']=fraction
        if registered is None:registered=[angular.Registered(x,u,shape,reg,cz) for x,u,_ in lay[:2]]
        state()
        for it in range(o['shape_steps']):
            native=[measure(Y,i) for i in (0,1)];marked=[measure(Y,i,r) for i,r in enumerate(registered)]
            vals=peak(marked);with_native=peak(native);vals[[1,3,4]]=np.maximum(vals[[1,3,4]],with_native[[1,3,4]])
            score=objective(vals,sc)
            rows=[body.active(g,*lay[i][:2],hard,R,b,lam,r,o) for i,(g,r) in enumerate(zip(marked,registered,strict=True))]
            # The physical source/target contacts of the unchanged working
            # grids contribute even after their new material labels move.
            for i,g in enumerate(native):
                A,f,k,T=body.active(g,*lay[i][:2],hard,R,b,lam,shape,o);take=np.isin(k,[3,4,5,6,7,9,10])
                rows.append((A[take],f[take],k[take],T))
            d,diag=body.choose(rows,o);srow=dict(stage=it,solve=diag,direction=dump('registered-wide-spatial-direction-%d.json'%it,d.tolist()),trials=[],accepted=0)
            doc['stages'].append(srow);save();cand=[]
            for fraction in o['fractions']:
                cc=cshape+fraction*d;Z=shape.field(cc)
                g=[measure(Z,i,r) for i,r in enumerate(registered)];n=[measure(Z,i) for i in (0,1)]
                z=peak(g);native_peaks=peak(n);z[[1,3,4]]=np.maximum(z[[1,3,4]],native_peaks[[1,3,4]])
                cost=objective(z,sc);srow['trials'].append(dict(fraction=fraction,score=cost,objectives=z.tolist(),native=native_peaks.tolist()));save()
                if cost<score-o['gain'] and np.all(z<=np.maximum(vals,o['score_floors'])*o['slack']):
                    cand.append((cost,fraction,cc,Z,len(srow['trials'])-1))
            selected=False
            for _,fraction,cc,Z,j in sorted(cand,key=lambda v:v[0]):
                ch=certify(Z);srow['trials'][j]['whole_curve']=ch;save()
                if admissible(ch):Y,cshape,certificate=Z,cc,ch;srow['accepted']=fraction;selected=True;break
            state()
            if not selected:break
        doc['held']=[]
        for i,(x,u,p) in enumerate(lay):
            r=angular.Registered(x,u,shape,reg,cz);W=r.field(Y);Z=Y.field(x,u)
            gm=angular.complete(fit.geometry(W,*p,hard,b),Y,R,lam);gn=angular.complete(fit.geometry(Z,*p,hard,b),Y,R,lam)
            f=parent.save_npz(out,'physical-and-registered-wide-conditions-%d.npz'%i,x=x,u=u,physical=Z,registered=W,preimage_x=r.tx,preimage_u=r.v,A=p[0],Q=p[1],K=p[2])
            doc['held'].append(dict(file=f,registered=compact(gm),physical=compact(gn),maximum_inverse_residual=r.error));save()
        doc.update(status='complete',scope='The true-origin ball and the graph determinants are continuous certificates on one canonical Cartesian field. The two clamped material label components satisfy a separate global diffeomorphism bound. Every relative metric read on new rings uses the true inverse labels and the original analytic metric. Harmonic energies, curvature and contacts are finite numerical reads. The earlier measured low-penetration ambient branch has distinct positions.');state()
    except Exception as err:
        doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
