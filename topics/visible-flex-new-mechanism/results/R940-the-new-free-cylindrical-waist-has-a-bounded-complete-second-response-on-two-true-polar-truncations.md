# The new free cylindrical waist has a bounded complete physical second response on two true polar truncations

This is a new calculation on the [four-sine inverse polar material](R940-an-inverse-designed-polar-height-mode-and-both-horizontal-components-close-on-a-free-cylindrical-waist-with-a-directed-whole-tube.md), not a recalculation of the older inverse inputs 2326/2336 or of the long Morse-filtered cap. The reference already has a directed whole closed normal tube of radius 7/20 and diameter below 2.156281. The finite shapes sampled below are quadratic spatial polynomials, and inherit no tube or exact-metric certificate from that reference.

## Complete physical equations

Use the actual upper profile r=sqrt(1-y^4), h_y=2m, h_r=-w, w=mr/y^3, 0<=y<=1. The exact first field in the cylindrical frame is
\[
 V=A\cos(2\theta)e_r-\tfrac12A\sin(2\theta)e_\theta
       +f\cos(2\theta)e_z,\qquad A_r=wf_r,\quad 3A=w(4f-rf_r).
\]
Both its horizontal components are retained. For F=F_0+qV+q^2W write
\[
 W=(P_0+B\cos4\theta)e_r+C\sin4\theta e_\theta
              +(v_0+v\cos4\theta)e_z .
\]
Expansion of all three Gram entries gives
\[
 D={9A^2\over16r}+{f^2\over r},\quad P_0=-D,\quad C={D-B\over4},
\]
\[
 (v_0)_r={-D_r+5A_r^2/16+f_r^2/4\over w}.
\]
Put a_*=3A_r^2/16+f_r^2/4,
b_*=-3AA_r/4-ff_r and eta=4b_*+rD_r-D+ra_*. The complete forced fourth system is
\[
 v_r={16v-15B/w+\eta/w\over r},\qquad
 B_r={16wv-15B+\eta\over r}-a_* .
\]
These equations impose the rr, rtheta and thetatheta coefficients simultaneously. A height-only fourth solve would not recover W.

At the actual free waist impose v(0)=v_0(0)=0 in y. The radial amplitude B(0) is an unknown output, not a clamped value borrowed from another cap. In the actual y coordinate the homogeneous j-matrix is
\[
 M_j(y)=
 \begin{pmatrix}
 -2j^2y^3/s&2(j^2-1)y^6/(mr^3)\\
 -2j^2m/r&2(j^2-1)y^3/s
 \end{pmatrix}.
\]
The fourth forcing is (-2y^6 eta/(mr^3), -2y^3 eta/s+2y^3 a_*/r).
In particular both height derivatives vanish to the necessary order at the waist; there is no unaccounted external taper.

At a true regular polar cutoff r=r_0 the homogeneous regular height has
v_j=r^j(1+a_j r^2+O(r^4)), where
\[
 c=3(19\pi/20)-21/4,\qquad
 a_j={c\,j(j-1)\over2(j+1)}.
\]
The inhomogeneous fourth boundary used in the floating solve is
\[
 B-w(12-2a_4r_0^2)v/15=\eta/15 .
\]
This is a truncated regular polar expansion. It is not asserted to be the exact boundary of the omitted disk. Its change is checked with two actual radii. The whole polar disk would still need its own rigorous remainder for a certified finite solution.

## Actual run, two completed resolutions and the failed stricter third row

The literal source was
scripts/r940_compute_the_complete_second_response_of_the_free_cylindrical_waist.py,
Git blob e5799716f3a25969a57bee9f0768bb068b7b5b6d. Configuration blob
6afb8331a743b938ac5f671bdcc5909fe3853dc5 fixes the same material and requests all three resolutions. Reference source blob f18d0d005e375490bf1d16809b191d80a9dacf5e is checked in the native receipt.

Native [run 48398233568, job 148640476882](https://github.com/Rogerhu12/math-research-public/actions/runs/48398233568/job/148640476882), trigger b1aa707f6c8b8076ba409c6ef24ada887b328314, actually completed the first two rows. They are not extrapolations from one solve.

| r_0 | requested collocation tolerance | actual BVP nodes | maximum relative collocation residual |
|---|---:|---:|---:|
| .004 | 2e-9 | 3199 | 1.9993095791e-9 |
| .002 | 2e-10 | 7061 | 1.9987850898e-10 |

At 8193 common y points, the fourth height and radial fields differ by at most 1.42663e-12 and 1.84228e-12, respectively. The mean height differs by at most 5.55112e-17. This is a floating consistency audit, not an interval enclosure of the omitted pole or an all-mode inverse.

The third requested row r_0=.001, tolerance 2e-11, exceeded solve_bvp's 160000-node cap before producing a third result. The overall run therefore honestly has status failure. The first two completed rows and their compressed arrays were uploaded by the unconditional artifact step; the failed third row is not silently substituted by either of them. No repeated run of the two completed rows is needed for the following statements.

The actual artifact 16330688411 has 683278 bytes and ZIP SHA256
9aa711d8653dd00260ef5c03b7e60d30ee8ee91469ee0cb6c814a882fb87bf81.
Its first array file has 255798 bytes and SHA256
7f9e542ced177f96b358ea91b59e64401c0d42e7371db73fb3d1f4495ffbdcd5;
the second has 426462 bytes and SHA256
097cc36e6cacac44bdffa566dc482b377f64ec5a227d02540e4174269d223d06.
Source, inputs and compact conclusions are in Git; reproducible arrays remain in the native artifact.

## Measured complete field and finite polynomial price

The finer completed row sampled 5121 actual meridional coordinates and 128 angles. It returned
\[
 \max|V|\simeq .3422320080,\quad
 \max|W|\simeq .9040937807,\quad
 \max|v_0|\simeq .5188864595,\quad
 \max|v|\simeq .2905361123 .
\]
The first maximum occurs near y=.918619, theta=0; the second near y=.932942, theta=pi/4. At the waist A=.0765263347242 and B=.00463219876412. Thus the strongest first-order movement is in the interior cap. The independent fourth rr identity is below 6.59e-15 on the stated punctured sample. This price is radically different from the registered 2.47543e9 second field of the long finite-tail input; changing the actual mother surface has removed that particular large load.

For each q, curvature is computed from the complete spatial first and second derivatives, with the second tangent norm obtained from |F_y cross F_theta|^2/|F_y|^2. This avoids subtracting nearly equal large Gram eigenvalues at the pole. Each diameter column is a sample of the centrally symmetric reflected quadratic object, not a directed whole-surface bound.

| q | sampled relative Gram operator error | sampled max absolute principal curvature | sampled diameter | sampled kappa_max D/10 |
|---:|---:|---:|---:|---:|
| 0 | 2.23e-16 | 2.622393 | 2.114320 | .554458 |
| .001 | 6.33890e-9 | 2.623181 | 2.114319 | .554625 |
| .003 | 1.71557e-7 | 2.624757 | 2.114312 | .554956 |
| .01 | 6.40657e-6 | 2.665240 | 2.114236 | .563495 |
| .03 | .000177038 | 2.882474 | 2.113562 | .609229 |
| .1 | .007083251 | 3.804003 | 2.105900 | .801085 |
| .3 | .256198 | 9.550105 | 2.099638 | 2.005176 |
| 1 | 23.948704 | 217.244445 | 2.217926 | 48.183202 |

The small q errors have the expected cubic leading order of a correctly completed quadratic jet. The larger q rows directly fail the stated polynomial's metric or local curvature requirements. They do not exclude a true nonlinear continuation with further angular modes and a genuinely selected input.

Independent homogeneous integration from the actual waist and from the actual regular pole, balanced at y=1/2, gives determinant about -3.10e-15 for j=2, .5787910261 for j=4, .4447766111 for j=6, -.3550957296 for j=8, -.2927408568 for j=10, .2478803663 for j=12, -.1887733017 for j=16 and .1520572218 for j=20. The j=2 result independently recovers the exact designed kernel. A finite list of separated higher modes does not prove a bounded inverse over all angular frequencies.

The next finite equation must retain the full nonlinear angular products and the genuine pole and waist regularity. A varying construction parameter in the reference metric does not supply an isometric time path. Whole-body angular relabeling followed by a rigid rotation still has delta_E=0, so the required noncongruent path or a compatible rigid seat remains a separate unsolved condition.
