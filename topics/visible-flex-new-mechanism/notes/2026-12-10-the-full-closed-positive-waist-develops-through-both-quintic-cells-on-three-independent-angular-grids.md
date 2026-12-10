# Full circumference, including the sharp tips and both wavefronts

The [whole-waist flux solver](../scripts/r940_propagate_the_two_new_radial_cells_from_every_mark_of_the_positive_closed_waist.py) takes [these inputs](../computations/20261210-whole-waist-first-saddle-the-two-explicit-radial-cells.json), the actual 67-step closed waist, and the [new two-cell metrics](../results/R940-a-sharp-first-arrival-bound-and-a-two-cell-radial-profile-that-clears-the-forced-focus-on-both-retained-circular-arcs.md). In angular material units evolve $W=(Jc,J^2b)$ by
$$
 W_s=\partial_\phi(b,Ja)+(J'a,0),\qquad a=J(b^2-d^2)/W_1.
$$
Use fourth-order centered angular differences with sixth-difference dissipation, classical RK4 in arclength, and evolve all spatial frames without a closure projection. Test the four angular equations separately. All nine evolutions reach depth .26524316157; no sampled .295 focal ratio exceeds .968875. This is not a whole-tube enclosure.

For slope 2.26 the terminal max angular position equation errors on 1024/2048/4096 are 5.4691e-5, 3.9142e-6, 4.3987e-7. The corresponding worst angular frame equation errors are .003728, .0006108, .00006344. At 4096, terminal maximum norm 1.387328, focal .951986, minimum $Jc$ above .19173, frame orthogonality error $4.04\,10^{-13}$. At the weak center $a=-2.654180$ versus rotational extrapolation −2.654454 just after arrival. With slope 1.89 before arrival they agree to $2\,10^{-14}$, and with slope 2.6 after arrival the actual −1.695894 and extrapolated −3.260526 are quite different. Thus the next extension must use the actual circumferential data. The slope 2.26 member whole-first-wave-4096-2.260.npz from artifact 16421089661 has SHA256 4fa52328e6a2c4171666c24c5ffaa742380fa9bad97141efcce250b51ddbd707.
