# R3283 — The characteristic-zero strict class on the original curve and an inert finite-field criterion for finiteness of the entire usual primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-characteristic-zero-strict-class-on-the-original-curve-and-an-inert-finite-field-criterion-for-finiteness-of-the-entire-usual-primary.md)。以下保留全部证明正文。

# The characteristic-zero strict class on the original curve and an inert finite-field criterion for finiteness of the entire usual primary

Use $A:y^2=x^3+225$, $E=E_1$, $K=\mathbf Q(\sqrt{-3})$, and a sufficiently large strong-ray split prime $p=\pi\bar\pi$. Let $\Phi$ be the true holomorphic inverse tame character for the numerator, $T_\Phi$ its rank-one integral Tate module at $\pi$, and $T_A=T_{\bar\pi}A$. On the anticyclotomic $\mathbf Z_p$-tower with generator $s$ and $\gamma=1+p$ the original ratio of characters is
$$
                    T_\Phi=T_A\otimes\kappa,\qquad \kappa(s)=\gamma .
$$
This is the [inverse-weight character identity](../notes/2026-12-13-the-exact-interchange-of-the-two-original-selmer-conditions-at-every-inverse-weight-wild-character.md) with trivial additional wild twist. Retain the [integral norm-compatible global system](../notes/2026-12-13-no-global-denominators-for-the-normalized-heegner-tensors-and-an-integral-trace-compatible-pair-over-the-original-coefficient-integers.md) $z=(z_{B,b})$ in the point module $\mathcal M=\varprojlim_{\rm Tr} M_b$, where level $b$ has degree $n_b=p^{b-1}$.

Specialization of the Kummer class of $z$ at $s=\gamma$ gives a class
$$
             Z_{A,p}\in H^1(K,T_A)
$$
satisfying the old finite conditions and zero localization at **both** places over $p$. It satisfies
$$
          Z_{A,p}\ne0\quad\Longleftrightarrow\quad
                         |\Sha(A/\mathbf Q)[p^\infty]|<\infty .          \tag{1}
$$
For this equivalence use the [purely global divisibility criterion](../notes/2026-12-13-a-purely-global-heegner-divisibility-criterion-and-the-two-localization-factors-in-the-original-selmer-module.md). At every precision $p^m$ we give an exact test for $Z_{A,p}\bmod p^m$ using the genuine Heegner orbit in $E(\mathbf F_{q^2})$ at auxiliary inert rational primes $q$. In particular the right side of (1) is equivalent to the existence of one finite-field success for some $m$ and $q$.

## Saturation at the original arithmetic character

Write $\Lambda=\mathbf Z_p[[\Gamma]]$ and use the Iwasawa coefficient module $\mathbb T=T_\Phi\otimes\Lambda$ with a Galois element acting through its inverse group element on the second factor. Its quotient at $s=\gamma$ is $T_A$. Continuous Shapiro identifies $H^1(K,\mathbb T)$ with the inverse limit of finite-layer cohomology with trace; one may work with the fixed finite set of places containing the old bad places and $p$. At finite level this is ordinary induction, and passage to the compact limit uses the vanishing of the inverse-limit error from degree zero (the modules have no invariants). The coefficient exact sequence gives an injection
$$
 H^1(K,\mathbb T)/(s-\gamma)H^1(K,\mathbb T)\hookrightarrow H^1(K,T_A).
$$

In addition $\mathcal M$ is saturated inside this cohomology for division by $s-\gamma$. Indeed for each finite layer $K_{b-1}$ the quotient of $H^1(K_{b-1},T_\Phi)$ by $M_b$ is torsion-free over $\mathbf Z_p$: the Kummer exact sequences map it injectively to the Tate module of the Weil–Châtelet group, taking the coefficient component. The finite Mordell–Weil reductions have surjective transitions in the Kummer inverse limit. If $(s-\gamma)y\in\mathcal M$, the image of $y_b$ in this quotient is killed by $\gamma^{n_b}-1\ne0$, by $s^{n_b}=1$. Therefore $y_b\in M_b$ at every level; compatibility puts $y$ in $\mathcal M$. In particular $\mathcal M/(s-\gamma)\mathcal M$ injects at the original character. By the global divisibility criterion $z\notin(s-\gamma)\mathcal M$ is exactly the right side of (1).

At $\pi$ the localization of $z$ is $V(s/\gamma-1)$ times the reference generator, and $V(0)=0$. At $\bar\pi$ the finite Kummer class in the inverse tame coefficient line is zero at every layer, by the zero local condition and nonexceptional residual invariants. Thus $Z_{A,p}$ is strict. Away from $p$, specialization is unramified at good places since the tower is unramified there; the finite old inertia conditions also persist, as can be checked after the fixed prime-to-$p$ extension giving good reduction. Consequently the class is in the compact usual Selmer group for $T_A$. Changing the coherent generator $z$ by a group-ring unit changes the specialization by a $p$-adic unit.

## All finite digits from one weighted global point

Take $b=m\ge1$, $n=p^{m-1}$ and
$$
         N_{\gamma,m}=\sum_{j=0}^{n-1}\gamma^{-j}s^j
                             \in(\mathbf Z/p^m)[\Gamma_{m-1}].
$$
Over $K_{m-1}$ the characters of $T_\Phi$ and $T_A$ agree modulo $p^m$, because $\gamma^n\equiv1\bmod p^m$. Under this identification the specialized Iwasawa class modulo $p^m$ is corestriction of the finite-level Kummer class of $z_{B,m}$ with values in $T_A/p^m$. This follows from the finite induced coefficient module: the evaluation of the group element $s$ at $\gamma$ untwists $T_\Phi$ by $\kappa$, and the resulting map from the induced module is corestriction. After restricting back to $K_{m-1}$ the corestriction is the sum of translates in the untwisted coefficient action, namely $\gamma^{-j}s^j$ on the original point Kummer classes. Restriction on the base $H^1(K,T_A/p^m)$ is injective, since $(T_A/p^m)^{G_{K_{m-1}}}=0$, already by its nontrivial residual tame character. The Kummer map on points modulo $p^m$ is injective. Thus
$$
 Z_{A,p}\in p^mH^1(K,T_A)
    \quad\Longleftrightarrow\quad
             N_{\gamma,m}z_{B,m}=0\text{ in }M_m/p^m M_m.               \tag{2}
$$
Equivalently use $N_{\gamma,m}v_{B,m}$ for the genuine unscaled top Heegner tensor in its integral coefficient extension. The two generators have equal integral group-ring orbit by the normalized-tensor theorem; each is a group-ring multiple of the other, and $sN_{\gamma,m}=\gamma N_{\gamma,m}$ modulo $p^m$. Faithful flatness and the two inclusions show that the tests coincide. In fact the two generating elements of their free characteristic-zero regular orbit differ by an integral group-ring unit, so their two weighted readings differ by a scalar unit modulo $p^m$.

## A finite-field test using the true orbit

For a fixed $m$, prescribe splitting of $(q)$ in the finite old and tame data, $F_m$ of the [anticyclotomic point tensor](../notes/2026-12-13-the-exact-anticyclotomic-field-of-the-original-logarithm-tensors-and-integral-descent-of-points-by-one-diagonal-involution.md), and the $p^m$-torsion fields used in the Kummer identifications. Any additional fixed finite abelian extension of $K$ may be prescribed as well. Then
$$
 \begin{split}
 Z_{A,p}\notin p^mH^1(K,T_A)
 \quad\Longleftrightarrow\quad
 &\text{at a positive-density set of inert rational primes }q\\
 &N_{\gamma,m}v_{B,m}\text{ has nonzero reduction in }
      (E(\mathbf F_{q^2})/\pi^m)\otimes_{\mathbf Z_p}\mathcal O ,
 \end{split}                                                           \tag{3}
$$
where $\mathcal O$ is the fixed local point coefficient ring, the tensor product uses the chosen CM component, and one chooses primes above $(q)$ matching the markings. Existence of a single such test also suffices. Take the coefficients of the weighted sum modulo $p^m$; this uses no $\gamma$-adic limiting computation at $q$.

To prove the forward direction restrict the nonzero class from (2) to $G_*=G_{K^{\rm ab}}$. Restriction is injective because the abelian quotient contains a central element acting on $T_A/p^m$ with reduction different from one. Thus its $H^1$ vanishes by the central-element identity. We get a nonzero homomorphism $l:G_*\to T_A/p^m$. Its conjugation character is $\bar\psi_A\bmod\pi^m$. For complex conjugation $c$ the character of $l\circ\operatorname{Ad}(c)$ is its conjugate, with distinct residual character. The joint image of the two homomorphisms splits into its two projections: on it choose an element of $G_K$ giving distinct residual scalars, and apply the two spectral projectors, whose denominator is a unit modulo $p^m$. One can choose $g\in G_*$ with $l(g)\ne0$ and $l(cgc^{-1})=0$. Then $h=cg$ is inert on $K$ and $l(h^2)\ne0$. Chebotarev in the finite normal closure containing the data and the kernel field of the finite cocycle gives the required primes. At $(q)$ restriction agrees with finite-field Kummer evaluation for the weighted actual point by (2), good reduction and the prescribed splitting. In the reverse direction a globally zero class has zero reduction in every such test. Since the compact cohomology has separated $p$-adic filtration, (1) and (3) give the existence criterion.

## The rational-point line when the usual primary is finite

On the finite side of (1), the same $\bar\pi$-primary over $K$ is finite by restriction and conjugate CM decomposition for the rational curve. Compact Kummer then identifies $Z_{A,p}$ with an element of the original Mordell–Weil lattice. If $P_1,P_2$ give a $p$-integral rational basis at rank two, they give a basis of its chosen CM component over $K$, since rational points generate there up to the fixed factor $6$. Let $l_1,l_2$ be their local elliptic logarithms at the connected $\bar\pi$-place in a common rational differential, and take $a$ generating their fractional $\mathbf Z_p$-ideal. Strictness gives
$$
         Z_{A,p}=c_p\big((l_2/a)P_1-(l_1/a)P_2\big),
                               \qquad 0\ne c_p\in\mathbf Z_p.           \tag{4}
$$
The vector in parentheses is primitive. The ambient compact Kummer lattice of points is $p$-saturated in cohomology, so $v_p(c_p)$ is exactly the greatest $m$ for which (2) vanishes, taking $m=0$ if the first digit is nonzero. The ratio of the two nonzero logarithms is transcendental over the algebraic numbers in this embedding by the $p$-adic elliptic logarithm independence theorem, since the points are CM-linearly independent. Hence the successful characteristic-zero specialization has genuinely nonalgebraic projective coordinates in this rational basis. The finite-field and global criteria still require a successful pair $(m,q)$ for infinitely many different study primes to conclude the main assertion.
