# R1635 — Arbitrary first lifting forms on the strict Selmer hyperplane

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-prescribing-the-entire-first-bockstein-on-the-strict-selmer-hyperplane-of-the-actual-cm-quotient.md)。以下保留全部证明正文。

# Prescribing the entire first Bockstein on the strict Selmer hyperplane of the actual CM quotient

**Proved.** Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $p$ any sufficiently large prime of either splitting type, $V=E[p]$, and $S=\operatorname{Sel}_p(E/\mathbf Q)$. Fix **any** nonzero linear functional $L:S\to\mathbf F_p$, and put $S_0=\ker L$. Given **any alternating form** $B$ on $S_0$, a positive-density set of auxiliary primes $\ell$ inert in $K$, $p\mid\ell+1$, has the following properties.

1. The original finite localization has kernel $S_0$ (its coordinate may be chosen to be $L$). The [actual CM quotient](../notes/2026-12-10-the-prime-degree-dihedral-trace-of-the-rational-heegner-residue-on-the-original-curve.md) $H'=(\operatorname{Res}_{k/\mathbf Q} E)/E$ for the order-$p$ character at $\ell$ has $\operatorname{Sel}_{\lambda}(H'/\mathbf Q)=S_0$ in the original residual module.
2. The obstruction pairing on $S_0$ for the lift to $\lambda^2$ is $B$ up to a common nonzero scalar. In particular
$$
 \operatorname{im}\left(\operatorname{Sel}_{\lambda^2}(H'/\mathbf Q)
       \xrightarrow{\lambda}\operatorname{Sel}_{\lambda}(H'/\mathbf Q)\right)
                              =\operatorname{rad} B .                 \tag{1}
$$
Here $\lambda$ in a map denotes a generator of the maximal ideal of the coefficient DVR. We may require in addition that any fixed finite list of rational primes distinct from the variable $\ell$ split completely **over $K$** in the cyclic degree-$p$ extension cut out by the character.

In particular the known even dimension of $S$ (rank two and parity) allows **any prescribed line of $S_0$** as the whole image in (1). This result does not assume a nonvanishing complex derivative and does not restrict $p$ to the large-factor subfamily.

## The actual first deformation

Write $\varepsilon$ for the quadratic character of $K$ and $J=[\sqrt{-3}]$ on $V$. Thus $gJg^{-1}=\varepsilon(g)J$, and $J$ is an invertible skew adjoint for the Weil pairing $e$, written additively with values in $\mu_p$. Use
$$
                  b(u,v)=e(Ju,v)
$$
as a perfect **symmetric** equivariant pairing with values in $M=\mu_p\otimes\varepsilon$. Let $\chi$ be the additive order-$p$ character over $K$, extended by zero on a chosen complex conjugation to a cocycle of $\mathbf F_p(\varepsilon)$ on $\mathbf Q$.

On the $p$-adic Tate lattice of $H'$ the permutation factor is $\mathbf Z_p[\sigma]/(1+\cdots+\sigma^{p-1})=\mathbf Z_p[\zeta_p]$, with rotations acting by translations on the embeddings (multiplication by $\sigma$ on this lattice), and the reflection acting by inversion. This follows by quotienting out the diagonal; use a basis point fixed by the chosen reflection. The endomorphism $J(\sigma-\sigma^{-1})$ acts as a uniformizer by R1626. Modulo its square the permutation factor is $\mathbf F_p[z]/(z^2)$, $z=\sigma-1$. Identify the second summand $zV$ with $V$ by $zv\mapsto Jv$. The action on this two-step extension is
$$
                g(u,v)=(gu,gv+\chi(g)Jgu).                         \tag{2}
$$
An inversion of the generator changes the normalization. Multiplication by the uniformizer from the top to the bottom is a fixed nonzero scalar under these coordinates ($2J^2$). The lattice quotient identifies with $H'[\lambda^2]$ by dividing by the square of the uniformizer.

## A finite collection of governing cochains

Choose cocycle representatives $x$ of the classes of $S$ linearly, zero on the chosen complex conjugation by averaging. For each $x,t\in S$ the class of $b(x\cup t)$ vanishes in $H^2(\mathbf Q,M)$. In fact restrict to $K$; the cup product is locally zero by the isotropy of the finite Kummer condition and its stability under $J$. Brauer reciprocity and injectivity of restriction at odd $p$ prove the assertion. Choose continuous cochains $f_{x,t}$ bilinearly with
$$
             d f_{x,t}=b(x\cup t),\qquad
             f_{x,t}(g)+f_{t,x}(g)=-b(x(g),t(g)).                   \tag{3}
$$
Use arbitrary primitives on ordered basis pairs in one direction, the second formula in the other, and half its right side on the diagonal. This works by the cocycle identity and symmetry of $b$. All these cochains factor through a common finite Galois quotient. Let $\Sigma$ contain $2,3,5,p$, the additional prescribed places and all finite primes ramified in that quotient or the coefficient modules.

For the moment assume that the extension over $K$ for $\chi$ splits at all places over $\Sigma$, and that $\ell\notin\Sigma$ has the stated row with $x|_{G_\ell}=0$ as a cocycle for $x\in S_0$, at a suitable choice of place. We show that the obstruction in (1) is, up to a common unit,
$$
                     (x,t)\longmapsto f_{x,t}(\operatorname{Fr}_\ell)
                                      \quad (x,t\in S_0),           \tag{4}
$$
in a coordinate of $M$. Here $M$ is locally trivial at $\ell$, and the cochain there is an unramified cocycle. Alternation follows from (3).

## The obstruction and its exact kernel

By [R1625](../notes/2026-12-10-the-full-local-hecke-order-and-the-exact-selmer-defect-of-the-auxiliary-cm-quotient.md) the residual Selmer condition at $\ell$ is the transverse line, and the global group is precisely $S_0$. All other conditions are the original ones. At the two-step level the condition on a difference in the bottom copy of $V$ is exactly the residual condition. Indeed the intersection is the kernel of the map to $H^1(\mathbf Q_v,H')$ under inclusion of $H'[\lambda]$, by Kummer exactness. These arguments for uniformizer torsion can equivalently be made on $p$-completions, removing the prime-to-$p$ factors of the isogenies.

A lift $(x,y)$ to a cocycle of (2) is given by $dy=-\chi\cup Jx$. This equation has local solutions $y_v$ giving the required Kummer conditions everywhere:
* At $\ell$ take zero. At places of $\Sigma$ write $\chi=da_v$ locally, possible by splitting over $K$ and the vanishing of positive degree cohomology of groups of order at most two. Take $y_v=-a_v Jx$. This is the splitting in (2) obtained by moving the origin of the permutation basis to a fixed embedding for the decomposition group (a reflection fixes one embedding; when the action is trivial choose $a_v=0$). At $p$ it gives a finite lift: the permutation lattice is locally split from the extension term, with the subgroup of order dividing two acting by inversion. Equivalently over the unramified extension of degree at most two all factors of the restriction of scalars are copies of $E$, the change of embedding is a permutation, and the local direct summand $V$ is a flat subgroup with the ordinary Kummer condition. Descend by transfer, since two is a unit. Here “ordinary” means the usual finite condition, even at supersingular $p$. At the fixed bad primes the residual $H^1$ is zero for large $p$.

* Away from these places choose an unramified lift by cohomological dimension one of the residue Galois group, using good reduction. The real place is harmless.

The equation has a global solution $y$ since $\Sha^2(\mathbf Q,V)=0$. Indeed its Poitou–Tate dual is $\Sha^1(\mathbf Q,V)$ by the Weil pairing. A locally zero class restricts to a homomorphism on the division field which vanishes by Chebotarev, and inflation contributes zero by the central scalar in the residual image. This use of duality and the next one are the ordinary finite-module Poitou–Tate sequence (J. S. Milne, [*Arithmetic Duality Theorems*, 2nd ed., I §4](https://www.jmilne.org/math/Books/ADTnot.pdf)).

The defects $y-y_v$ are local $V$-cocycles, unramified almost everywhere. They can be corrected simultaneously by a global $V$-cocycle modulo the residual conditions if and only if
$$
                \sum_v\operatorname{inv}_v e((y-y_v)\cup t)=0
                           \qquad(t\in S_0).
$$
Here the residual conditions are self-dual by the local calculation of R1625. This is precisely the lift question: a lift representing a cohomologous residual cocycle can first be changed by a coboundary to project to $x$ itself.

Now $e(y\cup t)-\chi\cup f_{x,t}$ is a global two-cocycle by (3). Reciprocity rewrites the last sum as
$$
              \sum_v\operatorname{inv}_v
                 \big(\chi\cup f_{x,t}-e(y_v\cup t)\big).
$$
On $\Sigma$ the local expression is the coboundary $d(a_v\cup f_{x,t})$, and away from $\Sigma,\ell$ it is unramified. At $\ell$ only the first term remains. The ramified character $\chi$ is nonzero on tame inertia and therefore pairs perfectly with the unramified line of $M$ by local duality. This proves (4) and (1) for such primes.

## Independent realization of the row and all alternating entries

Let $L_0=\mathbf Q(E[p])$, containing $K$ and $\mu_p$. For all primes of $K$ above $\Sigma$ choose generators of their ideals in the class-number-one field $K$. Adjoin their $p$th roots to $L_0$ to form $L_1$, taking conjugate generators as well. It is Galois over $\mathbf Q$. If the Frobenius of $\ell$ acts there as complex conjugation, its square is trivial. At the inert prime of $K$ above $\ell$ each chosen generator is therefore a $p$th power modulo $\ell$. The ring class group of conductor $\ell$ is the residue multiplicative group modulo rational scalars and units, by class number one. The chosen prime ideals thus split in its degree-$p$ extension, as required.

On $G_{L_0}$ the joint image of the cocycles in $S$ is all of $\operatorname{Hom}(S,V)$, by the scalar and matrix-unit proof of [R1621](../notes/2026-12-10-all-prime-powers-of-the-rational-heegner-residue-and-one-alternating-scalar-through-the-entire-selmer-tower.md): the residual representation is absolutely irreducible and restriction on cohomology injective. Passing to $G_{L_1}$ does not shrink this image. Indeed a scalar $a\ne1$ in the division image acts by $a$ on the joint image and by $a^2$ on $\operatorname{Gal}(L_1/L_0)$ by Kummer theory, as it fixes $K$ and acts by $a^2$ on $\mu_p$. No nonzero common quotient is possible.

Choose $h\in G_{L_1}$ with $x(h)=L(x)v_+$ for every $x$, where $v_+$ generates the fixed line of complex conjugation $c$ in $V$. Thus $\gamma=hc$ gives precisely the required row at Frobenius, with literal vanishing on the strict subspace. We can alter the values of all $f_{x,t}(\gamma)$ on that subspace independently subject to alternation. In fact for $h_1,h_2\in G_{L_1}$, (3) gives
$$
 f_{x,t}([h_1,h_2])
       =-b(x(h_1),t(h_2))+b(x(h_2),t(h_1))
$$
for the commutator in that order, since all coefficient actions are trivial there. All original cocycles vanish on this commutator. Taking the two evaluations supported respectively on two basis vectors of $S_0$, extended to a basis of $S$, and using perfection of $b$, gives any single elementary alternating matrix. Products add their matrices, and multiplying $\gamma$ on the left by such a product simply adds the matrix to (4). We therefore obtain any $B$ while retaining precisely the same action on $L_1$.

Chebotarev in a common finite Galois quotient for $L_1$, the cocycles and (3), with a choice of place above each rational prime, realizes the modified $\gamma$ on a set of positive density. Its action on $K$ and $\mu_p$ gives both inertness and $\ell\equiv-1\bmod p$. At the unramified places for this quotient the strict cocycles vanish identically on the chosen decomposition group since they vanish on Frobenius. This verifies all the earlier requirements and completes the proof.

The density here depends on $p$. These prescribed primes are not asserted to have small conductor relative to $p$. Nor does controlling the first lifting obstruction give a bound for the divisible part of the original Tate–Shafarevich group without a further comparison.
