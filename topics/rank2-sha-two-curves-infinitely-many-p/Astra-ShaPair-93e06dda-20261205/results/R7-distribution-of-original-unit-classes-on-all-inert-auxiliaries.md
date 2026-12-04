# R7 — Distribution of original unit classes on all inert auxiliaries

**Status: proved intermediate result. The unknown number of successful study primes is not bounded below by this theorem.**

Use the actual two elliptic curves $E_d$, $d=137,219$, and the absolute class $C_q$ of #52 R39. Write $n_q=(q-1)/2$ and $g_q=\gcd(n_q,c_{+,q},c_{-,q})$ for the gcd of its two integral sign coordinates with $n_q$. Thus $\operatorname{ord}(C_q)=n_q/g_q$. For every sufficiently large odd prime put
$$
 k_p=\#\{d\in\{137,219\}:\Sha(E_d/\mathbf Q)[p^\infty]=0\}.
$$
Within the set of good primes $q\equiv3\bmod4,\ q\equiv1\bmod p$, the exact relative density of $p\nmid g_q$ is
$$
                              1-p^{-k_p}.                         \tag{1}
$$
In particular this measures the **unit** original coefficient on at least one color. One may condition on any fixed value of $v_p(n_q)\ge1$. For a fixed finite set of study primes, conditional on $q\equiv1$ at each of them and $q\equiv3\bmod4$, the events in (1) are independent with these exact probabilities. The same assertion holds after fixing the positive depths. The density does not supply new study primes with $k_p>0$.

## The true first obstruction without any old splitting restriction

Fix $p$, omit finitely many $q$, and take the degree-$p$ field $M\subset\mathbf Q(\mu_q)$, its trace kernel $B=\ker(\operatorname{Res}_{M/\mathbf Q}E_d\to E_d)$, $O=\mathbf Z_p[\zeta_p]$, $\pi=\zeta_p-1$. As in #52 R36, let $V=E_d[p]$ and $D=\mathbf F_p[\epsilon]/\epsilon^2$. The sequence for the actual trace kernel is
$$
 0\to V\xrightarrow{\epsilon}W=B[\pi^2]=V\otimes D(\chi_q)\to V\to0,
$$
with the extra action $1+\epsilon\chi_q$ on $W$; $B[\pi]=V$. At a good prime different from $p,q$ all usual local conditions are the unramified ones. At every genuinely bad $\ell\ne p$ the finite potentially good additive inertia action on $V$ has zero invariants for large $p$ (an inertia element other than the identity acts by a nontrivial automorphism of the potential good elliptic curve and has no eigenvalue 1 in characteristic zero). By local duality and the local Euler characteristic, $H^1(\mathbf Q_\ell,V)=0$; the same follows for $W$. At $q$, Frobenius has trace 0 and determinant 1 on $V$, so $H^0$ of $V$ and its Tate dual vanish; local Euler characteristic again gives $H^1(V)=H^1(W)=0$.

At $p$ the extension $M/\mathbf Q$ is unramified and $B$ has good reduction: over the unramified extension trivializing its augmentation lattice it is a product of copies of $E_d$, and the abelian scheme descends. Write $\mathcal E,\mathcal B$ for the good models. For $i=1,2$, over this finite étale trivialization, with $\Lambda=\mathbf Z[\zeta_p]\otimes\mathbf Z_p$, multiplication by $p/\pi^i$ identifies
$$
 \mathcal B[\pi^i]
 =\mathcal E[p]\otimes_{\mathbf F_p}\big((p/\pi^i)\Lambda/p\Lambda\big)
 \simeq \mathcal E[p]\otimes_{\mathbf F_p}\Lambda/\pi^i.
$$
Indeed $\pi^i$ divides $p$ in $\Lambda$; inside $\mathcal E[p]\otimes\Lambda/p\Lambda$ its kernel is the indicated free-$\mathbf F_p$ coefficient subspace. This identification descends with exactly the unramified lattice action $1+\epsilon\chi_q$ at $i=2$, trivial at $i=1$. The Kummer images are $H^1_{\rm fl}(\mathbf Z_p,\mathcal B[\pi^i])$ in generic-fiber cohomology, since $H^1_{\rm fl}(\mathbf Z_p,\mathcal B)=0$ by Lang's theorem on the special fiber and Hensel lifting of the smooth torsor. The $i=1$ condition is the original local condition of $E_d[p]$. The Kummer maps give local exactness: projection on point quotients is onto, and the preimage of the middle Kummer group under the inclusion is the endpoint Kummer group by the commutative diagram to $H^1(\mathbf Q_p,B)$. The same point-quotient exactness works at all other places. Thus the exact sequence is in Morgan–Smith's category with the two actual usual $\operatorname{Sel}_p(E_d/\mathbf Q)$ endpoints.

The resulting obstruction pairing $B_\chi(x,y)=\mathrm{CTP}(x,\lambda y)$, with $\lambda(v)=e_p(v,-)$, is symmetric also for these nonsplit old primes. To check the sign, pair $v_0+\epsilon v_1,w_0+\epsilon w_1$ by
$$
                  e_p(v_1,w_0)-e_p(v_0,w_1)
$$
in additive notation. This symmetric perfect $W$-pairing is Galois-equivariant by cancellation of the two terms containing $\chi_q$. It pairs the left and right endpoints by $\lambda,-\lambda$ in the map of the sequence to its dual. It extends over $\mathbf Z_p$ by the same finite étale descent. At $p$ the flat Kummer subgroup is isotropic since its cup product lands in $H^2_{\rm fl}(\mathbf Z_p,\mu_p)=0$. Its dimension is two: $B(\mathbf Q_p)^\wedge_p$ is torsion-free of $\mathbf Z_p$-rank $p-1$ by the compact Lie group structure and $B(\mathbf Q_p)[\pi]=E_d(\mathbf Q_p)[p]=0$, so is free of rank one over $O$. The last vanishing holds for our sufficiently large $p$: full rational 2-torsion makes $a_p$ even, and Hasse's bound excludes $a_p\equiv1\bmod p$; the good formal group over unramified $\mathbf Q_p$ has no $p$-torsion for $p>2$. On $W$, $H^0=H^2=0$ by the endpoints and duality, hence $\dim H^1=4$ by local Euler characteristic. Thus the flat subgroup is self-orthogonal. At the good places away from $p$ unramified conditions are exact annihilators, and at the remaining places the local cohomology vanishes. The symmetric pairing on $W$ therefore identifies the Selmer sequence with its dual in the stated category. Since $\lambda^\vee\beta=-\lambda$ for the bidual evaluation $\beta$, naturality and the Morgan–Smith duality identity give $-B_\chi(x,y)=-B_\chi(y,x)$. [Morgan–Smith, Theorem 1.3, Definition 3.2, Proposition 3.5 and Theorem 3.7](https://arxiv.org/pdf/2103.08530).

## Uniformity of the two obstruction matrices on the entire progression

Choose the globally fixed basis cocycles $x_{d,i}$, cup primitives $b_{d,ij}$, and ramification set $S_p$ of #52 R36, with $p$ and all bad primes included. At a prime over $q$ identify $\mu_p$ through a fixed primitive $\zeta_p$, and choose
$$
     \chi_q(a)=\log_{\zeta_p}\big(a^{(q-1)/p}\bmod q\big)
                       \quad (a\in\mathbf F_q^\times).
$$
Inverting this entire convention has no effect on ranks. For $\ell\in S_p$, the restriction $\chi_q|_{G_{\mathbf Q_\ell}}$ is unramified and determined by the value on $\ell$, which is read from $g(\ell^{1/p})/\ell^{1/p}$ for the chosen $q$-Frobenius $g$. Include the fields of these roots and $\mu_p$ in the fixed base field. When $x(g)=0$ for all coordinates, the cochains $x$ have zero restriction at $q$. The Morgan–Smith cochain computation of #52 R36, §4, with global lift $x+0\epsilon$ and correction $-\chi_q\cup b_{ij}$, now reads
$$
             B_\chi(x_i,x_j)=c\,\log_{\zeta_p} b_{ij}(g)
                               +L_{ij}(\chi_q|_{S_p}).          \tag{2}
$$
The lift at $q$ is zero. Its local term is $\operatorname{inv}_q(\chi_q\cup b_{ij})$ with $b_{ij}$ unramified. The scalar $c=\pm 1/p$ in $(1/p)\mathbf Z/\mathbf Z$ is fixed: if $u$ represents this unramified Kummer class, $u^{(q-1)/p}\bmod q=b_{ij}(g)$, and local reciprocity evaluates the ramified character of the unit $u$ as $\pm\chi_q(u)$. Away from $S_p\cup\{q\}$ all terms are unramified and have zero invariant. At the finite set $S_p$ every local lift and its invariant depend only on the displayed local character and the globally fixed cochains, since the true local $W$-condition just established depends only on this local character. Thus the last term of (2) is constant for every fixed base Frobenius. The full matrix in (2) is symmetric, and the $b_{ij}(g)$ matrix is symmetric when $x(g)=0$ by R36. Consequently the translation is inside the space of symmetric matrices.

For finitely many study primes simultaneously, take the compositum $E$ of their residual division fields, the fields of the old Kummer roots just used, and the cyclotomic fields specifying the inert congruence and any desired exact depths. The joint surjectivity lemma of R4 gives the full product of all $x$-coordinates on $G_E$, including both distinct colors at every $p$. Take a common finite Galois quotient realizing these data and all cochains. Fix any base element $\sigma\in\operatorname{Gal}(E/\mathbf Q)$ in the desired congruence classes. Its actions on all $V_{d,p}$ have $\sigma-1$ invertible by $T^2+1$. On lifts of $\sigma$, conjugation by an element of $G_E$ with coordinate $w$ changes $x(g)$ by $(1-\sigma)w$. This is a bijection from each specified fiber of $x(g)$ to its zero fiber. The rank events are conjugacy-invariant: changing the prime above $q$ at most scales the chosen character, which gives the isomorphic $\pi^2$-sequence with its endpoint identifications rescaled. Equivalently the rank assertion below is detected by the rational original coefficient. Hence every fiber makes the same contribution as the zero fiber.

In that fiber R4's commutators in $G_E$ multiply the lifts by elements with zero $x$, acting on $b(g)$ by every translation of the product $\prod_{p,d}\operatorname{Sym}_{t_{d,p}}(\mathbf F_p)$. Multiplication is a bijection and fixes the entire base Frobenius. Thus (2) is uniformly distributed on this product, conditional on the fixed base and the zero $x$-fiber. The same rank probabilities therefore hold in the full fiber of $\sigma$. Summing over all the compatible base elements and applying Chebotarev gives the same probabilities on the entire claimed prime progression. No estimate uniform in the number of prescribed primes or the size of the governing fields is required.

## Read the event on the original cycle

Write $t=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q)$. The usual Kummer exact sequence, the rational rank two and absence of rational $p$-torsion give $t=2$ exactly when $\Sha(E_d/\mathbf Q)[p^\infty]=0$.

We prove a single equivalence on the entire progression: the original quadratic coefficient is a unit if and only if $t=2$ and the true obstruction matrix is nonsingular. We use the [R35 rational modular-symbol supplement](../../Astra-ShaPair-83a984dc-20261204/results/R35-supplement-rational-modular-symbols-and-finite-relative-sha.md), commit 3c8f64fd2e558af9306d6c8fb7275f43bb142fba. Its hypotheses are **any** sufficiently large study $p>5$ outside fixed exceptions, any good $q$ with $p\mid q-1$ and $p\nmid\#E_d(\mathbf F_q)$. Inert $q$ satisfy the latter since $\#E_d(\mathbf F_q)=q+1$. It imposes no old-place splitting restriction.

First suppose the original quadratic coefficient is a unit. The integral symmetric division of [R31](../../Astra-ShaPair-94578025-20261204/results/R31-the-original-cyclotomic-robert-projection-and-mazur-tate.md) makes its actual order-$p$ value nonzero with $(\zeta_p-1)$-valuation two. The cited R35 supplement gives rank zero for $B$, finiteness of its entire usual $\Sha$, and
$$
  \log_p|\Sha(B/\mathbf Q)[p^\infty]|=2,qquad
  \operatorname{Sel}_p(E_d/\mathbf Q)=\Sha(B/\mathbf Q)[\pi].
$$
Its proof checks the ordinary Néron differential lattice at $p$ using a normal integral basis in the **unramified** étale algebra; complete splitting is unnecessary. At the auxiliary prime above $q$, $\#E_d(\mathbf F_{q^2})=(q+1)^2\equiv4\pmod p$; its inertia and component calculation has no $p$-factor. At old bad primes the same finite inertia argument as above applies. Thus this is the original norm and the actual usual group for every auxiliary under consideration. The $\pi$-socle has dimension $t\ge2$, while its entire logarithmic order is two, so $t=2$ and the whole primary group is killed by $\pi$. Since the rank is zero and $B(\mathbf Q)[\pi]=0$, the image of $\operatorname{Sel}_{\pi^2}(B)$ in $\operatorname{Sel}_{\pi}(B)$ is zero. The kernel identity of Morgan–Smith makes the obstruction nonsingular. This also excludes every $t>2$ without invoking a more restricted Fitting comparison.

Conversely, suppose $t=2$ and the obstruction is nonsingular. Its left kernel is the image of $\operatorname{Sel}_{\pi^2}(B)$ in $\operatorname{Sel}_{\pi}(B)$, whose latter group is the original $\operatorname{Sel}_p(E_d)$ by the local proof. Since $B(\mathbf Q)[\pi]=0$, the module argument of [R36 §5](../../Astra-ShaPair-94578025-20261204/results/R36-prime-cyclic-auxiliary-and-the-actual-second-usual-selmer-layer.md) gives
$$\operatorname{Sel}_{\pi^\infty}(B)=\mathbf F_p^2.$$
The algebraic-to-analytic argument in [R36 supplement §§1–3](../../Astra-ShaPair-94578025-20261204/results/R36-supplement-central-nonvanishing-and-the-minimum-real-norm.md) applies to this actual trace kernel. Its inputs are precisely this finite usual group and the fixed CM type, both now supplied for the present $q$; no old-place splitting enters the argument. More explicitly, over $K=\mathbf Q(i)$ quadratic descent gives finite usual $p$-primary groups; the rational CM global complex is one-dimensional in degree one, and Burungale–Flach's two-variable determinant basis specializes nontrivially. Their reciprocity then gives the actual central value nonzero. The relevant original statements are [Burungale–Flach](https://arxiv.org/pdf/2206.09874), §2.1 after Lemma 2, Theorem 4.1, equation (39) and the following specialization identity, and Proposition 3.1, with the complete specialization proof in the registered supplement. Applying the general R35 relative norm identity now gives valuation two for the actual symmetrized order-$p$ value. R31's integral symmetric division therefore gives a unit original quadratic coefficient.


Finally a two-by-two symmetric $\mathbf F_p$-matrix $\left(\begin{smallmatrix}a&b\\ b&c\end{smallmatrix}\right)$ is singular for exactly $p^2$ of the $p^3$ triples: for $a\ne0$ there are $p(p-1)$ choices, and for $a=0$ one must take $b=0$ and may choose any $c$. Thus a color with $t=2$ has failure probability $1/p$; a color with $t>2$ always fails. Conditional independence of the two matrices and of the study primes proves (1).

## Registered inputs and scope

The original absolute class is [#52 R39](../../Astra-ShaPair-94578025-20261204/results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md), with the all-odd comparison in [#86 R1](../../Astra-ShaPair-c9c9d1e4-20261205/results/R1-all-odd-primes-and-full-progression-original-cycle.md). The joint residual-coordinate and commutator surjectivity used above is [this session's R4](R4-simultaneous-original-witnesses-at-different-study-primes.md), commit 45db0d31d1d0c434ef255811a766a9fd5b24d5fb. R4's lemma continues to apply to the compositum used here: adjoining all old $p^j$th roots gives a larger base on whose absolute Galois group the joint coordinates already surject, hence also surject on the smaller base needed for fixing only the old order-$p$ values. The cyclic fields controlling exact depths are retained. All thresholds and excluded period denominators form one fixed finite set; for a fixed finite set of study primes, the finitely many additional ramified auxiliary primes have no effect on density.

This result concerns original modular-symbol units, not only the Mordell–Weil tame heights of [#85 R4](../../Astra-ShaPair-053b0974-20261205/results/R4-real-simultaneous-tame-regulators.md). Its probabilities retain the actual unknown $k_p$. For $k_p=0$ the original unit event has density zero because it never occurs; for $k_p=1$ its density is $1-1/p$; for $k_p=2$ it is $1-1/p^2$. These formulas do not prove that $k_p>0$ for infinitely many study primes. They also do not measure the nonunit full-depth witnesses for a finite but nonzero original primary group, which are covered by R5.
