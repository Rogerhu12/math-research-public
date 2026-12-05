"""Give both complete marked spherical disks a genuine screw motion and test the new whole Cartesian surface at the original induced metric."""
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss

import r939_enlarge_both_true_spherical_metric_polar_openings_and_refit_the_complete_spindle_to_its_new_induced_reference as wide

caps,offsets,weak=wide.caps,wide.offsets,wide.weak
Jet,space,lie,hd=wide.Jet,wide.space,wide.lie,wide.hd
nodes,weights=leggauss(24)


def derivatives(x,S,h,p):
    sn=np.sin(x); cs=np.cos(x); A=S*cs
    square=A*A-p*p
    if np.any(square<=0):raise ValueError('screw radius vanishes')
    rho=np.sqrt(square);r=h*rho
    r1=-S*S*h*sn*cs/rho
    r2=-S*S*h*np.cos(2*x)/rho-S**4*h*(sn*cs)**2/rho**3
    if np.any(abs(r1)>=S):raise ValueError('axial metric factor vanishes')
    j=np.sqrt(S*S-r1*r1);j1=-r1*r2/j
    Z1=r*j/(h*A);Z2=Z1*(r1/r+j1/j+sn/cs)
    phi1=-p*h*Z1/r**2;phi2=-p*h*(Z2-2*Z1*r1/r)/r**2
    return r,r1,r2,j,Z1,Z2,phi1,phi2


def pitched(S,h,p,unit):
    X,y,z=unit
    if np.any(z.a[0]<=0):raise ValueError('reached the material angular cut')
    eta=X.asin();v=(y/z).atan();x=eta.a[0]
    r,r1,r2,j,Z1,Z2,b1,b2=derivatives(x,S,h,p)
    # Only the two position primitives use quadrature. The true integrands and
    # their analytic derivatives supply both material derivatives at each end.
    args=np.asarray(x)[...,None]*(1+nodes)/2
    vals=derivatives(args,S,h,p)
    Z=eta.chain(x*np.sum(vals[4]*weights,axis=-1)/2,Z1,Z2)
    b=eta.chain(x*np.sum(vals[6]*weights,axis=-1)/2,b1,b2)
    rad=eta.chain(r,r1,r2); az=v/h+b
    Y=np.stack(((Z+p*v).a,(rad*az.sin()).a,(rad*az.cos()-h*np.sqrt(S*S-p*p)).a),axis=-1)
    A=S*np.cos(x);t=az.a[0]
    er=np.stack((np.zeros_like(x),np.sin(t),np.cos(t)),axis=-1)
    et=np.stack((np.zeros_like(x),np.cos(t),-np.sin(t)),axis=-1)
    axis=np.zeros_like(er);axis[...,0]=1
    def mul(c,e):return np.asarray(c)[...,None]*e
    N=mul(j/S,er)+mul(p*r1/(S*A),et)-mul(r*r1/(h*S*A),axis)
    U=(mul(Z1,axis)+mul(r1,er)+mul(r*b1,et))/S
    V=(p*axis+mul(r/h,et))/A[...,None]
    return Y,np.stack((U,V,N),axis=-1)


def certificate(donor,coef,target,fraction,end):
    data=caps.cap_bound(donor,coef,target)[end]
    Q=lambda x:Fraction.from_float(float(x))
    slack=Fraction(1,10**9);S=Q(donor.cap.S)-slack;B=Fraction(1000,716)
    h0=Q(data['h_lower'])-slack; h1=Q(data['h_upper'])+slack
    a=Q(data['absolute_eta_upper'])+slack
    sn=a-a**3/6+a**5/120
    low=1-sn*sn;pitch=abs(Q(fraction))+slack
    branch=a/h0*(1+pitch/(low-pitch*pitch))
    if low<=pitch**2 or branch>=Fraction(314159,100000):raise ValueError('unverified angle or radius')
    nh=48;nd=48;max2=0
    for i in range(nh):
        hm=h0+(h1-h0)*i/nh; hp=h0+(h1-h0)*(i+1)/nh
        for j in range(nd):
            dm=low+(1-low)*j/nd; dp=low+(1-low)*(j+1)/nd
            peak=max(dm*(1-dm),dp*(1-dp))
            if dm<Fraction(1,2)<dp:peak=Fraction(1,4)
            inside=dm-pitch**2-hp**2*peak
            if inside<=0:raise ValueError('unverified axial tangent')
            top=1+max(hm**2*(2*dp-1),hp**2*(2*dp-1))
            max2=max(max2,top**2/(hm**2*inside))
    threshold=(S*B+1/(S*B))**2
    trace=np.sqrt(float(max2))
    return dict(curvature_upper=(trace+np.sqrt(max(0.,trace*trace-4)))/(2*float(S)),
                passes=bool(S*B>=1 and max2<threshold),h_range=[float(h0),float(h1)],
                upper_angle=float(branch),scaled_trace_square=[str(max2.numerator),str(max2.denominator)],
                threshold=[str(threshold.numerator),str(threshold.denominator)])


def change(z,donor,coef,plan,cfg):
    jets=z['jets'].copy();sizes=[0.,0.];fixed_error=0.;zero_error=0.;new_round=0.;frame_error=0.
    S=donor.cap.S;old_target=cfg['h_targets'][0]; target,pitch,widths=plan
    for it,t in enumerate(z['times']):
        if t==0:continue
        time=t*t*(3-2*t)
        for i,(h,R) in enumerate(donor.parameters(t)):
            side=2*i-1;theta=(donor.cap.pole-side*z['s'])/S
            ids=np.flatnonzero(theta<donor.flat+widths[i]);th=theta[ids]
            extra=np.maximum(0.,th-donor.flat);width=cfg['screw_saturation']
            tangent=np.tanh(extra/width)
            eff=Jet(np.minimum(th,donor.flat)+width*tangent,-side*(1-tangent*tangent)/S,
                    0.,-2*tangent*(1-tangent*tangent)/(width*S*S))
            az=Jet(side*z['u'][ids]-donor.cap.phase[i],0.,side)
            alpha,beta=offsets.time_vector(t,coef)[i,0];alpha,beta=Jet(alpha),Jet(beta)
            unit=offsets.tilt((eff.sin()*az.cos(),eff.sin()*az.sin(),eff.cos()),alpha,beta)
            pole=offsets.tilt((Jet(0.),Jet(0.),Jet(1.)),alpha,beta)
            H0=(1-time)*h+time*old_target[i]; H=(1-time)*h+time*target[i]
            p=S*pitch[i]*time
            old,_=offsets.spindle(S,H0,unit);old_p,_=offsets.spindle(S,H0,pole)
            if it==1:
                q0,_=pitched(S,H0,0.,unit)
                zero_error=max(zero_error,float(np.max(abs(q0-old))))
            _,f0=pitched(S,H0,0.,pole);newp,f1=pitched(S,H,p,pole)
            new,_=pitched(S,H,p,unit)
            rot=f0@f1.T; frame_error=max(frame_error,float(abs(rot.T@rot-np.eye(3)).max()))
            old[0]-=old_p[0];new[0]-=newp[0]; new=new@rot.T
            gate=caps.polar.radial_gate(th,side,S,donor.flat,donor.flat+widths[i])
            delta=caps.polar.multiply(gate,new-old)@R.T
            jets[it][:,ids]+=delta
            hard=th<donor.verified
            old_abs=old[:,hard]@R.T;old_abs[0]+=z['poles'][it,i]
            fixed_error=max(fixed_error,float(abs(old_abs-z['jets'][it][:,ids[hard]]).max()))
            P=space.lib.cap.tangent(jets[it][:,ids[hard]])
            G=space.tr(P)@P;G[:,0,0]-=1;G[:,1,1]-=(S*np.sin(th[hard]))**2
            new_round=max(new_round,float(abs(G).max()))
            sizes[i]=max(sizes[i],float(np.linalg.norm(delta[0,hard],axis=1).max()))
    if max(zero_error,fixed_error,new_round,frame_error)>1.e-8:
        raise ArithmeticError(dict(zero=zero_error,restored=fixed_error,round=new_round,frame=frame_error))
    return {**z,'jets':jets},dict(zero_pitch=zero_error,old_hard=fixed_error,new_round=new_round,
                                      pole_frame=frame_error,hard_changes=sizes)


def run(cfg,out):
    donor=offsets.Donors(cfg)
    with np.load('before/offset-world-1/new-spindle-0.npz') as f:coef=f['coef'].copy()
    base=[space.des.arrays(cfg['physical_file_template'].format(i=i)) for i in range(5)]
    for source in base:source['whiten']=space.des.whiten(source['jets'][0])
    rep=dict(parent=cfg['screw_parent'],candidates=[],steps=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2,default=lambda x:x.item())+'\n')
    def score(stats):return max(p['e']+.25*p['k']+1.5*max(p['ball'],0.) for p in stats)
    best=np.inf;worlds=None;save()
    for k,plan in enumerate(cfg['screw_plans']):
        bounds=[certificate(donor,coef,plan[0],plan[1][i],i) for i in range(2)]
        actual=[];checks=[]
        for iz,source in enumerate(base):
            trial,diag=change(source,donor,coef,plan,cfg)
            actual.append(trial);checks.append(diag)
            progress=out/f'recovered-candidate-{k}-{iz}.npz'
            np.savez_compressed(progress,**{key:trial[key] for key in ('s','u','times','jets','G','poles','pole_normals')})
            rep['pending']=dict(index=k,completed_layout=iz,diagnostics=checks,certificates=bounds);save()
        stats=[wide.geometry(z,cfg) for z in actual]
        rep['candidates'].append(dict(plan=plan,certificates=bounds,six=checks,geometry=stats));save()
        print('SCREW_CAP_CANDIDATE',json.dumps(dict(index=k,bounds=[x['curvature_upper'] for x in bounds],
            checks=checks[0],e=max(p['e'] for p in stats),k=max(p['k'] for p in stats),
            ball=max(p['ball'] for p in stats))),flush=True)
        if all(x['passes'] for x in bounds) and score(stats)<best:
            best=score(stats);worlds=actual;rep['selected']=k
            for i,z in enumerate(worlds):np.savez_compressed(out/f'screw-start-{i}.npz',
                **{key:z[key] for key in ('s','u','times','jets','G','poles','pole_normals')})
            save()
    if worlds is None:raise ValueError('no cap pair passed its full normal-curvature budget')
    for z in worlds:
        knots=space.lib.knots(dict(deform_end=donor.cap.pole-donor.cap.S*donor.flat-.012,deform_cells=cfg['screw_cells']))
        z['basis']=space.lib.material_basis(z['s'],z['u'],knots,cfg['screw_angles'],lie.orders)
        hd.setup(z);z['quad']=weak.integration_weights(z);z['weak_tests']=list(weak.tests(z,cfg))
    for k in range(cfg['screw_steps']):
        old=[hd.short(v) for v in space.aggregate(worlds,cfg)];best=score(old);step=None
        x,model=weak.collect(worlds,cfg['weak_training'],cfg,out,k)
        item=dict(model=model,trials=[],accepted=None);rep['steps'].append(item);save()
        for a in cfg['weak_scales']:
            trial=[lie.advance(z,x,a) for z in worlds]
            values=[hd.short(v) for v in space.aggregate(trial,cfg)]
            item['trials'].append(dict(scale=a,geometry=values));save()
            if max(v['e'] for v in values)<=max(v['e'] for v in old)+.00005 and score(values)<best-1.e-7:
                best=score(values);step=a
        item['accepted']=step;save()
        print('SCREW_CAP_STEP',json.dumps(dict(index=k,accepted=step,
            metric=[max(v['e'] for v in cand['geometry']) for cand in item['trials']])),flush=True)
        if step is None:break
        worlds=[lie.advance(z,x,step) for z in worlds]
        for i,z in enumerate(worlds):np.savez_compressed(out/f'screw-accepted-{k}-{i}.npz',
            **{key:z[key] for key in ('s','u','times','jets','G','poles','pole_normals')})
    rep['final']=[wide.geometry(z,cfg) for z in worlds]
    for i,z in enumerate(worlds):np.savez_compressed(out/f'screw-spindle-{i}.npz',
            **{key:z[key] for key in ('s','u','times','jets','G','poles','pole_normals')})
    save();print('SCREW_CAP_FINAL',json.dumps(rep['final']),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
