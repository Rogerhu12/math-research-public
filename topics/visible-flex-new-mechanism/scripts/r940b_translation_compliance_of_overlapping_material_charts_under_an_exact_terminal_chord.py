"""A three-dimensional terminal-chord compliance solve for all local rotations and translations on the same sphere."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import brentq
from r940b_profile_the_actual_interior_response_to_two_rigid_cap_poses import assembly
from r940b_overlapping_material_charts_with_independent_finite_rigid_poses import corrected_chord
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def restricted_step(A,r,J,d,length,mode,D):
    scl=np.maximum(np.linalg.norm(A,axis=0),.04);B=A/scl;K=J/scl
    H=cho_factor(B.T@B+.052**2*np.eye(len(scl)),lower=True)
    u=cho_solve(H,B.T@r);W=cho_solve(H,K.T);M=K@W;M=.5*(M+M.T);z=d+K@u
    detail=dict(unrestricted_chord=float(np.linalg.norm(z)),target=length,compliance_eigenvalues=np.linalg.eigvalsh(M))
    if mode=='expand':
        axis=d.copy()
        if np.linalg.norm(axis)<1.e-12*D:axis=z.copy()
        if np.linalg.norm(axis)<1.e-12*D:return u/scl,dict(detail,unresolved_direction=True)
        axis/=np.linalg.norm(axis);v=M@axis;k=axis@v
        if axis@z<length and k>0.:u+=W@axis*((length-axis@z)/k)
    elif mode=='contract' and np.linalg.norm(z)>length:
        ev,Q=np.linalg.eigh(M)
        if ev[0]<=0. or length<=0:return u/scl,dict(detail,degenerate_equality=True)
        a=Q.T@z
        def test(lam):return np.linalg.norm(a/(1.+lam*ev))-length
        bound=max(1.,(np.linalg.norm(z)/length-1.)/ev[0])
        while test(bound)>0.:bound*=2.
        mult=brentq(test,0.,bound);v=Q@(a/(1.+mult*ev));u-=mult*(W@v)
    detail['linearized_final_chord']=float(np.linalg.norm(d+K@u))
    return u/scl,detail


@measured('B0_terminal_length_compliance_across_all_overlapping_local_rigid_charts_with_two_curvatures_and_signed_contacts')
def improve(model,records,q,ends,h0,D,mode,levels):
    XX,FF=ends;history=[];q=np.array(q,copy=True);candidates=[]
    def report(a):
        st=assembly(model,a,records,D,False)
        xy=model.apply(XX,FF,1.,a)[:,0];length=float(np.linalg.norm(xy[1]-xy[0]))
        lower=max(st['largest_both_component_finite_lower_ratio'],abs(length-h0)/(2.*D))
        st.update(actual_terminal_chord=length,lower_including_terminal_pair=lower)
        st['actual_objective']=st['eta']+3.*max(0.,st['maximum_tau_times_curvature']-1.)+60.*max(0.,st['ball_defect_over_D2'])+2.*max(0.,.3-lower)
        return st
    for level in levels:
        target=h0+level*D if mode=='expand' else h0-level*D
        if mode=='contract' and target<=0.:continue
        start,c0=corrected_chord(model,q,XX,FF,h0,mode,level)
        if start is None:history.append(dict(level=level,missing=c0));continue
        q=start;best=report(q);rec=dict(level=level,start=best,initial_repair=c0,rounds=[]);history.append(rec)
        for _ in range(2):
            A,r,anchor,sc=assembly(model,q,records,D,True)
            # Include the two distinct handed material displacement responses in the normal equations.
            t,val,rows=anchor
            act=np.maximum(0.,.302**2-val)
            if np.any(act):A=np.vstack((A,6.*rows));r=np.r_[r,6.*act]
            y,j=model.apply(XX,FF,1.,q,True);d=y[1,0]-y[0,0];J=j[1,0]-j[0,0]
            move,red=restricted_step(A,r,J,d,target,mode,D)
            scale=move.reshape(2,model.k,6)
            span=max(float(np.max(np.linalg.norm(scale[:,:,:3],axis=2)))/.72,float(np.max(np.linalg.norm(scale[:,:,3:],axis=2)))/.23,1.)
            move/=span;trials=[];take=None
            for gain in (1.,.45,.14,.035):
                a,chord=corrected_chord(model,q+gain*move,XX,FF,h0,mode,level)
                if a is None:continue
                try:test=report(a)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                    trials.append(dict(gain=gain,error=str(err)));continue
                trials.append(dict(gain=gain,read=test,terminal_repair=chord))
                if test['actual_objective']<best['actual_objective']-1.e-10 and (take is None or test['actual_objective']<take[0]['actual_objective']):
                    take=(test,a,gain)
            item=dict(compliance=red,steps=trials);rec['rounds'].append(item)
            if take is None:break
            best,q,gain=take;item['chosen']=gain
        candidates.append((level,q.copy(),best))
    return candidates,history
