# Five one-ppm spheres with a simultaneous tenth-diameter normal tube

**Proved by interval arithmetic.** There are five $C^2$ embeddings of the same material sphere in three-space, with one smooth metric $g$, satisfying simultaneously
$$
 \begin{aligned}
   (1-10^{-6})g &< F_i^*e < (1+10^{-6})g &&(i=0,9,18,27,36),\\
   D_0 &< 2.98626,\qquad
      \operatorname{reach}(F_i)\ge .298654 >.10000937D_0 &&\text{for all five},\\
   d_{\rm mat}(F_0,F_{36})&>.89645173272865>.30019212D_0 .
 \end{aligned}
$$
These statements concern the **same five actual shapes**, including the compact correction in the two material rectangles related by exchange. The end images are congruent. This result does not supply the intervening times or refinement at a frozen comparison.

Use the [joint one-ppm proof](./R940-five-physical-spheres-with-a-common-metric-strictly-within-one-ppm-everywhere.md) and the [embedding and marked proof](./R940-marked-displacement-and-embedding-for-the-five-one-ppm-spheres.md). For the curvature step use [the simultaneous oriented radial subdivision](https://github.com/Rogerhu12/math-research-public/blob/b66548722c6b26f16ac9b76423770c7770c8c4df/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b66548722c6b26f16ac9b76423770c7770c8c4df/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49164038454, archive 16701060246 SHA-256 8bf29deb4bb7279e07c4a4ebd178177824735200dab3599d83ccd474e85bd815. The output tube.json SHA-256 is 203dd8e76e30be67433001ad459345cc4d9baed504908e8425fca2caac411374. The input controls and island.npy are as in the joint one-ppm proof. In particular the initial intercept difference lies in $(.89645173272865,.89645173272866)$ and both initial half quadrants obey the same radius bound 1.49313 in physical units.

## The curvature test including the last span

In unscaled positions $X$ write $\rho=1-v$, $R=.298654/\sigma$ with the original scale $\sigma$, $U=X_v/L$. Use $W=X_\theta/C$ before the last span, and $W=X_\theta/(C\rho)$ on the last span. Put $A=W\times U$, $G=\operatorname{Gram}(U,W)$ and $a=\sqrt{\det G}$. Use the vector-valued symmetric form with entries
$$
 P=X_{vv}/L^2,\qquad
 Q_0=(\rho X_{v\theta}+X_\theta)/(LC),\qquad
 Z_0=(X_{\theta\theta}-\rho X_v)/C^2 .
$$
Before the last span take $Q=Q_0/\rho$ and $Z=Z_0$. On the last span take $Q=Q_0/\rho^2$, $Z=Z_0/\rho^2$. The added first derivatives vanish when paired against $A$ and produce exactly the required polar cancellations. Indeed the horizontal leading term of $X$ is $L\rho(\cos\theta,\sin\theta)$ and the vertical linear term vanishes; the constant and linear terms of both numerators in $Q_0,Z_0$ vanish. Thus on the last span divide the Bernstein polynomials twice by the exact factor $\rho$ as in the earlier polar division rule. The limiting frame and continuity give the same curvature conclusion at the pole.

The verifier requires both matrices
$$
                 aG\ \pm\ R
       \begin{pmatrix}A\cdot P&A\cdot Q\\A\cdot Q&A\cdot Z\end{pmatrix}
$$
to be positive definite, by interval diagonal and determinant tests. This is sufficient for both absolute principal curvatures to be below $1/R$ in unscaled units. For an ordinary radial interval $[v_0,v_1]$ division of the mixed entry by $\rho$ uses the hull of its two endpoints. On bisection the **left** Bernstein block receives $[1-v_0,1-(v_0+v_1)/2]$ in that order, starting at the larger value, and the right block takes the remaining ordered pair. The current run initializes the two endpoints in this order. This replaces the discarded mixed-entry computation of the first embedding run.

The angular Taylor coefficients through degree 14 enclose the highest derivative on each full parent panel. For the second angular derivative, differentiating the polynomial twice gives the Taylor enclosure for that derivative with its own intermediate point, just as for the first derivative. The angular and radial spline terms are evaluated on their common refinement. All binary endpoints enclose the Arb balls by direct comparison. Arithmetic and de Casteljau conventions are as in the embedding proof.

The same run checks immersion, positive height derivative, cylindrical support and the initial position bound as in that proof. There were 882 initial angular intervals on the exchanged half quadrant, 339 radial spans, and five maps, totaling 1494990 panels, with **4858738** accepted leaves and no unresolved case. Extra bisection depths were at most four angular and eight radial. The two polar heights and the normal orientations are unchanged. Thus all hypotheses of the [full cylindrical tube criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) hold simultaneously, including the curvature bound. Restoring scale proves the statement.
