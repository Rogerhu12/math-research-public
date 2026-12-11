# R1865 — All squarefree products of inert logarithms and one common strict Selmer space

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-all-squarefree-products-of-inert-logarithms-and-one-common-strict-selmer-space.md)。以下保留全部证明正文。

# All squarefree products of inert logarithms and one common strict Selmer space

Use $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $N=24300$, and a sufficiently large prime $p\equiv2\bmod3$. Put
$$
 V=\operatorname{Sel}_p(E/\mathbf Q),\qquad d=\dim V,\qquad
 \lambda: V\longrightarrow E(\mathbf Q_p)/p
                  \xrightarrow{\ \log_E/p\ }\mathbf F_p.
$$
The second map is an isomorphism by good supersingular reduction. Take any finite set $S$ of distinct good primes $i\ne p$ inert in $K$ with $i\equiv-1\bmod p$. Write $f=\prod_{i\in S}i$. Let $\ell_i:V\to\mathbf F_p$ denote localization, using any basis of $E(\mathbf Q_i)/p$. This is a line since the Frobenius eigenvalues modulo $p$ are $1,-1$. Define
$$
                  U_S=\bigcap_{i\in S}\ker\ell_i .
$$
The space is defined over the rational field before introducing any Heegner data.

Take **any** imaginary quadratic $F$ split at $2,3,5$, inert at the primes of $S$, and inert or ramified at $p$. Use any of the Heegner markings and any old order of conductor $c$ prime to $Npf$. In the complete orbit at $cf$ use one relative logarithm at each prime of $S$, multiplied together, tracing over all old classes. We prove the following assertions for its descended Kummer class $k_{F,c,S}\in H^1(F,E[p])$.

1. At even $|S|$, if $U_S\ne0$ the class is zero.
2. At odd $|S|$, if $U_S\ne0$ the class belongs to
$$
             \bigcap_{0\ne u\in U_S}\mathbf F_p\,\operatorname{res}_F u.        \tag{1}
$$
In particular the class is zero for $\dim U_S\ge2$. In dimension one **the same rational line works for every field, marking and old order**.
3. At odd $|S|$ the actual normalized local logarithm at an inert $p$ is zero also if $0\ne U_S\subset\ker\lambda$. At ramified $p$ its odd part is zero whenever $U_S\ne0$.

In particular there is no bound on the number of auxiliary factors if their rational rows span a space of dimension $\le d-2$. There is no condition on the old class group, and $p^2\mid i+1$ is allowed for primes of $S$.

## 1. The intrinsic derivative

Denote the ring class field of conductor $m$ by $H_m$ and its group over $F$ by $G_m$. Use the point $Y[m]$ from the marked parametrization as in [the two inert logarithms](../notes/2026-12-11-two-inert-logarithms-and-one-linear-harmonic-polynomial-on-both-study-prime-lattices.md), ignoring prime-to-$p$ cusp torsion. The kernel of $G_{cf}\to G_c$ is the product of cyclic inertia groups $C_i$ of orders $i+1$, by the order class sequence and $O_F^\times=\{\pm1\}$. For a generator $\sigma_i$ put
$$
 D_i=\sum_{j=0}^{i}j\sigma_i^j,\qquad
 Z_{c,S}=\sum_{\gamma\in G_c}\widetilde\gamma\prod_{i\in S}D_i\,Y[cf] .
$$
All calculations on points use $p$-adic completion. Every full relative norm $N_i$ kills $Y[cf]$ since $a_i(E)=0$. Thus
$(\sigma_i-1)D_i=(i+1)-N_i$ proves both independence modulo $p$ of the lifts and invariance under the whole $G_{cf}$. Every change of origins in the logarithms drops out, even separately for each old class. Changing a generator multiplies the answer by a nonzero scalar modulo $p$.

The residual representation over $F$ is absolutely irreducible, by the Cartan squares and interchange argument in [the companion calculation](../notes/2026-12-11-the-companion-inert-lattice-and-the-integral-of-the-whole-weighted-theta-series.md). Thus $E(H_m)[p]=0$ for every $m$ by abelianity. Inflation-restriction descends the Kummer image uniquely to $k_{F,c,S}$. Complex conjugation on the marked orbit is the negative of an Artin translate followed by inversion of the indices, by the Fricke sign as in [the cubic test](../notes/2026-12-10-a-wild-degree-p-trace-at-moving-discriminant-minus-p-and-the-cubic-local-test-for-the-entire-usual-primary.md). Thus the sign is $(-1)^{1+|S|}$.

We can reduce the local-condition proof to $c=1$. Choose lifts in $G_{cf}$ by first fixing lifts from $G_1$ and then using the full kernel of $G_{cf}\to G_f$. The latter maps isomorphically onto the kernel of $G_c\to G_1$, by the same class sequence at coprime factors. Hence we first take the full trace from $cf$ to $f$. Successive ordinary Hecke distribution relations express this trace as an integral group ring combination of $Y[f]$. Indeed at a new prime one subtracts the horizontal Artin terms, and at a repeated prime one subtracts the old upward term, which after the remaining traces is an integer multiple of the corresponding lower trace. All translations descend on taking traces. The derivative and the outer sum over $G_1$ make each translation of $Y[f]$ give the same class modulo $p$. Consequently $k_{F,c,S}$ is a scalar multiple of $k_{F,1,S}$. This argument uses no splitting of a $p$-extension of class groups.

## 2. Testing a class against each strict vector

Write $k_S=k_{F,1,S}$. These classes satisfy the usual finite local conditions outside $S$. At $p$ the extension $H_f/F$ is unramified with local degree at most two, since the prime over $p$ has square principal with rational generator in the ramified case and is principal in the inert case. Restriction of the singular quotient is injective by corestriction. Elsewhere use the unramified condition at primes of good reduction outside $S$, and local vanishing at the split bad primes for all large $p$.

For a fresh prime $v$ inert in $F,K$ with $p\parallel v+1$, the finite-to-singular comparison
$$
        \operatorname{loc}_v k_S\ne0
                 \ \Longrightarrow\
        \partial_v k_{S\cup\{v\}}\ne0                              \tag{2}
$$
is the one in [the two-moment calculation](../notes/2026-12-11-two-vanishing-moments-for-every-ring-class-character-of-order-p-without-tame-acyclicity.md). To check its application to arbitrary products, lift all old factors and representatives to $H_{fv}$ before applying $D_v$. The old field splits at $v$. Before $D_v$ the norm at $v$ is zero and reduction is Frobenius of $Z_{1,S}$ at the chosen prime. These identities hold termwise. In the descent cocycle, evaluating on the inertia generator gives up to sign $(v+1)/p$ times this reduction, since $(\sigma_v-1)D_v=(v+1)-N_v$ and the inertia difference of a $p$-division point reduces to zero. The group $E(\mathbf F_{v^2})$ is $E[v+1]$ because Frobenius squared acts as $-v$. Thus this map detects precisely the nonzero finite values. In particular a change of representatives at the old primes cannot change (2).

Suppose $0\ne u\in U_S$. For $|S|$ even a nonzero $k_S$ is negative. Use a fresh $v$ detecting both $k_S$ and $\operatorname{res}_F u$ by the simultaneous Frobenius argument of the cubic test. By (2) the new positive class has nonzero singular value at $v$. Its Tate pairing there with the positive finite value of $u$ is nonzero, as these are dual one-dimensional lines. All old support terms vanish by the choice of $u$, and elsewhere both localizations are finite. This contradicts global reciprocity.

For $|S|$ odd suppose $k_S$ is independent of $\operatorname{res}_F u$. One can choose a fresh $v$ detecting $k_S$ and **killing** $u$ at once. Here both classes are positive. For detail, on $F(E[p],\mu_{p^2})$ the translations from the two independent classes fill $E[p]^2$. Restriction is injective by the central scalar argument on the prime-to-$p$ residual image and the absence of maps from the further trivial cyclotomic kernel to $E[p]$. The image of the translations is stable under the matrix algebra generated by the residual action. A proper submodule would therefore give a scalar dependence. Take a lift of complex conjugation on $F(E[p])$ with cyclotomic value $-1+p$ modulo $p^2$, possible because the residual field has degree prime to $p$. Varying the lift by the two translations changes its square evaluations by $1+$ complex conjugation independently on both copies. Each evaluation lies in the positive line since the classes are positive and the square commutes with the lift. Thus zero and a nonzero value can be prescribed simultaneously. Chebotarev realizes the choice. Now $u\in U_{S\cup\{v\}}$ and the even case forces $k_{S\cup\{v\}}=0$, contradicting (2). This proves (1).

Finally for odd support the restriction of any such $u$ at $p$ is represented by a rational local point. The Kummer identity of Section 1 gives the claimed normalized logarithm on restriction to $H_{cf}$ when $p$ is inert. In the ramified case the odd part is read modulo $p$ after division by a uniformizer as in the two-logarithm calculation, and rational points have zero odd part. The relevant logarithm carries $p$ times the local point group into $p$ times the maximal ideal, by supersingularity and the ramification bound two. This proves all three assertions.

## 3. A projective plane for the complete triple sums

Declare a triple of distinct primes active if **some** allowed field, order and marking give nonzero $\log_E/p$ at an inert $p$ on the actual three-logarithm sum. This includes any triple witnessed by a nonzero complete weight-three coefficient using (5) of [the fixed-level calculation](../notes/2026-12-11-a-weight-three-test-on-one-fixed-level-with-all-moving-primes-removed.md) with three factors, provided $d\ge4$. Indeed the same termwise orbit reading works with three factors. The ramified reading vanishes by the preceding result, and at $p^2\mid B$ the polynomial is already zero. This implication requires no modularity assertion for the triple.

Suppose the entire usual $p$-primary is infinite. Then $d\ge4$ by the rank two and the $p$-parity theorem over $\mathbf Q$ (the root number is $+1$). A single active triple forces $d=4$, $\lambda\ne0$. Moreover for **every** active triple $\{i,j,k\}$ one has
$$
                 \lambda\wedge\ell_i\wedge\ell_j\wedge\ell_k\ne0.     \tag{3}
$$
Indeed a three-row kernel has dimension at least $d-3$, it must have dimension one, and $\lambda$ is nonzero on it. Thus one projective plane $\mathbf P((\ker\lambda)^*)$ contains the restrictions of all participating rows, and each active triple is noncollinear. The fields witnessing the different triples may be completely unrelated.

Here are three sufficient tests for finiteness of the original usual group.

* Fix any vertex $i$. Join $j,k$ if the triple with $i$ is active. A chromatic number greater than $p+1$ suffices, since projection from the point of $i$ gives a proper coloring of the nonisolated vertices by the pencil through it.
* It suffices to have $p+2$ primes all of whose triples are active. Otherwise they would give $p+2$ points with no three collinear. Each line through any of these points would have to contain a second one. From a point outside the set the lines would partition it into pairs, impossible for odd $p$.
* Among triples in a fixed reduced progression of auxiliary primes modulo a multiple of $3p$, an upper limiting proportion greater than
$$
                  (1-p^{-3})(1-p^{-2})(1-p^{-1})                    \tag{4}
$$
suffices. Count distinct ordered triples of primes up to $X$ and take the limit superior as $X$ grows.

For the last assertion assume there is an active triple. In the contrary infinite-primary case take a basis of the three-dimensional $\ker\lambda$. Over the residual field the three cocycles give the full translation group $E[p]^3$ by the same matrix argument as before. Adjoining the cyclotomic field of the progression preserves this group. Indeed any common quotient of translations would be trivial under conjugation from the residual image by abelianity, whereas the scalar $-1$ acts as minus one. For each allowed residual Frobenius the variation is therefore uniform on the three independent coinvariant lines. Chebotarev gives uniform row vectors up to common scalar, in the sense of counting all scalar-stable sets with their vector-space proportions, **including zero**. Taking triples gives limiting proportion (4) for linear independence, proving the bound from (3). Similarly with two fixed vertices lying in an active triple the upper limiting proportion of active completions in any such progression is at most $1-1/p$.

These tests concern complete orbit sums and allow the witnesses to vary with each triple. Their realization for infinitely many study primes remains to be proved.
