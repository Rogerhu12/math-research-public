"""Combine the true tangential force, trace and explicit physical constraints on both returned C grids."""
import numpy as np
from scipy.optimize import linprog
from r940c_minimax_at_the_true_curvature_and_ordered_shoulder_partner_with_two_alignment_components import rows
from r940c_the_actual_fixed_metric_laplacian_and_quadratic_hopf_rows_on_the_whole_sphere import curvature_force,time_basis
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


from r940_sparse_five_material_label_chords_for_two_changing_endpoints import anchor_rows,actual_chord


from r940_joint_endpoint_design_and_squared_chord_growth import changing_pairs,finite_pair_values


class Model:
    @measured('R940C_joint_physical_Gauss_and_reach_rows_with_the_true_quadratic_tangential_force')
    def __init__(self,grids,observations):
        blocks=[];bounds=[];classes=[];self.lines=[];self.stats=[];self.anchors=[];self.pairs=[];self.design=[]
        for d,obs in zip(grids,observations,strict=True):
            q=np.zeros(d.count);G,b,classes0=rows(d,q,obs)
            blocks.append(G);bounds.append(b);classes.append(classes0)
            chord,meta=anchor_rows(d,obs)
            self.anchors.append((d,meta))
            if chord is not None:
                M,u=chord;blocks.append(M);bounds.append(u);classes.append(np.full(len(u),6,dtype=int))
            pair,design=changing_pairs(d,obs);self.pairs.append(pair);self.design.append(design)
            if pair:
                # Only the winning physical pair is needed for this proposal. The exact quadratic is replayed on every trial.
                _,_,f,J,_,_,sign=pair[0];D=obs['D'];goal=max(.03/np.sqrt(6),1.20*abs(f)/D**2)
                blocks.append((-sign*J[None,:])/D**2);bounds.append(np.array([abs(f)/D**2-goal]))
                classes.append(np.array([7],dtype=int))
            phase_rows=[]
            for h in obs['phases']:
                j=h['j'];every=np.linspace(0,d.n-1,min(420,d.n),dtype=int)
                pool=np.unique(np.r_[h['active'],d.hot,every])
                quadr=[]
                for bg in (False,True):
                    val=d.read(pool,j,q,background=bg);pressure=np.linalg.norm(val[:,1:],axis=1)
                    ix=np.unique(np.r_[np.argsort(pressure)[-18:],np.argsort(abs(val[:,0]))[-14:],
                                  np.linspace(0,len(pool)-1,min(len(pool),22),dtype=int)])
                    pick=pool[ix];ids=d.shift(pick,j);y=d.value(d.parts(q),pick,j,False)
                    z=d.columns(pick,j);lap,L,base=d.parts_on_chart(ids,bg)
                    v,H=curvature_force(y,lap,L,z);v-=base
                    # For directions only: the rigorous convolution uses ell(x) at its evaluation point.
                    scale=(np.ones((len(pick),1))/d.ell[ids,None] if bg else np.ones((len(pick),1)))*(
                        np.array([1.,3*np.pi/8,3*np.pi/8]) if bg else np.array([1.,d.old_d/3,d.old_d/3]))
                    vals=v*scale;mats=H*scale[:,:,None]
                    for sign in (-1,1):
                        blocks.append(sign*mats.reshape(-1,d.count));bounds.append(-sign*vals.ravel())
                        classes.append(np.tile(np.array([4,5,5]),len(vals)))
                    self.lines.append((d,pick,j,vals,mats,scale,bg))
                    quadr.append(dict(round=bg,trace_peak=float(np.max(abs(val[:,0]))),
                                      sampled_tangential_force_peak=float(pressure.max()),n=len(pool)))
                phase_rows.append(dict(j=j,charts=quadr))
            self.stats.append(phase_rows)
        A=np.vstack(blocks);b=np.concatenate(bounds);kind=np.concatenate(classes).astype(int)
        if not np.isfinite(A).all() or not np.isfinite(b).all():raise ArithmeticError('nonfinite true full-sphere differential')
        self.scale=np.maximum(np.linalg.norm(A,axis=0)/np.sqrt(len(A)),.01)
        self.A=np.column_stack((A/self.scale,-np.eye(8)[kind]));self.b=b;self.m=A.shape[1]
    @measured('R940C_both_updated_endpoints_of_the_selected_actual_five_material_labels')
    def material_chords(self,q):
        return [dict(five=actual_chord(d,q,m),squared_pairs=finite_pair_values(p,q))
                for (d,m),p in zip(self.anchors,self.pairs,strict=True)]
    @measured('R940C_choose_actual_pressure_and_whole_position_with_curvature_contacts_and_both_alignments')
    def proposals(self):
        out=[]
        for trust,cost in ((.018,(2.,10.,12.,6.,.6,.3,.4,2.)),(.055,(3.,14.,12.,3.,1.2,.55,8.,4.)),
                            (.12,(2.,16.,18.,8.,.25,.24,12.,1.)),(.22,(1.,15.,20.,18.,.4,.12,2.,10.))):
            b=linprog(np.r_[np.zeros(self.m),cost],A_ub=self.A,b_ub=self.b,
                      bounds=[(-trust,trust)]*self.m+[(0.,None)]*8,method='highs')
            if b.success:
                q=b.x[:self.m]/self.scale;out.append((q,dict(trust=trust,slack=b.x[-8:],cost=cost)))
        return out
    @measured('R940C_exact_fourth_order_merit_on_one_real_Cartesian_line_for_trace_and_tangential_force')
    def polynomial(self,direction):
        poly=np.zeros(5);n=0
        for d,pick,j,v,H,scale,bg in self.lines:
            ix=d.shift(pick,j);dv=H@direction
            z=d.B[ix]@np.einsum('ptk,t->pk',d.parts(direction),time_basis(j,d.angles))
            lap,L,_=d.parts_on_chart(ix,bg);q=curvature_force(z,lap,L);q[:,0]+=1.;q*=scale
            poly+=np.array([np.sum(v*v),2*np.sum(v*dv),np.sum(dv*dv)+2*np.sum(v*q),2*np.sum(dv*q),np.sum(q*q)])
            n+=len(pick)
        poly/=n
        if not np.isfinite(poly).all():raise ArithmeticError('nonfinite true force line')
        coef=np.arange(1,5)*poly[1:];roots=[]
        if np.any(coef):
            for z in np.roots(coef[::-1]):
                if abs(z.imag)<1e-8 and .00005<abs(z.real)<=1.25:roots.append(float(z.real))
        return poly,roots
