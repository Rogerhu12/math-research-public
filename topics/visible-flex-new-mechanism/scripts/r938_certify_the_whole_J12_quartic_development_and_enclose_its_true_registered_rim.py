"""Directed comparison on the entire existing quartic J12 time span and rim.

Every cell encloses the mass residual at all (t,x). The comparison transports
one independent mirror anchor and the connection of the true periodic
isometry. At fixed original u, its exact Gauss-Weingarten identities give
the second derivatives. The old independent Cartesian map supplies only a
paired diagnostic at the identical material labels.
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
from flint import arb,ctx
import r938_certify_the_true_periodic_Cauchy_development_against_the_returned_3072_mode_pair as cert
import r938_register_a_rigorous_J12_rim_by_angular_transport_from_one_mirror_meridian as rim
field=cert.core


def metadata(path):
    return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def load_parent(root,meta,field_name):
    summary=root/'summary.json'
    checked=cert.checked(summary,dict(bytes=meta['summary_bytes'],sha256=meta['summary_sha256']))
    doc=json.loads(checked.read_bytes())
    data=meta['files'][0]
    if data!=field_name(doc):raise ValueError('Parent receipt names a different frozen field')
    path=cert.checked(root/data['name'],data)
    with np.load(path,allow_pickle=False) as f:return doc,{k:f[k].copy() for k in f.files}


def mass_range(d,cell):
    j,a,b,t0,t1=cell[:5];rows=field.weights(t0,t1,a,b)
    co=[rim.R(v) for v in d['field_time_jet'][j:j+2,:,0,0].real.flat]
    exact=[sum(w*g for w,g in zip(row,co,strict=True)) for row in rows]
    center=exact[0];rad=sum(abs(v) for v in exact[1:])
    return rim.ap(center-rad).lower(),rim.ap(center+rad).upper()


def uniform_six(b,p,v,pp,q):
    # Exact lhs is the true fixed-u two-jet. Reference columns are its GW
    # expressions formed from the comparison frame and nominal l,m,n.
    # Positivity of r,s gives |mbar|<=q and |nbar|<=p'' max(|rbar|,|sbar|).
    # This uses no spatial derivative of the C0 mass error.
    f=b['frame'];n=abs(pp)*b['M'];m=abs(q);l=1/(p*b['c'])
    return [b['X'],f,p*f,b['shape_n']+n*f,
            p*b['shape_m']+(abs(v)+p*m)*f,
            p*p*b['shape_l']+(p*abs(v)+p*p*l)*f]


def half_circle(lo,hi,second):
    # Reflection about x=0 sends the first quadrant at u to pi-u. It
    # reverses the material angle; T×e transforms as a physical normal.
    source=slice(-2,0,-1)
    vector_parity=np.array([1,1,-1,1,-1,1,-1,1])
    signs=vector_parity[:,None]*np.array([-1,1,1])[None,:]
    lower=np.where(signs>0,lo[source],-hi[source]);upper=np.where(signs>0,hi[source],-lo[source])
    shapes=second[source].copy();shapes[:,2]=-second[source,3];shapes[:,3]=-second[source,2]
    return np.concatenate((lo,lower)),np.concatenate((hi,upper)),np.concatenate((second,shapes))


def compare_with_archive(lo,hi,prior):
    # Stored Cartesian values are treated as the specified binary64 points.
    # The box proves a distance bound to that point even if the point lies
    # outside or inside it. This does not turn the old interpolant into a solution.
    out=[];supwidth=[]
    for s in range(8):
        ds=[];width=[]
        for i in range(256):
            width.append(max(arb(float(hi[i,s,k]))-arb(float(lo[i,s,k])) for k in range(3)))
            if s<6:
                radius=[]
                for k in range(3):
                    z=arb(float(prior[s,i,k]))
                    radius.append(abs(z-arb(float(lo[i,s,k]))).max(abs(z-arb(float(hi[i,s,k])))).upper())
                ds.append(sum((v*v for v in radius),arb(0)).sqrt().upper())
        supwidth.append(rim.up(max(width)))
        if ds:out.append(rim.up(max(ds)))
    return out,supwidth


def enclose(args,cfg,out,doc,save):
    p0,p1=cfg['parents']
    prev,d=load_parent(args.parents/'0',p0,lambda s:s['readings'][1]['mass_definition'])
    peer,reference=load_parent(args.parents/'1',p1,lambda s:s['outlets'][1])
    earlier=prev['readings'][1];T=list(map(rim.R,d['t']));opt=cfg['certificate']
    if (len(T)<75 or T[0]!=0 or any(b<=a for a,b in zip(T,T[1:])) or
        d['field_time_jet'].shape!=(len(T),3,2,193) or
        not np.array_equal(reference['metric_coefficients'],[1,0,0,0,1/64]) or
        reference['six'].shape!=(6,256,3) or not np.isfinite(reference['six']).all() or
        not np.array_equal(reference['material_u'],np.arange(256)*np.pi/256) or
        rim.R(reference['t'].item())!=T[-1] or len(peer['rows'])!=149):
        raise ValueError('Wrong common material/K/Hermite endpoint convention')
    y,ax=rim.inlet(d,earlier);angle=arb(0);position=arb(0)
    if str(ax)!=earlier['initial']['true_waist_long_half_chord']:raise ValueError('Wrong Cartesian anchoring')
    rings={rim.R(z['physical']['t']):z['index'] for z in earlier['rings']}
    if len(rings)!=74 or T[-1] not in rings:raise ValueError('Wrong previous physical target')
    fft=field.FFT(opt['period_pi_nodes']);cells=list(rim.cells(d,opt['scalar_order']))
    if fft.n<=6*(len(d['mode'])-1):raise ValueError('Aliased cubic forcing')
    if len(cells)!=len(T)-1 or any(c[1]!=a or c[2]!=b for c,a,b in zip(cells,T[:-1],T[1:],strict=True)):
        raise ValueError('Time coverage gap')
    # Imported compute uses this module-level triple under Linux fork; it
    # verifies every returned coefficient finite before transport begins.
    cert.SHARED=(d,fft,cells);doc.update(total_cells=len(cells),initial=[rim.enc(v) for v in y])
    maxsix=[arb(0) for _ in range(6)];maxres=arb(0);failure=None;bnd=None
    proof=out/'J12-quartic-directed-mass-and-geometry.jsonl';save()
    with proof.open('w') as fp,multiprocessing.get_context('fork').Pool(opt['workers']) as pool:
        for i,record in enumerate(pool.imap(cert.compute,range(len(cells)),chunksize=1)):
            cell=cells[i];_,a,b,_,_,_,p,v,pp,q,_,_=cell
            if record['number']!=i:raise ValueError('Worker order changed')
            if 'error' in record:
                fp.write(json.dumps(record,allow_nan=False)+'\n');fp.flush()
                raise ArithmeticError(record['traceback'])
            # Preserve the returned mass certificate before any dependent
            # geometric operation, including exceptions in its arithmetic.
            row=record['row'];doc['residual_cells']=i+1
            working=out/'last-verified-quartic-mass-row.json'
            tmp=working.with_suffix('.tmp');tmp.write_text(json.dumps(record,allow_nan=False)+'\n');tmp.replace(working)
            maxres=maxres.max(arb(float(row['sup_E'])))
            if failure is None:
                yn,detail=cert.advance(y,row,b-a)
                if detail is not None:
                    failure=dict(cell=i,t0=str(a),t1=str(b),reason=detail)
                else:
                    y=yn;dt=rim.ap(b-a);old=angle
                    da=(dt*pp.upper()*y[1]).upper()
                    angle=(angle+da).upper()
                    position=(position+dt*(old+da)).upper()
                    J0,J1=mass_range(d,cell)
                    bnd=rim.constants(row,y,p,v,pp,q,angle,position,J0,J1)
                    six=[v.upper() for v in uniform_six(bnd,p,v,pp,q)]
                    measured={**bnd,**dict(zip(('X','T','Xu','Xtt','Xtu','Xuu'),six,strict=True)),
                              'metric_p':p,'metric_v':v,'metric_pp':pp,'metric_q':q}
                    bad_names=[k for k,value in measured.items() if not value.is_finite()]
                    if bad_names:
                        doc['failed_geometric_cell']=dict(number=i,fields=bad_names,values={k:str(x) for k,x in measured.items()})
                        raise ArithmeticError('Nonfinite physical quantities: '+','.join(bad_names))
                    maxsix=[s.max(t).upper() for s,t in zip(maxsix,six,strict=True)]
                    record.update(physical_upper={k:rim.enc(z) for k,z in bnd.items() if k not in ('c','J0')},
                                  density_lower=rim.low(bnd['c']),J_lower=rim.low(J0),
                                  true_material_sixjet_to_comparison_GW_upper=[rim.enc(z) for z in six])
                    doc['certified_cells']=i+1;doc['certified_through']=str(b)
            fp.write(json.dumps(record,allow_nan=False)+'\n');fp.flush()
            doc.update(residual_cells=i+1,first_unresolved=failure)
            if b in rings:
                mark=dict(index=rings[b],t=str(b),active=failure is None,
                          U_V_logmass=[rim.enc(z) for z in y],
                          six_whole_prefix=[rim.enc(z) for z in maxsix])
                doc['physical_prefixes'].append(mark);save()
                if rings[b] in (1,37,68,74):print('J12_CERTIFIED_PHYSICAL_PREFIX',mark,flush=True)
    doc.update(directed_residual_file=metadata(proof),max_sup_E=rim.enc(maxres),
               all_time_Cauchy_comparison=failure is None and doc['certified_cells']==len(cells),
               all_time_physical_sixjet_to_comparison_GW=[rim.enc(v) for v in maxsix])
    save()
    if not doc['all_time_Cauchy_comparison']:return
    anchor=rim.curve_anchor_time(d,ax)
    lat=rim.Latitude(d['field_time_jet'][-1,0],T[-1],opt['angular_ODE_order'])
    lo,hi,second,inverse_error=rim.enclosed_rim(d,lat,anchor,bnd,opt['angular_steps'],opt['full_period_labels'],opt['angular_ODE_order'])
    lo,hi,second=half_circle(lo,hi,second)
    distance,width=compare_with_archive(lo,hi,reference['six'])
    path=out/'J12-quartic-true-fixed-original-material-rim-boxes.npz'
    np.savez_compressed(path,lower=lo,upper=hi,second_form_l_m_n_interleaved=second,
            original_material_pi_numerator=np.arange(256),original_material_pi_denominator=256,
            exact_time=str(T[-1]),quantity_order=np.array(['X','Xt','Xu','Xtt','Xtu','Xuu','e','N']),
            mass_field_sha256=p0['files'][0]['sha256'],paired_numerical_sixjet_sha256=p1['files'][0]['sha256'],
            note='Original material u=pi*i/256. Second half by pi-rotation about z. Physical normal N=T cross e.')
    doc.update(complete_marked_rim=True,exact_marked_rim_file=metadata(path),
               verified_maximum_original_u_inverse_residual=inverse_error,
               same_label_exact_to_archived_sixjet_distance_upper=distance,
               max_interval_width_by_quantity=width,exact_mirror_anchor_axis_x=str(ax))
    print('RIGOROUS_J12_MARKED_RIM',doc['exact_marked_rim_file'],distance,width,flush=True);save()


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parents','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True,parents=True)
    tic=time.perf_counter_ns();ctx.prec=cfg['certificate']['bits']
    doc=dict(status='entered',settings=cfg['certificate'],old_PDE_steps=0,old_body_frame_repetitions=0,
             certified_cells=0,residual_cells=0,physical_prefixes=[],complete_marked_rim=False,
             all_time_Cauchy_comparison=False,complete_closed_sphere_proved=False)
    def save():
        doc['science_ns']=time.perf_counter_ns()-tic;p=out/'summary.tmp'
        p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        enclose(args,cfg,out,doc,save)
        doc['status']='directed read finished';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
