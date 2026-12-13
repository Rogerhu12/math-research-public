# R3172. Semidefinite bounds for a fully moving chord and polynomial gradients

Use the full R3116 position $P$ on the original 392 closed intervals. Keep $g_*=F_0^*e$ fixed. At each label allow the height endpoints $l_i,u_i$ and the gradient $p_i$ to be **polynomials in time**, with no relationship between their degrees and the degree six of $P$. The pair tests below are semidefinite programs in these coefficients. There is no subdivision in physical time and no polynomial approximation of an auxiliary gradient optimizer. The price for discretizing one scalar parameter has an explicit bound uniform over all admissible gradients and chords.

## The scalar parameter and its sharp grid

Write $c=b^2/A$, where $b,A,d$ are the R3088 constants, so $c=.25\cdot10^{-9}$ and $d/c=120$. For any radius $r$ put $x=Ar/(2b)$. Then
$$
 C(r)=c\min_{s\ge1}(x^2/s+s-1).
$$
Indeed the minimizer is $\max(1,x)$. Put
$$
 W=l_i-u_j+\frac{|p_i|^2+|p_j|^2}{2A},\qquad
 v=P_i-P_j,\qquad r=|v+(p_i+p_j)/A| .
$$
Under the R3112 single-point constraints and $-d\le l_i\le u_i\le d$ we have $W\le2d+c$. Hence $x\ge121$ is automatic. For a positive integer $n$ use
$$
 s_k=(1+10k/n)^2,\qquad 0\le k\le n,\qquad
 \epsilon_n=100c/n^2 .
$$
The exact pair comparison $W\le C(r)$ implies each sampled one. Conversely all sampled comparisons imply $W\le C(r)+\epsilon_n$ at every time, with $\epsilon_n$ equal to **$25/n^2$ ppb** in nanounits of height. For $x\le1$ the sample at one is exact. Between two consecutive parameters $s,t$ the two excesses are $c(x-s)^2/s$ and $c(x-t)^2/t$. Their smaller one is largest at $x=\sqrt{st}$ and equals $c(\sqrt t-\sqrt s)^2$. This proves the bound and its optimality for uniform approximation of the cost on $[1,121]$ by $n+1$ samples including the endpoints. It does not assert optimality for the actual data.

A separate grid may be used for every pair. For example let $R_-,R_+$ bound the actual length of $v$ over the interval. The only range of minimizers to cover, apart from automatic cases, is
$$
 \big[\max(1,AR_-/(2b)-1),\ \min(121,\max(1,AR_+/(2b)+1))\big].
$$
Skip empty ranges and use the single parameter in a singleton range. In the other cases replace 10 by the difference of square roots of the endpoints in the construction and the error bound. The radius estimates can use squared polynomial lengths. As another option retain from the original grid just the portion bracketing this range. There is no multiplicity factor from the number of pairs.

## An affine polynomial matrix for every parameter

For $s$ fixed put
$$
 a_s=c(s-1)+A|v|^2/(4s)+v\cdot(p_i+p_j)/(2s)-l_i+u_j.
$$
The sampled comparison is equivalent to
$$
 a_s\ge\frac{|p_i-p_j|^2}{4A}+
             \frac{s-1}{4As}|p_i+p_j|^2 .
$$
Use the symmetric block matrix with first diagonal entry $a_s$, first column below it $p_i-p_j,p_i+p_j$, and remaining diagonal blocks $4A I_3,4As I_3/(s-1)$, all remaining off-diagonal blocks zero. At $s=1$ omit the last three rows and columns. The Schur complement proves the claim. Every entry is affine in the unknown coefficients, including the term $v\cdot(p_i+p_j)$ because the full simultaneous chord is known. A sufficient test subtracts $\epsilon_n$ from $a_s$ for each sample wherever the comparison is not already automatic. For chords perturbed by at most $\rho$ subtract also $b\rho$, by the Lipschitz bound. In the latter test $W+b\rho$ can exceed $2d+c$, so enlarge the right endpoint to $121+b\rho/(2c)$ and take the corresponding new error. Indeed beyond the enlarged endpoint $C$ is at least $2d+c+b\rho$. Equivalently one can use the original grid without any such extension by restoring the spatial error later in the height intervals.

For the same unknowns the R3112 single-point inequalities are polynomial matrix inequalities by the same Schur complement operation. Use both signs of the $2$ by $2$ directional test
$$
 -aI_2\preceq G-D(V)-2Tz\preceq aI_2,\qquad z=l_i,u_i
$$
with exact polynomial products from R3136. The tangent size and derivative bounds use $\left(\begin{smallmatrix}mI&V\\ V^T&m\end{smallmatrix}\right)$ and $\left(\begin{smallmatrix}LI&dV\\ dV^T&LI\end{smallmatrix}\right)$ in orthonormal frames. Here $V$ is a polynomial combination of a fixed finite tangent dictionary on $X$. The following construction works for all these inequalities including singular cases, on each full normalized clock $0\le t\le1$.

## Matrix positivity without a temporal reserve

Let $F(t)$ be a symmetric $r$ by $r$ polynomial of degree at most $2h$, $h\ge1$. Use $Z_j=(I_r,tI_r,\ldots,t^j I_r)^T$ in vertical blocks. Then $F\succeq0$ throughout the interval if and only if
$$
 F=Z_h^T U Z_h+t(1-t) Z_{h-1}^T W_0 Z_{h-1},
 \qquad U,W_0\succeq0 . \tag{1}
$$
The two block sizes are $(h+1)r,hr$. Matching coefficients makes these ordinary semidefinite constraints.

Here is a proof. The represented cone is closed, since integrating the trace from zero to one bounds the traces of both positive semidefinite matrices by a fixed multiple of that integral. Both scalar monomial Gram matrices, including the one with weight $t(1-t)$, are positive definite. Suppose a linear functional $\Lambda$ is nonnegative on the cone. On vector polynomials of degree at most $h$ form the finite-dimensional Hilbert space of classes modulo null vectors for
$$
 \langle u,v\rangle=\Lambda((uv^T+vu^T)/2).
$$
On the subspace of degrees at most $h-1$ multiplication $S$ by $t$ is symmetric there and satisfies
$$
 \|Su\|^2\le\langle Su,u\rangle.
$$
This follows from the weighted square, and makes the map well-defined. There exists a self-adjoint extension $0\le T_0\le I$ to the entire Hilbert space. In fact write the column of $S$ as $(B,C)^T$ in subspace and orthogonal-complement blocks. Then $C^TC\le B-B^2$, so $0\le B\le I$ and $C=K\sqrt{B(I-B)}$ for a contraction $K$, by diagonalizing $B$ and taking zero on the null space. Complete the column by the row $C^T$ and bottom-right block $K(I-B)K^T$. This matrix is the column $(\sqrt B,K\sqrt{I-B})^T$ times its transpose, and that column is a contraction.

For the map $J$ of constant vectors into the Hilbert space, $T_0^kJv$ represents $t^kv$ through degree $h$. Splitting powers into two degrees at most $h$, then using the spectral projections $\Pi_\lambda$ of $T_0$, gives
$$
 \Lambda(F)=\sum_{\lambda\in[0,1]}
 \operatorname{tr}\big(J^T\Pi_\lambda J\,F(\lambda)\big),
$$
where only eigenvalues occur. Thus $\Lambda(F)\ge0$ for every pointwise positive semidefinite $F$, proving (1) by finite-dimensional separation. This also gives a finite time support for every dual functional on one polynomial matrix constraint.

## Two repairs and convergence for fixed polynomial degrees

First allow singleton height proposals $l_i=u_i=h_i$ and require only the sampled comparisons, with no subtraction. At every real time expand the proposals to $[h_i-\epsilon_n/2,h_i+\epsilon_n/2]$. Every exact R3112 pair inequality now holds at the given gradients. The single-point inequalities survive. It is harmless if an interval protrudes beyond $[-d,d]$. In the R3112 sufficiency proof keep the original lower and upper endpoints in the two obstacles and still take the maximum with $-d$ and minimum with $d$. The interpolated function belongs to the given intervals and also has the full global height bound. Thus the price increase in the directional tests is at most $\epsilon_n\sup\|T\|$. The resulting height need not interpolate the gradient proposals. Multiple labels representing the same point cause no difficulty.

For a second repair suppose there are finitely many distinct material labels. Omit self-pairs, automatic for the exact comparison. Let $\beta>0$ be a common lower bound for $C(|v|)$ on all other pairs, available by compactness and embedding, or by R3100. Scale $l,u,p,V$ by $1-\delta$, where
$$
 \delta=\epsilon_n/(\beta+\epsilon_n).
$$
For each fixed chord the exact violation $W-C(r)$ is convex in these unknowns, by the supremum of the sampled quadratic expressions over **all** $s\ge1$. Its value at zero is at most $-\beta$. Hence the scaled polynomials pass the exact comparisons at every time. They keep all degrees and singleton conditions, and the directional price is at most $(1-\delta)a+\delta E(P)$. This argument applies also to non-singleton intervals. All other homogeneous coefficient restrictions must permit scaling toward zero.

In particular, for a finite label set with the indicated value and derivative tests and fixed time degrees, the optimum $a_n$ of the sampled polynomial SDP brackets the exact moving-pair optimum $a_*$ by
$$
 a_n\le a_*\le(1-\delta)a_n+\delta E(P).
$$
One can take infima throughout. This addresses the polynomial time optimization including the boundary of feasibility. It gives no numerical success at the target. For increasingly dense label sets the first repair, whose error is independent of minimum separation, is preferable when passing from the proposals to actual ambient heights.

