# Oppositely traveling characteristics obstruct a thick cap on the compressed B space waist

For any positive $r$ and any fixed one-sided material neighborhood of the complete waist of the original B metric, the terminal curves in the [compressed space-waist construction](R940-a-compressed-space-waist-on-the-original-fixed-large-amplitude-metric-B.md) cannot extend isometrically over that neighborhood with both absolute principal curvatures at most $1/r$, once their frequency is sufficiently large. In particular the asymptotic construction cannot give a complete closed B sphere with reach at least one tenth of its initial diameter. The single positive width obtained after fixing each sufficiently large frequency is genuine. The proof gives an upper bound $O(1/n)$ on the width with the specified curvature bound. It also applies to $C^2$ isometric embeddings, including ones for which derivatives of the second form do not exist classically.

The argument concerns counterpropagating nearly asymptotic boundary data, and puts no exclusion on a low-frequency space waist or a different pair of marked points. The floating-point 64-period sample has no certified frequency comparison with the threshold below.

## Material window and conservation equations

The actual [restorer](../scripts/r940_restore_the_original_three_layer_B_waist.py) calls the unmodified three physical B layers and verifies $1/8192$ is below the first native knot and the first knot of each of the three layers. In the [native implementation](https://github.com/Rogerhu12/math-research-public/blob/3649719f4c36803f1ef34fab110687f62166576b/.github/workflows/larger-6b811939-true-curvature-on-the-entire-sphere-from-signed-regular-material-jets.yml#L357), each physical spline and the native Hermite interpolant are polynomials on that first cell, with finite angular Fourier series. The spectral contribution is a finite radial polynomial for each mode. Thus on each radial side separately there is a neighborhood smooth up to the waist. Start from the true material arclength coordinate $s$ on the waist and form its local one-sided distance coordinates $u,s$. There the metric is $du^2+J^2ds^2$, $J>0$, and $K=-k^2<0$. Use a fixed short closed strip with positive lower bounds for $J,k$. We need only one side for the obstruction.

Write $B=II_{ss},C=II_{us},D=kJ$, $A=1/B$ where $B>0$, and $P=II_{uu}=(C^2-D^2)/B$. The normal is chosen so that $B$ is positive initially on the whole waist. With $v=J_u/J$ the two weak Codazzi equations are
$$
 B_u-C_s=f=vB+JJ_uP-(J_s/J)C,\qquad
 C_u-P_s=g=-vC .
$$
At $u=0$, $J=1$, and $B$ is the prescribed geodesic curvature in world space. This curvature is its normal curvature because the curve is intrinsically geodesic. Define
$$
 w_\pm=(C\pm D)/B.
$$
The speed of the $w_+$ characteristic in the original $s$ coordinate is $-w_-$; that of $w_-$ is $-w_+$.

For completeness, the characteristic value equations hold for continuous $B,C$. Work locally on the lifted periodic strip. Take $H_s=f$ and the $C^1$ change of variable $\xi_s=B,\ \xi_u=C+H$. Such a primitive is obtained by integration because the weak mixed derivatives agree. Put $M=C/B$. In the coordinates $(u,\xi)$ the two conservation laws are
$$
 A_u+(M+HA)_\xi=0,\qquad M_u+(D^2 A+HM)_\xi=gA .
$$
The first is the equality of the mixed derivatives of the inverse coordinate $s$. The second is the weak change of variables in the second Codazzi equation, with Jacobian $A$. On adding or subtracting $D$ times the first equation from the second, $D_u|_\xi A+D_\xi(M+HA)=(\partial_uD|_s)A$. Consequently
$$
 (w_\pm)_u+(H\pm D)(w_\pm)_\xi
 = A(g\pm \partial_u D|_s)-A(f\pm D_s)w_\pm .
$$
Here $H\pm D$ is continuously differentiable in $\xi$. The continuous distributional solution of this linear transport equation satisfies the ordinary integral formula on its unique characteristics. This follows by changing to the characteristic flow in the divergence formulation, whose spatial Jacobian solves the scalar linear flow equation. Inverting the coordinates gives the asserted physical speeds.

In any box $|w_\pm|\le L$ the characteristic sources have a bound depending only on the box and the fixed strip, independent of angular derivatives of $II$. Indeed $A=(w_+-w_-)/(2D)$, $C/B=M$, $P/B=w_+w_-$, $g/B=-vM$ and $f/B=v+JJ_u w_+w_--(J_s/J)M$. The complete initial profiles have bounded $w_\pm$ uniformly in $n$, since their corrected curvature is bounded away from zero and the mixed entry is bounded. Double the initial supremum plus one to choose a box. A first-exit argument on the periodic strip gives a common time $u_*>0$ and source bound $C_*$ for every putative extension with the curvature bound. The chart $B>0$ cannot fail earlier: bounded $w_\pm$ imply $B=2D/(w_+-w_-)$ is bounded away from zero. The assumed extrinsic curvature bound in turn forces $B\le J^2/r$ and hence
$$
 w_+-w_-\ \ge\ \min 2kr/J =:c>0 .
$$

## Two boundary stations force a contradiction

On a fixed early arc of the terminal quarter, $\kappa_p=.001,\ \chi=1$ and the three small end-frame corrections vanish. In the $(T,V)$ frame of the construction $C=-\tau$ at $u=0$, up to reversal of the transverse material coordinate. The wave has successive extrema of opposite signs spaced $\ell/(2n)$ apart. Choose successive stations $s_1<s_2$ so that at $s_1$ the mixing entry tends to $-k$, and at $s_2$ it tends to $+k$. The initial positive diagonal at both tends to $.001$, uniformly on the arc. Thus $|w_+(0,s_1)|,|w_-(0,s_2)|<c/8$ for all sufficiently large $n$.

For $0\le u<\min(u_*,c/(8(C_*+1)))$, the first outgoing characteristic has $|w_+|<c/4$, and the second has $|w_-|<c/4$. The gap forces the first to move right with speed $-w_-\ge3c/4$, and the second to move left with speed $-w_+\le-3c/4$. If the strip reaches $u=\ell/(3cn)$, the two must intersect. At their intersection the two transported values have difference less than $c/2$, contrary to the curvature bound. This proves the claimed one-sided estimate for large $n$.

In particular, changing the two remote caps, or making them taller to lengthen a route over the pole, cannot repair this specific high-frequency trace on the original B metric. A continuation using that same metric must change the waist data themselves or the mechanism witnessing the macroscopic displacement.