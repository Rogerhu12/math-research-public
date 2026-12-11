# One full metric coefficient on every meridian of the raised saddle sphere

**Status.** Proved. The smooth $H=4.35+1.70S(2t)$ placement of [R1879](R1879-a-raised-saddle-sphere-with-two-genuine-isometric-strips-and-all-hard-rolling-balls.md) admits one closed embedded movie with the original hard metrics, both complete positive-width isometric crossings, and the same longitudinal Gram coefficient on the whole of both shoulders. It retains the initial diameter bound $9.962$, both displacements and every rolling inequality based on a hard point. The construction can introduce large curvature on the initial surface as well as at intermediate times. It provides no quantitative reach bound for free pairs. Two transverse metric coefficients must still agree. The fixed global area form available separately in R1879 is not claimed for this changed movie.

## A material family of open meridians

Use the positively radial family constructed before the optional area correction in R1879. Each upper shoulder is an annulus between two true material openings. Choose product coordinates $(s,q)$, belt to disk, $0\le s\le1$, with the two cardinal mirror arcs as lines and with the actual common disk polar coordinates, $r=r(s)$ and angle $q$, in a small annular extension outside $r=6/5$. Near the belt use its common material collar. Such coordinates extend across the annulus: choose them on one mirror-bounded topological rectangle by a smooth change of product coordinates relative to its four collars, then reflect. Equivalently transport a foliation of one reference annulus by the material registration of R1867. Use the prescribed collars on smaller open neighborhoods. A sufficiently narrow neighborhood of each axial label consists entirely of curves lying in the corresponding previously isometric strip or the hard pieces, by compactness of that axial curve. All its lengths there are independent of time. Reversing the disk radial coordinate is harmless.

For each time write the resulting position as $P(s,q,t)$, the regular direction $\omega=P/|P|$, and the meridian unit tangent $T=P_s/|P_s|$. The ordinary radial graph property makes $\omega$ a regular direction chart away from the physical poles. We need two disjoint closed subannuli strictly inside the actual continued disk and *outside* the prescribed hard disk. On them a small change of the graph radius preserves all hard normal ball inequalities. For other hard pieces this follows from strict compact separation. For the original disk itself it follows from its strict local ball inequality on its larger graph with graph Hessian norm at most $9/32$ at the original radius, still strictly below the unit bound on a small extension. Every point in either chosen subannulus has positive distance from the original disk. The initial ceiling also has strict room there. We can leave a genuinely open extension immediately adjacent to the prescribed hard rim unchanged.

On the first subannulus keep the true radial material curves. On the second, in the fixed material disk coordinates use $\widetilde q=q+\epsilon(r)\sin(2q)$. This is an orientation-preserving common change of material for $\|\epsilon\|_\infty<1/4$, supported away from both ends. At a radius $r_*$ choose $\epsilon=\epsilon'=0$ and choose $\epsilon''(r_*)$ as large as needed by using a sufficiently narrow smooth bump. The amplitude bound is independent of this second derivative. Keep the material coordinates even or odd as appropriate under the two physical reflections.

There is a fixed nonnegative smooth cutoff $\chi$ supported in the two subannuli for which
$$
 \inf_{q,t}\int_0^1 \chi(s)(T_s\cdot\omega)^2\,ds>0. \tag{1}
$$
On the two axes the original radial material curves are geodesics of $dr^2(1-r^2/36)+r^2dq^2$. The space curvature is their nonzero signed principal curvature, and the radial normal projection is strictly positive. This proves the needed estimate on uniform neighborhoods of the axes, using the first subannulus. Away from those neighborhoods it suffices to work at $r_*$ in the second one. In the disk coordinates $x=r\sin q,\ y=-r\cos q$ set $A=I'_a(x),B=I'_b(y)$ and write $z$ for the actual vertical position. Directly,
$$
 P\cdot P_q=r^2\sin q\cos q
 \left({I_a(x)\over x}A-{I_b(y)\over y}B+z(a-b)\right).
$$
The quotients are extended at zero. The two horizontal terms are between zero and one separately, whereas $z>4.18$ and $a-b=a+(1/36)/a\ge1/3$ on a sufficiently small enlarged disk. Hence the bracket exceeds $.39$. On the changed curve at $r_*$ the first derivative is the original $P_r$. Since $P_q\perp P_r$, differentiating its unit tangent adds exactly $\epsilon''(r_*)\sin(2q)P_q/|P_r|$ to the original radial derivative of that tangent. Its dot product with $\omega$ has a uniform nonzero coefficient off the axial neighborhoods. Increase $\epsilon''$ to dominate the bounded original term there. Compactness gives (1), taking $\chi$ positive near the two testing intervals. A smooth fixed change between $r$ and $s$ with nonzero derivative multiplies these bounds by strictly positive bounded factors. The curvature of the plane meridians themselves and the material detour are used only to obtain (1).

## Exact length at both ends of every longitude

For one integer $N$ define the genuine position
$$
 P^\lambda=P+\lambda W,\qquad
 W=-\chi(s)(T_s\cdot\omega)\left(1+\tfrac12\cos Ns\right)\omega,
 \qquad \lambda\ge0. \tag{2}
$$
At this stage $\lambda$ is constant along each individual meridian. A single uniform upper bound $\lambda_*>0$ keeps the positive graph radius, all hard rolling inequalities and the initial ceiling, irrespective of $N$. The direction map stays *exactly* $\omega$, even when $\lambda$ is a smooth function of $q,t$. In particular no derivative size assumption is required to retain regularity of the radial graph. The length $\ell(\lambda,q,t)=\int|P_s+\lambda W_s|ds$ is smooth and convex on this interval. Its initial derivative by integration by parts is
$$
 \ell_\lambda(0,q,t)=\int\chi(T_s\cdot\omega)^2(1+\tfrac12\cos Ns)\,ds\ge c>0.
$$
The same lower bound holds throughout the interval by convexity. Furthermore $\ell(\lambda_*,q,t)$ grows without bound uniformly as the selected integer $N$ is increased. Indeed $\int\chi|T_s\cdot\omega||\sin Ns|ds$ has a positive uniform lower bound at large $N$ by (1), uniform boundedness, and uniform convergence of these weighted oscillatory averages to $2/\pi$ times the mean integral. This last convergence follows by uniform approximation of the compact family of continuous weights by piecewise constant functions on a common finite partition. The $N$ term from differentiating the cosine in (2) dominates the uniformly bounded other derivatives. One finite $N$ is selected once for the whole constructed movie.

Let $\ell_0=\ell(0,q,t)$. Choose a smooth angular cutoff $u$, zero in small neighborhoods of the axes and one off the strictly wider common-strip neighborhoods. All transition regions of $u$ consist of true common-metric meridians. For any fixed $L_*>\max\ell_0$, use the common length
$$
 L(q)=(1-u(q))\,\ell(0,q,0)+u(q)L_* .
$$
Then $L(q)\ge\ell_0(q,t)$ everywhere. Select a finite $N$ with $\ell(\lambda_*,q,t)>L(q)$ everywhere. Strict monotonicity gives a unique solution $\lambda(q,t)\in[0,\lambda_*)$ of $\ell(\lambda,q,t)=L(q)$. The implicit function theorem applies also at zero by smooth extension to small negative parameters. This solution is smooth and symmetric, and is identically zero near the axial labels. Thus two genuine open strips remain exactly isometric. The perturbation is confined to the actual free continued-disk subannuli. Arbitrarily high angular or longitudinal derivatives are compatible with the position inequalities here. They would require separate upper bounds to pay for reach.

Define $\mathcal A_t(s,q)=\int_0^s|\partial_\xi P^{\lambda(q,t)}(\xi,q,t)|d\xi$. Re-register each meridian by $\mathcal A_t^{-1}(\mathcal A_0(s,q),q)$, retaining its own angular label. The map is a diffeomorphism. It is the identity on the belt collar by the common original speed, and on the disk collar by the common terminal length and the common original speed measured backwards. On a smaller complete isometric strip it is identically the identity along the entire meridian. Extension by the identity to the hard pieces and reflection to the lower shoulder therefore produces one strong spatial-$C^2$ embedded movie. On the full shoulder its $ss$ Gram entry is exactly the initial one. The belt material witness and unchanged disk centers of R1879 continue to give terminal material displacement above $2.04$ and positive image discrepancy except at finitely many times. No shortest-distance estimate follows from the length of one chosen coordinate curve.

## The remaining two scalar fields

In normalized arclength $u=\mathcal A/L(q)$ write $P$ for the final, still unregistered position used in the formula for $\mathcal A$, and evaluate its derivatives at the inverse $s(u,q,t)$. Put
$$
 B=T\cdot P_q+uL'(q)-\mathcal A_q,\qquad
 D=|(I-T\otimes T)P_q| .
$$
Implicit differentiation gives exactly
$$
 E=L^2,\qquad F=LB,\qquad G=B^2+D^2,\qquad \sqrt{EG-F^2}=LD .
$$
Indeed $F_u^{\rm pos}=LT$ while $F_q^{\rm pos}=(I-T\otimes T)P_q+BT$. Both formulas differentiate positions at the same material point. The two residuals are precisely differences of $B$ and $D>0$ at fixed $(u,q)$; their vanishing on all of the free disk is equivalent to full metric matching. The common-area re-registration from R1879 is unnecessary for this identity and generally changes its longitudinal gauge. The new construction deliberately makes no bound on the curvature cost of its finite corrugation. A full fixed metric and the quantitative free-pair reach condition on one output remain open.
