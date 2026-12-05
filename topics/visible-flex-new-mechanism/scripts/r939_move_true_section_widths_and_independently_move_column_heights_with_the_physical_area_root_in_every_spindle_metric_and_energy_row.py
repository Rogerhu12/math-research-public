"""Take finite conditional width and height steps with the physical area root eliminated from every work row."""
import json,sys as runtime,hashlib,time
from pathlib import Path
import numpy as np
from scipy import sparse
import clarabel
import r939_lower_both_actual_boundary_energy_ratios_on_the_complete_registered_spindle_with_wide_transverse_shears_and_full_material_spectral_cones as prev
import r939_restore_the_complete_cylindrical_shear_and_dilation_family_on_one_registered_spindle_and_its_initial_metric as film
import r939_reclose_the_measured_outer_annular_area_with_one_compact_height_dependent_horizontal_dilation_after_a_finite_spatial_step as area
from r939_exact_finite_two_by_two_spectral_epigraph_and_complete_conic_dual_loads import assemble,audit,dual_covectors
from r939_transport_the_whole_polar_spindle_by_unconditionally_invertible_transverse_shears_which_translate_the_true_upper_cap_rigidly import compose

def compact_contacts(F,N,cfg,number=3200,seed=817):
    tests,_,_=prev.pairs(F,N,cfg['r'],number,seed)
    return np.array([max(v[0] for v in tests if v[3]==s) for s in [-1,1]])

def ball_rows(F,n,ps,systems,r):
    src=np.array([v[1] for v in ps]);dst=np.array([v[2] for v in ps]);sg=np.array([v[3] for v in ps])
    ray=np.array([v[4] for v in ps]);i=src%n;j=dst%n
    p=ray.copy();p[:,2]*=np.where(src<n,1,-1)
    t=ray.copy();t[:,2]*=np.where(dst<n,1,-1)
    N=F['N'][i];orth=p-(p*N).sum(axis=1)[:,None]*N
    blocks=[]
    for sys in systems:
        vi,grad,_=sys.linear(F['X'][i],1);vj,_,_=sys.linear(F['X'][j],1)
        blocks.append((t@sys.e)[:,None]*vj-(p@sys.e)[:,None]*vi+(r*sg*(N@sys.e))[:,None]*np.einsum('nd,nmd->nm',orth,grad))
    return np.concatenate(blocks,axis=1)

def fit(F,G0,hard,en,ef,old,systems,cal,op,trust,it,out):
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
    kid,kv,kd=prev.bends(F,S,op['bend_points'])
    for v,d in zip(kv,kd):add(r*d,1,r*v-1)
    ps,g,n=prev.pairs(F,hard,r,op['ball_work'],817);B=ball_rows(g,n,ps,S,r)
    for v,d in zip(ps,B):add(100*d,3,100*v[0])
    obj=np.r_[np.zeros(nvar),op['spectrum_weight'],op['bend_weight'],op['energy_weight'],op['ball_weight']]
    lo=np.r_[-np.ones(nvar),np.zeros(4)];hi=np.r_[np.ones(nvar),err.max()+op['strain_room'],2,.4,.6]
    A,b,meta=assemble(H,ED,obj,lo,hi,nvar,sparse.csr_matrix(ineq),np.asarray(rss))
    se=clarabel.DefaultSettings();se.verbose=False;se.max_threads=1;se.max_iter=200;se.tol_gap_abs=2e-10;se.tol_gap_rel=2e-10;se.tol_feas=2e-10
    ans=clarabel.DefaultSolver(sparse.csc_matrix((nv,nv)),obj,A,b,[clarabel.NonnegativeConeT(meta['linear_rows'])]+[clarabel.SecondOrderConeT(3)]*(2*len(ids)),se).solve()
    z=np.asarray(ans.x);ch=audit(A,b,obj,z,ans.z,ans.s,meta)
    gate=max(ch['maximum_stationarity'],abs(ch['signed_primal_dual_gap']),ch['maximum_primal_equation'],-ch['minimum_actual_soc_margin'],-ch['minimum_actual_linear_margin'],-ch['minimum_dual_soc_margin'],-ch['minimum_dual_linear_margin'])
    sparse.save_npz(out/f'conditional-integrated-cones-{it}.npz',A)
    sol=z[:nvar]*units
    np.savez_compressed(out/f'conditional-integrated-conic-direction-{it}.npz',coeff=sol,primal=z,dual=ans.z,slack=ans.s,b=b,units=units,objective=obj,ids=ids,bend_ids=kid,area_derivative=az,area_column=ag,reduced_boundary_rows=np.array([red(v[-1]) for v in rows]),**dual_covectors(ans.z,meta,L,F['G'][ids]))
    return sol,dict(**ch,gate=gate,iterations=ans.iterations,time=ans.solve_time,model=z[-4:].tolist(),status=str(ans.status)),np.array([red(rows[j][-1])@sol for j in (2,5)]),-ag[:-2]@sol/az

def main():
    cfg=json.loads(Path(runtime.argv[1]).read_bytes());folder,out=map(Path,runtime.argv[2:4]);op=cfg['conditional_spindle'];t0=time.perf_counter();M=film.Movie(cfg,folder);cap,_,_=M.parent.prepare(1.)
    cal=[area.Axis(k,cap,op) for k in (0,1)];rows=[];allsteps=[]
    def emit(kind,**data):
        rec=dict(kind=kind,seconds=time.perf_counter()-t0,**data);rows.append(rec)
        (out/'summary.json').write_text(json.dumps(dict(rows=rows),allow_nan=False,default=prev.base.mat.scalar))
        print('REGISTERED_CONDITIONAL_AREA',kind,json.dumps(rec,default=prev.base.mat.scalar)[:3200],flush=True)
    def file(i,angle,coeff,g):
        np.savez_compressed(out/f'accepted-conditional-spindle-{i}.npz',angle=angle,coeff=coeff,area_correction=g,**{k:op[k] for k in ('knots','modes','frequency','lower','smoothing','time_activation','vertical_frequencies')})
    def data(i):return prev.base.base.read(folder/f'whole-width-terminal-registered-{i}.npz')
    def energy(lev):
        v=prev.Energy(folder,lev);v.F=prev.base.base.read(folder/f'whole-width-terminal-energy-{lev}.npz');return v
    d=data(0);F=prev.base.base.from_w(d['W']);G0=d['reference_G'];B=prev.base.hard_frame(*M.hard(1.));E=energy('coarse')
    test=np.unique(np.r_[np.linspace(0,len(d['x'])-1,25,dtype=int),np.argmax(abs(F['K']).max(axis=1))])
    err=float(np.max(abs(prev.base.base.jets(M.eval(1.,d['x'][test],d['u'][test],True))-d['W'][:,test])))
    if err>4e-7:raise ArithmeticError(('Reconstructed shear movie mismatch',err))
    raw=E.F;g,der=area.correct(raw,cap,op,E.raw);norm=lambda v:[(a,np.array([v])) for a in cal]
    allsteps=norm(g);F=compose(F,allsteps);B=compose(B,allsteps);S=compose(raw,allsteps);R=E.measure(S)
    file(0,0.,np.array([]),g)
    emit('area_start',physical_seam_check=err,scalar=g,derivative=der,after=R[0],shape=prev.base.metrics(d,F))
    for it in range(op['steps']):
        theta=op['angle']+it*op['turn'];sys=film.make_systems(op,cap,theta)
        sol,rec,pred,rootgrad=fit(F,G0,B,E,S,R,sys,cal,op,op['trust'],it,out)
        T=np.cumsum([a.size for a in sys])[:-1];D=np.split(sol,T)
        b0=compact_contacts(F,B,op,op['ball_work']);oldg=prev.base.mat.metric(G0,F['G'])['gram'];oldK=float(abs(F['K']).max());oldr=np.asarray(R[0]['ratios'])
        emit('direction',iteration=it,fit=rec,prior=R[0],curvature=oldK,spectrum=oldg,balls=b0)
        if rec['gate']>2e-8:break
        if it==0:
            idx=np.linspace(0,len(F['X'])-1,115,dtype=int);obs=[];origin=prev.cut(F,idx)
            for eps in (-.0001,.0001):
                actions=list(zip(sys,[eps*v for v in D]))
                V=compose(S,actions);gg,_=area.correct(V,cap,op,E.raw)
                ef=E.measure(compose(V,norm(gg)))[0];yy=compose(origin,actions+norm(gg))
                obs.append((np.r_[ef['ratios'],gg],yy))
            delta=(obs[1][0]-obs[0][0])/.0002;dif=float(np.max(abs(delta-np.r_[pred,rootgrad])))
            # Independent first-jet Gram and principal-curvature ray checks for the coupled, area-corrected motion.
            mb,mL,mD=prev.derivatives(origin,G0[idx],sys+cal);whole=np.r_[sol,rootgrad,rootgrad]
            hg=mL@((obs[1][1]['G']-obs[0][1]['G'])/.0002)@mL.transpose(0,2,1)
            gs=max(float(np.max(abs(j@whole-hg[:,ii,jj]))) for j,(ii,jj) in zip(mD,[(0,0),(0,1),(1,1)]))
            _,vv,bb=prev.bends(origin,sys+cal,len(idx));actual=(abs(obs[1][1]['K'])-abs(obs[0][1]['K']))/.0002
            ks=float(np.max(abs(actual.ravel()-bb@whole)))
            emit('full_gradient',energy_and_area_error=dif,metric_error=gs,absolute_curvature_error=ks)
            if max(dif,gs)>4e-5 or ks>2e-4:raise ArithmeticError('Coupled conditional field derivatives failed')
        accepted=False
        for a in op['amplitudes']:
            actions=list(zip(sys,[a*v for v in D]));V=compose(S,actions);gg,_=area.correct(V,cap,op,E.raw)
            acts=actions+norm(gg);Y=compose(F,acts);H=compose(B,acts)
            k=float(abs(Y['K']).max());sp=prev.base.mat.metric(G0,Y['G'])['gram'];bl=compact_contacts(Y,H,op,op['ball_work'])
            if k>oldK+op['k_room'] or sp>oldg+op['strain_room'] or np.any(bl>np.maximum(0.,b0)+op['ball_room']):
                emit('reject_geometry',iteration=it,amplitude=a,curvature=k,spectrum=sp,ordered=bl,root=gg);continue
            V=compose(V,norm(gg));new=E.measure(V);er=np.asarray(new[0]['ratios']);good=(np.all(er<oldr-1e-8) and (k<=oldK+.0006 or er.max()<oldr.max()-.0002))
            emit('trial',iteration=it,amplitude=a,curvature=k,spectrum=sp,ordered=bl,root=gg,energy=new[0],accepted=good,displacement=float(np.max(np.linalg.norm(Y['X']-F['X'],axis=1))))
            if good:
                F,B,S,R=Y,H,V,new;allsteps.extend(acts);file(it+1,theta,a*sol,gg);accepted=True;break
        if not accepted:break
    for i in range(4):
        d=data(i);Y=compose(prev.base.base.from_w(d['W']),allsteps)
        np.savez_compressed(out/f'area-conditional-terminal-material-{i}.npz',x=d['x'],u=d['u'],W=prev.base.base.jets(Y),reference_G=d['reference_G'])
        emit('layout',index=i,measure=prev.base.metrics(d,Y),ordered=compact_contacts(Y,B,op,4700,7080+i))
    for lev in ('coarse','fine'):
        en=energy(lev);Y=compose(en.F,allsteps);r,fields,_=en.measure(Y)
        np.savez_compressed(out/f'area-conditional-terminal-energy-{lev}.npz',**fields,**{k:Y[k] for k in ('X','T','II','N','G')})
        emit('energy',level=lev,**r)
    members=[]
    for p in sorted(out.glob('*.npz')):
        with p.open('rb') as f:members.append(dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest()))
    emit('complete',members=members)
if __name__=='__main__':main()
