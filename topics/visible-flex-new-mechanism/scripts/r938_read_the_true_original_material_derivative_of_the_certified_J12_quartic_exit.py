"""Enclose l_u,m_u,n_u from a completed J12 physical comparison receipt.

This reader uses the certified coefficients of each cell as they were
archived. It evaluates the weighted derivative inequality in original u.
Only the 384-mode endpoint polynomial is evaluated at marked points. No
PDE, old Fourier residual certification or moving-frame solve is repeated.
"""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r938_register_a_rigorous_J12_rim_by_angular_transport_from_one_mirror_meridian as rim


def meta(path):
    return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def read(root,parent):
    sm=root/'summary.json'
    if meta(sm)!=dict(name='summary.json',bytes=parent['summary_bytes'],sha256=parent['summary_sha256']):
        raise ValueError('Changed actual parent summary')
    doc=json.loads(sm.read_bytes())
    if parent.get('signed_member')=='directed_residual_file':
        m=doc['directed_residual_file']
        if m['name']!='J12-quartic-directed-mass-and-geometry.jsonl':raise ValueError('Wrong directed cell table')
    else:m,=parent['files']
    path=root/m['name']
    if meta(path)!=m:raise ValueError('Changed actual parent payload')
    return doc,path,m


def upper(y):
    return rim.ap(Q(int(y['numerator']))*Q(10)**int(y['power_of_ten'])).upper()


def initial(d):
    exact=rim.waist();c=d['field_time_jet'][0,0,0].real
    dy=[rim.R(z) for z in c]
    diff=[abs(v-exact.get(k,Q(0))) for k,v in enumerate(dy)]
    if diff[0] or np.any(d['field_time_jet'][0,0,1]) or not np.all(d['signed_indices']==np.arange(-22,23)):
        raise ValueError('Wrong initial J12 primitive')
    floor=Q(9,25)-2*sum(diff)
    if floor<=0:raise ArithmeticError('Initial mass denominator lost')
    x0=sum(diff[k]/k for k in range(1,len(diff)))/floor
    e1=2*sum(2*k*dk for k,dk in enumerate(diff))
    b2=2*sum((2*k)**2*abs(v) for k,v in enumerate(dy))
    e2=2*sum((2*k)**2*dk for k,dk in enumerate(diff))
    b3=2*sum((2*k)**3*abs(v) for k,v in enumerate(dy))
    return rim.ap(2*(e1+b2*x0)).upper(),rim.ap(4*(e2+b3*x0)).upper()


def propagate(d,row,a,b,z,w):
    geom=row['physical_upper'];base=row['row']
    c=arb(row['density_lower']);j1=upper(geom['J1']);V=upper(geom['V']);dx=upper(geom['dx'])
    qlo=arb(row['J_lower']);g0=arb(base['grad_sup']);k=int(d['mode'][-1])
    if not (c>0 and qlo>0 and k==384):raise ArithmeticError('Nonpositive physical label inverse')
    e0=(V+g0*dx).upper();M=(arb(base['M'])+e0).upper()
    g=(j1*g0/c).upper();h=((j1/c)**2*(k*g0+g0*g0/c)).upper()
    d1=(arb(base['EC_sup'])/c+arb(base['drift'])).upper();d0=(arb.pi()*d1/4).upper()
    residual=arb(base['sup_E']);f0=residual+d0*g
    f1=(j1/c)*(3*k)*residual+d1*g+d0*h
    t=rim.rng(rim.ap(a),rim.ap(b));p=1+t**4/64
    v=t**3/16;pp=3*t**2/16;q=(t*arb(3).sqrt()/(4*p.sqrt())).upper()
    B=(v*pp).upper();H0=(2*j1*g0).upper();H1=(2*j1*j1*k*g0/c).upper()
    rate=(4*B*M*M).upper()
    source=(8*B*M*e0*H0+q*e0*H1+2*g*f0+2*M*f1).upper()
    dt=rim.ap(b-a);zz=((z+dt*source)*(dt*rate).exp()).upper()
    z1=zz/(2*c)+H0*e0/(2*c*c)
    form=[(z1/(p*c*c)+2*g*e0/(p*c**3)).upper(),
          (q*(z1/c+2*g*e0/(c*c))).upper(),
          (2*pp*(z1+g*e0/c)).upper()]
    # The commutator [D_r,S*d_u]=[D_s,S*d_u]=B*r*s*S*d_u
    # eliminates shear again at derivative order two.
    C1=arb(base['max_C']);ec=arb(base['EC_sup']);ed=arb(base['drift']);omega=3*k
    a1=j1*(k*g0/c+g0*g0/c**2)
    a2=j1*(k*k*g0/c+3*k*g0**2/c**2+2*g0**3/c**3)
    ddx=(ec+C1*ed)/qlo;ddxx=(omega*ec+g0*ed)/qlo
    fx=omega*residual+ddx*g+d0*a1
    fxx=omega**2*residual+ddxx*g+2*ddx*a1+d0*a2
    K1=H0;K2=4*j1**2*k*g0;K3=4*j1**3*k*k*g0/c
    extra=2*f0*K2/c+2*j1*(fx/c+f0*g0/c**2)*K1+4*j1**2*fxx
    H=K1+zz;rate2=(5*B*M*M).upper()
    forcing2=(10*B*M*e0*K2+8*B*(e0*H*H+2*M*H*zz)+q*e0*K3+extra).upper()
    ww=((w+dt*forcing2)*(dt*rate2).exp()).upper()
    z2=ww/(4*c*c)+K2*e0/(2*c**3)+H*zz/(2*c**3)+3*K1**2*e0/(4*c**4)
    # For F=2rs/(r+s), l1 norms of its first three partial-derivative
    # tensors are <=2,2/c,10/c². Differentiate its Hessian
    # -4/(r+s)^3 * (s,-r) outer (s,-r) for the last bound.
    form.append((pp*(2*z2+2*e0*h/c+2*(2*g+z1)*z1/c+10*e0*g*g/c**2)).upper())
    if not all(v.is_finite() for v in [*form,source,rate,zz,ww,forcing2]):raise ArithmeticError('Nonfinite material derivative')
    return zz,ww,form,dict(weighted_derivative=rim.enc(zz),weighted_second_derivative=rim.enc(ww),
            weighted_second_forcing=rim.enc(forcing2),forcing=rim.enc(source),coefficient=rim.enc(rate),
            original_label_state_error=rim.enc(e0),reference_gradient_bound=rim.enc(g),
            physical_residual_u=rim.enc(f1),true_to_nominal_shape_u=[rim.enc(y) for y in form])


def sample(c,y,x):
    # Evaluate each Fourier phase directly on the SAME interval x. It may
    # be a tiny true inverse-label bracket. Scalar trig has no iterative
    # rectangular complex wrapping across the 192 coefficients.
    C=arb(float(c[0].real));Y=arb(0);Cx=arb(0);Yx=arb(0);Cxx=arb(0);Yxx=arb(0);I=x
    for k,(ck,yk) in enumerate(zip(c[1:],y[1:],strict=True),1):
        ck=arb(float(ck.real));yk=arb(float(yk.imag));co=(2*k*x).cos();si=(2*k*x).sin()
        C+=2*ck*co;Cx-=4*k*ck*si;Cxx-=8*k*k*ck*co
        Y-=2*yk*si;Yx-=4*k*yk*co;Yxx+=8*k*k*yk*si
        I+=ck*si/(k*arb(float(c[0].real)))
    return C,Y,Cx,Yx,Cxx,Yxx,I


def endpoint(d,final,shape_err):
    ts=Q.from_float(float(d['t'][-1]));p=rim.ap(1+ts**4/64);pp=rim.ap(3*ts**2/16)
    q=(pp/p).sqrt();fy=d['field_time_jet'][-1,0];c,y=fy;J=arb(float(c[0].real));cf=arb(final['density_lower'])
    proposed=rim.Latitude(fy,ts,1).proposal(np.arange(129)*np.pi/256)
    lo=[];hi=[];inv=arb(0)
    for i,x in enumerate(proposed):
        x=arb(0) if i==0 else arb.pi()/2 if i==128 else arb(float(x))
        *_,u0=sample(c,y,x)
        ex=(J*abs(u0-arb.pi()*i/256)/cf).upper();inv=inv.max(ex)
        C,Y,Cx,Yx,Cxx,Yxx,_=sample(c,y,x+rim.sym(ex))
        if not C>0:raise ArithmeticError('Could not recover the unique nominal material label')
        Z=Y/(p*p*q);Zx=Yx/(p*p*q)
        pred=[-J*Cx/(p*C**3),q*J*(C*Zx-Z*Cx)/C**3,
              pp*J*(2*Z*Zx/C-Z**2*Cx/C**2-Cx)/C]
        Zxx=Yxx/(p*p*q);r=C+Z;s=C-Z
        ru=J*(Cx+Zx)/C;su=J*(Cx-Zx)/C
        ruu=J*J*((Cxx+Zxx)/C**2-(Cx+Zx)*Cx/C**3)
        suu=J*J*((Cxx-Zxx)/C**2-(Cx-Zx)*Cx/C**3)
        pred.append(-pp*(2*(s*s*ruu+r*r*suu)/(2*C)**2-4*(s*ru-r*su)**2/(2*C)**3))
        slots=[v+rim.sym(e) for v,e in zip(pred,shape_err,strict=True)]
        if not all(s.is_finite() for s in slots):raise ArithmeticError('Nonfinite marked shape derivative')
        lo.append([rim.low(w) for w in slots]);hi.append([rim.up(w) for w in slots])
    lo=np.array(lo);hi=np.array(hi);mr=slice(-2,0,-1);sign=np.array([-1,1,-1,1])
    return np.r_[lo,np.where(sign>0,lo[mr],-hi[mr])],np.r_[hi,np.where(sign>0,hi[mr],-lo[mr])],rim.enc(inv)


def main():
    ps=argparse.ArgumentParser()
    for k in ('config','parents','out'):ps.add_argument('--'+k,type=Path,required=True)
    a=ps.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    ctx.prec=cfg['bits'];tic=time.perf_counter_ns()
    doc=dict(status='entered',PDE=0,old_space_time_residual_cells_recomputed=0,old_frame_steps_recomputed=0,
             material_derivative_cells=0,closed_sphere_certificate=False)
    def save():
        doc['science_ns']=time.perf_counter_ns()-tic;f=out/'summary.tmp'
        f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    save()
    try:
        fields,path,source=read(a.parents/'0',cfg['parents'][0]);certificate,raw,coeff=read(a.parents/'1',cfg['parents'][1])
        if (source!=fields['readings'][1]['mass_definition'] or coeff!=certificate['directed_residual_file']
             or not certificate['all_time_Cauchy_comparison'] or not certificate['complete_marked_rim']):
            raise ValueError('Incomplete or different quartic mass/rim parents')
        with np.load(path,allow_pickle=False) as f:d={k:f[k].copy() for k in f.files}
        rim.inlet(d,fields['readings'][1]);z,w=initial(d);doc['initial_weighted_errors']=[rim.enc(z),rim.enc(w)]
        times=list(map(rim.R,d['t']));maxima=[arb(0)]*4;last=None;bounds=None
        table=out/'J12-quartic-original-material-derivative-cells.jsonl'
        with table.open('w') as of,raw.open() as inf:
            for i,line in enumerate(inf):
                row=json.loads(line);aa,bb=Q(row['left']),Q(row['right'])
                if row['number']!=i or [aa,bb]!=times[i:i+2]:raise ValueError('Incomplete actual time chain')
                z,w,bounds,s=propagate(d,row,aa,bb,z,w);last=row
                rec=dict(cell=i,t0=str(aa),t1=str(bb),**s)
                of.write(json.dumps(rec,allow_nan=False)+'\n');of.flush()
                maxima=[q.max(s).upper() for q,s in zip(maxima,bounds,strict=True)]
                doc['material_derivative_cells']=i+1;doc['actual_through']=str(bb)
                if i%20==0:save()
        if doc['material_derivative_cells']!=len(times)-1:raise ValueError('Missing physical source cells')
        lo,hi,inv=endpoint(d,last,bounds)
        rim_file=out/'J12-quartic-true-marked-first-original-label-second-form-derivatives.npz'
        np.savez_compressed(rim_file,lower=lo,upper=hi,order=np.array(['l_u','m_u','n_u','n_uu']),
                    pi_numerator=np.arange(256),pi_denominator=256,exact_time=str(times[-1]),
                    mass_input=source['sha256'],directed_cells_parent=coeff['sha256'])
        doc.update(endpoint_field=meta(rim_file),all_cells=meta(table),terminal_true_to_nominal_shape_u=[rim.enc(w) for w in bounds],
                   whole_prefix_true_to_nominal_shape_u=[rim.enc(w) for w in maxima],maximum_inverse_angle_error=inv,
                   status='completed true original-label first spatial derivative of the quartic J12 Cauchy exit')
        print('TRUE_J12_SECOND_FORM_MATERIAL_DERIVATIVES',doc['endpoint_field'],doc['terminal_true_to_nominal_shape_u'],flush=True)
        save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
