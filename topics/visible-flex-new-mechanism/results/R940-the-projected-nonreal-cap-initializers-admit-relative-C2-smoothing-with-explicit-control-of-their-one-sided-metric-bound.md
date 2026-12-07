# Relative smoothing of the full nonreal Cartesian initializer

On the fixed initial sphere, the [directional Cartesian maps](R940-directional-mcshane-envelopes-on-the-fixed-nonreal-sphere-extend-the-entire-moving-hard-disk-and-preserve-the-complete-initial-embedding.md) form a time-continuous family with Lipschitz constant \(L\), where \(L=3/2\) for spherical averaging and \(L=1.531\) suffices for the 13-direction rule. For every \(\epsilon>0\) there is a **fixed** relative smoothing that yields maps \(Z_t:S_0\to\mathbb R^3\), continuous in \(t\) in \(C^2\), with
\[
 Z_0=F_0,\qquad Z_t=H_t\ \text{on the full protected disk and an open exterior collar},\qquad
 \sup_t\|dZ_t\|_{g_0\to\mathbb R^3}\le L+\epsilon .
\]
This is an upper differential bound. The construction gives no positive lower stretching bound, moving normal tube or isometric immersion theorem. Its width is fixed for this statement about a smoothed initialization.

## Smoothing without disturbing the initial embedding

Let \(\Pi_0\) be nearest projection in a fixed neighborhood of the compact \(C^4\) initial embedding. With a nonnegative smooth unit-mass spatial mollifier of radius \(h\), write \(A_h f=(\eta_h*(f\circ\Pi_0))|_{S_0}\), using \(F_0\) to identify \(S_0\) and its image. Set
\[
 B_t=A_hY_t+F_0-A_hF_0 .
\]
Then \(B_0=F_0\). On the \(h\)-tube the bound for the differential of nearest projection is at most \(1/(1-h/\operatorname{reach}(S_0))\). Locally the intrinsic Lipschitz bound for \(Y_t\) bounds its variation along projected line segments by their length. Differentiation after convolution gives
\(\|D A_hY_t\|\le L/(1-h/\operatorname{reach}(S_0))\).
Moreover \(\|F_0-A_hF_0\|_{C^1}\to0\), since \(F_0\circ\Pi_0\) is \(C^1\) in the tubular neighborhood. Uniformly in \(t\), \(\|B_t-Y_t\|_\infty=O(h)\). For fixed \(h\) uniform time continuity of \(Y_t\) gives time continuity of \(B_t\) in \(C^2\).

## A logarithmic collar

The [specific relative initial surface](R940-a-fixed-relative-box-spline-regularization-defines-the-complete-smooth-nonreal-initial-metric-with-explicit-geometric-error.md) equals the original analytic donor on an open exterior neighborhood of its protected circle. Choose \(\delta_1>0\) strictly inside this neighborhood in the actual radial arclength coordinate \(d=s-s_0\), retaining the same analytic motion \(H_t\). There \(\|dH_t\|=1\). Following the radial initial geodesic to the common boundary gives
\[
 |B_t(x)-H_t(x)|\le (L+1)d+O(h).
\]

Choose \(0<\delta_0<\delta_1\). On this annulus put
\(\chi(d)=\chi_0(\log(d/\delta_0)/\log(\delta_1/\delta_0))\), with a fixed smooth profile constant near zero and one, taking values zero and one respectively. Use the original \(H_t\) inside, the regularized \(B_t\) outside and \((1-\chi)H_t+\chi B_t\) between. The convex combination of the two derivatives has norm at most \(L+o(1)\). Since \(|\nabla d|=1\), the remaining term is bounded by
\[
 \frac{\|\chi'_0\|_\infty}{\log(\delta_1/\delta_0)}
       \left(L+1+O(h/\delta_0)\right).
\]
First fix the radius ratio giving an allowance smaller than \(\epsilon/2\); then fix \(h\) sufficiently small for all remaining terms. The two maps at \(t=0\) agree exactly on the whole transition because \(H_0=F_0\). The open interior neighborhood keeps all genuine hard jets.

This result concerns the exact fixed-metric maps. The separate [whole numerical realizations](R940-two-complete-cartesian-mcshane-starts-on-the-actual-nonreal-sphere-measure-the-moving-seam-and-the-free-metric-defect.md) have the reported coordinate uncertainty and their particular finite-width algebraic collar has a larger measured strain.
