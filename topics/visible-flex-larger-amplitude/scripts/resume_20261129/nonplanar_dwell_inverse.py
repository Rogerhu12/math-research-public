"""Train all original residuals using the R932 physical position on every tile."""
import numpy as np
import nonplanar_dwell_torus as field
import continuous_dwell_rotating_inverse as original
from continuous_dwell_lip_system import control,stencil
rotation=original.rotation


class Problem(original.Problem):
    def __init__(self, world, sp):
        return original.shared_problem_init(control, field, original, stencil, self, world, sp)

    def response(self,z,c,ref,cref):
        r=self.prepare_joint(z,c,ref,cref)
        grad,_=self.split(self.joint_adj(2*r))
        return dict(objective=float(r@r),original_word_gradient_norm=float(np.linalg.norm(grad[:,:-field.extra(self.sp)])),
                    nonplanar_word_gradient_norm=float(np.linalg.norm(grad[:,-field.extra(self.sp):])),
                    by_lip_and_turn=np.linalg.norm(grad[:,-field.extra(self.sp):].reshape(2,5,-1),axis=-1).tolist())

    def optimize(self,z,c):
        initial_z=z.copy()
        initial_c=c.copy()
        def observed_gradient(x,y):
            try:
                return self.response(x,y,initial_z,initial_c)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                return dict(error=dict(type=type(e).__name__,message=str(e)))
        before=observed_gradient(z,c)
        z,c,report=super().optimize(z,c)
        after=observed_gradient(z,c)
        change=z-initial_z
        report["physical_shape_response"]=dict(first=before,last=after,
            original_word_change_by_lip=np.linalg.norm(change[:,:-field.extra(self.sp)].reshape(2,-1),axis=1).tolist(),
            nonplanar_word_change_by_lip_and_turn=np.linalg.norm(change[:,-field.extra(self.sp):].reshape(2,5,-1),axis=-1).tolist(),
            accepted_steps=sum(row["accepted"]>0 for row in report["iterations"]),
            completed_iterations=len(report["iterations"]))
        return z,c,report
