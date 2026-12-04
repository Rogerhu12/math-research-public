"""Append the twenty-four registered material columns to a saved K81/M9 source tangent."""
from copy import copy
import numpy as np

import fold_original48_M7_to_M9_deformed_border_4f20805d as kernels
from fold_theta256_saved_arrays_4f20805d import unpack

radial,blocks,derivative=kernels.radial,kernels.blocks,kernels.derivative
bound=kernels.bound


def material_rectangle(block,tangent):
    """J.T @ tangent @ J_added in the production Cartesian coefficient order."""
    basis=block.basis
    nr,nt=tangent.shape[:2]
    if len(basis.extra)!=39 or basis.shape!=(19,81,3) or basis.size!=4617 or block.size!=4656:
        raise ValueError('Wrong M9 basis or material column order')
    jets=np.stack([v[1:].transpose(1,2,0,3).reshape(nr,nt,15) for v in basis.extra],axis=-1)
    acts=tangent@jets[...,-24:]
    result=np.empty((block.size,24))
    bulk=copy(basis)
    bulk.extra=[]
    for j in range(24):
        force=acts[...,j].reshape(nr,nt,5,3).transpose(2,0,1,3)
        result[:basis.size,j]=bulk.adj(force)
    result[basis.size:]=jets.reshape(-1,39).T@acts.reshape(-1,24)
    return result


def conditional_section(q,x,D,lift,guard):
    parent=q.original_source
    if radial.digest(x)!=q.angular_embedding or q.shell.h!=parent['m']['h_mm']:
        return derivative.full_section(q,x,D,lift,guard)
    if q.rule.meta!=parent['m']['axes'] or len(x)!=4656 or D.shape!=(4656,4648):
        raise ValueError('Original source axes or augmented section differ')
    if not np.array_equal(x[:4632],parent['x']) or np.any(x[4632:]):
        raise ValueError('Retained source tangent is registered to another Cartesian field')
    old=4632
    measured=unpack(parent['index'],old)
    test=np.sin(.4121*np.arange(1,len(x)+1))
    test/=np.linalg.norm(test)
    added=np.zeros_like(x)
    added[old:]=np.cos(.723*np.arange(1,25))
    added/=np.linalg.norm(added)
    i=np.arange(1,D.shape[1]+1)
    coeff=np.column_stack((np.sin(.713*i),np.cos(.439*i)))
    trans=D@(coeff/np.linalg.norm(coeff,axis=0))
    proof={}

    def registered_tiles(shell,phase,field,directions,acc,stop,update):
        if phase!='full_section':
            return blocks.tiles(shell,phase,field,directions,acc,stop,update)
        acc['H'][:old,:old]=measured['H']
        for k in ('force','force_bend'):
            acc[k][:old]=measured[k]
        acc['totals'][:]=measured['totals']
        acc['strain'][:]=measured['strain']
        acc.update(physical_HVP=np.zeros_like(x),retained_first_variation=np.zeros((2,old)),original_energies=np.zeros(2))

        def append(state,block,j0,sign,number):
            view=copy(block)
            shape=block.jets(field)
            view.jets=lambda _:shape
            energy,g=view.energy_gradient(field)
            bend=copy(view)
            bend.Cm=0.
            eb,gb=bend.energy_gradient(field)
            state['original_energies']+=[energy,eb]
            for j,(key,force) in enumerate((('force',g),('force_bend',gb))):
                state[key][old:]+=force[old:]
                state['retained_first_variation'][j]+=force[:old]
            tangent=kernels.local_material_tangent(view,field)
            right=material_rectangle(view,tangent)
            left=material_rectangle(view,tangent.swapaxes(-1,-2))
            action=view.hessian_action(field)
            hz,hn=action(test),action(added)
            error=max(np.linalg.norm(right@added[old:]-hn)/max(1.,np.linalg.norm(hn)),
                      np.linalg.norm(left.T@test-hz[old:])/max(1.,np.linalg.norm(hz)))
            if not np.isfinite(error) or error>2e-8:
                raise ValueError(f'Material coupling failed the physical Hessian action at block {number}: {error}')
            state['H'][:,old:]+=right
            state['H'][old:,:old]+=left[:old].T
            state['physical_HVP']+=hz
            state['totals'][3]=max(state['totals'][3],error)
            step=1e-4
            for j,direction in enumerate(trans.T):
                state['probe_fd'][:,j]+=(block.energy_gradient(field+step*direction)[1]
                                         -block.energy_gradient(field-step*direction)[1])/(2*step)

        result,count=blocks.tiles(shell,phase,field,directions,acc,stop,append)
        G=result['retained_first_variation']
        gerr=[float(np.max(abs(G[j]-measured[k]))) for j,k in enumerate(('force','force_bend'))]
        eerr=abs(result['original_energies']-measured['totals'][:2])
        herr=float(np.linalg.norm(result['H']@test-result['physical_HVP'])/max(1.,np.linalg.norm(result['physical_HVP'])))
        if not np.isfinite([*gerr,*eerr,herr]).all() or herr>2e-8 or np.any(eerr>1e-7*np.maximum(abs(measured['totals'][:2]),1e-10)) or any(
                err>2e-9*max(1.,np.max(abs(measured[k]))) for err,k in zip(gerr,('force','force_bend'),strict=True)):
            raise ValueError('Archived Cartesian tangent, energy or gradient failed physical replay')
        novelty=D[:,-24:].T@result['force']
        proof.update(parent=parent['receipt'],old_H_sha256=radial.digest(measured['H']),
                     original_h_mm=q.shell.h,original_x_sha256=radial.digest(parent['x']),
                     complete_HVP_relative=herr,retained_gradient_error=gerr,energy_error_Nmm=eerr.tolist(),
                     added_24_projected_force=novelty.tolist(),added_24_projected_inf=float(max(abs(novelty))),
                     retained_fixed_section_inf=float(max(abs(D[:,:4624].T@result['force']))),
                     source_rule=q.rule.meta,retained_physical_coordinates=4632,added_physical_coordinates=24,
                     original_deformed_tangent_reassembled=False)
        return result,count

    answer=bound(derivative.full_section,tiles=registered_tiles)(q,x,D,lift,guard)
    answer[0]['signed_parent_border']=proof
    radial.save(q.fold_output/'initial_material_border.json',proof)
    return answer
