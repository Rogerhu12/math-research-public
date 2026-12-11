# Simultaneous ordinary class quotients of arbitrarily large prescribed rank on the entire original torsion tower

Use [the fixed auxiliary levels](R2119-uniform-complete-splitting-from-one-coefficient-prime-at-any-fixed-auxiliary-level.md). For any preassigned finite list $\mathcal R$ of primes $r\ge17$, take every newform orbit on each $X_0(r)$ and every coefficient place $\lambda\mid p$ on each orbit. The list is fixed before taking the original exceptional prime $p$ sufficiently large. Write
$$
      \Gamma_r=\mathbf Z_p[\mathbf P(E[r])]/\mathbf Z_p\mathbf1,
   \qquad T_\lambda=T_\lambda A_f,\qquad
      V_{\lambda,n}=T_\lambda/p^n T_\lambda .
$$
Use $V_{\lambda,0}=0$. At these large $p$ the completed coefficient rings $O_\lambda$ are unramified, and $T_\lambda$ is free of rank two over $O_\lambda$. In the $\lambda$-part of $A_f(L_r)\otimes\mathbf Z_p$ define
$$
        t_\lambda=\max\{t\ge0:\ B_{f,i,\lambda}\in
                                p^t(A_f(L_r)\otimes\mathbf Z_p)_\lambda\}.
$$
The exponent is finite by nontorsion and the rational coefficient field action, and independent of the label. Indeed a nonzero vector in the rational Mordell–Weil space over $M_f$ stays nonzero in every completion.

**Theorem.** There is a Galois field $F_0/\mathbf Q$ of bounded degree and finite Galois-stable sets $\mathcal P_f\subset A_f(F_0)$ of bounded size, all chosen using only the auxiliary list and $p$. The bounds depend only on that fixed list. With
$$
       F=F_0\prod_{r\in\mathcal R}L_r,\qquad
       W_{n,a}=F\big(E[a],\,A_f[p^n],\,p^{-n}\mathcal P_f:
                                     \text{all selected } f\big)
$$
there are equivariant surjections for every $n,a\ge1$
$$
\begin{split}
 \mathrm{Cl}(W_{n,a})/\langle[\mathfrak p]:\mathfrak p\mid p\rangle
     &\twoheadrightarrow\bigoplus_{r,f,\lambda}
                           V_{\lambda,n}\otimes_{\mathbf Z_p}\Gamma_r^\vee,\\
 \mathrm{Cl}(W_{n,a})/
       \langle[\mathfrak q]:\mathfrak q\mid p\operatorname{den}J\rangle
     &\twoheadrightarrow\bigoplus_{r,f,\lambda}
                    V_{\lambda,(n-t_\lambda)^+}
                                         \otimes_{\mathbf Z_p}\Gamma_r^\vee .
\end{split}                                                        \tag{1}
$$
They are compatible with norms as $n$ increases and $a$ increases by divisibility. On any chain exhausting all original torsion, the norm inverse limit of the $p$-primary groups on the second left side therefore has a quotient of $\mathbf Z_p$-rank
$$
             \boxed{\displaystyle
               \sum_{r\in\mathcal R}2r\,g(X_0(r)) .}                \tag{2}
$$
This rank can exceed any prescribed constant. Every summand with $t_\lambda>0$ instead of a full first layer on the second line imposes the uniform complete splitting assertion for that $\lambda$ in the fixed auxiliary level result. The threshold for $p$ in this theorem depends on the list. In particular it does not take an unbounded list at one fixed $p$.

## 1. Local preselection for a higher-dimensional target

We give the new details needed beyond [the two elliptic towers](R2119-a-simultaneous-rank-72-ordinary-quotient-through-every-original-division-layer-and-all-fixed-target-depths.md). For each $r$ work initially with a separate auxiliary field $F_{0,r}$. As in [the elliptic local preselection, §1](R2119-ordinary-class-quotients-of-dimensions-34-and-38-over-a-preselected-extension-when-fixed-non-cm-division-fails.md), take a bounded-degree solvable Galois field with a completion $K$ containing all local fields of degree at most $r(r^2-1)$ over $\mathbf Q_p$. This choice depends only on $r,p$. We explain how to select enough global points without introducing a $\mathrm{PSL}_2(\mathbf F_r)$ quotient.

Put $Y=X_0(r)$, of genus $h$. At $p$ choose generators of $J_Y(K)/p$, of number at most $h[K:\mathbf Q_p]+2h$ by the formal group and torsion bound. By Riemann–Roch and the rational cusp, representatives are classes of effective divisors of degree $h$ minus $h$ times the cusp. They can be chosen with support off any fixed finite set: one may use degree $2h+1$ instead if necessary, since all line bundles in that degree are base-point free. Fix also a nonconstant map $Y\to\mathbf P^1$ of degree $d\le h+1<r$ by Riemann–Roch at the rational cusp and the genus formula $h\le(r+1)/12$. Use degree $2h+1$ representatives supported away from the branch fibers of this map.

For each original effective divisor take its orbit over $K$ one closed point at a time, and approximate by a full orbit over $K$ with the same residue degrees, so that the sums still lie in $J_Y(K)$. A support point has coordinate in some extension $K'/K$ of degree $a\le 2h+1$. We may take $K'$ to be its actual field of definition. Approximate the coordinate by an element of $K'$ generating $K'$ over $K$ and sufficiently close to keep the lifted point in the chosen étale chart. Such elements are dense since there are only finitely many proper intermediate fields. Take its $a$ conjugates over $K$ and the corresponding conjugate lifts. To realize this over the initial global field, approximate the coefficients of the minimal polynomial by global coefficients, preserving the local irreducible orbit by Hensel and Krasner. The roots remain in the original local field and give the desired conjugate approximations. Adjoin the roots of the global polynomial and then the lifts and take Galois closure. The coordinate and lift polynomial degrees $a\le2h+1$ and $d\le h+1$ are strictly less than $r$. Thus the normal extension above the initial solvable Galois field still has degree prime to $r$, by adjoining first all conjugate splitting fields of the degree-$a$ coordinate polynomials and then those of all lifted fibers. All sums representing the new generators belong locally to $J_Y(K)$ itself and give the originally prescribed classes modulo $p$, by openness of $pJ_Y(K)$. Call the resulting bounded-degree Galois field $F_{0,r}$. No composition factor of its group is $\mathrm{PSL}_2(\mathbf F_r)$, since its order above the solvable base is prime to $r$. They generate there modulo every $p^n$ by iteration.

For each $f$ take the images of these sums under the quotient $J_Y\to A_f$ and all conjugates as $\mathcal P_f$. They generate the image from $A_f(K)$ modulo $p^n$ for every $n$, since a fixed morphism in the opposite direction composes to a nonzero integer by complete reducibility, and $p$ is large. This holds at every place by conjugation. Put $F_0$ equal to the compositum of all $F_{0,r}$.

## 2. The joint coefficient groups

We recall the exact large-image input. By [Loeffler, *Images of adelic Galois representations for modular forms*, Theorem 3.4.2](https://arxiv.org/pdf/1411.1789#page=10), the finitely many forms here have joint open adelic image in the product with common cyclotomic determinant. Indeed none has CM by Steinberg inertia at its level prime. No pair of different orbits, including the possibility of a nontrivial inner twist on one orbit, can be related by a Dirichlet twist. The trivial nebentypes force a quadratic twist. Different prime levels have distinct places of nontrivial unipotent inertia, which is unchanged in this respect by twisting. At a common level any ramified twist is excluded by the unramified or Steinberg semisimplified inertia, checking with an auxiliary Tate prime different from the place in question. This verifies the no-twist hypothesis, so the coefficient algebras in the theorem are split over the full coefficient fields. In particular for sufficiently large $p$ the image contains
$$
                      \prod_{r,f,\lambda}\mathrm{SL}_2(O_\lambda).
$$
This remains true over $F$ of bounded degree: the image there is a normal subgroup of bounded index and no factor has a nontrivial quotient of that bounded size for large $p$. The integral lattices are the modular ones at all sufficiently large primes, or equivalently the standard lattice of each full special linear factor is unique up to homothety.

Put $K_\infty=F(A_f[p^\infty]:f)$ and $T=F(E_{\rm tors})$. Exactly as for the two elliptic towers,
$$
                      K_\infty\cap T=F(\mu_{p^\infty}).             \tag{3}
$$
Indeed each special linear factor is perfect and every nontrivial finite quotient contains the simple composition factor $\mathrm{PSL}_2(O_\lambda/\lambda)$. The original torsion tower has no such factor: its residual $p$-image is solvable, and subgroups of residual images at $\ell\ne p$ have nonabelian simple factors only $A_5$ or $\mathrm{PSL}_2(\mathbf F_\ell)$. For large $p$ these cannot equal $\mathrm{PSL}_2(\mathbf F_{p^{f_\lambda}})$, also by the orders. Higher kernels are pro-groups of the respective residual characteristics. The fixed field of the special linear factors is the common determinant field, which is in $T$.

## 3. Saturation and the ordinary quotients

In the $\lambda$-completion over $L_r$ write $D_{i,\lambda}=p^{-t_\lambda}B_{f,i,\lambda}$. Its reductions modulo $p^n$ are ordinary Kummer inputs by viewing this direct summand in the full completion. Over $F_{0,r}L_r$ their reductions modulo $p$ span the full $\Gamma_r/p$ after extension of scalars to $k_\lambda=O_\lambda/p$. To see this, the label group over $F_{0,r}$ contains $\mathrm{PSL}_2(\mathbf F_r)$ by the composition-factor property in §1. This subgroup acts doubly transitively and the augmentation is absolutely irreducible in the indicated characteristics. Nonvanishing persists by trace since all field degrees used here are bounded.

In this same $\lambda$-completion over $F_{0,r}L_r$, saturate the $O_\lambda$-span of $\mathcal P_f$ by taking its span over the fraction field and intersecting with the lattice. This saturated module is fixed over $F_{0,r}$, so its reductions have zero intersection with the primitive augmentation. The combined direct summand stays a direct summand on extending scalars of the point field to $F$, since normalized trace splits the inclusion at $p$. This last step allows the other auxiliary fields to have arbitrary intersections with $L_r$. No global disjointness of all the fields $F_{0,r}$ is needed.

On bases over $O_\lambda$ of these direct summands use Kummer translation over $K_\infty$. At the first layer restriction is injective by the separate central $-I$ on each coefficient factor. The translation image on the chosen basis is the full sum of copies of $k_\lambda^2$: the $\mathbf F_p$-algebra generated by $\mathrm{SL}_2(k_\lambda)$ is the full matrix algebra over $k_\lambda$, by elementary unipotents with arbitrary entries. A proper stable subspace would contradict the independence over $k_\lambda$. Separate signs give the full product across coefficient places. Nakayama over $\mathbf Z_p$ then gives the entire product of the corresponding Tate modules. This argument uses completed points only via their compatible finite Kummer classes. The resulting extension over $K_\infty$ has trivial intersection with $K_\infty T$ over $K_\infty$ by (3) and the separate signs, exactly as in §3 of the two elliptic towers. Thus after adjoining every auxiliary division and any original division layer, every primitive translation survives independently.

At each place above $p$ the selected sets generate the images of the original completions modulo every $p^n$ by §1. This includes the finite classes of all the completed primitive inputs, since they already come from $L_r$. All local division points required are therefore in the completions of $W_{n,a}$ after adjoining the target torsion. Away from $p$, at a fixed bad prime of $A_f$ the component group orders after passage to $L_r$ are bounded, since there are only finitely many local extensions of bounded degree at each fixed prime. Thus for large $p$ all $p$-power divisions are unramified there by surjectivity over the maximal unramified extension on the connected special group and on the formal kernel. Good places away from $p$ give the same conclusion by finite étaleness. At true poles the original $B_{f,i}$ have prime-to-$p$ torsion reduction, giving local divisibility to all depths. The translations of their primitive inputs there are consequently killed by $p^{t_\lambda}$. These facts pass to the indicated base extensions and give (1) by ordinary reciprocity.

Finally the norm maps correspond to restriction and Kummer reduction, and every finite segment of compatible quotient data lifts from its highest level, hence all data lift by compactness. Each fixed depth shift disappears in the inverse limit. The sum of the $\mathbf Z_p$-ranks is (2), using $\sum_{\lambda\mid p}[O_\lambda:\mathbf Z_p]=[M_f:\mathbf Q]$ and $\sum_f[M_f:\mathbf Q]=g(X_0(r))$.
