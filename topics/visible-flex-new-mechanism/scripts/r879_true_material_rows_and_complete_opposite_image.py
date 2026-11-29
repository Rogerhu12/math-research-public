"""New harmonic target with both original worlds, all fixed material labels and closed image tests."""
from types import SimpleNamespace
import numpy as np
from r851_native_paid_book import aid
from r851_marked_closed_shell import sample,T
from r855_true_opposite_triangle_witness import nearest_triangle
from r864_complete_physical_harmonic_shell_rows import Model as OriginalModel
from r864_actual_fixed_label_inverse_and_six import meridian_preimages,material_jet
from r879_true_conformal_material_reference import material_box
from r879_same_stiffness_new_radial_harmonic_load import solve,response


class Model(OriginalModel):
    def __init__(self,book,world,coef,q0,opt,level,ref,law,parent):
        super().__init__(book,world,coef,q0,opt,level,ref)
        self.law=law;self.parent=parent

    def solution(self,q):
        key=aid(q)['sha256']
        if key not in self.cached:
            self.cached={key:solve(self.book,self.world,self.space,q,self.quad,self.level,self.parent)}
        return self.cached[key][:3]

    def derivative(self,q,cols):
        key=aid(q)['sha256'];token,nodes,sol=self.solution(q)
        return response(self.book,self.world,self.parent,q,cols,token,nodes,sol,self.cached[key][3])

    def geometry(self,q):
        state=super().geometry(q)
        def measure():
            # The opposite raw mesh uses the actual opposite angular ordering of the
            # rotating shoulder, a newly joined side and the original fixed bottom marks.
            # Every face is tested, including mixed triangles incident to either true seam.
            P,N,K,L,F=sample(SimpleNamespace(t=self.gt,s=self.gs),dict(Y=state['six']),
                             self.level['rim_order'],phase=np.pi/2)
            witness=np.array([T-T**3/3,0.,T*T])
            lower,upper,face,bary,lo_face,thin=nearest_triangle(witness,P,F)
            return dict(point=witness.tolist(),lower=lower,upper=upper,lower_face=lo_face,upper_face=face,
                        upper_barycentric=bary,thin_faces=thin,vertices=len(P),faces=len(F),
                        opposite_points=aid(P),connectivity=aid(F),
                        physical_ordered_mixed_signs=state['report']['both_signs_bad'])
        rep=dict(state['report'])
        cover=self.book.unit('R879_opposite_actual_all_triangles_on_every_central_and_closed_patch',state['key'],measure)
        rep['complete_opposite_PL_witness']=cover
        rep['sampled_physical_pass']=bool(rep['sampled_physical_pass'] and
                         cover['lower']>=.3*rep['diameter_at_sampled_material_all_phases'])
        return dict(state,report=rep)

    def labels(self,q,cols,k,scale,times,phi):
        token,_,sol=self.solution(q);dc=self.derivative(q,cols);c=sol['c'];records=[]
        t=np.asarray(times,float)
        source=np.asarray([material_box(self.book,self.law,float(z),float(z)) for z in t])
        metric=np.mean(source,axis=2)
        key=token+[int(k),float(scale),aid(t)]
        for angle in phi:
            line_key=key+[float(angle)]
            coords,proof=self.book.unit('R864_inverted_same_physical_two_coordinate_meridian',line_key,
                    lambda:meridian_preimages(self.space,c,scale,k,t,float(angle)))
            def read():
                rows=[]
                for r,pair,target in zip(t,coords,metric,strict=True):
                    args=(self.space,self.world,q,c,dc,k,scale,float(r),float(angle),pair,cols,*target)
                    data=material_jet(*args)
                    if cols and (self.world.at_physical_knot(pair[0]) or np.any(pair[0]==self.ref['t'][1:-1])
                                 or np.any(pair[0]==self.breaks[1:-1])):
                        data['other_spatial_and_coordinate_six_columns']=material_jet(*args,side='left')['six_columns']
                    rows.append(data)
                return rows
            rr=self.book.unit('R864_complete_material_six_and_Gram_on_fixed_original_world_labels',
                              line_key+[list(cols)],read);records.append((rr,proof))
        body=np.transpose(np.asarray([[m['six'] for m in rr] for rr,_ in records]),(2,1,0,3))
        values=np.asarray([[m['gram'] for m in rr] for rr,_ in records])
        d=np.asarray([[m['gram_columns'] for m in rr] for rr,_ in records])
        eta=np.asarray([[m['eta'] for m in rr] for rr,_ in records])
        i,j=np.unravel_index(np.argmax(eta),eta.shape)
        rep=dict(worst_eta=float(eta[i,j]),rms=float(np.linalg.norm(values)/np.sqrt(values.size)),
                 worst_t=float(t[j]),worst_phi=float(phi[i]),
                 max_actual_inverse_residual=max(v[1]['residual'] for rr,steps in records for v in steps),
                 actual_hard_rim_positions=[aid(body[0,0]),aid(body[0,-1])])
        # For a fixed actual first fundamental form and every true diagonal target
        # at this mark, Loewner order bounds both generalized eigenvalues by
        # using the two diagonal corners. Preserve the original midpoint read.
        scaled=[]
        for end in (0,1):
            yy=np.stack((body[1]/source[:,0,end,None,None],
                         body[2]/source[:,1,end,None,None]),axis=-2)
            scaled.append(np.linalg.eigvalsh(yy@np.swapaxes(yy,-1,-2)))
        upper=np.maximum(abs(scaled[1][:,:,0]-1),abs(scaled[0][:,:,1]-1))
        iu,ju=np.unravel_index(np.argmax(upper),upper.shape)
        rep.update(midpoint_eta=rep['worst_eta'],midpoint_worst_t=rep['worst_t'],midpoint_worst_phi=rep['worst_phi'],
            worst_eta=float(upper[iu,ju]),worst_t=float(t[iu]),worst_phi=float(phi[ju]),
            sampled_true_target_eta_envelope=upper.tolist(),source_m_D_bounds=source.tolist())
        return values.reshape(-1),d.reshape(values.size,len(cols)),rep,body


