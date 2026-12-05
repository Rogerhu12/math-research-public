"""Use all eight retained material layouts in the curvature selection and in every accepted physical step."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from r939_deform_the_free_upper_spindle_at_the_actual_disk_height_under_four_boundary_energy_tests_and_two_complete_material_atlases import Boundary,make,area,compose,compact_contacts,sparse,clarabel,assemble,audit,dual_covectors,ball_rows,prev
import r939_bend_separate_high_curvature_points_of_the_actual_spindle_by_cap_fixed_normal_quadratics_in_their_measured_principal_directions as local
import r939_restore_the_full_cap_fixed_midpoint_motion_on_the_moving_spindle_disk_and_the_original_registered_material_atlas as restore

def merged(frames,ids,keys):
    return {k:np.concatenate([f[k][ix] for f,ix in zip(frames,ids)]) for k in keys}

def choose(frames,archives,op):
    indices=[];M=[];reference=[]
    for i,(F,d) in enumerate(zip(frames,archives)):
        k=abs(F['K']).max(axis=1);block=110+37*i
        ii=np.unique(np.r_[np.argsort(-k)[:op['keep_bends']],np.arange(i%8,len(k),max(6,len(k)//block))]);indices.append(ii)
        if i%2==0:
            g=d['reference_G'];L=np.linalg.inv(np.linalg.cholesky(g));s=abs(np.linalg.eigvalsh(L@F['G']@L.transpose(0,2,1))-1).max(axis=1)
            ix=np.unique(np.r_[np.argsort(-s)[:op['keep_spectrum']],np.arange(i%4,len(s),10)])
            M.append(prev.cut(F,ix));reference.append(g[ix])
    keys=('X','T','N','G','K','II')
    geom=merged(frames,indices,keys)
    material={k:np.concatenate([f[k] for f in M]) for k in keys}
    return geom,material,np.concatenate(reference)

def fit(F,G0,hard,en,ef,old,systems,cal,op,trust,it,out,geom):
    S=systems+cal;nvar=sum(s.size for s in systems);nv=nvar+4;r=op['r']
    rows,ag=en.rows(ef,old[1],old[2],S);az=ag[-2:].sum()
    if abs(az)<1e-5:raise ArithmeticError('Vanishing partial derivative in the area elimination')
    def red(D):return D[...,:-2]-D[...,-2:].sum(axis=-1,keepdims=True)*ag[:-2]/az
    units=np.concatenate([np.full(s.size,op['horizontal_bound'] if j<2 else op['vertical_bound'])*trust for j,s in enumerate(systems)])
    L=np.linalg.inv(np.linalg.cholesky(G0));G=L@F['G']@L.transpose(0,2,1);err=abs(np.linalg.eigvalsh(G)-1).max(axis=1)
    ids=np.unique(np.r_[np.argsort(-err)[:400],np.arange(0,len(err),op['stride'])])
    H,L,D=prev.derivatives(prev.cut(F,ids),G0[ids],S)
    ED=[sparse.hstack((sparse.csr_matrix(red(d)*units),sparse.csr_matrix((len(ids),4)))) for d in D]
    ineq=[];rss=[]
    def add(d,i,base):
        l=np.zeros(nv);l[:nvar]=red(d)*units
        if i is not None:l[nvar+i]=-1
        ineq.append(l);rss.append(-base)
    for k,j,val,d in rows:
        add(d,2,val-1)
        if j==-1:add(d,None,op['energy_fraction']*(val-1))
    kid,kv,kd=prev.bends(geom,S,op['bend_points'])
    top=float(abs(geom['K']).max())
    for v,d in zip(kv,kd):
        if v>=top-op['near_peak']:add(d,None,(v-top)*.6+op['bend_descent'])
    for v,d in zip(kv,kd):add(r*d,1,r*v-1)
    ps,g,n=prev.pairs(geom,hard,r,op['ball_work'],817);B=ball_rows(g,n,ps,S,r)
    for v,d in zip(ps,B):add(100*d,3,100*v[0])
    obj=np.r_[np.zeros(nvar),op['spectrum_weight'],op['bend_weight'],op['energy_weight'],op['ball_weight']]
    lo=np.r_[-np.ones(nvar),np.zeros(4)];hi=np.r_[np.ones(nvar),err.max()+op['strain_room'],2,.4,.6]
    A,b,meta=assemble(H,ED,obj,lo,hi,nvar,sparse.csr_matrix(ineq),np.asarray(rss))
    se=clarabel.DefaultSettings();se.verbose=False;se.max_threads=1;se.max_iter=200;se.tol_gap_abs=4e-11;se.tol_gap_rel=4e-11;se.tol_feas=4e-11
    ans=clarabel.DefaultSolver(sparse.csc_matrix((nv,nv)),obj,A,b,[clarabel.NonnegativeConeT(meta['linear_rows'])]+[clarabel.SecondOrderConeT(3)]*(2*len(ids)),se).solve()
    z=np.asarray(ans.x);ch=audit(A,b,obj,z,ans.z,ans.s,meta)
    gate=max(ch['maximum_stationarity'],abs(ch['signed_primal_dual_gap']),ch['maximum_primal_equation'],-ch['minimum_actual_soc_margin'],-ch['minimum_actual_linear_margin'],-ch['minimum_dual_soc_margin'],-ch['minimum_dual_linear_margin'])
    sparse.save_npz(out/f'conditional-integrated-cones-{it}.npz',A)
    sol=z[:nvar]*units
    np.savez_compressed(out/f'conditional-integrated-conic-direction-{it}.npz',coeff=sol,primal=z,dual=ans.z,slack=ans.s,b=b,units=units,objective=obj,ids=ids,bend_ids=kid,area_derivative=az,area_column=ag,reduced_boundary_rows=np.array([red(v[-1]) for v in rows]),**dual_covectors(ans.z,meta,L,F['G'][ids]))
    return sol,dict(**ch,gate=gate,iterations=ans.iterations,time=ans.solve_time,model=z[-4:].tolist(),status=str(ans.status)),np.array([red(rows[j][-1])@sol for j in (2,5,8,11)]),-ag[:-2]@sol/az


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder,out=map(Path,sys.argv[2:4]);op=cfg['guarded_spindle'];t0=time.perf_counter()
    M=restore.Movie(cfg,folder);cap=restore.profile(M.parent,1.);cal=[area.Axis(i,cap,op) for i in (0,1)];rows=[]
    def emit(kind,**kw):
        rec=dict(kind=kind,seconds=time.perf_counter()-t0,**kw);rows.append(rec);(out/'summary.json').write_text(json.dumps(dict(rows=rows),allow_nan=False,default=prev.base.mat.scalar));print('REGISTERED_EIGHT_BEND',kind,json.dumps(rec,default=prev.base.mat.scalar)[:4900],flush=True)
    def read(p):return prev.base.base.read(folder/p)
    def energy(lev):
        v=Boundary(folder,lev);v.F=read(f'cap-midpoint-terminal-energy-{lev}.npz');return v
    data=[read(f'cap-midpoint-{label}-terminal-material-{i}.npz') for i in range(4) for label in ('root','original')]
    frames=[prev.base.base.from_w(d['W']) for d in data];B=prev.base.hard_frame(*M.hard(1.));E=energy('coarse');S=E.F;R=E.measure(S,prior=S);allsteps=[]
    idx=np.linspace(0,len(data[1]['x'])-1,18,dtype=int);original_error=float(abs(prev.base.base.jets(M.eval(1.,data[1]['x'][idx],data[1]['u'][idx],True))-data[1]['W'][:,idx]).max())
    if original_error>5e-7:raise ArithmeticError(('The new physical parent did not recover the retained actual registration',original_error))
    emit('start',source_error=original_error,energy=R[0],layouts=[prev.base.metrics(d,F) for d,F in zip(data,frames)])
    norm=lambda a:[(s,np.array([a])) for s in cal]
    def set_steps(fields,c):
        for field,coeff in zip(fields[:2],c[:2]):
            _,B=field.bound(coeff);field.steps=max(1,int(np.floor(B/(2*op['midpoint_margin'])))+1)
        return list(zip(fields,c))
    for ix in range(op['steps']):
        geom,F,G0=choose(frames,data,op);theta=op['angle']+ix*op['turn'];ss=make(op,cap,theta,ix)
        localfields,origins=local.select(frames,cap,op);ss+=localfields
        sol,report,pred,area_col=fit(F,G0,B,E,S,R,ss,cal,op,op['trust'],ix,out,geom)
        coeff=np.split(sol,np.cumsum([s.size for s in ss])[:-1]);oldK=np.array([abs(f['K']).max() for f in frames]);oldg=np.array([prev.base.metrics(d,f)['gram'] for d,f in zip(data,frames)])
        olden=np.r_[R[0]['ratios'],R[0]['lower_only']];bg=compact_contacts(geom,B,op,op['ball_work']);bestK=oldK.max()
        emit('direction',iteration=ix,fit=report,local_sources=origins,old_curvature=oldK,geometry_sites=len(geom['X']),metric_sites=len(F['X']))
        np.savez_compressed(out/f'mixed-world-centers-{ix}.npz',center=[f.center for f in localfields],e=[f.e for f in localfields],v=[f.v for f in localfields],radius=[f.rad for f in localfields],origins=origins,index=np.array(ix),theta=theta)
        if report['gate']>2e-8:break
        if ix==0 and len(localfields):
            # Independent finite derivatives at each active physical principal-curvature source.
            es=1e-5;slope=[];expect=[]
            for field,(row,j,_) in zip(localfields,origins):
                q=prev.cut(frames[row],np.array([j]));ids,base,grad=prev.bends(q,[field],1)
                hi=field.eval(q,np.array([es]));lo=field.eval(q,np.array([-es]))
                slope.extend(((abs(hi['K'])-abs(lo['K']))/(2*es)).ravel());expect.extend(grad[:,0])
            error=float(abs(np.asarray(slope)-np.asarray(expect)).max())
            emit('new_derivative',principal_error=error)
            if error>3e-5:raise ArithmeticError('Localized curvature response is inconsistent')
        accepted=False
        for amp in op['amplitudes']:
            act=set_steps(ss,[v*amp for v in coeff]);V=compose(S,act);t,_=area.correct(V,cap,op,E.raw);acts=act+norm(t);g=compose(geom,acts);h=compose(B,acts)
            pk=float(abs(g['K']).max());balls=compact_contacts(g,h,op,op['ball_work'])
            common=dict(iteration=ix,amplitude=amp,partial_peak=pk,balls=balls,area_root=t,steps=[s.steps for s in ss[:2]])
            if pk>bestK-op['real_min_drop'] or np.any(balls>np.maximum(bg,0.)+op['ball_room']):
                emit('guard_subset',**common);continue
            ys=[compose(Y,acts) for Y in frames];cur=np.array([abs(Y['K']).max() for Y in ys]);sts=np.array([prev.base.metrics(d,Y)['gram'] for d,Y in zip(data,ys)])
            common.update(curvatures=cur,material_spectra=sts)
            if cur.max()>bestK-op['real_min_drop'] or np.any(cur>oldK+op['individual_k_room']) or np.any(sts[::2]>oldg[::2]+op['strain_room']):
                emit('guard_full',**common);continue
            V=compose(V,norm(t));new=E.measure(V);en=np.r_[new[0]['ratios'],new[0]['lower_only']];good=bool(np.all(en<olden-2e-9))
            emit('trial',**common,energy=new[0],accepted=good)
            if good:
                import copy
                rec=dict(coeff=amp*sol,theta=theta,iteration=ix,steps=[s.steps for s in ss[:2]],area_correction=t,op_json=json.dumps(op),centers=[p.center for p in localfields],normals=[p.e for p in localfields],tangents=[p.v for p in localfields],radii=[p.rad for p in localfields])
                np.savez_compressed(out/f'accepted-eight-atlas-upper-bends-{ix}.npz',**rec)
                allsteps.extend([(copy.copy(s),c.copy()) for s,c in acts]);frames=ys;B=h;S=V;R=new;accepted=True;break
        if not accepted:break
    for k,(F,d) in enumerate(zip(frames,data)):
        label=('root','original')[k%2];i=k//2
        np.savez_compressed(out/f'eight-atlas-bent-{label}-material-{i}.npz',W=prev.base.base.jets(F),x=d['x'],u=d['u'],reference_G=d['reference_G'])
        emit('layout',index=i,atlas=label,measures=prev.base.metrics(d,F),ordered=compact_contacts(F,B,op,4700,7080+i))
    for lev in ('coarse','fine'):
        en=energy(lev);Y=compose(en.F,allsteps);r,fields,_=en.measure(Y,prior=None if allsteps else en.F)
        np.savez_compressed(out/f'eight-atlas-terminal-energy-{lev}.npz',**fields,**{k:Y[k] for k in ('X','T','II','N','G')});emit('energy',level=lev,**r)
    names=[]
    for p in sorted(out.glob('*.npz')):
        with p.open('rb') as f:names.append(dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest()))
    emit('complete',members=names)
if __name__=='__main__':main()
