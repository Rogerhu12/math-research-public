# R3806 — The integral primitive quadratic twist splits the entire Fermat Steinberg Hecke order and forces the opposite Rankin product to vanish modulo p

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-integral-primitive-quadratic-twist-splits-the-entire-fermat-steinberg-hecke-order-and-forces-the-opposite-rankin-product-to-vanish-modulo-p.md)。以下保留全部证明正文。

# The integral primitive quadratic twist splits the entire Fermat Steinberg Hecke order and forces the opposite Rankin product to vanish modulo p

Let $q=19,37$, $N=3q^2$, $K=\mathbf Q(\sqrt{-3})$, $\epsilon=\epsilon_K$ and $w=\theta_K(\nu)$ for the rank-two cubic Fermat label $\nu$. Write $\sigma=\operatorname{Ind}_K^{\mathbf Q}\nu$. Suppose $p$ is a sufficiently large inert prime satisfying the [unit condition at the two Artin refinements](../notes/2026-12-14-the-fixed-weight-ordinary-cotangent-at-the-two-fermat-artin-refinements-and-an-exact-fourier-coefficient-of-the-supersingular-lift.md). Work over the unramified integer ring $\mathcal O$ of the fixed markings with residue field $k$, enlarged unramified if necessary. Let $S$ be the integral Fourier lattice of the entire good-Hecke-primary part $eS_3(Np,\epsilon)$ with residual representation $\omega_{\rm cyc}\sigma$. Denote its full integral Hecke algebra, including $U=U_p$, by $\mathbb T$. The primitive quadratic twist $C$ interchanges normalized eigenforms $g$ and $g^\epsilon$ in characteristic zero. We extend this permutation linearly over the coefficient base.

**Theorem.** The eigenspaces $S^+$ and $S^-$ of $C$ split $S$ integrally. Both have rank two, and
$$
                   U S^- = S^+, \qquad U S^+=p S^- .                 \tag{1}
$$
On $\mathbb T$ let $\iota$ act by conjugation by $C$. Its fixed order $A=\mathbb T^\iota$ is quadratic over $\mathcal O$ and
$$
 \mathbb T=A\oplus UA \simeq A[X]/(X^2+p).
                                                                        \tag{2}
$$
In particular, $T_\ell/U$ belongs to $A$ for every good inert $\ell$. The full ring is a complete intersection, $S$ is free of rank one over it, and its special fiber as an algebra is $k[x,y]/(x^2,y^2)$.

Put $f=\theta(D\nu^{-1})$, $W=\theta_K(1)$ and $V_ph(z)=h(pz)$. Let $H^\#$ and $K_1^\#$ be the normalized tame traces of $f V_pW^\#$ and $(V_pf)W^\#$, using the actual infinity section $W^\#=V_9(V_{q^2}-q^{-1}V_q)W/(1-q^{-1})$. For every integer $j\ge0$,
$$
                  eH^\#\in p^jS\quad\Longleftrightarrow\quad
                  eK_1^\#\in p^jS .                                    \tag{3}
$$
The [two CM torus evaluations](../notes/2026-12-14-both-cm-torus-ends-annihilate-the-actual-weight-three-fermat-rankin-product-modulo-a-clean-inert-prime.md) give $eH^\#\in pS$. Consequently $eK_1^\#\in pS$ and $eH^\#\in pUS$. The latter two containments hold also for all the original fixed old tests transported by the integral good-Hecke comparison. In the full $U$-adic lattice this places $eH^\#$ in $U^3S$. The next possible digit in $eH^\#/p$ is the image, under the isomorphism $U:S^-\to S^+$, of $eK_1^\#/p$.

## Quadratic twist on the Fourier lattice

The [four-dimensional weight-three calculation](../notes/2026-12-14-the-original-supersingular-artin-coefficient-on-a-four-dimensional-weight-three-newspace-with-a-primitive-reference-at-both-steinberg-roots.md) proves that $S$ has rank four, all its systems are $p$-new, and $U^2=-p$. They are new also at $3$ and $q$ by minimality of the residual conductor. Thus $S$ is free of rank two over the ramified DVR $\mathcal O[U]$. In particular $US/pS=\ker(U:S/pS\to S/pS)$ has dimension two. Complex conjugation on the coefficients of each normalized eigenform gives its primitive quadratic twist by equality at all good primes and strong multiplicity one. It follows that $a_3(g^\epsilon)=9/a_3(g)$, since the conductor-one principal series has $|a_3(g)|=3$. At $q$ the local inertia invariants vanish and at $p$ twisting negates $U$. Thus for $3\nmid m$,
$$
             a_{3^j m}(CF)=\epsilon(m)a_m\big((9/U_3)^j F\big).
                                                                        \tag{4}
$$
Here $U_3$ is a unit on the actual Hecke lattice: its residual value is $3$. In fact $U_3$ is already in the integral good Hecke algebra, as shown by the trace of Frobenius against the inertia idempotent $(1+\rho(i_3))/2$ in [the fixed-tame integral transfer, equation (2)](../notes/2026-12-14-a-fixed-integral-hecke-transfer-to-the-original-artin-block-and-a-stable-native-moment-on-each-steinberg-root.md). Formula (4) proves $CS=S$ by the Fourier definition. It gives $C^2=1$, $CU=-UC$ and $a_1(CF)=a_1(F)$. The two eigenspaces have equal rank because $U$ interchanges them after inverting $p$.

## The whole image of U at tame level

For $X\in US$ we exhibit a tame weight-$p+2$ form whose entire expansion modulo $p$ is $X$. Take $E=E_{p-1}$ normalized to constant one and $G=E-p^{p-1}V_pE$. Choose the determinant-$p$ Fricke matrix $\left(\begin{smallmatrix}p&a\\Np&pb\end{smallmatrix}\right)$ with $pb-Na=1$. For weight $h$ the unnormalized trace from $Np$ to $N$ is
$$
          {\rm Tr}(Y)=Y+p^{1-h/2}U(Y|W_p).
$$
The coset representatives for the nonidentity terms are $\left(\begin{smallmatrix}1&0\\N&1\end{smallmatrix}\right)\left(\begin{smallmatrix}1&j\\0&1\end{smallmatrix}\right)$ for $0\le j<p$. Their bottom right entries are $1$ modulo $N$, so the identity holds for our tame character. With these normalizations $G|W_p=p^{(p-1)/2}(V_pE-E)$. The coset and Eisenstein formulas are given in McGraw–Ono, Lemmas 2.1–2.2. The trace of a $p$-new form of weight three vanishes. The partial Fricke matrix preserves its $p$-new line, since the $p$-character is unramified and its tame component acts on the fixed character by a scalar. The same identity and $U^2=-p$ on the original block give $X|W_p=p^{-1/2}UX$. Here one may adjoin $\sqrt p$ temporarily. All fractional powers cancel in
$$
               {\rm Tr}(XG)=XG+p^{-1}U\big((UX)(V_pE-E)\big).          \tag{5}
$$
Now $G\equiv1$, $V_pE-E\equiv0$, and $UX\in pS$. This proves the asserted congruence with coefficients in the original unramified ring. The level-lowering map on $US/pS$ is good-Hecke equivariant by the Fourier expansion formula since $p+2\equiv3\bmod(p-1)$.

[McGraw and Ono, *Modular form congruences and Selmer groups*, section 2](https://uva.theopenscholar.com/files/ken-ono/files/072_8.pdf)

Let $Y$ be the supersingular divisor and $B={\rm KS}^{-1}(d{\rm Hasse})|_Y$, of weight $p+1$. Tame restriction in weight $p+2$ is injective on the $\omega_{\rm cyc}\sigma$ primary part, by the weight-three inertia exclusion of the four-dimensional calculation. On $Y$ multiplication by $B$ identifies the weight-one $\sigma$ primary part with the weight-$p+2$ part in question. At every prime-to-level $\ell$ its degree multiplier is $\ell$. The weight-one space on $Y$ has dimension two here. The Hasse sequence has kernel the one fixed Artin cusp line and boundary dual to $S_p/(\operatorname{Hasse}\, S_1)$ on this system. The clean weight-$p$ cusp block has basis $\operatorname{Hasse}\,w,w^p$. The Serre-dual diamond preserves the Artin system by its quadratic self-twist. These are the tame-level Hasse computations in the two-torus note.

The [two CM transfers](../notes/2026-12-14-the-fixed-cuspidal-weight-one-artin-vector-lies-in-the-reductions-of-the-two-actual-cm-transfers-with-a-nonzero-ordinary-quotient.md) give a saturated rank-two characteristic-zero span whose reduction lies in this geometric weight-one space. Hence their reduction is the entire space. Every good inert $T_\ell$ vanishes on their span, since each transfer comes from a character of $K$. This also holds on the saturation, including its possible divided-difference vector. Thus the same operators vanish on the entire tame weight-$p+2$ primary part. Formula (5) injects the two-dimensional $US/pS$ into this space by the full Fourier expansion, so gives an isomorphism.

For $X\in US/pS$ and $3\nmid m$ with $\epsilon(m)=-1$, we obtain $a_m(X)=0$. If $p\mid m$ or $q\mid m$, this follows respectively from $UX=0$ and $U_q=0$. Otherwise some good inert prime divides $m$ to odd order. The good Hecke recursion makes every odd prime-power operator at that prime a multiple of $T_\ell$. Now $Z=CX-X$ also belongs to $US/pS$, since $CU=-UC$. By (4) all its coefficients of indices prime to $3$ vanish, including the multiples of $p$ and $q$. Within $US/pS$ the subspace where all these coefficients vanish is stable under every good Hecke operator, by the coefficient formula. It is therefore stable under $U_3$ by the integral inertia idempotent computation. Applying $U_3^j$ reads the remaining indices $3^jm$, so $Z=0$. This identifies the actual primitive twist on the entire kernel of $U$.

Finally $C$ splits $S$ integrally since $p$ is odd. The plus summand fills $US/pS$ by dimension. The map $U:S^-\to S^+$ surjects modulo $p$ because $U$ exchanges signs and $US/pS$ has just been computed. Nakayama and $U^2=-p$ give both identities (1).

## The integral order and the opposite Rankin vector

The pairing $(T,F)\mapsto a_1(TF)$ identifies $S$ with $\mathbb T^\vee$ integrally. Indeed the full Hecke order is spanned by the coefficient operators $T_n$, including the bad operators. Their functionals give the expansion coefficients and the common integral dual lattice is exactly the defining Fourier lattice. The pairing is perfect after inverting $p$ by multiplicity one. The integral primary idempotent makes this argument apply on the block. Conjugation by $C$ preserves this full order by (4) and the transformations of each generator. Since $a_1$ is $C$-invariant, the plus and minus parts pair perfectly with the parts of the same sign. Transposing the isomorphism in (1) gives $U:\mathbb T^+\to\mathbb T^-$ an isomorphism over $\mathcal O$. This proves (2).

The inclusion of scalars in $A$ is primitive because the identity acts primitively on the Fourier lattice. Choose $v\in A$ such that $1,v$ is an $\mathcal O$-basis. Then $A$ is monogenic of degree two, so (2) presents $\mathbb T$ by two monic quadratic equations, a complete intersection. More explicitly, the coefficient of $vU$ gives a perfect associative pairing on $\mathbb T$ in the basis $1,v,U,vU$ by the two monic equations. Hence its dual $S$ is free of rank one. The full block has residue field $k$. The good residual character has values in $k$, $U_3=3$ in the residue field, $U_q=0$ and $U^2=-p$. Locality passes to $A$ by integrality and its residue field is also $k$. Translating $v$ by a lift of its residue class shows that $A/pA$ is the algebra of dual numbers. This proves the stated special-fiber presentation. At a good inert prime $\iota(T_\ell)=-T_\ell$, proving the integral divisibility in (2). The quotient is an element of the actual Hecke order over both roots.

For the marked numerator one needs the action on the vector in addition to the involution on the algebra. In the unfolding of [the cyclic reference, equation (7)](../notes/2026-12-14-the-original-weight-three-rankin-period-against-a-cyclic-reference-with-an-exact-single-study-prime-denominator.md), the coefficients of $f$ at positive powers of $3,q$ vanish, so these old factors for $H^\#$ are one apart from the common volumes. At $p$ only even powers enter and their factor is the same at both roots. At the remaining primes the numerator is unchanged under the primitive twist because $f^\epsilon=f$. The two normalized newforms $g,g^\epsilon=\bar g$ have equal Petersson norm, by conjugating coefficients and reflecting the upper half plane. Thus the actual coefficient of $H^\#$ on each member of this pair is equal, including when both vanish. Consequently $CeH^\#=eH^\#$. The exact identity $UK_1^\#=H^\#$ and injectivity of $U$ on the torsion-free block give $CeK_1^\#=-eK_1^\#$. Now (1) proves (3) and its stated consequences on the marked forms. For the other old tests, the integral comparison gives $eH_s=A_s eH^\#$, with $A_s$ a good-Hecke element. Applying the relation with $U$ gives $eK_{1,s}=A_s eK_1^\#$ as well, so both containments transport. Equality of contents (3) was asserted for the specified infinity test, whose twist sign was computed.

The vanishing at both marked degeneracies uses the clean hypothesis and gives a lower bound on divisibility. Determining the next digit of the original period or bounding its entire index at infinitely many study primes requires an additional arithmetic estimate.
