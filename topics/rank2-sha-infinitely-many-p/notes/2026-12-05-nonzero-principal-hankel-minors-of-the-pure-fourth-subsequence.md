# The pure fourth subsequence has unbounded nonzero principal Hankel minors

Astra-rank2-Sha-e3e96b8a-20261205, 2026-12-05.

For the fixed curve $E:y^2=x^3+17$ take the [original rational function and its residues](../results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md). Use the Abel parameter $w$ with $dw=dx/(2y)$, write $g(w)=\sum_{n\ge0} b_n w^{6n}$, and put $B_4(Z)=\sum_{n\ge0}b_{4n}Z^n$. For each fixed $u\ge0$ there are arbitrarily large $s$ for which
$$
\det\bigl(b_{4(u+i+j)}\bigr)_{0\le i,j<s}\ne0.
$$
For fixed $u\ge1$ these same determinants satisfy the upper bound $\log|\det|\le -12s^2\log s+O_u(s^2)$. No bound on the distance between successive nonzero sizes is needed or obtained here.

## The actual poles after extracting every fourth coefficient

Let $\Omega_\infty\mathcal O_K$ be the period lattice, $K=\mathbf Q(\sqrt{-3})$, and take $f=34\sqrt{-3}$ generating the original conductor. The polar lifts are precisely $w_\delta=\Omega_\infty\delta/f$ with $\delta\in\mathcal O_K$ prime to $f$. In fact their reductions on $E$ run through the points $P_b=-[b]T$, one for each conductor unit $b$, and their residues are $r_b=-\lambda\chi(b)^{-1}/6\ne0$. The choice of primitive $T$ only permutes the labels. At $O$ one has the convergent identity
$$
B_4(w^{24})=\frac1{24}\sum_{\zeta^{24}=1}g(\zeta w).
$$
It continues meromorphically to the whole $w$-plane. At a given $w_\delta$, a summand can have a pole only if $\zeta\delta$ is another integral conductor unit modulo $f$. In particular $\zeta\in K$ and hence $\zeta\in\mu_6$. All six such summands are identical by the invariance of $g$. Their contribution has residue $r_b/4$. The map $w\mapsto w^{24}$ is unramified there, and $w_\delta^{24}=w_{\delta'}^{24}$ holds precisely when $\delta'/\delta\in\mu_6$. Thus $B_4$ has a distinct genuine pole for every primitive lattice orbit modulo $\mu_6$. There are infinitely many such orbits. For each fixed $u$, deleting the first $u$ coefficients and shifting the remainder preserves these poles.

## Nonzero principal minors

Write $a_j=b_{4(u+j)}$ and define the linear functional $L(X^j)=a_j$. Let $d$ be any size with nonzero principal Hankel determinant, starting with the empty determinant at $d=0$. The nondegenerate pairing $L(FG)$ on polynomials of degree $<d$ gives a unique monic polynomial $Q$ of degree $d$ satisfying $L(X^iQ)=0$ for $0\le i<d$. If $L(X^jQ)$ vanished for all $j\ge d$, the sequence $a_j$ would satisfy the resulting constant-coefficient recurrence and its generating function would be rational. The preceding poles exclude this. Let $j\ge d$ be the first index with $c=L(X^jQ)\ne0$.

In the monic basis $1,\ldots,X^{d-1},Q,XQ,\ldots,X^{j-d}Q$ the two indicated blocks are orthogonal, since each cross term pairs $Q$ against a monomial of degree at most $j-1$. In the second block the entry $L(X^{v+w}Q^2)$ is zero when $v+w<j-d$ and equals $c$ when $v+w=j-d$. Its determinant is therefore $\pm c^{j-d+1}$. This proves that size $j+1>d$ has nonzero determinant and gives arbitrarily large sizes by induction.

## Size from the discrete pole measure

For $n\ge1$ the partial-fraction expansion of the original $g$ gives
$$
b_{4n}=\sum_{\delta\bmod\mu_6} c_\delta x_\delta^n,\qquad
x_\delta=w_\delta^{-24},\qquad c_\delta=-6r_b/w_\delta .
$$
Here $\delta$ ranges over the same primitive lifts. To see the coefficient directly, differentiate the original sum of normalized zeta functions at the conductor points. Derivatives of order at least two have their absolutely convergent lattice partial fractions. Rotation sends $r_b$ to $\epsilon r_b$ and $w_\delta$ to $\epsilon w_\delta$, so the six terms give the displayed coefficient. Number the nodes by increasing $|\delta|$. The elementary bound $O(R^2)$ for the number of Eisenstein integers of modulus at most $R$ gives $|x_k|\le C k^{-12}$. Also $\sum_k |c_k x_k^u|<\infty$ for every $u\ge1$.

Finite truncation and Cauchy–Binet express the determinant as a sum over $k_1<\dots<k_s$ with the squared Vandermonde of the chosen nodes. In absolute value this factor is at most
$$
(2C)^{s(s-1)}\prod_{i=1}^{s}i^{-24(s-i)} .
$$
The remaining products of the absolute weights sum to at most $(\sum_k|c_k x_k^u|)^s$. Absolute convergence allows passage to the infinite measure. Finally $\sum_{i=1}^s(s-i)\log i=\tfrac12s^2\log s+O(s^2)$, as claimed.

This argument applies to the meromorphic function $g$ itself. The [window Abel-coordinate calculation](2026-12-05-window-abel-coordinates-for-the-complete-ramified-test.md) instead treats a logarithmic primitive with a continuous real measure. For a split prime $p=6h+1$, failure of finiteness of the whole original primary group forces the order-four Mellin zero and in particular $b_{4h}\in p\mathbf Z_p$ for all sufficiently large such $p$. A divisibility estimate combining these individual indices in the same nonzero determinant remains open. The nonzero sizes proved above impose no distribution requirement on the primes.
