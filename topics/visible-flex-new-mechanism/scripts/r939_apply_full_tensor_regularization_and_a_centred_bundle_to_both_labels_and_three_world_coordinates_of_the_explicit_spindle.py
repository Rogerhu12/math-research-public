"""Use the common finite nonlinear evaluator after a full-field regularized solve."""
import numpy as np
import r939_move_the_two_labels_and_all_three_world_components_together_on_the_curvature_repaired_spindle_movie as driver
import r939_stabilize_the_five_true_spindle_strain_components_with_all_metric_entries_and_an_extremal_bundle as stable


def choose(X,blocks,plan):
    opts,report=stable.directions(X,blocks,plan)
    tv=stable.five.time_coefficients(0.,plan)
    if abs(tv[0]-1)>1e-12:raise ValueError('initial temporal cardinal is not exclusive at the reference')
    moved=[];final=[]
    for name,old in opts:
        c=old.copy()
        xyz=np.einsum('t,tnk->nk',tv,c[:,:,2:])
        size=float(np.linalg.norm(xyz,axis=1).max())
        h=min(1.,plan['initial_displacement']/max(1e-16,size))
        c[0,:,2:]-=(1-h)*xyz
        moved.append(dict(branch=name,original_initial_bound=size,initial_factor=h))
        final.append((name,c))
    report['initial_cardinal_change']=moved
    return final,report


if __name__=='__main__':
    driver.coupled.step=choose
    driver.main()
