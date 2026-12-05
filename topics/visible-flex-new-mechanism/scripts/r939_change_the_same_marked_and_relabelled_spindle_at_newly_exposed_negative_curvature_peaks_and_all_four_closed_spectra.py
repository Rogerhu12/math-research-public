"""Change the physical image at late times using native and independently pulled-back true jets."""
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

import r939_move_four_additional_intermediate_spindle_shapes_against_the_same_new_reference_and_the_two_facewise_closed_spectral_comparisons as middle
from r939_move_the_two_actual_ordered_contact_endpoints_and_their_ball_normals_with_separate_signed_guards_on_all_three_closed_spindle_shapes import actual, contact_directions, field, fit, from_saved, save_fields, shape_model


def pairs(frame, hard, r, count):
    """Nearest point after the specified short-chord exclusion, including both closed halves."""
    x=np.vstack((frame['X'],hard[0]))
    n=np.vstack((frame['N'],hard[1]))
    mirror=np.array([1.,1.,-1.])
    y=np.vstack((x,x*mirror))
    normals=np.vstack((n,n*mirror))
    tree=cKDTree(y)
    all_contacts=[]
    for sign in (-1,1):
        centers=y+sign*r*normals
        unresolved=np.arange(len(y))
        distances=np.full(len(y),np.inf)
        targets=np.zeros(len(y),dtype=int)
        k=min(24,len(y))
        while len(unresolved):
            dist,ii=tree.query(centers[unresolved],k)
            valid=np.linalg.norm(y[unresolved,None]-y[ii],axis=2)>.055
            hit=valid.any(axis=1)
            rows=np.flatnonzero(hit)
            cols=np.argmax(valid[rows],axis=1)
            distances[unresolved[rows]]=dist[rows,cols]
            targets[unresolved[rows]]=ii[rows,cols]
            unresolved=unresolved[~hit]
            if len(unresolved) and k==len(y):
                raise ValueError('No separated target exists')
            k=min(len(y),2*k)
        ids=np.argsort(distances)[:count]
        dst=targets[ids]
        if np.any(distances[ids]<=0):
            raise ValueError('A sphere center coincides with a sampled point')
        all_contacts.append((r-distances[ids],ids,dst,sign,(centers[ids]-y[dst])/distances[ids,None]))
    return x,n,all_contacts


def merge(a,b):
    return {k:np.concatenate((a[k],b[k])) for k in ('X','T','acc','N','G','K','II')}


def combined(frames,refs):
    return [merge(frames[k],frames[k+2]) for k in (0,1)],[np.concatenate((refs[k],refs[k+2])) for k in (0,1)]


def measure(frames,refs,H,r):
    mf,mg=combined(frames,refs)
    return fit.measurements(frames+mf,refs+mg,H,r)


def combined_mesh(a,b):
    """Block support loads retain four separate spectral Rayleigh constraints in the original fitter."""
    n,m=len(a['X']),len(b['X'])
    d=np.zeros((len(a['loads'])+len(b['loads']),n+m,3))
    d[:len(a['loads']),:n]=a['loads']
    d[len(a['loads']):,n:]=b['loads']
    return dict(X=np.vstack((a['X'],b['X'])),loads=d,ratios=np.r_[a['ratios'],b['ratios']])


def orientation(F):
    cp=np.cross(F['T'][:,0],F['T'][:,1])
    cp/=np.linalg.norm(cp,axis=1)[:,None]
    signed=np.einsum('nd,nd->n',cp,F['N'])
    if np.max(abs(abs(signed)-1))>2e-9 or np.min(signed)*np.max(signed)<=0:
        raise ArithmeticError('Inconsistent normal orientation')
    return int(np.sign(signed[0]))


def extrema(frames,data):
    records=[]
    for k,(f,d) in enumerate(zip(frames,data)):
        for branch in (0,1):
            i=(np.argmin(f['K'][:,0]) if branch==0 else np.argmax(f['K'][:,1]))
            records.append(dict(layout=k,branch=branch,k=float(f['K'][i,branch]),xyz=f['X'][i].tolist(),
                material=[float(d['x'][i]),float(d['u'][i])],
                source=[float(d.get('source_x',d['x'])[i]),float(d.get('source_u',d['u'])[i])]))
    return records


def local_extreme_fields(frames,H,op):
    cap,cover=field.lower_cap_clearance(H,op['S'],op['cut'],192,29)
    tree=cKDTree(cap)
    result=[]
    for f in frames:
        inv=np.linalg.inv(np.linalg.cholesky(f['G']))
        eig,vec=np.linalg.eigh(inv@f['II']@inv.transpose(0,2,1))
        vec=inv.transpose(0,2,1)@vec
        for j in (0,1):
            seen=[]
            for i in np.argsort(eig[:,0] if j==0 else -eig[:,1])[:370]:
                C=f['X'][i]
                R=min(.155,.95*(C[2]-.049),tree.query(C)[0]-cover-2.6*op['pad'])
                if R<.007 or any(np.linalg.norm(C-q)<.56*R for q in seen):
                    continue
                seen.append(C)
                v=vec[i,:,j]@f['T'][i]
                v/=np.linalg.norm(v)
                for scale in (1.,.57):
                    rad=R*scale
                    if any(np.linalg.norm(C-g.C)<.32*rad and abs(rad-g.r)<.1*rad and abs(v@g.v)>.94 for g in result):
                        continue
                    g=field.Field(2,C,f['N'][i],v,rad,(0,1))
                    if field.upper_guard(g,cap,cover,op['pad'])>=1:
                        result.append(g)
                if len(seen)>=5:
                    break
    return result


def read(src,name):
    with np.load(src/name) as z:
        return {k:z[k] for k in z.files}


def main(cfg,src,out):
    started=time.perf_counter()
    history=[]
    def emit(kind,**kw):
        rec=dict(kind=kind,elapsed=time.perf_counter()-started,**kw)
        history.append(rec)
        (out/'summary.json').write_text(json.dumps(history,allow_nan=False))
        print('REGISTERED_REMARKED_SPINDLE',kind,json.dumps(rec,allow_nan=False),flush=True)
    fit.pairs=pairs
    op=cfg['closed_shape']
    times=cfg['shared_read']['times']
    fixed=[]
    for k in (0,1):
        a=read(src,f'facewise-new-reference-closed-0-{k}.npz')
        fixed.append(dict(lower=a['CR'],upper=a['P1']))
    for j in op['times']:
        hard=read(src,f'closed-shape-hard-{j}.npz')
        H=(hard['X'],hard['N'])
        baseline_cap=H[0].copy()
        F=[];D=[];M=[];strides=[]
        for k in (0,1):
            f,d=from_saved(src,j,k)
            ref=read(src,f'new-initial-certified-size-reference-{k}.npz')
            if not all(np.array_equal(ref[key],d[key]) for key in ('x','u')):
                raise ValueError('Old physical samples and new reference use different coordinates')
            d['reference_G']=ref['G'];F.append(f);D.append(d)
            m=read(src,f'facewise-new-reference-closed-{j}-{k}.npz')
            ids=m['order']
            M.append(dict(X=m['X'],N=m['N'],F=m['F'],loads=m['spatial_loads'],order=ids,
                        ratios=np.array([m['ratios'][i-1,s] for i,s in ids])))
            waist=int(np.sum(abs(m['X'][:,2])<1e-13))
            if 192%waist:raise ValueError('Saved mesh waist resolution')
            strides.append(192//waist)
        for k in (0,1):
            d=read(src,cfg['new_marked_sources'][str(j)][k])
            if not all(np.array_equal(d[key],D[k][key]) for key in ('x','u')):
                raise ValueError('Registered fields do not share the intended native grid')
            if np.max(abs(d['reference_G']-D[k]['reference_G']))>1e-12:
                raise ValueError('Contradictory initial tensors at the same material coordinates')
            f=fit.physical.base.prev.base.base.from_w(d['W'])
            f['N']=d['N']
            sign=orientation(F[k])*orientation(f)
            if max(abs(f['G']-d['G']).ravel())>2e-9:raise ValueError('Registered Gram mismatch')
            in_ii=-np.einsum('ni,nabi->nab',f['N'],f['acc'])
            if np.max(abs(in_ii-d['II']))>4e-8:raise ValueError('Registered signed two-jet mismatch')
            f['N']=sign*f['N'];f['II']=sign*in_ii
            inv=np.linalg.inv(np.linalg.cholesky(f['G']))
            f['K']=np.linalg.eigvalsh(inv@f['II']@inv.transpose(0,2,1))
            if np.max(abs(abs(f['K']).max(axis=1)-abs(d['K']).max(axis=1)))>5e-8:
                raise ValueError('Registered principal curvatures disagree')
            d['N']=f['N'];D.append(d);F.append(f)
            X,N,tri,meta=middle.spectra.surface.build(d,hard,192,29,strides[k])
            M.append(middle.shape_mesh(X,N,tri,fixed[k],op['load_count']))
            emit('marked_mesh',index=j,layout=k,normal_multiplier=sign,topology=meta)
        G=[d['reference_G'] for d in D]
        value=measure(F,G,H,op['r'])
        emit('baseline',index=j,geometric_values=value.tolist(),extrema=extrema(F,D),
             spectral=[float(m['ratios'].max()) for m in M])
        for it in range(op['steps']):
            fs,sites=field.directions(F,G,M,H,op)
            extra,_=contact_directions(F,H,fs,op)
            bends=local_extreme_fields(F,H,op)
            fs+=bends+extra
            mf,mg=combined(F,G)
            mm=[combined_mesh(M[k],M[k+2]) for k in (0,1)]
            coeff,report=shape_model(mf,mg,H,mm,fs,op,out,j,it)
            emit('model',index=j,iteration=it,fields=len(fs),new_signed_bend_fields=len(bends),**report)
            t,left,right=times[j],times[j-1],times[min(j+1,len(times)-1)]
            save_fields(out,j,it,fs,coeff,op,t,left,right)
            generic=out/f'signed-contact-closed-spectral-spatial-layer-{j}-{it}.npz'
            generic.rename(out/f'proposal-on-four-material-layouts-{j}-{it}.npz')
            taken=False
            for a in op['amplitudes']:
                co=a*coeff
                future,hh,points=actual(F,H,M,fs,co)
                v=measure(future,G,hh,op['r'])
                change=hh[0]-H[0];sz=192*29
                rigid=max(np.max(abs(change[:sz])),np.max(abs(change[sz:]-change[-1])),abs(change[-1,2]),np.max(abs(hh[1]-H[1])))
                old=value[:,1].max()
                eligible=rigid<3e-10 and v[:,1].max()<old-2e-5 and np.all(v[:,1]<=np.maximum(value[:,1],1/op['r'])+.0015)
                eligible=eligible and np.all(v[:,0]<=value[:,0]+.0004) and np.all(v[:,2:]<=np.maximum(value[:,2:]*(1-.0005),1.5e-6))
                before=np.array([m['ratios'].max() for m in M]);after=None
                if eligible:
                    nextmesh=middle.systems(points,fixed+fixed,op['load_count'])
                    after=np.array([m['ratios'].max() for m in nextmesh])
                    eligible=np.all(after<=before+.00012) and after.max()<=before.max()+.00003
                emit('trial',index=j,iteration=it,amplitude=a,rigid=float(rigid),geometry=v.tolist(),
                     ratios=None if after is None else after.tolist(),accepted=bool(eligible))
                if not eligible:continue
                save_fields(out,j,it,fs,co,op,t,left,right)
                generic.rename(out/f'accepted-physical-field-on-four-material-layouts-{j}-{it}.npz')
                F,H,M,value=future,hh,nextmesh,v;taken=True
                break
            if not taken:break
            for k,(f,d,m) in enumerate(zip(F,D,M)):
                doc={name:d[name] for name in ('x','u','reference_G','source_x','source_u','material_J','material_H') if name in d}
                doc.update(W=fit.physical.base.prev.base.base.jets(f),N=f['N'],II=f['II'],K=f['K'],G=f['G'])
                np.savez_compressed(out/f'physical-marked-world-{j}-{k}.npz',**doc)
                np.savez_compressed(out/f'physical-marked-closed-mesh-{j}-{k}.npz',**m)
            np.savez_compressed(out/f'physical-marked-hard-{j}.npz',X=H[0],N=H[1])
        emit('return',index=j,geometry=value.tolist(),extrema=extrema(F,D),spectral=[float(m['ratios'].max()) for m in M],
             upper_cap_shift=(H[0][-1]-baseline_cap[-1]).tolist())
    emit('complete',fields=[p.name for p in sorted(out.glob('accepted-physical-field*.npz'))])


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
