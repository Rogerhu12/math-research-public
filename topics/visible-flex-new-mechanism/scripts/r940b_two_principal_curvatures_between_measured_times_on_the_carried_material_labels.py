"""Whole geometric-time principal-curvature estimates at the carried material labels."""
import numpy as np
from r940b_full_time_bounds_on_composed_multitime_rotations_and_the_actual_energy_scale import (
    additive_bounds,base_bounds,scale_bounds)
from r940b_continue_the_two_true_mean_paths_by_nonaffine_anchor_response_and_positive_physical_frames import label
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def frozen_rows(y):
    tangent=y[:,1:3];second=y[:,3:]
    metric=tangent@tangent.swapaxes(1,2)
    L=np.linalg.inv(np.linalg.cholesky(metric))
    normal=np.cross(tangent[:,0],tangent[:,1])
    normal/=np.linalg.norm(normal,axis=1)[:,None]
    ii=(second@normal[:,:,None])[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
    k,axes=np.linalg.eigh(L@ii@L.swapaxes(1,2))
    directions=axes.swapaxes(1,2)@L
    gamma=np.linalg.solve(metric,tangent@second.swapaxes(1,2)).swapaxes(1,2)
    tang=np.zeros((len(y),2,6));tang[:,:,1:3]=directions
    h=np.zeros((len(y),3,6))
    for index,(i,j) in enumerate(((0,0),(0,1),(1,1))):
        a=directions[:,i];b=directions[:,j]
        h[:,index,3:]=np.column_stack((a[:,0]*b[:,0],a[:,0]*b[:,1]+a[:,1]*b[:,0],a[:,1]*b[:,1]))
    h[:,:,1:3]=-h[:,:,3:]@gamma
    boxes=np.stack((h[:,0]+h[:,1],h[:,0]-h[:,1],h[:,2]+h[:,1],h[:,2]-h[:,1]),axis=1)
    return tang,boxes,np.max(np.abs(k),axis=1)


@measured('B11_between_time_principal_curvature_on_the_actual_original_and_new_ordered_contact_neighborhoods')
def curvature_intervals(rows,path,ids,D,parts=5,max_depth=3):
    ids=np.unique(np.asarray(ids,int));tau=.1*D
    if not len(ids):return dict(label_count=0,measured_peak=None,unresolved_time_cells=0)
    a=rows.atlas;m=rows.m;n=m.segments
    base=[b[ids] for b in rows.base]
    grad=np.stack([np.asarray(b[ids]@m.lift) for b in a.B],axis=1)
    wave=None if path.wave is None else [np.stack([np.asarray(b[ids]@c) for b in a.B],axis=1) for c in path.wave.C]
    peak=-1.;arg=None;upper=-1.;worst=None;unbounded=False;open_cells=bad=leaves=0;seen=0
    for j in range(n):
        A=base[j];B=base[j+1]-A;values={}
        def evaluated(u):
            nonlocal peak,arg,seen
            if u in values:return values[u]
            z=(j+u)/n;_,S,dc=path.geometric(z);s=path.scale(z)
            y=s*((A+u*B)@S+grad@dc)
            if wave is not None:y+=path.wave_gain*path.wave.at(wave,z)
            T,H,k=frozen_rows(y);measured=tau*k
            if not np.all(np.isfinite(measured)):raise ArithmeticError('nonfinite true principal curvature')
            i=int(np.argmax(measured))
            if measured[i]>peak:
                peak=float(measured[i]);arg=dict(segment=j,fraction=float(u),geometric_time=float(z),
                    material=label(a.g,int(a.ids[ids[i]])))
            values[u]=(y,T,H,measured);seen+=1
            return values[u]
        def temporal_second(op,select,separate,lo,hi,scale):
            def rows_for(d):
                q=op@d[select]
                return q.reshape(-1,1,q.shape[-1]) if separate else q
            # op stays equal to the center frame on this entire cell, including its two subintervals.
            v,d,h=base_bounds(rows_for(A),rows_for(B),rows_for(grad),m,path,j,lo,hi)
            r,rd,rdd=scale;ans=r*h+2*rd*d+rdd*v
            if wave is not None:
                w=[rows_for(x) for x in wave]
                ans=ans+abs(path.wave_gain)*additive_bounds(path.wave,w,(j+lo)/n,(j+hi)/n,n)[2]
            return ans.reshape(len(select),-1) if separate else ans
        tasks=[(i/parts,(i+1)/parts,0,np.arange(len(ids))) for i in range(parts)]
        while tasks:
            lo,hi,depth,select=tasks.pop();mid=(lo+hi)/2
            center,T,H,k=evaluated(mid);T=T[select];H=H[select]
            left,_,_,kl=evaluated(lo);right,_,_,kr=evaluated(hi)
            cap=np.zeros(len(select))
            for x,y,ll,hh in ((left,center,lo,mid),(center,right,mid,hi)):
                U=T@x[select];V=T@y[select];J=U-V
                l0=np.linalg.eigvalsh(U@U.swapaxes(1,2))[:,0];l1=np.linalg.eigvalsh(V@V.swapaxes(1,2))[:,0]
                chord2=np.sum(J*J,axis=(1,2)); scale=scale_bounds(path,j,ll,hh);delta=(hh-ll)**2/8.
                t_error=delta*temporal_second(T,select,False,ll,hh,scale)
                sigma=np.sqrt(np.maximum(0.,np.minimum(l0,l1)-.25*chord2))-t_error
                second=np.maximum(np.linalg.norm(H@x[select],axis=2),np.linalg.norm(H@y[select],axis=2))
                second+=delta*temporal_second(H,select,True,ll,hh,scale)
                positive=sigma>1.e-145;den=np.where(positive,sigma,1.)
                bound=np.where(positive,tau*np.max(second,axis=1)/(den*den),np.inf)
                cap=np.maximum(cap,np.where(np.isfinite(bound),bound,np.inf))
            observed=np.maximum(np.maximum(kl[select],kr[select]),k[select])
            split=(cap>1.)&(observed<=1.)&(depth<max_depth)
            stop=np.flatnonzero(~split)
            if len(stop):
                leaves+=len(stop);open_cells+=int(np.sum((cap[stop]>1.)&(observed[stop]<=1.)))
                bad+=int(np.sum(observed[stop]>1.));unbounded=unbounded or not np.isfinite(cap[stop]).all()
                i=int(stop[np.argmax(cap[stop])])
                if cap[i]>upper:
                    upper=float(cap[i]);worst=dict(segment=j,interval=[float(lo),float(hi)],
                        material=label(a.g,int(a.ids[ids[select[i]]])))
            if np.any(split):
                ii=select[split];tasks.extend(((lo,mid,depth+1,ii),(mid,hi,depth+1,ii)))
    return dict(label_count=len(ids),geometric_time_evaluations=seen,terminal_label_time_cells=leaves,
        measured_peak=peak,measured_argmax=arg,measured_violating_cells=bad,
        unresolved_time_cells=open_cells,floating_whole_time_upper=None if unbounded else upper,upper_location=worst,
        scope='specified material labels at the same pooled sampled diameter, finite-precision interval budgets, spatial coverage open')
