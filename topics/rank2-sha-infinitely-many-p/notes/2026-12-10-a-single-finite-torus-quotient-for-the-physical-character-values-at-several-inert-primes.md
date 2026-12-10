# A single finite torus quotient for the physical character values at several inert primes

Take $C=s_{225}$ and the normalized degree-ninety reference $V=a_{5625}/a_{5625}(0)$. For a finite nonempty set of the sufficiently large good inert study primes put
$$
 N=\prod_{p\in P}p^{h_p},\quad e_p=2h_p-1,\quad
 M=\prod_{p\in P}p^{e_p},\quad m_p=p^{e_p},\qquad h_p\ge1 .
$$
Use the actual integral norm-$N^2$ shell $\mathcal V_N$ modulo twelve left units, and its signed level-$180$ evaluations $w_{A,B}(Q/N)$ for $A,B\in\{C,V\}$. The origin values are $C(0)=0$, $V(0)=1$. These are the two different old tensors in [the common conic denominator and simultaneous physical quotient](2026-12-10-a-common-denominator-for-every-conic-angle-and-simultaneous-approximants-to-the-original-hankel-entries.md). Their values are in $K=\mathbf Q(\sqrt{-3})$, integral outside a fixed old set, uniformly bounded at infinity. We keep this coefficient field.

### The integer polynomials and all the missing components

At each $p\mid N$ the right kernel of $Q$ at modulus $p^{2h_p}$ has slope
$\theta=\theta_{0,p}\epsilon_p g_p^{j_p}$ with $\epsilon_p\in\mu_{p+1}$, $j_p\bmod m_p$, $\theta_{0,p}$ a Teichmüller element of norm $-1$, and $g_p=(1+p\sqrt{-3})/(1-p\sqrt{-3})$. Changing the choice of $\theta_{0,p}$ changes only $\epsilon_p$. Define $0\le t_Q<M$ by $t_Q\equiv-j_p(Q)\pmod {m_p}$ at every study prime. Set
$$
 A(X)=\sum_{Q\in\mathcal V_N} w_{C,V}(Q/N)X^{t_Q},\qquad
 B(X)=\sum_{Q\in\mathcal V_N} w_{V,V}(Q/N)X^{t_Q}.                 \tag{1}
$$
The sign of the exponent keeps the target in the first slot of the bilinear graph. In particular on a single prime the target coordinate appears at $X$, not $X^{-1}$. The fixed old denominator can be cleared on both polynomials if desired. Their individual coefficient $\ell^1$-norms at both embeddings are $O_{C,V}(N^2\prod_{p\mid N}(1+1/p))$, and their degrees are below $M$.

Define the monic integer polynomial
$$
 U_N(X)=\prod_{\substack{d\mid M\\
               \text{some }p\mid d\text{ has }2\mid v_p(d)}}
                    \Phi_d(X).
$$
Then $A_0=A/U_N,\ B_0=B/U_N$ are polynomials over the same old integer ring. They satisfy
$$
 \deg A_0,\deg B_0 <\prod_{p\mid N}\frac{p^{2h_p}+p}{p+1},\qquad
 A_0(1)=0,\qquad B_0(1)=(-1)^{\sum h_p}\prod_{p\mid N}(p+1).       \tag{2}
$$
Here the degree inequality includes the zero numerator. The logarithmic Mahler measures of the nonzero polynomials at each complex place are unchanged by the division and are at most $\log|\mathcal V_N|+O_{C,V}(1)$. Coefficientwise $\ell^1$ bounds before division do not require bounding individual coefficients of these cyclotomic quotients.

We prove the *mixed*-conductor divisibilities. On one $p$-shell, first leave all $p+1$ tame labels unaveraged. For any old input tensor $A'\otimes B'$ the slope function is the bilinear graph $p^{-h}\sum_x A'(x/p^h)B'(\theta x/p^h)$, times $(-1)^h$ for the signed level action. For arbitrary old tensors use linearity. The full norm-one group acts by rigidified transport in the second slot. On the order-$p^a$ stratum of the finite grid ($1\le a\le h$), its principal generator raised to $p^{a-1}$ acts on the fibers by primitive $p^a$th roots. This is the physical half-Weil pairing with the unit norm of the primitive coordinate on that stratum, as in [the complete finite-flat spectrum, proof of (4)](2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md). Evaluating a smaller stratum in the larger grid gives the same transport, since the argument $x/p^h$ is the same marked torsion point. Every eigenvalue of the principal generator on this stratum therefore has exact order $p^{2a-1}$. At the origin its eigenvalue is one. This proof concerns the principal action before projecting onto any tame eigenspace. Consequently every slope character of exact principal order $p^{2i}$ for $1\le i<h$ is absent, for **all** tame characters.

Identify the set of slopes modulo $p^k$ with the isotropic projective lines of the Hermitian form on the fixed integral rank-two module at this level. Each such line has its first coordinate a unit, because the norm of a nonzero residue-field coordinate at an inert prime is nonzero. The filtration of this boundary set first records the $p+1$ directions modulo $p$, then the principal digits. For a function on the slopes modulo $p^{2h}$, absence of the complete stratum of principal order $p^{2i}$ is equivalent to equality of its two conditional averages at levels $p^{2i}$ and $p^{2i+1}$ (inflating the coarser average to compare them). Indeed the quotient of these two finite-dimensional function spaces consists exactly of the characters of that order with arbitrary tame part. Averages here are arithmetic means on the finite fibers in characteristic zero. This description is invariant under any permutation preserving the reduction maps and the equal fiber sizes.

Fix now all the kernel lines at the other primes, including their tame coordinates. Their unique primitive right factor $Q'$ up to left units has norm $(N/p^h)^2$. As $Q_p$ ranges through the primitive $p^{2h}$ shell, $Q=Q_pQ'$ ranges precisely once over the remaining vertices. This is the same coprime kernel factorization as [the simultaneous conic formula (2)](2026-12-10-simultaneous-local-tangents-of-one-global-marked-conic-point-and-the-split-place-height-bound.md), choosing the other primes as the right factor. The input tensor at $p$ is then replaced by the fixed old translate through $Q'/(N/p^h)$, as follows from the signed pullback law. The map from the kernel of $Q_p$ to that of $Q$ is projective multiplication by $Q'^{-1}$ at $p$. The matrix is integral and invertible there and preserves the form up to a unit. It therefore gives bijections of the isotropic projective lines at *every* precision, commuting with all reduction maps. It preserves the missing full strata just identified, even though it can change individual characters. The result holds for every fixed choice of the other lines. Averaging the tame labels and taking any characters whatsoever in the other variables still gives zero on each of the missing $p$ strata.

By the Chinese remainder theorem a character of the cyclic label group of order $d\mid M$ has exact local principal order $p^{v_p(d)}$. Hence its evaluation in (1) vanishes at every root of $U_N$, jointly in all components. Monic polynomial division is integral, also when two distinct cyclotomic factors have nonunit resultant: after all their distinct characteristic-zero roots are known to be zeros, division by their single monic product leaves integral coefficients and zero remainder. The number of roots retained is the product of $1+\sum_{i=1}^{h_p}\varphi(p^{2i-1})=(p^{2h_p}+p)/(p+1)$. Further $U_N(1)=\prod p^{h_p-1}$ since cyclotomic factors of non-prime-power index have value one at $1$. The whole evaluation functional is an eigenvector for every primitive even sphere, with eigenvalues $c_{p,h}=(-p)^h(1+1/p)$, as verified in the common denominator source independently of the two input tensors. Thus $A(1)=0$ and $B(1)=\prod c_{p,h_p}$. These give (2).

The multivariate signed lattice also gives a coefficient bound after division. Form $\mathcal A,\mathcal B$ from (1) using the separate variables $X_p$ and representatives $0\le (-j_p\bmod m_p)<m_p$ in each exponent. For a fixed coefficient in *all other variables*, both univariate polynomials are divisible by $P_{p,h}(X_p)=\prod_{i<h}\Phi_{p^{2i}}(X_p)$ by the conditional argument above. Dividing successively by these monic products therefore gives integral $\mathcal A^\sharp,\mathcal B^\sharp$ with degree in $X_p$ less than $\deg\Psi_{p,h}$. Divisions in other variables preserve the conditions by polynomial identities over the coefficient field. In the original signed finite tensor lattice the equations are
$
    (\mathcal A,\mathcal B)=
        \left(\prod_{p\in P}P_{p,h_p}(X_p)\right)
                      (\mathcal A^\sharp,\mathcal B^\sharp).
$
These hold for the polynomial representatives themselves. The logarithm of the maximum of one and their two post-division coefficient $\ell^1$-norms is
$
 \ll_{C,V}\log(2|\mathcal V_N|)
                  +\sum_{p\mid N}(h_p-1)^2\log(2p).                 \tag{2a}
$
Indeed in degree below $m_p$ division by $\Phi_{p^{2i}}$ uses the truncated series $(1-X_p^{p^{2i-1}})\sum_{a\ge0}X_p^{a p^{2i}}$. Its relevant $\ell^1$-norm is at most $2(1+m_p/p^{2i})$. Multiply these bounds over $i<h_p$, noting $\sum_{i<h_p}(2h_p-1-2i)=(h_p-1)^2$, and use the original coefficient norm from (1). For bounded shell depths (2a) is $O_{C,V,\max h_p}(\log(2N))$. This polynomial coefficient estimate is stronger than a Mahler-measure estimate for the separate variables. If a single-variable representative with this coefficient bound is desired, substitute $X_p=X^{v_p^*}$ with $v_p^*=1\bmod m_p$, $v_p^*=0\bmod M/m_p$, and reduce exponents modulo $M$. The coefficient $\ell^1$-norm cannot increase. At every simultaneous character with only retained local orders the quotient of these two specialized polynomials gives the original finite quotient wherever its reference value is nonzero. This representative has degree below $M$; the better univariate degree in (2) was obtained by the other division.

### The physical quotients on the one-prime faces

Write $G_N=A_0/B_0$. For a given $p\in P$ let $h=h_p$ and $\Psi_{p,h}(X)=(X-1)\prod_{a=1}^h\Phi_{p^{2a-1}}(X)$. For every primitive root of order $p^{2a-1}$, $1\le a\le h$, and also at $1$, there is the exact equality
$$
                    G_N(\zeta)=F_p(\zeta-1),                         \tag{3}
$$
where $F_p=D_C/D_V$ is the bounded *physical* angular quotient used to read the original Hankel entries. Fix the corresponding embedding in $\overline{\mathbf Q}_p$. The denominator $B_0(\zeta)$ is nonzero on those roots. To see this, reverse the order of the right factors and now fix the $p$-kernel. The remaining left spheres act on the whole old evaluation by $\prod_{q\ne p}c_{q,h_q}$. Hence the two sums at a root of order dividing $m_p$ are this same constant times $(-1)^h b_h^{C,V}(\zeta^{-1})$ and $(-1)^h b_h^{V,V}(\zeta^{-1})$. The genuine all-depth bilinear formula gives $b_h^{C,V}(\tau)=F_p(\tau^{-1}-1)b_h^{V,V}(\tau)$. The reference has a nonzero component at each retained eigenvalue by its integral unit coordinate. These identities are [the complete bounded rows and signed division (4)–(5)](2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md), with the cyclic unit frame replaced in both factors by the same invertible reference coordinate. None of the factors of $U_N$ vanishes on this face at a retained root. This proves (3) without any logarithmic approximation.

There is a simultaneous integral version. Put $c_p=\sum_{q\ne p}v_p(q+1)$. If $c_p=0$, $B_0(1)$ is a $p$-unit and $G_N(1+Y)$ is in $\mathcal O_{K,p}[[Y]]$. Equations (2)–(3) and distinguished division yield
$$
       G_N(1+Y)-F_p(Y)\in
                        \Psi_{p,h}(1+Y)\mathcal O_{K,p}[[Y]].         \tag{4}
$$
It is possible to arrange the condition simultaneously, for instance for all the sufficiently large good inert primes in $[Z,2Z]$: divisibility $p\mid q+1$ there would require $q+1$ to be a multiple of $6p$. More generally without the unit condition one always has
$$
       A_0(1+Y)-B_0(1+Y)F_p(Y)
                     \in\Psi_{p,h}(1+Y)\mathcal O_{K,p}[[Y]] .       \tag{5}
$$
We do not assume $B_0(1)$ is a unit in (5). Replacing a representative of $t_Q$ modulo $M$ changes the full raw first derivative by a multiple of $M$ over the old ring and can change its archimedean size. Formulas (1)–(5) use the stipulated least nonnegative representatives and compare genuine values, not a free choice of a first derivative.

### Uniform comparison of all logarithmic derivatives

With $\partial=X\,d/dX$, let $\mu_{p,j}$ be $\partial^j F_p(X-1)|_{X=1}$, equivalently the $j$th ordinary power moment of the physical Amice measure. From (4),
$$
       \partial^jG_N(1)\equiv \mu_{p,j}\pmod {p^{h}}
                          \qquad(j\ge0,\ c_p=0).                     \tag{6}
$$
Indeed $\Psi_{p,h}(X)=(X^p-1)\prod_{i=2}^h\Phi_{p^{2i-1}}(X)$. At $1$ every logarithmic derivative including order zero of the first factor is divisible by $p$, and all such derivatives of each subsequent factor are divisible by $p$ (the nonzero exponents in it are multiples of $p$). The iterated product rule gives $p^h$ for every order. All the logarithmic derivatives at one of a bounded Amice transform are integral. No factorial losses depending on $j$ occur in (6).

For completeness one can retain the same all-orders statement modulo $p^{h-c_p}$ if $h>c_p$. In the completed local power-series ring put $B_* =B_0(1)$. On every retained root, $B_0(\zeta)/B_*$ is the value of an integral unit power series. In fact cancel the pure $p$-factors $\prod_{i<h}\Phi_{p^{2i}}$ from the reference identity on the face. Their substitution at $X^{-1}$ instead of $X$ contributes the monomial $X^{-\sum_{i<h}\varphi(p^{2i})}$. The remaining reference factor is the signed $a_h^{V,V}(X^{-1})$ with $a_h^{V,V}(1)=p+1$. All factors of $U_N$ of index other than a power of $p$ are units in $\mathcal O_{K,p}[[Y]]$, since their constant at $X=1$ is one or a prime different from $p$. The scalar left-sphere factors divided by $B_*$ and these local unit factors differ from a $p$-unit only by the already canceled $p$-factors: explicitly $\prod_{q\ne p}c_{q,h_q}/B_*=\pm\prod_{q\ne p}q^{h_q-1}/(p+1)$ is a $p$-unit. Thus $B_0(X)=B_*U(X)+\Psi_{p,h}(X)H(X)$ for bounded integral $U,H$ near $X=1$ with $U(1)=1$. Distinguished division proves integrality of $H$ after applying the retained-root equality to the integral numerator. It follows from the preceding derivative estimate that every moment of $B_0/B_*$ is integral when $h\ge c_p$. Its moment of order zero is one. By (5), all moments of $(A_0-B_0 F_p)/B_*$ are divisible by $p^{h-c_p}$. In the ring of sequences of logarithmic derivatives at one the product law is binomial convolution. An integral sequence with constant term one has an integral inverse by the triangular product rule, so (6) follows at the stated reduced precision. This last argument concerns the moments, and does not require $B_0(1+Y)/B_*$ to be an integral power series.

Since $F_p(g_p^n-1)=h_n(C)/h_n(V)$ for positive $p+1\mid n$, the same coefficient array controls the native expansions used by those Hankel entries. Infinite usual primary group at $p$ gives $\mu_{p,1}=0$, hence divisibility of $\partial G_N(1)$ to the indicated precision. That derivative can be nonzero in characteristic zero, so dividing $G_N(\exp z)$ by $z^2$ can leave a genuine simple pole. Formula (6) does not discard that contribution to an integer-grid Hankel determinant. The finite Fourier and moment identities, degree bound and common height in this note do not decide the infinitude of study primes with nonzero central derivative.