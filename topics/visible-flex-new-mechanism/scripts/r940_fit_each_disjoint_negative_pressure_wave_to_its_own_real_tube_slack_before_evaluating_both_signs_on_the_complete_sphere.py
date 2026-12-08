"""Restore the measured negative regions and price a genuine two-sided perturbation with per-region geometric amplitudes."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from joined_material import member
from six_world_pressures import set_diameter,make_weak
from negative_pressure_wave import waves
import complete_geometry_proposal as old


def local_margins(W,normal0):
    X=W[:,0];A=W[:,1];B=W[:,2]
    c=np.cross(A,B);area=np.linalg.norm(c,axis=1)
    n=c/area[:,None];n*=np.sign(np.sum(n*normal0,axis=1))[:,None]
    if not np.all(np.sum(n*normal0,axis=1)>.97):return np.full((len(W),3),-1.)
    aa=np.sum(A*A,axis=1);bb=np.sum(B*B,axis=1);ab=np.sum(A*B,axis=1)
    l,m,k=np.einsum('nij,nj->ni',W[:,3:6],n).T
    H=(bb*l-2*ab*m+aa*k)/(2*area**2);K=(l*k-m*m)/area**2
    curv=abs(H)+np.sqrt(np.maximum(0.,H**2-K))
    return np.stack([1/old.RADIUS-curv,(n*(X-old.RADIUS*n))@old.RAY-old.SUPPORT_FLOOR,
                     old.DIAMETER-2*np.linalg.norm(X,axis=1)],axis=1)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    patches=json.loads(member(root,'actual-joint-negative-trace-world-neighborhoods.json').read_text())['chosen']
    d=float(cfg['parent_diameter']);set_diameter(d);states=[];norm=[];tree=[];base=[]
    for j in range(2):
        with np.load(member(root,cfg['physical_member'].format(grid=j))) as a:
            if abs(float(a['diameter_epigraph'])-d)>2e-12:raise ArithmeticError('wrong physical parent')
            z={k:a[k] for k in ('V','F','W6','s','L','strip_shape','side_shape','cap_shape','T','I','u','G','levels','left','right','J','psi','GX')}
        N,K,part,m=old.evaluate_geometry(z,z['W6'])
        states.append(z);norm.append(N);base.append(m);tree.append(cKDTree(np.abs(z['V'])))
    for freq in cfg['frequencies']:
        combined=[np.zeros((2,)+z['W6'].shape) for z in states];amps=[]
        for p in patches:
            ids=[np.asarray(T.query_ball_point(p['center'],p['radius']),int) for T in tree]
            parts=[z['W6'][idx] for z,idx in zip(states,ids)]
            DD=[waves(dict(W6=w),[p],freq) for w in parts]
            minbase=[local_margins(w,n[ix]) for w,n,ix in zip(parts,norm,ids)]
            errors=[float(np.max(abs(m-base[j][ids[j]]))) for j,m in enumerate(minbase)]
            if max(errors)>2e-7:raise ArithmeticError(('original local geometry mismatch',errors))
            accepted=None
            for a in cfg['amplitude']*.5**np.arange(24):
                mm=[];good=True
                for j,W in enumerate(parts):
                    retained=[]
                    for k in range(2):
                        for sign in (-1.,1.):
                            margins=local_margins(W+sign*a*DD[j][k],norm[j][ids[j]])
                            retained.append(margins.min(axis=0).tolist())
                            good &= np.all(margins>=.06*np.maximum(0.,minbase[j])-2e-11)
                    mm.append(retained)
                if good:accepted=float(a);break
            if accepted is None:accepted=0.
            amps.append(accepted)
            for j in range(2):
                combined[j][:,ids[j]]+=accepted*DD[j]
            print('SEPARATE_ACTUAL_WORLD_WAVE_ALLOWANCE',freq,p['id'],accepted,errors,flush=True)
        audit=dict(freq=freq,amplitudes=amps,patch_ids=[p['id'] for p in patches]);path=out/f'actual-local-amplitude-waves-{freq}.json'
        path.write_text(json.dumps(audit,indent=2))
        entries=[];best=None;peak=1.;best_all=None;peak_all=1.
        for k in range(2):
            for sign in (-1.,1.):
                new=[];vals=[];geometry=[]
                for j,(z,Y) in enumerate(zip(states,combined)):
                    W=z['W6']+sign*Y[k]
                    for cut in (slice(None,len(z['s'])),slice(-len(z['s']),None)):
                        if np.max(abs(W[cut]-z['W6'][cut]))>1e-13:raise ArithmeticError('wave moved integral cut')
                    _,_,_,m=old.evaluate_geometry(z,W);geometry.append(m.min(axis=0).tolist())
                    if m.min()<-2e-10:raise ArithmeticError(('combined disjoint support failed complete geometry',j,k,sign,geometry))
                    sh=old.new_objectives(z,W);tmp=dict(z);tmp.update(sh)
                    sh['J'],sh['psi'],sh['GX'],_=make_weak(tmp,True);new.append(sh)
                    vals.append([float(sh[g]) for g in ('T','I','J')])
                slope= [float(np.sum(z['GX']*(sign*Y[k,:,0]))) for z,Y in zip(states,combined)]
                entries.append(dict(k=k,sign=sign,prices=vals,geometry=geometry,true_linear_work=slope))
                rr=max(v[-1]/float(z['J']) for v,z in zip(vals,states))
                if rr<peak-1e-11:peak=rr;best=(k,sign,new)
                if rr<peak_all-1e-11 and all(all(sh[g]<z[g] for g in ('T','I','J')) for z,sh in zip(states,new)):
                    peak_all=rr;best_all=(k,sign,new)
                print('COMPLETE_GEOMETRIC_FOUR_WAVE_PRICE',freq,entries[-1],flush=True)
                audit['entries']=entries;path.write_text(json.dumps(audit,indent=2))
        even=[sum(e['prices'][j][2]-float(z['J']) for e in entries) for j,z in enumerate(states)]
        audit['total_even_excess']=even;path.write_text(json.dumps(audit,indent=2))
        print('TWO_SIDED_ACTUAL_COMBINED_EXCESS_AFTER_FIRST_WORK_CANCELS',freq,even,flush=True)
        if best_all is not None or best is not None:
            k,sign,new=best_all if best_all is not None else best
            for j,(z,sh) in enumerate(zip(states,new)):
                z.update(sh);old.save(out,f'last-accepted-geometry-budgeted-stress-wave-{j}',**z,diameter_epigraph=d)
            (out/'actual-selected-local-amplitude-wave.json').write_text(json.dumps(dict(freq=freq,amplitudes=amps,patches=patches,k=k,sign=sign),indent=2))
            print('ACCEPTED_ACTUAL_LOCAL_AMPLITUDE_WEAK_WAVE',freq,amps,k,sign,peak,best_all is not None,flush=True);break


if __name__=='__main__':
    main()
