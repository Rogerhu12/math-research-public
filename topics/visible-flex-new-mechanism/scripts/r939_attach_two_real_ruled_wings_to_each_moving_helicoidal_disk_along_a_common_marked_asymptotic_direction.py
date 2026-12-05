"""Slave the two screw pitches to one asymptotic direction and continue the actual disks by straight generators."""
import json
import sys
from pathlib import Path

import numpy as np
from flint import arb
import r939_carry_one_actual_metric_across_positive_and_negative_curvature_wings_in_both_moving_helicoidal_caps_and_restore_the_whole_bridge as wing

Jet, dom, screw, focal = wing.Jet, wing.dom, wing.screw, wing.focal
exact = wing.exact


def seam(h0, h, cut, rule):
    a,ap,app=wing.a_fields(cut,rule)
    if not app>0:raise ValueError('seam is outside the negative-curvature wing')
    k=np.sqrt(app/a)
    U0=a*a*(h0**-2-ap*ap)
    U=a*a*(h**-2-ap*ap)
    q=k*a*a/np.sqrt(U0)
    discr=U0+(1+q*q)*(U-U0)
    if not discr>0:raise ValueError('the real pitch branch ends before this frame')
    T=q*(U-U0)/(np.sqrt(U0)+np.sqrt(discr))
    ell=h*T
    mu=np.sqrt(a*a*(1-h*h*ap*ap)-ell*ell)/(h*a*a)
    nu=ell/(h*a*a)
    return q,ell,abs(nu-q*mu+k)


def strip(S,h,p,eta,v,rule,cut,q):
    Y,_=wing.disk(S,h,p,eta,v,rule)
    a,ap,app=wing.a_fields(cut,rule)
    e=1/np.hypot(1,q)
    A=S*a
    for sign in (-1,1):
        ids=np.flatnonzero(sign*eta.a[0]>cut)
        if not ids.size:continue
        x=(sign*Jet.array(eta.a[:,ids])-cut)*S
        angular=Jet.array(v.a[:,ids])
        l=sign*q*e/A
        w=x/e-.5*A*ap*l*l*x*x/e**3
        v0=angular-l*w+ap/A*e*l*w*w
        cut_jet=Jet(np.full_like(w.a[0],sign*cut))
        C,_=wing.disk(S,h,p,cut_jet,v0,rule)
        _,rho,r1,_,_,z1,_,phi1,_=wing.radial(sign*cut,S,h,p,rule)
        si=Jet.array(C[...,1])/rho
        co=(Jet.array(C[...,2])+h*np.sqrt(S*S-p*p))/rho
        axis=z1/S+q*p/A
        sr=r1/S
        st=rho*phi1/S+q*rho/(h*A)
        T=(Jet(axis),sr*si+st*co,sr*co-st*si)
        def shifted(k):return (Jet.array(C[:,:,k])+w*(sign*e)*T[k]).a
        Y[:,ids]=np.stack([shifted(k) for k in range(3)],axis=-1)
    return Y


def initial_bound(S,h,cut,rule,beta,B):
    # x=S(|eta|-cut), v held fixed. Both curves have the same starting point and velocity.
    c,w,C=map(exact,rule)
    t=(cut-c)/w
    if not t>1:raise ValueError('the witness is required beyond the taper')
    Q,Q1,Q2=wing.primitive(cut,c,w)
    a=cut.cos()+C*w*w*Q2;ap=-cut.sin()+C*w*Q1;app=-cut.cos()+C*Q
    k=(app/a).sqrt();mu=(a*a*(1-h*h*ap*ap)).sqrt()/(h*a*a)
    q=k/mu;e=1/(1+q*q).sqrt();A=S*a;g=q*e/A
    d=S*(beta-cut)
    w2=abs(A*ap*g*g/e**3); w1=1/e+w2*d; W=d/e+w2*d*d/2
    L=abs(g);H=abs(ap*e*g/A)
    v1=L*w1+2*H*W*w1
    v2=L*w2+2*H*(w1*w1+W*w2)
    second=A/h*v1*v1+A*v2+w2+2*w1*v1/h+W*(v1*v1/h**2+v2/h)
    return (second+B)*d*d/2


def new_world(z,donor,coef,cfg,delta,cut,joins):
    S=donor.cap.S;beta=donor.verified;rule=cfg['wing_profiles'][0]
    oldtargets,oldp=cfg['wing_poses'][0]
    Y=z['jets'].copy();reads=[]
    for end in (0,1):
        side=2*end-1;h0=donor.parameters(0.)[end][0]
        bound=initial_bound(exact(S),exact(h0)+arb(0,1.e-12),exact(cut),rule,exact(beta),exact('1.299'))
        if not bound<exact(cfg['ruling_gate_flat']):raise ValueError('initial hard displacement gate uncertain')
        th=(donor.cap.pole-side*z['s'])/S;dist=S*(th-beta)
        ids=np.flatnonzero(dist<joins[1])
        x=np.maximum(0.,th[ids]-beta);span=cfg['wing_clock_scale'];y=np.tanh(x/span)
        eff=Jet(np.minimum(th[ids],beta)+span*y,-side*(1-y*y)/S,0.,-2*y*(1-y*y)/(span*S*S))
        az=Jet(side*z['u'][ids]-donor.cap.phase[end],0.,side)
        unit=(eff.sin()*az.cos(),eff.sin()*az.sin(),eff.cos())
        eta=unit[0].asin();v=(unit[1]/unit[2]).atan()
        w=wing.wide.smooth_cut(Jet(dist[ids],-side,0.),joins[0],joins[1])
        hard=th[ids]<=beta;arr=abs(eta.a[0,hard])>cut
        olderr=0.; emax=0.; rerr=0.;moved=0.;pitch=0.
        for it,t in enumerate(z['times']):
            s=t*t*(3-2*t); hb,R=donor.parameters(t)[end]
            h_initial=(1-s)*hb+s*cfg['h_targets'][0][end]
            alpha,bv=screw.offsets.time_vector(t,coef)[end,0]
            center=screw.offsets.tilt((Jet(0.),Jet(0.),Jet(1.)),Jet(alpha),Jet(bv))
            _,F0=screw.pitched(S,h_initial,0.,center)
            h_old=(1-s)*h0+s*oldtargets[end];p_old=S*s*oldp[end]
            H,_=wing.disk(S,h_old,p_old,eta,v,rule)
            _,Fo=screw.pitched(S,h_old,p_old,(Jet(0.),Jet(0.),Jet(1.)))
            H=H@(R@F0@Fo.T).T;H[0]+=z['poles'][it,end]
            olderr=max(olderr,float(abs(H[:,hard]-z['jets'][it][:,ids[hard]]).max()))
            h=h0+s*delta[end]
            q,ell,err=seam(h0,h,cut,rule);rerr=max(rerr,err);p=S*ell;pitch=max(pitch,abs(ell))
            X=strip(S,h,p,eta,v,rule,cut,q)
            _,Fn=screw.pitched(S,h,p,(Jet(0.),Jet(0.),Jet(1.)))
            X=X@(R@F0@Fn.T).T;X[0]+=z['poles'][it,end]
            diff=X-H
            if it==0:
                gate=w*wing.wide.smooth_cut(Jet.array(wing.parent.normal.dotjet(diff,diff)),cfg['ruling_gate_flat']**2,cfg['ruling_gate_end']**2)
                if not np.all(gate.a[0,hard]==1.):raise ValueError('measured gate failed on a hard point')
                moved=np.max(np.linalg.norm(gate.a[0,:,None]*diff[0],axis=1))
            Y[it][:,ids]+=screw.caps.polar.multiply(gate.a,diff)
            P=Y[it][1:3,ids[hard]].transpose(1,2,0);I=dom.tr(P)@P
            if it==0:W=np.linalg.cholesky(np.linalg.inv(I))
            emax=max(emax,float(abs(np.linalg.eigvalsh(dom.tr(W)@I@W)-1).max()))
        if olderr>3.e-7 or emax>1.e-7 or rerr>1.e-10:raise ValueError(f'wrong body or seam: {olderr} {emax} {rerr}')
        reads.append(dict(cut=cut,ruled_hard_points=int(arr.sum()),old_hard_six=olderr,hard_relative=emax,
                          initial_hard_displacement_upper=str(bound.upper()),measured_movement=float(moved),asymptotic_residual=rerr,
                          largest_abs_pitch_over_scale=pitch))
    return focal.anchored(z,Y),reads


def run(cfg,out):
    donor=screw.offsets.Donors(cfg)
    with np.load('before/offset-world-1/new-spindle-0.npz') as f:coef=f['coef'].copy()
    fields=[screw.space.des.arrays(f'ruled-parent/positive-and-negative-donor-spindle-{j}.npz') for j in range(5)]
    report={'parent':47568777125,'items':[]}
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save();best=None
    for plan in cfg['ruling_plans']:
        delta,cut,join=plan
        worlds=[];diag=[]
        for z in fields:
            alt,info=new_world(z,donor,coef,cfg,delta,cut,join)
            worlds.append(alt);diag.append(info)
        vals,g=focal.full(worlds,cfg)
        entry=dict(plan=plan,geometry=vals,peaks=g,hard=diag)
        report['items'].append(entry);save()
        if best is None or focal.merit(g)<best[0]:
            best=(focal.merit(g),plan,g)
            for j,z in enumerate(worlds):
                np.savez_compressed(out/f'asymptotic-ruled-complete-spindle-{j}.npz',**{k:z[k] for k in ('s','u','times','jets','G','poles','pole_normals')})
        print('TRUE_COMMON_ASYMPTOTIC_RULINGS',json.dumps(dict(plan=plan,peaks=g,hard_max=max(z['hard_relative'] for row in diag for z in row),ruled_count=sum(z['ruled_hard_points'] for row in diag for z in row),cert=diag[0])),flush=True)
    report['selected']=best;save()


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
