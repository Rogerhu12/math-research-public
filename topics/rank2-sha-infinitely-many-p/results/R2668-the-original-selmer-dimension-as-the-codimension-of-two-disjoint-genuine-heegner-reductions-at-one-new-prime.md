# R2668 — The original Selmer dimension as the codimension of two disjoint genuine Heegner reductions at one new prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-original-selmer-dimension-as-the-codimension-of-two-disjoint-genuine-heegner-reductions-at-one-new-prime.md)。以下保留全部证明正文。

# The original Selmer dimension as the codimension of two disjoint genuine Heegner reductions at one new prime

Keep $K=\mathbf Q(\sqrt{-3})$ and $A,B,C$ with coefficients $225,2025,25$. Fix a sufficiently large study prime $p$. Let $L/K$ be a finite quotient of a simultaneously regular ring class extension as in [the integral two-source Pfaffian](../notes/2026-12-12-the-integral-pfaffian-of-the-two-source-point-quotient-on-arbitrary-simultaneously-regular-ring-class-groups.md), and write $G=\operatorname{Gal}(L/K)$, $\mathcal R=\mathcal O_K\otimes\mathbf Z_p$. Thus $B(L)\otimes\mathbf Z_p$ is free on the exchanged point over $\mathcal R[G]$. For every $h\ge1$ there is a positive-density supply of split rational primes $q$ with a choice of place $\mathfrak q$ such that
$$
  q\text{ splits in }L/K,\quad
  \operatorname{Fr}_{\mathfrak q}|B[p^h]=1,\quad
  \delta_q\in\mu_3-\{1\}.                                               \tag{1}
$$
At these primes the two half-fibers give simultaneous isomorphisms
$$
 B(L)/p^h \ \xrightarrow{\ \operatorname{red}\ }\!
           \bigoplus_{w\mid\mathfrak q}\widetilde B(k_w)/p^h,\qquad
 B(L)/p^h \ \xrightarrow{\ \operatorname{red}\ }\!
           \bigoplus_{w\mid\bar{\mathfrak q}}\widetilde B(k_w)/p^h.      \tag{2}
$$
Both are $\mathcal R[G]$-linear with the natural action on the reductions. Each residue field is $\mathbf F_q$. The new prime is exceptional for $B$; its residual roots on $A$ and $C$ are nontrivial cube roots.

Take in particular a single old simultaneously regular conductor, its chosen $G$ quotient, the raw numerator $U$ from $C$, and the raw exchanged generator $U'$ from $A$. Let $\Theta$ be their genuine point quotient. In the field $L'=L L_{\{q\}}$ take the two oppositely oriented **integral corrected numerators** $W^+,W^-$, subtracting the two different lower horizontal terms as in [the oriented norm formulas](../notes/2026-12-12-oriented-euler-norms-of-actual-companion-points-and-the-exact-ideal-of-the-two-opposite-traces.md), before any Euler-unit normalization. The joint image of the $\mathcal R[G]$-translates of these two points in the two residue half-fibers modulo $p^h$, using the unique extensions of the places from $L$ to $L'$, is isomorphic to
$$
             \bigl((\mathcal R/p^h)[G]\Theta\bigr)^{\oplus2}.            \tag{3}
$$
One point gives the first summand, the other the second. The corresponding two exchanged points span the entire pair of residue half-fibers. Here correction is required only at the new coordinate, the old quantities being the raw points.

For every sufficiently large $p$ let $d=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)$. One can choose the old conductor with cyclic quotient $|G|=p^n>d/2$ at any such prescribed depth, so that the residual measured image (3) has dimension exactly $2p^n-d$ on **each** CM coefficient component over its residue field. Its codimension in the full two-fiber reduction space equals the original $d$. This uses the genuine $A$ numerator on $B$, with the same $p$ in the old conductor, in the two new reductions and in the original Selmer group.

## Simultaneous specialization of the complete old lattice

Write $u=\sqrt[3]{3}$ and $F=L(K(u),B[p^h])$. This extension is abelian over $K$. We can prescribe trivial action on $L,B[p^h]$ and nontrivial action on $u$. For the latter two conditions use CM reciprocity and the Chinese remainder theorem as in [the split auxiliary determinant, §6](../notes/2026-12-11-a-split-auxiliary-determinant-and-the-integral-quotient-in-one-free-companion-module.md), now for $B$. The image on $B[p^h]$ over $K(u)$ is the full CM unit group: principal generators chosen congruent to one at the fixed CM conductor and at a modulus for $K(u)$ realize arbitrary unit residues at $p^h$. A lift acting nontrivially on $u$ can thus be adjusted to fix the torsion. The additional field $L$ is disjoint over $K$ from $K(u,B[p^h])$. Indeed inertia at the distinct private tame primes generates the full ring class $p$-product, hence also its quotient $G$. Every nontrivial subextension of $L/K$ is ramified at one of them, whereas $K(u,B[p^h])$ is unramified there.

Choose the $|G|$ translates of a prime-to-$p$ multiple of $U'$ as an $\mathcal R/p^h$-basis for $B(L)/p^h$. Let $D$ be this basis. The simultaneous Kummer values on $D$ of $\operatorname{Gal}(\bar K/F)$ attain all of $B[p^h]^{|G|}$. Here is the integral argument. The group $\operatorname{Gal}(F/L)$ is abelian and contains a scalar acting as $2$ on $B[p]$ and fixing $K(u)$. The scalar lemma gives $H^1(F/L,B[p])=0$. Restriction to $F$ therefore detects every nonzero class of $B(L)/p$ through Kummer. The residual Kummer image in $\operatorname{Hom}_{\mathcal R/p}(B(L)/p,B[p])$ is stable under the full group $(\mathcal R/p)^\times$ acting on its values. This follows by conjugating by $\operatorname{Gal}(F/L)$, which fixes the basis points. At an inert $p$ it is a vector subspace over the quadratic residue field. At a split $p$ the two component subspaces separate by independent unit scalars. If the image were a proper subspace on one component, there would be a nonzero old vector on that component annihilated by every Kummer homomorphism, contrary to the restriction injection. This proves residual surjectivity, including with this fixed $F$ containing the full depth-$h$ torsion. Reducing the depth-$h$ Kummer values by $[p^{h-1}]$ gives exactly these residual values. On the subgroup over $F$ they are homomorphisms into the constant torsion. An additive subgroup of the finite free $\mathbf Z/p^h$-module of values surjecting modulo $p$ is the whole module, by Nakayama. This proves the claimed depth-$h$ freedom.

Start with a lift of the above automorphism of $F/K$. It fixes all basis points and acts trivially on $B[p^h]$. Multiplying the lift by the subgroup over $F$ therefore allows arbitrary simultaneous Kummer evaluations on the basis. Prescribe a generator of $B[p^h]$ as rank-one $\mathcal R/p^h$-module at one chosen basis vector, and zero at every other. Apply Chebotarev in the finite normal closure of the division fields and the fields just prescribed. The choices can be realized at a degree-one place of $K$ over a split rational $q$, with the specified lift up to the choice of the place in the normal extension; such rational primes have positive density for fixed data.

At one chosen place of $L$ above $\mathfrak q$, the Kummer identification on the residue curve sends $\widetilde B(\mathbf F_q)/p^h$ isomorphically to $B[p^h]$ by Frobenius evaluation. Indeed the residue Frobenius acts trivially on $B[p^h]$, and $H^1(\mathbf F_q,\widetilde B)=0$. This agrees with reduction of good-reduction Kummer coordinates. Galois translation now gives the translated coordinate projection at every other place above $\mathfrak q$. On the target a translate may act on torsion by a CM unit, which preserves invertibility. The combined matrix is thus a permutation of the diagonal matrix of unit coordinate identifications, proving the first isomorphism in (2). Complex conjugation acts bijectively on the complete point lattice and on the two residue half-fibers, carrying the first reduction map to the second. It is semilinear on CM coefficients and inverts the labels of $G$; this still implies that the second reduction map is bijective. The individual reduction maps themselves commute with the coefficient action and the natural Galois action.

## Integral horizontal reduction at the exceptional new prime

Put $m=p^{v_p(q-1)}$, $a=(q-1)/m$. The $q$ factor in $L'/L$ is totally ramified at each place above $q$ and the residue fields remain unchanged. Use the marked place $\mathfrak q$ in the compatible CM embedding and let $t_C=\delta_q\rho_q$, $t_A=\bar\delta_q\rho_q$ be the two connected-branch operators on their respective source points in $B$. Here $\rho_q=1$ on $L$ by (1). Denote by $U^D_\mathrm{new}$ the raw point at the enlarged level and by $U^D_\mathrm{old}$ its raw lower-level counterpart, for $D=C,A$. The following equalities of reductions hold, after clearing the same old denominators:
$$
 \begin{split}
 \operatorname{red}_{w} U^D_\mathrm{new}
        &=a t_D^{-1}\operatorname{red}_w U^D_\mathrm{old}
                                      &&(w\mid\mathfrak q),\\
 \operatorname{red}_{w} U^D_\mathrm{new}
        &=a t_D\operatorname{red}_w U^D_\mathrm{old}
                                      &&(w\mid\bar{\mathfrak q}).          \tag{4}
 \end{split}
$$
These identities use the geometric specialization of a downward line, not cancellation of $m$ on a residue group. In the good ordinary reduction of a $q$-maximal CM source, the connected horizontal line is the unique generic $q$-line whose specialization is connected. The other horizontal line and every one of the $q-1$ descending lines specialize to the same étale subgroup. The quotient and the isogeny transport of the old prime-to-$q$ level therefore specialize to the same marked quotient for every descending line. This is the horizontal reduction argument of the split auxiliary determinant, §1, formula (5). At the chosen CM place the connected horizontal ideal is the one labeled by arithmetic Frobenius, with the old isomorphism transported to $B$. More explicitly on $B$ the arithmetic Frobenius acts as $\delta_q f_q$: after multiplication by $\delta_q$ this gives $f_{C,q}$, and after multiplication by $\bar\delta_q$ it gives $f_q=f_{A,q}$. These are the two connected-branch characters in (4) of the oriented norm formulas. Hence the other horizontal branch carries $t_D^{-1}$, giving the first line of (4). At the conjugate CM place the connected and étale labels interchange. The prime-to-$p$ angular trace at $q$ consists of $a$ descending lines. Old sums, old quotient traces, and each old translate commute with specialization, giving (4) simultaneously at every place. This proof applies even though $B[p^h]$ is fully visible in the residue curve.

The two corrected points for source $D$ are $W_D^+=U^D_\mathrm{new}-a t_D U^D_\mathrm{old}$ and $W_D^-=U^D_\mathrm{new}-a t_D^{-1}U^D_\mathrm{old}$. In the ordered pair of half-fibers, (4) gives
$$
 \begin{split}
  \operatorname{red}(W_D^+)&=
       \left(a(t_D^{-1}-t_D)\operatorname{red}_{\mathfrak q}U^D_\mathrm{old},\,0\right),\\
  \operatorname{red}(W_D^-)&=
       \left(0,\,a(t_D-t_D^{-1})\operatorname{red}_{\bar{\mathfrak q}}U^D_\mathrm{old}\right).
                                                                         \tag{5}
 \end{split}
$$
The coefficient is a unit at $p$: $a$ is a $p$-unit and $t_D$ is a nontrivial cubic root, so the norm of $t_D-t_D^{-1}$ is three. Equations (2) and (5), applied to the old full free basis $U'$ and its actual multiple $U=\Theta U'$, prove (3) and the assertion about the exchanged points. All reductions are of points with the fixed old denominators allowed. The Euler-root inverses used on simultaneously regular supports are unnecessary at this new prime.

## Exact codimension

The alternating first-obstruction construction in the integral two-source Pfaffian permits a single old regular $q_0$ with any indicated depth $n$ and invertible residual linear obstruction. Its residual Frobenius on $A[p]$ can be $-1$, so $B,C$ are simultaneously regular there too. On the old cyclic quotient $G=C_{p^n}$, write $k$ for the residue field of one CM component and $X=\sigma-1$. When $p^n>d/2$, the residual $\Theta$ has order exactly $d/2$ in $k[X]/X^{p^n}$ by (2) of that result. Its ideal thus has dimension $p^n-d/2$. Formula (3) gives the asserted two-fiber dimension and codimension. For a short prime-order old conductor from [the unsquared short-conductor calculation](../notes/2026-12-12-the-unsquared-selmer-pfaffian-in-the-actual-two-source-heegner-point-lattice-at-short-split-conductors.md), with $m_s=v_{\zeta_p-1}\Theta(\chi)<p-1$, the same argument yields dimension $2p-2m_s$: reduction in the cyclic group ring has first nonzero degree $m_s$ since $p$ has valuation $p-1$ at $\zeta_p-1$ and the augmentation of $\Theta$ vanishes. In particular if $p>s^{2/3+\epsilon}$ in the specified short family, this dimension is at least $p+1$.

For fixed $p,h$ the new prime can also be required to avoid any prescribed finite list. The localizations (2) and the two genuine branches (5) convert the original unknown dimension into a measured codimension while preserving the numerator's entire old multiplication ideal at depth $h$. A proof that this codimension is two along infinitely many $p$ would give the desired global upper bound.
