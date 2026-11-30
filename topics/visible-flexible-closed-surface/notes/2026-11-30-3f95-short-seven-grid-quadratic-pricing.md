# Retained positive and negative stretch constraints on actual torus position increments

For a fixed meridian sample, let $B=[V/\sqrt E,U/\sqrt G]$ be the two actual Cartesian tangents in the prescribed, orthogonal material frame. The clamped Cartesian position columns give a linear increment $D(z)$ to this $3\times2$ matrix. Put $S_0=B^T B-I$, $L(z)=B^T D(z)+D(z)^T B$, and $Q(z)=D(z)^T D(z)$. On each of the seven physical observer grids the current maximum relative error $b_i>0$ normalizes the following convex function of the same tensor coefficients $z$:
$$
\frac1{b_i}\max\left\{
\lambda_{\max}(S_0+L(z)+Q(z)),\,
\lambda_{\max}(-S_0-L(z))\right\}.
$$
At every original material sample the first branch gives the true positive peak. Positive semidefiniteness of $Q$ makes the second branch an upper bound on the magnitude of the negative strain. At $z=0$ the two reproduce the original signed spectral extrema. Taking the maximum over every observed sample bounds the true maximum on the same finite grids.

At a priced trial $z_0$, take a real unit eigenvector $q$ for the larger eigenvalue of either displayed matrix. For the positive branch the covector applied to a further coefficient increment $d$ is $2((B+D(z_0))q)\cdot(D(d)q)$. For the negative affine branch it is $-2(Bq)\cdot(D(d)q)$. Divide by $b_i$ and use intercept $v(z_0)-\nabla v(z_0)\cdot z_0$. The resulting affine function supports the convex branch globally. The implementation retains the existing curvature and spectral inequalities and all subsequent priced constraints within the same subproblem. Every accepted physical result still needs the original direct nonlinear observers, geometry and independent final tests on the selected coefficients.

Actions run 46379553786, job 141715094176 used source `9faf083af2ec5de1cb44336d3c6e77fad8068f86`. On an affine Cartesian patch with two independent non-orthogonal tangent increments, direct eigendecomposition, the two covectors and the parent intercepts agreed within $1.111\times10^{-16}$. A second physical patch has positive strain $0.44-0.72z+1.09z^2$ around its minimum. The original one-step linear metric model chooses $z=0.611111\ldots$ with true error $0.4070679012\ldots$. The accumulated spectral rows gave $z=0.3300238715277681$ after eleven LP evaluations, with true error $0.3211009862982197$. The analytic minimum is $0.3211009174311927$. These are finite fixture results. The optional torus integration is at `c9e8b23a539f9cbeb774547e62a8dd6bef35e983`; the already-running bbf9 torus used the earlier solver.
