# R940 — Thirteen actual cap controls still miss the wide-tail lines; change the first Morse cell's physical slope

## Actual thirteen-control continuation, not an accepted root

Run **48353947613 / J148481846924** continued the actual failed nine-control cap with four additional initially zero controls. The height budget was increased to2.699 and the working meridian-curvature limit to2.485, inside the separately proved complete closure class H≤2.7 and |nu_r|≤2.49.

The1024-,2048-,4096-panel SLSQP stages took75,83,65 iterations. Each returned a non-feasible proposal and the program retained its previous actual state. The source did not retain those rejected proposals' coefficients: they cannot be reconstructed from this receipt or silently described as accepted trials. Four subsequent true-ODE corrections were accepted, at fractions1/4096,1/8192,1/32768,1/65536.

The final accepted thirteen coefficients are:

    [-3.183626556091223, -2.535800651556935, 1.2476560814932542,
     2.7416233020220138, .18268163312414254, .5283741752299169,
     -.569769450796237, -.6044419093064319, -.20331760891709927,
     .0013312221045644439, .0027029461331622776,
     -.00135697792348786, -.0028256121321936544]

The independent normalized modal residual remains

\[
 (\mathcal R_2,\mathcal R_3)
 =(.7598537832015629,-.2345690147052715).
\]

The two true-Jacobian singular values are3.035768089 and.04259463363. Independent forward integration gives actual cut p/f=3.8957716902598327 and29.205903247223766, compared with the wide-tail numerical targets−651.12395448712535 and−6.703956136260447. This is a failed match.

The conservative total height, charging the directed old whole-tail bound.018369518, is2.5641181393891714. The numerical cap integral through r=.985 is therefore2.5457486213891714; subtracting the exact amount charged by the code is an accounting identity, not a new directed integral. The independent sampled normal-slope maximum is.999890516852315, meridian-curvature maximum2.484921255409515, platform minimum.950784972461296 and parallel-curvature maximum2.286836767403071. The two normalized cut heights are−.9999994563341161 and.9971390303726885. Both sampled upper fields attain their maxima at the cut.

These are numerical profile and mode data. No interval shooting root, continuous geometry certificate for this changed cap, nonlinear family or completed mechanism follows.

## An additional outer-height allowance in the already proved closure class

The complete class in
[R940 — the first wide-head match and larger height budget](R940-the-first-wide-head-polar-match-fails-and-a-larger-proven-height-budget-allows-new-controls.md)
can replace its last assumption u(r)≤.02 for r≥1 by the larger allowance

\[
 u(r)\le1.6\qquad(r\ge1).
\]

All other hypotheses are unchanged: the original rising ramp, nu≥.95 on the stated platform, nonnegative graph slope, R≤1.47, H≤2.7, |nu_r|≤2.49, normal shell radius.4, rounding.001 and core-shell height.01.

The rolling-circle and shell argument is unchanged. In the complete diameter argument only the fourth upper-shell radial case changes. Its new upper bound is

\[
 .4+\sqrt{2.941^2+2.01^2}<3.963<3.992.
\]

The first three upper-shell cases, upper-upper bound sqrt(15.9336)<3.992 and shell-shell bound<3.743 are unchanged. Hence the entire class still has reach≥.4 and D_0<3.992. This is a proved conditional geometric class; numerical candidate membership still must be certified continuously.

## New physical freedom with exactly unchanged germs and infinite continuation

Freeze the actual thirteen-control cap above. In the first broad Morse cell retain its actual r(X), V=r_X, radial scale s and lambda, but change the actual graph slope to

\[
 w_q(X)=\lambda sV(X)e^{q(X)}.
\]

Take q smooth with compact support in (X_i,X_R). Then the entry bridge, the two complete endpoint germs, every subsequent cell and join, and the already proved infinite low-mode continuation stay exactly the same. This changes a real part of the reference surface, not the normalization of a modal state. Heights are recomputed from w_q.

For m=j², the exact infinitesimal modal equation in X becomes

\[
 f_{XX}=-q_Xf_X+m\left(-\rho+q_X\frac Vr\right)f.
\]

Indeed the radial equation is
f_rr+(w_r/w)f_r−m w_r f/(rw)=0,
r_XX=−rho r, and w_q=lambda sV exp(q). No replacement of r or V is implicit in this formula. The physical derivative and height contribution are

\[
 (w_q)_r=\lambda e^q\left(-\frac{\rho r}{V}+q_X\right),
 \qquad
 H_1(q)=\lambda s^2\int_{X_i}^{X_o}V^2e^q\,dX.
\]

The old outside-first-cell tail is positive and is a subset of the entire old tail; its height is therefore safely bounded above by the already directed .018369518, without subtracting an uncertified first-cell integral. This conservative overcharge leaves room for the changed first cell inside H≤2.7. All new physical extrema, height, mode transfer and field costs must be evaluated on the actual returned q. A future numerical match still needs a directed root, complete changed geometry, all-angular estimates and a nonlinear fixed-metric branch.

The next numerical source must retain every proposed control vector, its violations, and every actually accepted backtracking fraction; the discarded-proposal omission in the previous source is not repeated.

## Actual receipt

Trigger **5d4608d754e8e2242a070643251a96dd1e7f5e14**.
Source scripts/r940_match_the_actual_wide_morse_head_on_the_regular_polar_lid.py,
blob **87bd8e216c5f93530d4ef0c4a6a52b1df464903b**.
Input computations/20261209-thirteen-control-wide-head-matching-with-larger-height.json,
blob **e98da2b7401506bbbbf3fb634f77bc367be65872**,
SHA256 **2c2d7a059b7b6b9e45cf358661f2901a4569086ad00fc5c9dcaebf852082ab5e**.

Artifact **16309316284**,945235 bytes,
SHA256 **3200467b2aec79078351952ed92c13102b20e7fc06b11ca0ae3190f8cf561e36**.
Report SHA256 **2f56890d7a2090bfc6d3af0cf7787b4206477efd42074f95d29f2306287e1346**.
NPZ941625 bytes, SHA256 **8aadaa309f414c9faaf35504d6a6c926c58499aa515e841cb2694e96bf949751**.
Scientific runtime97.956526346 seconds. Generated arrays and reports remain native artifacts; the repository stores this conclusion, source, parameters and hashes.
