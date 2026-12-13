# R3092 — Unit mu and an effective finite level for the genuine opposite ordinary ray at fixed connected inverse weight

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-unit-mu-and-an-effective-finite-level-for-the-genuine-opposite-ordinary-ray-at-fixed-connected-inverse-weight.md)。以下保留全部证明正文。

# Unit mu and an effective finite level for the genuine opposite ordinary ray at fixed connected inverse weight

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and fix a sufficiently large ordinary prime $p$, a place $\mathfrak p$ of $K$, and its conjugate $\bar{\mathfrak p}$. Let $\pi=\psi(\mathfrak p)$, $\bar\pi=\psi(\bar{\mathfrak p})$, and use the original marked $G$, $f=90$, $F_1,F_2$, and $A=\log_p F_1+\omega\log_p F_2$ of [the inverse-weight identity](../notes/2026-12-13-one-study-prime-elliptic-unit-logarithm-at-inverse-weight-bounds-the-original-usual-corank-and-gives-the-augmentation-of-every-angular-table.md). Let $I$ denote the completed maximal unramified integer ring at $\mathfrak p$. At that place choose a generator $T$ of the connected $E[\mathfrak p]$, and put $w=e_\theta z_0(T)$ for $z_0=-x/y$ and the fundamental tame character projector. Choose generators $Q_n$ of $E[\bar{\mathfrak p}^n]$ with $\bar\pi Q_{n+1}=Q_n$. These points have étale reduction. For $b\in(\mathbf Z/p^n)^\times$ define
$$
       L(bQ_n)=\frac{1}{(p-1)w}\sum_{a\in\mathbf F_p^\times}
                         \theta(a)^{-1}A([a]T+[b]Q_n).
$$
The values are projected logarithms of global elliptic units. They belong to $I$. Their sums over lifts from level $n$ to $n+1$ are $cL(bQ_n)$, where $c=\theta(\bar\pi)t(\bar\pi)^{-1}$ is a unit. Thus $c^{-n}L(bQ_n)$ defines a bounded measure on the opposite $\mathbf Z_p^\times$.

* Its **trivial opposite tame component has $\mu=0$**, as does every tame character trivial on the geometric $\mu_6$. The latter condition uses either sign convention for the tame projector.
* In the trivial component let $\lambda_{\rm op}$ be the order of its reduction in the opposite wild variable. At every sufficiently deep opposite character $\nu$ of exact order $p^h$, the genuine sum has valuation $\lambda_{\rm op}/\varphi(p^h)$, which tends to zero. An effective finite-level bound is $\lambda_{\rm op}<p^{n-1}$ for some $n\le(1/6+o(1))p$ as $p$ ranges over ordinary primes.
* Both variable weights vary in a genuine two-variable measure. The same valuation holds at any simultaneous connected weight $X$ in the open unit disk satisfying $v_p(X)>\lambda_{\rm op}/\varphi(p^h)$. In particular it permits connected finite characters of arbitrarily high conductor if the opposite depth exceeds them by a suitable amount depending on $p$.

The finite unit character read at inverse weight has old marking $t$, connected tame factor $\theta^{-1}$ and opposite wild factor $\nu$, up to the common convention for taking the Fourier dual. The local conductor exponents are $1$ and $h+1$. The [two ideal weights in the old Artin toric period](../notes/2026-12-13-the-two-independent-ideal-weights-of-the-genuine-old-artin-period-have-rank-one-and-preserve-the-original-transverse-vanishing-order.md) instead give separate central characters varying through $\psi_B/\bar\psi_B$ in the two factors. A nontrivial finite anticyclotomic character there has the same conductor exponent at both places. The present nonvanishing therefore does not yield a bound at the fixed original inverse-weight factor of that period.

## Reduction and both variable weights

Division norms for the two old logarithms give the stated transition after summing over the kernel of $\bar\pi$, reindexing the connected tame projector and using $t(\bar\pi)=1$ in the CM normalization. In the local expansion about any $Q=bQ_n$, divide each $F_j(Z+Q)$ by $F_j(Q)$. This gives an integral series with constant one; the removed logarithm disappears under $e_\theta$. The first-layer calculation in the inverse-weight identity now gives
$$
              \overline{L(Q)}
                 =f^2\big(\bar G(Q)-a_p(E)^{-1}\bar G(Q)^p\big).        \tag{1}
$$
Indeed the linear coefficients of the two functions combine to $f^2G(Q)$; in the logarithm divided by a uniformizer only degrees $1$ and $p$ can survive. The residue relation $z_0(T)^{p-1}/p\equiv-a_p(E)^{-1}$ gives the second term. All étale torsion points here avoid the old poles in reduction.

For the two-variable comparison let $C_Q(X)$ be the pushforward under $x\mapsto\langle x\rangle$ of the unit restriction of the bounded additive measure with transform $G(\iota(u)+Q)$. Here $X=[1+p]-1$ denotes the group variable. Its inverse-weight evaluation satisfies
$$
 L(Q)=\frac{f^2\Omega_p g}{(p-1)w}\,C_Q((1+p)^{-1}-1),
 \qquad g=\sum_{a\ne0}\theta(a)^{-1}\zeta_p^a,
$$
taking the compatible connected generator. This follows by integrating the translated differential exactly as at $Q=O$; the constant is independent of $Q$ and is a unit. Norms of $G$ on the opposite kernel have scalar $\bar\pi\,t(\bar\pi)^{-1}$ and argument scaled by $\bar\pi$. Hence the level-$n$ values
$$
       \big(\bar\pi\,t(\bar\pi)^{-1}[\langle\bar\pi\rangle]\big)^{-n} C_{bQ_n}(X)
$$
are compatible measures in the second variable. Their projection to the opposite trivial tame component is a series $\mathcal C(X,Y)\in I[[X,Y]]$. At the connected inverse weight its reduction equals $\overline{\mathcal C(0,Y)}$, up to the fixed unit for the physical logarithms.

## The fixed tame trace is nonzero

For a first proof let $D=\mu_{p-1}$ at the opposite place. Map the group of all geometric étale $p$-power torsion points into $\bar E^{\,D}$ by $Q\mapsto([b]Q)_{b\in D}$, where each $p$-adic scalar is interpreted on finite torsion. Its Zariski closure $B$ is an abelian subvariety. Indeed it is a closed subgroup, and the original divisible group maps trivially to the finite component group. Each coordinate $f_b:B\to\bar E$ is surjective. If two coordinate kernels have the same identity component, passage to their common elliptic quotient and a rational isogeny gives $f_b=\alpha f_{b'}$ in the isogeny category for $\alpha\in\operatorname{End}^0(\bar E)=K$. Clearing denominators and restricting to the original torsion gives $b/b'=\alpha$ in the opposite completion. Thus this ratio belongs to $\mu_6$. Conversely such ratios act by the geometric CM units.

The function $U=\bar G-a_p^{-1}\bar G^p$ has nonzero poles since $G$ has simple old poles, and it is invariant under geometric $\mu_6$. On $B$ the pullbacks of these poles under maps with distinct connected kernels cannot share any prime divisor: their components are translates of their respective connected kernels. For a tame character trivial on $\mu_6$, the contributions within each six-element orbit add to a nonzero scalar times one function. It follows that the tame sum of $U(f_b)$ is a nonzero rational function on $B$. The defining torsion subgroup is dense and avoids every pole. Thus a true finite-level coefficient of the projected measure is nonzero modulo $p$. This proves $\mu=0$.

For an integral series $M(Y)$ of residual order $\lambda$, evaluation at a primitive $p^h$th root minus one has exact valuation $\lambda/\varphi(p^h)$ as soon as $\varphi(p^h)>\lambda$. The term of that degree is the unique one of least valuation. In two variables the difference between $\mathcal C(X,Y)$ and $\mathcal C(0,Y)$ is divisible by $X$, proving the simultaneous assertion.

## A finite detection layer for the trivial opposite tame character

Put $m=(p-1)/6$ and choose representatives $b_1,\ldots,b_m$ for $D/\mu_6$. Fix an integer $n$ and identify $\mathcal O_K/\bar\pi^n$ with the residue classes of a complex lattice whose fundamental parallelogram has side lengths $O(p^{n/2})$, with an absolute fixed shape. For every $t$ in this quotient take the $m$ reduced representatives of $b_i t$. Partition each parallelogram into $B_0^2$ equal boxes. If $B_0^{2m}<p^n$, two distinct tuples occupy the same product box, giving a nonzero residue $t$ and lifts $\alpha_i\equiv b_i t\bmod\bar\pi^n$ with $|\alpha_i|^2\le C p^n/B_0^2$. Divide all lifts and the congruence by their common opposite power $\bar\pi^s$, $s=v_{\bar\pi}(t)<n$. Write $n'=n-s$ and $\beta_i=\alpha_i/\bar\pi^s$. They have squared norms $\le C p^{n'}/B_0^2$, are all opposite units, and their residues modulo the opposite prime belong to distinct $\mu_6$-cosets.

The rational function $S=\sum_i \bar G([\beta_i]Z)$ is nonzero. To check possible inseparability, write $\beta_i=\pi^{v_i}\delta_i$ with $\delta_i$ prime to $\pi$. Take $\delta_i$ of maximal norm and among its associates take the largest $v_i$. At a generator of the geometric cyclic CM group $\bar E[f\delta_i]$, this summand is at a pole: its image under $[\beta_i]$ is a primitive $f$-point, and $\bar G$ has simple poles at all of them. Another summand can have a pole there only when $\delta_i\mid\delta_j$, hence $\delta_j$ is an associate. Its pole order is $p^{v_j}$. A tie at the largest such order would make the full $\beta_j$ an associate of $\beta_i$, excluded by their opposite residues. The maximal pole consequently survives.

The degree of the polar divisor of $S$ is at most $C'\,m p^{n'}/B_0^2$, with $C'$ fixed by $G$ and the lattice. Take $B_0=\lceil\sqrt{2C'm}\rceil+1$ and take the first $n$ for which $B_0^{2m}<p^n$. This gives $n\le m\log_p(C''m)+2=(1/6+o(1))p$. The degree is strictly below $p^{n'}$, so some geometric point in $\bar E[\bar\pi^{n'}]$ has nonzero $S$-value. This point has positive order because $G(O)=0$. The common unit $t/\bar\pi^s$ merely permutes the points, so the genuine trivial tame sum of $\bar G$ is nonzero somewhere through this layer.

Finally $\bar G$ is defined over the residue field $\mathbf F_p$ of the marked place and Frobenius on the étale line is $[\pi]$. On a tame-summed layer it acts as a wild cyclic permutation. The operator $1-a_p^{-1}\mathrm{Fr}$ is invertible in the characteristic-$p$ group ring since $a_p\not\equiv1\bmod p$ for sufficiently large $p$: the rational point $(0,15)$ has order three, whereas an anomalous large good prime would have $\#E(\mathbf F_p)=p$. Thus the nonzero tame sum of $\bar G$ gives a nonzero tame sum of (1) at that layer. A nonzero restriction of the measure modulo $p$ through level $n$ implies $\lambda_{\rm op}<p^{n-1}$, as asserted.
