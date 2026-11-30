"""Select a finite scalar-field correction using affine curvature numerators and both ordered balls."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack,eye
from r938_postregistered_cartesian_fields_on_both_complete_bridges import M
from r938_actual_registered_convex_upper_and_polar_lower_tensor_cuts import changed,primal_measure
from r938_registered_spatial_step_under_finite_principal_curvature_cones import evaluate
from r938_affine_area_second_forms_and_normal_balls_in_a_common_Cartesian_direction import (
    curvature_operand,sphere_operands,area_normal,directions)


def proposed_tangent_anchor(port,frames,u,cfg,sign):
    from fractions import Fraction
    from r938_two_buffered_spaces_without_the_retired_R924_reference import DEN
    f=max(frames,key=lambda f:f['scale']);m=f['source'];Y=np.asarray(m['raw_six'])
    t=Fraction.from_float(float(m['material_time']))
    scales=np.array([(x.lo+x.hi)/(2*DEN) for x in port.world.law.law.bound(t,t)])
    B=Y[1:3].T/scales[None,:]
    _U,S,V=np.linalg.svd(B,full_matrices=False)
    co=f['coefficients'][1:3,0,::3]/scales[:,None]
    target=max(cfg['target_small_stretch'],S[-1])
    b=B@V[-1];p=u@b
    # Lift the least tangent while keeping the old larger material direction fixed.
    grad=-p+sign*np.sqrt(max(0.,p*p+target*target-S[-1]*S[-1]))
    x=np.linalg.lstsq(V@co,np.array([0.,grad]),rcond=None)[0]
    size=np.max(abs(x))
    if size>cfg['scalar_trust']:x*=cfg['scalar_trust']/size
    return x


def sweep(port,observations,data,frames,guards,current,cfg,tau):
    dim=2*M
    zero=np.zeros(dim)
    old=evaluate(data,frames,np.zeros(3*dim),tau)
    shapes=[g['A'] for g in data]
    diag=[np.linalg.svd(B,compute_uv=False) for B in shapes]
    floors=[min(.98,s[:,1].min()*.975) for s in diag]
    old_stretch=max(v[:,0].max() for v in diag)
    retained=[];reports=[]
    for u in directions(frames,data,cfg):
        marks=[curvature_operand(f['source'],f['coefficients'][:,0,::3],u) for f in frames]
        pairs=sphere_operands(port,observations,u,tau)
        scalar_guards=[(name,np.asarray(v).reshape(dim,3)@u) for name,v in guards if 'orbit' in name]
        limits=[]
        for g in data:
            A=g['A'];i1=np.einsum('nki,k->ni',A,u)
            H=A.transpose(0,2,1)@A-i1[:,:,None]*i1[:,None,:]
            lam=(H[:,0,0]+H[:,1,1])/2+np.hypot((H[:,0,0]-H[:,1,1])/2,H[:,0,1])
            idx=int(np.argmax(abs(lam-1.)));ir,ip=divmod(idx,len(g['p']))
            limits.append(dict(arm=g['arm'],grid=g['grid'],local_unconstrained_lower=float(abs(lam[idx]-1.)),
                               controlling_material_time=float(g['t'][ir]),controlling_angle=float(g['p'][ip])))
        for profile in cfg['finite_rank_profiles']:
            factor,area_ratio,tilt,anchor_sign=profile
            anchor=proposed_tangent_anchor(port,frames,u,cfg,anchor_sign) if anchor_sign else zero
            constraints=[];rhs=[]
            def add(r,h,peak=0.,debt=0.):
                constraints.append(csr_matrix(np.r_[r,peak,debt][None,:]));rhs.append(float(h))
            for tag,r in scalar_guards:
                size=np.linalg.norm(r)
                if size>0:add(-r/size,0.)
            for k in pairs:
                if not k['movable_pair']:continue
                a=area_ratio if k['movable_source'] else 1.
                add(-(k['w']@k['jw']),k['w']@k['w']-a)
                add(-k['jl'],1.-cfg['minimum_relative_chord'])
                for sign in (-1,1):
                    add(sign*k['jb']/k['old']-a*k['jl'],a-sign*k['b']/k['old'],debt=-1.)
            prepared=[]
            for m in marks:
                predicted=m['W']+m['wj']@anchor
                nn=(predicted/np.linalg.norm(predicted) if anchor_sign and np.linalg.norm(predicted)>1.e-10 else area_normal(m,u,tilt))
                a=area_ratio*np.linalg.norm(m['W'])
                add(-(nn@m['wj']),nn@m['W']-a)
                cap=max(1.,tau*m['k0'])*factor
                da=m['g']@anchor
                Ganchor=m['G']-np.outer(da,da)
                ba=m['B'].T@u+da
                janchor=np.einsum('i,jn->ijn',ba,m['g'])+np.einsum('j,in->ijn',ba,m['g'])
                for sign in (-1,1):
                    h0=sign*tau*m['h']/cap-a*Ganchor
                    jh=sign*tau*m['hj']/cap-a*janchor
                    prepared.append((h0,jh))
            x=zero.copy();peak=old_stretch-1.;debt=0.;log=[];best=None
            for cut in range(cfg['scalar_cut_rounds']):
                count=0
                for g,B,floor in zip(data,shapes,floors,strict=True):
                    arm=g['arm'];seg=slice(arm*M,(arm+1)*M)
                    Z=np.stack((g['Zs']@x[seg],g['Zp']@x[seg]),axis=-1)
                    Bx=B+u[None,:,None]*Z[:,None,:]
                    U,S,Vh=np.linalg.svd(Bx,full_matrices=False)
                    if cut==0:
                        G=B.transpose(0,2,1)@B
                    else:
                        q=B.transpose(0,2,1)@Bx;G=q+q.transpose(0,2,1)-B.transpose(0,2,1)@B
                    e,V=np.linalg.eigh(G)
                    for mode,defect in ((0,S[:,0]-1-peak),(1,floor**2-e[:,0])):
                        for idx in np.argsort(-defect,kind='stable')[:cfg['scalar_metric_cuts']]:
                            if cut and defect[idx]<=cfg['finite_tolerance']:break
                            v=Vh[idx,0] if mode==0 else V[idx,:,0]
                            z=g['Zs'][idx]*v[0]+g['Zp'][idx]*v[1]
                            r=zero.copy()
                            if mode==0:
                                lead=U[idx,:,0];r[seg]=(lead@u)*z
                                add(r,1.-lead@B[idx]@v,peak=-1.)
                            else:
                                b=B[idx]@v;r[seg]=-2*(u@b)*z
                                add(r,b@b-floor**2)
                            count+=1
                # Encourage a positive metric floor at the actual narrow singular channels.
                # The hard global lower envelope remains a separate inequality.
                for g,B,s0 in zip(data,shapes,diag,strict=True):
                    arm=g['arm'];seg=slice(arm*M,(arm+1)*M)
                    chosen=np.argsort(s0[:,1],kind='stable')[:cfg['scalar_metric_cuts']]
                    for idx in chosen:
                        if s0[idx,1]>=cfg['target_small_stretch']:continue
                        oldT=B[idx];Z=np.stack([g['Zs'][idx],g['Zp'][idx]])
                        q=Z@x[seg];A=oldT+np.outer(u,q)
                        anchorT=oldT+np.outer(u,Z@anchor[seg])
                        Maff=anchorT.T@A+A.T@anchorT-anchorT.T@anchorT
                        ev,V=np.linalg.eigh(Maff);w=V[:,0];goal=cfg['target_small_stretch']**2
                        if cut and goal-ev[0]<=debt*goal+cfg['finite_tolerance']:continue
                        base_t=oldT@w;scale=anchorT@w;vec=zero.copy()
                        vec[seg]=-2*(u@scale)*(w@Z)/goal
                        add(vec,(2*(scale@base_t)-scale@scale)/goal-1.,debt=-1.);count+=1
                for H,J in prepared:
                    w,V=np.linalg.eigh(H+J@x)
                    if cut and w[-1]<=debt+cfg['finite_tolerance']:continue
                    v=V[:,-1];r=np.einsum('a,b,abn->n',v,v,J)
                    add(r,-v@H@v,debt=-1.);count+=1
                if not count:break
                A=vstack(constraints,format='csr');I=eye(dim,format='csr');N=csr_matrix((dim,2))
                A=vstack((hstack((A,csr_matrix((len(rhs),dim)))),hstack((I,N,-I)),hstack((-I,N,-I))),format='csr')
                trust=cfg['scalar_trust'];box=cfg['coefficient_box'];cv=current.reshape(dim,3)
                bounds=[];feasible=True
                for c in cv:
                    l,r=-trust,trust
                    for k in range(3):
                        if abs(u[k])<1.e-14:continue
                        lo,hi=sorted(((-box-c[k])/u[k],(box-c[k])/u[k]))
                        l=max(l,lo);r=min(r,hi)
                    if l>r:feasible=False;break
                    bounds.append((l,r))
                if not feasible:break
                bounds+= [(0.,np.sqrt(1.+old['max_strain']*1.001)-1.),(0.,None)]+[(0.,trust)]*dim
                objective=np.r_[np.zeros(dim),cfg['scalar_metric_weight'],1.,np.full(dim,cfg['l1_regularization'])]
                lp=linprog(objective,A_ub=A,b_ub=np.r_[rhs,np.zeros(2*dim)],bounds=bounds,method='highs')
                log.append(dict(iteration=cut,new_cuts=count,status=lp.status,message=lp.message))
                if not lp.success:break
                x=lp.x[:dim];peak=lp.x[dim];debt=lp.x[dim+1]
                log[-1].update(upper_slack=peak,finite_cone_slack=debt)
                for step in cfg['scalar_screen_fractions']:
                    h=step*x;d=(h[:,None]*u).ravel()
                    measured=evaluate(data,frames,d,tau)
                    if not measured['regular'] or not np.any(d) or measured['max_strain']>1.001*old['max_strain']:continue
                    direct=[];small_chord=False
                    for k in pairs:
                        if not k['movable_pair']:continue
                        area=np.linalg.norm(k['w']+k['jw']@h)
                        # L(f) is the actual affine squared-chord lower bound in units of the preceding squared chord.
                        chord=1.+k['jl']@h
                        if area<=0 or chord<=0:small_chord=True;break
                        direct.append(abs(k['b']+k['jb']@h)/(area*chord*k['old']))
                    if small_chord:continue
                    chosen_area=[]
                    for m in marks:
                        w0=m['W']+m['wj']@anchor
                        nn=(w0/np.linalg.norm(w0) if anchor_sign and np.linalg.norm(w0)>1.e-10 else area_normal(m,u,tilt))
                        chosen_area.append(nn@(m['W']+m['wj']@h))
                    matrix_excess=max(np.linalg.eigvalsh(H+J@h)[-1] for H,J in prepared)
                    score=(max(measured['max_ratio'],max(direct,default=0.)),measured['max_strain'],matrix_excess)
                    if best is None or score<best[0]:
                        best=(score,d.copy(),dict(actual_at_selected=measured,axis=u.tolist(),profile=profile,
                                              alpha=step,minimum_area_support=float(min(chosen_area)),
                                              anchor_fraction_sign=anchor_sign,anchor_max_coefficient=float(np.max(abs(anchor))),
                                              actual_lmi_excess=float(matrix_excess),normalized_ball_upper=float(max(direct,default=0.))))
            reports.append(dict(axis=u.tolist(),profile=profile,pointwise_best_possible_strain_lower=limits,LP=log,selected=None if best is None else best[2]))
            if best is not None:retained.append(best)
    retained.sort(key=lambda x:x[0])
    unique=[];directions_chosen=set()
    for score,d,detail in retained:
        axis=tuple(detail['axis'])
        if axis in directions_chosen:continue
        directions_chosen.add(axis);unique.append((score,d,detail))
    return unique[:cfg['full_scalar_directions']],reports
