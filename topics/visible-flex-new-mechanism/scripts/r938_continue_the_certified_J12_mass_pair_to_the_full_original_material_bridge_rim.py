"""Continue the saved J12 mass pair only on the next quartic .028 collar.

The finite mass variables use exact rational Hermite times. The published
trace is a real trigonometric polynomial in original arclength, with a
uniform certificate against the genuine normalized shoulder at every label.
"""
import argparse
import hashlib
import json
import multiprocessing
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb, arb_series, ctx

import r938_certify_the_true_periodic_Cauchy_development_against_the_returned_3072_mode_pair as cert
import r938_register_a_rigorous_J12_rim_by_angular_transport_from_one_mirror_meridian as rim
import r938_develop_the_exact_J12_quartic_shoulders_to_the_full_target_and_archive_their_true_traces as solver
import r938_certify_the_full_material_Wiener_mismatch_at_the_true_J12_hard_bridge_rim as contour

core = cert.core
T = Q(5882007452315891,18014398509481984)
WIDTH = Q.from_float(.028)
ap = rim.ap


def meta(path):
    return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def archived(root,entry):
    path=root/'summary.json'
    if meta(path)!=dict(name=path.name,bytes=entry['summary_bytes'],sha256=entry['summary_sha256']):
        raise ValueError('Wrong parent summary')
    files=[]
    for member in entry['files']:
        path=root/member['name']
        if meta(path)!=member:raise ValueError('Wrong parent file '+path.name)
        with np.load(path,allow_pickle=False) as z:
            files.append({k:z[k].copy() for k in z.files})
    return json.loads((root/'summary.json').read_bytes()),files


def design(initial,harmonic,parts,dtmax,out,doc,save):
    k=harmonic//2
    if not (harmonic==2*k and k>=initial.shape[-1]-1):
        raise ValueError('Design loses inherited mass frequencies')
    model=solver.QuarticMass(k,solver.Quartic(float(T+WIDTH)))
    state=np.zeros((2,k+1),complex)
    state[:,:initial.shape[-1]]=initial[0]
    jet=np.zeros((3,2,k+1),complex)
    jet[:,:,:initial.shape[-1]]=initial
    # Both representations agree in state, velocity and acceleration at
    # the inherited cut. Their quintic Hermite fields use exact time knots.
    jets=[jet];ts=[T+WIDTH*i/parts for i in range(parts+1)]
    record=dict(harmonic=harmonic,completed=0,accepted=0,rejected=0,maximum_speed=0.)
    doc['designs'].append(record)
    path=out/f'J12-new-mass-collar-{harmonic}.npz'
    def checkpoint():
        j=np.asarray(jets)
        np.savez_compressed(path,absolute_t_rational=[str(z) for z in ts[:len(jets)]],
            mode=model.wave,field_time_jet=j,source_t=str(T),relative_end=str(ts[len(jets)-1]-T),
            metric_controls=np.array([1.,0.,0.,0.,1/64]))
        record['file']=meta(path);save()
    checkpoint()
    for i,(a,b) in enumerate(zip(ts,ts[1:]),1):
        state,n,r,sp=model.step(float(a),state,float(b),dtmax,.32)
        j=model.timejet(float(b),state)
        if (not np.all(np.isfinite(j)) or np.any(j[:,0].imag) or
            np.any(j[:,1].real) or np.any(j[:,1,0])):
            raise ArithmeticError('Nonfinite or non-reflected new mass field')
        jets.append(j)
        record.update(completed=i,accepted=record['accepted']+n,rejected=record['rejected']+r,
                      maximum_speed=max(record['maximum_speed'],sp))
        if i%16==0 or i==parts:checkpoint()
    return dict(field_time_jet=np.stack(jets),mode=model.wave),ts


def model_cells(ts,degree):
    for j,(a,b) in enumerate(zip(ts,ts[1:])):
        rad=ap((b-a)/2);box=rim.rng(ap(a),ap(b))
        def coeff(x):
            return rim.formulas(arb_series([x,rad],prec=degree+3),degree)[3]
        center=coeff(ap((a+b)/2));rem=coeff(box)
        sc=[([core.aball(f[i]) for i in range(degree+1)],rim.up(abs(r[degree+1])))
            for f,r in zip(center,rem,strict=True)]
        p,v,pp,_=rim.formulas(box,degree);q=box*arb(3).sqrt()/(4*p.sqrt())
        yield j,a,b,a,b,sc,p,v,pp,q,1/(p*p*q),0.


def mass_range(d,cell):
    j,a,b,t0,t1=cell[:5]
    weights=core.weights(t0,t1,a,b)
    co=[rim.R(v) for v in d['field_time_jet'][j:j+2,:,0,0].real.flat]
    z=[sum(w*g for w,g in zip(ws,co,strict=True)) for ws in weights]
    rad=sum(map(abs,z[1:]))
    return ap(z[0]-rad).lower(),ap(z[0]+rad).upper()


def checked(x):
    if not x.is_finite():raise ArithmeticError('Nonfinite directed geometric bound')
    return x


def transfer_anchor(d,ts,initial):
    # Start with true interval columns e,T,N,X at the mirror. Relative
    # T(theta)=cos(theta) T0-sin(theta) N0, with theta'=p'' C_nom(t,0).
    lo,hi=initial['lower'][0],initial['upper'][0]
    R0=rim.matrix([[rim.rng(arb(float(lo[col,i])),arb(float(hi[col,i])))
                    for col in (6,1,7,0)] for i in range(3)]+[[0,0,0,1]])
    angle=arb(0);sine=arb(0);cosine=arb(0)
    for j,(a,b) in enumerate(zip(ts,ts[1:])):
        h=b-a
        co=[rim.R(c[0])+2*sum((rim.R(v) for v in c[1:]),Q())
            for c in d['field_time_jet'][j:j+2,:,0,:].real.reshape(6,-1)]
        # core.weights is in s in [-1,1]. Exact polynomial theta in s,
        # normalized to the incoming angle at s=-1.
        w=core.weights(a,b,a,b)
        c=[sum(v*z for v,z in zip(row,co,strict=True)) for row in w]
        mid=(a+b)/2;half=h/2
        rate=[Q(0)]*(len(c)+2)
        for k,v in enumerate(c):
            for ell,t2 in enumerate((mid**2,2*mid*half,half**2)):
                rate[k+ell]+=3*half*t2*v/16
        it=[Q(0),*[v/(i+1) for i,v in enumerate(rate)]]
        def val(x):return sum(v*x**i for i,v in enumerate(it))
        it[0]=-val(-1)
        def ser(x):
            arg=arb_series([x,arb(1)],prec=9)
            poly=arb_series([ap(it[-1])],prec=9)
            for v in reversed(it[:-1]):poly=poly*arg+ap(v)
            return poly+angle
        center=ser(arb(0));cover=ser(rim.rng(-1,1))
        for idx,(g,gb) in enumerate(((center.sin(),cover.sin()),(center.cos(),cover.cos()))):
            # Average on [-1,1]; odd Taylor monomials integrate to zero.
            avg=sum((g[n]/(n+1) for n in range(0,8,2)),arb(0))+rim.sym(rim.ab(gb[8])/9)
            if idx==0:sine+=ap(h)*avg
            else:cosine+=ap(h)*avg
        angle+=ap(val(1))
    s,c=checked(angle).sin(),angle.cos()
    return R0*rim.matrix([[1,0,0,0],[0,c,s,cosine],[0,-s,c,-sine],[0,0,0,1]])


def certify(d,ts,prior,opt,out,doc,save):
    fft=core.FFT(opt['angular_nodes'])
    if fft.n<=6*(len(d['mode'])-1):raise ValueError('Undersampled cubic mass residual')
    cells=list(model_cells(ts,opt['scalar_order']))
    cert.SHARED=(d,fft,cells)
    y=[ap(cert.exact_upper(prior['physical_upper'][key])) for key in ('U','V','logmass')]
    # The anchor pose at T already contains its genuine incoming uncertainty.
    # These radial losses account solely for errors of the new mass evolution.
    angle=arb(0);disp=arb(0)
    doc['inherited_U_V_logmass']=[rim.enc(z) for z in y]
    path=out/'new-quartic-collar-directed-cells.jsonl'
    with path.open('w') as f,multiprocessing.get_context('fork').Pool(opt['workers']) as pool:
        for i,record in enumerate(pool.imap(cert.compute,range(len(cells)),chunksize=1)):
            if 'error' in record:
                f.write(json.dumps(record)+'\n');raise ArithmeticError(record['traceback'])
            if record['number']!=i:raise RuntimeError('Changed worker order')
            row=record['row'];_,a,b,_,_,_,p,v,pp,q,_,_=cells[i]
            new,failure=cert.advance(y,row,b-a)
            if failure:
                record['unresolved']=failure;f.write(json.dumps(record)+'\n')
                raise ArithmeticError('Incomplete mass comparison: '+str(failure))
            y=new;h=ap(b-a)
            angle=(angle+h*pp.upper()*y[1]).upper()
            disp=(disp+h*angle).upper()
            J0,J1=mass_range(d,cells[i])
            budget=rim.constants(row,y,p,v,pp,q,angle,disp,J0,J1)
            for z in budget.values():checked(z)
            record['upper']={k:rim.enc(z) for k,z in budget.items() if k not in ('c','J0')}
            record.update(C_lower=rim.low(budget['c']),J_lower=rim.low(J0))
            f.write(json.dumps(record,allow_nan=False)+'\n');f.flush()
            doc['certified_new_cells']=i+1
            if (i+1)%16==0:save()
    doc['directed_new_table']=meta(path);save()
    return budget


def trace_release(lat,budget,opt,out,doc,save):
    n=opt['release_nodes'];retained=opt['release_modes']
    if not(2*retained<n and n>=2048 and n&(n-1)==0):raise ValueError('Invalid release spectrum')
    bounds,detail=contour.contour_table(lat,n,opt['contour_shifts'])
    values,dx=contour.nominal_nodes(lat,budget['c'],n)
    data=[];whole=[];bands=[]
    for name,vals in zip(('l','m','n'),values,strict=True):
        hat=contour.dft(vals,-1)
        center=[]
        for j in range(retained+1):
            z=hat[j]*((1 if j==0 else 2)*arb(1)/n)
            # Force exact known reflection when rounding to exported dyadics.
            center.append(complex(0 if name=='m' else float(z.real.mid()),
                float(z.imag.mid()) if name=='m' and j else 0))
        P=np.array(center,complex);data.append(P)
        error=[];nominal_tail=contour.alias_remainder(bounds,n//2,len(data)-1)
        for j in range(n//2+1):
            z=hat[j]*((1 if j in (0,n//2) else 2)*arb(1)/n)
            v=P[j] if j<len(P) else 0j
            error.append(checked(abs(z-contour.acb(float(v.real),float(v.imag)))).upper())
        rounderr=sum(error[:len(P)],arb(0))
        discarded=sum(error[len(P):],arb(0))
        tail=contour.alias_remainder(bounds,retained+1,len(data)-1)/2
        # Either compare against the full sampled interpolant or bound
        # the omitted true modes by the analytical contour estimate.
        comp=(rounderr+nominal_tail+discarded).min(rounderr+nominal_tail+tail).upper()
        field=budget['shape_'+name];total=checked(comp+field).upper()
        whole.append(rim.up(total));bands.append(dict(quantity=name,shape_comparison=rim.enc(field),
              coefficient_error_including_rounding=rim.enc(rounderr),interpolation_alias=rim.enc(nominal_tail),
              omitted_nominal_contour=rim.enc(tail),true_uniform_original_label_error=rim.enc(total)))
    file=out/'full-original-material-rim-Fourier-coefficients.npz'
    np.savez_compressed(file,re_one_sided_coefficients=np.stack(data),j=np.arange(retained+1),
        exact_t=str(T+WIDTH),original_angle_period='pi',qorder=['l','m','n'],
        uniform_true_error=np.array(whole),coordinate='original physical arclength u; Re sum a_j exp(2iju)')
    doc.update(registered_Fourier_file=meta(file),three_trace_error=bands,contours=detail,
               material_inverse_radius=rim.enc(dx));save()


def run(args,cfg,doc,save):
    src,files=archived(args.parents/'0',cfg['parents'][0]);base,=files
    parent,files=archived(args.parents/'1',cfg['parents'][1]);initial,=files
    old=cfg['parents'][0]['files'][0]
    if (old!=src['readings'][1]['mass_definition'] or not parent['all_time_Cauchy_comparison']
        or not parent['complete_marked_rim'] or parent['exact_marked_rim_file']!=cfg['parents'][1]['files'][0]
        or initial['mass_field_sha256'].item()!=old['sha256'] or Q(str(initial['exact_time']))!=T
        or rim.R(base['t'][-1])!=T or base['field_time_jet'].shape!=(445,3,2,193)
        or not np.array_equal(base['mode'],np.arange(0,385,2))
        or not np.array_equal(base['metric_controls'],[1.,0.,0.,0.,1/64])
        or not np.array_equal(initial['original_material_pi_numerator'],np.arange(256))
        or initial['original_material_pi_denominator'].item()!=256):
        raise ValueError('Original certified shoulder does not match the saved 384-mode input')
    member=parent['directed_residual_file'];path=args.parents/'1'/member['name']
    if meta(path)!=member:raise ValueError('Changed directed incoming budget')
    with path.open() as f:
        for line in f:prior=json.loads(line)
    if Q(prior['right'])!=T:raise ValueError('Wrong previously certified terminal budget')
    opt=cfg['settings'];defs=[];times=[]
    for lev in opt['levels']:
        d,ts=design(base['field_time_jet'][-1],lev['harmonic'],lev['parts'],lev['dtmax'],
                    args.out,doc,save);defs.append(d);times.append(ts)
    a,b=[v['field_time_jet'][-1,0] for v in defs]
    c=b.copy();c[:,:a.shape[1]]-=a
    doc['two_level_uniform_mass_field_difference']=(abs(c[:,0])+2*np.sum(abs(c[:,1:]),axis=1)).tolist()
    budget=certify(defs[-1],times[-1],prior,opt,args.out,doc,save)
    lat=rim.Latitude(b,T+WIDTH,opt['angular_order'])
    trace_release(lat,budget,opt,args.out,doc,save)
    anchor=transfer_anchor(defs[-1],times[-1],initial)
    lo,hi,second,inverr=rim.enclosed_rim(defs[-1],lat,anchor,budget,opt['angular_steps'],512,opt['angular_order'])
    # Symmetry maps u to pi-u, with the u derivative changing sign.
    ref=slice(-2,0,-1)
    signs=np.array([1,1,-1,1,-1,1,-1,1])[:,None]*np.array([-1,1,1])
    gl=np.concatenate([lo,np.where(signs>0,lo[ref],-hi[ref])])
    gh=np.concatenate([hi,np.where(signs>0,hi[ref],-lo[ref])])
    sr=second[ref].copy();sr[:,2],sr[:,3]=-second[ref,3],-second[ref,2]
    path=args.out/'new-collar-true-registered-Cartesian-sixjet.npz'
    np.savez_compressed(path,lower=gl,upper=gh,second_form_l_m_n_interleaved=np.concatenate([second,sr]),
        original_material_pi_numerator=np.arange(256),original_material_pi_denominator=256,
        exact_time=str(T+WIDTH),quantity_order=['X','Xt','Xu','Xtt','Xtu','Xuu','e','N'],
        mass_field_sha256=doc['designs'][-1]['file']['sha256'])
    doc.update(registered_sixjet_file=meta(path),maximum_actual_box_width_by_quantity=np.max(gh-gl,axis=(0,2)).tolist(),
               maximum_proposal_label_residual=inverr,status='completed entire new genuine quartic collar and original-material traces')
    save()


def main():
    pa=argparse.ArgumentParser()
    for key in ('config','parents','out'):pa.add_argument('--'+key,type=Path,required=True)
    a=pa.parse_args();cfg=json.loads(a.config.read_bytes());ctx.prec=cfg['settings']['bits']
    a.out.mkdir(parents=True,exist_ok=True);tic=time.perf_counter_ns()
    doc=dict(status='entered',designs=[],certified_new_cells=0,old_74_or_444_cells_recomputed=0,
             old_eulerian_cauchy_solves=0,closed_cap_checked=False,relative_width_exact=str(WIDTH))
    def save():
        doc['science_ns']=time.perf_counter_ns()-tic
        tmp=a.out/'summary.tmp';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(a.out/'summary.json')
    save()
    try:run(a,cfg,doc,save);save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
