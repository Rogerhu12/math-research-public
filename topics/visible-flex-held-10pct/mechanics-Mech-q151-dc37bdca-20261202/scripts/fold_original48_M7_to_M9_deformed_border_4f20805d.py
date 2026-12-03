"""Extend a saved original-ring M7 deformed tangent by the four sine/cosine columns of orders 8 and 9."""
from copy import copy
from types import FunctionType
import numpy as np

import amplitude_radial_equilibrium_4f20805d as radial
import fold_source_derivatives_4f20805d as derivative
import fold_source_blocks_4f20805d as blocks
from amplitude_angular_M9_reference_border_4f20805d import rectangle
from koiter_block_tangent_kernel_4f20805d import local_material_tangent


def bound(original,**bindings):
    """Preserve the frozen equation kernel; bind only the named computation at this private call site."""
    scope=dict(original.__globals__)
    scope.update(bindings)
    return FunctionType(original.__code__,scope,original.__name__,original.__defaults__,original.__closure__)


def conditional_section(q,x,D,lift,guard):
    parent=q.original_source
    if radial.digest(x)!=q.angular_embedding or q.shell.h!=parent['m']['h_mm']:
        return derivative.full_section(q,x,D,lift,guard)
    if q.rule.meta!=parent['m']['axes']:
        raise ValueError('Cannot combine a stored physical operator with different quadrature coordinates')
    dim=len(x)
    old=q.shell.angular_parent_indices
    new=np.setdiff1d(np.arange(dim),old)
    K=q.shell.K
    if q.shell.M!=9 or len(old)!=15*K*3+len(q.shell.basis.extra) or len(new)!=4*K*3 or dim!=len(old)+len(new):
        raise ValueError('Unexpected registered M7/M9 coordinates')
    data=parent['arrays']
    p=np.sin(.4121*np.arange(1,dim+1));p/=np.linalg.norm(p)
    n=np.zeros(dim);n[new]=np.cos(.723*np.arange(1,len(new)+1));n/=np.linalg.norm(n)
    v=np.arange(1,D.shape[1]+1)
    Z=np.column_stack((np.sin(v*.713),np.cos(v*.439)))
    probes=D@(Z/np.linalg.norm(Z,axis=0))
    proof={}
    def registered_tiles(shell,phase,field,directions,acc,stop,update):
        if phase!='full_section':
            return blocks.tiles(shell,phase,field,directions,acc,stop,update)
        acc['H'][np.ix_(old,old)]=data['H']
        for k in ('force','force_bend'):
            acc[k][old]=data[k]
        acc['totals'][:]=data['totals']
        acc['strain'][:]=data['strain']
        acc.update(physical_HVP=np.zeros(dim),retained_first_variation=np.zeros((2,len(old))),
                   original_energies=np.zeros(2))
        def append(state,b,j0,sign,i):
            view=copy(b)
            y=b.jets(field)
            view.jets=lambda _:y
            energy,f=view.energy_gradient(field)
            bend=copy(view);bend.Cm=0.
            eb,gb=bend.energy_gradient(field)
            state['force'][new]+=f[new]
            state['force_bend'][new]+=gb[new]
            state['retained_first_variation'][0]+=f[old]
            state['retained_first_variation'][1]+=gb[old]
            state['original_energies']+=np.array([energy,eb])
            t=local_material_tangent(view,field)
            cols=rectangle(view,t,15)
            transpose=rectangle(view,t.swapaxes(-1,-2),15)
            action=view.hessian_action(field)
            direct=action(p)
            new_direction=action(n)
            error=max(np.linalg.norm(cols@n[new]-new_direction)/max(1.,np.linalg.norm(new_direction)),
                      np.linalg.norm(transpose.T@p-direct[new])/max(1.,np.linalg.norm(direct[new])))
            if not np.isfinite(error) or error>2e-8:
                raise ValueError(f'Analytic M9 coupling versus independent HVP at block {i}: {error}')
            state['physical_HVP']+=direct
            state['totals'][3]=max(state['totals'][3],error)
            # Keep directional row/column contractions independent. In particular old-old never enters this update.
            state['H'][:,new]+=cols
            state['H'][np.ix_(new,old)]+=transpose[old,:].T
            for j,d in enumerate(probes.T):
                step=1e-4
                state['probe_fd'][:,j]+=(b.energy_gradient(field+step*d)[1]-b.energy_gradient(field-step*d)[1])/(2*step)
        result,count=blocks.tiles(shell,phase,field,directions,acc,stop,append)
        H=result['H']
        Hrel=np.linalg.norm(H@p-result['physical_HVP'])/max(1.,np.linalg.norm(result['physical_HVP']))
        err_g=[float(np.max(abs(result['retained_first_variation'][i]-data[k]))) for i,k in enumerate(('force','force_bend'))]
        err_E=np.abs(result['original_energies']-data['totals'][:2])
        if Hrel>2e-8 or any(e>2e-9*max(1.,np.max(abs(data[k]))) for e,k in zip(err_g,('force','force_bend'))) or np.any(err_E>1e-7*np.maximum(abs(data['totals'][:2]),1e-10)):
            raise ValueError('Retained deformed source block failed identical-field physical replay')
        proof.update(original_source=parent['receipt'],original_x_sha256=parent['m']['x_sha256'],
            retained_deformed_H_sha256=radial.digest(data['H']),original_full_H_reassembled=False,
            retained_energy_replay_absolute_Nmm=err_E.tolist(),retained_gradient_replay_absolute=err_g,
            complete_mixed_HVP_relative=float(Hrel),retained_physical_coefficients=len(old),
            new_physical_coefficients=len(new),auxiliary_integrals=['physical_HVP','retained_first_variation','original_energies'])
        return result,count
    answer=bound(derivative.full_section,tiles=registered_tiles)(q,x,D,lift,guard)
    answer[0]['signed_parent_border']=proof
    return answer
