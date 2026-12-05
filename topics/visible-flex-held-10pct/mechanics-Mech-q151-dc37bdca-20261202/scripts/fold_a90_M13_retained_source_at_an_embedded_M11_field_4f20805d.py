"""Retain the measured M11 operator and complete its M13 deformed angular rectangle."""
from copy import copy
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import fold_a90_M13_original_endpoint_and_middle_sources_4f20805d as source

prior=source.prior
radial,branch,fold,require=prior.radial,prior.branch,prior.fold,prior.require
cross=prior.prior.inputs.cross
EXTRA=dict(mixed_action=None,witness_gradient=(2,7),witness_energy=(2,))


def full_arrays(index,dim):
    head=json.loads(index.read_bytes())
    extra={}
    if 'mixed_action' in head['members']:
        extra=dict(EXTRA,mixed_action=(dim,))
    elif 'physical_HVP' in head['members']:
        length=head['members']['retained_first_variation'][-1]['stop']
        require(length%2==0,'Different physical source witness layout')
        extra=dict(physical_HVP=(dim,),retained_first_variation=(2,length//2),original_energies=(2,))
    return prior.prior.inputs.unpack(index,dim,extra)


def bordered(q,x,D,lift,guard,parent,keep,add):
    require(len(x)==5304 and D.shape==(5304,5296) and len(keep)==4524 and len(add)==780 and
            np.array_equal(x,parent['x']) and np.array_equal(keep,q.shell.angular_parent_indices) and
            q.rule.meta==parent['m']['axes'] and q.shell.h==parent['m']['h_mm'],
            'M11 source does not represent this identical M13 field and quadrature')
    data=full_arrays(parent['index'],4524)
    known=parent['known']
    expected_ids=np.array([23*65*3+i for i in (0,14,15,38)]+
                          [(m*65+k)*3+j for m,k,j in ((0,0,0),(11,32,1),(22,64,2))])
    p=np.sin(.4121*np.arange(1,len(x)+1));p/=np.linalg.norm(p)
    n=np.zeros(len(x));n[add]=np.cos(.723*np.arange(1,len(add)+1));n/=np.linalg.norm(n)
    v=np.arange(1,D.shape[1]+1)
    Z=np.column_stack([np.sin(v*.713),np.cos(v*.439)])
    probes=D@(Z/np.linalg.norm(Z,axis=0))
    proof={}

    def source_tiles(shell,phase,field,directions,acc,stop,ordinary):
        if phase!='full_section':
            return cross.blocks.tiles(shell,phase,field,directions,acc,stop,ordinary)
        acc['H'][np.ix_(keep,keep)]=data['H']
        acc['totals'][:]=data['totals']
        acc['strain'][:]=data['strain']
        acc['force_bend'][keep]=data['force_bend']
        if known is None:
            acc['force'][keep]=data['force']
        else:
            require(np.array_equal(known['g'][keep],data['force']),'Different original retained full first variation')
            acc['force'][:]=known['g']
        acc.update(mixed_action=np.zeros(len(x)),witness_gradient=np.zeros((2,7)),witness_energy=np.zeros(2))
        def append(row,b,j0,sign,i):
            view=copy(b)
            jets=b.jets(field)
            view.jets=lambda _:jets
            part=copy(view)
            part.basis,ids=prior.new.incremental_basis(view.basis)
            require(np.array_equal(ids,expected_ids),'Different old work witnesses for M13')
            # The terminal pair already has its complete total gradient. The interior field lacks its last 780 entries.
            if known is None:
                energy,fg=part.energy_gradient(field)
                row['force'][add]+=fg[:780]
                row['witness_gradient'][0]+=fg[780:]
                row['witness_energy'][0]+=energy
            bend=copy(part);bend.Cm=0.
            eb,gb=bend.energy_gradient(field)
            row['force_bend'][add]+=gb[:780]
            row['witness_gradient'][1]+=gb[780:]
            row['witness_energy'][1]+=eb
            t=cross.local_material_tangent(view,field)
            cols=cross.rectangle(view,t,23)
            transpose=cross.rectangle(view,t.swapaxes(-1,-2),23)
            direct=view.hessian_action(field)
            Hp=direct(p);Hn=direct(n)
            err=max(np.linalg.norm(cols@n[add]-Hn)/max(1.,np.linalg.norm(Hn)),
                    np.linalg.norm(transpose.T@p-Hp[add])/max(1.,np.linalg.norm(Hp[add])))
            require(np.isfinite(err) and err<=2e-8,'Angular rectangle and original physical Hessian action differ')
            row['mixed_action']+=Hp
            row['totals'][3]=max(row['totals'][3],err)
            row['H'][:,add]+=cols
            row['H'][np.ix_(add,keep)]+=transpose[keep,:].T
            for j,d in enumerate(probes.T):
                row['probe_fd'][:,j]+=(b.energy_gradient(field+1e-4*d)[1]-b.energy_gradient(field-1e-4*d)[1])/2e-4
        result,count=cross.blocks.tiles(shell,phase,field,directions,acc,stop,append)
        H=result['H']
        require(np.array_equal(H[np.ix_(keep,keep)],data['H']) and
                np.linalg.norm(H@p-result['mixed_action'])<=2e-8*max(1.,np.linalg.norm(result['mixed_action'])),
                'Different retained material tangent or new mixed action')
        for j in ((0,1) if known is None else (1,)):
            expected=data[('force','force_bend')[j]][expected_ids]
            require(np.max(abs(result['witness_gradient'][j]-expected))<=2e-9*max(1.,np.max(abs(expected)))
                    and abs(result['witness_energy'][j]-data['totals'][j])<=1e-7*max(1e-10,abs(data['totals'][j])),
                    'Different original energy or gradient witnesses')
        action_error=None
        if known is not None:
            action_error=float(np.linalg.norm(H@known['trial']-known['action'])/max(1.,np.linalg.norm(known['action'])))
            require(np.array_equal(result['force'],known['g']) and action_error<=2e-8,
                    'The measured M13 gradient or deformation action at the embedded M11 root differs')
        proof.update(M11_source=parent['sha'],M11_index=radial.sha(parent['index']),
                     retained_H=radial.digest(data['H']),retained_columns=len(keep),added_columns=len(add),
                     total_force_source='original M11 plus measured M13 columns' if known is None else known['force_sha256'],
                     retained_witnesses=expected_ids.tolist(),selected_M13_action_relative=action_error)
        return result,count
    calc=cross.bound(fold.full_section,tiles=source_tiles)
    answer=calc(q,x,D,lift,guard)
    answer[0]['retained_M11_block']=proof
    return answer


def make_solver(fields,keep,add):
    lookup={(order,row['m']['h_mm'],radial.digest(row['x'])):row for (_,order),row in fields.items()}
    def full(q,x,D,lift,guard):
        key=q.rule.meta['order'],q.shell.h,radial.digest(x)
        if key in lookup:
            return bordered(q,x,D,lift,guard,lookup[key],keep,add)
        return fold.full_section(q,x,D,lift,guard)
    factory=branch.bound(prior.center.roots.make_section_solver,adequate_section_read=prior.center.section_read)
    old=factory()
    import inspect
    body=inspect.getsource(prior.center.section.solve)
    changes=[('K=65,M=9,angle_deg=90','K=65,M=13,angle_deg=90'),
             ('M9/F15 plus 24 true F5 displacements','M13/F15 retaining the 24 measured F5 displacements'),
             ("        if C != parent['C_mm']:", "        if 'transported_seed_x' in seed:\n"
              "            x=seed['transported_seed_x'].copy()\n        elif C != parent['C_mm']:")]
    for before,after in changes:
        require(body.count(before)==1,'Changed original fixed-section corrector')
        body=body.replace(before,after)
    scope=dict(old.__globals__,fold=SimpleNamespace(**dict(vars(fold),full_section=full)))
    exec(compile(body,prior.center.section.__file__+'::M13_fixed_section','exec'),scope)
    return scope['solve']
