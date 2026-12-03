# R12 supplement — The actual paths are supported at p, and the two-step quotient lifts the full usual abelian Selmer group

This supplements [R12](R12-actual-two-step-paths-and-the-original-strict-compact-row.md). All Selmer conditions below are the usual rational Bloch–Kato conditions on the indicated representations. The result does not prove the requested infinitude or an upper bound on either original elliptic Selmer group.

## 1. The R12 path comparison is supported only at the study prime

Let $W=(V_{137}\otimes V_{219})_{\rm ang}$ and use the four marked genus-three curves, the strict row, and the finite global comparison of R12. For every sufficiently large common good study prime $p$, the classes $t_v$ in R12 (3) vanish for every $v\ne p$. All the computations here concern the places of reduction of the fixed paths. In particular the scalar on the usual strict row is the difference at $p$ between the actual path term and the global finite comparison. No evaluation of the latter follows from this support calculation.

At a finite $v\ne p$, the rational elliptic point Kummer groups vanish. In fact $H^0$ and $H^1$ of each elliptic $V_pE$, including any $V_C$, are zero locally by finite local torsion, self-duality and Euler characteristic. The exact sequence of pointed cohomology sets thus identifies the localized class of the path in the R12 quotient $U$ uniquely with a central class in $H^1(\mathbf Q_v,W)$. This identification is natural for based automorphisms. The unique global finite lift in R12 has zero localization at $v$, and after taking zero representatives for all the local abelian Kummers the class in R12 (3) is the linear combination of these central path classes. It is enough to kill the latter for each individual $H$.

At $v=3,73,137$ the angular Hom $B=W^*(1)$ has no inertia invariants: both CM curves are quadratic twists of the same elliptic curve of good reduction, and exactly one of the twisting characters ramifies. At $2$, pass to $I_2=\mathbf Q_2(i)$. The product twist has squareclass $D=30003\equiv3\pmod8$. Its restriction to $I_2$ is unramified since $-D\equiv5\pmod8$ and $-1$ is a square in $I_2$. For the original CM curve $y^2=x^3-x$, the two characters of $G_{I_2}$ are the local components of $\psi,\bar\psi$ (with coefficients extended if necessary). Its Gaussian Hecke character is the primary-generator character of conductor $(2+2i)$, so the local unit $i$ under reciprocity acts by $i$ or its inverse. The quotient $\psi/\bar\psi$ and its inverse therefore take value $-1$ on this inertia element. These are the two angular characters up to the unramified product twist. Thus $H^0(\mathbf Q_v,B)=0$ also at $2$. Since $H^0(\mathbf Q_v,W)=0$ by potentially good purity, rational local duality and Euler characteristic give $H^1(\mathbf Q_v,W)=0$ at these four places. For the local-unit assertion, the finite character at the only ramified Gaussian place must cancel the infinity character on the global unit $i$; its conjugate has the inverse value, so their quotient is $-1$ independently of reciprocity convention. The primary-generator normalization is [Weston, *Power residues of Fourier coefficients of modular forms*, Lemma 2.2](https://arxiv.org/pdf/math/0309475#page=6), published DOI [10.4153/CJM-2005-042-5](https://doi.org/10.4153/CJM-2005-042-5).

Now let $q\ne 2,3,73,137,p$. Write $r,s$ for the two parameters in one of the four models. In each of the four pairs, writing $n_r,d_r,n_s,d_s$ for signed numerators and positive denominators in lowest terms, the coprimalities are
\[
 \gcd(n_r,n_s)=\gcd(n_r,d_s)=\gcd(d_r,n_s)=1,\qquad
 \gcd(d_r,d_s)\in\{3,16\}.
\]
Moreover the numerators of $r^2-1$ and $s^2-1$ in lowest terms are coprime in each pair. Here the exact fractions are
$$
 r_1=-3425/3136,\quad r_2=-39593/38025,\qquad
 s_1=-73/48,\quad s_2=-1288333273/301682352.
$$
Substitution gives the following integer gcds; the last column uses the reduced numerators of the indicated squares minus one.

| $(i,j)$ | $\gcd(n_{r_i},n_{s_j})$ | $\gcd(n_{r_i},d_{s_j})$ | $\gcd(d_{r_i},n_{s_j})$ | $\gcd(d_{r_i},d_{s_j})$ | square-minus-one gcd |
|---|---:|---:|---:|---:|---:|
| $(1,1)$ | 1 | 1 | 1 | 16 | 1 |
| $(1,2)$ | 1 | 1 | 1 | 16 | 1 |
| $(2,1)$ | 1 | 1 | 1 | 3 | 1 |
| $(2,2)$ | 1 | 1 | 1 | 3 | 1 |

 Hence either both parameters are units, or exactly one is a unit. Also, at a prime where both are units and $r^2=s^2\pmod q$, their common square differs from 1.

Pass to a finite extension of $\mathbf Q_q$ containing $i$, square roots of the constant scales used in the two covers, and a semistable reduction field. The automorphism $\theta:(t,u,v)\mapsto(-t,iu,iv)$ fixes the chosen basepoint above infinity: both its label $v/u$ and $w/t^2$ are fixed there. It acts by $-1$ on the angular center $W$. We verify that $h$ and $\theta h$ reduce to smooth points on the same positive-genus component in a regular semistable model.

* If both parameters are units and $r^2\not\equiv s^2$, the six tame branch sections stay disjoint. The normalized cover has good reduction after absorbing the constants, by the tame local charts at the simple branch points (including the common branch at zero and infinity).
* Suppose both are units and $r^2\equiv s^2$. At the component of the $t$-line with coordinate $t$ the normalized cover has two components, each given over the residue algebraic closure by $Y^2=t(t^2-\bar r^2)$. Away from the collisions their labels are the two constant ratios of the rescaled $v/u$. The marks have $t=1,-1$, away from all the branch collisions by the preceding coprimality. They lie on the same labeled component because $v/u$ is unchanged by $\theta$.
* Suppose exactly one parameter has valuation zero, and call its residue $c$. After rescaling constants over the extension, the other cover has squareclass $t$ on the component with coordinate $t$. If its parameter has positive valuation the residue polynomial is $t^3$; if its parameter has negative valuation, divide by minus its square to obtain residue $t$. The unit-parameter cover has squareclass $t(t^2-c^2)$. Thus over this base component the normalization has the single geometrically irreducible component with field $\bar k(t)(\sqrt{t},\sqrt{t^2-c^2})$. The two quadratic extensions have disjoint two-element branch sets, so this component has genus one. The marks at $t=\pm1$ avoid zero and infinity. A possible simple branch $\pm c$ from the unit cover is smooth, as $q$ is odd and the other cover is étale there.

For precision about the models, one may first separate all intersecting branch sections by blowups of the base line at their collision points. The local charts just described are unchanged at the marks. After tame base change making edge thicknesses divisible by two the normalization of this marked model in the biquadratic cover is semistable. At a smooth branch the normalized local parameter is a square root of the base parameter; where the same two branch generators ramify their quotient is étale. At a node the tame cyclic inertia has order at most two, and the normalization after base change has ordinary node charts (the thickness is divided by that order). Resolving these nodes affects no smooth point on the indicated component. Equivalently one may use semistable modification only outside a smooth neighborhood of the two marks after passing to the semistable reduction field. The identified genus-one components survive stabilization, and both smooth marked sections still lie on the same one.

Betts–Dogra Theorem 1.3.1 therefore gives a Galois-invariant unipotent path between $h$ and $\theta h$ over that finite extension. Hence their based local Kummer classes agree. On the central $H^1(W)$ description, functoriality of the based automorphism sends the first class to its negative. The common class is zero with rational coefficients. Restriction on the original $H^1(\mathbf Q_q,W)$ is injective by restriction–corestriction; this descends the vanishing. Modified real cohomology contributes zero. [Betts–Dogra, Theorem 1.3.1](https://arxiv.org/pdf/1909.05734#page=7).

## 2. The actual two-step angular quotient lifts every usually conditioned abelian triple

Use any one of the four pointed curves $H,b$ of R12 and its geometric Galois group quotient
\[
 1\longrightarrow W\longrightarrow U\longrightarrow V\longrightarrow1,
 \qquad V=V_pE_{137}\oplus V_pE_{219}\oplus V_pC,
 \qquad W=(V_pE_{137}\otimes V_pE_{219})_{\rm ang}.
\]
Work with rational $p$-adic coefficients. Take $p$ outside the finite exceptional set of #55 R8 and away from the bad reduction of the fixed pointed models. Let $S$ contain all ramification and the archimedean place. Define $\mathcal S_0(U)$ to be the subset of $H^1(G_{\mathbf Q,S},U)$ with trivial localization at finite $v\in S$, $v\ne p$, and crystalline localization at $p$. This definition does not impose the global Mordell–Weil condition in the definition of some Chabauty–Kim Selmer varieties. On elliptic abelian coefficients the first two local requirements are exactly the usual rational Selmer conditions. Then projection gives a bijection of sets
\[
 \mathcal S_0(U)\ \xrightarrow{\ \sim\ }\
 H_f^1(\mathbf Q,V_pE_{137})\times H_f^1(\mathbf Q,V_pE_{219})\times H_f^1(\mathbf Q,V_pC).\tag{1}
\]
The path from $b$ to the marked $h$ belongs to this particular set by good reduction at $p$ and the proved away-from-$p$ vanishing. Thus (1) applies to the group actually producing the compact formula as well as to usually conditioned abelian classes outside the Mordell–Weil subspaces.

**Local fibers.** At each $v\ne p$, $H^1(\mathbf Q_v,V)=H^0(\mathbf Q_v,V)=0$, by local elliptic torsion, self-duality and Euler characteristic. Thus the required lift locally exists. Globally and at $p$ there are also no degree-zero invariants of $V$; over $\mathbf Q_p$ this follows from finite local elliptic torsion.

At $p$ the geometric quotient $U$ is crystalline. For the local crystalline torsors one has the functorial period description $H_f^1(\mathbf Q_p,U)=D_{\mathrm dR}(U)/F^0$ (up to using left cosets throughout). In this case the strict negative weights on $V,W$ leave no Frobenius-fixed vectors on the graded Lie algebra. Hence the Frobenius-fixed point of an admissible filtered Frobenius torsor is unique. The displayed description can also be obtained directly from Balakrishnan–Dogra, Lemma 3.7, for a Galois-stable central quotient of the two-step group of a smooth proper curve, with $W$ the indicated quotient of its commutator. With a Hodge splitting their map is an isomorphism onto $H_f^1(\mathbf Q_p,V)\times H_f^1(\mathbf Q_p,W)$ whose first component is projection. Equivalently the strictly filtered surjection of de Rham Lie algebras gives a surjection on cosets (use exponential in characteristic zero); the crystalline fiber over a fixed abelian class is a torsor under $H_f^1(\mathbf Q_p,W)$. Choosing a splitting for this verification does not introduce any global splitting. [Balakrishnan–Dogra, §§2,3.1–3.3, particularly Lemmas 3.5, 3.7](https://arxiv.org/pdf/1705.00401).

**Global fiber.** Let $c$ be any triple on the right of (1), regarded as an abelian class. The obstruction of the central extension for lifting $c$ lies in $H^2(G_{\mathbf Q,S},W)$: for example choose a continuous section in two-step coordinates, lift a cocycle and take its central multiplication defect. The preceding local lifts show that this obstruction vanishes at every place of $S$. By restricted Poitou–Tate the kernel of localization is dual to the strict $H^1(G_{\mathbf Q,S},W^*(1))$, contained in the zero finite Selmer group of [#55 R8](../../Astra-ShaPair-83a984dc-20261204/results/R8-integral-angular-kato-detector-and-original-compact-cups.md). Thus an unrestricted global lift exists. Central twisting acts transitively on the lifts of a fixed abelian class. Its stabilizer comes from the degree-zero invariants of the abelian band twisted by $c$; that action is the original one because $V$ is abelian. Consequently $H^0(G_{\mathbf Q,S},V)=0$ makes the action of $H^1(G_{\mathbf Q,S},W)$ free as well. The same holds locally at each finite place.

Compare an arbitrary global lift with any allowed local one. The differences at the places of $S$ are well-defined modulo $H_f^1(\mathbf Q_v,W)$. At $v\ne p$ this finite group is zero by potentially good weight $-2$, since the rational unramified finite group has dimension $\dim H^0(\mathbf Q_v,W)$. At $p$ this is the local fiber just computed. The map from $H^1(G_{\mathbf Q,S},W)$ to the direct sum of these local quotients is onto by Poitou–Tate, since the dual usual Selmer $H_f^1(\mathbf Q,W^*(1))$ vanishes by #55 R8. Correct the global lift by the resulting global central class. Its ambiguity is $H_f^1(\mathbf Q,W)$, again zero by #55 R8. This proves both assertions of (1). Enlarging $S$ preserves the argument: both finite Selmer groups have their usual unramified conditions at the added places.

In particular the specific quotient $U$ imposes no global lift-existence test whatsoever for the two initial usual Selmer spaces. A nonzero local central coordinate for its unique global lift can coexist with an arbitrary abelian input. To deduce an upper bound for either usual Selmer dimension from such a value requires an additional comparison beyond (1) and the R12 path identities.
