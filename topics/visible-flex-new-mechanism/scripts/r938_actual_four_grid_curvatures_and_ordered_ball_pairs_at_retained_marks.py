"""Recover named geometric extrema on the original four marked grids and differentiate their actual two-jets."""
import numpy as np
from fractions import Fraction as Q
from scipy.linalg import eigh
from types import SimpleNamespace
from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import variable
from r929_actual_broadened_Enneper_connector_and_whole_world import unpack
from r938_take_two_field_steps_on_the_entire_registered_shell import grid,merge,material_time,L,offsets
from r938_registered_short_chords_with_division_free_signed_ball_defects import complete_block,address
from r884_whole_changed_shell_and_all_mixed_observations import ordered_candidates
from r910_entire_wider_stationary_shell_and_hard_jets import sample
from r938_two_buffered_spaces_without_the_retired_R924_reference import DEN,EXTENSION,RING_END
from r938_postregistered_cartesian_fields_on_both_complete_bridges import M,SIZE,basis,limits


def six_columns(port,t,p):
    clock=port.clock.at(variable(float(t),(1,0,0)));sv=float(clock.value)
    m=float(clock.at(1,0));mt=float(clock.at(2,0))
    for arm,origin in enumerate((EXTENSION,RING_END)):
        x=sv-float(origin);lo,hi=limits(arm)
        if lo<x<hi:
            def b(j,k):return basis([x],[p],arm,j,k)[0,0]
            b10=b(1,0)
            modes=(b(0,0),m*b10,b(0,1),m*m*b(2,0)+mt*b10,m*b(1,1),b(0,2))
            A=np.zeros((6,3,SIZE))
            for k,u in enumerate(modes):
                A[k,:,arm*3*M:(arm+1)*3*M]=(u[None,:,None]*np.eye(3)[:,None,:]).reshape(3,-1)
            return A
    return np.zeros((6,3,SIZE))


def mark(i,t,p,phase,mesh,Y):
    P,N,K,lab,_=mesh
    record=dict(vertex=int(i),native_address=address(i,t,p,mesh,phase),phase=float(phase),xyz=P[i].tolist(),
                normal=N[i].tolist(),sampled_abs_curvature=float(K[i]),piece=int(lab[i]))
    if lab[i]==1:
        first=int(np.flatnonzero(lab==1)[0]);u,v=divmod(i-first,len(p))
        record.update(material_time=float(t[u]),material_phi=float((p[v]-phase)%(2*np.pi)),index=[int(u),int(v)],
                      raw_six=Y[:,u,v].tolist())
    return record


def curvature(port,m,stage,tau):
    if m['piece']!=1:return [],None
    t=m['material_time'];p=m['material_phi'];Y=np.asarray(m['raw_six']);P,T,C,B,U,V=Y
    dP,dT,dC,dB,dU,dV=six_columns(port,t,p)
    K=np.cross(T,C);area=np.linalg.norm(K);n=K/area
    dc=np.cross(dT.T,C)+np.cross(T,dC.T);dn=((dc-(dc@n)[:,None]*n)/area).T
    I=np.array([[T@T,T@C],[T@C,C@C]])
    II=np.array([[n@B,n@U],[n@U,n@V]])
    eigen,v=eigh(II,I)
    qt=Q.from_float(t);target=port.world.law.law.bound(qt,qt)
    speed,D=[(b.lo+b.hi)/(2*DEN) for b in target]
    normalized=np.column_stack((T/speed,C/D));U0,S,Vh=np.linalg.svd(normalized,full_matrices=False)
    obs=dict(physical_Gram=I.tolist(),physical_II=II.tolist(),signed_principal_curvatures=eigen.tolist(),
             radial_angular_normalized_Gram=(normalized.T@normalized).tolist(),target_relative_eigenvalues=(S[::-1]**2).tolist(),
             physical_area=float(area),relative_area=float(area/(speed*D)),min_singular=float(S[-1]))
    guards=[]
    if stage!='base' and (np.any(dT) or np.any(dC)):
        for h,k in enumerate(eigen):
            if tau*abs(k)<1.:continue
            a,b=v[:,h];A=a*T+b*C;dA=a*dT+b*dC
            second=a*a*B+2*a*b*U+b*b*V;ds=a*a*dB+2*a*b*dU+b*b*dV
            grad=second@dn+n@ds-2*k*(A@dA)
            guards.append(('curvature at actual whole-shell extremum',-np.sign(k)*tau*grad))
        dl=U0[:,-1]@(Vh[-1,0]*dT/speed+Vh[-1,1]*dC/D)
        guards.append(('increase least stretch at true curvature mark',dl))
        obs['max_abs_direction_norm']=max([float(np.linalg.norm(g)) for _,g in guards]+[0.])
    return guards,obs


def original_mesh_labels(model,port,setting,phases,j):
    _,_,t,p=grid(model,port,setting)
    extra=np.mod(np.ravel(np.asarray(phases)[:,None]+np.pi/2+offsets(j)[None,:]),2*np.pi)
    rad=[material_time(port,L*x) for x in ((.25,.43,.68) if j else (.23,.45,.71))]
    return np.unique(np.r_[t,rad]),merge(p,extra)


def collect(port,z,models,cfg,original,stage,top=2):
    q,a,b=unpack(z);values=port.split(q)[-1];phases,_=port.phase_plan(q,a,cfg['phases'])
    level=cfg['levels'][0];settings=[level['work'],level['independent']];tau=cfg['radius']
    guards=[];out=[];recorded=np.asarray(original['gates']).reshape(4,-1) if original is not None else None
    for j,(model,setting) in enumerate(zip(models,settings,strict=True)):
        t,p=original_mesh_labels(model,port,setting,phases,j)
        for h,phase in enumerate(phases):
            labels=np.mod(p-phase,2*np.pi);Y=port.meridians(t,labels,a,values)['six']
            mesh=sample(SimpleNamespace(t=t,s=labels),{'Y':Y},setting['rim_order'],phase=phase,static_angles=p)
            P,N,K,lab,_=mesh;R=np.array([[np.cos(phase),-np.sin(phase),0.],
                            [np.sin(phase),np.cos(phase),0.],[0.,0.,1.]])
            row=dict(grid=j,phase=phase,physical_t=aid(t),physical_phi=aid(p),curvatures=[],ordered_balls=[])
            if recorded is not None:row['archived_curvature_and_ball_gates_by_model']=[
                        recorded[j+2*m,7*h+1:7*h+3].tolist() for m in (0,1)]
            for i in np.argsort(-K,kind='stable')[:top]:
                operand=mark(int(i),t,p,phase,mesh,Y);gs,detail=curvature(port,operand,stage,tau)
                operand.update(tau_abs_k=float(tau*K[i]),geometry=detail);row['curvatures'].append(operand);guards.extend(gs)
            pairs,cuts=ordered_candidates(P,tau)
            blocks=[complete_block(P,N,tau,pairs[left:right]) for left,right in zip(cuts[:-1],cuts[1:],strict=True)]
            for k,sg in enumerate((1,-1)):
                v=max((d['resolved_worst'][k] for d in blocks if d.get('resolved_worst') and d['resolved_worst'][k] is not None),
                      default=None)
                if v is None:continue
                ratio,i,g=v;mi=mark(i,t,p,phase,mesh,Y);mj=mark(g,t,p,phase,mesh,Y)
                chord=P[g]-P[i];sq=chord@chord;orientation=N[i]
                delta=2*sg*tau*(orientation@chord)-sq
                def col(mark0,normal):
                    if mark0['piece']!=1:return np.zeros((3,SIZE))
                    X=six_columns(port,mark0['material_time'],mark0['material_phi'])
                    if not normal:return R@X[0]
                    E=np.asarray(mark0['raw_six']);T,C=E[1:3];n=np.cross(T,C);area=np.linalg.norm(n);n/=area
                    d=np.cross(X[1].T,C)+np.cross(T,X[2].T)
                    return R@((d-(d@n)[:,None]*n)/area).T
                if stage!='base' and ratio>1.:
                    dp=col(mj,False)-col(mi,False);dn=col(mi,True)
                    # d(ratio) multiplied by the frozen strictly positive squared chord.
                    grad=2*sg*tau*(orientation@dp+chord@dn)-2*ratio*(chord@dp)
                    guards.append(('reduce attained ordered normalized ball excess',-grad))
                row['ordered_balls'].append(dict(sign=sg,ratio=ratio,undivided_excess=float(delta),source=mi,target=mj))
            if recorded is not None:
                actual=np.array([row['curvatures'][0]['tau_abs_k'],max([v['ratio'] for v in row['ordered_balls']]+[0.])])
                expected=recorded[j,7*h+1:7*h+3]
                row['replayed']=actual.tolist();row['agrees_with_archived_gate']=bool(np.allclose(actual,expected,rtol=2.e-6,atol=3.e-8))
            out.append(row)
    return guards,out
