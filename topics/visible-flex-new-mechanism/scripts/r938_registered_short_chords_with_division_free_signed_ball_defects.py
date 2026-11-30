"""Use signed, undivided ball defects at the original marked mesh pairs."""
from contextlib import contextmanager
from unittest.mock import patch

import numpy as np
import r917_whole_four_grid_and_positive_phase_observations as observer
import r910_changed_closed_shell_and_all_mixed_contacts as complete_shell
import r938_complete_insertion_and_identical_physical_operands as identical
from r910_entire_wider_stationary_shell_and_hard_jets import T,meridian_nodes

original_tags=observer.selected_geometry
original_rows=observer.physical_rows


def address(i,t,phi,mesh,phase):
    p,_,_,labels,_=mesh
    n=len(phi);tag=int(labels[i])
    if tag==0:
        if i==0:return ['hard_core_center']
        row,j=divmod(i-1,n)
        rad=np.linspace(0.,T,max(12,len(t)//2)+1)[1:-1][row]
        return ['hard_core',float(rad).hex(),float(phi[j]).hex()]
    if tag==1:
        start=int(np.flatnonzero(labels==1)[0]);row,j=divmod(i-start,n)
        return ['moving',float(t[row]).hex(),float(phi[j]).hex()]
    if tag==2:
        start=int(np.flatnonzero(labels==2)[0]);row,j=divmod(i-start,n)
        return ['stationary_rim',float(meridian_nodes(len(t))[row]).hex(),float(phi[j]).hex()]
    return ['fixed_marked_bottom',float(p[i,0]).hex(),float(p[i,1]).hex()]


def complete_block(points,normals,tau,pairs):
    if not len(pairs):return dict(count=0,bad=[0,0],worst=[None,None],short_pairs=[])
    i,j=pairs.T;d=points[j]-points[i];sq=np.sum(d*d,axis=1);proj=np.einsum('ij,ij->i',normals[i],d)
    short=sq<1.e-25;ids=np.flatnonzero(short);other=np.flatnonzero(~short)
    content=[[int(i[k]),int(j[k]),float(sq[k]),float(sq[k]-2*tau*proj[k]),float(sq[k]+2*tau*proj[k])] for k in ids]
    worst=[];bad=[];resolved=[]
    for sign in (1,-1):
        v=sign*2*tau*proj[other]/sq[other]
        if not np.isfinite(v).all():raise ArithmeticError('invalid resolved ordered physical contact')
        if len(v):
            k=int(np.argmax(v));at=other[k];r=[float(v[k]),int(i[at]),int(j[at])]
        else:r=None
        resolved.append(r);bad.append(int(np.count_nonzero(v>1+1.e-9))+len(ids))
        candidates=[] if r is None else [r]
        if len(ids):candidates.append([1.e16,int(i[ids[0]]),int(j[ids[0]])])
        worst.append(max(candidates))
    return dict(count=len(pairs),worst=worst,bad=bad,resolved_worst=resolved,short_pairs=content)


@contextmanager
def signed_contacts(receipts):
    def tags(state,t,phi,six,order):
        p,n,_,labels,_=state['mesh'];tau=state['key'][-2];phase=state['key'][-4]
        out=[]
        short=[]
        for part in state['normal_pairs']:
            for i,j,sq,gp,gm in part['short_pairs']:
                short.append(dict(vertices=[i,j],registered_addresses=[address(i,t,phi,state['mesh'],phase),
                                  address(j,t,phi,state['mesh'],phase)],squared_chord=sq,raw_ball_defects=[gp,gm],
                                  positions=[p[i].tolist(),p[j].tolist()],normals=[n[i].tolist(),n[j].tolist()]))
        if short:
            receipts.append(dict(phase=float(phase),every_short_ordered_pair=short,
                                  all_regular_pairs_in_these_blocks_still_tested=True))
        for rec in original_tags(state,t,phi,six,order):
            if rec[0]!='chord':out.append(rec);continue
            _,i,j,sign=rec
            delta=p[j]-p[i];sq=float(delta@delta)
            short=sq<1.e-25
            # The frozen denominator is only the unit of the Newton residual.
            # The actual two signed ball tests and collision flag stay in the whole-shell report.
            scale=float(tau)**2 if short else sq
            out.append(['signed_ball_gap',i,j,sign,scale])
            if not short:continue
            left=address(i,t,phi,state['mesh'],phase);right=address(j,t,phi,state['mesh'],phase)
            # Always keep both material indices, including unresolved aliases.
            a,b=sorted((int(i),int(j)));d=p[b]-p[a];length=np.linalg.norm(d)
            if length>0:axis=d/length
            else:
                axis=np.cross(n[a],n[b]);size=np.linalg.norm(axis)
                if size<.1:
                    e=np.eye(3)[np.argmin(abs(n[a]))];axis=e-n[a]*(e@n[a]);size=np.linalg.norm(axis)
                if not size>0:raise ValueError('invalid measured normal at a contact')
                axis=axis/size
            if i==b:axis=-axis
            sep=float(1.e-4*tau)
            if left[0]==right[0]=='moving':
                # Adjacent labels in the same chart use their registered local scale.
                dt=float.fromhex(right[1])-float.fromhex(left[1])
                da=float.fromhex(right[2])-float.fromhex(left[2])
                da=np.arctan2(np.sin(da),np.cos(da))
                first=int(np.flatnonzero(labels==1)[0]);ir,it=divmod(i-first,len(phi))
                physical=dt*six[1,ir,it]+da*six[2,ir,it]
                sep=min(sep,float(np.linalg.norm(physical)))
            if left!=right and sign==1:
                out.append(['signed_separation_search',i,j,axis.tolist(),sep,float(tau)])
            if sign==1:
                receipts.append(dict(phase=float(phase),vertices=[i,j],registered_addresses=[left,right],
                    original_world_angles_used_for_address=True,different_addresses=left!=right,
                    positions=[p[i].tolist(),p[j].tolist()],normals=[n[i].tolist(),n[j].tolist()],
                    exact_binary_coincidence=sq==0.,squared_chord=sq,
                    original_two_ball_defects=[float(sq-2*sg*tau*(n[i]@delta)) for sg in (1,-1)],
                    original_unresolved_near_pair=True,search_separation=sep))
        return out

    def measured(state,t,phi,six,directions,tags,order,tau):
        other=[row for row in tags if row[0] not in ('signed_ball_gap','signed_separation_search')]
        if any(row[0]=='chord' for row in other):raise ValueError('unexpected unregistered frozen chord')
        values,jac=original_rows(state,t,phi,six,directions,other,order,tau)
        p,n,_,labels,_=state['mesh'];first=int(np.flatnonzero(labels==1)[0]);width=directions.shape[-1]
        def endpoint(i):
            if labels[i]!=1:return p[i],n[i],np.zeros((3,width)),np.zeros((3,width))
            ir,it=divmod(i-first,len(phi))
            X=six[:,ir,it];dX=directions[:,ir,it];a,b=X[1:3]
            cross=np.cross(a,b);norm=np.linalg.norm(cross)
            if not norm>1.e-13:raise ValueError('nonregular source at registered physical chord')
            normal=cross/norm
            dc=np.cross(dX[1].T,b).T+np.cross(a,dX[2].T).T
            dn=(dc-normal[:,None]*(normal@dc)[None,:])/norm
            return X[0],normal,dX[0],dn
        extra=[];cols=[]
        for row in tags:
            if row[0] not in ('signed_ball_gap','signed_separation_search'):continue
            kind,i,j,arg,scale=row[:5];xi,ni,vi,dn=endpoint(i);xj,_,vj,_=endpoint(j)
            d=xj-xi;dd=vj-vi
            if kind=='signed_ball_gap':
                g=(2*tau*arg*(ni@d)-.985*(d@d))/scale
                deriv=(2*tau*arg*(d@dn+ni@dd)-1.97*(d@dd))/scale
            else:
                axis=np.asarray(arg);g=(scale-axis@d)/row[5];deriv=-(axis@dd)/row[5]
            extra.append(np.logaddexp(0.,24*g)/24)
            cols.append(deriv/(1+np.exp(-np.clip(24*g,-700,700))))
        if extra:return np.r_[values,extra],np.vstack((jac,np.asarray(cols).reshape(len(cols),width)))
        return values,jac
    with patch.object(complete_shell,'near_block',complete_block),patch.object(identical,'CONFIG',
              identical.CONFIG+'-all-marked-pairs-even-in-blocks-with-binary-coincidences-v2'), \
         patch.object(observer,'selected_geometry',tags),patch.object(observer,'physical_rows',measured):
        yield
