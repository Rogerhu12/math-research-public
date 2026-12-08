# R1 — Exact ordinary native joint-image exponent and its global denominator obstruction

**Proved intermediate result; not a Sha finiteness proof.** This concerns the actual even native jets of the fixed Gaussian curve \(E:y^2=x^3-x\) used in R32–R37 (R34, first paragraph), not the diagonal logarithmic-coordinate lattice. For the full joint image of the rational dilation pool, the universal annihilator can be much larger than the scalar lcm even at primes where the pool generates the full local unit group. We compute an exact local exponent, identify a cyclic native test vector, and give a global \(\gg J\log J\) lower bound for the logarithm of the universal annihilator. This does not give a lower bound on the denominator of either *particular* original row \(f_{137},f_{219}\), which may lie in the integral image by the actual arithmetic input of R32.

## 1. Setup and statement

Let \(p\ge5\), \(p\equiv1\bmod4\), and let \(t=-x/y\) on the actual curve \(E\). For \(J\ge1\) set
\[
 L_J=t^2\mathbf Z_p[t^2]/(t^{2J+2}).
\]
For \(b\in\mathbf Z_p^\times\) use the actual formal endomorphism \([b]\), acting by substitution, and write \(\Delta_b=[b]^*-1\). Integral multiplication by a \(p\)-adic integer is defined by coefficientwise completion from integer multiplication; equivalently this is the usual endomorphism action on the ordinary formal group. The odd formal inverse \(t\mapsto-t\) makes \(L_J\) stable. Fix a finite pool \(B\subset\mathbf Z_p^\times\) which generates the full group topologically, and \(r\ge1\). Define
\[
 Q_{p,J,r}=L_J/\sum_{b\in B}\Delta_b^r L_J,\qquad
 m=\lfloor 2J/(p-1)\rfloor.
\]
Suppose \(1\le m<p\). Put
\[
 \lambda_j=(1+p)^{j(p-1)}-1,\quad u_j=\lambda_j/p\quad(1\le j\le m),\qquad
 P_m(Z)=\prod_{j=1}^m(Z-\lambda_j).
\]
Then there is an integral module isomorphism
\[
 Q_{p,J,r}\simeq \mathbf Z_p[Z]/(Z^r,P_m(Z)).
 \tag{1}
\]
In particular its order is \(p^{rm}\), its minimum number of generators is \(\min(r,m)\), and its annihilator is exactly \(p^e\mathbf Z_p\), where
\[
 e=\max_{0\le i<r}\bigl(m+i-v_p(h_i(u_1^{-1},\ldots,u_m^{-1}))\bigr).
 \tag{2}
\]
Here \(h_i\) is the complete homogeneous symmetric polynomial of degree \(i\), \(h_0=1\), and \(v_p(0)=+\infty\). Thus \(m\le e\le m+r-1\); for \(r=1\) the quotient is cyclic of order \(p^m\). For \(r=2\), \(e=m+1\) precisely when \(\sum_{j=1}^m j^{-1}\ne0\bmod p\), and otherwise \(e=m\). For any \(r\), \(e=m+r-1\) precisely when \(h_{r-1}(1,1/2,\ldots,1/m)\ne0\bmod p\). The statements also hold after an unramified coefficient extension, with the same exponent and module length (not the same cardinality if the residue field is larger).

## 2. The actual tame decomposition and joint image

The \((p-1)\)-st roots of unity act integrally on the formal disk. There is an integral odd parameter
\[
 \tau(t)=\frac1{p-1}\sum_{\omega\in\mu_{p-1}}\omega^{-1}[\omega](t).
\]
Its linear coefficient is one, so its inverse is integral, and \(\tau([\omega_0](t))=\omega_0\tau(t)\) by reindexing the sum. Thus even jets have the integral direct decomposition by the residue of the even exponent modulo \(p-1\). In particular the trivial tame summand is freely spanned by \(U,U^2,\ldots,U^m\), where \(U=\tau^{p-1}\). All operators commute with this decomposition.

On a nontrivial tame summand of character \(\chi\), some \(b\in B\) has \(\chi(\omega(b))\ne1\). The matrix of \(\Delta_b\) in the increasing \(\tau\)-power basis is triangular with diagonal \(b^k-1\); all these diagonal entries are units on this summand. Consequently \(\Delta_b^r\) is invertible there. This part of the joint quotient is zero.

On the trivial summand the action of \(b\) equals the action of its principal-unit component. Let \(a=1+p\), \(D=\Delta_a\). For every \(u\in1+p\mathbf Z_p\), write \(u=\lim a^{n_j}\) with nonnegative integers \(n_j\). The identity
\[
 [a^{n_j}]^*-1=D\sum_{k=0}^{n_j-1}([a]^*)^k
\]
and compactness of the space of integral finite matrices show \(\Delta_u=D A_u\) with \(A_u\) an integral operator commuting with \(D\) (take a convergent subsequence of the sums). Continuity of the substitution action holds coefficientwise on each fixed finite jet. If \(u\) generates \(1+p\mathbf Z_p\), reverse the argument, giving \(D=\Delta_u A'_u\) with commuting integral operators. Because the pool generates, at least one of its principal components generates the principal units (otherwise all belong to \(1+p^2\mathbf Z_p\)). Taking powers proves
\[
 \sum_{b\in B}\Delta_b^r L_{J,\mathrm{triv}}=D^r L_{J,\mathrm{triv}}.
 \tag{3}
\]
This is the finite native version of the characterwise ideal in R32 (5); it does not rely on the existence of a *single* generator in the pool.

## 3. Cyclicity in the actual native lattice

The formal group of this curve at \(p\equiv1\bmod4\) has height one, so
\([p](t)=c t^p+O(t^{p+1})\bmod p\), \(c\in\mathbf F_p^\times\). Here the height-one assertion follows from good ordinary reduction of the \(j=1728\) curve at split primes. The same leading term holds in \(\tau\) since the coordinate change is strict. The formal group addition formula then gives
\[
 [1+p](\tau)=\tau+c\tau^p+O(\tau^{p+1})\bmod p.
\]
It commutes with the tame action, so on \(U\) the first nonlinear term is
\[
 [1+p]^*U=U+(p-1)cU^2+O(U^3)\bmod p.
\]
For \(1\le j<m\) the first term of \(D U^j\) modulo \(p\) is \(j(p-1)cU^{j+1}\), a nonzero coefficient because \(m<p\). Thus the \(m\) vectors \(U,DU,\ldots,D^{m-1}U\) form an integral basis of the trivial tame jet (their mod-\(p\) leading terms have consecutive degrees and unit coefficients). This is a cyclic vector in the actual lattice, not a choice of rational logarithmic eigenbasis. The characteristic polynomial of \(D\) is \(P_m\), by the triangular native matrix, since the diagonal entries in \(\tau\)-degrees \(j(p-1)\) are \(\lambda_j\). Cayley–Hamilton and the basis just constructed identify the trivial tame lattice with \(\mathbf Z_p[Z]/(P_m)\) by \(F(Z)\mapsto F(D)U\). Combining with (3) proves (1).

The lifting-the-exponent formula (or binomial expansion) gives \(v_p(\lambda_j)=1\) and \(u_j\equiv-j\bmod p\) for \(j<p\). Therefore \(\det D^r\) has valuation \(rm\). Reducing (1) modulo \(p\) gives \(\mathbf F_p[Z]/(Z^r,Z^m)\), of dimension \(\min(r,m)\).

## 4. Exact exponent and the actual original-row test

In \(A_r=\mathbf Z_p[Z]/Z^r\), \(P_m\) is invertible after tensoring with \(\mathbf Q_p\). The least \(e\) for which \(p^e\) kills \(A_r/(P_m)\) is the least \(e\) such that \(p^e\in P_m A_r\); equivalently \(p^e/P_m\) is integral modulo \(Z^r\). Expanding its reciprocal gives
\[
 \frac1{P_m(Z)}=
 \frac{(-1)^m}{\prod_j\lambda_j}
 \sum_{i=0}^{r-1}p^{-i}h_i(u_1^{-1},\ldots,u_m^{-1}) Z^i
 \pmod {Z^r}.
\]
This proves (2), all its asserted bounds and its endpoint criterion by reduction modulo \(p\). It also shows that the class of the actual vector \(U\) has order exactly \(p^e\) in the quotient.

For either original even integral germ \(f_d=D_E\log R_d\) in R32, take its centered jet, project to the trivial tame summand and write it in the above integral cyclic basis as \(F_d(D)U\), \(\deg F_d<m\). The exact test for that jet to belong to the sum of all original rational dilation images is
\[
 \frac{F_d(Z)}{P_m(Z)}\in \mathbf Z_p[Z]/Z^r
 \quad\text{inside }\mathbf Q_p[Z]/Z^r,
 \tag{4}
\]
with base extension to the actual unramified old marking field if needed. This follows directly from (1), and does not replace the actual \(F_d\) by \(1\). The arithmetic input in R32 gives (4) for \(r=2\) unconditionally and for \(r=4\) under original usual-primary infinity; no converse from one finite jet is asserted. In particular one must analyze the particular numerators in (4). The universal exponent (2) is not their denominator lower bound.

## 5. Global consequence for the actual R37 pool

Use exactly the pool \(B_X\) of R37: primes \(b\equiv1\bmod N\) in \([(\log X)^C/2,(\log X)^C]\), \(C>18\), \(J=\lfloor X^a\rfloor\), \(a>0\) fixed. Let \(\mathcal L_J=t^2\mathbf Z[t^2]/t^{2J+2}\) and let \(\mathcal D_{J,r}\) be the least positive integer annihilating the quotient of \(\mathcal L_J\) by \(\sum_{b\in B_X}\Delta_b^r\mathcal L_J\). The formal law for the integral Weierstrass model is integral and \(\Delta_b\) has nonzero rational diagonal at every positive degree; hence this is a finite quotient and \(\mathcal D_{J,r}\) exists.

For split primes \(J^{2/3}<p\le J^{3/4}\), we have \(1\le m<p\) for large \(J\). The uniform tame-generation large-sieve argument of R32/R37, applied on dyadic subblocks \([U,2U]\), removes at most \(U^{2/C+o(1)}\) primes in each subblock. For clarity, this follows from products of \(\lfloor2\log U/\log y\rfloor\) distinct pool elements with \(y=(\log X)^C\): the distinct set lies in \([1,U^2]\), has cardinality \(U^{2-2/C+o(1)}\), and a bad tame prime forces squared additive Fourier energy at least the square of that cardinality. The additive large sieve bounds the total by \(5U^2\) times the cardinality. The same products are distinct modulo \(p^2\), and have cardinality exceeding \(p-1\); hence not all pool elements can be Teichmüller modulo \(p^2\). This pays principal-unit generation on every such block. Pool elements themselves are much smaller than \(p\), so are units. The argument is uniform since \(\log U\asymp\log X\).

Localizing the integral jet quotient at any retained ordinary prime gives exactly (1). In particular \(v_p(\mathcal D_{J,r})\ge m\). By the prime number theorem in the progression \(1\bmod4\) and partial summation,
\[
\begin{aligned}
 \log\mathcal D_{J,r}
 &\ge\sum_{\substack{J^{2/3}<p\le J^{3/4}\\p\equiv1\bmod4\\ B_X\text{ generates}}}
              \lfloor 2J/(p-1)\rfloor\log p\\
 &\ge (1/12+o(1))J\log J .
\end{aligned}
\]
Indeed the prime sum \(\sum\log p/(p-1)\) in that progression over the indicated interval is \((1/24+o(1))\log J\). The floor error is \(O(J^{3/4})\). The removed primes' weighted contribution on a block is \(O(J\,U^{2/C-1+o(1)}\log U)\), whose sum is \(o(J)\).

By contrast R37 gives logarithm \(O_r(J)\) for the scalar lcm of the gcds of \((b^{2k}-1)^r\) for \(1\le k\le J\), since it divides the lcm for all exponents up to \(2J\). Thus **even the full pool joint image** cannot be treated as if it were diagonal in an integral lattice. The effect is not confined to the single-\(b\) shifted minors of 9336b16f/e643a9b1. Our universal bound does not contradict R38/R77 type results for a special arithmetic source, or joint images with additional non-rational directions. It isolates why the numerator cancellations of those actual sources are indispensable.

## Sources and scope

R32, commit 46fab499cfa58a69cb87482e519ea0d18d93b64f, §“The integral ideal and the full original formal germ”; R34, commit 621a72a7, actual curve and even germs; R37, full file at commit f5766f929f065ab0c5d39383efa3c3264ff34bba. We use their stated arithmetic interface only for the actual-source interpretation (4), not for the universal quotient theorem, proved above. The large sieve is the usual additive large sieve (also Pappalardi, Canadian Mathematical Bulletin 38 (1995), 465–468, Lemma 2). No unpublished external assertion or unverified Lean theorem is used in this proof.

Neither original infinite-prime claim nor whole Sha finiteness is established. The remaining problem is to prove original numerator nonvanishing at unbounded study primes, or obtain a quantitative argument for the actual source rather than a universal denominator.
