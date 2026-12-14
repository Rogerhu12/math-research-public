"""Generalized metric eigenvalues on the actual moving-dwell surface and its own initial surface."""
import numpy as np

import actual_extreme_gram_response as original
import null_moment_straight_interval_torus as field


class Selected(original.Selected):
    def tiles(self):
        return original.selected_tiles(field, self)

    def two_word_response(self):
        self.tiles()
        cols=self.cur.derivatives()[-2:,self.ri[0],self.qi[0]]
        Fl,Fq=self.j[0,1:3]
        value_lq=cols[:,1]@Fq+cols[:,2]@Fl
        slope_lq=cols[:,0]@Fl
        value_qq=2*cols[:,2]@Fq
        slope_qq=2*cols[:,0]@Fq
        jac=np.stack((np.r_[value_lq,slope_lq],np.r_[value_qq,slope_qq]))
        return dict(physical_lq_qq_by_word1_word4_value_then_slope=jac.tolist(),
                    singular_values=np.linalg.svd(jac,compute_uv=False).tolist(),
                    slope_only_singular_values=np.linalg.svd(jac[:,2:],compute_uv=False).tolist(),
                    scope="Physical material components at the selected site, per unit raw word value or first angular derivative, with old coefficients fixed. Both optional-word derivatives vanish on the true phase-zero field.")


class ValidationMetric(original.ValidationMetric):
    def __init__(self,w,sp):
        super().__init__(w,sp)
        self.addresses=sp["additional_actual_material_sites"]
        self.times=np.unique(np.r_[self.times,[r["phase"] for r in self.addresses]])
        self.q=np.unique(np.r_[self.q,[r["psi"] for r in self.addresses]])
        for side in (0,1):
            sites=[r["upper_to_lower_arclength"] for r in self.addresses if r["side"]==side]
            self.l[side]=np.unique(np.r_[self.l[side],sites])

    def jets(self,side,t,z):
        return original.material_jets(field, self, side, t, z)

    def prepare(self,z):
        return original.prepare_extreme_gram(Selected, original, self, z)

    def facts(self):
        info=super().facts()
        responses=[]
        for side in range(2):
            i=max((i for i,r in enumerate(self.rows) if r["side"]==side),key=lambda i:abs(self.rows[i]["signed_branch"]))
            row=self.rows[i]
            result={key:row[key] for key in ("side","phase","physical_l","psi","signed_branch")}
            try:
                result.update(self.groups[i][1].two_word_response())
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                result["error"]=dict(type=type(err).__name__,message=str(err))
            responses.append(result)
        info["two_word_response_at_each_lip_true_validation_extreme"]=responses
        return info
