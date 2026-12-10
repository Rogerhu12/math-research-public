# Eliminate the two radial moments and the pole law in the actual three-layer physical cap

Run 48599851468; [implementation](../scripts/r940_continue_the_complete_six_jet_cap_on_the_controlled_waist_with_two_exact_moments_and_the_pole_law.py) and [inputs](../computations/20261210-full-cap-on-the-controlled-waist-with-an-exact-pole.json) on the [first upstream-controlled 4096 mouth](2026-12-10-changing-the-actual-waist-and-both-waves-together-recovers-most-of-the-polar-height-area-gap.md), not the two later shapes. In the beta density of order 26 solve the three independent linear equations on the weights at every trial: sum $1+q$, moment $q+J/L$ and first coefficient $c_xc_y/(2b_0L^2)$. Independent null directions plus actual length, pole height and two pole curvatures remain active, as do all three previous Cartesian layers. The radial order here denotes the density only. Independently evaluate 130665 sites including internal knots from the retained layers.

|steps|trained spectral peak|independent|trained focal ratio|independent|independent radius|
|---:|---:|---:|---:|---:|---:|
|28|.118693|.120630|1.09963|1.50051|1.479411|
|+43|.122856|.123619|1.01374|1.28874|1.478379|

Normalized pole determinant residual below 5e−17. Input angular derivative discrepancy 8.86e−7, symmetry projection 7.11e−15. On the last mesh the independent spectral peak is near (.920352,.191168); the independent focal peak is near (.250029,.557932). The outer collar soft constraint still reaches −.019142 and the target has an interior negative region. None of these are a certificate for an actual cap. The training and independent focal difference motivates using a single coherent angular basis fitted on the new data and training at all knots. Archive 16432441791, satisfied-pole-on-controlled-1.npz SHA256 a7552420b6bc859bcd78fe791948361fa251b45b16134cfa12b5bee497b3ac59.
