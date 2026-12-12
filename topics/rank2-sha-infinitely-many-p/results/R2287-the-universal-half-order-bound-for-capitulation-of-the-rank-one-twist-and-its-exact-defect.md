# R2287 — The universal half-order bound for capitulation of the rank-one twist and its exact defect

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-universal-half-order-bound-for-capitulation-of-the-rank-one-twist-and-its-exact-defect.md)。以下保留全部证明正文。

# The universal half-order bound for capitulation of the rank-one twist and its exact defect

Let $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, $E^-$ the twist by $F$, and $p$ sufficiently large split in $F$ and $\mathbf Q(\sqrt{-3})$. Put $\delta=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. Take **any** full-spectrum acyclic split cyclic ring class field of degree $p^B$ over $F$ in the [square index formula](../notes/2026-12-12-a-square-index-formula-and-sharp-growth-for-the-finite-twist-primary-in-every-full-reflection-field.md). Let $C_m$ be its degree-$p^m$ subfield over $F$, $L_m$ the field fixed by one compatible reflection and
$$
  Z_m=\Sha(E^-/L_m)[p^\infty],\qquad
  K_{m,j}=\ker(Z_m\longrightarrow Z_j)\quad(1\le m<j\le B).
$$
Use $\ell$ for $\mathbf Z_p$-length. These are entire finite usual primary groups and their restriction kernels. No residual pivot or initial Pfaffian basis is assumed.

**Theorem.** Every $Z_m$ has a subquotient isomorphic to $(\mathbf Z/p^m)^\delta$. For all the indicated pairs of depths,
$$
                 \boxed{\quad\ell Z_m-2\ell K_{m,j}\ge\delta m.\quad} \tag{1}
$$
For **every fixed** $m\ge1$ the minimum over the fields and all $j>m$ equals $\delta m$. Consequently each of the following conditions at $p$ is equivalent to finiteness of the original usual primary.

* In one full cyclic tower, $|K_{m,j}|^2=|Z_m|$ at some two levels. One can require $m=1$.
* In one full cyclic tower, $|Z_m|<p^{2m}|K_{m,j}|^2$ at some two levels.
* For one full cyclic field, $\exp Z_m<p^m$.

The first condition says the entire finite group of the twist at the lower level has a restriction kernel of square-root order. It does not prescribe a second-order matrix for the field. We prove the bound by isolating the portion of a single module on which restriction can have any kernel.

## Removing the odd parameter without dividing by a pivot

Set $z=(\sigma-\sigma^{-1})/2$, $t=z^2$, $\mathcal O=\mathbf Z_p[[t]]$, $\nu_m$ the symmetric norm of length $p^m$, and $\mathcal O_m=\mathcal O/(\nu_m)$. Use a compatible formal lift at the top of the [alternating graph](../notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md) with the positive and mixed blocks $A(t),z b(t)$. The constant $A(0)$ has integral radical rank $\delta+2$ and size $d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$. Consider the single alternating matrix over $\mathcal O$
$$
                 H=\begin{pmatrix}A(t)&b(t)\\-b(t)^{\rm t}&0\end{pmatrix},
                     \qquad M=\operatorname{coker}H .                \tag{2}
$$
In the negative sign of the full graph the positive coordinates are $z$ times $\mathcal O_m$ and the last is $\mathcal O/(t\nu_m)$. The last source coordinate acts only through its projection to $\mathcal O_m$. The last target coordinate in the image always lies in $t\mathcal O/(t\nu_m)$, leaving a free scalar quotient. Using $t$ to identify this submodule with $\mathcal O_m$, and removing $z$ on the first coordinates, gives exactly (2) on copies of $\mathcal O_m$. Thus
$$
                     Z_m=(M/\nu_m M)_{\mathbf Z_p\text{-tors}}.       \tag{3}
$$
The identification on torsion is canonical from the inclusion of the smaller target, since the discarded quotient is free. Restriction acts by multiplication by $\nu_j/\nu_m$, and corestriction by projection. Indeed these descriptions on finite graph kernels commute with the cokernel boundary $y\mapsto H\tilde y/p^a$ at coefficient precision $p^a$ in the original signed presentation. The negative compact kernel consists of points by fullness. This gives the maps on the usual group as in the [minimal tower computation](../notes/2026-12-12-all-elementary-divisors-and-capitulation-maps-of-the-finite-twist-in-the-minimal-cyclic-towers.md). Removing the common parameters on targets commutes with both maps.

The specializations of $H$ at all roots of $\nu_B$ have nullity one by fullness: at nontrivial characters $z$ is invertible over the coefficient field. Hence $M$ has rank one over $\mathcal O$ and is free of rank one locally at every height-one prime dividing $\nu_B$. For the latter assertion a maximal nonzero minor of size $d$ is a unit there, and the determinant of the odd alternating matrix vanishes identically.

## Two finite terms of equal length

Take the signed Pfaffian vector of $H$ and remove its greatest common divisor in the factorial ring $\mathcal O$, obtaining a column $g$. Let $J$ be the ideal of its entries and $W=\mathcal O/J$. Then $W$ is finite, since no height-one prime contains $J$. The case $J=\mathcal O$ is allowed. The full kernel over $\mathcal O$ equals $\mathcal O g$, by rank one and coprimality in codimension one. The map $g^{\rm t}$ gives an exact sequence
$$
                     0\longrightarrow D\longrightarrow M
                              \longrightarrow J\longrightarrow0,
$$
where $D$ is the $\mathcal O$-torsion of $M$. Write $D_f$ for its maximal finite submodule and $D'=D/D_f$. The following two assertions will be used:
$$
 \begin{gathered}
  \nu_m\text{ acts injectively on }D',\qquad
             \ell(D_f/\nu_m D_f)=\ell W[\nu_m].                     \tag{4}
 \end{gathered}
$$
The kernel of $\nu_m$ on $D'$ has finite length by the local freeness above and is zero since $D'$ has no nonzero finite submodule. For the length assertion use the resolution
$$
   0\longrightarrow\mathcal O\xrightarrow{g}\mathcal O^{d+1}
     \xrightarrow{H}\mathcal O^{d+1}\longrightarrow M\longrightarrow0.
$$
It gives $\operatorname{Ext}^2_{\mathcal O}(M,\mathcal O)=W$. This Ext group identifies with $\operatorname{Ext}^2_{\mathcal O}(D_f,\mathcal O)$. In detail, $M/D_f$ has no finite submodule and hence has a nonzerodivisor in the maximal ideal by avoidance of associated primes, unless it is zero. Multiplication by this element is surjective on its second Ext by the long exact sequence and vanishing of third Ext over the regular local ring of dimension two. Nakayama gives vanishing of the second Ext. This proves the identification. On finite length modules the second Ext into $\mathcal O$ is an exact contravariant length-preserving functor, by the Koszul resolution of the residue field on $p,t$ and induction on length. Applying it to the cokernel of $\nu_m$ on $D_f$ gives the second equality of (4).

Since $\nu_m$ is injective on $J$, specialization gives
$$
    0\longrightarrow D/\nu_m D\longrightarrow M/\nu_m M
                       \longrightarrow J/\nu_m J\longrightarrow0 .
$$
The first module is finite by local freeness along the norm factors. The torsion in the last module is exactly $W[\nu_m]$ by tensoring $0\to J\to\mathcal O\to W\to0$ with $\mathcal O_m$ and using that $\mathcal O_m$ is $\mathbf Z_p$-free. With (4) we get
$$
                  \ell Z_m=2\ell(D_f/\nu_mD_f)
                                       +\ell(D'/\nu_mD').           \tag{5}
$$

## Restriction and the free quotient at zero

Multiplication by $\rho=\nu_j/\nu_m$ induces injections $J/\nu_mJ\to J/\nu_jJ$ and $D'/\nu_mD'\to D'/\nu_jD'$, since $\rho$ is injective on $J$ and $D'$. The injectivity of $\nu_m,\nu_j$ on $D'$ ensures the finite pieces $D_f/\nu_aD_f$ embed into $D/\nu_aD$ at both levels. Thus
$$
            K_{m,j}=\ker(D_f/\nu_mD_f
                              \xrightarrow{\rho}D_f/\nu_jD_f).
$$
In particular (5) gives the exact defect identity
$$
          \ell Z_m-2\ell K_{m,j}=
             \ell(D'/\nu_m D')+2\ell(\rho D_f/\nu_j D_f).          \tag{6}
$$
All modules in this formula may be formed using the single top-level presentation, with no need for a compatible infinite tower of tame fields.

Over $\mathbf Q_p$ the matrix $H(0)$ has nullity at least $\delta+1$ since adjoining the mixed row and column raises the rank of $A(0)$ by at most two. Hence the $\mathbf Z_p$-rank of $M/tM$ is at least $\delta+1$. The rank of $J/tJ$ is one by localization at $(t)$, and $t$ acts injectively on $J$. It follows that $D'/tD'$ has $\mathbf Z_p$-rank at least $\delta$. Since $\nu_m(0)=p^m$, the module $D'/\nu_mD'$ surjects onto $(\mathbf Z/p^m)^\delta$ by passing to $t=0$ and a free quotient. This module is itself a subquotient of $Z_m$. Equations (1) and (6) follow.

For sharpness use the minimal tower computation with $j\ge m+s_h$, increasing $j$ to $m+1$ if necessary. The first member of each finite pair dies in $Z_j$, while the second and all $\delta$ remaining coordinates inject. This gives precisely $\delta m$ in (1). When $\delta=0$ the same construction with $m>s_h$ gives exponent strictly smaller than $p^m$. Conversely a positive $\delta$ is at least two by parity and forces the bounds in all three tests. This concludes the equivalences.

What is still needed is an occurrence of the stated capitulation or exponent bound at infinitely many distinct study primes. The lower bound is universal within the full-spectrum setting and leaves the auxiliary field free in searching for such occurrences.
