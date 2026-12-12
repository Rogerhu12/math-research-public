# R2635 — An exterior-independent Robert derivative and a polynomial threshold for deciding the original first wild orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-exterior-independent-robert-derivative-and-a-polynomial-threshold-for-deciding-the-original-first-wild-orbit.md)。以下保留全部证明正文。

# An exterior-independent Robert derivative and a polynomial threshold for deciding the original first wild orbit

Put $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, and let $p$ be a sufficiently large split ordinary study prime. Write $C=\operatorname{Gal}(D/K)$ for its first wild anticyclotomic group of order $p$. For a good split exterior prime $\ell\ge7$ different from $p$ and each $\lambda\mid\ell$, let $M_\lambda=K(A[\lambda])$ with true character $\theta_\lambda$, and $B_\lambda=M_\lambda D$. Denote by $b_{\ell,\lambda}$ the number of geometric angular characters $\eta\ne1$ with nonzero $(\theta_\lambda,\eta)$ component in $\operatorname{Cl}(B_\lambda)/\ell$. Each angular character is counted once, irrespective of its class rank.

We construct an ordinary integer $N_p$ independent of every exterior choice. It is zero exactly when the entire genuine first pure wild central orbit is zero. If $N_p\ne0$, outside a fixed set of exterior primes,
$$
  \prod_{\ell\ {\rm split},\ \ell\ne p}
        \ell^{b_{\ell,\lambda}+b_{\ell,\bar\lambda}}\mid N_p,\qquad
       |N_p|^{1/(2(p-1))}\le p^{5/4+o(1)}.                         \tag{1}
$$
In particular on this nonvanishing fiber
$$
 \prod_{\substack{\ell\ {\rm split},\ \operatorname{ord}_p(\ell)=p-1\\
                   b_{\ell,\lambda}>0}}\ell
                                      \le p^{5/4+o(1)}               \tag{2}
$$
with the same fixed exclusions. Thus **any** such exterior prime $\ell>p^{5/4+\epsilon}$ decides the original first wild orbit for all sufficiently large $p$ in terms of its complete original class character: a surviving class means central vanishing and an empty class component means central nonvanishing. This gives an explicit power threshold in the [exterior-prime dichotomy](../notes/2026-12-12-the-empty-or-cofinite-exterior-prime-dichotomy-for-the-complete-original-first-wild-character-and-the-single-finite-group-of-exceptions.md).

## A function with all exterior labels removed

Write $\mathfrak f_0=(f_0)$ for the conductor of the CM Hecke character $\psi$ of $A$ and fix a complex uniformization with lattice $\Omega\mathcal O_K$ for a fixed invariant differential $\omega$. Write $\psi((\alpha))=\epsilon_0(\alpha)\alpha$ on principal ideals prime to the conductor. Thus $\epsilon_0$ takes values in $\mu_6$ and $\epsilon_0(e)=e^{-1}$ on global units. Put $\mathfrak m=\mathfrak f_0(p^2)$ and decompose the point represented by $\Omega/(f_0p^2)$ as $S+T$, with primitive $\mathfrak f_0$-mark $S$ and primitive $(p^2)$-mark $T$. Write $\operatorname{ang}:(\mathcal O_K/(p^2))^\times\to C$ for the wild quotient, in either consistent reciprocity convention. Take $F=\Theta_{A,(11)}$ in Rubin's normalization and $G=d\log(F)/\omega\in K(A)$. For $j\in C$ define
$$
 R_j(Z)=\prod_{a\in(\mathcal O_K/\mathfrak f_0)^\times}
       \prod_{\operatorname{ang}(b)=j}
 F\big([a]S+[b]T+[\epsilon_0(a)^{-1}]Z\big),\qquad
 A_j=\frac{d\log R_j}{\omega}(0)
     =\sum_{a,b}\epsilon_0(a)^{-1}G([a]S+[b]T).                    \tag{3}
$$
Both evaluations at zero avoid the divisor of $F$. CM reciprocity on the old and study marks multiplies them by $\epsilon_0(\alpha)\alpha$ for an ideal $(\alpha)$ prime to $\mathfrak m$. Replacing $a$ by $\epsilon_0(\alpha)\alpha a$ preserves $\epsilon_0(a)$ exactly. The new $b$ changes $j$ by $\operatorname{ang}(\alpha)$. These Artin elements generate the ray action. Hence $R_j\in D(A)$, $A_j\in D$ and the $C$-action translates the labels. For complex $\eta\ne1$ set $c_\eta=\sum_j\eta(j)A_j$.

The Kronecker–Eisenstein expression for $G$ gives
$$
             c_\eta=\kappa\,p^2\, L_K(\bar\psi\eta,1)               \tag{4}
$$
in the chosen complex embedding, with $\kappa\ne0$ fixed, independent of $p,\eta$; interchanging reciprocity conventions replaces $\eta$ by its inverse throughout. Indeed [Rubin, Theorem 7.13](https://swc-math.github.io/notes/files/99RubinCM.pdf) gives the difference of the two first Eisenstein functions in $G$, with coefficient $12$. For the term at the original lattice the CRT sum on $a,b$ is the sum over reduced residue classes $\alpha\bmod\mathfrak m$ with weight $\epsilon_0(\alpha)^{-1}\eta(\alpha)$. Expanding the Eisenstein function by its Hecke regularization sums $\alpha^{-1}\epsilon_0(\alpha)^{-1}\eta(\alpha)$ over nonzero lattice points prime to $\mathfrak m$, with the factor $f_0p^2/\Omega$ at the regularized value. This is six times the ideal sum for $\bar\psi\eta$ at one. Equivalently, do the residue-class decomposition in the absolutely convergent right half-plane before continuation, as in Rubin's Theorem 7.17. The character is primitive at both new factors. The scaled lattice $(11)^{-1}\Omega\mathcal O_K$ replaces the argument by $11\alpha$ and supplies a factor $11$. Since $\operatorname{ang}(11)=1$ and $\epsilon_0(11)=-1$ at this inert good rational prime, the resulting smoothing factor is $121+11$. This proves (4), including the absence of any variable angular phase.

There exists a fixed rational integer $J>0$ for which all $JA_j$ are integral. To see this, make a fixed field extension giving $A$ everywhere good reduction (one can also work locally after potentially good reduction at the finitely many bad places). The poles of $G$ on the generic fiber lie among $A[11]$. Multiplication by a fixed integer clears its finitely many vertical poles on the smooth elliptic model. Every point $[a]S+[b]T$ has order divisible by at least two distinct rational primes, an old prime and $p$, both different from $11$. Its difference with each $11$-torsion point still has these prime factors. Such a difference cannot specialize to zero at any finite place because the prime-to-residue-characteristic torsion specializes injectively. Thus these sections avoid the horizontal pole divisors at every place, proving the claim uniformly in $p$.

The element $\prod_{\eta\ne1}Jc_\eta$ belongs to $\mathcal O_K$. Translation by $C$ multiplies its factors by all the nontrivial angular character values, whose product is one since $p$ is odd. The independent action on $\mu_p$ permutes the factors; independence follows from the coprime degrees of $D/K$ and $K(\mu_p)/K$. There is also a common **whole study prime** to remove from each primitive coefficient. At one place above $p$ pass to a finite unramified extension $L/\mathbf Q_p$ containing the old torsion and a generator of the étale $p^2$-line. The Weil pairing identifies the Galois action on the other line with that on $\mu_{p^2}$. Write $b=(b_1,b_2)$ with $b_1$ on the connected line. In $c_\eta$ fix $a,b_2$ and the coset of $b_1$ modulo $p$. The $p$ remaining terms are a character-weighted trace
$
    \sum_{i=0}^{p-1}\zeta_p^{ki}\gamma^i x,\qquad
    \gamma(\zeta_{p^2})=\zeta_{p^2}^{1+p},
    \qquad Jx\in\mathcal O_{L(\mu_{p^2})},
$
up to an integral unit scalar. Here $\gamma$ acts trivially on $L$ and $k$ records the angular character on the connected principal units. Over $\mathcal O_{L(\mu_p)}$ the powers $1,\zeta_{p^2},\ldots,\zeta_{p^2}^{p-1}$ are an integral basis. Indeed adjoining $\zeta_{p^2}-1$ over $L$ is Eisenstein, and powers of $\zeta_{p^2}$ reduce to this relative basis using $\zeta_{p^2}^p=\zeta_p$. The trace displayed kills each basis vector except the one of matching character and multiplies that vector by $p$. Thus its value after multiplication by $J$ belongs to $p\mathcal O_{L(\mu_{p^2})}$. At the opposite study place the connected index is the other split coordinate and the same proof applies. Therefore $Jc_\eta/p$ is an algebraic integer globally for every primitive angle.

Define $N_p=N_{K/\mathbf Q}\big(p^{-(p-1)}\prod_{\eta\ne1}(Jc_\eta)\big)$. Formula (4) and Galois conjugacy of the central orbit give the asserted zero criterion.

## The first coefficient at the connected exterior mark

Fix a split $\ell\ge7$ off the study prime and the fixed denominators, take a primitive $Q\in A[\lambda]$, and use the [single unit construction](../notes/2026-12-12-one-full-conductor-robert-unit-for-all-first-wild-class-lengths-and-its-sharp-height-exponent.md). The old residual conductor is $\mathfrak f_0\lambda$: the old finite part in $\mu_6$ survives reduction and at $\lambda$ the line has full tame inertia. The old restriction of the Artin element with residue coordinates $(a,b,h)$ at $\mathfrak f_0,(p^2),\lambda$ is $\epsilon_0(a)h$ on $A[\lambda]$. Hence in the norm to $B_\lambda$ with trivial old label and study label $j$, its third coordinate is forced to be $\epsilon_0(a)^{-1}$. This is exactly (3) at $Z=Q$. Dividing the kernel labels by the diagonal $\mu_6$ and taking account of $\Theta=\Psi^{12}$ gives
$$
                    R_j(Q)=(g_j u)^{72},                            \tag{5}
$$
where $u$ is the normalized Robert norm with the chosen primitive total mark $S+T+Q$, and $g_j$ translates the wild label. Changing the primitive generator makes a common conjugation. An exterior scalar $h\in H_\lambda=\operatorname{Gal}(M_\lambda/K)$ replaces $Q$ by $[h]Q$ in (5), leaving the old and study marks fixed in computing the values. This also follows directly by varying the third ray coordinate.

Enlarge the completion unramifiedly to contain the fixed old and study marks and $\mu_p$. A formal parameter $z$ normalized by $\omega=dz$ at zero satisfies $v_\lambda(z(Q))=1/(\ell-1)$, and $[h]$ acts on its first graded piece by $\theta_\lambda(h)$. The expansions of $R_j$ are regular units at zero over this unramified integer ring by the same divisor argument, excluding only fixed bad primes. Thus
$$
 \frac{R_j([h]Q)}{R_j(Q)}
     \equiv 1+(\theta_\lambda(h)-1)A_jz(Q)\pmod {z(Q)^2}.            \tag{6}
$$
Take $h$ with $\theta_\lambda(h)\ne1$. The first principal-unit quotient is an additive residue space and kills $\ell$th powers of principal units. More generally a unit whose $\ell$th power reduces to one itself reduces to one. The old action on this first quotient is the actual $\theta_\lambda$. Applying the angular projector in the unramified coefficient extension to (5)–(6) therefore shows that $c_\eta$ nonzero modulo the chosen exterior place forces the Robert unit to have nonzero residual class in the corresponding actual $\theta_\lambda$-angular component (up to inversion of $\eta$). The exponents $72$ and the angular group order are units at $\ell$. Formally the local test can be applied to $(h-1)u$ and all its translates at one embedding; their first coefficients are given by (6). Projection to the old character commutes with this test since the old inertia action fixes the unramified field pointwise. The rank-one unit lattice and characterwise Gras formula now force the class group to vanish on that component.

Conversely each nonzero actual class component forces the associated Fourier coefficient to vanish in the residue field. All $c_\eta$ lie in $D(\mu_p)$, unramified at $\lambda$, so each such vanishing contributes at least one full unit of normalized valuation to the integral product. Taking the two places of $K$ over $\ell$ proves the divisibility in (1). Complex conjugation interchanges the choices of CM line and inverts the angular characters, so the two counts agree. When $\ell$ is primitive modulo $p$ the nontrivial angular characters form one residual orbit, giving $b_{\ell,\lambda}=0$ or $p-1$.

## The geometric mean of the original central orbit

The normalized automorphic inductions of $\bar\psi\eta$ are cuspidal on $\mathrm{GL}_2$ with trivial central character. Their central values are nonnegative by [Lapid and Rallis, Theorem 1](https://annals.math.princeton.edu/2003/157-3/p05). We bound their arithmetic mean before taking the geometric mean in (1).

The sign-plus central formula for the original Hecke character, with archimedean exponential cutoff at norm $O(p^2)$, can be grouped by its primitive Eisenstein integer directions $V$, up to units, with $(V,\bar V)=1$. On the dyadic shell $|V|\asymp H$ the angular coefficient has absolute value $O(1/H)$, times a radial sum bounded by $O(\exp(-cH^2/p^2))$ for $H\ge p$ and $O(1)$ otherwise. Indeed the rational radial sum has terms $\chi_K(n)e^{-c n^2H^2/p^2}/n$ with the fixed old exclusions and $(n,p)=1$, and the restricted character has uniformly bounded partial sums. See the [exact angular central formula](../notes/2026-12-11-minimal-analytic-rank-beyond-bounded-index-by-an-exact-squarefree-angular-inverse.md). Averaging over all nontrivial $\eta$ weights tame angles modulo $p^2$ by one and all the other angles by $-1/(p-1)$. The absolute total of the latter terms is $O(1)$ by the unrestricted two-dimensional lattice count and the cutoff.

Let $M(H)$ count the former directions of height at most $H$. The oriented-product proof in the [ordinary correlation bound](../notes/2026-12-12-multiplicative-correlations-on-the-original-ordinary-ray-and-a-global-upper-bound-for-its-trivial-tame-weierstrass-degree.md), equation (5), applies to the primitive directions themselves: retain one orientation at every pair of conjugate split primes in the Eisenstein ring, count the $k$-fold products with divisor-bounded multiplicities, and use angular separation at modulus $p^2$. For every fixed $k\ge1$ it gives
$$
                 M(H)\ll p^{o(1)}(p^{1/k}+H^2p^{-1/k})
                                       \qquad (1\le H\le p).
$$
For $H=p^x$, the exponent of $M(H)/H$ is at most $|x-1/k|+o(1)$. Every $x$ in a fixed compact subinterval of $(0,1]$ lies within $1/4$ of $1/k$ for bounded $k$; near zero use $M(H)\ll H^2$. Above $p$ the elementary count $M(H)\ll p(1+H^2/p^2)$ times the exponential cutoff contributes $O(1)$ after division by $H$ and dyadic summation. The full arithmetic mean is consequently $\ll p^{1/4+o(1)}$. The geometric mean of the absolute central values obeys the same estimate by nonnegativity. Under conjugation of $K$ the algebraic product in $N_p$ has the same complex absolute value. Formula (4) supplies $p^2$ and the connected character trace divides out one full $p$ per coefficient. This leaves $p$ multiplying the geometric mean, finishing (1) and (2).

The cutoff controls the exterior primes needed to decide each study prime. Infinitude of study primes with $N_p\ne0$, and the unshifted ordinary derivative, remain open.
