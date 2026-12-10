# Original finite-angle calculations on the R1570 active annulus

The [closed first-field proof](../results/R1570-three-nonplanar-annuli-transmit-a-pure-axial-rotation-on-a-thick-sphere.md) uses three annuli to produce an exact infinitesimal axial rotation of the upper disk. These computations test a single real horizontal-axis component with its two rigid collars. The three completed inputs are stored by their [literal source](../scripts/r1570/active_hinge.py), fixed settings and original output digests.

The [original workflow](https://github.com/Rogerhu12/math-research-public/blob/c0f655c21f0673643984910dbe9714551f0c8064/.github/workflows/larger-6b811939-three-hinge-compatibility.yml) pins the 10866-byte source to Git 69cea148f6fd8ed0dcaab213110f56812f4448d8. Run it under Python 3.12, NumPy 2.2.6 and SciPy 1.15.3 with one numerical thread and SCIENCE_INPUT set to the selected label. All three jobs of [run 48508663702](https://github.com/Rogerhu12/math-research-public/actions/runs/48508663702) pulled c0f655c21f0673643984910dbe9714551f0c8064 and checked the three governing READMEs on 2026-12-10. In table order their reads were 08:51:50Z, 08:51:52Z and 08:51:51Z.

|Input|Graph scale, angular order|Job|Original artifact|JSON bytes|SHA-256 of hinge-return.json|
|---|---|---:|---:|---:|---|
|low-curvature|.00032, 4|149020970133|16384613762|42569|159983d703ea79eefcb9b95210db1982f5e163d3f737eba7c00bcf852d811196|
|more-curvature|.0012, 4|149020971147|16385438460|43059|6efc7a6412ba8501f8ef35fed3301682592a65c5bedd5755493185cb92d172a9|
|expanded|.0012, 6|149020970582|16384752890|58406|339a63cc98c82951a7deabf9b27f6293fd214cb1852746a145ebac4ae552de82|

All jobs used radii 1.045 and 1.175, the same explicit polynomial W and normalized flat density in the proof. Integrals of the actual first field used 24000 radial subdivisions with endpoint clustering. The analytic derivative of the horizontal displacement was checked against the angular derivative of its integrated position. In all three original executions the maximum absolute first metric check was below 3e-9, that position derivative discrepancy below 3e-7 and the inner rigid-field mismatch below 3e-8. On the unperturbed normalized metric all three first Gram rows vanish analytically.

The first linear solve includes the complete forcing 2 dV-transpose dV, both prescribed collar accelerations, and two free components of relative rigid translation. It retains every coefficient and the held unresolved forcing in the original return. Each job then continued its own constrained fit through angles .0001, .001, .01, .06, .20, .55 and 1 radian, using the exact finite rotation at the inner rim, stationary outer rim and spline controls vanishing through the two-jets. The two right translations were free. Each step used at most 22 evaluations. The held grids have 40 and 60 angular nodes and independently placed radial nodes, including nodes across the narrow flat-density peaks. The three rows below give the largest relative Gram error on each held grid.

|Input|At .0001 radian, 40 / 60|At 1 radian, 40 / 60|
|---|---:|---:|
|low-curvature|.0246389 / .0246394|2.34361e13 / 2.34376e13|
|more-curvature|.00412226 / .00416239|8.28218e11 / 8.28210e11|
|expanded|.00526725 / .00528188|1.22425e13 / 1.23476e13|

Even at the first nonzero angle the largest absolute sampled principal curvature on the first held grid was respectively 1952.9, 1200.9 and 1156.1. The high angular order did not repair the continuation. The finite optimizer initialized at its linear forced acceleration with a normalized-angle warm start; all subsequent fits diverged well before the macroscopic angle. These diagnostics concern the three specified approximation spaces and starts. The analytic full first field survives. Existence of a finite path on any one fixed graph metric, and its continuation through all three physical annuli on the closed sphere, remain open. The proof's quantitative whole initial geometry concerns sufficiently small fixed perturbations. These numerical graph scales have no separate whole-sphere certificate.
