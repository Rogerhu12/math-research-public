# R150 finite. Signed energy for a directly eliminable part of the physical low193 system

This is the mathematical contract for the new signed-coefficient calculation. Its numerical outcome is a separate result. The operator is exactly TF's WVC hybrid with the full-family principal speed and repaired centre lower coefficients. The full derivative of the nonlinear PDE, the CFB feedback, finite/high Schur and finite-radius bridge, and seven physical ports are separate even if the whole 193-dimensional hybrid is proved invertible. The [MSS obstruction](../results/R150-finite-MSS-cell484-excludes-positive-weight-gate.md) concerns a different certificate. The present test never uses its nominal U/V matrices, eight scalar defects, or its terminal failure as evidence about the differential equation.

## Exact physical boundary conditions and signs

Write $r\in[a,R]=[r_*,25/8]$ and let $A(r)$ be the same complete signed WVC hybrid low193 matrix as [TF.1](../results/R149-supplement-true-low193-local-flow-and-direct-response.md). For $1\le m\le96$, let $P_m$ retain both raw coordinates $(u_j,v_j)$ for $m\le j\le96$. Write $A_m=P_m A P_m^*$ and $y=P_m x$. In the inhomogeneous equation for $y$, the other rows enter as $P_m A(I-P_m^*P_m)x$; the low even mean is among them. Its independent exterior equation remains in the complementary system. The homogeneous separated conditions on this block are $v_j(a)=0$ and $u_j(R)+(13/80)v_j(R)=0$.

With $s=r-a\ge0$ put $b=s/[8(1/64+s)]$ and
$$
 Q_m(r)=\bigoplus_{j=m}^{96}
  \begin{pmatrix}0&1\\1&b(r)\end{pmatrix},\qquad
 H_m=Q_m'+A_m^t Q_m+Q_m A_m .
$$
Thus $0\le b<1/8$, $b'=(1/512)/(1/64+s)^2$ and $\|Q_m\|_2<1.065$. At the root $y^t Q_m y=0$ under the original homogeneous data. At the exterior end it is $(b(R)-13/40)\sum v_j(R)^2\le0$. On each physical cell the exact energy identity for $y'=A_my+f$ is
$$
 (y^t Q_m y)'=y^t H_m y+2y^t Q_m f .
$$
Ordinary radial derivatives and $dr$ are used. Adjacent physical traces telescope. If the computed full-domain lower $\sigma_m$ of $\lambda_{\min}(H_m)$ is positive, integration and Cauchy–Schwarz imply the unconditional projected inverse bound $\|y\|_{L^2_r}\le (2.13/\sigma_m)\|f\|_{L^2_r}$ for zero two-end data. Existence follows as well: the homogeneous IVP with $v(a)=0$ has as many free initial $u$ coordinates as there are exterior conditions. Its linear boundary map from $u(a)$ is injective by the energy identity, hence bijective. Ordinary variation of constants then solves the projected inhomogeneous problem. Nonzero independent two-end data admit, for example, the constant lift $v(r)=v(a)$, $u(r)=b_{\rm outer}-(13/80)v(a)$; charge its actual body and signed $A_m$ source. This yields genuine elimination of the verified block. Positive cutoffs above $1$ retain all excluded physical modes, and the mean always stays as an independent variable. Coercivity of this compressed problem does not by itself invert its coupled complement.

## Certified tests on the varying matrix

The job admits the 21 original historical items and the same 18 closure checks through the pinned original WVC reader at the MSS science checkout. Its [new reader](../scripts/fourfold_codazzi_finite_signed_low193_energy.py) uses only original coefficient definitions. It does not resolve old Peano flows, old U/V sweeps or their norm targets. The 4650 signed body rows, 65 repair coordinates, whole root collar with the implicit $a$, all 29 same-operator inputs and original 155-to-1424 subdivision are retained. On each of four disjoint ranges, the whole-child provider constructs the full signed 193-square coefficient matrix on the original varying physical cell before any projection. For the entire exact physical cover $[l,h]$ it uses $\max(0,l-a_+)\le s\le\max(0,h-a_-)$, hence the true local intervals for $b,b'$. No midpoint replaces the root.

On the interleaved nonmean coordinates the product $E=Q_1 A_1$ is a signed row addition. The tested full interval is $E+E^t+Q_1'$ and every $H_m$ is its principal submatrix. Gershgorin first gives the minimum diagonal lower minus the corresponding sum of outward off-diagonal magnitudes. If this is nonpositive, a symmetric midpoint eigensolve and Cholesky factorization propose a **finite dyadic matrix** $L$. They are never trusted as an eigenvalue proof. In directed Arb arithmetic form the signed residual $H_m-LL^t$. Because $LL^t$ is positive semidefinite, a rigorous Gershgorin lower for this residual also bounds $\lambda_{\min}(H_m)$ even for a poor proposal. Positive bounds pass to higher cutoffs by principal restriction. The published lower endpoints are rounded toward minus infinity and encoded in hexadecimal. No source roles, means, jumps, or unknown roots are assigned a zero solution on the full system.

Completeness for a cutoff requires all four subranges to cover 0 through 1423 and every cell at that cutoff to have a positive bound. A nonpositive lower on a cell says only that the available signed sufficient test was inconclusive. The run prints each shard's entire coverage, successful counts, worst indices, lower endpoints and whole per-row chain. No arrays are published.

## Direct 193-dimensional test with the physical even mean

The same first reading of each complete signed $A$ also tests the entire 193-dimensional form. Now include the raw coordinate $v_0$ with the extra contribution $\sigma(r)v_0^2$ to the energy, for one fixed global profile $\sigma(r)=c_0 e^{k(r-R)}$ with $c_0\in\{1/4,1,4\}$ and $k\in\{1/2,2,8\}$. At the root $v_0(a)$ is a free observed state and its contribution is **nonnegative**. At the outer endpoint its independent physical boundary condition is $v_0(R)=0$. These statements refer to this actual state coordinate. The two later characteristic density mean observables are a different object. The full energy norm is bounded by $\max(1.065,c_0)$.

In nonmean/mean order the symmetric derivative of this complete form is
$$
 \begin{pmatrix}H&B\\ B^t&d\end{pmatrix},\quad
 H=H_1,\quad B=Q_1 A_{h0}+\sigma A_{0h}^t,\quad
 d=\sigma(k+2A_{00}).
$$
Here $h$ denotes all 192 nonmean coordinates; both signed rectangular couplings enter. On any cell with $H\ge g I$, $g>0$, choose an exact dyadic column $z$ from a floating midpoint solve. Under $(v,t)\mapsto(v-zt,t)$ the off-diagonal becomes $B-Hz$, and the last diagonal is $d-2B^tz+z^tHz$. The reader computes a directed lower $\delta$ for the latter and an upper $\epsilon^2$ for $\|B-Hz\|^2$. If $\delta>0$ and $g\delta-\epsilon^2>0$, the transformed quadratic form dominates the scalar two-dimensional comparison matrix with diagonals $g,\delta$ and off-diagonal $-\epsilon$ on the two norms. Its smallest eigenvalue is at least its determinant divided by its trace. Undoing the congruence costs at most $(1+\|z\|)^2$. Thus
$$
 H_{\rm full}\ \ge\
 {g\delta-\epsilon^2\over(g+\delta)(1+\|z\|)^2} I.
$$
Neither the floating solve nor any assumed independence of the mean coupling proves positivity. A whole-193 certificate requires one and the **same** $(c_0,k)$ positive on every cell of every shard. Its minimum lower $\sigma_{\rm full}>0$ would give $\|x\|_2\le 2\max(1.065,c_0)\|f\|_2/\sigma_{\rm full}$ for the homogeneous two-end data. The 97 free initial states (including this mean) and the 97 exterior equations (including this mean) again give existence by finite-dimensional injectivity. For nonzero exterior mean use its prescribed constant as an additional lift coordinate. Counts of individually positive cells with different profiles cannot be combined to certify this result.
