"""Use the same lifted spacetime coefficients for a changing genuine initial surface and its later physical frames."""
import json
import sys
from pathlib import Path
import numpy as np
import clarabel
from scipy import sparse

import r939_lift_all_spatial_and_temporal_spindle_coefficients_into_one_gram_cone_and_recover_the_actual_three_dimensional_fixed_metric_field as lift

wide,repair=lift.wide,lift.repair
Coordinates=lift.Coordinates
Jet=wide.Jet
CENTER=np.array([2433437,-159725,-75724],dtype=float)/1048576


def make_anchors(worlds,training,marks,count):
    anchors=[]
    for m in marks:
        il,it,addr=m['source'];z=worlds[training[il]]
        point=z['jets'][0,0,addr]
        if any(np.linalg.norm(point-np.asarray(prev['center']))<.28 for prev in anchors):continue
        anchor={**m,'center':point.tolist(),'duration':2.,'time':.6,'radius':max(m['radius'],.9)}
        anchors.append(anchor)
        if len(anchors)==count:break
    if not anchors:raise ValueError('empty initial-space family')
    return anchors


def initial_fields(Y,s,anchors,edge):
    raw=lift.all_basis(Y,s,.6,anchors,edge)
    ss=Jet(np.ones(len(s)))
    fields=[Jet.array(raw[:,:,j]) for j in range(len(anchors))]
    for f in fields:ss=ss+f*f
    dist=Jet(np.zeros(len(s)))
    for j in range(3):
        a=Jet.array(Y[:,:,j])-CENTER[j];dist=dist+a*a
    support=wide.smooth_cut(dist,3.37**2,3.45**2)
    w=(2/np.sqrt(len(anchors)))*support/ss
    return np.stack([(w*f).a for f in fields],axis=-1)


def all_fields(z,it,coords,edge):
    init=z['moving_initial_modes']
    if it==0:return np.concatenate([init,np.zeros((6,len(z['s']),len(coords.dynamic)))],axis=2)
    return np.concatenate([init,lift.all_basis(z['jets'][it],z['s'],z['times'][it],coords.dynamic,edge)],axis=2)


def arrays(worlds,cfg,coords,training,edge):
    w1=[];w2=[];u1=[];u2=[];curves=[];balls=[];counts=[]
    for iz in training:
        z=worlds[iz]
        for it in sorted(set([0]+list(wide.lie.select_times(z,cfg['lift_times'])))):
            f=repair.frame(z,it,cfg);n=len(z['s']);t=z['times'][it]
            B=all_fields(z,it,coords,edge)
            rate=np.max(abs(f['rate']),axis=1)
            # Regular coverage and both tails of the actual spectrum.
            ids=np.unique(np.r_[np.arange(iz+it,n,cfg['lift_stride']),np.argsort(rate)[-cfg['lift_hot']:],
                                 np.argsort(f['rate'][:,0])[:cfg['lift_hot']//2]])
            deriv=B[1:3,ids].transpose(1,2,0)
            d=np.concatenate([f['P'][ids],deriv],axis=1)@z['whiten'][ids]
            w1.append(d[:,:,0]);w2.append(d[:,:,1])
            P0=wide.space.lib.cap.tangent(z['jets'][0])[ids]
            base_der=all_fields(z,0,coords,edge)[1:3,ids].transpose(1,2,0)
            ref=np.concatenate([P0,base_der],axis=1)@z['whiten'][ids]
            u1.append(ref[:,:,0]);u2.append(ref[:,:,1])
            K,V,N,I=f['K'],f['V'],f['N'],f['I']
            for col in range(2):
                selected=np.argsort(abs(K[:,col]))[-cfg['lift_focal']:]
                a,b=V[selected,:,col].T;ks=K[selected,col];sgn=np.sign(ks)
                pv=f['Y'][1,selected]*a[:,None]+f['Y'][2,selected]*b[:,None]
                dv=B[1,selected]*a[:,None]+B[2,selected]*b[:,None]
                acc=f['Y'][3,selected]*a[:,None]**2+2*f['Y'][4,selected]*(a*b)[:,None]+f['Y'][5,selected]*b[:,None]**2
                tangent=np.linalg.solve(I[selected],wide.space.tr(f['P'][selected])@acc[:,:,None])[:,:,0]
                d2=B[3,selected]*a[:,None]**2+2*B[4,selected]*(a*b)[:,None]+B[5,selected]*b[:,None]**2
                d2-=B[1,selected]*tangent[:,0,None]+B[2,selected]*tangent[:,1,None]
                gradient=d2[:,:,None]*N[selected,None,:]-2*ks[:,None,None]*dv[:,:,None]*pv[:,None,:]
                row=coords.physical_rows(sgn[:,None,None]*gradient)
                row[:,coords.bend]=-1
                curves.append((row,-abs(ks)))
            selected=np.argsort(f['gap'])[-cfg['lift_contact']:]
            selected=selected[(f['dist'][selected]>1e-8)&(f['opp'][selected]!=selected)]
            if len(selected):
                other=f['opp'][selected];v=(f['plus'][selected]-f['minus'][other])/f['dist'][selected,None]
                grad=np.zeros((len(selected),len(coords.marks),3))
                for src,sign in [(selected,-1),(other,1)]:
                    ok=np.flatnonzero(src<n);i=src[ok]
                    grad[ok]+=sign*B[0,i,:,None]*v[ok,None,:]
                    tangent=np.linalg.solve(I[i],wide.space.tr(f['P'][i])@v[ok,:,None])[:,:,0]
                    dB=B[1,i]*tangent[:,0,None]+B[2,i]*tangent[:,1,None]
                    grad[ok]+=cfg['radius']*dB[:,:,None]*N[i,None,:]
                row=coords.physical_rows(grad);row[:,coords.ball]=-1
                balls.append((row,-f['gap'][selected]))
            counts.append([iz,int(it),len(ids)])
    return np.vstack(w1),np.vstack(w2),np.vstack(u1),np.vstack(u2),curves,balls,counts


def model(coords,W,V,U,T,curves,balls,cfg,out,stage):
    n=coords.n;size=coords.size
    rows=[];rhs=[];cones=[]
    def add(A,b,cone):
        rows.append(sparse.csc_matrix(A));rhs.append(np.asarray(b).ravel());cones.append(cone)
    eye=np.eye(size);anchor=np.flatnonzero(coords.i<3)
    diagonal=coords.i==coords.j
    add(eye[anchor],diagonal[anchor].astype(float),clarabel.ZeroConeT(6))
    add(-eye[:coords.num],np.zeros(coords.num),clarabel.PSDTriangleConeT(n))
    lin=[];target=[]
    for A,b in curves+balls:
        lin.append(A);target.append(b)
    take=np.flatnonzero(diagonal&(coords.i>=3))
    lin.extend([eye[take],-eye[[coords.metric,coords.bend,coords.ball]]])
    target.extend([np.full(len(take),cfg['lift_trust']**2),np.zeros(3)])
    A=np.vstack(lin);target=np.concatenate(target)
    add(A,target,clarabel.NonnegativeConeT(len(target)))
    g11=coords.products(W,W);g22=coords.products(V,V);g12=coords.products(W,V)
    # For every point, these two three-dimensional Lorentz cones are the exact
    # full upper and lower spectral inequalities in the lifted Gram matrix.
    h11=coords.products(U,U);h22=coords.products(T,T);h12=coords.products(U,T)
    e0=cfg['joint_band']
    for sign in [1,-1]:
        factor=1+sign*e0
        a11=sign*(g11-factor*h11);a22=sign*(g22-factor*h22);a12=sign*(g12-factor*h12)
        arr=np.stack([a11+a22,a11-a22,2*a12],axis=1)
        arr[:,0,coords.metric]=-2
        R=arr.reshape(-1,size);b=np.zeros((len(W),3))
        rows.append(sparse.csc_matrix(R));rhs.append(b.ravel())
        cones.extend(clarabel.SecondOrderConeT(3) for _ in W)
    A=sparse.vstack(rows,format='csc');b=np.concatenate(rhs);P=sparse.csc_matrix((size,size))
    sparse.save_npz(out/f'lift-constraints-{stage}.npz',A)
    np.savez_compressed(out/f'lift-coordinates-{stage}.npz',rhs=b,W=W,V=V,U=U,T=T,tri_row=coords.i,tri_col=coords.j)
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=160;settings.max_threads=2
    settings.tol_feas=4e-8;settings.tol_gap_rel=4e-8;settings.tol_gap_abs=4e-8
    # A dense coefficient Gram block should stay one PSD block.
    settings.chordal_decomposition_enable=False
    C=np.zeros((n-3,3));records=[]
    for it,penalty in enumerate(cfg['rank_penalties']):
        embedding=np.vstack((np.eye(3),C))
        null=np.eye(n)-embedding@np.linalg.solve(embedding.T@embedding,embedding.T)
        q=np.zeros(size);q[:coords.num]=penalty*null[coords.i,coords.j]*coords.scale
        q[[coords.metric,coords.bend,coords.ball]]=[1,cfg['lift_kweight'],cfg['lift_bweight']]
        ans=clarabel.DefaultSolver(P,q,A,b,cones,settings).solve()
        if str(ans.status) not in ('Solved','AlmostSolved'):
            print('SPINDLE_LIFT_STOP',stage,it,str(ans.status),flush=True);break
        x=np.asarray(ans.x);M=coords.unpack(x);C=M[3:,:3]
        deficit=M[3:,3:]-C@C.T
        BB=np.stack((W[:,3:],V[:,3:]),axis=-1)
        missing=wide.space.tr(BB)@deficit@BB
        obs=np.linalg.eigvalsh(missing)
        d=np.stack((W[:,:3]+W[:,3:]@C,V[:,:3]+V[:,3:]@C),axis=-1)
        d0=np.stack((U[:,:3]+U[:,3:]@C,T[:,:3]+T[:,3:]@C),axis=-1)
        I0=wide.space.tr(d0)@d0
        J=wide.space.tr(np.linalg.inv(np.linalg.cholesky(I0)))
        true=np.linalg.eigvalsh(wide.space.tr(d@J)@(d@J))-1
        B0=np.stack((U[:,3:],T[:,3:]),axis=-1)
        miss0=wide.space.tr(B0)@deficit@B0
        upper=(1+cfg['joint_band'])*miss0-missing;lower=missing-(1-cfg['joint_band'])*miss0
        defect=max(np.linalg.eigvalsh(wide.space.tr(J)@upper@J).max(),np.linalg.eigvalsh(wide.space.tr(J)@lower@J).max())
        rec=dict(index=it,penalty=penalty,status=str(ans.status),iterations=int(ans.iterations),time=float(ans.solve_time),
                 predicted=x[[coords.metric,coords.bend,coords.ball]].tolist(),missing_trace=float(np.trace(deficit)),
                 moving_reference_loss=float(defect),initial_metric_min=float(np.linalg.eigvalsh(I0).min()),missing_min=float(obs.min()),missing_max=float(obs.max()),metric_selected=float(abs(true).max()),
                 lift_dim=n,rows=A.shape[0],nnz=A.nnz,metric_sites=len(W))
        records.append((C.copy(),rec))
        np.savez_compressed(out/f'lift-solution-{stage}-{it}.npz',M=M,C=C,remainder=deficit,
                            objective=q,primal=x,dual=np.asarray(ans.z),slack=np.asarray(ans.s),summary=json.dumps(rec))
        print('SPINDLE_LIFT_SOLVE',json.dumps(rec),flush=True)
    return records


def actual(z,coords,edge,C,a):
    X=np.stack([y+a*(all_fields(z,it,coords,edge)@C) for it,y in enumerate(z['jets'])])
    P=wide.space.lib.cap.tangent(X[0]);G=wide.space.tr(P)@P
    if np.min(np.linalg.det(G))<=0:raise ValueError('initial candidate is not immersed at a material site')
    return {**z,'jets':X,'G':G,'whiten':wide.space.des.whiten(X[0])}


def run(cfg,out):
    worlds=[wide.space.des.arrays(cfg['joint_template'].format(i=i)) for i in range(5)]
    for z in worlds:z['whiten']=wide.space.des.whiten(z['jets'][0])
    initial=[z['jets'][0].copy() for z in worlds]
    originalG=[z['G'].copy() for z in worlds]
    donor=wide.offsets.Donors(cfg);edge=donor.cap.pole-donor.cap.S*donor.flat-.012
    rep=dict(source=cfg['joint_parent'],steps=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2,default=lambda x:x.item())+'\n')
    def geometry(data):return [wide.geometry(z,cfg) for z in data]
    def score(v):return max(x['e'] for x in v)+cfg['lift_kweight']*max(x['k'] for x in v)+cfg['lift_bweight']*max(x['ball'] for x in v)
    rep['before']=geometry(worlds);save()
    # Only one moving-initial step is allowed in this design. The support proof
    # uses the original X0 and the single total initial coefficient budget.
    training=cfg['lift_training'];dynamic=lift.marks_for(worlds,cfg,training)
    anchors=make_anchors(worlds,training,dynamic,cfg['initial_mode_count'])
    coords=Coordinates(anchors+dynamic);coords.dynamic=dynamic
    for z in worlds:z['moving_initial_modes']=initial_fields(z['jets'][0],z['s'],anchors,edge)
    W,V,U,T,curves,balls,counts=arrays(worlds,cfg,coords,training,edge)
    it=dict(anchors=anchors,dynamic=dynamic,counts=counts,models=[]);rep['steps'].append(it);save()
    solved=model(coords,W,V,U,T,curves,balls,cfg,out,0)
    best=score(rep['before']);winner=None
    for C,rec in solved:
        if np.linalg.norm(C[:len(anchors)],axis=1).max()>.086:
            raise ValueError('the real initial coefficient exceeds the diameter allowance')
        rec['trials']=[];it['models'].append(rec);save()
        for a in cfg['joint_scales']:
            moved=[actual(z,coords,edge,C,a) for z in worlds];g=geometry(moved)
            change=[float(np.linalg.norm(z['jets'][0,0]-Q[0],axis=1).max()) for z,Q in zip(moved,initial)]
            dG=[float(abs(z['G']-G).max()) for z,G in zip(moved,originalG)]
            rec['trials'].append(dict(scale=a,geometry=g,initial_displacements=change,initial_gram_changes=dG));save()
            if max(x['e'] for x in g)<max(x['e'] for x in rep['before'])+.00003 and score(g)<best-1.e-7:
                best=score(g);winner=moved;it['accepted']=dict(model=rec['index'],scale=a,
                    initial_displacements=change,initial_gram_changes=dG)
    if winner is not None:worlds=winner
    rep['final']=geometry(worlds)
    for i,z in enumerate(worlds):np.savez_compressed(out/f'moving-lift-spindle-{i}.npz',
        **{key:z[key] for key in ('s','u','times','jets','G','poles','pole_normals')})
    save();print('MOVING_INITIAL_LIFT_FINAL',json.dumps(dict(accepted=it.get('accepted'),geometry=rep['final'])),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
