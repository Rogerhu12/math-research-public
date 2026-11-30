"""Select a compact two-jet repair on original full geometry grids and independent grids across each support."""
import numpy as np
from fractions import Fraction as Q
from r859_material_two_jets_with_variations import variable
from r929_actual_broadened_Enneper_connector_and_whole_world import unpack
from r938_postregistered_cartesian_fields_on_both_complete_bridges import limits
from r938_single_cartesian_clock_both_complete_bridge_columns import true_material_time
from r938_actual_four_grid_curvatures_and_ordered_ball_pairs_at_retained_marks import original_mesh_labels
from r938_two_buffered_spaces_without_the_retired_R924_reference import DEN,EXTENSION,RING_END
from r938_compact_registered_tangent_and_normal_two_jet_repairs import prepare,patch_six


def boundary_turn(six):
    _,T,C,*_=six
    u=C/np.linalg.norm(C,axis=-1)[...,None]
    axes=np.vstack((np.eye(3),np.array([[1,1,0],[0,1,1],[1,0,1],[1,-1,1]])/np.sqrt([[2],[2],[2],[3]])))
    score=np.array([np.min(1.-(u@a)**2) for a in axes]);axis=axes[int(np.argmax(score))]
    sq=np.sum(C*C,axis=-1);f1=sq*(T@axis)-np.sum(T*C,axis=-1)*(C@axis)
    f2=np.sum(T*np.cross(C,axis),axis=-1);P=np.stack((f1,f2),axis=-1)
    loop=np.vstack((P[:,0],P[-1,1:],P[-2::-1,-1],P[0,-2:0:-1]))
    next0=np.roll(loop,-1,axis=0)
    angle=np.arctan2(loop[:,0]*next0[:,1]-loop[:,1]*next0[:,0],np.sum(loop*next0,axis=1))
    return dict(axis=axis.tolist(),sampled_min_chart_sine_squared=float(score.max()),
                sampled_min_boundary_length=float(np.linalg.norm(loop,axis=1).min()),
                winding_turns=float(angle.sum()/(2*np.pi)),max_edge_turn=float(np.max(abs(angle))),
                continuous_degree_certificate=False)


def measured(Y,scales,tau,loop):
    T,C=Y[1],Y[2];w=np.cross(T,C);area=np.linalg.norm(w,axis=-1)
    if not np.isfinite(Y).all() or area.min()<=1.e-13:return dict(regular=False)
    n=w/area[...,None]
    dot=lambda a,b:np.einsum('ijk,ijk->ij',a,b)
    e,f,g=dot(T,T),dot(T,C),dot(C,C)
    l,m,h=dot(n,Y[3]),dot(n,Y[4]),dot(n,Y[5])
    tr=(g*l+e*h-2*f*m)/area**2;det=(l*h-m*m)/area**2
    curvature=tau*(abs(tr/2)+np.sqrt(np.maximum(0.,(tr/2)**2-det)))
    em,dm=scales.T;A=np.stack((T/em[:,None,None],C/dm[:,None,None]),axis=-1)
    sv=np.linalg.svd(A,compute_uv=False)
    eta=np.maximum(sv[...,0]**2-1,1-sv[...,1]**2)
    i,j=np.unravel_index(int(np.argmax(curvature)),curvature.shape)
    return dict(regular=True,max_tau_k=float(curvature[i,j]),max_eta=float(eta.max()),
                attained_indices=[int(i),int(j)],min_stretch=float(sv[...,1].min()),
                stretches_at_curvature=sv[i,j].tolist(),area_at_curvature=float(area[i,j]),
                loop=boundary_turn(Y) if loop else None)


def seed_grid(port,z,t,p,name):
    q,a,b=unpack(z);Y=port.meridians(t,p,a,port.split(q)[-1])['six']
    values=[]
    for ti in t:
        v=Q.from_float(float(ti));e,d=port.world.law.law.bound(v,v)
        values.append([(e.lo+e.hi)/(2*DEN),(d.lo+d.hi)/(2*DEN)])
    return dict(t=t,p=p,Y=Y,scales=np.asarray(values),name=name)


def delta(port,g,patches):
    s=port.clock.at(variable(g['t'][:,None],(1,0,0)));p=variable(g['p'][None,:],(0,1,0))
    ans=np.zeros_like(g['Y'])
    for mark in patches:ans+=patch_six(s,p,mark,(len(g['t']),len(g['p'])))
    return ans


def select(port,z,rows,models,opt,cfg):
    q,a,b=unpack(z);phases,_=port.phase_plan(q,a,opt['phases']);level=opt['levels'][0]
    base=[]
    for j,setting in enumerate([level['work'],level['independent']]):
        t,p=original_mesh_labels(models[j],port,setting,phases,j)
        for h,phase in enumerate(phases):
            base.append(seed_grid(port,z,t,np.mod(p-phase,2*np.pi),'whole physical grid '+str([j,h])))
    tau=opt['radius'];before=[measured(g['Y'],g['scales'],tau,False) for g in base]
    choices=[];logs=[];support_cache={}
    for width_s,width_p in cfg['initial_support_sizes']:
        for floor,tilt in cfg['repair_stretch_and_tilt_targets']:
            marks=prepare(port,rows,width_s,width_p,floor,cfg['repair_upper_stretch'],1/tau,cfg['number_of_separated_marks'],tilt)
            if not marks:continue
            extra=[]
            for mark in marks:
                S=mark['s'];hs=mark['hs'];hp=mark['hp'];ph=mark['p']
                arm=0 if S<float(RING_END) else 1;origin=float((EXTENSION,RING_END)[arm])
                for j in (0,1):
                    label=(float(S),float(hs),float(hp),float(ph),j)
                    if label not in support_cache:
                        nr,na=((13,19),(18,26))[j]
                        tloc=np.linspace(-1.08,1.08,nr)
                        aloc=np.linspace(-1.08,1.08,na)
                        # The outer rows and columns lie beyond the patch support. Keep the actual center
                        # in one grid and shifted interior samples in the other.
                        aloc[1:-1]+=(.173/na if j else 0.)
                        l,r=limits(arm)
                        s=np.unique(np.clip(S-origin+hs*tloc,l,r))
                        t=np.array([true_material_time(port,arm,x) for x in s])
                        p=np.mod(ph+2*np.arcsin(hp/2)*aloc,2*np.pi)
                        g=seed_grid(port,z,t,p,'independent support of '+str([S,ph,j]))
                        support_cache[label]=(g,measured(g['Y'],g['scales'],tau,True))
                    extra.append(support_cache[label])
            samples=base+[g for g,st in extra];initial=before+[st for g,st in extra]
            perturb=[delta(port,g,marks) for g in samples]
            for alpha in cfg['repair_size_fractions']:
                cand=[measured(g['Y']+alpha*d,g['scales'],tau,k>=len(base))
                      for k,(g,d) in enumerate(zip(samples,perturb,strict=True))]
                rec=dict(support=[width_s,width_p],floor=floor,tilt=tilt,alpha=alpha,baseline=initial,trial=cand,
                         center_labels=[[m['t'],m['p']] for m in marks],all_regular=all(c['regular'] for c in cand))
                logs.append(rec)
                if not rec['all_regular'] or not all(v['regular'] for v in initial):continue
                # Distinguish a shifted singularity in the support from an improvement on the original mesh.
                original_ratio=max(v['max_tau_k'] for v in cand[:len(base)])/max(v['max_tau_k'] for v in before)
                support_ratio=max(v['max_tau_k'] for v in cand[len(base):])/max(v['max_tau_k'] for v in initial[len(base):])
                strain=max(v['max_eta'] for v in cand)/max(v['max_eta'] for v in initial)
                rec.update(original_curvature_ratio=original_ratio,support_curvature_ratio=support_ratio,strain_ratio=strain)
                parity_observations=[v['loop'] for v in cand[len(base):]]
                nonzero=any(abs(v['winding_turns'])>.5 and v['max_edge_turn']<2.2 for v in parity_observations)
                rec['well_sampled_nonzero_degree_hint']=bool(nonzero)
                choices.append(((nonzero,max(original_ratio,support_ratio),original_ratio,strain),len(logs)-1,
                                [dict(m,alpha=float(alpha)) for m in marks]))
    choices.sort(key=lambda v:v[0])
    return [dict(score=list(score),index=i,patches=marks) for score,i,marks in choices[:cfg['full_repair_candidates']]],logs
