# R2645 — Successive exact minima of divided inert Katz degrees recover the original residual anticyclotomic module

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-successive-exact-minima-of-divided-inert-katz-degrees-recover-the-original-residual-anticyclotomic-module.md)。以下保留全部证明正文。

# Successive exact minima of divided inert Katz degrees recover the original residual anticyclotomic module

Use $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and a sufficiently large ordinary study prime $p\equiv1\bmod360$. Use the original character $\psi$ with no old auxiliary twist. Write $\Gamma$ for the anticyclotomic $\mathbf Z_p$ group and $T$ for a generator difference. At inert rational primes $q_i\equiv-1\bmod p^{a_i}$ use any indicated angular orders $p^{a_i}$, with $a_i\ge1$. For every even-sized list $S$ let $d_S$ be the common Weierstrass degree of the actual Katz measures on all fully active tuples, after division by the character differences as in [the common reduction theorem](../notes/2026-12-12-a-common-nonzero-residual-katz-measure-and-one-weierstrass-degree-for-all-active-inert-tame-depths.md). Include the original degree for the empty list.

Consider the usual compact complex of one CM line on $\Gamma$, using the ordinary condition at the study places. Over $\mathbf F_p[[T]]$ let its minimal differential have positive Smith orders
$$
                  b_1\ge b_2\ge\cdots\ge b_s,\qquad
             s=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q).
$$
We use the differential of the derived reduction, thus retaining the full terminal module modulo $p$.

**Theorem.** All these orders are finite, and $b_{2i-1}=b_{2i}$. For every even $t\ge0$, with any prescribed depths,
$$
          \boxed{\quad \min_{|S|=t}d_S=\sum_{i>t} b_i .\quad}       \tag{1}
$$
One ordered list achieves all the minima on its even prefixes up to any prescribed finite length, on sets of positive successive prime density. In particular successive differences divided by two recover all the paired lengths. The first even size admitting $d_S=0$ is precisely $s$. Every individual $d_S$ is even.

## An integral Coleman comparison with the inert variables still present

Take $\mathcal R=\mathbf Z_p[\prod H_i][[\Gamma]]$ with $H_i=\langle\sigma_i\rangle$ of the above orders. Allow scalar extension to the completed unramified integers for the Katz comparison. Write $X_i=\sigma_i-1$, $N_i=\sum_{h\in H_i}h$. Use the CM Tate line dual to the interpolation twist, with the localization at the place where the line is unramified, as in [the ordinary axis calculation](../notes/2026-12-10-the-split-weight-two-companion-mordell-weil-logarithm-and-the-whole-finite-quotient-on-the-ordinary-katz-axis.md). The other study condition is unrestricted on the compact coefficient. At the unramified line the compact condition is strict. These are the two ordinary local conditions: the connected summand has the whole local degree-one space and the étale quotient has zero finite condition on the compact lattice. Residual invariants and dual invariants vanish by the old nonanomaly test and inertia. Thus the full local complex at the strict place has one free term in degree one over $\mathcal R$, by perfect base change and the residual Euler characteristic. The same applies at the opposite place. In particular no finite-character idempotent projection of $p$-power index is required.

Write $z_S$ for the smoothed elliptic-unit class with the omissions at $S$ and $F_S$ for the Katz array on this branch with those omissions. We justify the assertion that, in any basis for this free local term,
$$
                        (F_S)=(\operatorname{loc} z_S).             \tag{2}
$$
Use [Lei–Loeffler–Zerbes, Proposition 2.20, Definition 2.21, Proposition 2.22 and Note 2.23](https://arxiv.org/pdf/1112.5579#page=8). On the ray tower with old tame modulus enlarged by the $q_i$, the semilocal Coleman map there takes the smoothed system to the Katz measure multiplied by the smoothing element, in the integral algebra. Their Proposition 2.20 is the semilocal map prior to passage to individual finite-character components. The tame modulus is prime to $p$, and the old modulus kills the nontrivial units congruent to one. Use the compatible root and Artin choices, allowing simultaneous inversion of angular labels. The coefficient twist is the inverse of the Katz evaluation character on group labels. The smoothing at the ideal $(11)$ is a unit by its original augmentation, and every new angular variable is trivial on this rational ideal.

For precision, twisting and projecting the local map here uses ordinary scalar change on a free degree-one term. On the ray algebra localized at the residual twist the semilocal Iwasawa complex has this property by the same residual $H^0,H^2$ vanishings. The semilocal complex is the local complex of the induced group-ring coefficient by Shapiro. The projection includes the fixed Tate twist and the finite angular quotients, hence takes the local system and its classes to those used for $z_S$. The labeling of the Katz measure is the de Shalit normalization in Proposition 2.22, equivalently the Katz normalization of their Note 2.23, with common CM periods. In particular this gives $F_S=h_S\operatorname{loc}z_S$ with an **integral** multiplier, up to the smoothing unit. One can check the unit assertion without a surjectivity hypothesis at enlarged conductor. Choose the basis upstairs and use its specialization at tame augmentation as the downstairs basis. At that augmentation the unit norm relation and the imprimitive Katz relation multiply the two lower quantities by the same nonzero product $\prod_i(1+1/q_i)$, up to units in the fixed conventions. The empty Katz measure is nonzero and the empty comparison is an isomorphism by [Agboola–Howard, Theorem 2.2.1, Proposition 2.3.4 and Corollary 2.1.5](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf), in the ordinary axis calculation. Cancellation in the unramified power series domain shows that $h_S$ specializes to a unit. The full ring is local, proving (2).

By [the global unit cofactor identity](../notes/2026-12-12-unit-global-cofactors-on-the-entire-tame-ray-algebra-and-the-cm-tower-including-the-unramified-faces.md) on the CM tower, appending this one local row gives $F_S$ up to a unit as the determinant with the inert places relaxed. Pass to $\mathcal R'=\mathcal R/(N_i:i\in S)$. At $q_i$ all other angular characters including $\Gamma$ are trivial locally, since the inert rational uniformizer has trivial angular symbol. Thus the cone and local division in [the transverse calculation](../notes/2026-12-12-integral-division-at-inert-auxiliaries-and-the-exact-two-place-mixed-cm-moment-at-every-depth.md) are unchanged. Each $X_i$ is regular in $\mathcal R'$ and we obtain there
$$
                 (F_S)=\left((\prod_i X_i)\det C_{{\rm tr},S}\right).
                                                                    \tag{3}
$$
In this identity the compact study conditions are fixed, also on the wild variable. The paired-duality proof of [integral alternation](../notes/2026-12-12-alternating-integral-transverse-complexes-and-full-angular-tangents-after-any-even-number-of-inert-changes.md) applies: the study places exchanged by conjugation have the two complementary full and zero subcomplexes, and the inert subcomplexes have the same regular differences and local pairings. The resulting complex admits a minimal alternating differential, with the row identification given residually by twice the duality pairing. This includes $S=\varnothing$.

The correction terms in formula (4) of the common reduction theorem vanish in $\mathcal R'$. Cancel $\prod X_i$ in its formula (5) and (3), then reduce at $p=X_i=0$ leaving $T$. We conclude
$$
          d_S=\operatorname{ord}_T\det C_{{\rm tr},S}
                           \bmod (p,X_i:i\in S).                    \tag{4}
$$
Finiteness is from that common nonvanishing theorem, including the original sign-positive case. Thus the empty differential over $\mathbf F_p[[T]]$ has only torsion cokernel, and alternating Smith reduction proves the paired orders. Its residual size is $s$ by induction of the CM line and the usual conditions. The same alternation proves evenness in (4).

## Successive restrictions and exact minima

Put $D=\mathbf F_p[[T]]$ and write the original matrix $M$ over $D$ in alternating Smith form with the largest pairs first. The simultaneous change to $t$ transverse conditions has a free representative whose matrix is
$$
                   \begin{pmatrix}
                        M&U\\ V&Z
                    \end{pmatrix},                                  \tag{5}
$$
where $Z$ is $t$ by $t$. The lower rows on the old source reduce modulo $T$ to the ordinary finite evaluations. The columns on the old target reduce to the transposes of these evaluations up to one unit per prime. To check this, at each new place the local complex after this specialization has zero differential by the Frobenius and inertia calculation in (3). Both old and transverse conditions retain degree zero and one of the two degree-one lines. First relax to both lines, retaining no degree two. This appends a free singular term in degree one and a boundary to the old target. Taking the fiber of the map to the finite coordinates appends the free rows in degree two, giving (5). By the local boundary pairing the added singular column pairs with an old class by its finite value. Conjugation fixes the local place, identifies the dual old classes in the paired bases and changes the local coordinate only by a unit. Hence the asserted transpose description after reduction. This reasoning allows nonminimal unit blocks in (5).

For $t\le s$ every determinant term uses at least $s-t$ entries of $M$. Its order is at least the sum of the $s-t$ smallest Smith orders, proving the lower bound. More explicitly this follows by expansion in minors of $M$. Now choose the $i$-th finite row to be the $i$-th coordinate on this residual Smith basis, up to a nonzero scalar, for $1\le i\le s$. These choices are possible at all the specified depths by the evaluation argument of [the transverse graph](../notes/2026-12-12-the-joint-distribution-on-every-inert-brandt-subproduct-with-independent-borders-at-both-types.md). The row space is the rational residual one since $p$ splits in $K$, and the selected CM component identifies it with $\mathbf F_p^s$; we used the unextended coefficient ring for Smith reduction. Requiring deeper congruences does not shrink the residual translations by the scalar argument, and the primes can avoid any finite list.

At an even prefix $t\le s$ the only contributions at the lowest possible degree use exactly $s-t$ old entries, since all old orders are positive. Both off-diagonal border minors must be units at that degree, so by the specified rows and columns the remaining old minor is forced to be the trailing block of $M$. Its determinant attains the bound and its coefficient cannot cancel. This proves equality simultaneously. After reaching $s$, extend in pairs if necessary. The old residual transverse group is now zero. One change makes it a line, and a nonzero finite row on that line at the next prime makes it zero again. Such a row is possible by the same evaluation argument applied to the nonzero transverse class, which may be ramified at earlier places. The determinant in (4) then has order zero. Chebotarev at each step gives positive successive densities. This proves (1).

The argument uses the original wild axis even for the degrees read from active tame characters. In particular any upper bound strictly below the smallest positive even degree for some pair would force $s=2$. Establishing this at infinitely many distinct study primes remains open.
