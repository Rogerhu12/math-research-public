"""Actual Cartesian shape stresses, whole-lip response rows and their measured finite right inverses."""
import numpy as np

def selections(state):
    pieces={};off=0
    for mu,_,_,E in state.packets:
        pieces[mu]=(off,len(E));off+=E.size
    m=len(state.mass_response)
    picks=[("physical_area",len(state.response)-1),
           ("zero_screen_mixed_first",pieces[0.][0]+1),
           ("positive_screened_mean",pieces[1.][0]),
           ("harmonic_product_mixed",off+2),
           ("harmonic_product_first_cosine_square",off+m+1)]
    return picks

def forces(state,index,j):
    test=np.zeros_like(state.response);test[index]=1.
    force=state.transpose(test)
    # force is the exact finite Cartesian shape differential. Reconstruct the
    # coefficient cotangent and its continuous normal-stress interpretation.
    grid=state.grid;L=state.radial_factor
    df=force[...,1:3,:].reshape(-1,2,3).copy();df[:,0]/=L
    N=df@state.Z.transpose(0,2,1)@state.inv/(2*grid.w[:,None,None])
    normal=np.cross(state.Z[:,0],state.Z[:,1])/state.vol[:,None]
    B=np.stack((L*L*j[...,3,:],L*j[...,4,:],j[...,5,:]),axis=-2).reshape(-1,3,3)
    II=np.einsum("nac,nc->na",B,normal)
    k=-2*(N[:,0,0]*II[:,0]+(N[:,0,1]+N[:,1,0])*II[:,1]+N[:,1,1]*II[:,2])
    physical=(grid.w*k)[:,None]*normal
    normal_force=np.zeros_like(j);normal_force[...,0,:]=physical.reshape(j.shape[:-2]+(3,))
    return force,normal_force,k

def collection(problem,coefficients):
    rows=[];normal_rows=[];rhs=[];phase_rows=[];extrema=[]
    for it,t in enumerate(problem.ts):
        if it==0:continue
        for side,st in enumerate(problem.states[it]):
            tile=problem.tiles[it][side];zero=problem.states[0][side]
            local=[];normal_local=[];fields=[];summ=[]
            for name,slot in selections(st):
                f,n,k=forces(st,slot,problem.js[it][side])
                row=np.zeros_like(coefficients);row[side]=tile.adj(f)
                other=np.zeros_like(coefficients);other[side]=tile.adj(n)
                # At zero the entire graph word and all its material jets
                # vanish, exactly. Its coefficient derivative there is zero.
                rows.append(row.ravel());normal_rows.append(other.ravel())
                rhs.append(st.response[slot]-zero.response[slot])
                local.append(row[side].ravel());normal_local.append(other[side].ravel())
                fields.append(k)
                summ.append(dict(name=name,physical_response_difference=float(rhs[-1]),
                    exact_finite_Cartesian_row_norm=float(np.linalg.norm(row)),
                    finite_weak_normal_row_difference=float(np.linalg.norm(row-other)),
                    sampled_normal_kernel_peak=float(np.max(abs(k)))))
            D=np.asarray(local);N=np.asarray(normal_local);F=np.asarray(fields)
            v=tile.radial[0][:,0]
            weight=st.grid.w*np.repeat(v,len(tile.angular[0]))
            vals=np.linalg.eigvalsh((F*weight[None,:])@F.T)
            phase_rows.append(dict(phase=float(t),side=side,linear_rows=summ,
                 smallest_Cartesian_row_singular=float(np.linalg.svd(D,compute_uv=False)[-1]),
                 smallest_integrated_normal_modal_singular=float(np.linalg.svd(N,compute_uv=False)[-1]),
                 smallest_sampled_normal_kernel_Gram_eigenvalue=float(vals[0])))
    D=np.asarray(rows);N=np.asarray(normal_rows);y=np.asarray(rhs);gram=D@D.T
    ev=np.linalg.eigvalsh(gram);largest=max(float(ev[-1]),0.)**.5
    threshold=max(D.shape)*np.finfo(float).eps*max(largest,1.)
    # A direct SVD avoids losing small singular values to the squared condition number.
    gram_s=np.linalg.svd(D,compute_uv=False)
    rank=int(np.sum(gram_s>threshold));small=float(gram_s[-1]);full=rank==len(rows)
    return D,y,dict(rows=len(y),physical_Cartesian_coefficients=D.shape[1],returned_rays=phase_rows,
         numerical_rank=rank,rank_cutoff=float(threshold),minimum_actual_Cartesian_singular=small,
         maximum_actual_Cartesian_singular=largest,full_finite_row_rank=full,
         finite_Euclidean_right_inverse_norm=1/small if full else None,
         complete_normal_to_Cartesian_row_difference=float(np.linalg.norm(D-N)),
         selected_response_l2=float(np.linalg.norm(y)),selected_response_sup=float(np.max(abs(y))),
         continuum_rank_and_residual_bound=None,
         note="The reported Cartesian Jacobian differentiates the actual finite response system. The separate normal-stress integral uses physical II and is a continuum interpretation evaluated on finite quadrature. The all-phase contraction requires its own uniform certified bounds.")

def calibrate(problem,z,c,sp):
    initial=z.copy();ambient=c.copy();history=[]
    whole=problem.prepare_joint(z,c,initial,ambient)
    for it in range(sp["physical_kernel_iterations"]):
        D,r,record=collection(problem,z);cost=float(whole@whole)
        delta=-D.T@np.linalg.solve(D@D.T+sp["physical_kernel_damping"]**2*np.eye(len(r)),r)
        amp=min(1.,sp["physical_kernel_step"]/max(float(np.linalg.norm(delta)),1.e-30))
        trial_records=[];accepted=0.
        for _ in range(sp["line_search"]):
            zz=z+amp*delta.reshape(z.shape)
            try:
                test=problem.prepare_joint(zz,c,initial,ambient);new=[]
                for itp in range(1,len(problem.ts)):
                    for i,st in enumerate(problem.states[itp]):
                        original=problem.states[0][i]
                        new.extend(st.response[j]-original.response[j] for _,j in selections(st))
                new=np.asarray(new);total=float(test@test)
                trial_records.append(dict(scale=float(amp),selected=float(new@new),whole=total))
                if new@new<r@r and total<=(1+sp["physical_kernel_total_budget_fraction"])*cost:
                    z=zz;whole=test;accepted=amp;break
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                trial_records.append(dict(scale=float(amp),failure=dict(type=type(exc).__name__,message=str(exc))))
            amp*=.5
        if not accepted:whole=problem.prepare_joint(z,c,initial,ambient)
        history.append(dict(iteration=it,initial_operator=record,accepted_scale=float(accepted),
                            prior_whole_cost=cost,trials=trial_records))
    _,_,after=collection(problem,z)
    return z,c,dict(refinement=history,final_actual_operator=after,actual_whole_objective=float(whole@whole))
