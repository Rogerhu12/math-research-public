"""Measure small 80-degree Koiter potential changes on the original 8192 rule."""
import argparse
from functools import partial
from hashlib import sha256
import json
from math import fsum
import os
from pathlib import Path
import sys
import traceback
from unittest.mock import patch

PROFILE = dict(OPENBLAS_CORETYPE='Zen', OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
               BLIS_NUM_THREADS='1', MKL_NUM_THREADS='1',
               NPY_DISABLE_CPU_FEATURES='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_SPR')
if __name__=='__main__' and any(os.environ.get(k)!=v for k,v in PROFILE.items()):
    os.execve(sys.executable,[sys.executable,*sys.argv],dict(os.environ,**PROFILE))

import contact_H060_fixed_free80_from_the_rejected_full_step_and_2373_half_step_tiles_4f20805d as previous

np,check,raw,save = previous.np,previous.check,previous.raw,previous.save
HERE = Path(__file__).resolve()


def tensor_work(block, y, geometry, change):
    """Quadratic constitutive polarization on the exact material points of this trial tile, in N mm."""
    _,p,q,r,s,t = y
    _,dp,dq,dr,ds,dt = change
    p0,q0 = p-dp,q-dq
    n,j,e,k = geometry
    def dot(v,w):
        return np.sum(v*w,axis=-1)
    de = np.array([dot(p0,dp)+.5*dot(dp,dp),
                   .5*(dot(p0,dq)+dot(dp,q0)+dot(dp,dq)),dot(q0,dq)+.5*dot(dq,dq)])
    c0 = np.cross(p0,q0)
    dc = np.cross(dp,q0)+np.cross(p0,dq)+np.cross(dp,dq)
    j0 = np.linalg.norm(c0,axis=-1)
    check((j0>0).all() and (j>0).all(),'Degenerate parent or trial tile')
    # For n=c/max(|c|,1e-18), form the normal increment without subtracting adjacent unit normals.
    j0d,jd = np.maximum(j0,1e-18),np.maximum(j,1e-18)
    dj = (2*dot(c0,dc)+dot(dc,dc))/(j0+j)
    dd = np.where((j0>=1e-18)&(j>=1e-18),dj,jd-j0d)
    dn = (dc-(c0/j0d[...,None])*dd[...,None])/jd[...,None]
    dk = np.array([dot(dn,last-dlast)+dot(n,dlast) for last,dlast in ((r,dr),(s,ds),(t,dt))])
    def integrate(end,delta,C):
        stress = block.s.invariant(end-.5*delta,C)[1]
        return float(np.sum(stress[0]*delta[0]+2*stress[1]*delta[1]+stress[2]*delta[2],
                            dtype=np.longdouble))
    return integrate(e,de,block.Cm),integrate(k,dk,block.Cb)



def contact_work(ctrl,x,tx,d):
    """Pair the same spherical unilateral penalty on the union of both broad phases."""
    from contact_waist_4f20805d import rotate_z,SIGNS
    cp=ctrl.cp
    rotation=rotate_z(np.eye(3),ctrl.theta).T
    centers=cp.rest_centers.copy()
    centers[:,1]+=SIGNS*d
    body_centers=centers@rotation
    dx=tx-x
    changes=[]
    endpoint=[[],[]]
    for band in cp.bands:
        shape=band.weights.shape
        indices=[]
        for state in (x,tx):
            ri,ui=band.candidates(state,body_centers,cp.radius,ctrl.shell.h)
            indices.append(ri*shape[1]+ui)
        union=np.union1d(*indices)
        if not len(union):continue
        ri,ui=np.unravel_index(union,shape)
        v=tx[:band.nbase].reshape(band.coeff_shape)
        dv=dx[:band.nbase].reshape(band.coeff_shape)
        jets=[];increments=[]
        for j,(a,b) in enumerate(((0,0),(1,0),(0,1))):
            mat=band.B[a][ri]*band.H[b][ui,:,None]
            extra=band.extra[j][ri,ui]
            val=np.einsum('amk,mkc->ac',mat,v,optimize=True)
            val+=extra@tx[band.nbase:]
            jets.append(band.ref[j,ri,ui]+val)
            increments.append(np.einsum('amk,mkc->ac',mat,dv,optimize=True)+extra@dx[band.nbase:])
        X,p,q=jets
        dX,dp,dq=increments
        p0,q0=p-dp,q-dq
        c0=np.cross(p0,q0); dc=np.cross(dp,q0)+np.cross(p0,dq)+np.cross(dp,dq)
        c1=np.cross(p,q)
        j0=np.linalg.norm(c0,axis=-1);j1=np.linalg.norm(c1,axis=-1)
        j0d=np.maximum(j0,1e-16);j1d=np.maximum(j1,1e-16)
        dj=np.divide(np.sum((2*c0+dc)*dc,axis=-1),j0+j1,out=np.zeros_like(j0),where=(j0+j1)>0)
        dd=np.where((j0>=1e-16)&(j1>=1e-16),dj,j1d-j0d)
        dn=(dc-c0*(dd/j0d)[:,None])/j1d[:,None]
        offset=band.sign[ri,ui,None]*ctrl.shell.h/2
        lab=(X+offset*c1/j1d[:,None])@rotation.T
        ds=(dX+offset*dn)@rotation.T
        weights=.5*ctrl.p.penalty*band.weights[ri,ui]
        for center in centers:
            final=lab-center
            r1=np.linalg.norm(final,axis=-1);r0=np.linalg.norm(final-ds,axis=-1)
            h1=np.maximum(cp.radius-r1,0.)
            h0=np.maximum(cp.radius-r0,0.)
            dh=np.divide(-np.sum((2*final-ds)*ds,axis=-1),r0+r1,
                         out=np.zeros_like(r0),where=(r0+r1)>0)
            # Intersecting nodes use the stable distance difference. Crossing nodes retain the exact one-sided law.
            diff=np.where((h0>0)&(h1>0),(h1+h0)*dh,h1*h1-h0*h0)
            changes.append(float(np.sum(weights*diff,dtype=np.longdouble)))
            endpoint[0].append(float(np.sum(weights*h0*h0,dtype=np.longdouble)))
            endpoint[1].append(float(np.sum(weights*h1*h1,dtype=np.longdouble)))
    return fsum(changes),[fsum(z) for z in endpoint]

def direct_measure(folder, owner, high, actual, x, tx, d):
    """Add the paired work during the new field's ordinary energy/gradient pass."""
    from contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d import packed,unpack
    stream=high.stream
    real_block=stream.block
    dx=tx-x
    total=len(stream.schedule)
    key=dict(field=owner,actual_increment=raw(dx),tiles=total,entry=previous.digest(HERE))
    cursor=folder/'paired_material_work.npz'
    values=dict(parts=np.zeros((2,2)))
    done=0
    if cursor.exists():
        values,meta=unpack(cursor,key)
        done=meta['next_tile']
        check(0<=done<=total and values['parts'].shape==(2,2),'Different paired work cursor')
    ordinary=folder/previous.CURSOR
    start=0
    if ordinary.is_file():
        with np.load(ordinary,allow_pickle=False) as f:
            start=json.loads(f['metadata'].item())['next_tile']
    check(start<=done<=min(total,start+1),'Paired work and material gradient have different cursors')
    def wrap(i):
        nonlocal done
        block,area=real_block(i)
        if i<done:return block,area
        check(i==done,'Nonconsecutive paired material tile')
        forms=block.forms_at
        delta=block.basis.apply(dx)
        def paired(y):
            nonlocal done
            geometry=forms(y)
            inc=np.array(tensor_work(block,y,geometry,delta))
            sums,comp=values['parts']
            merged=sums+inc
            comp+=np.where(np.abs(sums)>=np.abs(inc),(sums-merged)+inc,(inc-merged)+sums)
            sums[:]=merged
            done=i+1
            packed(cursor,key,values,next_tile=done)
            return geometry
        def one_call(y):
            try:return paired(y)
            finally:block.forms_at=forms
        block.forms_at=one_call
        return block,area
    with patch.object(stream,'block',wrap):
        trial=actual(folder,tx,d)
    check(done==total,'Missing paired work on a completed trial')
    return trial,[fsum(values['parts'][:,k]) for k in range(2)]


def signed_array(path, signature, key):
    check(path.stat().st_size==signature['bytes'] and previous.digest(path)==signature['sha256'],
          'Different archived '+str(path))
    with np.load(path,allow_pickle=False) as f:
        return json.loads(f['metadata'].item()),f[key].copy()


def archived_secants(target,ctrl,x,d,original_v,receipt,decisions):
    current=receipt['current']
    field=current['accepted_field']
    check(raw(original_v)==current['proposals'][0]['direction'] and (raw(x),raw(d))==(field['x'],field['d']),
          'Different original direction, parent or travel')
    alt=receipt['alternate_directions'][0]
    meta,v=signed_array(target/Path(alt['member']).relative_to('field/correct_8192'),alt['source'],'v')
    check(raw(v)==alt['v']==meta['payload']['v'] and meta['identity']['parent']['x']==field['x'],
          'Different signed projected-gradient direction')
    sc=receipt['material_searches'][0]
    items=[]
    for j,(row,decision) in enumerate(zip([*current['material_trials'],sc],decisions)):
        existing=j<2
        vec=(original_v if existing else v)*decision['alpha']
        tx,td=ctrl.trial(x,d,vec)
        cursor=row if existing else row['cursor']
        where=target/('trial_0_%d'%j)/previous.CURSOR if existing else target/Path(row['source_member']).relative_to('field/correct_8192')
        meta,g=signed_array(where,row['member' if existing else 'source'],'gradient')
        owner=json.loads(meta['identity'])
        check((raw(tx),raw(td))==(row['x'],row['d'])==(decision['x'],decision['d']) and
              (owner['x'],owner['travel'],owner['operator'],owner['W'],owner['A'])==
              (row['x'],row['d'],ctrl.operator_identity,raw(ctrl.W),raw(ctrl.A)) and
              meta['next_tile']==cursor['done']==cursor['total']==4436 and
              raw(g)==meta['payload'][1]==cursor['payload'][1],'Different measured 8192 trial or native gradient')
        projected=ctrl.W.T@(g+ctrl.cp.value(tx,ctrl.theta,td,ctrl.p.penalty)[1])
        check(raw(projected)==decision['observed']['projected_gradient'],'Different high-source total gradient')
        items.append((vec,projected))
    return items


def multipliers(g,S,Y):
    """Choose a descending trial from the observed gradients. The model only selects the trial."""
    from scipy.optimize import linprog
    r=np.max(np.abs(g))
    scales=r/np.maximum(np.max(np.abs(Y),axis=0),np.finfo(float).tiny)
    Z=Y*scales/r
    slopes=g@S
    objective=np.r_[np.zeros(S.shape[1]),1.]
    lhs=np.column_stack((np.vstack((Z,-Z)),-np.ones(2*len(g))))
    slope_row=slopes*scales
    if max(abs(slope_row))>0:
        lhs=np.vstack((lhs,np.r_[slope_row/max(abs(slope_row)),0.]))
        rhs=np.r_[-g/r,g/r,0.]
    else:rhs=np.r_[-g/r,g/r]
    lp=linprog(objective,A_ub=lhs,b_ub=rhs,bounds=[(-4.,4.)]*len(scales)+[(0,None)],method='highs')
    choices=[]
    if lp.success:choices.append(lp.x[:-1]*scales)
    for i in range(len(scales)):
        k=float(S[:,i]@Y[:,i])
        if slopes[i]<0 and k>0:
            row=np.zeros(len(scales));row[i]=min(1.,-slopes[i]/k);choices.append(row)
    ranked=[]
    for c in choices:
        step=S@c; change=Y@c
        slope=float(g@step);k=float(step@change)
        if np.isfinite([slope,k]).all() and slope<0:
            if k>0 and slope+.5*k>=0:
                c=c*min(1.,-slope/k);step=S@c;change=Y@c
            ranked.append((float(np.max(abs(g+change))),c))
    return min(ranked,key=lambda z:z[0])[1] if ranked else None


def search(target,it,identity,ctrl,high,actual,x,d,base,v,material,guard,original,*,receipt,decisions):
    from contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d import packed,unpack
    G=base[1]
    cert=receipt['unresolved_search']['record']['parent']
    current=receipt['current']['accepted_field']
    check(cert['physical']==identity and not ctrl.soft and not np.any(d) and ctrl.W.shape==(4203,4197),
          'Different source, fixture or allowed material space')
    anchor=dict(parent=cert,decisions=receipt['searches'][0]['decision_file_sha256'],entry=previous.digest(HERE))
    basis_file=target/'paired_measured_basis.npz'
    if not basis_file.exists():
        check(it==0 and raw(G)==current['projected_total'],'Missing measured parent gradients')
        samples=archived_secants(target,ctrl,x,d,v,receipt,decisions)
        # Full and half are on the same old line. Keep the closer measurement for its secant.
        half,projected=samples[1]
        steep,alternate=samples[2]
        packed(basis_file,anchor,dict(S=np.column_stack((half,steep)),
            Y=np.column_stack((projected-G,alternate-G))),full_trial_gradient=raw(samples[0][1]))
    basis,_=unpack(basis_file,anchor)
    S,Y=basis['S'],basis['Y']
    for j in range(it):
        update,m=unpack(target/('paired_accepted_%d.npz'%j),dict(basis=anchor,index=j))
        if j==it-1:check(m['new_x']==raw(x) and m['new_g']==raw(G),'Different accepted high-source secant')
        S=np.column_stack((S,update['step']))
        Y=np.column_stack((Y,update['gradient_change']))
    c=multipliers(G,S,Y)
    gradient_scale=np.linalg.norm(basis['S'][:,1])**2/(basis['S'][:,1]@basis['Y'][:,1])
    if c is None or (it>0 and np.max(abs(G+Y@c))>=np.max(abs(G))):
        # This is an initial scale for a fresh steepest-descent ray. Its curvature is measured on that ray.
        direction=-gradient_scale*G
        strategy='current projected gradient with previous scale'
    else:
        direction=S@c
        strategy='measured projected-gradient secants'
    slope=float(G@direction)
    check(np.isfinite(slope) and slope<0,'No descending measured direction')
    start=dict(parent_x=raw(x),d=raw(d),projected=raw(G),iteration=it,physical=identity,
               archive=receipt['archive']['archive_sha256'],strategy=strategy,
               basis=raw(S),differences=raw(Y),source='g5t8192',entry=previous.digest(HERE))
    previous.saved_direction(target/('paired_direction_%d.npz'%it),start,direction)
    current_contact,contact_g,*_=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
    shell_g=high(x)[1]
    check(raw(ctrl.W.T@(shell_g+contact_g))==raw(G),'Different true parent projected gradient')
    alpha=1.
    seen={raw(x)}
    previous_trials={row['x'] for row in decisions} if it==0 else set()
    for j in range(13):
        guard()
        step=alpha*direction
        tx,td=ctrl.trial(x,d,step)
        xid=raw(tx)
        if xid in seen:break
        if xid in previous_trials:
            alpha*=.5
            continue
        seen.add(xid)
        check(raw(td)==raw(d),'Different fixed finger displacement')
        folder=target/('paired_%d_%02d'%(it,j))
        folder.mkdir(parents=True,exist_ok=True)
        owner=dict(start=start,alpha=alpha,direction=raw(direction),trial_x=xid)
        coordinates=folder/'coordinates.npz'
        if coordinates.exists():
            saved,_=unpack(coordinates,owner)
            check((raw(saved['x']),raw(saved['d']),raw(saved['step']))==(xid,raw(d),raw(step)),
                  'Different saved trial coordinates')
        else:packed(coordinates,owner,dict(x=tx,d=td,step=step))
        try:
            trial,pieces=direct_measure(folder,owner,high,actual,x,tx,td)
        except ValueError as err:
            if str(err) not in ('Degenerate parent or trial tile','Degenerate or nonfinite fine-rule field'):raise
            save(folder/'decision.json',dict(accepted=False,degenerate=True,reason=str(err),owner=owner))
            alpha*=.5
            continue
        e,g,obs=trial
        check((obs['x_sha256'],obs['d_sha256'],obs['source_rule'],obs['operator_identity'])==
              (xid,raw(d),'g5t8192',ctrl.operator_identity),'Different high-source trial')
        new_contact=ctrl.cp.value(tx,ctrl.theta,td,ctrl.p.penalty)[0]
        check(new_contact/1000==obs['contact_J'] and current_contact/1000==base[2]['contact_J'],
              'Different measured contact energy')
        contact_delta,paired_contact=contact_work(ctrl,x,tx,d)
        work=fsum([*pieces,contact_delta])
        rhs=1e-4*float(G@step)
        ok=bool(np.isfinite(g).all() and obs['proper_pose'] and obs['constraint_residual']<1e-7 and
                rhs<0 and work<=rhs)
        derivative=float(g@direction)
        k=(derivative-slope)/alpha
        save(folder/'decision.json',dict(owner=owner,accepted=ok,field=obs,membrane_difference_Nmm=pieces[0],
             bending_difference_Nmm=pieces[1],contact_difference_Nmm=contact_delta,difference_Nmm=work,
             contact_ends_Nmm=[float(current_contact),float(new_contact)],paired_contact_ends_Nmm=paired_contact,
             ordinary_contact_difference_Nmm=float(new_contact-current_contact),
             total_difference_from_rounded_Nmm=float(e-base[0]),armijo_work_Nmm=rhs,
             coefficient_gradient_work_Nmm=float(np.longdouble(shell_g+contact_g)@np.longdouble(tx-x)),
             initial_derivative_Nmm=slope,final_derivative_Nmm=derivative,projected_gradient=raw(g)))
        if ok:
            packed(target/('paired_accepted_%d.npz'%it),dict(basis=anchor,index=it),
                   dict(step=step,gradient_change=g-G),new_x=xid,new_g=raw(g),trial=j)
            return tx,td,trial,step
        alpha=min(.5*alpha,-slope/k) if k>0 else .5*alpha
    save(target/'paired_search_stop.json',dict(parent=start,accepted=False,projected_inf=base[2]['projected_inf']))
    return None


def run(a):
    check(previous.digest(a.request)==a.request_sha,'Different paired-work request')
    plan=json.loads(a.request.read_bytes())
    receipt=previous.reader.signed(plan['current'])
    decisions=previous.reader.signed(plan['decisions'])
    original_job=previous.reader.signed(receipt['execution'][2])
    check(receipt['verified_archive_read'] and receipt['execution'][0][1]==previous.digest(previous.HERE)
          and original_job['script']==previous.HERE.name and plan['later_archive']==receipt['archive']
          and receipt['current']['accepted_step']==0 and not receipt['current']['accepted_field_stationary']
          and receipt['unresolved_search']['record']['exhausted_measured_directions']
          and decisions['source']==receipt['searches'][0]['original']
          and plan['decisions'][1]==receipt['searches'][0]['decision_file_sha256']
          and [(t['kind'],t['alpha'],t['observed']['accepted']) for t in decisions['decisions']]==
              [('saved',1,False),('saved',.5,False),('gradient',1,False)],'Different measured search history')
    registered=previous.reader.signed(receipt['execution'][1])
    check(all(plan[k]==v for k,v in registered.items() if k!='later_archive'),'Different original source registration')
    check(sha256(plan['original_manifest_text'].encode()).hexdigest()==registered['read_manifest'][1],
          'Different original run manifest')
    signed=previous.reader.signed
    def retained(pair):
        if pair==registered['read_manifest']:return json.loads(plan['original_manifest_text'])
        return signed(pair)
    bound=partial(search,receipt=receipt,decisions=decisions['decisions'])
    origin=dict(entry=previous.digest(HERE),field=plan['current'],decisions=plan['decisions'],
                archive=receipt['archive'],execution=receipt['execution'],parent=receipt['current']['accepted_field']['x'])
    run_physical=previous.physical.run
    def with_restart(child):
        restore_registered=previous.physical.restore_checkpoint
        def restore(dest):
            from zipfile import ZipFile
            restore_registered(dest)
            marker='paired_material_job_origin.json'
            a0=plan.get('paired_archive')
            if a0:
                tmp=dest.grid_dir/'additional_paired_source.zip'
                previous.reader.archive_download(a0,tmp)
                with ZipFile(tmp) as z:
                    names=z.namelist()
                    check(len(set(names))==len(names) and json.loads(z.read(marker))==origin and
                          z.read('retained_8192_half_step_identity.json')==
                          (dest.out/'retained_8192_half_step_identity.json').read_bytes(),
                          'Different prior paired-work execution or measured parent')
                    for key in names:
                        path=Path(key)
                        if path.parts[:2]!=('field','correct_8192') or path.suffix not in ('.npz','.json'):continue
                        check(not path.is_absolute() and '..' not in path.parts and key==path.as_posix(),
                              'Invalid paired checkpoint member')
                        name=path.parts[2]
                        # Reuse search state, its iterate/curvature updates, and any final independent-source checkpoints.
                        # The three old high-source trial files retain their original archive identity.
                        if not (name.startswith(('paired_','accepted_secant_','proposal_')) or name in
                                ('accepted.npz','response.json','g5t4096_tiles.npz','g3t4096_tiles.npz')):continue
                        file=dest.out/path
                        file.parent.mkdir(parents=True,exist_ok=True)
                        file.write_bytes(z.read(key))
            save(dest.out/marker,origin)
        with patch.object(previous.physical,'restore_checkpoint',restore):
            return run_physical(child)
    with patch.object(previous.reader,'signed',retained),patch.object(previous,'descend',bound), \
            patch.object(previous.physical,'run',with_restart):
        return previous.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('request','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    args=parser.parse_args()
    try:sys.exit(run(args))
    except Exception as exc:
        save(args.out/'paired_material_stop.json',dict(type=type(exc).__name__,error=str(exc),
             trace=traceback.format_exc()[-4500:]))
        raise
