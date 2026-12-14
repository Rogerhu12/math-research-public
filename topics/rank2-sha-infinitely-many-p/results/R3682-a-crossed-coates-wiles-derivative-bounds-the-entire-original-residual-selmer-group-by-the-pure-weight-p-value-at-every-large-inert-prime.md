# R3682 — A crossed Coates–Wiles derivative bounds the entire original residual Selmer group by the pure weight-p value at every large inert prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-crossed-coates-wiles-derivative-bounds-the-entire-original-residual-selmer-group-by-the-pure-weight-p-value-at-every-large-inert-prime.md)。以下保留全部证明正文。

# A crossed Coates–Wiles derivative bounds the entire original residual Selmer group by the pure weight-p value at every large inert prime

Let $q=19$ or $37$. Write $E=F_q$ for the fixed original Fermat curve of rank two, $K=\mathbf Q(\sqrt{-3})$, $O=\mathcal O_K$, $M=3q$, $\psi=D\nu$ for its Grössencharacter, and $\Omega_E O$ for a period lattice of an algebraic invariant differential on $E$. The conductor is supported at the primes of $M$. Choose the period generator and the embedding at the inert prime as in the actual CM curve. For every sufficiently large inert $p$ one has
$$
 2+\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]\ \le\
 v_p\left((M/\Omega_E)^p L_M(\bar\psi^{\,p},p)\right)<\infty .       \tag{1}
$$
Here $L_M$ omits all Euler factors at $M$, and $v_p(p)=1$. For either fixed curve, valuation at most three implies $\Sha(E/\mathbf Q)[p^\infty]=0$. The same bound uses the genuine weight-$p$ value of the curve itself if a fixed common base differential is used on its cubic twists: the change of differential is a fixed algebraic unit at all sufficiently large $p$. In particular the value in (1) has the valuation of the first coefficient on the inverse old marking. Formula (1) presently gives no infinitude of primes with valuation at most three.

The original determinant argument and its mixed weight $(p+2,p+1)$ bound are due to [Jaswal, §§3, 6, 9](https://manvirjaswal.github.io/papers/congruent-rank-two/jaswal-rank-two-congruent.pdf); its extension to another cubic twist is in [the fixed derivative construction](../notes/2026-12-09-a-fixed-derivative-sequence-and-a-noncentral-critical-value-bound-for-the-curve-with-coefficient-225.md). Earlier [pure holomorphic values](../notes/2026-12-09-pure-holomorphic-values-from-the-actual-local-elliptic-unit-and-two-finite-sums-over-its-original-marks.md) use exponents $1+l(p^2-1)$, via the Taylor expansion after projection to the invariant Coleman function. Here the exponent is $p$. It comes from applying the higher derivative to the unit and conjugating the tensor coefficient separately, before taking tame invariants. This produces a different ray in the full two-dimensional principal-unit tower. The proof only asserts the comparison of the local conditions modulo $p$.

## The local map on the integral CM module

Write $\Phi=K_p$, $\mathcal O=\mathcal O_\Phi$, $\Delta=\mu_{p^2-1}$, $T_E=T_pE$, and $\pi=-p$. The square of the residue Frobenius on the reduction of $E$ is $[-p]$. The formal CM group is a Lubin–Tate group for $\pi$ over $\mathcal O$. Choose a strict Lubin–Tate parameter $t$ for which the logarithm $\lambda(t)$ for the chosen integral invariant differential equals $t+O(t^{p^2})$ and $\lambda'(t)=1+O(t^{p^2-1})$. For instance one can use the strict coordinate change to the Honda logarithm $\sum_{i\ge0}t^{p^{2i}}/(-p)^i$; changing a unit differential or division generator changes the resulting values by units. Fix a compatible $\pi$-division generator $v$. Put $\Phi_\infty=\Phi(E[p^\infty])$, $\Theta_\infty=\Phi_\infty^\Delta$, and $U=\varprojlim U^1(\Phi(E[p^{n+1}]))$ with the norm maps. Let
$$
 U^*=(U\otimes_{\mathbf Z_p}\mathcal O v^{-1})^\Delta ,
 \qquad \Upsilon:H^1_{\rm Iw}(\Theta_\infty,T_E)\ \simeq\ U^* .
$$
Use completed tensor products where appropriate. The inverse generator transforms through the inverse Lubin–Tate character. The displayed isomorphism is Galois equivariant and conjugate-linear for $\mathcal O$, by the Weil pairing on the original $T_E$. The local module is free of rank two over the integral two-variable Iwasawa algebra. The actual augmentation Kummer quotient, up to a fixed unit, is $\mathcal L_0=\overline{d_1\circ\Upsilon}$ where on the twisted unit module $d_1(u\otimes a v^{-1})=a\,\delta_1(u)$ and $\delta_1(u)$ is the constant logarithmic derivative of the Coleman series. Its kernel on the augmentation is the image of $E(\Phi)\otimes\mathbf Z_p$, and it is surjective onto $\mathcal O$. These integral statements follow from the local duality and primitivity of the Coates–Wiles quotient. See [Burungale–Kobayashi–Ota, §2](https://doi.org/10.1017/S147474802300021X) and the verification of the augmentation in [Jaswal, proof of Proposition 6.4, weight zero](https://manvirjaswal.github.io/papers/congruent-rank-two/jaswal-rank-two-congruent.pdf).

For a genuine norm-compatible unit $u$, let $f_u(t)\in\mathcal O[[t]]^\times$ be its Coleman series for $v$. Set
$$
 \delta_p(u)=[z^{p-1}]\frac{d}{dz}\log f_u(\lambda^{-1}(z))
             =[t^{p-1}]\frac{f_u'(t)}{f_u(t)},\qquad
 \delta_1(u)=f_u'(0)/f_u(0).                                          \tag{2}
$$
The second expression is an integral, continuous $\mathbf Z_p$-linear functional on the additive notation for the unit module. Its mod-$p$ identity is
$$
                         \delta_p(u)\equiv \overline{\delta_1(u)}
                                  \pmod p.                              \tag{3}
$$
Indeed for any invertible series over the residue field the Cartier operator fixes $d\log f$. The coefficient of $t^{p-1}dt$ is therefore the $p$th power of its constant coefficient. Alternatively write the reduction as $f(0)\prod_{i\ge1}(1-b_i t^i)$. In degree $p-1$ the only contributions are $-b_1^p$ and $-pb_p$, and in degree zero the coefficient is $-b_1$. The residue field of the actual local Coleman ring is $\mathbf F_{p^2}$.

Define the new map before taking invariants, on the *tensor* module:
$$
 \mathcal D(u\otimes a v^{-1})=\bar a\,\delta_p(u).
                                                                         \tag{4}
$$
It is well defined by $\mathbf Z_p$-bilinearity, conjugate-linear for $\mathcal O$ and continuous. If $\tau$ corresponds to the Lubin–Tate unit $s$, then the Coleman series of $\tau u$ is $f_u([s]t)$, because these series agree on all primitive division points. Its $p$th logarithmic derivative is $s^p\delta_p(u)$. The second tensor factor transforms by $s^{-1}$, so
$$
 \mathcal D(\tau x)=\vartheta(\tau)\mathcal D(x),
 \qquad\vartheta(\tau)=s^p/\bar s.                                     \tag{5}
$$
On the full tame subgroup this multiplier is exactly one. Thus applying (4) to the full tame norm multiplies its value by $p^2-1$. On the wild quotient (5) gives an integral specialization character, congruent to the augmentation modulo $p$; globally it comes from $\psi_p^p/\bar\psi_p$ on the $p$-division tower, up to the common reciprocity convention. In particular it kills the old finite inertia, whose CM multipliers have order dividing six. The principal-unit quotient is the usual two-variable extension of $K$ unramified outside $p$, with the above local completion. One can equally define the character on its local Galois group and transport it through this isomorphism, as in the cited determinant construction.

By (3), $\mathcal L=\mathcal D\circ\Upsilon$ is $\mathcal O$-linear and on the entire original rank-two Iwasawa module satisfies
$$
                          \mathcal L\equiv\mathcal L_0\pmod p.           \tag{6}
$$
This comparison works before projecting because $\bar a$ in (4) multiplies the Frobenius of $\delta_1(u)$ in (3). Without conjugating the tensor coefficient separately, the $t^{p-1}$ coefficient of the invariant logarithmic derivative vanishes by tame equivariance. At the augmentation $H^2(\Phi,T_E)=0$ by local duality and $E(\Phi)[p]=0$. Thus (6) induces a surjection on the original $H^1(\Phi,E[p])$, with kernel the genuine image of $E(\Phi)/p$; there is no index or different residual twist in this assertion.

## Evaluating the global input before taking the tame norm

Let $\psi((a))=\psi^\circ(a)a$ on principal ideals prime to the conductor $\mathfrak f=(f)$ of $E$, and $H=\ker\psi^\circ\subset (O/\mathfrak f)^\times$. Write $Q_h$ for the torsion point with parameter $\Omega_E h/f$. The sign and marking can be achieved with the usual choice of compatible generator. The full elliptic unit, smoothed using an auxiliary positive rational integer $\beta$ prime to $6M$, prime to $p$, with $\beta\equiv-1\bmod\mathfrak f$, has, before the $\Delta$-norm and the tensor factor, logarithmic derivative
$$
         (\beta^2+\beta[-\beta]^*)G(z),\qquad
         G(z)=\sum_{h\in H}E_1^*(Q_h-z).                              \tag{7}
$$
Here $E_1^*$ denotes the completed Weierstrass zeta series, and its positive holomorphic Taylor coefficients are read in the given invariant differential. The smoothed expression is holomorphic locally. To check the norm, the old automorphisms over each primitive division field act through all of $H$: lift a given $h$ by CRT to an element $1\bmod p^{n+1}$ with residue $h\bmod\mathfrak f$ and apply the CM reciprocity law to its principal ideal. Moreover $\psi((p))=-p$ by supersingularity, so $\psi^\circ(-p)=1$. This permits one fixed old orbit in the norm-compatible tower. The old norm of the smoothed theta unit is the Coleman series $\prod_{h\in H}{}_\beta\theta(Q_h-P)^{-1}$ in the $\pi$-division generator, after the harmless prime-to-$p$ constant normalization making its values principal units. Its logarithmic derivative gives (7), since multiplication by $\beta$ sends $H$ to $-H$ and the theta logarithmic derivative is $\beta^2 E_1^*(P)-\beta E_1^*(\beta P)$. This is the construction in [Kato, §§15.4–15.5 as used by Jaswal, Proposition 6.4, part (i)](https://manvirjaswal.github.io/papers/congruent-rank-two/jaswal-rank-two-congruent.pdf). Composite auxiliary multiplication can be replaced by any single prime in the fixed congruence class, using Dirichlet. The finitely many primes dividing $\beta(\beta+1)$ are omitted.

The full tame norm of the tensor in (7) contributes $p^2-1$ by (5), and its Betti generator contributes a unit by (4). On (2) the smoothing factor in (7) acts by $\beta^2+\beta^p$, which is congruent to $\beta(\beta+1)$ modulo $p$. Smoothing the basic class on its Iwasawa side acts under (5) by a unit as well: $\vartheta\equiv1\bmod p$ and the augmentation is $\beta^2-\psi((\beta))=\beta^2+\beta$. Alternatively keep the smoothed elliptic class throughout the determinant calculation, which requires only that it be an integral multiple of a basic class. Consequently $\mathcal L$ on the global elliptic input is a $p$-unit times $[z^{p-1}]G$.

As $p-1$ is even, this positive holomorphic coefficient is
$$
 [z^{p-1}]G=\left(\frac{f}{\Omega_E}\right)^p
      \sum_{\substack{0\ne a\in O\\a\bmod\mathfrak f\in H}} a^{-p}
           =\left(\frac{f}{\Omega_E}\right)^p L_{\mathfrak f}(\bar\psi^{\,p},p).
                                                                         \tag{8}
$$
The sum here runs over all nonzero elements $a$ prime to $\mathfrak f$ whose residue belongs to $H$. Each ideal prime to $\mathfrak f$ occurs exactly once, since $\psi^\circ(u)=u^{-1}$ for every CM unit, and then its generator is its $\psi$-value. Absolute convergence holds for $p>2$. For the Fermat marks the primitive old support is exactly the support of $M$. Changing from $f$ to the common marking $M$ in (8) changes its algebraic value by a $p$-unit. Equivalently the complete inverse old residue weight in the common CM curve is $(\overline{\psi^\circ})^p=\psi^\circ$ for $p\equiv-1\bmod6$: the sum over all six generators gives six times (8). The nonzero Euler product gives the strict upper finiteness in (1).

## The residual determinant

For completeness fix $e\ge1$ and the finite wild extension cut out by $\vartheta\bmod p^e$. In its group ring $R=(\mathcal O/p^e)[G]$ the two specializations to $\vartheta$ and to the augmentation agree modulo $p$. Integral local control identifies the local complex with $R^2[-1]$. An $\mathcal O$-basis at the augmentation lifted to an Iwasawa basis gives two constants lifting the two values of $\mathcal L$ modulo $p^e$. They define an $R$-linear row $\varrho:R^2\to R$ with the required character specialization by (5), and with the exact finite Kummer quotient at augmentation mod $p$ by (6). This uses a free local module over the actual group ring; no characterwise interpolation denominators enter.

Take the original global perfect complex $R^{d+1}\xrightarrow{D}R^d$ with its localization map $L:R^{d+1}\to R^2$. The elliptic-unit basic-element theorem gives an integral multiple of the vector of signed maximal minors of $D$ for the global elliptic class. Thus $\varrho$ on its localization is an integral multiple of $\det(D;\varrho L)$. See [Kataoka–Sano, Theorem 3.20](https://jamathr.org/index.php/jamr/article/download/Vol-2Issue-2Paper-1/Vol-2Issue-2Paper-1/38199), [Kataoka, Proposition 3.4](https://doi.org/10.18910/87486), and [the integral implementation with local hypotheses](../notes/2026-12-09-a-fixed-derivative-sequence-and-a-noncentral-critical-value-bound-for-the-curve-with-coefficient-225.md). For these fixed twists, after excluding finitely many primes the ramified old local representations have no invariants: at a conductor place the one-dimensional nontrivial CM inertia character has finite order prime to $p$, and its difference from $1$ is a unit. Local duality and the local Euler characteristic give zero local cohomology there. At good places outside $p$ the bottom condition is the unramified condition. Global residual invariants and dual invariants vanish by the full tame CM action at $p$. These give the same bottom kernel $\operatorname{Sel}_p(E/K)$ when the row $\varrho$ is used.

The reduction of the specialized square matrix has nullity $\dim_{\mathbf F_{p^2}}\operatorname{Sel}_p(E/K)$. By the elementary divisor theorem its determinant is divisible by $p^{\min(e,\dim\operatorname{Sel}_p(E/K))}$ modulo $p^e$. Evaluate the global input by (7)–(8) and take $e$ arbitrarily large. Finally $p>3$, so restriction and corestriction split the eigenspaces over $K/\mathbf Q$. The quadratic twist by $-3$ is rationally $3$-isogenous to $E$. The rational rank is two, and the two rational eigenspaces have the same finite Selmer size. Since $\mathcal O/p$ has residue degree two, their combined $\mathcal O$-length is $2+\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]$. This proves (1). Both curves have root number $+1$. The $p$-parity theorem and the alternating Cassels–Tate pairing make this last Sha dimension even, including the divisible part. If the right side of (1) is at most three, the dimension must be zero. Every nonzero $p$-primary torsion group has a nonzero element killed by $p$.
