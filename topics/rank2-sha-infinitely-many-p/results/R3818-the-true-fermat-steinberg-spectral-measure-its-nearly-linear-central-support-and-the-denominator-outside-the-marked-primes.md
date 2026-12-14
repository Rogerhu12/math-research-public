# R3818 — The true Fermat Steinberg spectral measure, its nearly linear central support, and the denominator outside the marked primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-true-fermat-steinberg-spectral-measure-its-nearly-linear-central-support-and-the-denominator-outside-the-marked-primes.md)。以下保留全部证明正文。

# The true Fermat Steinberg spectral measure, its nearly linear central support, and the denominator outside the marked primes

*Intermediate result. The estimates below hold on the stated characteristic-zero spectrum and include a separate local bound at a clean marked prime.*

Let $K=\mathbf Q(\sqrt{-3})$, $q=19$ or $37$, $N=3q^2$, $M=27q^2$ and $p$ sufficiently large and inert in $K$. Put $\epsilon=\epsilon_K$, $f=\theta_K(D\nu_q^{-1})$, $W=\theta_K(1)$, and $V_jF(z)=F(jz)$. Use the fixed weight-one infinity section
$$
 W^\#=V_9(V_{q^2}-q^{-1}V_q)W/(1-q^{-1}).
$$
At level $Np$ let $H$ and $K_1$ be the index-normalized traces of $fV_pW^\#$ and $(V_pf)W^\#$ from level $Mp$. Let $P_\tau$ select the two distinct cubic characters at $q$ in the actual midpoint model. Write $\mathcal G_\alpha$ for the normalized weight-three newforms with this type, nebentypus $\epsilon$, exact conductor $Np$ and $a_p(g)=\alpha$, for a specified complex root $\alpha^2=-p$. All counts in this note are of complex eigensystems with their embeddings. Write $h_g=\langle H,g\rangle/\langle g,g\rangle$ for the actual Fourier coefficient on this eigenline in the Petersson decomposition, with inner product linear in the first argument.

With $c=1/[27(q-1)]$, for every such $p$ and each root,
$$
 h_g\ge0,\qquad \sum_{\mathcal G_\alpha} 2h_g=c,\qquad
 \sum_{\mathcal G_\alpha}|h_g|^2\ll_q\frac{(\log p)^2}{p}.              \tag{1}
$$
In particular at least $\gg_q p/(\log p)^2$ distinct $g$ per root have nonzero central Rankin value $L(1/2,\widetilde\pi_g\times\pi_f)$. The [short saturated Gram matrix](../notes/2026-12-14-a-fixed-integral-hecke-transfer-to-the-original-artin-block-and-a-stable-native-moment-on-each-steinberg-root.md) gives $\gg_q\sqrt p$ integrally independent directions. The improved count in (1) concerns characteristic zero.

Fix $s\ge1$ distinct good primes $\ell$ splitting completely in the Artin splitting field of $w=\theta_K(\nu_q)$. There are constants $0<A<B$ depending only on this finite set and $q$ such that at least
$$
 \gg_{q,\{\ell\}} p/(\log p)^{6s+2}                                     \tag{2}
$$
of the nonzero forms per root satisfy simultaneously
$$
 \frac{A}{(\log p)^2}\le 2-\frac{a_\ell(g)}{\ell}
                 \le\frac{B}{(\log p)^2}
$$
at all specified primes. Their real coefficient fields have degree $\gg_{\{\ell\}}\log\log p$. The center $2$ is the actual Artin trace at these primes.

For a complete orbit with $h_g\ne0$ let $F=F_g^+$ be the real coefficient field, $D_F=[F:\mathbf Q]$, and write $\operatorname{den}_F(h_g),\operatorname{num}_F(h_g)$ for its coprime ideal denominator and numerator. At a clean $p$ suppose this orbit meets the designated residual Artin system, write $V$ for the places of $F$ above $p$ at which it does so, and put $m_V=\sum_{v\in V}[F_v:\mathbf Q_p]$. Write $k=v_p(d)$ in the actual quadratic order $A=\mathbf Z_p[x]$, $x^2=d$, $\operatorname{Tr}x=0$. Then $m_V\le2$ and
$$
 \log\frac{N\operatorname{den}_{F,\mathrm{outside}\ V}(h_g)}
               {N\operatorname{num}_F(h_g)}
 \ge\frac{D_F}{2}\big(\log(pD_F)-2\log\log p-O_q(1)\big)
            -m_V\max(0,k/2-1)\log p .                                  \tag{3}
$$
Other places over the *same* rational $p$ are included in the denominator on the left. If $k\le2$, every denominator required in (3) occurs outside $V$.

## The complex positive form and the genuine compact tests

The [one-ended crystalline Gram calculation](../notes/2026-12-14-the-actual-divided-fermat-rankin-numerator-is-an-integral-frobenius-norm-in-the-complete-steinberg-order.md), equations (2)–(3), computes the compact mask on the original good-index endomorphism sum before any residual projector. At $q$ it gives a positive multiple of the difference of two nested Hermitian projectors $e_{C,s}-e_{B_0,s}$. At $3$ the normalized trace is the sum of two Hermitian matrix coefficients on the adjacent lattice stabilizers. Conjugation by $\sqrt{-3}$ identifies their two complete sums, with the same $q$ mask and harmonic coefficient. Each retained matrix coefficient is the kernel of an orthogonal projector up to a positive constant. These finite compact computations are independent of cleanness.

At infinity write the Hamilton algebra as $K+Kj$, $j^2=-p$. Represent $\beta=a+bj$ by the matrix with diagonal $a,\bar a$ and off-diagonals $\sqrt p\,b,-\sqrt p\,\bar b$. The quaternion involution is Hermitian transpose. For the standard unit vector $(1,0)$ the diagonal Hermitian matrix coefficient of this matrix is exactly $a$, choosing the product linear in the first argument. Use this model for the algebraic coefficient of the definite Brandt space with positive stack masses. Equivalently transport first in the unitary representation via quasi-isogenies divided by the square root of their degree, then multiply a degree-$n$ correspondence by $\sqrt n$ to restore the degree-one harmonic coefficient. The good operators are commuting normal operators, with adjoint $T_\ell^*=\epsilon(\ell)T_\ell$.

Take the delta at the actual CM class and old frame with this unit vector. The finite projector can be put on both ends because $P^*=P=P^2$. With the convention in which its matrix kernel is the old mask, moving one copy from the first end to the other inserts the mask once in the endomorphism sum. Thus the good moment functional of $H$ equals a common scalar times the Hermitian matrix coefficient of the resulting vector. Using the conjugate Hamilton convention conjugates both old labels and the chosen prime of $K$ above $q$ together, and then the change of summation coordinate gives the same series. The equality extends from all indices prime to $3qp$ to the entire characteristic-zero good-Hecke algebra: products are linear combinations of good index operators. Strong multiplicity one allows projection to the specified minimal packets by good spectral idempotents. Other packets can have tame degeneracies in the unprojected space. In each selected packet its level-$Np$ line is minimal and the value of the idempotent on the original Fourier functional is $h_g$. On the definite space the same value is the common scalar times a squared Hermitian norm. In particular all nonzero $h_g$ have the same phase, fixed by the positive mass computed below. This uses the complex positive form, leaving the integral semilinear pairing for (7).

Indeed $UK_1=H$, $UH=-pK_1$. The $p$-old roots of weight-three forms unramified at $p$ have absolute value $p$ by purity, so $H,K_1$ are $p$-new. The two $p$-new eigenspaces of $U$ here are orthogonal. For $X_\alpha=P_\tau(H+\alpha K_1)$ we obtain $X_\alpha=2e_\alpha P_\tau H$. The fixed old-type calculation in the short Gram theorem gives
$$
 a_n(X_\alpha)=c\,a_n(f)\qquad((n,3qp)=1,\ n<p/3).                    \tag{4}
$$
At $n=1$ this gives the second claim of (1) and proves positivity. The selected type forces conductor exponent two at $q$, and the level and nebentypus give exponent one at $3$. The [Rankin unfolding for this infinity section](../notes/2026-12-14-the-original-weight-three-rankin-period-against-a-cyclic-reference-with-an-exact-single-study-prime-denominator.md), equation (7), gives the actual central numerator on each selected form. The calculation only uses these local types, including the two even-power Steinberg contributions. The fixed old volume and the omitted local factors are nonzero. Thus $h_g\ne0$ implies the asserted central nonvanishing without a residual hypothesis.

## Energy at the two degeneracy maps

Normalize the Petersson integrals by hyperbolic volume. On the fixed curve $X_0(M)$ take a height $h(z)\ge1$ comparable to the maximum of $1$ and $\operatorname{Im}(\gamma z)$ over $\gamma\in{\rm SL}_2(\mathbf Z)$. Its tail in invariant probability is $O_M(1/T)$ above $T\ge1$. The fixed cusp widths only change constants. On every cusp the fixed forms satisfy $y|f(z)|\ll_q\exp(-c_Mh(z))$ and $y|W^\#(z)|^2\ll_q h(z)$.

Each degeneracy map $z\mapsto z,pz$ carries invariant probability on $X_0(Mp)$ to that on $X_0(M)$. We have $h(pz)\ll_M p h(z)$: a primitive bottom row $(c_0,d_0)$ at $pz$ gives the row $(pc_0,d_0)$ at $z$, with gcd $1$ or $p$. The imaginary parts after making the row primitive at $z$ have ratio $p$ divided by the square of that gcd. Thus
$$
 \|f V_pW^\#\|_{\rm nor}^2
 =p^{-1}\int (y|f(z)|)^2\,(py|W^\#(pz)|^2)\,d\mu(z)
 \ll_q (1+\log p)/p .
$$
For $h(pz)\le p$ use the truncated mean of $h$. Above $p$ use $h(pz)\exp(-c h(pz)/p)$ and sum its dyadic tail; this is $O_q(1)$ before the prefactor. The normalized trace and $P_\tau$ are contractions. For $P_\tau$ its midpoint conjugation is by the normalized, unitary right action. Since $X_\alpha=2e_\alpha P_\tau H$ and the two $U$ eigenspaces are orthogonal, this bounds the entire sign vector, $\|X_\alpha\|_{\rm nor}^2\ll_q(\log p)/p$, including its $\alpha K_1$ term.

For each normalized eigenform in the selected types the Rankin unfolding at infinity gives $\|g\|_{\rm nor}^2\asymp_q L(1,\operatorname{Ad}\pi_g)$. In detail the good product for $\sum_n|\lambda_g(n)|^2 n^{-s}$ is $\zeta(s)L(s,\operatorname{Ad}\pi_g)/\zeta(2s)$ in unitary normalization. The corrections at $3,q$ are bounded above and below at $1$ by temperedness and the fixed local types. At Steinberg $p$ the correction is $(1+p^{-s})^{-1}$. The residue of the cusp Eisenstein series is inverse volume, compensated by the chosen normalization, and the archimedean integral is fixed. The Steinberg local component excludes dihedral induction. [Wattanawanichkul, *Effective correlation and decorrelation for newforms*, Theorem 7.1, equation (7.2)](https://link.springer.com/article/10.1007/s00209-026-04033-4) applies there to non-dihedral $\mathrm{GL}_2$ with arbitrary central character. It yields $\|g\|_{\rm nor}^2\gg_q1/\log p$, since the adjoint conductor is $O_q(p^2)$. Orthogonality gives the square-sum bound in (1). Cauchy–Schwarz with the given mass proves the cardinality claim.

## Exact short joint law and two-sided intervals

Give $g\in\mathcal G_\alpha$ probability $2h_g/c$. At each prescribed $\ell$ write $u_\ell=a_\ell(g)/\ell=2\cos\theta_\ell$ and $v_\ell=a_\ell(f)/\sqrt\ell=2\cos\phi_\ell$. Both are real at these split primes. If $U_j$ denotes the Chebyshev polynomial of the second kind, the exact small-index comparison (4) and the good recurrences give
$$
 \mathbf E\prod_\ell U_{j_\ell}(u_\ell/2)
  =\prod_\ell\ell^{-j_\ell/2} U_{j_\ell}(v_\ell/2)
   \quad\hbox{when}\quad \prod_\ell\ell^{j_\ell}<p/3.                 \tag{5}
$$
The joint polynomial integrals within this multidegree range are those of a product measure. At $\ell$ its density in $\theta\in[0,\pi]$ is
$$
 \frac2\pi\sin^2\theta\
 \frac{1-t^2}{|1-te^{i(\theta+\phi_\ell)}|^2
                    |1-te^{i(\theta-\phi_\ell)}|^2},\qquad t=\ell^{-1/2}.
$$
This follows by Chebyshev orthogonality and the convergent series $\sum_{j\ge0}t^j U_j(\cos\theta)U_j(\cos\phi_\ell)$. Its density relative to the semicircle lies between two fixed positive constants.

Take $m=\lfloor c_0\log p\rfloor$ with $c_0>0$ small enough for all degrees below to obey (5). Use
$$
 F_m(\theta)=\left|\frac{\sin((m+1)\theta/2)}
                              {(m+1)\sin(\theta/2)}\right|^2,\qquad
 J_L(\theta)=m^2(1-\cos\theta)F_m(\theta)^L.
$$
These are nonnegative polynomials in $\cos\theta$ of degrees $m$ and $Lm+1$. For $L\ge4$ fixed the one-factor integrals of both $J_L$ and $F_m^L$ are $\asymp m^{-3}$. Indeed $F_m\ll (1+m\theta)^{-2}$ and $F_m\gg1$ on $[1/(2m),1/m]$; the same bounds imply that $J_L$ is uniformly bounded. Use the product of $J_5$ over the $s$ primes. For $\theta>B_0/m$ that factor is at most $O(B_0^{-2})J_4$. For $\theta<A_0/m$ it is at most $O(A_0^2)F_m^5$. By (5), positivity, and the exact product integral, all these excluded regions together contribute at most $O_s(B_0^{-2}+A_0^2)m^{-3s}$ (with constants depending on the fixed primes). Choose $B_0$ large and $A_0>0$ small. Since the test is bounded, a mass $\gg m^{-3s}$ lies in the simultaneous annuli. Cauchy–Schwarz and (1) give (2). The nonzero algebraic integer $2\ell-a_\ell(g)$ in the real field has one absolute value $O_\ell((\log p)^{-2})$ and every conjugate has absolute value at most $4\ell$. Its nonzero integral norm gives the claimed degree bound.

## Complete orbit and local codifferent

By rational Fourier structure and minimality $h_g$ belongs to the Hecke field and is carried to $h_{g^\gamma}$ by each embedding. The classical form $H$ is rational and the cubic midpoint isotype is rational (its finite character is invariant under exchanging the two inducing characters). Positivity places $h_g$ in the real subfield. Complex conjugation is central on the field: on good eigenvalues it multiplies by the rational $\epsilon(\ell)$, the same rule holds after any embedding, and good traces generate the field by multiplicity one. It changes the sign of $a_p$, so the full field is $F(\sqrt{-p})$. Each of the $D_F$ embeddings of $F$ occurs once with either specified root. Apply the arithmetic-geometric mean inequality to the $|\gamma h_g|^2$ in (1) over this entire set. This gives
$$
 \log\frac{N\operatorname{den}_F(h_g)}{N\operatorname{num}_F(h_g)}
 \ge\frac{D_F}{2}\big(\log(pD_F)-2\log\log p-O_q(1)\big).             \tag{6}
$$

At clean marked $p$ the [integral primitive twist theorem](../notes/2026-12-14-the-integral-primitive-quadratic-twist-splits-the-entire-fermat-steinberg-hecke-order-and-forces-the-opposite-rankin-product-to-vanish-modulo-p.md) gives the actual $\mathbb T=A[U]/(U^2+p)$ and $S=\mathbb T^\vee$. Via the total algebra trace its full dual is $(4xU)^{-1}\mathbb T$; apply the quadratic monogenic trace pairing twice. This holds also when $A$ splits in characteristic zero and is preserved by unramified quadratic base change. At each embedding the trace-dual coordinate of a Fourier vector is precisely its coefficient on the normalized newform, since $a_1(TF_0)=\sum_g (F_0)_g\lambda_g(T)$. Thus in the actual norm identity $eH=U zz^\dagger L$ the generator $L$ is a unit divided by $4xU$. At every marked embedding with $v_p(p)=1$,
$$
 v_p(h_g)=v_p\big((zz^\dagger)_g\big)-k/2\ge1-k/2 .                   \tag{7}
$$
The last inequality is integral before evaluation: $zz^\dagger\in p\mathbb T_{\mathbf Z_{p^2}}$. Each embedding at a given marked real place preserves the rational residual system, and the other lift to the full field is its primitive quadratic twist, which also preserves that system. With a fixed root, all such embeddings occur in the rank-two generic fixed algebra $A_{\mathbf Q_p}$. Hence $m_V\le2$. A place contributes its full $[F_v:\mathbf Q_p]\log p$ times its $p$-normalized valuation to the ideal norm. Subtracting the permitted marked denominator contribution of (7) from (6) gives (3).

The complete Galois orbit of a nonzero marked coefficient must therefore supply (6), while its marked places can supply only the amount in (7). The complex intervals in (2) constrain the same original period coefficients. They do not specify which residual system occurs at a prime above $p$. Establishing nonvanishing or a suitable upper bound at the designated Artin component remains open.
