"""Change the actual wide world on its newly selected two-ended metric, directly from both saved six-jet grids."""
import argparse,hashlib,json,time,traceback
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r938_move_the_complete_wide_world_by_localized_automorphisms_of_its_preserved_ball as sphere
import r938_compare_the_full_local_ball_deformation_with_the_material_gauss_metric_and_normal_contacts_of_the_wide_sphere as fit
import r938_fit_a_curvature_certified_rotational_metric_with_two_exact_donor_jets_to_one_complete_returned_wide_world as ref
ar=ref.ar


def model(state,receipt,x):
    n=state['degree'];L=ar(F(state['length']))
    left,right=[[ref.core.interval_from_pair(v) for v in row] for row in receipt['exact_donor_jets']]
    a,q=ref.terminal_base(left,right,L,n);c=list(map(F,state['coefficient_increments']));m=n-5
    for j in range(m):a[3+j]+=ar(c[j]);q[3+j]+=ar(c[m+j])
    def val(C):return ref.basis(x,len(C)-1)@ref.mid(C)
    aa,qq=val(a),val(q);v=ref.core.derivative(q,L)
    k=-(2*aa*qq*val(ref.core.derivative(v,L))-aa*val(v)**2-qq*val(v)*val(ref.core.derivative(a,L)))/(4*aa**2*qq**2)
    return aa,qq,k


def endpoints(data,H,grid):
    X=[];N=[];cut=[]
    for side in ('original_left','original_right'):
        c=data[side];m=np.arange(c.shape[1]);angle=2*np.pi*np.arange(grid)/grid
        wave=np.exp(1j*np.outer(angle,m));P=np.real(wave@c[0]);T=np.real(wave@c[1]);U=np.real(wave@(1j*m[:,None]*c[0]))
        V=np.cross(U,T);V/=sphere.norm(V)[:,None]
        for f in (np.ones(3),np.array([1,1,-1])):
            X.extend(P*f);N.extend(V*f)
        # Bound the complete stored finite ring by its grid values and the
        # Euclidean error to piecewise linear interpolation. The roots of unity,
        # original Fourier coefficients, and all norms here use directed arithmetic.
        if side=='original_left':
            maximum=ar(0);second=sum(j*j*(abs(ar(F(float(z.real))))+abs(ar(F(float(z.imag))))) for j,z in enumerate(c[0,:,2]))
        else:
            maximum=ar(0);second=sum(j*j*(abs(ar(F(float(z.real))))+abs(ar(F(float(z.imag))))) for j,row in enumerate(c[0]) for z in row)
        ng=128;omega=2*arb.pi()/ng;roots=[((omega*j).cos(),(omega*j).sin()) for j in range(ng)]
        coeff=[[(ar(F(float(z.real))),ar(F(float(z.imag)))) for z in row] for row in c[0]]
        for j in range(ng):
            y=[ar(0),ar(0),ar(0)]
            for k,row in enumerate(coeff):
                co,si=roots[(k*j)%ng]
                for i,(a,b) in enumerate(row):y[i]+=a*co-b*si
            if side=='original_left':bound=abs(y[2])
            else:
                y[2]-=ar(F(float(H)));bound=sum(t*t for t in y).sqrt()
            maximum=ref.core.hull(maximum,bound)
        cut.append(ref.core.moments.old.upper(maximum+second*omega**2/8))
    for sg in (-1.,1.):X.append([0,0,sg*H]);N.append([0,0,sg])
    # The .01 high waist and the protected .301316 shoulder have |z|<.312.
    # The whole analytic Smyth donor is within meridian distance .485628 of
    # its own pole. Widen both guards if the distinct finite boundary needs it.
    guards=[max(.318,cut[0]+.0005),max(.492,cut[1]+.0005)]
    return (np.array(X),np.array(N)),guards,cut


def apply(X,controls,c,R):
    shp=X.shape
    return sphere.deform(X.reshape(6,-1,3),controls,c,R).reshape(shp)


def metrics(data,refs,hard,b):
    return [fit.geometry(d[k],*p,hard,b,material=(k=='material')) for d,p in zip(data,refs,strict=True) for k in ('material','world')]


def merit(gs,b,op):
    mats=[g for g in gs if g['material']]
    return np.array([max(g['curvature'].max()*b for g in gs),max(g['metric'].max() for g in mats),
        max(g['gauss_normalized'].max() for g in mats),max(v[-1]-1 for g in mats for v in g['phase']),
        *[max(r['penetration'] for g in gs for r in g['balls'] if r['sign']==s)/op['contact_scale'] for s in (-1,1)]])


def save_npz(folder,name,**kw):
    f=folder/name;np.savez_compressed(f,**kw);raw=f.read_bytes()
    return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())


def main():
    ap=argparse.ArgumentParser()
    for k in ('input','out','config'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['operator'];ctx.prec=144
    folder=args.out;folder.mkdir(exist_ok=True);beg=time.perf_counter_ns()
    doc=dict(status='enter',old_world_solves=0,old_world_amplitudes=0,old_metric_selection=0,steps=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-beg;f=folder/'partial.tmp'
        f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(folder/'summary.json')
    def read(gr,key):
        pin=cfg[gr][key];f=args.input/gr/pin['name'];raw=f.read_bytes()
        if len(raw)!=pin['bytes'] or hashlib.sha256(raw).hexdigest()!=pin['sha256']:raise ValueError('Changed '+gr+'/'+key)
        if f.suffix=='.json':return json.loads(raw)
        with np.load(f,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def save_field(stages):
        f=folder/'retained-ambient-world-deformations.json'
        f.write_text(json.dumps(dict(parent=cfg['world']['selected'],source=cfg['sources'][1],metric=cfg['new_metric']['selected'],
            stages=stages,exact_convention='Treat every finite control, center, support radius and axis as the binary64 dyadic returned by parsing the JSON number. Apply each exact jet-composition in stage order.'),separators=(',',':'),allow_nan=False)+'\n')
        raw=f.read_bytes();return dict(name=f.name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    try:
        save();paid=read('world','summary');state=read('new_metric','selected');prior=read('new_metric','summary')
        edge=read('chart','definition');read('world','selected')
        if (prior['metric']!=cfg['new_metric']['selected'] or prior['world']!=paid['selected'] or paid['selected']!=cfg['world']['selected']
            or state['parent_world']!=paid['selected'] or state['Fourier_rims']!=cfg['chart']['definition']
            or prior['status']!='complete' or state['mode']!='polynomial'):
            raise ValueError('Cannot identify the fixed complete new metric and physical world')
        data=[read('world','coarse'),read('world','held')];original=data
        if [q['file'] for q in paid['held']]!=[cfg['world']['coarse'],cfg['world']['held']]:raise ValueError('Changed six jets')
        Rq=F(paid['source']['exact_radius']);R=float(Rq);H=float(paid['source']['pole_height']);b=R/5.
        hard,guards,directed=endpoints(edge,H,op['boundary_samples'])
        refs=[model(state,prior,d['x']) for d in data];gs=metrics(data,refs,hard,b)
        start=[fit.summary(g) for g in gs];initial=merit(gs,b,op);weights=np.asarray(op['objective_weights'])
        # The frozen reference is the selected analytic polynomial; its endpoint
        # enclosures enter numerical sums only. No new metric is selected here.
        if abs(start[0]['relative_metric']-prior['selected_coarse']['worst'])>3e-11 or abs(start[2]['relative_metric']-prior['independent_fine']['worst'])>3e-11:
            raise ValueError('The exact profile and physical tangent columns did not replay')
        if any(abs(start[2*i]['ordered_phase']-paid['held'][i]['ordered_phase'][0])>2e-8 for i in (0,1)):
            raise ValueError('The initial ordered full-material-ring read does not match the retained shape')
        doc.update(status='ready',input_world=paid['selected'],input_metric=prior['metric'],initial=start,initial_peaks=initial.tolist(),
            regime=dict(radius=str(Rq),pole_height=H,original_finite_element_bounds=directed,donor_open_guards=guards,
                    fixed_cloud_points=len(hard[0]),layout_order=['coarse-material','coarse-fixed-world','fine-material','fine-fixed-world']));save()
        accepted=[];scale=np.maximum(op['objective_floor'],initial)
        for stage in range(op['stages']):
            work=gs[:2];controls=sphere.candidates(work,op,R,H,guards)
            direction,diag=fit.choose(work,controls,R,b,op)
            bound,rawcert=sphere.cap_size(controls,direction,Rq,H,guards)
            row=dict(index=stage,new_lp=diag,raw_certificate=rawcert,certified_fraction_cap=bound,trials=[],accepted=0.)
            doc['steps'].append(row)
            f=folder/('new-ambient-direction-%d.json'%stage)
            f.write_text(json.dumps(dict(controls=controls,direction=direction.tolist()),separators=(',',':'))+'\n')
            rb=f.read_bytes();row['direction_file']=dict(name=f.name,bytes=len(rb),sha256=hashlib.sha256(rb).hexdigest());save()
            base=merit(gs,b,op);best=float(weights@(base/scale));chosen=None
            for rate in op['fractions']:
                amp=bound*rate;c=direction*amp;cert=sphere.certificate(controls,c,Rq,H,guards)
                trial=dict(amplitude=amp,certificate=cert);row['trials'].append(trial);save()
                if not cert['passed']:continue
                ds=[dict(x=d['x'],u=d['u'],world=apply(d['world'],controls,c,R),material=apply(d['material'],controls,c,R)) for d in data]
                ref_change=[]
                for child,parent in zip(ds,data,strict=True):
                    ref_change.append([np.max(abs(child[k][:,[0,-1]]-parent[k][:,[0,-1]]),axis=(1,2,3)).tolist() for k in ('world','material')])
                trial['first_last_archived_radial_sites']=ref_change
                now=metrics(ds,refs,hard,b);rr=merit(now,b,op);cost=float(weights@(rr/scale))
                trial.update(diagnostics=[fit.summary(g) for g in now],peaks=rr.tolist(),merit=cost);save()
                if cost<best-op['improvement'] and np.all(rr<=np.maximum(op['objective_floor'],base)*np.asarray(op['allowed_factors'])):
                    best=cost;chosen=(ds,now,c,amp,cert)
            if chosen is not None:
                data,gs,c,amp,cert=chosen;row['accepted']=amp
                accepted.append(dict(controls=controls,coefficients=c.tolist(),certificate=cert))
            doc['retained_controls']=save_field(accepted);save()
        doc['held']=[]
        for i,(d,p) in enumerate(zip(data,refs,strict=True)):
            doc['held'].append(dict(material=fit.summary(gs[2*i]),world=fit.summary(gs[2*i+1]),
                file=save_npz(folder,'new-ball-diffeomorphism-wide-six-jets-%d.npz'%i,x=d['x'],u=d['u'],world=d['world'],material=d['material'],A=p[0],Q=p[1],K=p[2]),
                parent_target_metric=cfg['new_metric']['selected']))
        doc.update(status='complete',retained_peaks=merit(gs,b,op).tolist(),new_lps=len(doc['steps']),
            accepted_steps=len(accepted),scope='These are exact ambient diffeomorphisms of the parent ball under the saved rational certificates. All six spatial derivatives at a material or world label come from the same ambient map. The guards fix the whole two analytic donors and the finite boundary curves. The finite bridge and its input rim seam still have the recorded pre-existing errors. The alternate grid keeps its pre-step world labels as physical sample points; its azimuth at those points may move. The two complete stored layouts give sampled curvature, fixed and moving contact penetrations and ordered phase. Global reach, full metric accuracy, and the continuous curvature maximum have not been proved.');save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
