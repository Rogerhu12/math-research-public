"""Use the returned whole surfaces and literal hard collars for a simultaneous three-frame Dirichlet reconstruction."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
import r939_construct_the_three_moving_ruled_cap_bridges_by_two_weighted_harmonic_fields_on_one_designed_cylindrical_metric as field
original=field.original

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());args.out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();opt=cfg['weighted'];ret=cfg['bridge_return']
    doc=dict(status='recovering the two full layouts',trials=[],source_run=ret['run'])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**d):
        f=args.out/name;np.savez_compressed(f,**d);raw=f.read_bytes()
        return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    def read(k,slot='bridge_return'):
        pin=cfg[slot][k];p=args.input/slot/pin['name'];b=p.read_bytes()
        if len(b)!=pin['bytes'] or hashlib.sha256(b).hexdigest()!=pin['sha256']:raise ValueError('Paid physical arrays changed')
        with np.load(p,allow_pickle=False) as ar:return dict(ar)
    write()
    try:
        n=read('samples','native');ring=cfg['shifted']['ring']
        old=np.moveaxis(n['jets'][:ring+1:2,:,::max(1,len(n['u'])//92)],1,0).reshape(6,-1,3)
        oldN=original.S.parent.diam.fit.W.geometry(old)[0]
        hard=[];sets=[];L=cfg['ruled_motion']['free_length'];rad=.2997
        for j in range(3):
            a=read('hard'+str(j));hard.append((np.vstack((old[0],a['X'])),np.vstack((oldN,a['N']))))
        for l in range(2):
            group=[read(f'f{j}_{l}') for j in range(3)]
            s,u=group[0]['s'],group[0]['u']
            if any(not np.array_equal(s,a['s']) or not np.array_equal(u,a['u']) for a in group):raise ValueError('Registered arrays differ')
            sets.append(([a['W'] for a in group],s,u))
        basis=[[field.Basis(s,u,L,opt['radial_controls'],opt['modes'],clamp) for clamp in (False,True)] for _,s,u in sets]
        small=[(h[0][::5],h[1][::5]) for h in hard]
        best_score=float('inf');best=None
        for b in opt['radial_mixtures']:
            rec=dict(radius_mixture=b);doc['trials'].append(rec);write()
            all_data=[field.data(W,s,u,L,b) for W,s,u in sets]
            rec['metric_construction']=[d[-1] for d in all_data]
            rr,th,zz,G,kk,ops,_=all_data[0];coeff=[];unclamped=[];rec['potential_solves']=[]
            for j in range(3):
                ph=[]
                for cl in range(2):
                    e=basis[0][cl];p,h=e.solve(ops[j][0],zz[j],L)
                    q,_=e.solve(ops[j][1],th[j],None)
                    ph.append((p,q));Z=zz[j]+e.field(p);T=th[j]+e.field(q)
                    X=field.cart(rr[j],T,Z)
                    rec['potential_solves'].append(dict(phase=j,clamped=bool(cl),**h,**field.harmonic_diagnostics(rr[j],T,Z,kk[j],ops[j][0],X,G)))
                coeff.append(ph[1]);unclamped.append(ph[0])
            rec['amplitudes']=[]
            for amp in opt['amplitudes']:
                # Work-only physical scores choose the next whole object.
                phase=[];world=[];summ=[]
                for j,(p,q) in enumerate(coeff):
                    e=basis[0][1];Z=zz[j]+amp*e.field(p);T=th[j]+amp*e.field(q)
                    X=field.cart(rr[j],T,Z)
                    if j==0:X,_=original.join.radial_image(X,np.zeros(3),1.488,.0105)
                    z=field.harmonic_diagnostics(rr[j],T,Z,kk[j],ops[j][0],X,G)
                    xs=X[:,::2,::3];bs=original.small_balls(xs,small[j],rad)
                    cur=np.max(abs(original.S.parent.diam.fit.W.geometry(xs.reshape(6,-1,3))[3]))
                    phase.append(float(max(abs(np.log(np.maximum(1e-14,z['full_relative_spectrum']))))+.18*max(0.,rad*cur-1)+3*max(bs)))
                    world.append(xs);summ.append(dict(relative=z['full_relative_peak'],curvature=float(cur),ball=max(bs)))
                gap=original.material_chord_gaps(world,small,rad).max()
                score=max(phase)+.25*np.mean(phase)+7*gap
                rec['amplitudes'].append(dict(amp=amp,score=float(score),physical=summ,chord_gap=float(gap)))
                if score<best_score:
                    best_score=score;best=(b,amp,coeff,unclamped,all_data)
            write()
        b,amp,coeff,unclamped,all_data=best
        doc['selected']=dict(mixture=b,amp=amp,score=float(best_score),layouts=[])
        doc['coefficients']=save('registered-weighted-Dirichlet-coefficients.npz',
                Z=np.asarray([q[0] for q in coeff]),T=np.asarray([q[1] for q in coeff]),
                free_Z=np.asarray([q[0] for q in unclamped]),free_T=np.asarray([q[1] for q in unclamped]))
        write()
        for l,(oldw,s,u) in enumerate(sets):
            rr,th,zz,G,kk,ops,quality=all_data[l];world=[]
            row=dict(phases=[],metric=save(f'common-radius-reference-{l}.npz',G=G,s=s,u=u))
            for j,(p,q) in enumerate(coeff):
                e=basis[l][1];Z=zz[j]+amp*e.field(p);T=th[j]+amp*e.field(q)
                W=field.cart(rr[j],T,Z);raw=field.harmonic_diagnostics(rr[j],T,Z,kk[j],ops[j][0],W,G)
                if j==0:W,_=original.join.radial_image(W,np.zeros(3),1.488,.0105)
                mask=(s/L<=.021)|(s/L>=.979)
                err=np.max(abs(W[:,mask]-oldw[j][:,mask]),axis=(1,2))
                if err.max()>5e-8:raise ValueError('Ceiling active in a protected donor collar')
                W[:,mask]=oldw[j][:,mask]
                post=field.harmonic_diagnostics(rr[j],T,Z,kk[j],ops[j][0],W,G)
                U=field.cart(rr[j],th[j]+basis[l][0].field(unclamped[j][1]),zz[j]+basis[l][0].field(unclamped[j][0]))
                unc=field.harmonic_diagnostics(rr[j],th[j]+basis[l][0].field(unclamped[j][1]),zz[j]+basis[l][0].field(unclamped[j][0]),kk[j],ops[j][0],U,G)
                world.append(W)
                m=field.metrics(W,hard[j],rad);m['peak_at']=[float(s.ravel()[m['peak_site']]),float(u.ravel()[m['peak_site']])]
                row['phases'].append(dict(phase=j,raw=raw,actual=post,free_Dirichlet=unc,physical=m,collar_copy_error=err.tolist(),
                       field=save(f'whole-weighted-single-bridge-{j}-{l}.npz',W=W,s=s,u=u)))
            row['registered_chord_gap']=float(original.material_chord_gaps(world,hard,rad).max())
            doc['selected']['layouts'].append(row);write()
        doc['status']='complete';doc['scope']='Only finite quadrature and finite-dimensional periodic Galerkin minimizers with the two physical boundary lifts are computed. The common reference is selected anew for each radius mixture. Full material derivatives, both physical normal-ball orders, actual curvature and a cross-time chord inequality are measured independently on the retained and held grids.';write()
    except BaseException as e:
        doc.update(status='partial',issue=repr(e));write();raise

if __name__=='__main__':main()
