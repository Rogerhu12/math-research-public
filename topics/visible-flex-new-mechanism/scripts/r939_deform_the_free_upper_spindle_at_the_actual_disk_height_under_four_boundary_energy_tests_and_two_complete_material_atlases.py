"""Bend free points at the height of the disk and test both material atlases with both marked and upper-constant Dirichlet forms."""
from pathlib import Path
import hashlib,json,time,sys as runtime
import numpy as np
from scipy.linalg import eigh
import r939_integrate_distributed_angular_spatial_fields_across_the_whole_upper_annulus_while_fixing_the_exact_implicit_spindle_disk_at_every_substep as world
import r939_move_true_section_widths_and_independently_move_column_heights_with_the_physical_area_root_in_every_spindle_metric_and_energy_row as previous
from r939_move_true_section_widths_and_independently_move_column_heights_with_the_physical_area_root_in_every_spindle_metric_and_energy_row import prev,film,area,compose,compact_contacts
from r939_integrate_distributed_angular_spatial_fields_across_the_whole_upper_annulus_while_fixing_the_exact_implicit_spindle_disk_at_every_substep import old

class Boundary(prev.Energy):
    def __init__(self,folder,lev):
        super().__init__(folder,lev);P=self.raw['hard_trace'][self.m.na:];P=P-P.mean(axis=0)
        _,s,V=np.linalg.svd(P,full_matrices=False);self.Z=V[np.sum(s>1e-11):].T
        if self.Z.shape!=(9,5):raise ArithmeticError('Changed upper-constant subspace')
    def measure(self,F,prior=None):
        summary,fields,rates=super().measure(F,prior);z=self.Z
        subset=[]
        for L,U in [(fields['lower'],self.m.U0),(self.m.L0,fields['upper'])]:
            val,vec=eigh(z.T@L@z,z.T@U@z);subset.append((val,z@vec))
        summary['lower_only']=[float(v[-1]) for v,_ in subset]
        return summary,fields,(rates,subset)
    def rows(self,F,R,eigs,systems):
        full,area=super().rows(F,R,eigs[0],systems);rest,_=super().rows(F,R,eigs[1],systems)
        return full+rest,area

def make(op,cap,theta,it):
    return [world.Flow(theta,(-1)**it*.32,cap,op),world.Flow(theta+1.27,(-1)**it*.77,cap,dict(op,lower=op['second_lower']))]

from r939_move_true_section_widths_and_independently_move_column_heights_with_the_physical_area_root_in_every_spindle_metric_and_energy_row import sparse,clarabel,assemble,audit,dual_covectors,ball_rows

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
    return sol,dict(**ch,gate=gate,iterations=ans.iterations,time=ans.solve_time,model=z[-4:].tolist(),status=str(ans.status)),np.array([red(rows[j][-1])@sol for j in (2,5,8,11)]),-ag[:-2]@sol/az

def main():
    cfg=json.loads(Path(runtime.argv[1]).read_bytes());folder,out=map(Path,runtime.argv[2:4]);op=cfg['midpoint_spindle'];t0=time.perf_counter();M=film.Movie(cfg,folder);oldcap,_,_=M.parent.prepare(1.);cap=dict(oldcap);old_actions=M.actions(1.)
    delta=sum((sys.e*c[-1] for sys,c in old_actions if isinstance(sys,old.Shear)),start=np.zeros(3));cap['center']=cap['center']+delta;cap['pole']=cap['pole']+delta
    cal=[area.Axis(k,cap,op) for k in (0,1)];rows=[];allsteps=[]
    def emit(kind,**data):
        rec=dict(kind=kind,seconds=time.perf_counter()-t0,**data);rows.append(rec)
        (out/'summary.json').write_text(json.dumps(dict(rows=rows),allow_nan=False,default=prev.base.mat.scalar))
        print('REGISTERED_CONDITIONAL_AREA',kind,json.dumps(rec,default=prev.base.mat.scalar)[:3200],flush=True)
    def file(i,theta,coeff,g,systems):
        np.savez_compressed(out/f'accepted-upper-midpoint-fields-{i}.npz',theta=theta,coeff=coeff,area_correction=g,
                            steps=[s.steps for s in systems],cap_shift=delta,op_json=json.dumps(op))
    def data(i):return prev.base.base.read(folder/f'selected-8-{i}.npz')
    def original(i):return prev.base.base.read(folder/f'area-conditional-terminal-material-{i}.npz')
    def energy(lev):
        v=Boundary(folder,lev);v.F=prev.base.base.read(folder/f'area-conditional-terminal-energy-{lev}.npz');return v
    def actions(systems,coeff):
        for sys,c in zip(systems,coeff):
            _,B=sys.bound(c);sys.steps=max(1,int(np.floor(B/(2*op['midpoint_margin'])))+1)
        return list(zip(systems,coeff))
    def snap(acts):
        import copy
        return [(copy.copy(field),c.copy()) for field,c in acts]
    d=data(0);F=compose(prev.base.base.from_w(d['W']),old_actions);G0=d['reference_G'];B=prev.base.hard_frame(*M.hard(1.));E=energy('coarse')
    raw=E.F;S=raw;R=E.measure(S,prior=S);norm=lambda v:[(a,np.array([v])) for a in cal]
    archive=original(0);ix=np.unique(np.r_[np.linspace(0,len(archive['x'])-1,19,dtype=int),np.argmax(abs(prev.base.base.from_w(archive['W'])['K']).max(axis=1))])
    seam=float(abs(prev.base.base.jets(M.eval(1.,archive['x'][ix],archive['u'][ix],True))-archive['W'][:,ix]).max())
    if seam>7e-7:raise ArithmeticError(('Unmatched original material and full parent restoration',seam))
    allsteps=[];emit('start',original_material_audit=seam,cap_translation=delta,root_material=prev.base.metrics(d,F),four_boundary_ratios=R[0],actual_area_root_derivative=area.correct(S,cap,op,E.raw)[1])
    for it in range(op['steps']):
        theta=op['angle']+it*op['turn'];systems=make(op,cap,theta,it)
        sol,rec,pred,rootgrad=fit(F,G0,B,E,S,R,systems,cal,op,op['trust'],it,out)
        T=np.cumsum([a.size for a in systems])[:-1];D=np.split(sol,T)
        b0=compact_contacts(F,B,op,op['ball_work']);oldg=prev.base.mat.metric(G0,F['G'])['gram'];oldK=float(abs(F['K']).max());oldr=np.array(R[0]['ratios']+R[0]['lower_only'])
        emit('direction',iteration=it,fit=rec,curvature=oldK,spectrum=oldg,balls=b0,prior=R[0])
        if rec['gate']>2e-8:break
        if it==0:
            idx=np.linspace(0,len(F['X'])-1,89,dtype=int);obs=[];origin=prev.cut(F,idx)
            for eps in (-.0001,.0001):
                act=actions(systems,[eps*v for v in D]);V=compose(S,act);gg,_=area.correct(V,cap,op,E.raw)
                ef=E.measure(compose(V,norm(gg)))[0];yy=compose(origin,act+norm(gg));obs.append((np.r_[ef['ratios'],ef['lower_only'],gg],yy))
            delta4=(obs[1][0]-obs[0][0])/.0002
            mb,mL,mD=prev.derivatives(origin,G0[idx],systems+cal);whole=np.r_[sol,rootgrad,rootgrad]
            hg=mL@((obs[1][1]['G']-obs[0][1]['G'])/.0002)@mL.transpose(0,2,1)
            gs=max(float(np.max(abs(j@whole-hg[:,i,k]))) for j,(i,k) in zip(mD,[(0,0),(0,1),(1,1)]))
            _,vv,bb=prev.bends(origin,systems+cal,len(idx));ac=(abs(obs[1][1]['K'])-abs(obs[0][1]['K']))/.0002;ks=float(np.max(abs(ac.ravel()-bb@whole)))
            err=float(abs(delta4-np.r_[pred,rootgrad]).max());emit('gradient',four_boundary_and_area_error=err,spectral_error=gs,bend_error=ks)
            if max(err,gs)>4e-5 or ks>2e-4:raise ArithmeticError('New genuine directions differ from the analytic rows')
        accepted=False
        for a in op['amplitudes']:
            act=actions(systems,[a*v for v in D]);V=compose(S,act);gg,_=area.correct(V,cap,op,E.raw);acts=act+norm(gg)
            Y=compose(F,acts);H=compose(B,acts);k=float(abs(Y['K']).max());sp=prev.base.mat.metric(G0,Y['G'])['gram'];bl=compact_contacts(Y,H,op,op['ball_work'])
            report=dict(iteration=it,amplitude=a,curvature=k,spectrum=sp,ordered=bl,root=gg,steps=[s.steps for s in systems],global_midpoint_bounds=[s.bound(v)[1]/(2*s.steps) for s,v in act])
            if k>oldK+op['k_room'] or sp>oldg+op['strain_room'] or np.any(bl>np.maximum(0.,b0)+op['ball_room']):
                emit('reject_geometry',**report);continue
            V=compose(V,norm(gg));new=E.measure(V);er=np.asarray(new[0]['ratios']+new[0]['lower_only'])
            good=bool(np.all(er<oldr-1e-9) and (k<=oldK+.0006 or er.max()<oldr.max()-.0002))
            emit('trial',**report,energy=new[0],accepted=good,displacement=float(np.linalg.norm(Y['X']-F['X'],axis=1).max()))
            if good:
                F,B,S,R=Y,H,V,new;allsteps.extend(snap(acts));file(it,theta,a*sol,gg,systems);accepted=True;break
        if not accepted:break
    for i in range(4):
        for label,archive,base_actions in [('root',data(i),old_actions),('original',original(i),[])]:
            start=compose(prev.base.base.from_w(archive['W']),base_actions);Y=compose(start,allsteps)
            np.savez_compressed(out/f'cap-midpoint-{label}-terminal-material-{i}.npz',x=archive['x'],u=archive['u'],W=prev.base.base.jets(Y),reference_G=archive['reference_G'])
            emit('layout',index=i,material=label,before=prev.base.metrics(archive,start),after=prev.base.metrics(archive,Y),ordered=compact_contacts(Y,B,op,4700,7080+i))
    for lev in ('coarse','fine'):
        en=energy(lev);Y=compose(en.F,allsteps);r,fields,_=en.measure(Y,prior=None if allsteps else en.F)
        np.savez_compressed(out/f'cap-midpoint-terminal-energy-{lev}.npz',**fields,**{k:Y[k] for k in ('X','T','II','N','G')})
        emit('energy',level=lev,**r)
    members=[]
    for p in sorted(out.glob('*.npz')):
        with p.open('rb') as f:members.append(dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest()))
    emit('complete',members=members)
if __name__=='__main__':main()
