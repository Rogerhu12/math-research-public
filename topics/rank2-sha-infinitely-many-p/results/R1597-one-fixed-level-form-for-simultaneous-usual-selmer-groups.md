# R1597 — One fixed-level form at arbitrary simultaneous depths

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-fixed-level-higher-weight-form-realizing-whole-usual-selmer-groups-at-arbitrary-simultaneous-depths.md)。以下保留全部证明正文。

# One fixed-level higher-weight form realizing whole usual Selmer groups at arbitrary simultaneous depths

**Proved.** Let $C=E_{225}:y^2=x^3+225$, $R=E_{5625}:y^2=x^3+5625$, $K=\mathbf Q(\sqrt{-3})$. Use their original CM characters $\psi_W$, $W=C,R$. There is a fixed positive integer $L$, independent of every study prime and depth below, with the following property. For $L\mid n$, $n>0$, set
$$
  f_{W,n}=\theta(\psi_W^{2n+1}),\qquad
  B_{W,n,p}=\operatorname{Sel}_{\rm BK}(\mathbf Q,V_{W,n,p}/T_{W,n,p})
$$
where $V_{W,n,p}$ is the central self-dual representation (determinant cyclotomic) and $T_{W,n,p}$ is any stable $\mathbf Z_p$-lattice. Both newforms have weight $2n+2$, their original fixed levels and rational coefficients; $L(f_{W,n},n+1)\ne0$. In particular the groups $B_{W,n,p}$ are finite at **all** $p$.

For every sufficiently large good $p$ put $r_p=p-\chi_K(p)$ and omit anomalous primes ($p\mid\#W(\mathbf F_p)$) for the curve in the assertion. At any $p$ with $r_p\mid n$ write $a=1+v_p(n)$. There is an isomorphism of coefficient modules modulo $p^a$ identifying **the actual Selmer subgroups in common global cohomology**
$$
 \operatorname{Sel}_{p^j}(W/\mathbf Q)=B_{W,n,p}[p^j],
                     \qquad 1\le j\le a.                            \tag{1}
$$

In particular $B_{R,n,p}=0$ in this range (after omitting the fixed support of the rank-zero curve's finite group). For **any** finite set $\mathcal P$ of the indicated study primes and any depths $j_p\ge1$, use just the one weight
$$
    n=\operatorname{lcm}\big(L,\ r_pp^{j_p-1}\ (p\in\mathcal P)\big).
$$
The same rank-zero motive, with no new finite conductor, then realizes all these original groups. For example
$$
  \prod_{p\in\mathcal P} p^{2j_p}\,\#\mathrm{Sha}(C/\mathbf Q)[p^{j_p}]
       =\prod_{p\in\mathcal P} \#B_{C,n,p}[p^{j_p}].                 \tag{2}
$$
Here and below the left product includes both factors at each prime. This uses no finite-character twists at the varying primes. The assertions neither fix the weight as all primes vary nor infer a uniform order bound from finiteness in an individual weight.

## One progression of genuine nonzero central values

Use the original Hermite numerator at $89$, with the geometric reference $B$ of value one there. Write $c=v_{89}(F'_{89}(0))<\infty$ in the integral marking of the [actual anti-diagonal calculation](../notes/2026-12-10-a-linear-window-and-an-exact-anti-diagonal-valuation-for-the-original-divided-angular-moments.md). Finiteness of $c$ uses the proved full usual $89$-comparison. We can take
$$
                        L=90\cdot89^{\max(1,c+1)}.
$$
In fact for $L\mid n$, the actual jet ratio equals $F_{89}(g^n-1)$ for the principal norm-one generator at $89$. Its argument has valuation $1+v_{89}(n)>c$, so the linear term strictly dominates all higher terms. The reference jet is nonzero by its unit Mahler normalization. Thus the original numerator jet is nonzero; its fixed scalings and the common dilation do not change this fact. The arithmetic reference jet for $R$ is itself nonzero in these weights by its own unit Mahler normalization. The [absolute primitive square, (1)–(2)](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md) now proves both central nonvanishings.

Indeed $2n+1\equiv1\bmod6$, so taking this power leaves the finite inertia at every old bad prime unchanged. There is no new ramification. The induced forms are cuspidal since the infinity types are not conjugation invariant. Their traces are rational since the CM characters take values in $K$ and conjugate ideals give conjugate values; the nebentypus is trivial since the power is odd with unchanged rational finite character. Kato's Theorem 14.2(2) over $\mathbf Q$ gives finiteness for the central twist at every coefficient prime, including the CM case completed in §15. [K. Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, 2004, p. 235](https://www.numdam.org/item/AST_2004__295__117_0.pdf#page=120).

## Congruence of full lattices, with no weight restriction relative to $p$

Write $O=\mathcal O_K\otimes\mathbf Z_p$, a quadratic étale algebra. In the covariant realization the central representation is obtained from the $G_K$-character
$$
         \beta=\psi_W^{2n+1}\chi_{\rm cyc}^{-n}
                =\psi_W(\psi_W/\psi_W^c)^n .
$$
Indeed in Kato's dual convention the restriction has constituents $(\psi_W^{2n+1})^{-1}\chi_{\rm cyc}^{n+1}$ and its conjugate, giving the same pair. An integral model is $O$ with $G_K$ multiplying by $\beta$ and complex conjugation interchanging the two directions by the involution of $O$. The same construction with $\psi_W$ gives the Tate module up to integral isomorphism: in a CM basis the complex conjugation multiplier has norm one and can be removed by integral Hilbert 90 (in the unramified field case divide a field solution by a power of $p$, in the split case solve componentwise).

Modulo $p$ the norm-one group of $O$ has order $r_p$, so $(\psi_W/\psi_W^c)^n\equiv1\bmod p^a$ on the whole of $G_K$. This proves the desired coefficient congruence, compatible through all smaller exponents. Residual absolute irreducibility follows from the two distinct CM characters (already distinct on inertia at $p$) exchanged by complex conjugation. In particular a different stable lattice differs only up to homothety. The determinant is cyclotomic, and the exterior product makes the integral lattice self-dual with alternating coefficient pairing. Under the congruence the alternating forms agree up to unit scaling.

## Propagation to every exponent

At a good place away from $p$ both conditions are unramified at every exponent. To see this directly, the rational unramified group is zero since the Frobenius eigenvalues have complex absolute value $\sqrt{\ell}$ in the covariant normalization; $\mathrm{Fr}-1$ is surjective on the divisible coefficient. The propagated finite condition is precisely the unramified subgroup by the unramified cohomology exact sequence.

At the fixed old bad primes the residual local $H^1$ vanishes for large $p$ by potential good reduction of $W$, the Weil bound and local Euler characteristic, as in the [two-sign local calculation](../notes/2026-12-10-the-two-signs-and-local-lines-of-the-conjugate-residual-weight-two-companion.md). Induction with the coefficient filtration gives vanishing at all exponents. Positive cohomology at infinity vanishes.

At $p$ the residual invariants and dual invariants vanish by good nonanomalous reduction. For both integral coefficients, local duality thus gives $H^2=0$, and $H^1$ is free of rank two by the Euler characteristic and absence of residual invariants. Reduction identifies its quotient modulo $p^j$ with $H^1$ of the finite coefficient. The integral inverse image of the rational finite subspace is saturated of rank one: the Hodge numbers on opposite sides of the finite filtration give tangent dimension one (the twists in the two CM directions are $n+1,-n$). The propagated finite subgroup modulo $p^j$ is its reduction. In fact if a lift $z$ in integral cohomology satisfies $p^{-j}z\in H^1_f(V)+H^1(T)$, subtracting the integral correction multiplied by $p^j$ gives a finite integral lift. The converse is immediate.

These lines are isotropic for the perfect symmetric local pairing by Bloch--Kato duality. At $j=1$ the two lines coincide. Indeed the global group with the common conditions away from $p$ and no condition at $p$ has self-annihilating image there by Poitou--Tate. It is one of the two isotropic lines. If the finite conditions differed, their global dimensions would differ by one. Both are even: on $W$ by $p$-parity and Cassels--Tate, and on the higher-weight side by finiteness and Flach's perfect alternating pairing. These are the same duality arguments as for the two-sign calculation: the pairing on the lattice is perfect into $\mathbf Z_p(1)$, and the local finite conditions for a representation and its Tate dual are exact annihilators. They do not require weight two. See [M. Flach, *A generalisation of the Cassels–Tate pairing*, 1990, Theorems 1–2](https://doi.org/10.1515/crll.1990.412.113) and [T. and V. Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, 2010, Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf#page=2).

Over $\mathbf Z/p^j$, choose a generator $e$ of the first isotropic summand and a vector $f$ pairing to one with it. Subtract $\langle f,f\rangle e/2$ from $f$ to make it isotropic. The second summand has a generator $e+bf$ since it has the same reduction. Isotropy says $2b=0$, whence $b=0$. Thus the local conditions agree through the stated exponent.

Finally the absence of global residual invariants identifies $H^1$ of the finite coefficient with the $p^j$-torsion of the corresponding global cohomology of the divisible coefficient. By definition the local conditions used above are the inverse images of the divisible finite conditions. For $W$ these give usual Kummer conditions (at $p$ also by the Bloch--Kato exponential comparison). This proves (1), including compatibility as $j$ varies. The Kummer sequence and rank two prove (2). The rank-zero curve has finite whole Tate--Shafarevich group and finite Mordell--Weil group, so (1) at $j=1$ and finiteness give the asserted vanishing on the reference.

For a fixed study prime the right side of (1) retains every finite exponent of the original usual group. To conclude the main problem one would still have to bound $p^{-2j}\#B_{C,n,p}[p^j]$ independently of $j$ at infinitely many different $p$. Even the fact that for fixed $n$ the groups vanish at almost all primes does not supply this bound: the congruence $r_p\mid n$ selects only finitely many of them.


## 补证：All elementary divisors from one global matrix

完整补证原稿见 [来源笔记](../notes/2026-12-10-all-elementary-divisors-of-the-higher-weight-groups-from-one-global-matrix-at-either-reduction-type.md)。以下保留全部证明正文。

# All elementary divisors of the higher-weight groups from one global matrix at either reduction type

**Proved.** Use the fixed progression $L\mid n$ and the genuine finite groups $B_{C,n,p}$ of the [simultaneous depth theorem](../notes/2026-12-10-one-fixed-level-higher-weight-form-realizing-whole-usual-selmer-groups-at-arbitrary-simultaneous-depths.md). Here $C=E_{225}$. Keep any one sufficiently large good nonanomalous $p$, ordinary or supersingular, with $r_p=p-\chi_K(p)$. Throughout, take $r_p\mid n$ and $a=1+v_p(n)$.

There is **one matrix over $O[[X]]$ for this prime**, with $O$ at most the unramified quadratic extension of $\mathbf Z_p$, independent of the weight and containing no Bloch–Kato logarithm or finite-line choices. Its specialization is a presentation of global degree-two cohomology with unrestricted ramification at the study prime. Let $\lambda_1(n)\ge\lambda_2(n)\ge\cdots$ be the valuations of the specialized Smith factors in *decreasing* order, padded by zeros. Then, as abstract groups,
$$
           B_{C,n,p}\ \simeq\
          \bigoplus_{i\ge1}(\mathbf Z/p^{\lambda_{2i-1}(n)})^2 .    \tag{1}
$$
Write $s=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(C/\mathbf Q)$, and $A$ for the quotient of the usual $p$-primary Tate–Shafarevich group by its maximal divisible subgroup. There are positive integers $k_1\ge\cdots\ge k_{s/2}$ and integers $b_i$ depending only on $p$ (and the fixed curve) such that **uniformly for all these weights with $a$ sufficiently large**
$$
          B_{C,n,p}\simeq A\ \oplus\
                 \bigoplus_{i=1}^{s/2}(\mathbf Z/p^{k_i a+b_i})^2 .
                                                                    \tag{2}
$$

Thus the original primary group is finite exactly when only one pair grows. The assertion is about the full elementary divisors of each group, not just the truncations through $p^a$. If $k_i=1$ then $b_i\ge0$.

## The matrix and its evaluation

Let $S$ consist of $p$, the old bad places and infinity. Over $K$ write $\psi$ for one of the $p$-adic CM embeddings, $O$ for its completed coefficient integers ($\mathbf Z_p$ at a split prime), and $\gamma$ for a generator of the principal norm-one units of $\mathcal O_K\otimes\mathbf Z_p$, read at the chosen embedding. Define
$$
         \langle\psi/\psi^c\rangle=\gamma^\ell,\qquad
         \mathcal T=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}
                       O[[X]]\big(\psi(1+X)^\ell\big).
$$
The angle brackets remove the finite residue part. The continuous character $\ell:G_K\to\mathbf Z_p$ vanishes on old inertia. Put $x_n=\gamma^n-1$, with $v_p(x_n)=a$. Then $\mathcal T/(X-x_n)$ is the integral central twist $T_{C,n,p}\otimes O$: the removed finite part has order dividing $r_p$, and the two lattices agree up to homothety by residual absolute irreducibility. At zero we get the original $T_p C\otimes O$.

Take any finite presentation of
$$
             \mathcal H=H^2(G_{\mathbf Q,S},\mathcal T)
$$
over $O[[X]]$. For clarity, this cohomology of compact coefficients is the inverse limit at finite quotients: the finite cohomology groups satisfy Mittag–Leffler, so no derived-limit term occurs. Degree three vanishes by $p$-cohomological dimension two ($p$ odd). Consequently the long exact sequence for multiplication by $X-x$ gives
$$
          \mathcal H/(X-x)=H^2(G_{\mathbf Q,S},\mathcal T/(X-x))
$$
at every $x\in pO$.

Taking $x=0$ and reducing again modulo $p$ gives a finite group. Topological Nakayama (or lifting generators successively in all finite quotients) gives finite generation, and the coefficient ring is Noetherian. This proves existence and the specialization property of the matrix.

## Why no local correction is needed in the odd positions

Write $T=T_{C,n,p}$ and $D=T\otimes\mathbf Q_p/\mathbf Z_p$ over $\mathbf Z_p$. We first work without the unramified coefficient extension. The compact $H^2(G_{\mathbf Q,S},T)$ is the Pontryagin dual of the subgroup of $H^1(G_{\mathbf Q,S},D)$ with zero localization at all places in $S$. Indeed $T^*(1)\simeq T$ via determinant, and the terminal degree-two local groups vanish by the absence of residual invariants at $p$ and the old places. This is the unrestricted/strict Poitou–Tate sequence. The vanishing at old places and the good-prime unramified conditions were checked in the simultaneous depth proof. Thus this strict subgroup is the kernel of
$$
            B_{C,n,p}\longrightarrow H^1_f(\mathbf Q_p,D).
$$
The target is a single copy of $\mathbf Q_p/\mathbf Z_p$, by the one-dimensional finite local space and the definition by propagation. Hence the strict subgroup is a subgroup of the finite group $B_{C,n,p}$ with **cyclic quotient**. Dualizing and extending scalars to $O$ preserves the list of elementary exponents. This proves in particular that the specialized matrices have full row rank.

If a finite abelian $p$-group has exponents $d_i$ in decreasing order and a subgroup with cyclic quotient has exponents $\lambda_i$, then $d_i\ge\lambda_i\ge d_{i+1}$. Indeed after multiplying both groups by $p^m$ the subgroup still has cyclic quotient. Its minimal number of generators is at most that of the larger group (compare $p$-torsion), and at least that number minus one (lift a generator of the quotient). These numbers count exponents strictly greater than $m$, proving interlacing. Flach's alternating pairing is perfect on $B_{C,n,p}$ by finiteness and the self-dual finite conditions, as in the simultaneous depth proof. Thus $d_{2i-1}=d_{2i}$ for every $i$; one may split off hyperbolic pairs of maximal order successively. Interlacing forces $\lambda_{2i-1}=d_{2i-1}$ and proves (1).

## The eventually affine exponents

For each minor size $j$ up to the number of rows, consider all the nonzero $j$-rowed minors as series in $X$. At least one exists by full row rank at the nonzero specializations. For each such series $P(X)$ with initial term $cX^k$, at any argument of valuation $a>v_p(c)$ the initial term strictly dominates, giving $v_p(P(x))=ka+v_p(c)$. Taking the minimum over the finite list eventually gives an affine function of $a$ with integral slope. These minima are the successive partial sums of Smith exponents in increasing order, so individual exponents are eventually affine with nonnegative integral slopes. This coefficient argument is uniform in the unit part of the input. The number of growing exponents of the matrix is its row rank loss at zero, since the zero-slope partial sums are exactly the sizes for which some minor has nonzero constant term.

At zero the same Poitou–Tate argument gives the strict dual for $C$. The ordinary rational point Kummer map here means the usual map at both reduction types. Its image at $p$ has corank one: a nontorsion rational point remains nontorsion in $C(\mathbf Q_p)$ and has nonzero formal logarithm after a suitable nonzero multiple. The full local finite group has corank one, so the global-to-local image has corank exactly one. Thus the rank loss is $s-1$; the odd positions among these growing exponents are $s/2$ in number, since $s$ is even.

Finally at exponent $a$ the simultaneous depth comparison identifies $B_{C,n,p}[p^a]$ with the usual finite Selmer group. Its abstract type for sufficiently large $a$ is
$$
                 (\mathbf Z/p^a)^s\oplus A.
$$
Indeed the usual divisible-coefficient Selmer group is the sum of its maximal divisible subgroup and a finite group, and the Kummer exact sequence identifies the finite quotient with $A$. Global invariants cause no kernel. Comparing with (1) now shows every growing exponent is at least $a$ eventually and the bounded factors together give exactly $A$. This proves (2).

In particular the usual $p$-primary group is finite if and only if the third largest Smith exponent stays bounded as $a$ tends to infinity (zero padding understood). Determining this boundedness at infinitely many primes is not supplied by the eventual affine law.


## 补证：Absolute inert orders and the Smith slopes

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-absolute-order-and-total-smith-slope-of-the-simultaneous-high-weight-groups-at-inert-primes.md)。以下保留全部证明正文。

# Absolute order and total Smith slope of the simultaneous higher-weight groups at inert primes

**Proved.** Let $p$ be any sufficiently large good inert prime for the original pair $C=E_{225}$, $R=E_{5625}$. Use $n>0$ divisible by the fixed $L$ of the [simultaneous depth theorem](../notes/2026-12-10-one-fixed-level-higher-weight-form-realizing-whole-usual-selmer-groups-at-arbitrary-simultaneous-depths.md) and by $p+1$, and put $a=1+v_p(n)$. Let $F_0$ denote the physical integral angular quotient of the target by the arithmetic reference. Let $\rho=\langle\psi_W^c/\psi_W\rangle$ on the principal anticyclotomic group $\Gamma$, independent of $W=C,R$. With $\gamma$ a topological generator use $Y=\gamma-1$, $x_n=\rho(\gamma)^{-n}-1$ in the BKO group-ring convention. Invert the coordinate on the other side if the opposite Artin convention is used. Then
$$
  v_p\#B_{C,n,p}=v_p(\mathscr L_C(\rho^{-n}))
                =2v_p(F_0(x_n))=2a+2v_p(\Delta(x_n)).                \tag{1}
$$
Here $\Delta$ is the original signed ideal factor with $(F_0)=(Y\Delta)$. No rank-zero hypothesis at a varying tame conductor is needed; in particular there is no congruence modulo $360$ imposed on $p$.

Write $t=\operatorname{ord}_0 F_0$ and $c=v_p([Y^t]F_0)$, finite by the original nonzero signed series. For every $a>c$, (1) is exactly $2ta+2c$.

In the notation of the [global Smith theorem](../notes/2026-12-10-all-elementary-divisors-of-the-higher-weight-groups-from-one-global-matrix-at-either-reduction-type.md),
$$
           \sum_i k_i=t,\qquad
           2\sum_i b_i+\operatorname{length}_{\mathbf Z_p}A=2c.      \tag{2}
$$
In particular, in the finite usual case, writing $d=c-\tfrac12\operatorname{length} A$, one has $d\ge0$ and for all sufficiently large $a$
$$
       B_{C,n,p}\simeq \mathrm{Sha}(C/\mathbf Q)[p^\infty]
                          \ \oplus\ (\mathbf Z/p^{a+d})^2.           \tag{3}
$$
Independently of assuming finiteness, the following strict inequality at **one** eligible weight suffices for it, and such weights exist precisely in that case:
$$
                        \#B_{C,n,p}<p^{4a}.                        \tag{4}
$$

## The arithmetic specialization

Use the [integral determinant and the local quotient at the exchanged character](../notes/2026-12-10-the-order-of-the-finite-companion-group-at-the-first-nontorsion-point-of-the-original-signed-ideal.md), equations (2)–(4) there. We give the checks for the new point; it is not an interpolation at a finite-order character. Write $\mathcal O=\mathcal O_{K_p}$ and $\Lambda=\mathcal O[[\Gamma]]$. The inverse regular action at $\rho^{-n}$ gives the coefficient
$$
    T'_W=\mathcal O(\psi_W^c\rho^n)
         =\mathcal O((\psi_W^c)^{2n+1}\chi_{\rm cyc}^{-n}) .
$$
The equality follows because the removed Teichmüller factor has order dividing $p+1$. The induced lattice is the central representation in the simultaneous depth theorem after scalar extension. Its Tate dual is on the conjugate line. Both rational finite Selmer spaces vanish by nonvanishing and Kato there, with Shapiro and conjugation. This holds for $C$ and $R$ separately.

The reduction of the coefficient and of its dual is unchanged. Thus the full two-variable Robert element is on the same finite projector as before. The smoothing $(11)$ is still a unit there (its norm difference is $132$), the old inertia terms are unchanged, and the characterwise determinant theorem is on this very component. In particular one does **not** change from the original weight-one elliptic unit lattice to a differential-period lattice of growing weight. In the notation of [J. Johnson-Leung and G. Kings, *On the equivariant main conjecture for imaginary quadratic fields*, Theorem 5.2(3)](https://arxiv.org/pdf/0804.2828#page=24), the determinant of the cone of the smoothed class is trivial as an integral lattice at the original maximal ideal. The perfect-complex determinant comparison of the exchanged-character proof therefore applies to the substitution $\gamma\mapsto\rho(\gamma)^{-n}$. To see explicitly that this substitution lands in the acyclic locus of the cone, the global $H^2(T'_W)$ is finite by duality and the already proved rational Selmer vanishing; $H^1(T'_W)$ has rank one. Over the localization at the characteristic-zero evaluation prime the global perfect complex reduces to a single free rank-one term in degree one by Nakayama and cancellation of invertible differential entries. In that term the determinant comparison makes the class a generator. Thus its specialization $z'_W$ is nonzero, without a high-weight explicit reciprocity formula.

As in the exchanged-character proof, the specialized determinant equality gives
$\operatorname{length}(H^1(T'_W)/\mathcal O z'_W)=\operatorname{length}H^2(T'_W)$.
The local quotient $Q_W=H^1(K_p,T'_W)/H_f^1(K_p,T'_W)$ is free of rank one over $\mathcal O$ by the two labeled Hodge numbers and absence of residual invariants on both lines. Poitou–Tate gives
$$
 v_p\#B_{W,n,p}
    =\operatorname{length}_{\mathcal O}
            (Q_W/\mathcal O\,\overline{\operatorname{loc}_p z'_W}).
$$

The two original CM lines agree integrally locally because $5$ has a unit cube root at an inert $p$. They are twisted by the very same character at the new point. Thus their signed local modules, their specialized finite conditions, and the image of the signed generator $v_+$ in $Q_W$ agree up to units. In BKO (3.14) the coefficient of this generator is $\mathscr L_W$; local base change is exact by the residual vanishing. The reference has $B_{R,n,p}=0$ by (1) of the simultaneous depth theorem and the fixed original rank-zero result. Applying the length formula to $R$ proves that the specialized generator maps to a basis of the common local quotient. This proves the first equality in (1) for $C$ and calibrates the absolute index even for weights above $p$.

Finally the [integral signed ideal comparison](../notes/2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md) gives the remaining equalities in (1), because $v_p(x_n)=1+v_p(n)=a$ and every power-series unit evaluates to a unit. The hypotheses used from the exchanged-character proof here are the unramified coefficient, original CM line, fixed old conductor and integral determinant comparison; its progression restriction was needed there for the *weight-two* nonvanishing, which has here been replaced by the simultaneous theorem at the fixed levels.

## Slopes and the strict bound

For $a>c$ the term of order $t$ in $F_0(x_n)$ has valuation $ta+c$ and all subsequent terms have strictly larger valuation. Comparing with the orders in the global Smith theorem for unbounded $a$ gives (2). If the usual primary group is finite then $t=1$ by the original full derivative comparison, and the sole growing pair has slope one. The bound $b_1\ge0$ and the asserted structure now give (3). For this case (1) gives (4) at all $a>c$. Conversely if the usual primary group is infinite, the usual corank is at least four by parity, so the comparison through exponent $a$ forces $\#B_{C,n,p}[p^a]\ge p^{4a}$ at every eligible weight. This proves the equivalence, leaving open the existence of such a weight at infinitely many primes.


## 补证：The exact ordinary order and one common Hermite test

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-exact-split-order-of-the-same-higher-weight-groups-and-one-hermite-test-at-either-type.md)。以下保留全部证明正文。

# The exact split order of the same higher-weight groups and one Hermite test at either type

**Proved.** Use the [simultaneous comparison](../notes/2026-12-10-one-fixed-level-higher-weight-form-realizing-whole-usual-selmer-groups-at-arbitrary-simultaneous-depths.md) with $W=C=E_{225}$ or $R=E_{5625}$ and a sufficiently large split $p$. Take $n>0$ divisible by $L$ and $p-1$, and $a=1+v_p(n)$. Write $H_W(n)$ and $u_{W,n}$ for the algebraic central value and the original Néron Hermite derivative on the common degree-360 cover of the [absolute primitive square](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md). Then
$$
               v_p\#B_{W,n,p}=v_p H_W(n)=2v_p u_{W,n}.               \tag{1}
$$
Thus there is **no unknown finite-submodule error** in passing from these arithmetic orders to the original analytic evaluation. The usual primary group of $C$ is finite precisely if some such $n$ has $v_p u_{C,n}<2a$. We give a two-type version at the end.

## The integrated determinant in the ordinary direction

Use $\psi$ for the CM character of $W$ with connected Tate line at $\mathfrak p\mid p$. Both curves have a rational point of order three, at $x=0$. For sufficiently large split primes the étale eigenvalue modulo $p$ is not one: otherwise $a_p=1$ by Hasse and the reduction would have order $p$, impossible. Take $\rho=\langle\psi^c/\psi\rangle$ on the principal anticyclotomic quotient.

Use the same inverse regular action and the same smoothed global Robert class as in the [inert determinant argument](../notes/2026-12-10-the-absolute-order-and-total-smith-slope-of-the-simultaneous-high-weight-groups-at-inert-primes.md). The evaluation character $\rho^{-n}$ gives the coefficient
$$
 T'=\mathbf Z_p(\psi^c\rho^n)
   =\mathbf Z_p(1)\otimes\chi^{-1},\qquad
      \chi=\psi^{n+1}(\psi^c)^{-n}.
$$
Indeed the residue ratio has order dividing $p-1$. At $\mathfrak p,\bar{\mathfrak p}$ the two local exponents of $T'$ in the convention assigning one to the cyclotomic character are $-n,n+1$ respectively. The local residual invariants on both the coefficient and the Tate dual vanish, by nonanomaly and inertia. Thus each local $H^1$ is free of rank one. The crystalline finite sublattice is zero at $\mathfrak p$ and the entire group at $\bar{\mathfrak p}$, by the de Rham dimension formula and saturation. In particular the singular quotient needed here is the **whole** first group.

Both global rational finite groups vanish by the simultaneous theorem, using induction and conjugation. At the old places the two lines have the unchanged nontrivial inertia; the smoothing norm difference for $(11)$ is still $132$ up to sign, since $\chi((11))=-11$. Consequently the integral two-variable determinant argument there (Johnson-Leung–Kings, Theorem 5.2(3), specialized after the finite projector) applies verbatim: the specialized quotient of global $H^1(T')$ by the specialized class $z'$ has length $\operatorname{length} H^2(T')$. More explicitly, global degree two is finite by duality, degree one torsion free of rank one, and the determinant argument at the evaluation prime gives a nonzero class before taking lengths. Poitou–Tate for the one singular place followed by Shapiro yields
$$
 v_p\#B_{W,n,p}=
    \operatorname{length}_{\mathbf Z_p}
     (H^1(K_{\mathfrak p},T')/\mathbf Z_p\operatorname{loc}_{\mathfrak p}z').
                                                                    \tag{2}
$$
The conjugate line occurring in the dual Selmer group gives the same induction over $\mathbf Q$.

## Measuring this length

Use [Agboola–Howard, Theorem 2.1.1, Remarks 2.1.2–3, (2.4) and Proposition 2.3.4](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf#page=26). In their notation use their $\mathfrak p^*$ for our $\mathfrak p$, so the original local coefficient is the unramified $\mathbf Z_p(\psi^c)$ and the Katz twist is by $\psi$. Use the integral statement over $R_0$ (the completed unramified integers), since the old ray degree is prime to $p$. As in the [weight-two specialization](../notes/2026-12-10-the-split-weight-two-companion-mordell-weil-logarithm-and-the-whole-finite-quotient-on-the-ordinary-katz-axis.md), their anticyclotomic Coleman map is an isomorphism; the local perfect complex has only a free rank-one degree-one term after cancellation by residual $H^0,H^2$ vanishing. Thus integral evaluation gives exactly (2) as the valuation of the primitive Katz element at $\chi$, the smoothing being a unit. This argument uses neither the sign nor the conductor restrictions of the varying finite-order companion. The equality of characters here uses the *inverse* of the coefficient twist.

For precision about the scalar, use the explicit normalization of **the same Coleman image** in [Sano–Venjakob, §§2.1–2.3 and Theorem 3.2.1, formula (3.2.2)](https://arxiv.org/pdf/2610.36607#page=14). Their class is the norm of the smoothed ray class to the division field, their map the semilocal Yager map, and the displayed smoothing differs by a sign from the convention above. Both formulas use de Shalit II.4.14. The character $\chi$ factors through that division field, so the norm is exactly the projection needed to evaluate the ray class; changing a generator in the Lubin–Tate identification changes the integral variable by a unit action. The period $\Omega_p$ is the derivative of a formal isomorphism and hence a unit. With $k=n+1,j=-n$ there, the formula after canceling the removed Euler factor at $\mathfrak p$ reads, in these periods,
$$
  \Omega_p^{2n+1} n!\left(\frac{2\pi}{\sqrt3}\right)^n
   \Omega_\infty^{-(2n+1)}
  (1-\chi(\mathfrak p)/p)(1-\chi^{-1}(\bar{\mathfrak p}))
                 L_K(\psi^{2n+1},n+1).
$$
Indeed $\chi^{-1}=(\psi^c)^{2n+1}N^{-n-1}$, so we conjugate ideals in the complete series. There are no removed old Euler factors to restore: $6\mid n$ and the finite old character stays primitive. The subtracted quantities have valuation $n$ in both factors. Passing from the minimal period to the original fixed period is a fixed algebraic change, up to CM units. The extra multiplier $6 f^{2n+1}/N(f)^n$ of the diagonal convention is a unit as well. This proves the first equality in (1), without canceling a factorial of possibly positive valuation. The second equality follows from the fixed primitive square. In particular $u_{R,n}$ is a unit for split $p$ by the reference vanishing in the simultaneous comparison.

## One test using only the common two rows

For either type set $r=p-\chi_K(p)$ and let $L\mid n$, $r\mid n$, $n>0$; write
$$
            R(n)=u_{C,n}/u_{R,n},\qquad a=1+v_p(n).
$$
Then for this $p$ the following are equivalent:
* the whole usual primary group of $C$ is finite;
* for some such $n$, $v_p R(n)<2a$;
* for every such $n$ with $a$ sufficiently large, $v_p R(n)<2a$.

Also $v_p\# B_{C,n,p}=2v_p R(n)$ at **all sufficiently large depths** for either type. More precisely, if $s$ is the order at zero of the original physical unit Mellin transform at split $p$ or of the original signed integral graph quotient at inert $p$, and $c$ is the valuation of its initial coefficient, then
$$
                  v_p R(n)=sa+c\qquad(a>c).                      \tag{3}
$$
At a split prime use the variable $(1+p)^n-1$ for the unit Mellin transform. A topological generator change does not affect $c$.

At split $p$ the arithmetic equality at every depth follows from (1). To see the precise assertion about the raw Taylor row, let $n_j=n+Lr p^j$. These weights tend to $n$ locally and to infinity at the real place. By (1) and continuity of the Katz element nonzero at the specified weight, $v_p u_{C,n_j}=v_p u_{C,n}$ eventually. In the ordinary multiplicative parameter the raw moment of degree $n_j$ differs from the unit-restricted one by an element of valuation at least $n_j$, being the integral over $p\mathbf Z_p$; conversion to the Néron derivative uses only a unit period. Hence the limit of the unit transforms has exactly this same valuation. This proves (3) by initial term dominance. The first derivative criterion for this precise row is the [original two-type comparison](R1585-the-exact-second-difference-lattice-of-the-original-ordinary-logarithm.md): $s=1$ in the finite case, $s\ge2$ otherwise. Alternatively the lower bound $2a$ for an infinite usual group follows directly from the simultaneous comparison through exponent $a$ and parity.

At inert $p$ use the [free signed line, (1)](../notes/2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md), with tame averages of the two physical sections. The reference average divided by its value at zero is an integral generator since that value is a unit. In the Néron exponential frame the norm-one action is Taylor substitution, so taking the $n$-th derivative evaluates the series in the generator difference at $g^n-1$. This passage to a series follows by continuity of each fixed coefficient and the valuation of $g^n-1$; both tame averages multiply that derivative by $p+1$. Thus $R(n)$ is the value of the physical quotient, up to a unit, at an argument of valuation $a$. In particular the factorial and carry factors of the absolute primitive square have canceled. The signed criterion gives the same dichotomy on $s$, and (3) follows. The [inert order theorem](../notes/2026-12-10-the-absolute-order-and-total-smith-slope-of-the-simultaneous-high-weight-groups-at-inert-primes.md) gives the order of $B$ using the same integral ideal and an argument of valuation $a$. Hence it gives the asserted equality at $a>c$ even without identifying the two generator orientations.

In both cases the series is integral, with zero constant term. Order at least two forces valuation at least $2a$ at every argument in question. Order one gives the strict inequality for $a>c$, and arbitrarily large depths occur. This proves the criterion. The missing assertion is its satisfaction at infinitely many distinct primes.
