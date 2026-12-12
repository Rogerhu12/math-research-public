# R2341 — One new prime divides a prescribed usual class and realizes the largest index defect on its own base

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-new-prime-divides-a-prescribed-usual-class-and-realizes-the-largest-index-defect-on-its-own-base.md)。以下保留全部证明正文。

# One new prime divides a prescribed usual class and realizes the largest index defect on its own base

Use $k=\mathbf Q$, a fixed elliptic curve $E/k$ and a sufficiently large prime $p$ as in the [one-place density theorem](../notes/2026-12-12-the-exact-density-of-one-place-genus-one-torsors-gives-a-sharp-finite-level-test-for-usual-primary-finiteness.md). Thus the image on $V=E[n]$, $n=p^e$, contains a central scalar distinct from $1$ modulo $p$ and its group algebra generates $M_2(R)$, $R=\mathbf Z/n$. These conditions include the CM candidates and $389\mathrm a1$. Write
$$
   S_e=\operatorname{Sel}_n(E/k),\qquad A=\Sha(E/k)[p^\infty],
       \qquad A_e=A[n],\qquad B=A_e^\vee=\operatorname{Hom}(A_e,\mathbf Q/\mathbf Z).
$$
Use the field $M_e=k(V,n^{-1}E(k))$ of torsion and the old point markings. All densities below are relative to good primes $\ell\ne p$ split completely in $M_e$.

For **every prescribed** $\xi\in A$ of order $p^b$, including zero with $b=0$, there is a positive density of $\ell$ admitting a class $\eta\in H^1(k,E)$ satisfying
$$
        n\eta=\xi,\qquad \eta_v=0\ (v\ne\ell),\qquad
        \operatorname{ord}(\eta_\ell)=n.                                 \tag{1}
$$
In particular $\eta$ has exact order $p^{b+e}$. The construction can avoid any fixed finite set and complete splitting in any extension Galois over $k$ containing $M_e$ of relative degree prime to $p$ can be imposed by further restricting the primes, as specified below. We compute the density and prove that
$$
   \operatorname{per}\big(T_{\eta,k(T_\xi)}\big)=p^e,\qquad
   \operatorname{ind}\big(T_{\eta,k(T_\xi)}\big)=p^{e+\min(e,b)}.          \tag{2}
$$
Thus $b=e$ gives the largest possible defect over this base even if $\xi$ is not divisible in $A$. This is why the all-places condition on the *target* in the [two-torsor index test](../notes/2026-12-12-an-exact-index-formula-on-two-locally-soluble-genus-one-curves-and-counting-the-maximal-defects.md) matters. For general one-place period-index results see [Clark](https://arxiv.org/abs/math/0411413). The issue here is the prescribed multiple of the one-place torsor and its index over the field of that very multiple.

## A functional with a specified target

There is a canonical injection with the following image:
$$
       \lambda_e:A/nA\hookrightarrow B,\qquad
       \operatorname{im}\lambda_e
              =\operatorname{ann}_B(A_{\mathrm{div}}[n]).                 \tag{3}
$$
We give the construction to fix what is prescribed in (1). First, every $\xi\in A$ has an $n$th root $\eta_0$ in the Weil–Châtelet group. Its Kummer obstruction is in $\Sha^2(k,V)$, dual to $\Sha^1(k,V)$ by Poitou–Tate and the Weil pairing. A locally zero cocycle in the latter group vanishes on $G_{k(V)}$ by Chebotarev applied to primes split on $V$. Its inflated class is zero by the central scalar. Hence this obstruction vanishes.

At each place $\eta_{0,v}$ is killed by $n$, and only finitely many localizations are nonzero. Pair them with the local Kummer points of $s\in S_e$ by local Tate duality and sum:
$$
                \lambda_e(\xi)(s)=
                      \sum_v\langle \eta_{0,v},s_v\rangle_v.              \tag{4}
$$
It kills global points by reciprocity, so defines an element of $B$. Changing the chosen root by a global class killed by $n$ has zero effect. More explicitly, for tuples in the direct sum of the groups $H^1(k_v,E)[n]$, the kernel of this same sum of pairings with $S_e$ is exactly the image of $H^1(k,E)[n]$. This is the finite-module change of local conditions sequence by relaxing at any finite support of the tuple and using the self-duality of the point conditions, as in the proof of the one-place density theorem. See [Milne, Arithmetic Duality Theorems, I, Sections 4–5](https://math.stanford.edu/~conrad/BSDseminar/refs/MilneADT.pdf). Thus (4) vanishes exactly when we can subtract an $n$-torsion class matching all the localizations, leaving a root in $A$. This proves the injection.

For $s$ mapping to a divisible element of $A_e$, lift its image to $A[p^{b+e}]$ under multiplication by $p^b$, and take a Selmer lift at that level. The image of this lift at level $n$ differs from $s$ at most by a global point. Local point representatives at high level reduce to the low-level point representatives. Since $\eta_0$ is killed by $p^{b+e}$, reciprocity at high level gives zero in (4). This proves the image containment in (3). Finally write $A$ abstractly as a divisible group plus a finite group $A_f$. The two sides of the image assertion have equal order $|A_f/n A_f|=|A_f[n]|$. This proves (3) without assuming finiteness of $A$.

## One-place realization and exact frequency

At a marked split prime identify $H^1(k_\ell,E)[n]$ with $R^2$ using the dual to the point coordinates. The localization pairing gives a map $R^2\to B$, since the marked points vanish locally modulo $n$. For each $\xi$, condition (1) holds exactly when **a primitive vector** maps to $\lambda_e(\xi)$. In fact the difference between the tuple supported at $\ell$ and the localizations of $\eta_0$ then pairs trivially with the full $S_e$. It is realized by a global class killed by $n$, which can be added to $\eta_0$. Necessity follows by taking $\eta$ itself in (4).

By the full evaluation calculation in the one-place density theorem, the two images in $B$ are uniformly distributed as two independent elements when counted on the translation group over $M_e$. The property is invariant under changes of basis and arithmetic conjugation, so this gives the relative prime density as well. In particular it is at least $1/|B|$ by requiring a first coordinate to have the specified image on the translation group. For any two prescribed targets one can give both roots on the same prime with their local classes forming a basis, on a set of relative density at least $|B|^{-2}$ by specifying both coordinates. A longer finite list can therefore be handled in pairs on distinct primes. If a finite extension Galois over $k$ containing $M_e$ has relative degree prime to $p$, one can condition on complete splitting there without changing the computed relative laws. Indeed the translation extension is a $p$-extension over $M_e$ and the intersection is trivial over that base.

Here is the exact single-target answer. For $U\le B$ put $r(U)=\dim_{\mathbf F_p}U/pU$ and
$$
           g(U)=|U|^2\prod_{i=0}^{r(U)-1}(1-p^{i-2}) .
$$
This counts ordered generating pairs by reduction modulo $p$, with the empty product equal to one. For $w=\lambda_e(\xi)$ the density is
$$
     \frac{1}{|B|^2}
       \sum_{\substack{U\le B,\ w\in U\\
           r(U)\le1\ \mathrm{or}\ (r(U)=2,\ w\notin pU)}}g(U).          \tag{5}
$$
Indeed a surjection $R^2\to U$ with $r(U)=2$ is an isomorphism modulo $p$, so exactly $U-pU$ has primitive preimages. When $U$ is cyclic or zero the kernel contains a primitive vector by elementary row reduction. Any preimage can then be made primitive. This gives (5). In particular for $e=1$ and $s=\dim_{\mathbf F_p}A_1$ the two cases are
$$
       w=0:\quad\frac{1+(p+1)(p^s-1)}{p^{2s}},\qquad
       w\ne0:\quad\frac{(p^2-1)(p^s-p+1)}{p^{2s}} .
$$
The second count uses the line through $w$ and the two-planes containing it, each weighted by its number of generating pairs.

## The index after changing the base

The two descent conditions on the product of the torsors used in the two-torsor index formula remain sufficient here. The matrix calculation is geometric. The only subsequent obstruction is in $\operatorname{Br}(k)$ and vanishes away from $\ell$ because the product has local points there. Brauer reciprocity gives zero also at $\ell$. Thus the same formula applies to this pair even though the second torsor has a local obstruction. In its notation $d=p^b$, $m=p^e$ by the local order and (1), and $a=1$. This gives (2). The same one-place reciprocity argument on $T_\eta$ alone gives global index $p^{b+e}$.

For every eligible $\ell$ the chosen root therefore realizes a specified global class and a controlled period-index discrepancy. Its positive frequency can still be very small as $p$ varies. None of (1)–(5) supplies the strict horizontal lower bound of the zero-target test for infinitely many primes.
