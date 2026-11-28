"""Public two-boundary R765 continuation. Complete original R760, U-twist, and paired physical columns."""
import argparse
import builtins
from collections import OrderedDict
import json
import os
from pathlib import Path
import sys
from types import FunctionType,ModuleType,SimpleNamespace

HERE=Path(__file__).resolve().parent
FILES=('r763_material_twist.py','r763_true_curl_energy.py','r765_paired_material.py','r765_radial_transfer.py',
    'r765_seed_displacements.py','r765_augmented_instruments.py','r765_actual_householders.py',
    'r765_implicit_u_hessian.py','r765_circular_radial_hessian.py','r765_true_paired_hessian.py',
    'r765_same_representative_u.py','r765_original_objects.py','r765_physical_qualification.py','r765_paired_continuation.py')


def facade(module,name):
    out=ModuleType(name);vars(out).update({k:v for k,v in vars(module).items() if not k.startswith('__')})
    return out


def main():
    if (os.environ.get('GITHUB_ACTIONS')!='true' or not os.environ.get('GITHUB_RUN_ID','').isdigit()
            or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public'):
        raise SystemExit('R765 requires the public research Actions runner')
    p=argparse.ArgumentParser(add_help=False);p.add_argument('--r760-receipt',required=True)
    p.add_argument('--r760-zip',required=True);a,rest=p.parse_known_args()
    c=argparse.ArgumentParser(add_help=False);c.add_argument('--state',default='r765-paid-state')
    c.add_argument('--parent-zip',required=True);opts,_=c.parse_known_args(rest)
    if not any(x=='--state' or x.startswith('--state=') for x in rest):rest.extend(('--state',opts.state))
    sys.argv=[sys.argv[0],*rest]

    import numpy as np
    from scipy.sparse import csr_matrix,vstack
    import r743_early_material_disk as original_early
    import r760_two_boundary_solver as engine760
    import r760_gauss_occurrence_continuation as recovered
    import r760_relative_material_rows as old_rows
    import r760_conserved_quadratures as conserved
    import r760_nested_operator as old_operator
    import r765_original_objects as donor
    import r765_augmented_instruments as ops
    import r765_actual_householders as qr
    import r765_physical_qualification as shell
    import r765_seed_displacements as seed
    import r763_true_curl_energy as energy
    model,twist,pair=ops.model,ops.twist,ops.pair
    flag={'collect':False};physics=None
    maps=recovered.Maps(Path(opts.state));old_rows.matched_rows=lambda u,v:maps.read(u,v,True)
    fn=conserved.pair
    namespace={**fn.__globals__,'rows':SimpleNamespace(matched_rows=lambda u,v:maps.read(u,v,False))}
    conserved.pair=FunctionType(fn.__code__,namespace,fn.__name__,fn.__defaults__,fn.__closure__)
    early=facade(original_early,'_r765_early');early.weak=SimpleNamespace(**vars(original_early.weak))
    previous_qr=facade(old_operator,'_r765_original_operator')
    def capture_full(raw,*args):
        if flag['collect']:return raw
        return old_operator.original_first(raw,*args)
    previous_qr.original_first=capture_full

    def configure(label,file):
        nonlocal physics
        engine=original_early.weak.bound_module(label,file)
        if file=='r732_disk_qualification.py':physics=engine
        if file!='r732_disk_solver.py':return engine
        engine.Paid=donor.bound_paid(engine,engine.Paid,a.r760_receipt,a.r760_zip)
        start=engine.main
        def run():
            frozen=engine.Continuation;paid760=engine.Paid;baseline_metrics=engine.metrics
            class Paid(paid760):
                def __init__(self,*values):
                    super().__init__(*values)
                    for k,v in self.r760.angle_batches.items():self.paid_angles.setdefault(k,v)
            engine.Paid=Paid;engine.uplift=ops.padded
            def metrics(raw,frame):
                n=len(frame.r)+frame.shape[-1]
                if len(raw)==n:return baseline_metrics(raw,frame)
                if not hasattr(frame,'r765_probe'):raise ValueError('missing corresponding true U probe')
                primary=baseline_metrics(raw[:n],frame)
                p=frame.r765_probe;diff=np.asarray(raw[n:]).reshape(-1,3)
                if len(diff)!=len(p.r) or not np.isfinite(diff).all() or p.source_min<=0.:
                    raise ValueError('incomplete R765 true U native residual')
                mag=np.linalg.norm(diff,axis=1);ix=int(np.argmax(mag));hi=float(mag[ix]);rel=hi/p.source_min
                return {**primary,'max':max(primary['max'],rel),'relative_peak':max(primary['relative_peak'],rel),
                    'rms':float(np.sqrt(np.mean(np.einsum('ij,ij->i',raw,raw)))),
                    'R760_grid_joint_rms':primary['rms'],'all_rows':engine.array_id(np.asarray(raw)),
                    'supplementary_U':dict(absolute_peak=hi,relative_peak=rel,source_min=p.source_min,
                       rms=float(np.sqrt(np.mean(mag**2))),r=float(p.r[ix]),s=float(p.s[ix]),
                       vector=diff[ix].tolist(),by_axis=np.max(abs(diff),axis=0).tolist(),rows=len(mag))}
            engine.metrics=metrics
            class Continuation(frozen):
                def __init__(self,paid,level,iterations):
                    super().__init__(paid,level,iterations)
                    self.old_fields=OrderedDict();self.extras={};self.probe_id=None
                    if self.s.get('r765_nested_controls')!=True:
                        if self.s['phase_index'] or self.s['iteration'] or self.s['accepted']:
                            raise ValueError('unexpected geometry trajectory at first R765 allocation')
                        d=self.s['degree'];q=np.asarray(self.s['q'],float)
                        if len(q)!=3*len(model.shoulders.tags(d)):raise ValueError('different R760 original control prefix')
                        self.s['q']=np.r_[q,np.zeros(len(twist.basis_tags(d))+len(pair.tags(d)))].tolist()
                        self.s['r765_nested_controls']=True;self.put()

                def setup(self,phase,degree):
                    fs=super().setup(phase,degree)
                    if self.probe_id==(phase,degree):return fs
                    self.old_fields.clear();self.extras={}
                    for purpose in ('train','validation'):
                        f=fs[purpose];k=[phase,degree,purpose,self.level]
                        _,s=ops.probe_labels(self.build,purpose);self.p.ensure(phase,s)
                        pf=self.p.get('r765_supplementary_R760_frame',k,
                                lambda:ops.probes(self.build,phase,degree,purpose,f))
                        f.r765_probe=pf
                        self.extras[purpose]=(self.p.get('r765_original_grid_companions',k,
                                lambda:ops.geometry(self.build,phase,f)),self.p.get('r765_supplementary_companions',k,
                                lambda:ops.geometry(self.build,phase,pf)))
                    self.probe_id=(phase,degree)
                    return fs

                def old_measure(self,phase,degree,purpose,old,frame):
                    k=(phase,degree,purpose,engine.array_id(old)['sha256'])
                    if k in self.old_fields:return self.old_fields[k]
                    base=super().measured_field(phase,degree,purpose,old,frame)
                    pkey=[phase,degree,purpose,self.level,engine.array_id(old)]
                    pf=frame.r765_probe
                    extra=self.p.get('r765_original_supplementary_curl',pkey,lambda:pf.curl(old).reshape(-1,3))
                    if len(self.old_fields)>=12:self.old_fields.popitem(last=False)
                    self.old_fields[k]=(base,extra)
                    return base,extra

                def measured(self,phase,degree,purpose,q,frame):
                    key=[phase,degree,purpose,self.level,engine.array_id(q)]
                    kind='r765_complete_true_field'
                    if self.p.filename(kind,key).is_file():return self.p.get(kind,key,None)
                    old,_,_=ops.split(q,degree)
                    prev,more=self.old_measure(phase,degree,purpose,old,frame)
                    g,h=self.extras[purpose]
                    return self.p.get(kind,key,lambda:np.concatenate((ops.residual_rows(
                        frame,g,q,prev,frame.shape[-1]),ops.residual(frame.r765_probe,h,q,more))))

                def candidates(self,phase,degree,q):
                    key=[phase,degree]
                    if self.s.get('r765_selected_at')==key:return
                    if self.s['iteration'] or self.s['line']:raise ValueError('cannot replace an active R765 line search')
                    options={}
                    def add(label,v):
                        token=engine.array_id(v)['sha256']
                        if token not in options:options[token]=([label],v.copy())
                        else:options[token][0].append(label)
                    add('continued',q);zero=np.zeros_like(q);add('original_zero',zero)
                    source=self.p.r760.warm(phase)
                    if source is not None and source[0]<=degree:
                        d,w=source;w=model.shoulders.padded(w,d,degree) if d!=degree else w
                        startq=zero.copy();startq[:len(w)]=w;add('original_R760_paid',startq)
                    if phase:
                        data=energy.guarded_factor(self.build,phase,self.p)
                        section=seed.inspect(self.build,phase,degree,self.p,physics,engine.array_id)
                        self.p.get('r765_independent_signed_seed_geometry',key,lambda:section)
                        prior,aux,paired=ops.split(zero,degree)
                        z=twist.initial_twist(phase,degree,data['factor'])
                        add('R763_finite_three_curl_descent',np.r_[prior,z,paired])
                        for signs in ((1,1),(-1,-1),tuple(section['preferred'])):
                            y=pair.initial(phase,degree,signs)
                            add('paired_true_U_'+str(signs),np.r_[prior,aux,y])
                            add('paired_and_circumferential_'+str(signs),np.r_[prior,z,y])
                    report=[];best=None
                    for names,v in options.values():
                        seen=[]
                        for purpose in ('train','validation'):
                            f=self.frames[purpose];sk=key+[purpose,self.level,engine.array_id(v)]
                            if self.p.filename('r765_complete_candidate_score',sk).is_file():
                                m=self.p.get('r765_complete_candidate_score',sk,None)
                            else:
                                r=self.measured(phase,degree,purpose,v,f)
                                m=self.p.get('r765_complete_candidate_score',sk,lambda:metrics(r,f))
                            seen.append(m)
                        order=(max(w['rms'] for w in seen),max(w['relative_peak'] for w in seen))
                        report.append(dict(labels=names,q=engine.array_id(v),controls=v.tolist(),rank=order,
                                           train=seen[0],validation=seen[1]))
                        if best is None or order<best[0]:best=(order,v)
                    q[:]=best[1];self.s['q']=q.tolist();self.s['r765_selected_at']=key
                    self.p.append('r765-warm-candidates.jsonl',dict(phase=phase,degree=degree,
                                  parent=self.p.r760.ident,selected=engine.array_id(q),candidates=report))
                    self.put()

                def field(self,phase,degree,purpose,q,frame):
                    if purpose=='train':self.candidates(phase,degree,q)
                    return self.measured(phase,degree,purpose,q,frame)

                def original_matrix(self,phase,degree,old,fr,val):
                    key=[phase,degree,self.level,engine.array_id(old)]
                    if self.p.filename('full_sparse_jacobian',key).is_file():return self.p.get('full_sparse_jacobian',key,None)
                    flag['collect']=True
                    try:data=super().operator(phase,degree,old,fr,val)
                    finally:flag['collect']=False
                    if 'data' not in data:raise ValueError('missing full old physical Jacobian before its independent augmentation')
                    return data

                def expanded(self,phase,degree,q,frame,oldraw,which,extra):
                    old,z,y=ops.split(q,degree);parent=qr.unpack(oldraw);groups=[]
                    prefix=[phase,degree,self.level,engine.array_id(q),which]
                    for ii,f,g,aux,paired,first in ops.contexts(frame,extra):
                        sk=prefix+[engine.array_id(ii)]
                        def make():
                            original_columns=parent[ops.vector_rows(ii)]
                            return qr.obj(ops.jacobian_block(f,g,old,z,y,aux,paired,first,original_columns))
                        u=self.p.get('r765_complete_physical_row_block',sk,make)
                        groups.append((ii,qr.unpack(u)))
                    return ops.embed(parent,groups,len(frame.r),len(z)+len(y))

                def operator(self,phase,degree,q,frame,residual):
                    key=[phase,degree,self.level,engine.array_id(q)]
                    stage=lambda kind,sub,fn:self.p.get(kind,key+sub,fn)
                    if self.p.filename('tsqr_svd',key+['complete']).is_file():return stage('tsqr_svd',['complete'],None)
                    old,z,y=ops.split(q,degree);pk=[phase,degree,self.level,engine.array_id(old)]
                    orig,extra=self.old_measure(phase,degree,'train',old,frame)
                    oldraw=self.original_matrix(phase,degree,old,frame,orig)
                    newkind='r765_complete_augmented_operator'
                    if self.p.filename(newkind,key).is_file():raw=self.p.get(newkind,key,None)
                    else:
                        g,h=self.extras['train'];pf=frame.r765_probe
                        if self.p.filename('r765_original_probe_CSR',pk).is_file():
                            pr=self.p.get('r765_original_probe_CSR',pk,None)
                        else:
                            ch=self.p.get('r765_original_probe_channels',pk,lambda:model.space.channels(pf,old))
                            pr=self.p.get('r765_original_probe_CSR',pk,lambda:model.space.sparse_jac(pf,old,ch))
                        a=self.expanded(phase,degree,q,frame,oldraw,'R760',g)
                        b=self.expanded(phase,degree,q,pf,pr,'supplement',h)
                        def complete():
                            full=vstack((a,b),format='csr')
                            ns=frame.shape[-1];n=len(frame.r);m=len(old)
                            rows=qr.unpack(oldraw);Jp=qr.unpack(pr)
                            selected=np.unique(np.r_[oldraw['sampled_columns'],
                                   np.arange(m,m+len(z)+len(y),max(1,(len(z)+len(y))//12)),len(q)-1])
                            defects=[]
                            for j in selected:
                                zz=q.astype(complex);zz[j]+=1.e-24j
                                if j<m:
                                    col=rows.getcol(j).toarray().reshape(n+ns,3)
                                    probe_col=Jp.getcol(j).toarray().reshape(-1,3)
                                else:col=np.zeros((n+ns,3));probe_col=np.zeros_like(extra)
                                # The original independently checked endpoint columns are retained.
                                # The genuinely nonlinear U fields and all coupled companion rows
                                # are independently evaluated at the perturbed physical controls.
                                pp=ops.residual_rows(frame,g,zz,orig+1.e-24j*col,ns)
                                sp=ops.residual(pf,h,zz,extra+1.e-24j*probe_col)
                                actual=np.r_[pp,sp].imag.ravel()*1.e24
                                defects.append(float(np.max(abs(actual-full.getcol(j).toarray().ravel()))/
                                                     max(1.,np.max(abs(actual)))))
                            if not np.isfinite(defects).all() or max(defects)>2.e-10:
                                raise ArithmeticError('R765 complete native and relative augmented operator failed')
                            return {**qr.obj(full),'sampled_columns':selected,'scaled_check_defects':np.asarray(defects),
                                 'R760_operator_key':pk,'R760_original_relative_rows':3*ns,
                                 'new_relative_columns_are_exactly_zero':True,'physical_native_rows':3*n,
                                 'additional_true_U_rows':3*len(pf.r)}
                        raw=self.p.get(newkind,key,complete)
                    perm=np.arange(3*len(orig))
                    if self.p.r760.has('r760_reordered_all_rows',pk+['original_material_first']):
                        ro,so=self.p.oldnode['train',self.level]
                        rr,ss=self.p.node['train',self.level]
                        i=(np.searchsorted(rr,ro)[:,None]*len(ss)+np.searchsorted(ss,so)).ravel()
                        positions=len(frame.r)+np.searchsorted(ss,so);p0=np.r_[i,positions]
                        perm=ops.vector_rows(np.r_[p0,np.setdiff1d(np.arange(len(orig)),p0,assume_unique=True)])
                    return qr.factor(raw,residual,key,oldraw,orig,perm,self.p,engine.array_id,stage)

                def qualify(self,phase,degree,q):
                    ck=[phase,degree,engine.array_id(q)];now=self.s['current']
                    if now['phase']!=phase or now['q']!=ck[-1]:raise ValueError('unpaired R765 material candidate')
                    if not phase and not np.any(q):
                        oq=np.zeros(3*len(model.old.tags(degree)));pk=[phase,degree,engine.array_id(oq)]
                        if self.p.parent.has('qualification',pk):
                            def adopted():
                                ret=self.p.acquire('qualification',pk)
                                return {**ret,'same_actual_source_position_and_five_jets':True,
                                        'physical_archive_in_original_R750':self.p.parent.ident,
                                        'R765_q':ck[-1],'original_R750_q':pk[-1]}
                            rep=self.p.get('r765_same_real_source_qualification',ck,adopted)
                            self.p.get('sampled_shell_hull',ck,lambda:self.p.acquire('sampled_shell_hull',pk))
                            return rep
                    if not now['finite_fit']:
                        return self.p.get('r765_unpaid_physical_qualification',ck,lambda:dict(
                             status='deferred after the two complete augmented fields',q=ck[-1],
                             train=now['train'],validation=now['validation'],continuous_shell_and_reach='open'))
                    old,_,_=ops.split(q,degree);r,s=self.build.nodes(self.level,'qualification')
                    ur,us=ops.probe_labels(self.build,'qualification');r=np.unique(np.r_[r,ur]);s=np.unique(np.r_[s,us])
                    fd=2.4e-7/(self.build.ring.length*self.level);order=max(6,4+2*self.level)
                    self.p.ensure(phase,np.unique(np.r_[s,s-fd,s+fd,s[::4]-fd/2,s[::4]+fd/2]))
                    past=shell.master(self.p,phase,degree,old,engine.array_id)
                    full=shell.lift(self.p,physics,self.build,phase,degree,q,r,s,order,fd,False,engine.array_id,past)
                    fine=shell.lift(self.p,physics,self.build,phase,degree,q,r[::3],s[::4],order+4,fd/2.,True,engine.array_id,None)
                    saved_lift=physics.disk_lift;saved_nodes=self.build.nodes;saved_record=self.s['records']
                    def supplied(b,ph,v,d,rr,ss,ord0,eps):
                        if b is not self.build or ph!=phase or d!=degree or not np.array_equal(q,v):
                            raise ValueError('incompatible complete R765 physical field')
                        if ord0==order and eps==fd and np.array_equal(rr,r) and np.array_equal(ss,s):return full
                        if (ord0==order+4 and eps==fd/2. and np.array_equal(rr,r[::3]) and
                              np.array_equal(ss,s[::4])):return fine
                        raise ValueError('different R765 physical quadrature or angular labels')
                    self.build.nodes=lambda lev,pp:(r,s) if lev==self.level and pp=='qualification' else saved_nodes(lev,pp)
                    physics.disk_lift=supplied
                    self.s['records']=[v for v in saved_record if self.p.filename('sampled_shell_hull',
                                                  [v['phase'],v['degree'],v['q']]).is_file()]
                    included=[v['phase'] for v in self.s['records']]
                    try:result=super(frozen,self).qualify(phase,degree,q)
                    finally:
                        physics.disk_lift=saved_lift;self.build.nodes=saved_nodes;self.s['records']=saved_record
                    result.update(source='R765 paired changed physical material and both real R750 open boundaries',
                           fitted_columns=len(q),maximum_real_paired_position_increment=full['physical_pair_increment'],
                           exact_material_pair_hessian_under_radial_integral=True,
                           original_analytic_U_column_count=len(full['analytic_original_U_columns']),
                           original_U_ss_FD_comparison=full['original_U_ss_FD_comparison'],
                           paired_ss_FD_comparison=full['paired_ss_FD_comparison'],
                           whole_shell_continuous_second_jet_bound=False,
                           unpaid_geometry_phases=[v['phase'] for v in saved_record if v['phase'] not in included])
                    return result
            engine.Continuation=Continuation
            earlier=engine.cost_summary
            def costs(directory):
                out=earlier(directory);kinds=out.get('r765_complete_augmented_operator',{})
                out['original_R760_operators']=out.pop('all_column_native_operators',{})
                out['complete_R765_operators']=dict(saved=kinds.get('saved',0),
                     true_columns={d:3*len(model.shoulders.tags(d))+len(twist.basis_tags(d))+len(pair.tags(d)) for d in (3,5)},
                     R760_full_prefix_parent=donor.RECOVERED)
                return out
            engine.cost_summary=costs
            start()
        engine.main=run
        return engine
    early.weak.bound_module=configure
    replacement={'r743_early_material_disk':early,'r760_nested_operator':previous_qr}
    old={k:sys.modules[k] for k in replacement};sys.modules.update(replacement)
    oldprint=engine760.builtins;oldnew=engine760.NEW
    def emit(marker,*v,**kw):
        marker={'R760_ANNULUS_FINAL':'R765_PAIRED_FINAL','R760_PHASE':'R765_PHASE'}.get(marker,marker)
        builtins.print(marker,*v,**kw)
    engine760.builtins=SimpleNamespace(print=emit)
    engine760.NEW=(*engine760.NEW,'r760_gauss_occurrence_continuation.py',*FILES)
    try:engine760.main()
    finally:sys.modules.update(old);engine760.builtins=oldprint;engine760.NEW=oldnew


if __name__=='__main__':main()
