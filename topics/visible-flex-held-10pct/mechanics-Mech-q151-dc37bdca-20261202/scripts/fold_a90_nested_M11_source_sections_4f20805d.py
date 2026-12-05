"""Recover the two measured M9 roots and their interior field for physical M11 source sections."""
from pathlib import Path
from types import SimpleNamespace
import hashlib
import inspect
import json

import numpy as np

import fold_90_actual_M9_plus24_to_M11_natural_border_4f20805d as space
import fold_a90_connected_pair_actual_center_4f20805d as center
import fold_K65_angular_deformed_border_4f20805d as cross
from fold_theta256_saved_arrays_4f20805d import unpack

roots,branch,fold,cp,radial,require=center.roots,center.branch,center.fold,center.cp,center.radial,center.require


def parent_states(a,p,pair,tmp,oldsetup,newsetup):
    old,*_,rules=oldsetup
    model,off,A,L,D,grid,_=newsetup
    fields={}
    probes=old._reference@cp.reference_probes(old.size)
    for role in ('saddle','minimum'):
        original=pair['roots'][role]
        src=original['source']
        run,attempt,case,_,_=src.split('/')
        folder=a.base/'results/runs'/run/('extension-'+attempt+'-'+case)
        body=(folder/'run.json').read_bytes()
        oid=hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()
        mf=json.loads(body)
        require([len(body),oid]==p['run_manifests'][role] and mf['solver_step']=='success' and
                str(mf['run_id'])==run and str(mf['attempt'])==attempt and mf['case']==case and
                mf['source_sha']==pair['source_commit'] and mf['script_sha256']==radial.sha(Path(roots.__file__)),
                'Different measured M9 root producer')
        report=folder/'output/connected_root.json'
        require(radial.sha(report)==original['source_json_sha256']==mf['outputs']['connected_root.json']['sha256'],
                'Changed measured M9 local branch')
        hist=json.loads(report.read_bytes())
        require(hist['qualified_root']['actual_G5_checkpoint']==original['source_levels']['G5']['state_sha256']
                and hist['starting_x']==original['common_starting_field'],
                'Different final or common M9 root input')
        seeds=[(role,hist['qualified_root']['measurement']['by_rule'])]
        if role=='saddle':
            middle=next(r for r in hist['measured_neighbor_steps'] if r.get('continuation_accepted') and
                r['measurement']['by_rule']['G5']['state_sha256']==p['middle_G5_checkpoint'])
            seeds.append(('middle',middle['measurement']['by_rule']))
        names=set()
        register=[]
        for label,levels in seeds:
            for order in (3,5):
                ob=levels['G'+str(order)]
                index=str(Path(ob['state']).parents[1]/'states/blocks/full_section/index.json')
                header=json.loads((folder/'output'/index).read_bytes())
                require(radial.sha(folder/'output'/index)==mf['outputs'][index]['sha256'] and
                        header['completed']==header['total']==ob['source_blocks']==(328 if order==3 else 556) and
                        ob['state_sha256']==mf['outputs'][ob['state']]['sha256'],'Different original source block or field')
                if label!='middle':
                    axis=original['source_levels']['G'+str(order)]
                    require(axis['state']==ob['state'] and axis['full_tangent']['index_sha256']==mf['outputs'][index]['sha256'],
                            'Different measured endpoint')
                names.update([ob['state'],index])
                names.update(str(Path(index).parent/z['file']) for rows in header['members'].values() for z in rows)
                register.append((label,order,ob,index))
        source,proof=center.physical.signed.fetch(a,src,sorted(names),tmp)
        require(proof['receipt_sha256']==radial.sha(folder/'run.json') and
                all(mf['outputs'][n]['sha256']==proof['members'][n] for n in names),'Different archived source data')
        # Only extracted members are used from this point. The original ZIP remains in Actions.
        (source/(src.split('/')[3]+'.zip')).unlink(missing_ok=True)
        for label,order,ob,index in register:
            x,m,e=cp.load_state(source/ob['state'],ob['state_sha256'],fold.SCHEMA,a.plan_sha)
            fold.trusted_parent(m)
            require(m['axes']==rules[order].meta and m['source_sha256']==a.source_kernels and m['M']==9 and
                    m['x_sha256']==radial.digest(x)==ob['x_sha256'] and m['h_mm']==a.target_h_mm and
                    m['source_block_coverage']['full_section']['index_sha256']==mf['outputs'][index]['sha256'] and
                    m['profile_contract']==hist['contract'],'Different physical field, wall, phase dictionary or integration rule')
            fold.wall(old,a.target_h_mm)
            witness=branch.inputs.physical_witness(old,x,dict(m=m,e=e),probes)
            y,embedding=space.angular.embed(old,model,x,90.)
            require(max(abs(off+A@y-[ob['C_mm'],0.]))<1e-8 and max(abs(model.gauge@y))<1e-8,
                    'Transferred physical field left the original controls')
            record=dict(x=y,m=m,sha=ob['state_sha256'],member=src+'/'+ob['state'],
                receipt=dict(producer=src,h_mm=m['h_mm'],C_mm=m['C_mm'],state=ob['state_sha256'],
                    old_x=m['x_sha256'],M11_x=radial.digest(y),index=mf['outputs'][index]['sha256'],
                    source_order=order,witness=witness,transfer=embedding))
            fields[label,order]=(record,source/index)
    return fields


def make_solver(parents):
    # Preserve the original source derivative and all its full-section and finite-difference checks.
    # Only the known physical old/new dimensions and first new harmonic row differ.
    source=inspect.getsource(cross.conditional_section)
    substitutions=[
        ('len(old)!=2160 or len(new)!=780 or dim!=2940','len(old)!=3744 or len(new)!=780 or dim!=4524'),
        ('rectangle(view,t,11)','rectangle(view,t,19)'),
        ('rectangle(view,t.swapaxes(-1,-2),11)','rectangle(view,t.swapaxes(-1,-2),19)')]
    for old,new in substitutions:
        require(source.count(old)==1,'The frozen angular-border interfaces changed')
        source=source.replace(old,new)
    env=dict(cross.conditional_section.__globals__)
    exec(compile(source,cross.__file__+'::M9_M11_plus24','exec'),env)
    compatible=env['conditional_section']
    bank={(o,json.dumps(s['m']['axes'],sort_keys=True),s['m']['h_mm'],radial.digest(s['x'])):(s,i)
          for (_,o),(s,i) in parents.items()}
    def measure(q,x,D,lift,guard):
        key=(json.dumps(q.rule.meta,sort_keys=True),q.shell.h,radial.digest(x))
        matched=[(o,v) for (o,r,h,d),v in bank.items() if (r,h,d)==key]
        if not matched:
            return fold.full_section(q,x,D,lift,guard)
        require(len(matched)==1,'Nonunique physical deformed border')
        old,index=matched[0][1]
        data=unpack(index,3744)
        q.original_source=dict(m=old['m'],arrays=data,receipt=old['receipt'])
        q.angular_embedding=key[-1]
        try:
            return compatible(q,x,D,lift,guard)
        finally:
            del q.original_source
    original=roots.make_section_solver()
    body=inspect.getsource(center.section.solve)
    tokens=[('K=65,M=9,angle_deg=90','K=65,M=11,angle_deg=90'),
            ("material_phase_dictionary='M9/F15 plus 24 true F5 displacements'",
             "material_phase_dictionary='M11/F15 retaining the same 24 measured F5 displacements'"),
            ("        if C != parent['C_mm']:", "        if 'transported_seed_x' in seed:\n"
             "            x=seed['transported_seed_x'].copy()\n        elif C != parent['C_mm']:")]
    for old,new in tokens:
        require(body.count(old)==1,'The source section metadata changed')
        body=body.replace(old,new)
    scope=dict(original.__globals__,fold=SimpleNamespace(**dict(vars(fold),full_section=measure)))
    exec(compile(body,center.section.__file__+'::M11','exec'),scope)
    return scope['solve']


def stored_gradient(index,n):
    head=json.loads(index.read_bytes())
    parts=head['members']['force']
    out=np.empty(n)
    first=0
    for item in parts:
        f=index.parent/item['file']
        require(item['start']==first and item['file']==item['sha256']+'.npz'
                and radial.sha(f)==item['sha256'],'Wrong original source-gradient shard')
        with np.load(f,allow_pickle=False) as z:
            v=z['values'];last=item['stop']
            require(v.dtype==np.float64 and 0<last-first==len(v) and last<=n and
                    np.isfinite(v).all(),'Wrong original source-gradient values')
            out[first:last]=v
        first=last
    require(first==n,'Incomplete original source gradient')
    return out


def incremental_basis(basis):
    """Project physical jet forces onto M10/11 only, plus seven retained witnesses."""
    from copy import copy
    from q151_ritz import ORD
    require(basis.shape==(23,65,3) and len(basis.extra)==39, 'Wrong M11 source basis')
    new=copy(basis)
    new.B=[v[:,19:23,:] for v in basis.B]
    new.H=[v[:,19:23] for v in basis.H]
    new.shape=(4,65,3)
    new.size=780
    extras=(0,14,15,38)
    new.extra=[basis.extra[i] for i in extras]
    original=new.adj
    bulk=((0,0,0),(9,32,1),(18,64,2))
    def adj(forces):
        new_and_extras=original(forces)
        tests=np.zeros(len(bulk))
        for j,(m,k,comp) in enumerate(bulk):
            for n,(bi,hi) in enumerate(ORD[1:]):
                tests[j]+=np.einsum('ru,r,u->',forces[n,:,:,comp],
                    basis.B[bi][:,m,k],basis.H[hi][:,m],optimize=True)
        return np.r_[new_and_extras,tests]
    new.adj=adj
    old_ids=[19*65*3+i for i in extras]+[(m*65+k)*3+j for m,k,j in bulk]
    return new,np.asarray(old_ids,dtype=int)


def first_work(a,setup,kept,parents,source,guard):
    from copy import copy
    from fold_source_blocks_4f20805d import tiles
    model,off,A,L,D,_,rules=setup
    added=np.arange(19*65*3,23*65*3)
    require(len(kept)==3744 and np.array_equal(np.sort(np.r_[kept,added]),np.arange(4524)),
            'Original and additional Cartesian coordinates must partition the enlarged space')
    delta={}
    labels=('saddle','middle','minimum')
    for order in (3,5):
        q=radial.SplitQuadrature(model,rules[order],False)
        q.fold_output=a.out/'points'/'M9_embeddings'/('G'+str(order))
        q.fold_output.mkdir(parents=True,exist_ok=True)
        q.fold_source_contract=source
        q.fold_external,q.fold_coverage,q.fold_skipped_indices,q.fold_cost_log={},{},[],[]
        ys=[parents[l,order][0]['x'] for l in labels]
        _,witness_ids=incremental_basis(model.basis)
        require(all(not np.any(y[added]) for y in ys),'Partial-force reuse requires the unmodified M9 embedding')
        def update(acc,b,j0,side,i):
            projection,ids=incremental_basis(b.basis)
            require(np.array_equal(ids,witness_ids),'Changed retained force witnesses')
            for j,y in enumerate(ys):
                jets=b.jets(y)
                v=copy(b);v.basis=projection;v.jets=lambda unused:jets
                en,g=v.energy_gradient(y)
                _,jac,_,_=v.forms_at(jets)
                acc['energy_witness'][j]+=en
                acc['new_and_witness'][j]+=g
                acc['area'][j]=min(acc['area'][j],float(np.min(jac/j0)))
        phase='embedded_incremental_material_work'
        out,done=tiles(q,phase,ys[0],(*ys[1:],L,D),dict(energy_witness=np.zeros(3),
            new_and_witness=np.zeros((3,len(added)+len(witness_ids))),area=np.full(3,np.inf)),guard,update)
        axes={}
        for j,label in enumerate(labels):
            st,idx=parents[label,order]
            ob=st['m']['latest_observation']
            require(st['m']['axes']==q.rule.meta and st['m']['h_mm']==q.shell.h and
                    st['receipt']['M11_x']==radial.digest(ys[j]),'Changed force parent at unchanged field')
            oldforce=stored_gradient(idx,len(kept))
            val=out['new_and_witness'][j]
            err=float(np.max(abs(val[len(added):]-oldforce[witness_ids])))
            energy=ob['energy_J']
            energy_error=float(abs(out['energy_witness'][j]/1000.-energy))
            require(done==(328 if order==3 else 556) and out['area'][j]>0 and
                    err<=2e-9*max(1.,np.max(abs(oldforce[witness_ids]))) and
                    energy_error<=max(1e-18,1e-7*abs(energy)),
                    'Embedded M11 field changed the original energy or retained physical work witnesses')
            g=np.empty(model.size)
            g[kept]=oldforce
            g[added]=val[:len(added)]
            p=D.T@g
            axes[label]=dict(parent=st['receipt'],energy_J=energy,
                source_energy_witness_error_J=energy_error,gradient_sha256=radial.digest(g),
                original_gradient_sha256=radial.digest(oldforce),reused_gradient_count=len(kept),
                new_virtual_works=len(added),original_force_witness_indices=witness_ids.tolist(),
                original_force_witness_max_difference_N=err,
                retained_fixed_inf=float(np.max(abs(p[:3736]))),added_fixed_inf=float(np.max(abs(p[3736:]))),
                full_fixed_inf=float(np.max(abs(p))),full_fixed_l2=float(np.linalg.norm(p)),
                actual_rigid_and_harmonic_constraint_max=float(max(np.max(abs(model.gauge@ys[j])),
                    np.max(abs(off+A@ys[j]-[ob['C_mm'],0.])))),
                minimum_area_ratio=float(out['area'][j]))
        delta['G'+str(order)]=dict(fields=axes,source=q.fold_coverage[phase])
        radial.save(a.out/'M9_fields_in_M11.json',delta)
    return delta
