"""Follow one connected branch from the measured negative force on the .00285 mm wall."""
import fold_a90_h00218_connected_fixed_wall_root_4f20805d as core
import fold_a45_h00285_connected_root_inputs_4f20805d as inputs

section, branch = inputs.section, inputs.branch

def main():
    solver=branch.bound(core.make_section_solver,section=section,branch=branch)
    travel=branch.bound(core.travel,inputs=inputs,section=section)
    run=branch.bound(core.run,__file__=__file__,inputs=inputs,section=section,branch=branch,
                     make_section_solver=solver,travel=travel)
    branch.bound(branch.main,__file__=__file__,run=run)()

if __name__=='__main__':
    main()
