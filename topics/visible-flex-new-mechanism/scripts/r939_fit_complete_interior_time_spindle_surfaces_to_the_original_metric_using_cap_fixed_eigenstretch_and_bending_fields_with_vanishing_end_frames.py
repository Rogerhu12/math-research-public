"""Reduce actual middle-frame metric strain and bending while keeping both end-frame geometries fixed."""
from pathlib import Path
import json,time,hashlib,sys
import numpy as np
from scipy import sparse
import r939_evaluate_the_full_spindle_family_with_all_saved_cap_height_bends_and_an_independent_nine_time_material_registration as film
import r939_move_true_intermediate_spindle_frames_with_cap_fixed_tangential_stretch_fields_and_focal_corrections_that_vanish_at_both_endpoint_times as shape
from r939_deform_the_free_upper_spindle_at_the_actual_disk_height_under_four_boundary_energy_tests_and_two_complete_material_atlases import prev,area,compose,compact_contacts,make,ball_rows,assemble,audit,dual_covectors
from r939_solve_exact_active_lorentz_subsets_of_the_retained_material_models_and_check_every_original_primal_and_dual_row import exchange

def select(F,d,count=240):
    l=np.linalg.inv(np.linalg.cholesky(d['reference_G']));vals=np.linalg.eigvalsh(l@F['G']@l.transpose(0,2,1))
    peak=abs(vals-1).max(axis=1);cur=abs(F['K']).max(axis=1)
    return np.unique(np.r_[np.argsort(-peak)[:count],np.argsort(-cur)[:count],np.arange(0,len(peak),max(2,len(peak)//count))])

def merge(frames,data,idx):
    f={k:np.concatenate([r[k][i] for r,i in zip(frames,idx)]) for k in ('X','T','N','II','G','K')}
    return f,np.concatenate([d['reference_G'][i] for d,i in zip(data,idx)])

def optimize(F,G,H,Q,GQ,w,fields,op,cfg,out,key,counts):
    units=np.concatenate([np.full(f.size,op['broad_box'] if j<2 else op['strain_box'] if isinstance(f,shape.Strain) else op['bend_box']) for j,f in enumerate(fields)])
    n=len(units);nv=n+4;r=op['r'];A0,L,D=prev.derivatives(F,G,fields)
    ED=[sparse.hstack((sparse.csr_matrix(j*units),sparse.csr_matrix((len(G),4)))) for j in D]
    scale=max(float(abs(np.linalg.eigvalsh(A0)).max()),1.e-6)
    k0=float(abs(F['K']).max());b=[];rows=[]
    def row(col,i,threshold):
        z=np.zeros(nv);z[:n]=col*units
        if i is not None:z[n+i]=-1
        rows.append(z);b.append(threshold)
    kid,kv,kd=prev.bends(F,fields,op['curvature_rows'])
    for k,col in zip(kv,kd):row(r*col,1,1-r*k)
    for k,col in zip(kv,kd):
        if k>k0-.012:row(col,None,(k0-k)*.75+op['model_k_room'])
    tests,local,n0=prev.pairs(F,H,r,op['pair_sites'],1361);db=ball_rows(local,n0,tests,fields,r)
    for item,col in zip(tests,db):row(100*col,2,-100*item[0])
    area0=w@np.sqrt(np.linalg.det(GQ));aw=w*np.sqrt(np.linalg.det(Q['G']))/area0
    area_ratio=aw.sum();S=aw[:,None,None]*(np.linalg.inv(Q['G'])@Q['T']);ac=np.concatenate([f.stress(Q,S) for f in fields])
    row(ac,3,1-area_ratio);row(-ac,3,area_ratio-1)
    obj=np.r_[np.zeros(n),1.,op['curvature_weight'],op['ball_weight'],op['area_weight']]
    lower=np.r_[-np.ones(n),np.zeros(4)];upper=np.r_[np.ones(n),scale+.1,3.,2.,1.]
    A,b,meta=assemble(A0,ED,obj,lower,upper,n,sparse.csr_matrix(rows),np.array(b))
    seed=dict(primal=np.r_[np.zeros(n),scale,max(0.,r*k0-1),max(0.,max(k[0] for k in tests))*100,abs(area_ratio-1)],dual=np.zeros(len(b)))
    sparse.save_npz(out/(key+'-model.npz'),A)
    ans,z,y,s,ns,sec,rr=exchange(A,b,obj,meta,seed,cfg,out,key,counts)
    check=audit(A,b,obj,z,y,s,meta);gate=max(check['maximum_stationarity'],abs(check['signed_primal_dual_gap']),check['maximum_primal_equation'],-check['minimum_actual_linear_margin'],-check['minimum_actual_soc_margin'],-check['minimum_dual_soc_margin'],-check['minimum_dual_linear_margin'])
    delta=z[:n]*units;linear=A0.copy()
    for row,(i,j) in zip(D,[(0,0),(0,1),(1,1)]):linear[:,i,j]+=row@delta;linear[:,j,i]=linear[:,i,j]
    spec=float(abs(np.linalg.eigvalsh(linear)).max());u=dual_covectors(y,meta,L,F['G'])
    # Direct comparison of the normalized spectral contribution and the true pullback covector for a fixed combined direction.
    dx=np.einsum('nki,nij,nlj->nkl',np.linalg.inv(L),linear-A0,np.linalg.inv(L))
    transfer=abs(np.sum(u['metric_covector']*dx)-np.sum(u['whitened_metric_covector']*(linear-A0)))
    np.savez_compressed(out/(key+'-solution.npz'),primal=z,dual=y,slack=s,weights=units,raw_rhs=b,objective=obj,initial_H=A0,moving_area_ratio=area_ratio,area_gradient=ac,active_curvature=kid,**u)
    return delta,dict(status=str(ans.status),gate=gate,physical_spectrum_violation=spec-z[n],pressure_transfer=transfer,accepted_model=bool(str(ans.status)=='Solved' and max(gate,spec-z[n],transfer)<=cfg['numeric_gate']),iterations=len(rr),actual_solve_seconds=sec,total_solve_ns=ns),ac@delta

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder,out=map(Path,sys.argv[2:4]);op=cfg['interior_spatial'];start=time.perf_counter();M=film.Movie(cfg,folder);rows=[]
    counts={k:0 for k in ['reduced_conic_matrices_formed','new_reduced_conic_solves','full_original_kkt_checks','new_cuts_added']}
    def emit(kind,**kw):
        rec=dict(kind=kind,seconds=time.perf_counter()-start,**kw);rows.append(rec);(out/'summary.json').write_text(json.dumps(dict(rows=rows),default=prev.base.mat.scalar,allow_nan=False))
        print('REGISTERED_INTERIOR_WORLD',kind,json.dumps(rec,default=prev.base.mat.scalar)[:4700],flush=True)
    def named(p):return prev.base.base.read(folder/p)
    def torus(t,x,u):return M.eval(t,x,u,True)
    xg,xw=np.polynomial.legendre.leggauss(op['area_order']);ax=np.linspace(0,1,op['area_cells']+1)
    x=((ax[:-1,None]+ax[1:,None])/2+np.diff(ax)[:,None]*xg/2).ravel();ww=(np.diff(ax)[:,None]*xw/2).ravel();uv=(np.arange(op['area_angles'])+.431)*2*np.pi/op['area_angles']
    xq,uq=np.meshgrid(x,uv,indexing='ij');xq=xq.ravel();uq=uq.ravel();weights=np.repeat(ww,len(uv))*2*np.pi/len(uv)
    ref=torus(0.,xq,uq);GQ=ref['G'];np.savez_compressed(out/'fixed-interior-reference-area-collocation.npz',x=xq,u=uq,W=prev.base.base.jets(ref),weights=weights,G=GQ)
    times=cfg['nine_actual_times'];done=[]
    for ti in op['anchors']:
        t=times[ti];cap=M.cap(t);H=prev.base.hard_frame(*M.hard(t));data=[named(f'selected-{ti}-{i}.npz') for i in range(4)]
        frames=[compose(prev.base.base.from_w(d['W']),M.after_joint(t)) for d in data];base_shapes=[f['X'].copy() for f in frames]
        base_normals=[f['N'].copy() for f in frames];Q=torus(t,xq,uq);initialQ=Q
        stations=np.linspace(0,len(data[0]['x'])-1,13,dtype=int);audit_error=abs(prev.base.base.jets(torus(t,data[0]['x'][stations],data[0]['u'][stations]))-prev.base.base.jets(frames[0])[:,stations]).max()
        if audit_error>5e-7:raise ArithmeticError(('Recovered time and material atlas disagree',t,audit_error))
        area0=weights@np.sqrt(np.linalg.det(GQ));area_ratio=lambda Y:float(weights@np.sqrt(np.linalg.det(Y['G']))/area0)
        allfields=[];groups=[];bgeom=lambda ff,ref:compact_contacts(ff,ref,op,op['check_contacts'],1591)
        for it in range(op['steps']):
            I=[select(f,d,op['site_quota']) for f,d in zip(frames,data)];F,G=merge(frames,data,I)
            theta=.67*ti+.41*it;fields=make(op,cap,theta,it)
            cur,_=shape.bend.select(frames,cap,op);met,_=shape.choose(frames,data,cap,op);fields+=met+cur
            sol,r,pa=optimize(F,G,H,Q,GQ,weights,fields,op,cfg,out,f'interior-{ti}-{it}',counts)
            cuts=np.split(sol,np.cumsum([f.size for f in fields])[:-1])
            oldG=np.array([prev.base.metrics(d,f)['gram'] for d,f in zip(data,frames)]);oldK=np.array([abs(f['K']).max() for f in frames]);b0=bgeom(F,H);old_area=area_ratio(Q)
            emit('model',time=t,anchor=ti,iteration=it,cone=r,spectrum=oldG,curvature=oldK,area=old_area,base_normalized_area_gradient=pa,local_counts=[len(met),len(cur)],basis_sites=len(G),audit=audit_error)
            if not r['accepted_model']:break
            accepted=False
            for a in op['amplitudes']:
                act=list(zip(fields,[a*c for c in cuts]))
                for j,(f,c) in enumerate(act):
                    if j<2:f.steps=max(1,int(np.floor(f.bound(c)[1]/(2*op['midpoint_margin'])))+1)
                    elif isinstance(f,shape.Strain):f.steps=max(1,int(np.floor(f.bound(c)[1]/.80))+1)
                z=compose(F,act);h=compose(H,act);q=compose(Q,act);c=float(abs(z['K']).max());bb=bgeom(z,h)
                if c>oldK.max()+op['work_k_room'] or np.any(bb>np.maximum(0,b0)+op['ball_room']) or abs(area_ratio(q)-1)>abs(old_area-1)+op['area_room']:
                    emit('geometric_reject',anchor=ti,iteration=it,amplitude=a,curvature=c,balls=bb,area=area_ratio(q));continue
                nextf=[compose(f,act) for f in frames];ng=np.array([prev.base.metrics(d,y)['gram'] for d,y in zip(data,nextf)]);nk=np.array([abs(y['K']).max() for y in nextf]);newball=[bgeom(y,h) for y in nextf];oldball=[bgeom(y,H) for y in frames]
                valid=bool(np.all(ng<oldG-1e-6) and nk.max()<=oldK.max()+op['work_k_room'] and np.all(nk<=oldK+op['individual_k_room']) and np.all(np.asarray(newball)<=np.maximum(0.,oldball)+op['ball_room']))
                emit('trial',anchor=ti,iteration=it,amplitude=a,spectrum=ng,curvature=nk,ordered=np.array(newball),area=area_ratio(q),accepted=valid)
                if valid:
                    import copy
                    allfields.extend([(copy.copy(f),c.copy()) for f,c in act]);groups.append([(copy.copy(f),c.copy()) for f,c in act])
                    rec=dict(theta=theta,iteration=it,time=t,left=times[ti-1],right=times[ti+1],coeff=a*sol,steps=[f.steps for f in fields[:2]],stretch_steps=[f.steps for f in met],strain_center=[f.center for f in met],strain_axis=[f.e for f in met],strain_radius=[f.rad for f in met],bend_center=[f.center for f in cur],bend_axis=[f.e for f in cur],bend_tangent=[f.v for f in cur],bend_radius=[f.rad for f in cur],op_json=json.dumps(op))
                    np.savez_compressed(out/f'accepted-interior-physical-{ti}-{it}.npz',**rec)
                    frames=nextf;H=h;Q=q;accepted=True;break
            if not accepted:break
        for k,(f,d) in enumerate(zip(frames,data)):
            dv=f['X']-base_shapes[k];gap=np.abs(np.sum(dv*base_normals[k],axis=1))
            np.savez_compressed(out/f'interior-actual-{ti}-{k}.npz',x=d['x'],u=d['u'],W=prev.base.base.jets(f),reference_G=d['reference_G'])
            emit('layout',anchor=ti,layout=k,measure=prev.base.metrics(d,f),displacement=float(np.linalg.norm(dv,axis=1).max()),max_old_normal_displacement=float(gap.max()),rms_old_normal_displacement=float(np.linalg.norm(gap)/np.sqrt(len(gap))))
        np.savez_compressed(out/f'interior-actual-area-{ti}.npz',x=xq,u=uq,weights=weights,reference_G=GQ,W=prev.base.base.jets(Q),parent_W=prev.base.base.jets(initialQ))
        if allfields:
            for tt in ((t+times[ti-1])/2,(t+times[ti+1])/2):
                alpha=shape.activation(tt,times[ti-1],t,times[ti+1]);plane=M.cap(tt)
                ix=np.arange((ti+2)%11,len(data[3]['x']),9);d={k:data[3][k][ix] for k in ['x','u','reference_G']};Z=torus(tt,d['x'],d['u']);F0=Z
                for group in groups:
                    applied=[]
                    for f,c in group:
                        import copy
                        a=copy.copy(f);a.cap=plane;applied.append((a,alpha*c))
                    Z=compose(Z,applied)
                np.savez_compressed(out/f'interior-between-{ti}-{tt:.9f}.npz',x=d['x'],u=d['u'],W=prev.base.base.jets(Z),reference_G=d['reference_G'],parent_W=prev.base.base.jets(F0))
                emit('intervening',anchor=ti,time=tt,activation=alpha,points=len(ix),before=prev.base.metrics(d,F0),after=prev.base.metrics(d,Z))
        done.append([ti,len(groups)])
    names=[]
    for path in sorted(out.glob('*.npz')):
        with path.open('rb') as f:names.append(dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest()))
    emit('complete',accepted_by_time=done,counts=counts,members=names)
if __name__=='__main__':main()
