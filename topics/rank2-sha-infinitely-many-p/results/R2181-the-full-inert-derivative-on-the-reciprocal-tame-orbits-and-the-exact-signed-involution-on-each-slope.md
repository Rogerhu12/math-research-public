# R2181 — The full inert derivative on the reciprocal tame orbits and the exact signed involution on each slope

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-full-inert-derivative-on-the-reciprocal-tame-orbits-and-the-exact-signed-involution-on-each-slope.md)。以下保留全部证明正文。

# The full inert derivative on the reciprocal tame orbits and the exact signed involution on each slope

Let $p$ be any sufficiently large good inert prime for the coefficient-$225$ curve, $K=\mathbf Q(\delta)$, $\delta^2=-3$, $e=p+1$, $N=e/6$, and $g=(1+p\delta)/(1-p\delta)$. Use the true degree-$90$ sections $C,B$ on $E_1$ and the inverse-pullback marking of the [bounded all-depth table](../notes/2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md). Thus $F=D_C/D_B$, $F(0)=0$, and $F'(0)\ne0$ is equivalent to finiteness of the entire usual $p$-primary group. The reference is normalized at the origin as there.

The [first-digit reflection](../notes/2026-12-11-the-true-inert-weight-reflection-and-the-carry-free-transport-of-the-complete-mixed-angular-table.md) uses complementary ordinary Taylor coefficients of the degree-$360$ mixed pair. Here we work directly on the degree-$90$ graph of the complete signed coordinate. Its reciprocal measure will have mass $-2\delta F'(0)$ in characteristic zero. The number of its support orbits is bounded by $\lceil(p+1)/12\rceil$ at every precision.

## The missing wild characters before summing the tame slopes

Let $\lambda$ be one of the $e$ Teichmüller units of norm $-1$ in $K_p$. For the pair $R,S$ equal to $C,B$ or $B,B$, define the actual single-slope coefficients
$$
 b_{h,\lambda}^{R,S}(j)=\frac1{p^h}
       \sum_{x\in\mathcal O_K/p^h} R(x/p^h) S(\lambda g^j x/p^h),
 \qquad j\in\mathbf Z/p^{2h-1}.
$$
Use the same integral lifts in both terms and the rigid unitary frames of the graph. By the individual-correspondence identity (2) of the bounded table, each coefficient belongs to one fixed finite old alphabet. The [algebraic old action](../notes/2026-12-10-a-fixed-split-prime-divisor-series-and-holomorphic-theta-coefficients-for-the-original-first-derivative.md) is over $K$. Its finite alphabet has good integral reduction at every retained prime. In particular the coefficients lie in $\mathcal O=\mathcal O_{K_p}$. We use $b_{h,\lambda}(\tau)=\sum_j b_{h,\lambda}(j)\tau^j$ in the cyclic group ring, omitting the pair in formulas applying to both.

On the entire $p^h$ grid, the possible eigenvalues of the wild generator are $1$ and the roots of exact order $p^{2i-1}$ for $1\le i\le h$. No tame projection is needed for this support assertion. Indeed a point of exact grid order $p^i$ can be written $x/p^i$ with $x$ a unit, since $p$ is inert. Its orbit on the underlying labels under $g$ has length $p^{i-1}$. The action on the fibers above this orbit is monomial. The stabilizing power translates the chosen lift by an integral vector, since $g^{p^{i-1}}=1+p^i u_i$ with $u_i\equiv2\delta\bmod p$. The rigid translation law gives a character of exact order $p^i$: its coefficient modulo $p$ is, up to the orientation sign, $90[u_i x,x]/2$, with $[v,w]=(\bar v w-v\bar w)/\delta$. It is a unit because $[\!u_i x,x]\equiv-4N_Kx\bmod p$. Equivalently this is the primitive stabilizer in the [signed finite-spectrum calculation](../notes/2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md). Every eigenvalue on that cycle has $p^{i-1}$th power of exact order $p^i$, hence itself has order $p^{2i-1}$. The origin supplies the sole invariant line. Pairing against a given slope changes the vectors in this coefficient, without introducing new eigenvalues.

Write $Y=\tau-1$ and set
$$
 P_h(\tau)=\prod_{i=1}^{h-1}\Phi_{p^{2i}}(\tau),\qquad
 \Psi_h(\tau)=(\tau-1)\prod_{i=1}^h\Phi_{p^{2i-1}}(\tau).
$$
As polynomials, $P_h\Psi_h=\tau^{p^{2h-1}}-1$. The character support just proved implies
$$
 b_{h,\lambda}(\tau)=P_h(\tau)a_{h,\lambda}(\tau)
               \pmod{\tau^{p^{2h-1}}-1},
 \qquad a_{h,\lambda}\in\mathcal O[\tau]/(\Psi_h).                     \tag{1}
$$
Polynomial division by the monic $P_h$ is integral and the remainder vanishes at all its distinct roots. The quotient in (1) is therefore determined modulo $\Psi_h$.

Projection to level $h-1$ sends $b_{h,\lambda}$ to $p b_{h-1,\lambda}$ for each individual slope. Summing the $p^2$ lifts of the wild index kills the top primitive stratum by its eigenvalue order. On the grid divisible by $p$ the rigidified values are exactly those at the preceding level, with the same Teichmüller slope. The summation and the two graph normalizations give $p^2/p=p$. Also $P_h$ maps to $p P_{h-1}$ in that cyclic group ring. Cancellation in the polynomial presentation gives compatibility of $a_{h,\lambda}$ modulo $\Psi_{h-1}$. These distinguished moduli tend to zero in the $(p,Y)$-adic topology. Completeness and closedness of their principal ideals give one signed row
$$
                 a_\lambda^{R,S}(1+Y)\in\mathcal O[[Y]]
$$
with exactly the reductions (1). Its augmentation is $R(0)S(0)$: at the first level the wild average kills every nonzero grid stratum and its value at the origin is $p/p$ times the stated product, independently of the slope.

## The involution including the reciprocal factor from signed division

Complex conjugation is the nontrivial automorphism on $K_p$. The original data are real. On the graph it takes $(\lambda,j)$ to $(\bar\lambda,-j)$, so $\overline{b_{h,\lambda}(\tau)}=b_{h,\bar\lambda}(\tau^{-1})$, where the bar on a series conjugates its coefficients only. Set
$$
 E_h=\deg P_h=\frac{p(p^{2h-2}-1)}{p+1},\qquad
 E_\infty=-\frac p{p+1}\in\mathbf Z_p.
$$
The exact reciprocal identity $P_h(\tau^{-1})=\tau^{-E_h}P_h(\tau)$ gives
$\overline{a_{h,\lambda}(\tau)}=\tau^{-E_h}a_{h,\bar\lambda}(\tau^{-1})$ modulo $\Psi_h$. Replacing $h$ by larger levels and then passing to the limit is valid since $E_h\to E_\infty$ in $\mathbf Z_p$ and $z\mapsto(1+Y)^z$ is continuous into the completed algebra. The centered signed rows
$$
              A_\lambda^{R,S}(\tau)=\tau^{E_\infty/2}a_\lambda^{R,S}(\tau)
$$
therefore satisfy
$$
              \overline{A_\lambda^{R,S}(\tau)}
                            =A_{\bar\lambda}^{R,S}(\tau^{-1}).          \tag{2}
$$
For $\partial=\tau\,d/d\tau$, all $a_{\lambda,k}^{R,S}=(\partial^k A_\lambda^{R,S})(1)$ are integral, and (2) gives $\overline{a_{\lambda,k}^{R,S}}=(-1)^k a_{\bar\lambda,k}^{R,S}$.

The unaveraged cyclic data also give direct precision estimates for these derivatives. Use any integral polynomial lift $a_{h,\lambda}$ in (1) and multiply by $\tau^{E_\infty/2}$ before taking its derivative. The answer is independent of the lift modulo $p^{h-1}$ for every order $k$, and modulo $p^h$ for $k<p$. In fact all Euler derivatives at $\tau=1$ of $\Phi_{p^{2i-1}}(\tau)=\sum_{b=0}^{p-1}\tau^{bp^{2i-2}}$ are divisible by $p$ for $i\ge2$, including value $p$ at order zero. For $i=1$ the power sum is also zero modulo $p$ at orders $1,\ldots,p-2$. A nonzero derivative of $\Psi_h$ at one must differentiate $\tau-1$ at least once, so $k<p$ leaves at most $p-2$ derivatives for the first cyclotomic factor. The product rule proves the assertion for every multiple of $\Psi_h$ by an integral series.

For the mixed pair write simply $a_{\lambda,1}=a_{\lambda,1}^{C,B}$. Its zero augmentation makes the half-exponent centering immaterial in degree one. Since $P_h(1)=p^{h-1}$ and $\Psi_h'(1)=p^h$, (1) gives the more direct formula
$$
     a_{\lambda,1}\equiv p^{1-h}
       \sum_{j\bmod p^{2h-1}}\widetilde j\,b_{h,\lambda}^{C,B}(j)
                                                   \pmod {p^h}.        \tag{3}
$$
The right side is integral for each individual $\lambda$. One may choose any integer lifts $\widetilde j$, as changes before division are multiples of $p^{2h-1}$. For the division in (3), the derivative of a group-ring representative of (1) may also change by a multiple of $p^{2h-1}$, and the constant of the quotient is zero. These are the only additional errors.

## A rational $p$-adic measure on the fixed tame coset

For either pair and $k\ge0$, let $\epsilon_k$ equal one for even $k$ and $\delta$ for odd $k$. The $N$ possible values $t=\bar\lambda^6$ are exactly the Teichmüller roots of $t^N=-1$. Put
$$
 b_k^{R,S}(t)=\frac16\sum_{\bar\lambda^6=t}
                {\rm Tr}_{K_p/\mathbf Q_p}(\epsilon_k a_{\lambda,k}^{R,S}),
 \qquad
 M_i^{(k;R,S)}=\frac1N\sum_{t^N=-1} b_k^{R,S}(t)t^i .
$$
The weights lie in $\mathbf Z_p$. Since $\epsilon_k a_{\lambda,k}^{R,S}$ and $\epsilon_k a_{\bar\lambda,k}^{R,S}$ are conjugates, and $\lambda\bar\lambda=-1$, the weights at $t$ and $t^{-1}$ agree exactly. Consequently the moments belong to $\mathbf Z_p$ and obey
$$
 M_{-i}^{(k;R,S)}=M_i^{(k;R,S)},\qquad
 M_{i+N}^{(k;R,S)}=-M_i^{(k;R,S)}                                    \tag{4}
$$
for every integer $i$, as equalities in characteristic zero.

Take $M_i=M_i^{(1;C,B)}$. Summing (1) over all slopes recovers the actual signed row of the bounded table, before the common centering. For the sum of the mixed rows the identity there is $a^{C,B}(\tau)=F(\tau^{-1}-1)a^{B,B}(\tau)$, with $a^{B,B}(1)=e$. Its derivative is $-e F'(0)$ at one. By (2) this derivative is purely imaginary. The normalization $6N=e$ now gives exactly
$$
                            M_0=-2\delta F'(0).                         \tag{5}
$$
In particular one obtains all $M_i\bmod p^h$ from the same level $h$ of the fixed old mixed table by (3). No additional tame support enters at higher precision.

Finally let $L=\lceil N/2\rceil$ and form $K_{ij}=M_{i+j}+M_{i-j}-{\bf1}_{i=j}M_0$ for $1\le i,j\le m$. Before diagonal subtraction this is an integral Gram matrix of $t^i+t^{-i}$, with an overall factor $1/2$, summed on the $L$ inversion orbits of $t^N=-1$. Its rank over $\mathbf Q_p$ is at most $L$. Thus $K$ has rank at most $L$ when the usual primary is infinite, and at least $m-L$ when it is finite, by (5). For $m>2L$ this is an exact full-primary rank distinction over $\mathbf Q_p$. If $M_0$ is divisible by $p^h$ and $m>L$, the determinant of $K$ is divisible by $p^{h(m-L)}$: in the expansion of $\det(G-M_0 I)$ all principal minors of $G$ of order exceeding $L$ are identically zero. The same statement holds for any integral matrix agreeing with $K$ modulo $p^h$, by reducing $G$ to Smith form or expanding its determinant after an entrywise $p^h$ perturbation. These local results leave open cross-prime nonvanishing of the original mass.
