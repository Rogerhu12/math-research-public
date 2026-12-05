"""Carry a nonconstant spherical-belt metric across two parabolic wings on each true moving cap."""
import json
import sys
from pathlib import Path

import numpy as np
from flint import arb

import r939_change_the_actual_initial_spindle_and_its_later_focal_witnesses_with_uniformly_bounded_periodic_material_quadratics as focal


prior=focal.prior
parent=prior.parent
screw,dom,wide,Jet=prior.screw,prior.dom,prior.wide,prior.Jet
exact=parent.exact
one=arb(1)


def a_fields(x,rule):
    cut,width,constant=rule
    t=np.maximum(0.,(np.abs(x)-cut)/width)
    w=np.minimum(t,1.)
    tail=np.maximum(t-1.,0.)
    smooth=w**3*(10-15*w+6*w*w)
    first=w**4*(2.5-3*w+w*w)+tail
    second=w**5*(.5-.5*w+w*w/7)+.5*tail+.5*tail**2
    return (np.cos(x)+constant*width**2*second,
            -np.sin(x)+np.sign(x)*constant*width*first,-np.cos(x)+constant*smooth)


def radial(x,S,h,p,rule):
    a,ap,app=a_fields(x,rule)
    A=S*a; A1=S*ap; A2=S*app
    base=A*A-p*p
    if not np.all(base>0):raise ValueError('the varying helicoidal radius vanishes')
    root=np.sqrt(base);r=h*root
    r1=h*A*A1/root
    r2=h*((A1*A1+A*A2)/root-(A*A1)**2/root**3)
    if not np.all(abs(r1)<S):raise ValueError('the axial velocity reaches zero')
    j=np.sqrt(S*S-r1*r1);j1=-r1*r2/j
    Z1=r*j/(h*A);Z2=Z1*(r1/r+j1/j-A1/A)
    ph1=-p*h*Z1/(r*r);ph2=-p*h*(Z2-2*Z1*r1/r)/(r*r)
    return a,r,r1,r2,j,Z1,Z2,ph1,ph2


def disk(S,h,p,eta,v,rule):
    x=eta.a[0]
    a,r,r1,r2,j,Z1,Z2,ph1,ph2=radial(x,S,h,p,rule)
    edge,width,_=rule
    tail=abs(x)
    Z=np.zeros_like(x);ph=np.zeros_like(x)
    cuts=(np.zeros_like(x),np.minimum(tail,edge),np.minimum(tail,edge+width),tail)
    for left,right in zip(cuts,cuts[1:]):
        width1=(right-left)/2
        nodes=left[...,None]+width1[...,None]*(1+screw.nodes)
        vals=radial(nodes,S,h,p,rule)
        Z+=width1*np.sum(screw.weights*vals[5],axis=-1)
        ph+=width1*np.sum(screw.weights*vals[7],axis=-1)
    Z=eta.chain(np.sign(x)*Z,Z1,Z2);ph=eta.chain(np.sign(x)*ph,ph1,ph2)
    rho=eta.chain(r,r1,r2)
    psi=v/h+ph
    Y=np.stack(((Z+p*v).a,(rho*psi.sin()).a,(rho*psi.cos()-h*np.sqrt(S*S-p*p)).a),axis=-1)
    A=S*a;t=psi.a[0]
    normal=np.stack((-rho.a[0]*r1/(h*S*A),j*np.sin(t)/S+p*r1*np.cos(t)/(S*A),
                     j*np.cos(t)/S-p*r1*np.sin(t)/(S*A)),axis=-1)
    return Y,normal


def primitive(x,c,w):
    if x<=c:return [arb(0)]*3
    t=(x-c)/w
    if t>=1:
        v=t-1
        return [one,arb(1)/2+v,arb(1)/7+v/2+v**2/2]
    if t<0 or t>1:raise ValueError('interval endpoint does not select a taper branch')
    return [t**3*(10-15*t+6*t*t),t**4*(arb(5)/2-3*t+t*t),t**5*(arb(1)/2-t/2+t*t/7)]


def certify(donor,rule,target,pitches,cfg):
    c,w,C=map(exact,rule)
    beta=exact(donor.verified);S=exact(donor.cap.S)
    r=exact(cfg['radius'])
    details=[]
    for side in range(2):
        h0=exact(donor.cap.h[side])+arb(0,1e-12)
        hend=exact(target[side])
        low=min(h0.lower(),hend.lower());high=max(h0.upper(),hend.upper())
        ell=abs(exact(pitches[side]))
        B=arb(0);det=arb(1);lam=one;max_neg=arb(0);min_wing=arb(100)
        for j in range(128):
            lo=beta*j/128;hi=beta*(j+1)/128
            x=lo.union(hi)
            # All three primitives of the monotone taper are nondecreasing on positive x.
            left=primitive(lo,c,w);right=primitive(hi,c,w)
            Q,Q1,Q2=[l.union(z) for l,z in zip(left,right)]
            cs=x.cos();sn=x.sin()
            a=cs+C*w**2*Q2;ap=-sn+C*w*Q1;app=-cs+C*Q
            lam=max(lam,(1+C*w**2*Q2/cs).upper())
            det=min(det,(1+a*ap*x.tan()-((x.tan()+ap/a)*beta.tan())**2).lower())
            if lo>c+w:min_wing=min(min_wing,(app/(S*S*a)).lower())
            max_neg=max(max_neg,(app/(S*S*a)).upper())
            for k in range(20):
                h=(low+(high-low)*k/20).union(low+(high-low)*(k+1)/20)
                e=arb(0).union(ell)
                sq=a*a*(1-h*h*ap*ap)-e*e
                if not sq>0:raise ValueError('the whole disk did not retain a positive meridian velocity')
                mu=sq.sqrt()/(h*a*a);nu=e/(h*a*a)
                b11=(app/a-nu**2)/mu;b22=-mu
                b=(abs(b11+b22)+((b11-b22)**2+4*nu**2).sqrt())/(2*S)
                B=max(B,b.upper())
        length=S*beta*lam
        az=beta/low*(1+ell/(beta.cos()**2-ell**2))
        # Initial pitch vanishes. The two axial integrands only differ beyond c.
        dx=beta-c
        sin=beta.sin()
        zden=(1-h0*h0*sin*sin).sqrt()
        if not c.sin()>C*dx or not zden>0:raise ValueError('initial meridian slope bound failed')
        dr=S*h0*C*dx**2/2
        dz=S*h0**2*sin*C*dx**2/(2*zden)
        movement=(dr*dr+dz*dz).sqrt().upper()
        aturn=(1/(1+r*B)).acos()
        if B*length<aturn:
            M=(r*r+2*(1+r*B)*(1-(B*length).cos())/(B*B)).sqrt()
        else:
            M=length+(((1+r*B)**2-1).sqrt()-aturn)/B
        ok=bool(B*r<1 and 2*B*length<arb.pi() and az<arb.pi() and det>0 and min_wing>0
                and movement<exact(cfg['wing_initial_flat']))
        details.append(dict(ok=ok,B=str(B),metric_stretch=str(lam),length=str(length.upper()),
                            polar_center_radius=str(M.upper()),concave_level_determinant=str(det),
                            negative_curvature_magnitude_lower=str(min_wing),negative_curvature_magnitude_upper=str(max_neg),
                            azimuth_upper=str(az.upper()),initial_disk_movement_upper=str(movement)))
    req=max((r+arb(details[i]['polar_center_radius'])+arb(details[1-i]['length'])).upper() for i in range(2))
    return dict(disks=details,required_pole_chord=str(req),both_clear=bool(req<arb('2.54599835') and all(v['ok'] for v in details)))


def apply_wings(z,donor,coef,cfg,rule,target,pitches,join):
    Y=z['jets'].copy()
    S=donor.cap.S
    a=donor.verified
    metrics=[];seam=[];wings=[];changes=[]
    old_plan=cfg['screw_plans'][3]
    for end in (0,1):
        h_initial=donor.parameters(0.)[end][0]
        if abs(h_initial-donor.cap.h[end])>1.e-12:raise ValueError('the supplied initial anisotropy is inconsistent')
        side=2*end-1
        theta=(donor.cap.pole-side*z['s'])/S
        dist=S*(theta-a);ids=np.flatnonzero(dist<join[1])
        th=theta[ids];az=Jet(side*z['u'][ids]-donor.cap.phase[end],0.,side)
        x=np.maximum(0.,th-a);span=cfg['wing_clock_scale']
        y=np.tanh(x/span)
        eff=Jet(np.minimum(th,a)+span*y,-side*(1-y*y)/S,0.,-2*y*(1-y*y)/(span*S*S))
        unit=(eff.sin()*az.cos(),eff.sin()*az.sin(),eff.cos())
        eta=unit[0].asin();v=(unit[1]/unit[2]).atan()
        w=wide.smooth_cut(Jet(dist[ids],-side,0.),join[0],join[1])
        hard=th<=a
        nneg=sum(hard&(abs(eta.a[0])>rule[0]+rule[1]))
        wingmax=0.;gram=0.;oldmax=0.;moved=0.
        for it,t in enumerate(z['times']):
            time=t*t*(3-2*t)
            h,R=donor.parameters(t)[end]
            h_old=(1-time)*h+time*old_plan[0][end]
            h_base=(1-time)*h+time*cfg['h_targets'][0][end]
            h_new=(1-time)*h_initial+time*target[end]
            p_old=S*old_plan[1][end]*time;p_new=S*pitches[end]*time
            alpha,beta=screw.offsets.time_vector(t,coef)[end,0]
            ab=(Jet(alpha),Jet(beta))
            sphere=screw.offsets.tilt(unit,*ab)
            center=screw.offsets.tilt((Jet(0.),Jet(0.),Jet(1.)),*ab)
            old,_=screw.pitched(S,h_old,p_old,sphere)
            old_p,F_old=screw.pitched(S,h_old,p_old,center)
            _,F0=screw.pitched(S,h_base,0.,center)
            old[0]-=old_p[0]
            old=old@(R@F0@F_old.T).T
            old[0]+=z['poles'][it,end]
            new,N=disk(S,h_new,p_new,eta,v,rule)
            # At the pole the warped and round profiles agree on a whole chart.
            _,F_new=screw.pitched(S,h_new,p_new,(Jet(0.),Jet(0.),Jet(1.)))
            new=new@(R@F0@F_new.T).T
            new[0]+=z['poles'][it,end]
            diff=new-old
            if it==0:
                gate=w*wide.smooth_cut(Jet.array(parent.normal.dotjet(diff,diff)),cfg['wing_initial_flat']**2,cfg['wing_initial_end']**2)
                moved=float(np.max(np.linalg.norm(gate.a[0,:,None]*diff[0],axis=1)))
                if moved>cfg['wing_initial_end']+1.e-10:raise ValueError('lost the initial movement budget')
                if not np.all(gate.a[0,hard]==1.):raise ValueError('part of the hard disk was cut away')
            oldmax=max(oldmax,float(abs(old[:,hard]-z['jets'][it][:,ids[hard]]).max()))
            Y[it][:,ids]+=screw.caps.polar.multiply(gate.a,diff)
            P=Y[it][1:3,ids[hard]].transpose(1,2,0)
            H=dom.tr(P)@P
            dEta=eta.a[1:3,hard].T;dV=v.a[1:3,hard].T
            scale=a_fields(eta.a[0,hard],rule)[0]
            G=S*S*(dEta[:,:,None]*dEta[:,None,:]+scale[:,None,None]**2*dV[:,:,None]*dV[:,None,:])
            W=np.linalg.cholesky(np.linalg.inv(G));err=abs(np.linalg.eigvalsh(dom.tr(W)@H@W)-1)
            gram=max(gram,float(err.max()))
            if nneg:
                mask=abs(eta.a[0,hard])>rule[0]+rule[1]
                wingmax=max(wingmax,float(err[mask].max()))
        if oldmax>3.e-7 or gram>1.e-7:raise ValueError(f'registered hard disk mismatch: {oldmax}, {gram}')
        metrics.append(gram);seam.append(oldmax);wings.append([int(nneg),wingmax]);changes.append(moved)
    return focal.anchored(z,Y),dict(hard_relative=metrics,old_six_jet=seam,negative_sites=wings,initial_displacement=changes)


def run(cfg,out):
    donor=screw.offsets.Donors(cfg)
    with np.load('before/offset-world-1/new-spindle-0.npz') as f:coef=f['coef'].copy()
    worlds=[screw.space.des.arrays(f'focal/moving-initial-focal-{j}.npz') for j in range(5)]
    report=dict(parent=47567739696,items=[],radius=cfg['radius'])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save();best=None
    for k,rule in enumerate(cfg['wing_profiles']):
        target,pitches=cfg['wing_poses'][k]
        cert=certify(donor,rule,target,pitches,cfg)
        item=dict(rule=rule,target=target,pitches=pitches,certificate=cert,trials=[])
        report['items'].append(item);save()
        print('PARABOLIC_WING_CERT',k,json.dumps(cert),flush=True)
        if not cert['both_clear']:continue
        for j,join in enumerate(cfg['wing_joins']):
            alt=[];diag=[]
            for z in worlds:
                zz,d=apply_wings(z,donor,coef,cfg,rule,target,pitches,join)
                alt.append(zz);diag.append(d)
            vals,g=focal.full(alt,cfg)
            entry=dict(join=join,geometry=vals,peaks=g,hard=diag)
            item['trials'].append(entry);save()
            if best is None or focal.merit(g)<best[0]:
                best=(focal.merit(g),k,j,g)
                for iz,z in enumerate(alt):
                    np.savez_compressed(out/f'positive-and-negative-donor-spindle-{iz}.npz',**{key:z[key] for key in ('s','u','times','jets','G','poles','pole_normals')})
            print('TRUE_WARPED_DONOR_SPINDLE',k,j,json.dumps(dict(peaks=g,hard=max(max(d['hard_relative']) for d in diag),
                  negative_sites=sum(v[0] for d in diag for v in d['negative_sites']),initial_move=max(max(d['initial_displacement']) for d in diag))),flush=True)
    report['selected']=best;save()
    print('MIXED_CURVATURE_DISK_FINAL',json.dumps(best),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
