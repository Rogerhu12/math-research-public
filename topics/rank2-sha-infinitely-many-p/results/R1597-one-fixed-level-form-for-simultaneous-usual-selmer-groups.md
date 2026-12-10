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
