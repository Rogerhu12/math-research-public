# R2888 — Independent Poincaré centers for simultaneous angular shifts of actual original CM points over the fixed old field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-independent-poincare-centers-for-simultaneous-angular-shifts-of-actual-original-cm-points-over-the-fixed-old-field.md)。以下保留全部证明正文。

# Independent Poincaré centers for simultaneous angular shifts of actual original CM points over the fixed old field

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and use the point families of [the complete regular angular module](../notes/2026-12-12-complete-regular-original-point-modules-from-exact-split-hecke-differences-with-prescribed-nonzero-cm-trace-ends.md). Fix the old number field $H/K$, $r$ independent CM differences $D_i$, and $s$ other independent old rows $R_a$ in $A(H)$. The latter may include the actual original pair $P_2,\sqrt{-3}P_1$. For any finite product of sufficiently large-$\ell$ regular split angular groups, let $F/H$ be its abelian extension, $G=\operatorname{Gal}(F/H)$ its odd-order $\ell$-group, and let $Z_i\in A(F)$ be the genuine differences with
$$
             \operatorname{Tr}_{F/H}Z_i=u D_i,\qquad
             u=\prod_{q}(a_q(A)-2)\in\mathbf Z_\ell^\times .
$$
The $r|G|$ actual points $Z_{i,g}=gZ_i$, together with the $R_a$, have the full joint $(T_\ell A)^{r|G|+s}$ Kummer image over $F(A[\ell^\infty])$. This note computes the complete list of independent central translations for the Poincaré points respecting a common angular marking. They descend to $H$. In particular one can use a genuine third CM point, hold fixed the mixed and diagonal readings coming from the independent trace ends, and still vary the remaining shifted central readings.

## The points and their fields

Write $B=\operatorname{Res}_{F/H}A_F$. Equip it with the product principal polarization, defined over $H$ by permutation descent. Its normalized Poincaré bundle over $F$ is the tensor product of the corresponding normalized bundles in all $G$-factors. Write $\widetilde Z_i\in B(H)$ for the point corresponding to $Z_i\in A(F)$ and $\Delta R_a$ for the diagonal image of an old point. Each $t\in G$ acts on $B$ over $H$. A pair $(X,Y)$ of rational points on $A$ or $B$ means here the following actual construction. Use the polarization to form the extension by $\mathbf G_m$ classified by $Y$, and choose an $H$-rational point above $X$. Its existence follows from $H^1(H,\mathbf G_m)=0$. Fixed choices of lifts are allowed.

Take the following list.
* For $a\le b$ use $(R_a,R_b)$ on the original $A$.
* For each $a,i$ use $(\Delta R_a,\widetilde Z_i)$ on $B$.
* For $i<j$ and every $t\in G$ use $(\widetilde Z_i,t\widetilde Z_j)$ on $B$.
* For each $i$ use $(\widetilde Z_i,t\widetilde Z_i)$ with one $t$ per class under $t\leftrightarrow t^{-1}$, including $1$.

The number of independent integral central directions supplied by these points is exactly
$$
                   \frac{s(s+1)+2sr+r^2|G|+r}{2}.                    \tag{1}
$$
More precisely take the fields of the $\ell$-power torsion of the indicated extensions and of all compatible divisions of their chosen lifts. Over $F(A[\ell^\infty])$, further fix all elliptic Kummer coordinates of the $R_a,Z_{i,g}$. The central group of the resulting joint extension of this latter field is the full product of (1) copies of $\mathbf Z_\ell(1)$. All of it is already obtained by commutators at the previous stage. No choice of extra scalar multiples in the chosen lifts influences this commutator assertion.

## Calculation before and after simultaneous marking

Recall the Poincaré commutator formula. For an elliptic pair $(X,Y)$ with translation coordinates $(u_X,u_Y)$ and $(v_X,v_Y)$, the commutator over the torsion field on its central Tate line, with one common sign convention, is
$$
                         e(u_X,v_Y)-e(v_X,u_Y).                       \tag{2}
$$
Here the Weil pairing is in additive notation. One derivation is to use coordinates on a division of the extension by $Y$: changing the elliptic division of $X$ by $t$ changes a lift by the character of $t$ evaluated against the change of the dual division of $Y$. Interchanging two translations subtracts the two cross terms. The polarization supplies the ordinary Weil pairing. This is the group law on the unipotent radical of the Poincaré 1-motive; see also [the full-product central calculation](../notes/2026-12-12-deleting-even-one-fixed-orbit-makes-the-split-product-uniform-independently-of-the-complete-usual-primary.md), section on the full-product coordinate. Over the field of the elliptic torsion, all indicated elliptic divisions and their duals, each remaining lift has at most one $\mathbf Z_\ell(1)$ coordinate, by the exact sequence of its semiabelian extension. The Poincaré bundle of $B$ uses the sum of the pairings in its factors, with no division by $|G|$.

For $i,j$ and offset $t$ formula (2) is therefore
$$
 C_{ij,t}(u,v)=\sum_{g\in G}
    \big(e(u_{i,g},v_{j,gt})-e(v_{i,g},u_{j,gt})\big).               \tag{3}
$$
For one old input remove the $g$ index on that input. For two old inputs use (2) directly on $A$, avoiding any multiple from a diagonal repetition. Because the elliptic Kummer translations are jointly full one may choose $u,v$ supported on any two individual entries of the entire old and moving list, with Weil pairing any desired $\ell$-adic unit. In (3), for $i<j$ the choices $(i,g_0),(j,g_0t)$ affect only the indicated type pair and offset. For $i=j,t\ne1$, the same supports affect the two inverse expressions, which are identical since $e$ is alternating. Only one is in the list; odd $|G|$ ensures $t\ne t^{-1}$. At $t=1$ and identical point types the coefficient is $2$, a unit since $\ell$ is odd. Old-new and old-old directions are isolated by the corresponding supports, also with the unit $2$ on the diagonal. Thus each single standard integral axis is supplied by commutators, and their closed subgroup is the full indicated product. Conversely there is at most one Tate line per chosen lift. Counting $s(s+1)/2$, $sr$, $r(r-1)|G|/2$ and $r(|G|+1)/2$ gives (1).

The central form for two trace points on $A$ satisfies the exact identity
$$
          C_{\operatorname{Tr}Z_i,\operatorname{Tr}Z_j}
                            =\sum_{t\in G} C_{ij,t}.                  \tag{4}
$$
Indeed the independent sum over $g,h\in G$ decomposes uniquely into simultaneous pairs $(g,gt)$. When $i=j$ the term $t=1$ appears once and each other inverse pair appears twice. With one old input the mixed form similarly equals the one on $A$ with the trace in the other input. At the fixed ends these are the forms for $uD_i,uD_j$ or $R_a,uD_i$. These statements refer to the commutator forms, so do not assume equality of arbitrarily selected scalar representatives in different fibers of Poincaré bundles.

For example if $i<j$ and $|G|>1$, after fixing the trace-end central reading one still has a direct summand of rank $|G|-1$ of relative offset translations for this pair, the kernel of the unit-coefficient sum in (4). At $i=j$ the analogous rank is $(|G|-1)/2$. The old mixed readings and the genuine original central reading of $(P_2,\sqrt{-3}P_1)$ can be held fixed throughout. Conversely the latter can be varied while all the new shifted and trace-end commutator readings are fixed. This independence holds even though the old rational points, all moving points, and their fixed trace ends lie on the same original elliptic curve.

## Finite tests at another regular prime

At any finite precision $\ell^h$ all these central variations can be realized on genuine prime reductions by Chebotarev. Choose a degree-one prime of $H$ splitting in $F$, with arithmetic Frobenius $-1$ on $A[\ell^h]$. One may fix more lower elliptic division coordinates by choosing a lift; a compatible choice is meant when these are specified. Such a torsion prescription exists because $F/K$ is unramified at $\ell$ and its CM Cartan contains all local units there. It fixes $\mu_{\ell^h}$ and makes Frobenius minus one invertible on the elliptic torsion. We may split the fixed original cubic-isomorphism fields first, ensuring companion regularity too. For any one lift of its lower Frobenius, multiplying it by the central subgroup supplies all independent residues of (1) without changing the lower data. The finite fields may be taken inside a normal closure, with a chosen place realizing the representation; Chebotarev gives positive density for each finite prescription.

The central readings here are measurable on the indicated actual lifts. At such a split good place, $B$ is a product of copies of $A$ over the residue field. Multiplying a reduced lift by $\#A(\mathbf F_t)$ puts it in the torus of its extension, and that integer is an $\ell$-adic unit. Equivalently the inclusion of torus torsion gives the quotient by Frobenius minus one on the semiabelian $\ell^h$-torsion, since that map is invertible on the abelian part. A central translation changes the resulting finite Kummer reading by its chosen scalar (up to the common orientation or the invertible normalizing factor). The point construction thus supplies independent nonabelian directions on a common fixed number field before choosing the testing prime. Equation (4) also shows precisely what the independent, unmarked total trace remembers. It does not identify any single relative offset with the original primary-detecting coefficient.
