"""Simultaneously fit both clocks of the spatial rotations and translations, with actual finite surface rereads."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from r940b_joint_whole_surface_dual_quaternion_translations_and_finite_cartesian_geometry_steps import solve_upper
from r940b_change_every_local_pose_rotation_and_translation_in_one_global_dual_quaternion_sphere import apply
from r940b_fixed_initial_sphere_and_full_two_jets_from_polynomial_material_weights import select_frame
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940b_integrable_whole_sphere_cartesian_fields_from_finite_width_asymptotic_normal_requests import FiniteCones,OrderedBallCones
from r940_two_direction_material_contractions_and_both_moving_spatial_endpoints import MaterialSupport
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


@measured('B0_joint_true_rotations_intermediate_and_terminal_pose_translations_and_all_cartesian_columns_of_the_fourteen_bone_surface')
def steps(bank,model,S,reference,h,stable,times,pairs,loads,wide_positions,prime):
    D=bank.D;W=bank.bank.field(S);F=model.field(S)
    n=12*bank.count+3*model.count;N=np.zeros((n,n));rhs=np.zeros(n);goal=np.zeros(n)
    raw=[];statistics=[]
    for t,yy in zip(times,stable,strict=True):
        z,J=apply(bank,model,yy,W,F,t,prime,derivative=True)
        if not t:continue
        dA,dH,L,W2,G,eta,k=select_frame(z,reference,h,D)
        E,K,P,_,_=spectra(z,h)
        err=np.max(np.abs(E),axis=1);bend=.1*D*np.max(abs(K),axis=1)
        wt=np.sqrt((.35+np.minimum(2.,err)+3.*np.minimum(2.5,np.maximum(bend-.79,0.)))/len(z))
        U=np.einsum('nai,nick->nack',L,J[:,1:3])
        V=np.einsum('nai,nick->nack',W2,J[:,3:]-np.einsum('nai,nick->nack',G,J[:,1:3]))
        for derivative,target,gain in ((U,dA,1.),(V,dH,.057*D)):
            M=(derivative*(gain*wt)[:,None,None,None]).reshape(-1,n)
            right=(target*(gain*wt)[:,None,None]).ravel()
            N+=M.T@M;rhs+=M.T@right
        raw.append((z,J,L,P))
        statistics.append((float(t),eta,k))
        if t==1.:
            J1=J[:,0];Y1=z[:,0]
            goal=np.einsum('nik,ni->k',J1,wide_positions-Y1)/(len(z)*D*D)
    diag=np.maximum(np.sqrt(np.diag(N)),.015);fac=cho_factor(N/diag[:,None]/diag[None,:]+.035**2*np.eye(n),lower=True)
    def invert(v):return cho_solve(fac,v/diag)/diag
    origin=np.zeros(n);initial=reference[:,0];zeroJ=np.zeros_like(J1)
    material=[MaterialSupport(w,b,initial,Y1,zeroJ,J1) for b,w in loads]
    pairs=np.asarray(pairs,int).reshape(-1,2)
    directions=[invert(rhs),invert(goal)]
    directions.extend(invert(q.value(origin)[1]/D) for q in material)
    maxima={}
    for z,J,L,P in raw:
        # The supports are evaluated on all retained training sites. Only reduced directions are stored.
        con=FiniteCones(z,J,L,P,.1*D)
        vals=list(con.maxima(origin));pair=OrderedBallCones(z,J,pairs,D).maximum(origin)
        if pair is not None:vals.append(pair)
        for g,v,a in vals:
            if g not in maxima or v>maxima[g][0]:maxima[g]=(v,a)
    directions.extend(invert(-a) for _,a in maxima.values())
    good=[v/(np.max(abs(v))+1.e-30) for v in directions if np.max(abs(v))>1.e-12]
    if not good:return [],dict(current=statistics,rank=0)
    basis,s,_=np.linalg.svd(np.stack(good,axis=1),full_matrices=False)
    r=int(np.count_nonzero(s>1.e-9*s[0]));basis=basis[:,:r]
    basis/=np.maximum(1.e-13,np.max(abs(basis),axis=0))
    caps=[]
    for z,J,L,P in raw:
        V=J@basis
        caps.append((FiniteCones(z,V,L,P,.1*D),OrderedBallCones(z,V,pairs,D)))
    targets=[MaterialSupport(w,b,initial,Y1,zeroJ@basis,J1@basis) for b,w in loads]
    offers=[];logs=[]
    for i,load in enumerate(targets):
        val,_=load.value(np.zeros(r))
        for branch,ask,trust,weight in [('repair',max(0.,val/D),.22,(1.,3.,2.,1.)),
                 ('transport',max(.3,val/D),.62,(1.,2.,1.5,6.))]:
            p,trace=solve_upper(caps,load,D,r,ask,trust,np.array(weight))
            logs.append(dict(branch=branch,load=i,target=ask,cuts=trace))
            if np.any(p):offers.append((branch+str(i),basis@p))
    joint=invert(rhs)
    if np.max(abs(joint))>0.:offers.append(('free',joint/max(1.,np.max(abs(joint)))))
    return offers,dict(rank=r,directions_singular=s,current=statistics,affine_tangent_surface_models=logs,full_scalar_coefficients=n)
