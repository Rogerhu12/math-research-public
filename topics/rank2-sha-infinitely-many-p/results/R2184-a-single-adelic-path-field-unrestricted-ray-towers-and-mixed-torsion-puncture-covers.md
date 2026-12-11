# R2184 — A single adelic path field, unrestricted ray towers and mixed torsion-puncture covers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-single-adelic-path-field-unrestricted-ray-towers-and-mixed-torsion-puncture-covers.md)。以下保留全部证明正文。

# A single adelic path field, unrestricted ray towers and mixed torsion-puncture covers

Use $E=E_{225}$ over $B=K=\mathbf Q(\sqrt{-3})$, or $E=E_{65}$ over $B=K(\sqrt5)$ in the fixed pair of [R2151](../notes/2026-12-11-two-rank-two-quadratic-twists-and-a-rational-norm-obstruction-independent-of-the-full-cyclotomic-pro-p-tower.md). Fix the set $D\subset E(\mathbf Q)$ of [R2178](../notes/2026-12-11-one-profinitely-dense-set-of-rational-marked-points-and-its-unramified-pro-p-path-information-at-every-large-ordinary-prime.md), dense in the full profinite Mordell–Weil completion. For every rational prime $\ell$ let $\mathcal P_\ell(D)$ be the field over $B$ of the pro-$\ell$ geometric path groupoid on $D$ and the fixed tangent at the origin of $E$. All fields below lie in one algebraic closure. A compositum written as an infinite product means the union of its finite subcomposita.

**Theorem.** There is a single $\mathbf Q$-Galois field $\mathcal A$, independent of the study prime, containing $B^{\rm ab}$, **all** the fields $\mathcal P_\ell(D)$, and the maximal pro-$\ell$ extensions of $BK(\ell)$ for all sufficiently large ordinary $\ell$, with no restriction on their ramification. It also contains, for every $\ell$, the outer actions on the pro-$\ell$ geometric fundamental groups of the actual mixed covers
$$
       E\setminus E[N]\ \xrightarrow{[N]}\ E\setminus\{O\}
$$
for every $N$ prime to at least one of $2,5$ in the single-curve case or at least one of $2,13$ in the pair case, including the finitely many small $\ell$ by the definition below. There is no bound on $N$, and $\ell$ may divide $N$. In particular the degree-nine cover deleting the full three-torsion is included.

Outside a relative-density-zero set of ordinary $p$, a positive usual rational primary corank of $E_{225}$ gives the rational central norm quotient of [R2165](../notes/2026-12-11-rational-norm-obstructions-beyond-an-arbitrarily-prescribed-derived-length-over-the-full-division-field.md) with
$$
               L^*\cap L\mathcal A=L,\qquad
       \dim_{\mathbf F_p}\operatorname{Gal}(L^*/L)
                         \ge(1-o(1))\,2^{p}/(p-1).
$$
The bottom group over $F=B(E[p])$ has exponent $p$ and nilpotence class at most $p-2$. For the pair, if both usual coranks are positive the bound becomes $(1-o(1))\lambda^{p-1}/(2(p-1))$ with $\lambda=(7+\sqrt{17})/2$. If at least one is positive, the strict construction can instead give any prescribed rank after fixing this $p$, without the class bound. In every case the central layer is a quotient of the ordinary rational Hasse norm knot from the pure $p$-power degree field $L^\Gamma$. A fixed one of the eligible primes admits uniformity in every compatible Frobenius condition from any finite Galois subfield of the *same* $\mathcal A$.

## The auxiliary field and its prime-specific comparison

We give a larger explicit choice of $\mathcal A$. For each sufficiently large ordinary $\ell$, put $F_{\ell,i}=B(E[\pi_{\ell,i}])$ for its two opposite single division fields. Let $\mathcal W_\ell$ consist of all finite abelian $W/B$ of degree prime to $\ell$ such that neither $F_{\ell,i}$ is contained in $W$. Let $\mathcal R_\ell$ be the compositum of the maximal Galois pro-$\ell$ extensions of all these $W$, with arbitrary ramification. For the finitely many other small primes and the inert primes, one may take the same definition without any residual exclusions. Set
$$
           \mathcal A=B^{\rm ab}\ \prod_{\ell}
                              \left(\mathcal R_\ell\,\mathcal P_\ell(D)\right).
$$
The families in this definition are stable under rational Galois conjugation, including the interchange of the two ordinary lines. Choose the tangent over $\mathbf Q$ as well. This gives the asserted rational Galois field. The ray field $BK(\ell)$ is individually allowed at large ordinary $\ell$: the diagonal CM units modulo $\ell$ fix that field and project nontrivially to each of the two ordinary characters. This also allows all the individual proper residual fields in the definition in the very same compositum.

Fix an eligible study prime $p$ with the stated bad corank hypothesis. The groups from R2165 and R2178 have
$$
 H=\operatorname{Gal}(L^*/F)=A_1A_2,\qquad [A_1,A_2]=1
$$
where the $A_i$ come from actual separate ordinary division towers. The character of their Frattini modules is the first character $\psi_i$ on the corresponding cyclic factor of $\Delta=\operatorname{Gal}(F/B)$. This remains true after taking the central anti-diagonal quotient. In particular every character in $H/\Phi(H)$ is one of the two first characters. We need the full upper field $L^*$ here.

First,
$$
                         L^*\cap B^{\rm ab}\mathcal R_p=F.             \tag{1}
$$
Here are details also covering the possibility that the compositum of several admissible residual fields contains $F$. Work with finitely many finite Galois layers above their respective $W_j$, and enlarge the finite abelian prime-to-$p$ base $R$ to contain $F$, all the $W_j$, and the prime-to-$p$ part of the required finite abelian extension of $B$. Its abelian $p$-part is itself an allowed pro-$p$ layer over $W=B$. The enlarged compositum has group $Q\rtimes C$ over $B$, with $C=\operatorname{Gal}(R/B)$ of order prime to $p$. Its normal $p$-group $Q$ embeds as a subdirect product of the groups $Q_j$ of the individual towers over $R$. For each $j$ the kernel of $C\to\operatorname{Gal}(W_j/B)$ acts trivially on $Q_j$. Indeed its lift in the chosen complement has prime-to-$p$ order but acts on that tower over $W_j$ through a $p$-group. All the simple constituents in an equivariant elementary abelian series of $Q_j$ therefore factor through $\operatorname{Gal}(W_j/B)$. Restrict a product of such series to $Q$ and then to any invariant elementary section. The same assertion holds constituent by constituent there, with some $j$ for each constituent.

The group of a common field over $F$ is a $p$-quotient of $H$, whose Frattini module, if nonzero, has a first character $\psi_i$. Since $R/B$ has degree prime to $p$, the same module is an elementary section on the other side, on which the complement character is inflated from $F/B$. But factoring $\psi_i$ through any $W_j$ would imply $F_{p,i}\subset W_j$, contrary to its individual exclusion. Thus this common group is trivial. Passing to finite subfields gives (1). This is the constituent argument of the last section of [R2156](../notes/2026-12-11-pruning-single-division-characters-and-disjointness-at-every-proper-residual-index.md) in the pure case.

For every $\ell$, both $\mathcal R_\ell$ and $\mathcal P_\ell(D)$ are pro-$\ell$ after adjoining $B^{\rm ab}$. For the first this is immediate from its definition. For the second, the residual Tate action of the CM curve is abelian over $B$. The kernel of the automorphism action on the Frattini quotient of a finitely generated free pro-$\ell$ group is pro-$\ell$, as follows by the successive characteristic exponent-$\ell$ central quotients. The same holds after passing to outer automorphisms. The tangent lift and the actions on paths add only subgroups of products of the geometric pro-$\ell$ group once the tangent action is fixed. Finite lists and then their compositum give the assertion for $D$. In particular
$$
 V=B^{\rm ab}\mathcal R_p
                 \prod_{\ell\ne p}\left(\mathcal R_\ell\mathcal P_\ell(D)\right)
$$
is pro-prime-to-$p$ over $B^{\rm ab}\mathcal R_p$. Its group over the latter is a closed subdirect product of pro-$\ell$ groups with $\ell\ne p$. By (1), $L^*\cap V=F$.

Let $f:G_F\to H$ be restriction. With kernels taken in $G_F$ we consequently have $f(G_V)=H$. By R2178 and the disjointness of the full tangent field in R2174 we have $f(G_{F\mathcal P_p(D)})\supset H'$. For clarity, over $U_{b,p}$ the intersection is abelian and $f(G_{U_{b,p}})=H$, which gives exactly this inclusion. Since both kernels are normal in $G_F$, their intersection contains their closed commutator. Hence
$$
               f(G_{\mathcal A})\supseteq [H,H']=\gamma_3(H).         \tag{2}
$$
This argument avoids base-changing the witnesses of R2178 to an abelian field ramified at those witnesses. In the bounded construction $W=\operatorname{Gal}(L^*/L)\subset\gamma_{p-1}(H)$, and in the arbitrary-rank strict construction we prescribe at least the second derived subgroup, also contained in $\gamma_3(H)$. Thus $f(G_{\mathcal A})\supset W$. Intersecting the kernel with the subgroup fixing $L$ still maps onto $W$, proving the claimed disjointness. The central norm and Frobenius statements now follow from R2165 exactly as there. One may also add an arbitrary tower of derived length $s$ over $F$ in the unbounded strict case by taking a sufficiently deep prescribed derived layer.

## Mixed covers from a fixed Fermat cubic

Write
$$
        E_0:y^2=x^3-432,\qquad
                  y=8u+4,\quad x=4v,\quad u^2+u=v^3-7 .
$$
The last integral equation has discriminant $-3^9$, so $E_0$ has good reduction away from three. It is the Jacobian model of the Fermat cubic $X^3+Y^3=Z^3$ with its rational origin. The curves $E$ and $E_0$ are isomorphic over $B^{\rm ab}$, since a sixth root of their coefficient ratio gives the twisting field and $\mu_6\subset B$. Their multiplication coverings and their sets of $N$-torsion punctures are identified by this isomorphism. In particular it is enough to capture the outer field of $E_0\setminus E_0[N]$ after adjoining $B^{\rm ab}$.

Fix $q_0=2$ or $5$ for $E_{225}$, and $q_0=2$ or $13$ for $E_{65}$. The base $B$ is unramified over $\mathbf Q$ at each indicated $q_0$. The original $E$ has additive, potentially good reduction there. In fact the short integral equation has discriminant valuation $4$ at $2$ and at $5$ for $E_{225}$, and valuation $4$ at $2$ and $2$ at $13$ for $E_{65}$. These positive valuations below $12$ remain minimal after unramified extension. The $j$-invariant is integral. Nontrivial potential-good inertia in the CM representation has finite image in the CM units and acts nontrivially on both ordinary lines modulo every sufficiently large $\ell\ne q_0$. This also follows from the algebraic Hecke character and Néron–Ogg–Shafarevich applied at $q_0$. Thus both $F_{\ell,i}/B$ ramify at $q_0$ for all large ordinary $\ell$.

Take any $N$ prime to $q_0$ and $\ell\ne q_0$. The finite abelian field
$$
                           J=B(E_0[N],E_0[\ell])
$$
is unramified at $q_0$, by good reduction and the two prime-to-$q_0$ torsion levels. The Frattini module of the geometric pro-$\ell$ group of $E_0\setminus E_0[N]$ has a quotient $E_0[\ell]$ by filling the punctures. Its kernel is the peripheral module, generated by the labels in $E_0[N]$ with one sum relation and with the cyclotomic inertia orientation. The cyclotomic character mod $\ell$ is already in $J$ by Weil pairing. Consequently the residual action over $J$ is upper block unipotent, hence an $\ell$-group, whether or not the generalized Jacobian splits integrally. The action on the full pro-$\ell$ group above that residual kernel is again pro-$\ell$ by the Frattini criterion for automorphisms. The finite abelian group of $J/B$ is the product of its $\ell'$ and $\ell$ parts. If $J_0/B$ is its maximal prime-to-$\ell$ subfield, the complete outer field, after composing with $J$, is therefore pro-$\ell$ over $J_0$. This $J_0$ is unramified at $q_0$ and cannot contain either original single division field. It is an allowed $W$ in $\mathcal R_\ell$. This proves the inclusion simultaneously for all the indicated $N$ by the definition of $\mathcal A$. For $\ell=q_0$ use the other old prime when available; at these finitely many small $\ell$ the definition of $\mathcal R_\ell$ in fact has no residual exclusions, so the same residual-block argument over $J$ already gives inclusion for every $N$ without the good-reduction test.

The same proof includes full groupoid actions on the standard $E_0\setminus E_0[N]$ with any finite collection of marked points and integral tangents defined over finite abelian extensions of $B$ unramified at $q_0$, and their infinite composita. Add the field of definition to $J$ and then note that based or relative path actions over the outer and tangent actions add only pro-$\ell$ kernels. This gives, in particular, marked torsion of all orders prime to $q_0$ away from the deleted set. When transporting such marks back through the sextic twist, one includes their conjugates in the field after adjoining $B^{\rm ab}$. It is the transported systems to which this assertion applies.

There is a precise residual test at a fixed $N$ and all sufficiently large ordinary $p\nmid N$. Let $D_{\rm tw}/B$ be the field cut out by the actual twisting character from $E_0$ to $E$. Then
$$
 F_{p,i}\subset B(E_0[N],E_0[p])\quad\Longleftrightarrow\quad
                                  D_{\rm tw}\subset B(E_0[N]) .
$$
Indeed on the $i$th ordinary line the two residual characters have quotient the twisting character under a faithful reduction of $\mu_6$. The right side implies the left. Conversely containment of the original line implies containment of the twisting field in $B(E_0[N],E_0[p])$. The fields $D_{\rm tw}$ and $B(E_0[N])$ are unramified at $p$ for these large $p$, whereas the inertias at the two $p$-adic places generate $\operatorname{Gal}(B(E_0[p])/B)$, one full factor at each place. Their images over $B(E_0[N])$ still do so, by unramified base change. Hence an extension inside this compositum which is unramified at $p$ is contained in $B(E_0[N])$. For fixed $N$ and such $p$ the residual field itself has prime-to-$p$ degree after omitting any further finite exceptions. This identifies exactly when the residual-index argument can certify inclusion of the full pro-$p$ tower above this $J$. It makes no surjectivity assertion about the actual geometric outer representation when the twisting field is present.

## The full profinite action

The adelic groupoid above uses the individual geometric pro-$\ell$ quotients for every $\ell$; in addition it admits the explicit mixed levels just proved. In contrast, the *full geometric profinite* outer action on $E\setminus\{O\}$ already has trivial kernel. Here is a proof in this setting. Over a finite extension the quotient by the six geometric units identifies this punctured curve as a finite étale cover of the hyperbolic orbifold of signature $(2,3,\infty)$. The degree-six level-two modular cover of the same orbifold is the thrice-punctured projective line. Their open geometric groups have a common finite-index normal subgroup in the orbifold group; after a finite field extension we may use its connected cover and both maps arithmetically.

Suppose a Galois element acts by an inner automorphism on the geometric group of the original curve. Taking a fixed finite power first, it fixes the finite base extensions just used. Its action on the common open normal geometric subgroup is inner up to conjugation by an element in the larger original geometric group. Another finite power makes this conjugating element belong to the common subgroup. The induced outer action on the thrice-punctured line is then also trivial. Indeed an automorphism of its free profinite group acting identically on an open normal subgroup is the identity: the centralizer of that subgroup is trivial, since a power of a centralizing element is in the center of the open subgroup, and free profinite groups of rank at least two have trivial center and are torsion-free. By Belyi's faithful Galois action on dessins, the chosen power of the Galois element is one. The absolute Galois group of a totally imaginary number field is torsion-free by Artin–Schreier, giving the assertion for the original element. [Belyi, *On Galois extensions of a maximal cyclotomic field* (1979)](https://www.mathnet.ru/eng/im1682)

Thus unrestricted mixed covers do have enough Galois information to see every finite norm test. To use this for an actual upper bound requires identifying which mixed covers supply the missing central parameters and a quantitative arithmetic restriction on their values. Faithfulness alone gives existence of detectors and does not constrain those values.
