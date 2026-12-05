"""Reshape the genuine initial body as well as all later frames on two projected open sleeves."""
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
from flint import arb,ctx

import r939_transport_the_actual_initial_spindle_in_signed_normal_coordinates_of_its_two_moving_helicoidal_donors_and_fit_the_complete_metric as normal


dom,rim,wide,Jet=normal.dom,normal.rim,normal.wide,normal.Jet
screw=normal.screw
ctx.prec=160


def exact(x):
    f=Fraction.from_float(float(x))
    return arb(f.numerator)/f.denominator


def guard(donor,coef,plan,cfg):
    cap=donor.cap
    limit=arb(23)/2000
    S=exact(cap.S)
    H=coef.reshape(3,2,2,2)
    cert=[]
    for side in range(2):
        h0=exact(cap.h[side])+arb(0,1e-12)
        hp=[h0+exact(v) for v in donor.history['pose'][:,5+side]]
        hp.extend([h0,h0+exact(donor.join)*(exact(donor.gap)-exact(cap.ell))*exact(donor.initial[5+side]),
                   exact(plan[0][side]),exact(cfg['h_targets'][0][side])])
        hmax=max(h.upper() for h in hp)
        hmin=min(h.lower() for h in hp)
        tilt=sum(abs(exact(v)) for v in H[:,side,0].ravel())
        ell=abs(exact(plan[1][side]))+arb(1)/10**10
        for cut in cfg['projected_material_cuts']:
            beta=exact(cut)
            theta=beta+tilt
            sn,cs=theta.sin(),theta.cos()
            margin=cs**2*(1-hmax**2*sn**2)-ell**2
            dsq=1-(h0*beta.sin())**2
            if not (hmin>0 and theta<arb.pi()/2 and cs**2>ell**2 and margin>arb(1)/150 and dsq>0 and beta<h0*arb.pi()):
                continue
            azimuth_bound=theta/hmin+theta*ell/(hmin*(cs**2-ell**2))
            if not azimuth_bound<arb.pi():
                continue
            D=dsq.sqrt()
            axial=S*D-limit*h0
            rad=S*h0*beta.cos()-limit
            if not (rad>0 and axial>0):
                continue
            # The blend uses a wider regular donor than the literal common open patch.
            good=None
            eps=arb(359)/500
            for hard in cfg['curvature_material_cuts']:
                if hard>=cut-.004:continue
                ba=exact(hard)
                gamma=ba+tilt
                d=gamma.cos()**2
                candidates=[]
                steps=24
                for j in range(steps):
                    lo=hmin+(hmax-hmin)*j/steps
                    hi=hmin+(hmax-hmin)*(j+1)/steps
                    I=d*(1-hi**2*(1-d))-ell**2
                    if not I>0:break
                    Delta=max((u**2+1/(u**2)+4*ell**2-2).upper() for u in (lo,hi))/I
                    candidates.append((((4+Delta).sqrt()+Delta.sqrt())/(2*S)).upper())
                if len(candidates)!=steps:continue
                B=max(candidates)
                if B*eps<1 and B*(2*S*ba)<arb.pi():
                    good=(hard,B.upper());break
            if good is None:continue
            cert.append(dict(side=side,beta=cut,hard_beta=good[0],hard_curvature_upper=str(good[1]),
                             helical_regular_lower=str(margin.lower()),
                             initial_meridian_derivative_lower=str(axial.lower()),full_screw_azimuth_upper=str(azimuth_bound.upper()),
                             true_horizontal_radius_lower=str(rad.lower()),initial_h=str(h0),all_h_max=str(hmax)))
            break
        else:
            raise ValueError("no entire extended donor parameter disk cleared its regularity margin")
    return cert


def fit_registration(donor,cfg):
    order=cfg['registration_modes']
    coeffs=[]
    report=[]
    for side in range(2):
        sg=2*side-1
        systems=[]
        data=[]
        for i in range(5):
            with np.load(f'normal/normal-coordinate-spindle-{i}.npz') as z,np.load(f'normal/normal-parameters-{i}-0.39-{side}.npz') as raw:
                j=raw['idx']
                theta=(donor.cap.pole-sg*z['s'][j])/donor.cap.S
                u=sg*z['u'][j]-donor.cap.phase[side]
                x=(theta-donor.verified)*donor.cap.S/.39
                A=np.column_stack([np.ones_like(u)]+[op(k*u) for k in range(1,order+1) for op in (np.cos,np.sin)])
                systems.append(x[:,None]**3*A)
                dv=(raw['azimuth'][0]-u+np.pi)%(2*np.pi)-np.pi
                data.append(np.column_stack((raw['theta'][0]-theta,dv)))
        X=np.vstack(systems)
        Y=np.vstack(data)
        K=np.linalg.lstsq(X,Y,rcond=1.e-11)[0]
        modes=np.r_[0,np.repeat(np.arange(1,order+1),2)]
        def bound(A):
            vals=[[abs(Fraction.from_float(float(x))) for x in row] for row in A]
            S=Fraction.from_float(float(donor.cap.S))
            w=Fraction.from_float(.39)
            return sum(sum(row)*(3*S/w+int(k)) for row,k in zip(vals,modes))
        raw_bound=bound(K)
        factor=min(1.,.62/max(1.e-10,float(raw_bound)))
        K=np.rint(K*factor*(2**35))/(2**35)
        lip=bound(K)
        if not lip<Fraction(63,100):
            raise ArithmeticError("the dyadic registration could fold a material latitude")
        coeffs.append(K)
        report.append(dict(side=side,coefficients=K.tolist(),derivative_bound=[str(lip.numerator),str(lip.denominator)],
                           numerical_bound=float(lip),samples=len(X),max_angle_error=np.max(abs(X@K-Y),axis=0).tolist()))
    return coeffs,report


def labels(theta,v,r,coeff):
    waves=[Jet(np.ones_like(v.a[0]))]
    for k in range(1,(len(coeff)+1)//2):
        waves.extend([(k*v).cos(),(k*v).sin()])
    ans=[theta,v]
    for j in range(2):
        vals=waves[0]*coeff[0,j]
        for i in range(1,len(waves)):vals=vals+waves[i]*coeff[i,j]
        ans[j]=ans[j]+r*r*r*vals
    return ans


def load_geometry(donor,coef,cfg,cert,regs):
    worlds=[screw.space.des.arrays(f'normal/normal-coordinate-spindle-{i}.npz') for i in range(5)]
    prepared=[[],[]]
    for i,z in enumerate(worlds):
        z['whiten']=screw.space.des.whiten(z['jets'][0])
        ends=[[],[]]
        for side in range(2):
            sg=2*side-1
            theta=(donor.cap.pole-sg*z['s'])/donor.cap.S
            distance=donor.cap.S*(theta-donor.verified)
            ids=np.flatnonzero((distance>=0)&(distance<.39))
            theta=Jet(theta[ids],-sg/donor.cap.S,0.)
            az0=Jet(sg*z['u'][ids]-donor.cap.phase[side],0.,sg)
            dx=Jet(distance[ids],-sg,0.)
            th,az=labels(theta,az0,dx*(1/.39),regs[side])
            beta=cert[side]['beta']
            take=np.flatnonzero(th.a[0]<beta)
            ids=ids[take]
            th,az=[Jet.array(q.a[:,take]) for q in (th,az)]
            if not len(ids):raise ValueError("no registered donor points were inside the bounded window")
            args=(donor,cfg['h_targets'][0],coef,cfg['screw_plans'][3],side)
            donor_fields=[]
            compressed_fields=[]
            for it,t in enumerate(z['times']):
                H,E,_=rim.analytic_donor_fields(*args,t,th,az,z['poles'][it,side])
                if it==0:
                    difference=z['jets'][0][:,ids]-H
                    square=normal.dotjet(difference,difference)
                    discrepancy=float(np.sqrt(np.max(square[0])))
                    A0=E
                    core=.00575
                    length=.0115-core
                    factor=np.zeros_like(square)
                    outer=np.flatnonzero(square[0]>core*core)
                    if len(outer):
                        rad=rim.sqrt_jet(Jet.array(square[:,outer]))
                        value=(rad-core)/length
                        y=np.tanh(value.a[0])
                        b=core+length*value.chain(y,1-y*y,-2*y*(1-y*y))
                        factor[:,outer]=(1-b/rad).a
                    excess=screw.caps.polar.multiply(factor,difference)
                L=dom.product(E,dom.tr(A0),np.matmul)
                compressed_fields.append(H+dom.product(L,excess,rim.apply_matrix))
                donor_fields.append(H)
            sg=2*side-1
            distance=donor.cap.pole-sg*z['s'][ids]-donor.cap.S*donor.verified
            angular_gate=wide.smooth_cut(th,cert[side]['hard_beta'],beta)
            base_gate=angular_gate*wide.smooth_cut(Jet.array(square),.009**2,.0115**2)
            det=-donor.cap.S*(th.a[1]*az.a[2]-th.a[2]*az.a[1])
            slope=-sg*donor.cap.S*th.a[1]
            close=distance>1.e-7
            diag=dict(count=len(ids),beta=beta,hard_beta=cert[side]['hard_beta'],min_pullback_determinant=float(min(det)),
                      min_outward_radial_derivative=float(min(slope)),max_initial_spatial_difference_before_gate=discrepancy,
                      min_exterior_foot_minus_old_cut=float(min(th.a[0,close]-donor.verified)) if np.any(close) else None,
                      min_fixed_radius_longitude_derivative=float(min(det/slope)) if np.all(slope>0) else None)
            wind=[]
            for s in np.unique(z['s'][ids]):
                js=np.flatnonzero(z['s'][ids]==s)
                if len(js)!=len(np.unique(z['u'])):continue
                order=js[np.argsort(z['u'][ids[js]])]
                ph=az.a[0,order]
                delta=(np.roll(ph,-1)-ph+np.pi)%(2*np.pi)-np.pi
                wind.append([float(s),float(sg*np.sum(delta)/(2*np.pi))])
            diag['winding_complete_circles']=wind
            dx=Jet(distance,-sg,0)
            ends[0].append((ids,dx,base_gate,np.stack(donor_fields),diag,square[0]<=.009**2))
            ends[1].append((ids,dx,angular_gate,np.stack(compressed_fields),diag,square[0]<=.00575**2))
        for bucket,result in zip(prepared,ends):bucket.append(result)
    return worlds,prepared


def make_worlds(worlds,prepared,rule):
    altered=[]
    columns=[]
    audit=[]
    keep,stop=rule
    for z,ends in zip(worlds,prepared):
        Y=z['jets'].copy()
        col=np.zeros_like(Y)
        di=[]
        for ids,distance,guard,H,diag,pure in ends:
            gate=guard*wide.smooth_cut(distance,keep,stop)
            exact_here=gate.a[0]>=1-3.e-15
            # The certificate of a true exact open patch uses the literal constant plateaus of all three cutoffs.
            literal=pure&(guard.a[0]==1.)&(distance.a[0]<=keep)&(gate.a[0]==1.)
            swap=H-z['jets'][:,:,ids]
            for i,t in enumerate(z['times']):
                Y[i][:,ids]+=screw.caps.polar.multiply(gate.a,swap[i])
                col[i][:,ids]=t*t*(3-2*t)*screw.caps.polar.multiply((gate*(1-gate)).a,swap[i])
            di.append({**diag,'literal_sites':int(sum(literal)),'numerical_unit_gate_sites':int(sum(exact_here)),
                       'furthest_literal_sample':float(max(distance.a[0,literal])) if np.any(literal) else None,
                       'min_position_metric':None,'max_ungated_shared_gram_error':None})
            full_rings=[]
            for station in np.unique(z['s'][ids]):
                ring=z['s']==station
                local=z['s'][ids]==station
                if np.sum(local)==np.sum(ring) and np.all(literal[local]):
                    full_rings.append([float(station),float(np.median(distance.a[0,local])),int(np.sum(local))])
            di[-1]['whole_sampled_material_rings_in_exact_patch']=full_rings
            if np.any(literal):
                tangent=Y[:,1:3,ids[literal],:].transpose(0,2,3,1)
                initial=dom.tr(tangent[0])@tangent[0]
                white0=np.linalg.cholesky(np.linalg.inv(initial))
                normalized=tangent@white0
                Tensor=dom.tr(normalized)@normalized
                di[-1]['min_position_metric']=float(np.min(np.linalg.eigvalsh(initial)))
                di[-1]['max_ungated_shared_gram_error']=float(np.max(abs(np.linalg.eigvalsh(Tensor)-1)))
        P=Y[0,1:3].transpose(1,2,0)
        G=dom.tr(P)@P
        alt={**z,'jets':Y,'G':G,'whiten':screw.space.des.whiten(Y[0])}
        actual=np.linalg.norm(Y[0,0]-z['jets'][0,0],axis=1)
        if max(actual)>.01150000003:
            raise ValueError("bounded displacement of the actual initial body was lost")
        relative=dom.tr(z['whiten'])@G@z['whiten']
        audit.append(dict(ends=di,maximum_initial_displacement=float(max(actual)),
                          initial_reference_change=float(np.max(abs(np.linalg.eigvalsh(relative)-1))),
                          minimum_initial_gram_eigenvalue=float(np.min(np.linalg.eigvalsh(G)))))
        altered.append(alt)
        columns.append([col])
    return altered,columns,audit


def peaks(vals):return [max(v[key] for v in vals) for key in ('e','k','ball')]


def run(cfg,out):
    donor=screw.offsets.Donors(cfg)
    with np.load('before/offset-world-1/new-spindle-0.npz') as f:coef=f['coef'].copy()
    cert=guard(donor,coef,cfg['screw_plans'][3],cfg)
    report=dict(regularity=cert,parent=47562719643,new_radius=cfg['radius'],prototypes=[],trials=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    regs,report['registration']=fit_registration(donor,cfg)
    save()
    worlds,prepared=load_geometry(donor,coef,cfg,cert,regs)
    report['old_at_new_radius']=[wide.geometry(z,cfg) for z in worlds]
    def score(vals):return float(np.dot(peaks(vals),[1.,cfg['domain_bend_weight'],cfg['domain_ball_weight']]))
    best=None
    for idx,(mode,rule) in enumerate(cfg['patch_rules']):
        ys,cs,audit=make_worlds(worlds,prepared[mode],rule)
        vals=[wide.geometry(z,cfg) for z in ys]
        report['prototypes'].append(dict(index=idx,mode=mode,rule=rule,geometry=vals,coverage=audit))
        save()
        print('REBUILT_ACTUAL_INITIAL',idx,json.dumps(dict(mode=mode,rule=rule,peaks=peaks(vals),
              initial_displacement=max(v['maximum_initial_displacement'] for v in audit),
              literal_positions=sum(d['literal_sites'] for v in audit for d in v['ends']),
              literal_metric_peak=max(d['max_ungated_shared_gram_error'] or 0 for v in audit for d in v['ends']))),flush=True)
        if best is None or score(vals)<best[0]:
            best=(score(vals),idx,ys,cs)
            for i,z in enumerate(ys):
                np.savez_compressed(out/f'projected-initial-body-{i}.npz',
                    **{key:z[key] for key in ('s','u','times','jets','G','poles','pole_normals')})
    base,idx,ys,cs=best
    report['frozen_reference_prototype']=idx
    edge=donor.cap.pole-donor.cap.S*(donor.verified+.0004)-cfg['patch_rules'][idx][1][0]
    marks,hard=dom.material.locate(ys,edge,cfg)
    report['marks']=marks
    report['hard_observed_peaks']=hard
    save()
    x,result=dom.fit(ys,cs,marks,edge,cfg,out)
    report['model']=result
    save()
    print('REBUILT_FIXED_METRIC_MODEL',json.dumps(result),flush=True)
    if result['status'] not in ('Solved','AlmostSolved'):return
    moves=[]
    for z,fields in zip(ys,cs):
        vals=[]
        for it,t in enumerate(z['times']):
            J=dom.columns(z,it,fields,marks,edge)
            vals.append(np.einsum('knjc,j->knc',J,x))
        moves.append(np.stack(vals))
    chosen=base
    for scale in cfg['domain_scales']:
        trial=[{**z,'jets':z['jets']+scale*v} for z,v in zip(ys,moves)]
        vals=[wide.geometry(z,cfg) for z in trial]
        report['trials'].append(dict(scale=scale,layouts=vals,peaks=peaks(vals)))
        if score(vals)<chosen:
            chosen=score(vals)
            report['selected']=dict(scale=scale,peaks=peaks(vals),layouts=vals)
            for i,z in enumerate(trial):
                np.savez_compressed(out/f'fixed-new-reference-spindle-{i}.npz',
                    **{key:z[key] for key in ('s','u','times','jets','G','poles','pole_normals')})
        save()
        print('REBUILT_FIXED_METRIC_TRIAL',scale,json.dumps(peaks(vals)),flush=True)
    print('REBUILT_SPINDLE_FINAL',json.dumps(report.get('selected')),flush=True)


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
