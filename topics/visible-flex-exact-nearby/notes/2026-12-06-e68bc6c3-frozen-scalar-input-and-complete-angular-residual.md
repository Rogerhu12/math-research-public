# A fixed single-valued scalar trial and the residual it actually has

Session Astra-exact-e68bc6c3-20261206, 2026-12-06. This is a reproducible floating diagnostic, not a certificate of an isometric sphere.

## Fixed input

The [complete input](2026-12-06-e68bc6c3-frozen-threefold-scalar-32-input.json) fixes 409 sets of three arrays of 33 IEEE-754 dyadic coefficients, one common scalar constant, and 408 conformal panel lengths. The payload is losslessly encoded little-endian binary64 in node/derivative/mode order. Its SHA-256 is **27ecf1809afe400522f7d0ff342c23960b666e5dc8cbe0f22c9b840cf3c5ae09**. It was extracted from the complete weak-germ nine-mode input, not a selection of its low rows.

On each panel the value, first conformal derivative and second conformal derivative of every coefficient are joined by the unique quintic Hermite polynomial. The same three nodal arrays are used on both sides. Thus this fixed scalar is single-valued and $C^2$ across the radial nodes. Its angular dependence is the finite even threefold sum $\sum_{j=0}^{32}v_j(\tau)\cos(3j\theta)$. A period equation is no longer part of its definition. The original ring/period computation only generated its now-frozen coefficients.

The radial metric remains the named smooth kernel and its named gamma/configuration. The implementation's short numerical radial quadratures are observers of the mathematical metric and are not interval enclosures. In particular the displayed trial is not yet a rigorously evaluated global input on the two missing polar disks.

## Complete angular algebra

Write $p=v_\tau$, $g=w^2(d\tau^2+d\theta^2)$ and $k=w^2K$. Then
$$
 w^4F=(v_{\tau\tau}-up-w^2)(v_{\theta\theta}+up-w^2)
 -(p_\theta-uv_\theta)^2
 -k(2w^2v-p^2-v_\theta^2).
$$
At each fixed radial argument this is a trigonometric polynomial of degree at most 64 in $3\theta$. The same degree bound holds for $W=2v-(p^2+v_\theta^2)/w^2$; $B_{\theta\theta}$ has degree at most 32. Thus a complete degree-64 discrete Fourier transform with 129 equispaced full-period points recovers their entire angular polynomial in exact arithmetic. There is no omitted nonlinear angular tail for this specified trial. The current implementation performs that arithmetic in floating point.

For a trigonometric polynomial $f=\sum f_j\cos(3j\theta)$,
$$
 \|f''\|_\infty\le\sum(3j)^2|f_j|.
$$
The error between $f$ and its piecewise linear interpolation on an angular mesh of spacing $h$ is at most $h^2\|f''\|_\infty/8$. This bound covers all angles mathematically once its coefficient arithmetic is certified. The current diagnostic uses 257 angular points and five radial positions in every panel. It has not bounded the open radial intervals.

The [independent evaluator](2026-12-06-e68bc6c3-frozen-scalar-fourier-quintic-evaluator.mjs), SHA-256 **ff58bce33235b381475119afbba5ecc0bb951ee12b45d9f2b430339d3cfb380e**, returns the actual $W,B_{ss},B_{s\theta},B_{\theta\theta},F$ and
$$
 V=2K/W^{3/2}+3F/W^{5/2}.
$$
It also returns $Q_{\rm opt}=w|B_{\theta\theta}|/\sqrt W$, $P_{\rm opt}=Q_{\rm opt}B_{s\theta}/B_{\theta\theta}$, $H=\sqrt W$ and $G=w^4\sqrt W B_{\theta\theta}V$, as requested by the complete optical calculation. It does not silently put $F=0$.

## What the observation found

There are 2040 radial observations, counting shared endpoints twice. The largest all-angle interpolation expression for $|F|$ is approximately $.3796077523$, at panel 136 and relative position $.25$, where $w\approx1.00374075$. The smallest corresponding expression for $W$ is approximately $.6474127142$. The largest expression for $B_{\theta\theta}$ is approximately $-.3461462680$. These are floating expressions at the named radial arguments, not strict interval bounds on the full annulus.

The earlier 15 selected rings saw only $|F|\approx.13519$; the fuller observation locates a larger defect near the first turn. One must not extrapolate the earlier smaller number. The two polar pieces and much of the positive region have much smaller residuals. A genuine all-domain correction remains necessary.

At ordinary panel junctions the scalar is only $C^2$. Higher optical derivatives cannot be assigned by differentiating a single neighboring quintic through the junction. A higher-jet construction, controlled smoothing, or a validated smooth finite-dimensional boundary-value field must precede the use of estimates requiring that regularity.

## A direct scalar boundary-value route

Where $D=v_{\theta\theta}+up-w^2<0$, the exact equation can instead be written
$$
 v_\tau=p,\qquad
 p_\tau=up+w^2+
 { (p_\theta-uv_\theta)^2+k(2w^2v-p^2-v_\theta^2)\over
 v_{\theta\theta}+up-w^2}.
$$
This permits a separate finite Fourier/continuous radial solve for a genuinely single-valued potential. It does not need a possibly inconsistent radial development of the Gauss–Codazzi frame. At the complete PDE level its polar rows must be the genuine scalar Dirichlet response of the two caps, with the axial center gauge removed. Finite regular Robin rows are only numerical seeds. The follow-up bordered solve explicitly retains any added compatibility forcing as an unresolved residual rather than dropping it.

Reproduction: import \`makeFrozenScalarTrial\`, create the named smooth kernel with mode three, load the compact input, and evaluate \`T.circle(i,t,257)\` and \`T.residualFourier(i,t)\` for $t=0,1/4,1/2,3/4,1$. The detailed leaves can be regenerated and need not be stored.
