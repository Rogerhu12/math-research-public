# R2578 — A simultaneous zero genus component over growing tame fields for a density-one set of study primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-simultaneous-zero-genus-component-over-growing-tame-fields-for-a-density-one-set-of-study-primes.md)。以下保留全部证明正文。

# A simultaneous zero genus component over growing tame fields for a density-one set of study primes

Let $E=E_{34}$, where $E_n:y^2=x^3-n^2x$, and let $K=\mathbf Q(i)$. The two rational points of the fixed rank-two curve $E$ remain in all the fields considered below. There are, nevertheless, entire components of the usual Selmer group over these fields which can be made zero for a density-one set of rational primes. The construction uses rank-zero CM twists, a square formula, and subconvexity, with the same growing auxiliary prime satisfying all the conditions. Its Selmer conclusions are unconditional.

Choose any fixed number $t\ge0$ and distinct primes $r_1,\ldots,r_t$ different from $17$ satisfying
$$
 r_i\equiv1\bmod 8,\qquad (r_i/17)=1,\qquad (r_i/r_j)=1\quad(i\ne j).
$$
Such sequences of any length exist by Dirichlet's theorem, even recursively taking the next prime to be $1$ modulo $8\cdot17$ times all its predecessors. Put $D=\prod_i r_i$ and $H=\mathbf Q(\sqrt{r_i}:1\le i\le t)$. An empty product is allowed. Use the usual Legendre symbol throughout.

**Theorem 1.** There exists a constant $\eta>0$ such that the following holds. For each large dyadic $P$, outside $O_{D,A}(P/(\log P)^A)$ exceptional primes $P<p\le 2P$, there are
$$
 \gg_{D,\eta} \frac{X}{p\log X},\qquad X=P^{2+\eta},
$$
primes $q\in[X,2X]$ such that
$$
 q\equiv1\bmod p,\quad q\equiv5\bmod8,\quad
 (q/17)=-1,\quad(q/r_i)=-1\ (1\le i\le t),\quad
 p\nmid\#E(\mathbf F_q).
$$
The exceptional-set estimate holds for every fixed $A>0$. Write $v=v_p(q-1)$, let $L/K$ be the degree-$p^v$ subfield of the ring class field of conductor $q$, and set $V=HL$ and $V'=HL(\sqrt q)$. Simultaneously for every $d\mid D$ one has
$$
 L(E_{34dq}/\mathbf Q,1)\ne0,\qquad
 v_p\!\left(\frac{L(E_{34dq}/\mathbf Q,1)}{\Omega_{34dq}}\right)=0,\qquad
 \operatorname{Sel}_{p^\infty}(E_{34dq}/L)=0,                               \tag{1}
$$
where $\Omega_n=\varpi/\sqrt n$ is the positive real period on the indicated model. In particular
$$
 \operatorname{Sel}_{p^\infty}(E_{34q}/V)=0,\qquad
 \operatorname{Sel}_{p^\infty}(E/V')=\operatorname{res}\operatorname{Sel}_{p^\infty}(E/V).
                                                                                \tag{2}
$$
The equality in (2) is an equality for the entire usual Selmer group. The same restriction is an isomorphism on the complete usual $\Sha[p^\infty]$, and the Mordell–Weil ranks over $V'$ and $V$ are equal. These assertions hold at every intermediate field of $L/K$ as well. For a split ordinary prime, the conclusion therefore applies on the full quadratic-genus component at every character on its adjacent $p$-power tame branch. Both the field $L$ and the curves appearing in (1) are allowed to depend on $p,q$.

## Nonvanishing and the square bound

Fix $d\mid D$ and write $C=E_{34dq}$. We use the even Monsky matrix for $n=2\cdot17dq$. Its odd prime vertices are $17$, the primes dividing $d$, and $q$. If $A$ has the additive symbols $[u_j/u_i]$ off the diagonal and their row sums on the diagonal, and $D_h$ has the additive symbols $[h/u_i]$ on its diagonal, the pure $2$-Selmer dimension is the nullity of
$$
 \begin{pmatrix}D_2&A+D_2\\ A^{\mathsf t}+D_2&D_{-1}\end{pmatrix}.
$$
Here $D_{-1}=0$, the matrix $A$ is symmetric, and $D_2$ has its only $1$ at $q$. By quadratic reciprocity, $A$ is exactly the Laplacian of the star with center $q$ and all the other vertices as leaves. If $(A+D_2)x=0$, the row of each leaf makes its coordinate equal to the center coordinate. The center row then gives this common coordinate zero. Thus $A+D_2$ is invertible and so is the displayed block matrix. There is no pure $2$-Selmer group. The rational $2$-torsion already supplies the full two-dimensional $\operatorname{Sel}_2(C)$, whence $C(\mathbf Q)$ has rank zero and $\Sha(C/\mathbf Q)[2^\infty]=0$. The rank-zero converse of Burungale and Tian for CM elliptic curves, applied at $2$, gives $L(C/\mathbf Q,1)\ne0$. At $t=0$ the conditions $q\equiv5\bmod8$ and $(q/17)=-1$ alone exhibit a set of primes of density $1/8$ with this analytic nonvanishing. [Monsky's finite matrix as in Das–Saikia, equations (2.1)–(2.3)](https://www.jstage.jst.go.jp/article/kyushujm/78/1/78_119/_pdf/-char/en) and [Burungale–Tian, Annals of Mathematics 203 (2026), Theorem 1.1](https://annals.math.princeton.edu/2026/203-1/p01)

By Tunnell's exact even-twist formula the positive number $L(E_{2m},1)/\Omega_{2m}$, for odd squarefree $m$, is a fixed positive rational constant times $b(m)^2$, where $b(m)\in\mathbf Z$ is the coefficient of $\eta(8z)\eta(16z)\theta(4z)$. The constant is independent of $m$. For $m=17dq$ the preceding argument gives $b(m)\ne0$. For each of the finitely many fixed forms attached to $E_{34d}$, the character-aspect subconvexity theorem of Blomer–Harcos gives a saving over exponent $1/2$ for its quadratic twist by the primitive character modulo $q$. Including the factor $\sqrt{34dq}/\varpi$ in the period normalization, we obtain a fixed $\delta>0$ such that
$$
 0<b(17dq)^2\ll_D q^{\,1-\delta}\qquad (d\mid D).                              \tag{3}
$$
One may fix $\delta$ independent of $D$ by the uniform saving in the exponent for fixed automorphic forms. Enlarge the implicit constant for the finite set of $d$. Choose $\eta>0$ so small that $(2+\eta)(1-\delta)<2$. For $P<p\le2P$ and $q\le2P^{2+\eta}$, (3) gives $0<|b(17dq)|<p$ once $P$ is large compared with $D$. This proves the unit statement in (1), including for inert $p$. The subconvexity saving permits the moduli used to find $q$ to lie strictly inside the Bombieri–Vinogradov range. [Tunnell, Inventiones Mathematicae 72 (1983), §3](https://doi.org/10.1007/BF01389327) and [Blomer–Harcos, Theorem 1](https://arxiv.org/abs/0904.2429)

## Finding a large set of auxiliary primes for almost every study prime

Set $M=8\cdot17D$ and choose one invertible residue $a$ modulo $M$ satisfying all the quadratic-symbol and mod-$8$ requirements. For each sufficiently large $p$, intersect $q\equiv a\bmod M$ with $q\equiv1\bmod p$. This is one reduced class $a_p\bmod Mp$. The Bombieri–Vinogradov theorem applies to the distinct moduli $Mp$ with $P<p\le2P$, since $2MP<X^{1/2}(\log X)^{-B}$ for every fixed $B$ once $P$ is large. Its maximal-residue form, applied at the two ends of the interval, bounds the sum of the absolute counting errors by $O_{D,B'}(X/(\log X)^{B'})$ for arbitrarily large $B'$. For each prime the expected count is $(\operatorname{Li}(2X)-\operatorname{Li}(X))/\varphi(Mp)\gg_D X/(p\log X)$. Dividing the total error by half this minimum gives the asserted exceptional-set bound, before removing $q$ at which the residual local condition is exceptional. [Bombieri, On the large sieve, Mathematika 12 (1965)](https://doi.org/10.1112/S0025579300005313)

For a split Gaussian prime $q$, write $\alpha\in\mathbf Z[i]$ for the Frobenius of the fixed curve, with $\alpha\bar\alpha=q$ and $\#E(\mathbf F_q)=(1-\alpha)(1-\bar\alpha)$. If $q\equiv1\bmod p$ and the latter order is zero modulo $p$, then
$$
 \alpha+\bar\alpha\equiv 2\bmod p,\qquad (\alpha-1)^2\equiv0\bmod p\mathbf Z[i].
$$
The ring $\mathbf Z[i]/p$ is reduced at odd $p$, so $\alpha=1+pz$. The number of such $z$ with $\alpha\bar\alpha\le2X$ is $O(1+\sqrt X/p+X/p^2)$ by counting lattice points in a disk. This bound holds for each individual $p$, and is $o(X/(p\log X))$ uniformly on the dyadic interval. Removing these primes gives the stated supply. In particular, this argument selects auxiliary primes for a relative density-one set in any fixed positive-density congruence class of study primes.

## The full usual group over the tame field

Put $C=E_{34dq}$ again. Over $K$, its $L$-function is the product of its two rational quadratic-twist factors, both equal to $L(C/\mathbf Q,s)$ because the twist of $y^2=x^3-a^2x$ by $-1$ has the same rational model. Thus $C/K$ has analytic rank zero. In the rank-zero CM theorem of Rubin for the BSD $p$-part over $K$, every factor outside the two normalized central values is a $p$-unit here for $p>7$ of good reduction. For clarity, the product of the two periods corresponding to the invariant differential on this Gaussian lattice differs from $\Omega_{34dq}^2$ by a fixed rational factor supported at $2$ (including the archimedean and discriminant conventions); passing from the displayed model to local minimal differentials changes no factor at a good $p$. Equivalently, use the decomposition of the restriction of scalars into $C$ and its $-1$ twist by an isogeny of $2$-power degree. The odd-prime bad reductions away from $p$ are additive potentially good, with component groups of order at most $4$, also after base change to $K$; the same bound applies at $2$ when additive, and potential good rules out multiplicative reduction. There is no rational $p$-torsion over $K$; inertia at a place over $q$ acts by $-1$ on $C[p]$ since $C$ there is the ramified quadratic twist of a good curve. The twist is minimal at both places over $p$. This proves
$$
 C(K)\text{ is finite},\qquad \operatorname{Sel}_{p^\infty}(C/K)=0,\qquad
 \operatorname{Sel}_{p}(C/K)=0 .
$$
The last assertion uses $C(K)[p]=0$. [Rubin, Elliptic curves with complex multiplication and the conjecture of Birch and Swinnerton-Dyer, introduction and §12](https://swc-math.github.io/aws/1999/99RubinCM.pdf)

We justify usual Selmer descent all the way up $L/K$. More generally let $J/K$ be a finite Galois $p$-extension unramified outside the two primes over $q$. It suffices to show that $\operatorname{Sel}_p(C/J)=0$. The inertia sign at $q$ survives over $J$ because the local extension has odd degree. Hence $C[p](J)=0$, and inflation–restriction gives
$$
       H^1(K,C[p])\simeq H^1(J,C[p])^{\operatorname{Gal}(J/K)}.
$$
For both places over $q$ the entire local group $H^1(K_w,C[p])$ vanishes. Indeed $H^0(K_w,C[p])=0$ by the inertia sign, $C[p]$ is Cartier self-dual, and the local Euler characteristic at residual characteristic $q\ne p$ is zero. Thus there is no condition to check there for a descending class.

At any place $w\nmid pq$ the extension is unramified. The local Kummer condition agrees with unramified cohomology because the Tamagawa number is prime to $p$. This holds over both fields, including at the potentially good bad primes, and the inertia subgroup is unchanged. At $w\mid p$ the curve has good reduction and the extension of local fields is unramified. The norm from points over the upper local field onto points over the lower local field is surjective. On the connected special fiber this follows from Lang's theorem (or cyclic cohomology of the finite-field points); on each layer of the formal group the norm induces the surjective trace of residue fields, and completeness lifts these solutions. By local Tate duality the restriction on local Weil–Châtelet groups is then injective. A class which is locally a Kummer class upstairs is consequently already one downstairs. This proves that the invariant Selmer group upstairs is zero. Every nonzero finite-dimensional representation of a finite $p$-group in characteristic $p$ has nonzero invariants, proving vanishing upstairs. The finite-level Kummer exact sequences give rank zero, no $p$-torsion in $\Sha$, and thus zero entire $p^\infty$-Selmer group. In particular this applies to the indicated $L$, its subfields, and every finite $p$-extension of $K$ ramified only above $q$.

The compositum with $H$ has Galois group $\operatorname{Gal}(H/\mathbf Q)$ over $L$, since $[L:K]$ is odd and $H$ is real and multiquadratic. All its character idempotents are integral at $p$. The components of the usual Selmer group of $E_{34q}$ over $HL$ are exactly the ordinary Selmer groups over $L$ of $E_{34dq}$ for $d\mid D$, by quadratic twisting and restriction–corestriction at local and global places. This proves the first part of (2). The extension $V'/V$ is quadratic since $H K$ is unramified at $q$ and $L/K$ has odd degree. Its negative component for $E$ identifies by the same argument with the just-vanishing group for $E_{34q}/V$. The positive component is the restriction of the usual group on $V$. The argument works on points tensored with $\mathbf Q_p$ and on $\Sha[p^\infty]$ as well.

An increasing fixed sequence of such $r_i$ can be used. One can choose the number $t=t(p)$ tending to infinity on a density-one set of primes. For instance choose increasing dyadic thresholds so that with its first $j$ primes every dyadic interval beyond its $j$-th threshold has exceptional fraction at most $1/j$ and satisfies all the finitely many size conditions. At any interval use the largest applicable $j$, with thresholds increasing to infinity. This diagonal statement makes no assertion of uniformity in a quantitatively prescribed rate of growth of $H$.

## An exact quaternion square on every even character

This section is conditional on the analytic formulas in Jaswal's December 2026 preprint, specifically Theorem 7.2(i), the zero theta trace in Lemma 7.6(i), the two exact transformations in Corollary 7.8, and the autocorrelation in Lemma A.6. Their status and normalization are discussed in [R2266](R2266-large-admissible-study-primes-and-the-exact-average-required-of-the-tame-quaternion-moment.md) and [R2574](R2574-integral-tame-katz-moments-bound-the-corank-and-the-elementary-divisors-of-the-entire-usual-primary-group.md). No Selmer assertion of that preprint is used. The preceding theorem is independent of this section. [Jaswal, §§7–8 and Appendix A](https://manvirjaswal.github.io/papers/congruent-rank-two/jaswal-rank-two-congruent.pdf)

Let $q$ be admissible at some such prime for $E_{34}$, let $g$ be a primitive root modulo $q$, and write $\operatorname{ind}$ for the discrete log with values in $[0,q-2]$. Set $U=\mathbf F_q^\times/\{\pm1\}$, write $[h]$ for the corresponding group element and $\iota$ for its inversion with coefficients fixed. With the normal forms and weights of Jaswal's §8 let
$$
 w_h=s(J_h)w_{17}(J_h\bmod\mathfrak m),\quad
 Q_q(X)=\sum_{h\in\mathbf F_q^\times}w_h X^{\operatorname{ind}h}\in\mathbf Z[X],\quad
 Q=Q_q([g])\in\mathbf Z[U].
$$
Use $\mathfrak m=(1+4i)$ and choose $\lambda\mid q$ as in the preprint. Let $\mathcal A\in\mathbf C[U]$ have $\chi$-value $L^{(q)}(\psi_{34}\Xi_\chi,1)/\Omega_{34}$ at every even character, where $\Xi_\chi$ is its ring class lift. Then
$$
                 Q^\iota=Q,\qquad Q(1)=0,\qquad
                 Q^2=q\,\mathcal A\mathcal A^\iota .                         \tag{4}
$$
Here $Q(1)$ denotes augmentation. This equality uses the complex interpolation element without the extra unit from ordinary Katz interpolation.

To see the disappearance of the norm term, write $\beta$ for the original odd square root choice modulo $(17q)^2$ in Appendix A and choose odd $\beta_1$ equal to $\beta$ modulo $17^2$ and to $-\beta$ modulo $q^2$. Let $b_k(\beta)$ be the normalized unary theta coefficients of Appendix A.3. For $k=0$ their defining theta series is
$$
 b_0(\beta)=\Pi_{34}^{-1}\sum_{j\in\mathbf Z}
       \left(\frac{17}{qj}\right)
       \exp\left(\frac{\pi i j^2(\beta+i)}{17^2}\right),
$$
where the symbol is the quadratic character of conductor $17$ evaluated at $qj$. Thus $b_0(\beta)=b_0(\beta_1)$, since $\beta-\beta_1$ is divisible by $2\cdot17^2$. The sum over all nonzero $k$ of $b_k(\beta)$ is zero by the zero trace. This uses $L(E_{34},1)=0$, which follows already from the known positive rational rank and the rank-zero direction of Coates–Wiles. Evaluate Corollary 7.8(ii) at Fourier index zero. It gives $b_0(\beta)=\psi_{34}(\lambda)b_0(\beta_1)$, so $b_0=0$ since the multiplier has complex absolute value $\sqrt q$. This argument takes place in characteristic zero.

Set $B=\sum_{k\ne0}b_k(\beta)[k]$, $\mathfrak g=\sum_{k\ne0}\zeta_q^k[k]$ and $c=2\alpha_{\mathfrak m}\alpha_\lambda$, with the Gaussian generators of the source. Conjugation with a bar acts only on coefficients. The autocorrelation, with $b_0=0$, gives $BB^\iota=cQ$. In particular $Q^\iota=Q$ and $Q(1)=0$. Summing the Fourier transform multiplied by $[\ell]$ over $\ell\ne0$ sends its left side to $\mathfrak gB^\iota$ by replacing $\ell$ with $k\ell$. Its right side is $\psi_{34}(\lambda)$ times the translated coefficient family at $\beta_1$. The change of root at $17$ in Corollary 7.8(i) changes that latter family to $(\alpha_{\mathfrak m}/\sqrt{17})$ times the translated family at $-\beta$. The latter coefficients are $\overline{b_k(\beta)}$ by their theta series and the real period factor. Thus there is one group element $[\gamma]$ such that
$$
 \bar B=u[\gamma]\mathfrak g B^\iota,\qquad
 u=\frac{\sqrt{17}}{\alpha_{\mathfrak m}\psi_{34}(\lambda)}.
$$
The Hermitian-square interpolation at all even characters gives $\mathcal A=B\bar B^\iota/(q s_{34})$, $s_{34}=2\sqrt{17}$. Consequently
$$
  \mathcal A\mathcal A^\iota
       =\frac{u^2 c^2}{q^2s_{34}^2}\mathfrak g\mathfrak g^\iota Q^2.
$$
Since $\psi_{34}(\lambda)=(34/q)\alpha_\lambda$, the scalar $u^2c^2=s_{34}^2$. At any nontrivial even character the two Gauss sums multiply to $\chi(-1)q=q$. At the trivial character both sides vanish. This proves (4) by Fourier inversion. The ordinary integer coefficients therefore satisfy an exact identity before any choice of a $p$-power quotient.

Let $\nu$ be the quadratic character of $U$. For a prime-to-$q$ Gaussian ideal, its ring class value is the Legendre symbol of the quotient of the two residue coordinates of a generator. The quotient and product have the same Legendre symbol, so $\Xi_\nu$ is the quadratic character of the norm modulo $q$. It cuts out $K(\sqrt q)/K$, and the twist of $\psi_{34}$ by it corresponds to $E_{34q}$. The Euler factors above $q$ of this ramified twist are $1$. Evaluation of (4) at $\nu$, followed by $\Omega_{34q}=\Omega_{34}/\sqrt q$, now gives the signed rational-integer identity
$$
               Q_q(-1)=\pm L(E_{34q},1)/\Omega_{34q}.                         \tag{5}
$$
For every pair in Theorem 1 the right side is a $p$-unit. For every $p$-power character $\chi$ of $U$ the value $\chi(g)$ reduces to $1$ at every prime above $p$. Therefore $Q_q(-\chi(g))$ is a unit at each such prime, including at characters of full order $2p^v$. In fact the projection of $Q$ to the entire $\nu$ component of $\mathbf Z_p[\operatorname{Gal}(L(\sqrt q)/K)]$ is a group-ring unit, since this component is the local group ring of a finite $p$-group and has unit augmentation. Equation (4) also gives nonvanishing of the Hecke central values throughout this component.

There is also a small improvement to the weighted bound of R2574 at an ordinary study prime. In the notation of its (6), put $\delta(s)=(2+r)s+\sum_i\min(b_i,s)$ from the elementary divisors of the entire usual primary group. Then the integer polynomial satisfies
$
 \min_{j\ge0}\bigl(v_p([T^j]Q_q(1+T))+sj\bigr)\ge
               \min\bigl(v_p(q-1)+s,\delta(s)\bigr)\qquad(s\ge1).
$
Indeed the proof in R2574 gives $2w_s(B)\ge\min(\delta(s),v+s)$ from the genuine Katz element. Both the lift of $B^\iota$ by inversion and the original lift have the same Gauss valuation. The exact identity $BB^\iota=cQ$ now has error divisible only by $(1+T)^{p^v}-1$ on lifting back to the power series ring, hence of weight at least $v+s$. The potentially lower-weight norm term appearing in the general autocorrelation bookkeeping vanishes here by the exact calculation of $b_0$.

The character $\nu$ acts by $-1$ on the quadratic genus factor at $q$. The trivial character and both rational points of the fixed curve lie in its positive component. Over $\mathbf Z_p$ at odd $p$ the corresponding idempotents are orthogonal. The vanishing (2) and the nonzero readings (5) leave open the quadratic augmentation coefficient in that positive component, and with it the requested horizontal finiteness of the whole usual group over $\mathbf Q$.
