# Variable Hecke truncation at a true pole

Keep the notation of the [true-pole spectrum theorem](R2119-the-rational-hecke-spectrum-at-a-true-tate-pole.md). In particular $P$ is the actual rational point of $X=X_{\rm ns}^+(p)$, $\ell$ is a true pole, $H=-v_\ell(j(P))/p$ is a positive integer, and $\ell\ge 2p-1$. Let $W$ be any irreducible finite local type contributing to holomorphic differentials on $X$, with the convention of that statement. Thus it has a split-torus line and a nonsplit-normalizer line. Denote by $\mathcal F_W$ the normalized systems of type $W$, counted over $\overline{\mathbf Q}$. Use $t_W$ for the number of these systems on which the rational point has nontorsion projection, using a cuspidal basepoint or equivalently $(T_q-q-1)P$ at any good Hecke prime $q$.

**Theorem (proved).** Uniformly for all sufficiently large $p$, all true poles and all $W$,
$$
 t_W\gg \min\{p,\sqrt{pH}\}.
$$
In particular the rational Hecke orbit spans dimension $\gg\min\{p^2,p^{3/2}\sqrt H\}$ in the rational Mordell–Weil group tensored with $\mathbf Q$. This applies also when the first normalized angular coefficient is a nonunit at the given pole.

## Simultaneous jets of a single finite type

Take $M=\lfloor p/200\rfloor$. The matrix
$$
 \big(a_n(f)\big)_{1\le n\le M,\ f\in\mathcal F_W}
$$
has row rank $M$ over characteristic zero. Here $a_n(f)$ are standard normalized Fourier coefficients at level $p^2$.

Indeed on each complex connected component of the full projective marking curve the underlying modular curve is $X(p)$, of projective index $p(p^2-1)/2$, with $(p^2-1)/2$ cusps. By [Abramovich, *A linear lower bound on the gonality of modular curves* (1996), Theorem 0.1](https://arxiv.org/abs/alg-geom/9609012), its complex gonality is at least $7/800$ times that index. Hence for the divisor $D_0=M\sum_c[c]$ of all cusps on this component one has $h^0(D_0)=1$. Riemann–Roch gives surjectivity of holomorphic differential restriction to length $M$ jets at all these cusps.

On the union of both components the cusps form a single $G=\mathrm{PGL}_2(\mathbf F_p)$-orbit with stabilizer the upper unipotent group $U$ in a suitable marking. The Tate parameter transforms there by the $p$-th roots of unity. Translate this parameter to every cusp. In degree $n$, meaning the coefficient of $t^n\,dt/t$, the space of all jet data is $\mathrm{Ind}_U^G\psi_n$ with $\psi_n$ the corresponding nontrivial additive character for $1\le n\le M$. The character convention may be inverted throughout. Project the surjection onto the $W$-isotypic summand and then take invariants under the diagonal split torus $D$. Both operations are exact. In each degree the target is a line, since $\dim e_n W=\dim W^D=1$, and evaluation at the marked cusp is nonzero on that line. Indeed via Frobenius reciprocity this evaluation on the split line is the additive coefficient of $v_D$. All $e_n v_D$ for $n\ne0$ are nonzero by transitivity of $D$ on these characters and absence of Borel invariants. In fact none of these representations occurs in the permutation representation on $G/B$, which consists of the trivial and untwisted Steinberg representations. The source consists exactly of the split vectors for $f\in\mathcal F_W$ by [the finite-type decomposition](R2119-every-dyadic-inertia-system-in-each-deep-primitive-layer.md) applied to the full projective curve. They have expansions $f(t)\,dt/t$ at this marked cusp after normalization, by the split-torus identification with the cyclic $p^2$-level curve. This proves the rank assertion.

## Two simultaneous valuation bounds

Use the normalized valuation $v(\ell)=1$ on $\overline{\mathbf Q}_\ell$, with an embedding fixed once and for all. At the chosen lift of the actual cusp, write $t_0$ for the parameter of $P$, so $v(t_0)=H$. In a common model of $W$ choose primitive split and nonsplit vectors $v_D,v_N$ as in the true-pole argument, and transport them to each copy indexed by $f$ by sending the split vector to the normalized vector above. Put
$$
 e_n v_N=c_n(W)e_n v_D,\qquad 1\le n<p.
$$
These coefficients are common to the entire block. Indeed the split vector in each copy has first coefficient one and is integral. The transport identifies the stable lattices by primitivity and uniqueness up to homothety since $\ell\nmid |G|$. Thus the nonsplit differential in that copy has integral coefficients $A_n(f)$ and
$$
 A_n(f)=c_n(W)a_n(f)\qquad (1\le n<p).
$$
The angular norm argument of the true-pole statement, averaged over conjugates at the same fixed marked cusp, gives
$$
 \operatorname{mean}_{W'} \sum_{1\le n<p}v(c_n(W')) < (p-1)/2.
$$
The mean runs over the Galois orbit of $W$. Equivalently, use the trace $s_n=\mathrm{tr}(e_ne_N)$, with $v(s_n)=2v(c_n)$ by (3) there after changing the additive generator, since each $e_n v_D$ is primitive by split diagonal transitivity, and take the norm of $\prod_{n=1}^{p-1}p(p+1)s_n$. No factor vanishes, the product is integral and every complex conjugate has absolute value at most $(p(p+1)/(p-1))^{p-1}$ by positivity and the sum bound. The product over frequencies removes the choice of additive generator.

Choose any nonzero $M$-row square minor $\Delta$ of the preceding matrix. Its entries are algebraic integers. For every complex conjugate, Deligne's bound gives $|a_n(f)|\le \tau(n)\sqrt n\le2n$, so Hadamard gives $|\Delta|\le (2M^{3/2})^M$. Taking the norm from a common Galois field containing all systems and finite types yields
$$
 \operatorname{mean}_\sigma v(\sigma\Delta)\le M\log(2M^{3/2})/\log\ell\le 2M.
$$
The conductor and finite-type labeling are Galois equivariant. The two means thus use the same uniform averaging set. By Markov's inequality we can replace $W,\Delta$ by a simultaneous conjugate so that
$$
 \sum_{1\le n<p}v(c_n)\le 2p,\qquad v(\Delta)\le 8M.
$$
The number $t_W$ is unchanged as the rational Hecke support is Galois stable.

## Variable truncation and harmonic accumulation

Put $h=\max(1,\sqrt{p/H})$, and let $b_n=c_n t_0^n/n$ for $1\le n<p$. The minimum $\mu$ of $v(b_n)$ satisfies $\mu\le4Hh$. Indeed one of the first $\lceil h\rceil$ indices has $v(c_n)\le 2p/\lceil h\rceil$, and $p\le Hh^2$. Divide all $b_n$ by one attaining this minimum and write $\beta_n$ for the resulting integral numbers. The largest unit index $n_0$ satisfies $n_0\le4h$ since $v(b_n)\ge Hn$.

For every missing system $f$ the Tate logarithm vanishes,
$$
 \sum_{n\ge1} A_n(f)t_0^n/n=0.
$$
This follows from torsion after projection and uses the cuspidal basepoint at this lift, as all differences of cusps are torsion. Since $A_n(f)$ is integral even beyond the first $p-1$ indices and $v_\ell(n)\le(n-1)/(\ell-1)$, for
$$
 J_0=\lfloor M/(8h)\rfloor,\qquad
 1\le j\le J_0,\qquad N_j=\lfloor M/j\rfloor
$$
the tail after normalization has valuation at least $HM/(3j)$. Indeed $n>N_j$ implies $n>M/j\ge8h$, so $Hn-v_\ell(n)-\mu\ge Hn/3$ for sufficiently large $p$. Consequently
$$
 v\left(\sum_{n\le N_j}\beta_n a_n(f)\right)\ \ge\ HM/(3j)
$$
for every missing $f$.

Write $\mathbf a_i$ for the $i$-th row of the selected square minor. Form the following integral linear combinations of its rows:
$$
 L_j=\sum_{n\le N_j}\beta_n\sum_{d\mid(n,j)}d\,\mathbf a_{nj/d^2}
 \qquad(1\le j\le J_0).
$$
All indices are at most $M$. By the good Hecke relations each entry is $a_j(f)\sum_{n\le N_j}\beta_n a_n(f)$, so on each missing column its valuation is at least $HM/(3j)$. The row operation coefficients, viewed modulo the maximal ideal, have distinct largest nonzero indices $n_0 j$, with coefficient $\beta_{n_0}$. Thus these operations extend to an invertible integral row change with unit determinant. This uses independence only in the free module of row operations. No independence of the eigenvalue matrix modulo $\ell$ is required.

In any determinant term at most $t_W$ of these rows can use supported columns. Discarding the largest $t_W$ bounds gives
$$
 8M\ \ge\ v(\Delta)\ \ge\
 \frac{HM}{3}\sum_{t_W<j\le J_0}\frac1j .
$$
Hence $t_W+1\ge (J_0+1)\exp(-24/H)$, which proves the claim since $H\ge1$ and $J_0\gg \min\{p,\sqrt{pH}\}$ grows uniformly. Taking a different cutoff $N_j$ for each Hecke multiplier is what provides the harmonic sum.

Finally each supported Galois packet contributes its full field degree to the rational Hecke orbit by semisimplicity and strong multiplicity one. There are $\gg p$ types already among the regular even principal series, and the jet argument ensures that all of these types occur for sufficiently large $p$. Summing proves the stated rational rank bound.
