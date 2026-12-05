"""Extend significant changes of both true spindle curvatures across the middle and solve for the actual free surface."""
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

import r939_move_both_material_polar_origins_on_their_true_spindle_donors_and_reconstruct_the_whole_closed_family as offsets
import r939_exchange_the_finite_metric_bending_and_separated_chord_constraints_on_the_actual_pole_separated_spindle as space

base=offsets.parent
polar=offsets.polar
rotor=offsets.rotor


def slot(s,u,t,donors,old,ends):
    fields=donors.cap_data(s,u,t)
    coeff=offsets.time_vector(t,old)
    for i,d in enumerate(fields):
        idx=d['ids'];th=d['theta'];side=d['side']
        original=polar.radial_gate(th,side,donors.cap.S,donors.flat,donors.flat+ends[0])
        blend=1-offsets.Jet.array(original)
        alpha,beta=coeff[i,0]+np.zeros(2)
        a=alpha+coeff[i,1,0]*blend;b=beta+coeff[i,1,1]*blend
        d['material_ray']=offsets.tilt(d['unit'],a,b)
        d['pole_ray']=offsets.tilt((offsets.Jet(0.),offsets.Jet(0.),offsets.Jet(1.)),offsets.Jet(alpha),offsets.Jet(beta))
        d['gate_short']=polar.radial_gate(th,side,donors.cap.S,donors.flat,donors.flat+ends[1])
    return fields


def centered(S,h,d):
    Y,_=offsets.spindle(S,h,d['material_ray'])
    p,n=offsets.spindle(S,h,d['pole_ray'])
    Y[0]-=p[0]
    return Y,n


def change(z,old,donors,targets,ends):
    fields=[];nn=[];compare=0.;displacement=0.;cap_step=0.;central=0.
    for it,t in enumerate(z['times']):
        Y=z['jets'][it];Z=Y.copy();norm=z['pole_normals'][it].copy()
        if t!=0.:
            p=t*t*(3-2*t)
            for i,d in enumerate(slot(z['s'],z['u'],t,donors,old,ends)):
                h=d['h'];H=h+p*(targets[i]-h)
                original,n0=centered(donors.cap.S,h,d)
                final,n1=centered(donors.cap.S,H,d)
                middle,_=centered(donors.cap.S,h+.35*p*(targets[i]-h),d)
                # One full true disk plus an independent shorter continuation of the same latitude field.
                long,short=d['gate'].a,d['gate_short']
                delta=polar.multiply(long,final-original)+polar.multiply(short-long,middle-original)
                Z[:,d['ids']]+=delta@d['R'].T
                oriented=1 if np.dot(norm[i],d['R']@n0)>=0 else -1
                norm[i]=oriented*d['R']@n1
                ids=d['ids'][d['theta']<donors.verified]
                P=base.lib.cap.tangent(Z[:,ids]);P0=base.lib.cap.tangent(Y[:,ids])
                compare=max(compare,abs(base.lie.tr(P)@P-base.lie.tr(P0)@P0).max())
                cap_step=max(cap_step,np.linalg.norm(Z[0,ids]-Y[0,ids],axis=1).max())
            delta=np.linalg.norm(Z[0]-Y[0],axis=1)
            displacement=max(displacement,delta.max());central=max(central,delta[abs(z['s'])<=1.5].max())
        fields.append(Z);nn.append(norm)
    if compare>2e-8:raise ArithmeticError(f'true open-cap round tensor changed {compare}')
    return {**z,'jets':np.stack(fields),'pole_normals':np.stack(nn)},dict(hard_gram=float(compare),world_change=float(displacement),
                  hard_change=float(cap_step),central_change=float(central))


def cap_bound(donors,old,target):
    # Exact rational outer boxes of all possible native stem parameters and previous three time weights.
    Q=lambda x:Fraction.from_float(float(x))
    pad=Fraction(1,10**10);s0=Q(donors.cap.S)-pad
    data=[]
    for i in range(2):
        native=[Q(donors.cap.h[i])+Q(v) for v in donors.history['pose'][:,5+i]]
        native += [Q(donors.cap.h[i]), Q(donors.cap.h[i])+Q(donors.join)*(Q(donors.gap)-Q(donors.cap.ell))*Q(donors.initial[5+i])]
        lo=min(*native,Q(target[i]),Fraction(1))-pad
        hi=max(*native,Q(target[i]),Fraction(1))+pad
        # Each stored temporal basis t^2,4t²(1-t),16t²(1-t)² is in [0,1].
        angle=Q(donors.flat)+sum(abs(Q(v)) for v in old.reshape(3,2,2,2)[:,i,0].ravel())+pad
        if not (0<angle<1):raise ArithmeticError('the positive donor hemisphere box was lost')
        xmax=angle-angle**3/6+angle**5/120
        q=xmax**2
        if hi**2*q>=1:raise ValueError('the all-time hard donor touches a coordinate singularity')
        bound2=max(hi**2*(1-q)/(s0**2*(1-hi**2*q)),(1-lo**2*q)/(s0**2*lo**2*(1-q)))
        r=Fraction(716,1000)
        data.append(dict(h_lower=float(lo),h_upper=float(hi),absolute_eta_upper=float(angle),
               curvature_squared_upper_numerator=str(bound2.numerator),curvature_squared_upper_denominator=str(bound2.denominator),
               curvature_upper_read=float(bound2)**.5,passes=bool(r*r*bound2<1)))
    return data


def brief(z):return {k:z[k] for k in ('e','k','ball','k0')}


def bundle(out,root,zs,cn):
    path=out/root;path.mkdir(exist_ok=True)
    for i,z in enumerate(zs):
        np.savez_compressed(path/f'whole-spindle-{i}.npz',**{k:v for k,v in z.items() if k not in ('basis','whiten')},anisotropy=np.asarray(cn))


def vector_periods(old,new,cfg,out):
    dst=out/'final-periods';dst.mkdir(exist_ok=True)
    table=[]
    for i,(z,Z) in enumerate(zip(old,new)):
        group=[]
        for it in base.lie.select_times(z,cfg['rotation_times']):
            key=f'actual-dual-coframe-{i}-{it}.npz'
            with np.load(Path('before')/'offset-world-1'/key) as npz: f={k:npz[k] for k in npz.files}
            ids=f['ids'];y=z['jets'][it][:,ids];w=Z['jets'][it][:,ids]
            f.update(s=z['s'][ids],u=z['u'][ids],p=np.zeros_like(f['A']),h=np.zeros_like(f['D']),B=())
            A0,D0=f['A'],f['D'];R=rotor.polar(y,w);dR=[]
            for k in ((3,4),(4,5)):
                a=y.astype(complex);b=w.astype(complex)
                a[1:3]+=1e-25j*y[list(k)];b[1:3]+=1e-25j*w[list(k)]
                dR.append(rotor.polar(a,b).imag*1e25)
            A=np.einsum('nij,nbj->nbi',R,A0)
            D=np.einsum('nij,nabj->nabi',R,D0)+np.einsum('anij,nbj->nabi',np.stack(dR),A0)
            pos=w[0]-y[0];r,l=f['right'],f['left']
            hom=rotor.edge(f,A-A0,D-D0,l,r,False)[0]
            residual=f['normalized']+(hom-pos[r]+pos[l])/f['length'][:,None]
            fn=dst/key
            np.savez_compressed(fn,**{j:f[j] for j in ('ids','t','left','right','length','fixed','eta')},normalized=residual,A=A,D=D)
            group.append(base.verify.solve(fn,dst,cfg))
        table.append(group)
    return table


def run(cfg,out):
    donors=offsets.Donors(cfg);donors.width=cfg['h_long_width']
    zs=[];coeff=[]
    for i in range(5):
        z=base.des.arrays(Path('before')/'offset-world-1'/f'new-spindle-{i}.npz')
        coeff.append(z.pop('coef'));z['whiten']=base.des.whiten(z['jets'][0]);zs.append(z)
    if any(not np.array_equal(c,coeff[0]) for c in coeff[1:]):raise ArithmeticError('the five donor coefficients differ')
    old=coeff[0]
    rep=dict(source=47542650132,source_branch='offset-world-1',parent_summary_sha='5953159ba5bcf54e9f7f2d439a6906ad0aa7537d5afbc63cb65422dcdb4d555e',
              targets=[],stages=[],accepted=[],complete=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    save();families=[]
    for h in cfg['h_targets']:
        result=[change(z,old,donors,h,(cfg['tilt_width'],cfg['h_short_width'])) for z in zs]
        worlds=[z for z,e in result];geo=space.aggregate(worlds,cfg)
        rec=dict(targets=h,full_hard_bound=cap_bound(donors,old,h),geometry=[brief(a) for a in geo],checks=[e for z,e in result])
        if not all(v['passes'] for v in rec['full_hard_bound']):raise ValueError('new cap curvature budget failed')
        rep['targets'].append(rec);save()
        np.savez_compressed(out/f'candidate-{len(families)}-first-layout.npz',jets=worlds[0]['jets'],pole_normals=worlds[0]['pole_normals'],
                              poles=worlds[0]['poles'],times=worlds[0]['times'],s=worlds[0]['s'],u=worlds[0]['u'],targets=h)
        compact=base.lie.repair.compact(geo)
        score=compact['e']+.42*compact['k']+3.3*compact['ball']
        families.append((score,h,worlds));print('LARGE_CAP_CURVATURE_WORLD',json.dumps(rec),flush=True)
    _,h,working=min(families,key=lambda v:v[0])
    del families
    rep['chosen_target']=h;bundle(out,'selected-whole-family',working,h);save()
    ordering=[0,1,3,2,4]
    for z in working:z['basis']=base.lie.basis(z,cfg)
    for k in range(cfg['direct_stages']):
        temp=out/f'whole-space-stage-{k}';temp.mkdir(exist_ok=True)
        x=space.stage([working[i] for i in ordering],cfg,temp,rep,save,k)
        if x is None:break
        working=[base.lie.advance(z,x,1.) for z in working]
        np.save(out/f'accepted-whole-space-{k}.npy',x)
        rep['accepted'].append(k);bundle(out,'changed-whole-family',working,h);save()
    rep['complete']=[brief(v) for v in space.aggregate(working,cfg)];save()
    rep['vector_certificates']=vector_periods(zs,working,cfg,out)
    rep['vector_by_layout']=[max(c['upper'] for c in g) for g in rep['vector_certificates']];save()
    print('LARGE_CAP_FINAL',json.dumps({k:rep[k] for k in ('chosen_target','accepted','complete','vector_by_layout')}),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))