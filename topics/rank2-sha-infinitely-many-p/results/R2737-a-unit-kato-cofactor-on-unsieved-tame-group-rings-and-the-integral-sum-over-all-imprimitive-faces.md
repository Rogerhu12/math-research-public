# R2737 — A unit Kato cofactor on unsieved tame group rings and the integral sum over all imprimitive faces

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-unit-kato-cofactor-on-unsieved-tame-group-rings-and-the-integral-sum-over-all-imprimitive-faces.md)。以下保留全部证明正文。

# A unit Kato cofactor on unsieved tame group rings and the integral sum over all imprimitive faces

Fix a non-CM elliptic curve over $\mathbf Q$ and a sufficiently large good nonanomalous $p$. Let $f$ be any squarefree product of good $q\equiv1\bmod p$, $G_q$ any nontrivial cyclic $p$-power quotient of $(\mathbf Z/q)^\times$, $G=\prod_{q\mid f}G_q$, $R=\mathbf Z_p[G]$. Use the compact global complex with inverse regular action allowing ramification at all $q\mid f$, the old bad places, $p$ and infinity. Write $D_f$ for its global differential and $\Delta_f$ for the determinant after appending the singular row at $p$ as in [R2721](../notes/2026-12-12-the-integral-kato-cofactor-and-the-usual-selmer-determinant-on-the-whole-silent-tame-group-ring.md). Use the unmodified real-period Kato system, restoring the fixed bad Euler factors, and the singular coordinate $Z_f$ and plus element $\Theta_f$ of that note.

**Theorem.** With $V(D_f)$ the signed maximal-minor column,
$$
             z_f=u_f V(D_f),\qquad u_f\in R.                        \tag{1}
$$
At ordinary $p$ the multiplier can be taken to be a **unit**, in particular $(Z_f)=(\Delta_f)$ in $R$. This includes all characters trivial at some or all of the ramified primes. For all the primes considered, including supersingular $p$, the following exact additive formula holds. For $q\mid f$ put
$$
    d_q=\frac{q-1}{|G_q|}\sum_{g\in G_q}g\in R.
$$
For $A$ a subset of the primes of $f$ put $f_A=f/\prod_{q\in A}q$, and let $\sigma_{q,A}$ denote the arithmetic Frobenius of $q\in A$ in the remaining factors, included by identity on $A$. Then
$$
 Z_f=\sum_A(-1)^{|A|}
       \left(\prod_{q\in A}d_q\sigma_{q,A}\right)\Theta_{f_A},
 \qquad
 \Theta_f=\sum_A
       \left(\prod_{q\in A}d_q\sigma_{q,A}\right) Z_{f_A}.            \tag{2}
$$
All inclusions in these formulas use the direct product coordinates. No nonunit Euler factor occurs in a denominator. The determinant here includes the full local conditions at the auxiliary primes. It is not identified with the usual integral Selmer determinant there when local cohomology is present.

The general order and Fitting inclusions of [Bullach–Honnor, Theorem (1.4)](https://dominikbullach.github.io/MazurTate.pdf) provide a different approach to lower bounds. Here we keep the unmodified vector and its cofactor **unit**, for use on free integral kernels. We give the moving argument, in particular the interaction of two-dimensional residual local invariants at several places.

## The correct Euler factor and the additive formula

For the field of the full group and all its coordinate subfields take the classes $y^{\rm Kato}$ of Bullach–Honnor, (2.8)(a)–(c), with the fixed real normalization. The fixed bad factors are units for large $p$ by their augmentations, the image contains $\mathrm{SL}_2$, and abelian fields have no invariants in $E[p]$. This is the integral normalization whose character formula omits precisely $fp$. The usual Euler factor under corestriction dropping $q$ is
$$
       E_q(x)=1-\frac{a_q}{q}x^{-1}+\frac1q x^{-2}                  \tag{3}
$$
with $x$ arithmetic group Frobenius. See also [Ota, Remark 3.12](https://arxiv.org/pdf/1509.00682). The modified Euler system for auxiliary Kolyvagin derivatives need not have this exact factor. It is important here to take the unmodified one.

With $e_f=\operatorname{Tr}_{\mathbf Q(\mu_f)/F}\zeta_f$ for the field $F$ of $G$, write $p\exp^*z_f=c_f e_f$ in the Néron coordinate. As in R2721, $Z_f=f c_f/(p-a_p\sigma_p^{-1}+\sigma_p^{-2})$. Its primitive evaluations are exactly those of $\Theta_f$. The trace of $e_f$ under omission of $q$ is $-\sigma_q^{-1} e_{f/q}$. Hence the projection factors for $Z_f,\Theta_f$ are respectively
$$
        -q x E_q(x)=a_q-qx-x^{-1},\quad R_q(x)=a_q-x-x^{-1}.
$$
At a character trivial exactly on the set $J$ of factors, evaluate the first proposed sum in (2). Only $A\subset J$ contribute. Every $d_q$ in a surviving term evaluates to $q-1$; all omitted Frobenius values may be taken on the common primitive support. The sum is the primitive value times
$$
              \prod_{q\in J}\big(R_q(x)-(q-1)x\big).
$$
This is the value of $Z_f$. Interchanging the roles and adding the correction proves the other equality. Torsion-freeness proves (2) over $R$.

## The limiting diagrams

Use the construction of [R2729](../notes/2026-12-12-a-nonisotropic-local-line-and-integral-global-cofactors-at-a-completely-split-residual-conductor.md) over $R$ itself, with no norm quotient. For each fixed non-silent $q$ use the split auxiliary giving the prescribed opposite local line there if $\operatorname{Fr}_q=1$ on $V=E[p]$, and the strict square minor of [R2733](../notes/2026-12-12-the-full-prime-conductor-rank-bound-and-an-untrimmed-integral-tensor-at-every-good-prime.md) in the nonidentity unipotent case. These particular prescriptions are made for the complexes with the other fixed primes unramified. Make the new directions split at all the other fixed primes as well. Include the old rectangular spanning directions split at every fixed prime. Finally include a separate direction for each non-silent prime giving it a nonzero Frobenius coordinate modulo $p$, split at all other fixed primes. This follows from independence of the radicals by their valuations. As before all the directions have arbitrarily high common depth, and the number is fixed independently of depth.

Take the simultaneous compact limit over $\mathcal R=R[[Y_i]]$ as in R2729. Write $B=\mathbf F_p[[Y_i]]$ after killing $p$ and the fixed group. The moving Frobenius parameters $F_q$ of non-silent primes each use just their own last variable, with unit linear coefficients. Keep the full diagram of lower supports obtained by killing any set of fixed inertia factors and omitting the corresponding places from the allowed ramification. For a projection killing the factors in $J$ we have the triangle
$$
 C_{\rm low}\longrightarrow C_{\rm full}
       \longrightarrow\bigoplus_{q\in J} C_{{\rm sing},q}.           \tag{4}
$$
Here the singular term, used only after killing inertia at $q$, has two copies of the rank-two coefficient in degrees one and two, with differential $1-\operatorname{Fr}_q x^{-1}/q$ up to units, by the degree-one inertia twist. Its determinant is exactly (3), up to a unit. The projected class in the middle is the image of the lower class times the same product of determinants, up to units. These assertions follow from the localization triangle and (3), including the other fixed and all moving variables in $x$. Normalizations to arrange the constant projections of the classes at each level use units only. Keep those units and inverses in the diagrams.

Include also the strict-at-one-prime and duality diagrams of R2729 for each remaining non-silent prime, and the triangles with the other places unramified after killing their fixed inertia factors. There are only finitely many triangles, so the comparison maps and homotopies pass to the same limit. In particular the local first differentials in the characteristic-zero components can be computed with a Frobenius lift whose moving part uses $F_q$, with **all other fixed characters retained**.

## The ramified components, including unequal orders

Fix a character orbit of $G$. Use (4) for precisely the fixed primes on which this character is trivial. We show that the resulting lower differential has full terminal rank at every horizontal height-one prime in $O_\chi[[Y_i]]$, with $O_\chi$ the ring of its character values. On all remaining fixed primes the character is ramified. An irreducible horizontal common divisor of the maximal minors would reduce to a nonzero nonunit. Over $B$ outside the remaining divisors $F_q=0$ the old complex suffices, because all the remaining singular quotients are acyclic there. The old two coprime initial minors exclude every other factor of the reduction. Thus the common divisor must pass through $(\varpi,F_q)$ for a remaining non-silent $q$, where $\varpi$ is a uniformizer of $O_\chi$.

At such a point the other fixed places are acyclic on the residue field by independence of the $F_v$. Removing them in the **residual** comparison gives precisely the one-place calculation at $q$. In detail, in characteristic $p$ with fixed group killed, allow just $q$ first and then add the other places using the singular triangles. At the generic point of $F_q=0$ the triangles identify the localization diagrams at $q$ with the single-place ones. The one-place rank and nonisotropy tests over $B/(F_q)$ are made before adding those places, so specializing to a split axis for their proof does not require the other $F_v$ to be nonzero along that axis. For nontrivial unipotent residual Frobenius, the strict terminal minor of R2733 excludes a horizontal factor since the strict and full complexes coincide upon inversion of the fixed inertia difference.

Suppose now that $q$ has full residual splitting. Localize $O_\chi[[Y_i]]$ at $(\varpi,F_q)$, calling the resulting two-dimensional regular local ring $D$ with maximal ideal $\mathfrak m$. Set
$$
      t=\chi(g_q)^{-1}-1,\qquad u=x^{-1}-1,\qquad J=(t,u)
$$
using a generator of tame image and the **entire** unramified group coordinate $x$ of a Frobenius lift trivial on the fixed $q$-field. If the order at $q$ is $p^j$ and the order of $\chi$ is $p^b$, then $t$ is a unit times $\varpi^{p^{b-j}}$. Thus $p\in\mathfrak m(t)$, and $u$ reduces to a parameter associated to $F_q$. The ideal $J$ is primary for $\mathfrak m$.

Cancel unit pairs in the global complex over $D$. The localized minimal matrix has size two by three by R2729. The chain map to the local tame model is invertible in degree two, and in degree one reduces to an inclusion onto a hyperplane whose orthogonal line is nonisotropic. Indeed the local tame model has zero differential over the residue field in this case. The terminal local differential has entries in $J$, and modulo $\mathfrak m J$ is
$$
                       (b',c')\longmapsto u c'-t b' .              \tag{5}
$$
One can see this directly from the inertia and Frobenius resolution. The inertia differential is $t$ and the action of Frobenius on inertia degree one includes the change of tame generator by the inverse of $q$. In this finite cyclic representation the resulting sum for the power $q$ is $( (1+t)^q-1)/t=1$ at the nontrivial character, since its order divides $q-1$; the inverse change has the same value. The original Frobenius matrix is $1\bmod p$ and its error is in $\mathfrak m J$. Equivalently the first-order character calculation is over $D/\mathfrak m J$ with square-zero ideal $J/\mathfrak m J$. The chain relation and the isomorphism in degree two show the same membership in $J$ for the global matrix and give (5) on the indicated hyperplane.

For precision about the possibly higher power in $t$, the minors of (5) on that hyperplane span **all three quadratics** in $u,t$ over the residue field. In the $2$ by $2$ array of the two coordinates of each $b',c'$, the defining linear equation of the hyperplane has invertible coefficient matrix by (2) of R2729. A basis change on $V$ puts the equation in the form $b'_1+c'_2=0$. In coordinates $b'_1,b'_2,c'_1$ the two rows of (5) are $(-t,0,u)$ and $(-u,-t,0)$, giving the assertion. Hence the actual minors span $J^2/\mathfrak m J^2$ and generate $J^2$ by Nakayama. This excludes a height-one divisor even when the ramified character at this place has much smaller order than the full character.

## Returning to the full ring

At a horizontal height-one localization the lower kernel is free on the lower cofactor by terminal surjectivity. In a cone model of (4) the full matrix has block form
$$
                       \begin{pmatrix}D_{\rm low}&*\\0&D_{\rm sing}\end{pmatrix}.
$$
Its cofactor is the embedded lower cofactor times $\det D_{\rm sing}$ up to sign. The corresponding full class is the projected lower class in this embedding times the same determinant up to units by (3). None of these determinants is identically zero: for non-silent places its reduction has nonzero leading Frobenius term of degree two, and for silent places its reduction is a unit. Hence the unique total-quotient multiplier is integral at this localization. Unit pairs and the changes of free bases preserve this conclusion. At the vertical height-one prime full terminal rank follows over $\operatorname{Frac} B$ from the old comparison. The intersection argument of R2729 on the reduced complete intersection $\mathcal R$ now gives an integral multiplier. Evaluating at the origin in the moving variables proves (1).

## A simultaneous unit test

Assume ordinarity. Write $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$ and let $r$ be the number of non-silent primes of $f$. Enlarge the fixed support by two silent primes of common order $p^n$, where $\varphi(p^n)>s+2r$. Use one of the optimal primes of [R2678](../notes/2026-12-12-one-silent-prime-prescribes-the-entire-symmetric-first-lifting-form-and-every-faithful-central-valuation.md) and one prime at which the Frobenius parameters of every non-silent $q$ are nonzero modulo $p$ in the new direction. The latter follows by prescribing nonzero residue logs for the independent radicals. The optimal-prime proof applies to the present fixed non-CM curve: the primitivity input [Kriz–Nordentoft, Theorems 5.13–14](https://arxiv.org/pdf/2310.20678) holds outside finitely many ordinary primes by full residual image, fixed Manin and component numbers, nonanomaly and the fixed nonzero bad Euler product. The proof of R2678 uses no other special curve property for its primitive value formula, requiring only the opposite splitting with one primitive Kolyvagin vertex, full division image, $-I$ at the auxiliary and a nondegenerate residual pairing. The formula there is for primitive analytic values; the norm convention of an auxiliary derivative system does not change those values.

On the two new factors alone the reduction of the singular coordinate has total augmentation order at least $s$, by integral divisibility and residual nullity $s$ of the square matrix. Restricting to the optimal factor gives order exactly $s$: its primitive evaluation has valuation $s$ in the root-of-unity parameter, which below $\varphi(p^n)$ is precisely the first nonzero degree modulo $p$, and the removed silent factor is a unit. Now apply integral divisibility to the full enlarged support and project away the original factors while retaining the two new ones. The projected singular coordinate gains order exactly $2r$ by (3) and the chosen second direction, since each non-silent Euler factor reduces to $(1-x^{-1})^2$. The projected determinant gains at least the same order by (4) with the singular row at $p$ appended. These products of nonzero initial forms are computed below the truncation degrees of the two cyclic group rings. Thus the enlarged multiplier is a unit. Projecting away just the two new factors costs only units on both vector and complex. This proves the assertion for $f$.

The coefficient on the trivial character may still vanish. In particular (1) does not settle the rational corank. The full ring allows one auxiliary degree to be arbitrarily larger than another, which is useful when a constant Euler factor on a deleted face is a nonunit.
