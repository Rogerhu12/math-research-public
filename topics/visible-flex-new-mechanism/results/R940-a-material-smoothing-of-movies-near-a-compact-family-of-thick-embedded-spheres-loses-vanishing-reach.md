# Smoothing a near movie on the fixed material sphere

Let \(\mathcal K\) be compact in \(C^1(S^2,\mathbb R^3)\), consisting of embeddings with reach at least \(R>0\). Assume a common material \(C^{1,1}\) bound and a common positive lower singular value in the fixed round material metric. Let \(Y_j(t)\) be movies continuous into \(C^1\) such that
\[
 \delta_j=\sup_{0\le t\le1}\inf_{X\in\mathcal K}\|Y_j(t)-X\|_{C^1}\longrightarrow0.
\]
There exist single, time-independent smoothing operators \(M_{h_j}\) such that the actual maps \(M_{h_j}Y_j(t)\) are continuous into spatial \(C^\infty\), embedded throughout and have reach at least \(R-o(1)\) uniformly in time. The material first derivatives and the positions change by \(o(1)\). The same operators commute with all prescribed coordinate reflections. No continuous selection from the pointwise infimum is needed.

## Uniform curvature and both orders of the chord test

For example take a nonnegative smooth unit-mass kernel on \(\mathrm{SO}(3)\) supported on rotations of angle at most \(h\), formed in exponential coordinates by a radial mollifier. Put \(M_hX(p)=\int X(Ap)\chi_h(A)\,dA\). Conjugation invariance gives reflection equivariance as well. Choose \(h\downarrow0\) with \(\delta_j/h\to0\). For each time take \(X\in\mathcal K\) with \(C^1\) error at most \(2\delta_j\), using an exact member if \(\delta_j=0\). Uniformly,
\[
 \|M_hY-X\|_{C^1}\le C(\delta_j+h),\qquad
 \|\nabla^2 M_h(Y-X)\|_\infty\le C\delta_j/h.
\]
The second inequality follows by transferring one derivative to the smooth kernel in rotation coordinates; its differentiated \(L^1\) norm is \(O(h^{-1})\). The round connection is preserved by each rotation, so the covariant Hessian of \(M_hX\) is the weighted average of the transported Hessians of \(X\). These Hessians are uniformly bounded. Their components in the true normals of \(X(Ap)\) obey the shape bound \(1/R\) almost everywhere. Indeed the Federer inequality at a twice-differentiable point gives \(|N\cdot\nabla^2 X(v,v)|\le |dX(v)|^2/R\). The normals of \(M_hY(p)\) and \(X(Ap)\) differ by \(O(h+\delta_j)\). The weighted average of \(|dX_{Ap}(Av)|^2\) differs from \(|d(M_hY)_p v|^2\) by \(O(h+\delta_j)|v|^2\). Hence the maximum absolute principal curvature of each smoothed map is at most
\[
 R^{-1}+C(h+\delta_j/h).
\]
All material second derivatives remain uniformly bounded. In particular the smoothed maps are uniformly regular.

For two labels of round distance \(\ell\) sufficiently small, use the material geodesic joining them. The ambient tangent velocity varies by \(O(\ell)\) and the surface normal by \(O(\ell)\). Twice integrating the covariant second derivative, first measured against the normal of its moving point and then against the initial normal, gives
\[
 2|N_p\cdot (Z(q)-Z(p))|
 \le (R^{-1}+C(h+\delta_j/h+\ell))|Z(q)-Z(p)|^2,\quad Z=M_hY .
\]
Here the uniform lower singular value and the second derivative bound give \(|Z(q)-Z(p)|\ge c\ell\) and allow the initial squared tangent speed times \(\ell^2\) to be replaced by the squared chord with relative error \(O(\ell)\). For material distance at least \(\ell_0\), uniform injectivity of the compact \(C^1\) family gives \(|X(q)-X(p)|\ge c\ell_0\) for all small \(\ell_0\). This follows from the same local bound and compactness on pairs separated by a fixed material distance. Compare the Federer inequalities at the old and new feet. Their numerators and squared chords differ by at most \(C(h+\delta_j)\). Taking \(\ell_0\to0\) with \((h+\delta_j)/\ell_0^2\to0\) bounds the additional error on all such pairs by \(o(1)\) after normalization. It also excludes a coincident chord. The compact regular injective maps are embeddings. The two-point criterion proves the stated reach. For example one may use \(h=\sqrt{\delta_j}\) when \(\delta_j>0\), and \(\ell_0=(h+\delta_j)^{1/3}\).

## What connectedness supplies

Suppose each map of \(\mathcal K\) induces the same smooth positive metric \(g\), and \(\mathcal K\) is connected. Given specified \(X_a,X_b\in\mathcal K\) and any \(\delta>0\), a finite chain in \(\mathcal K\) from \(X_a\) to \(X_b\) has successive \(C^1\) distances below \(\delta\). Indeed chain-accessibility classes are open and partition the connected set. Interpolate successive maps on successive time intervals. The interpolated movie satisfies the displayed hypothesis with \(\delta_j\le\delta\). Its smoothed version has relative metric error \(o(1)\) against the **same** \(g\), full reach at least \(R-o(1)\), and positions of its endpoint maps converge uniformly to \(X_a,X_b\). Initial diameter, marked rigid-alignment distance and unmarked rigid-alignment Hausdorff distance are continuous for this convergence. With strict margins for \(R>D_0/10\) and the two endpoint displacements there are therefore continuous spatially smooth movies for every prescribed positive error, with all these geometric inequalities. Mirror actions on the original maps carry through the construction. A chosen smooth endpoint can be kept exactly by admitting an additional short time interpolation to its smoothed version; its curvature and both-order chord bounds follow by the same estimates or by \(C^2\) continuity at that fixed smooth endpoint.

This implication is conditional on an actual compact connected set of isometric embeddings. Isolated embeddings at arbitrarily many distinct times do not supply one. The finite chains can depend on the requested error and may acquire more time intervals. Without additional control in time they do not supply an exact continuous motion or a fixed time parametrization that converges to such a motion. When applying the smoothing to controlled near-minimizers, all their limit snapshots, including those produced by time-dependent combinations of different controls, must belong to the admissible compact family.