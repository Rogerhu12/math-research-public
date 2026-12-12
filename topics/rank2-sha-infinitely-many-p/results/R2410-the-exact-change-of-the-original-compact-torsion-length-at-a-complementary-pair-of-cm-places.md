# R2410 — The exact change of the original compact torsion length at a complementary pair of CM places

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-change-of-the-original-compact-torsion-length-at-a-complementary-pair-of-cm-places.md)。以下保留全部证明正文。

# The exact change of the original compact torsion length at a complementary pair of CM places

Let $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Work over the completed CM coefficient DVR $O$ at any sufficiently large $r$, split or inert, with one rank-one Tate lattice $T$. Set
$$
 c=\operatorname{corank}_{\mathbf Z_r}\operatorname{Sel}_{r^\infty}(E/\mathbf Q),
 \quad s=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q),
 \quad t=\log_r|\Sha(E/\mathbf Q)[r^\infty]/\mathrm{div}|.
$$
Use the compact usual complex $C_0$ on this line over $K$. Write $L=H^1(C_0)$. It is free of rank $c$, and $H^2(C_0)$ has torsion length $t$ over $O$. Indeed descent by the quadratic involution gives the rational copy and its negative part interchanged by the unit $[\sqrt{-3}]$. The positive copy extended to $O$ gives the single CM component: over split coefficients conjugation exchanges the two lines, and over inert coefficients $1,\sqrt{-3}$ form a basis. The same comparison applies at every finite level. The cohomology assertions follow by compact duality with the discrete Selmer group and vanishing of global residual invariants.

Let $q=\mathfrak q\bar{\mathfrak q}$ be any good split auxiliary away from $r$. Write $\alpha$ for arithmetic Frobenius on $T$ at $\mathfrak q$, and $\beta=q/\alpha$ for that at $\bar{\mathfrak q}$. Set
$$
 b=v_r(\alpha-1),\qquad
 e=\ell_O\operatorname{im}\big(L\longrightarrow
           H^1_{\rm ur}(K_{\mathfrak q},T)=O/(\alpha-1)\big).
$$
The normalization of the target uses a basis of $T$. Let $C_{\rm mix}$ be strict at $\mathfrak q$ (zero local complex), unrestricted at $\bar{\mathfrak q}$, and usual elsewhere.

**Theorem.** The degree-one lattice of $C_{\rm mix}$ identifies with the kernel of this localization, with index of length $e$ in $L$. Moreover
$$
     \ell_O H^2(C_{\rm mix})_{\rm tors}=t+2(b-e).                  \tag{1}
$$
If $b>0$, its residual degree-one dimension is $s$ when the original residual Selmer space localizes nontrivially at $\mathfrak q$, and $s+2$ otherwise. For $b=0$ it is $s$. In particular the length in (1) depends on localization of the compact kernel; the dimension test uses the whole residual Selmer space.

## Two changes of local condition

First relax only at $\bar{\mathfrak q}$, writing $C_1$ for the resulting complex. In the triangle from $C_0$ to $C_1$ the third complex is the singular local quotient, represented in degrees one and two by a rank-one differential with scalar $\beta/q-1$. This follows from tame inertia cohomology with its inverse cyclotomic twist. Thus its degree-one group vanishes and its degree-two group has length $b$. The unramified complex at $\mathfrak q$ in degrees zero and one has scalar $\alpha-1$; its only cohomology is in degree one, of length $b$. Both scalars are nonzero by the complex absolute values of the Frobenius roots. The triangle from $C_{\rm mix}$ to $C_1$ has this unramified complex as its third term, since $C_1$ still uses the unramified condition there.

These complexes are perfect of amplitude one and two: the local complexes are perfect, global residual invariants vanish, and the dual conditions have the same degree-zero vanishing by compact Poitou–Tate. The line dual with twist is identified with the conjugate line since the product of the two characters is cyclotomic. Duality therefore exchanges the condition relaxed at $\bar{\mathfrak q}$ with strictness at $\mathfrak q$ and preserves the usual conditions at the remaining conjugate pairs. Use the usual integral unramified local complex and the Kummer conditions at $r$, which are exact annihilators. At an inert study place the duality can equivalently be checked by the unramified coefficient trace and scalar local Tate duality.

We obtain $H^1(C_1)=L$ and an injection $H^2(C_0)\to H^2(C_1)$ with cokernel of length $b$. The induced injection on free quotients has cokernel of length $e$: by duality it is the transpose on free modules of the inclusion of the compact lattice strict only at $\mathfrak q$ into $L$. That inclusion has image the kernel of localization and is injective since $H^0(K_{\mathfrak q},T)=0$. For the transpose assertion, in a two-term free model the degree-one kernel of the dual is the linear dual of the degree-two cokernel modulo torsion. The torsion lengths thus differ by $b-e$.

The second triangle gives $H^1(C_{\rm mix})=\ker(L\to O/(\alpha-1))$ and
$$
 0\longrightarrow (O/(\alpha-1))/\operatorname{loc}_{\mathfrak q}L
   \longrightarrow H^2(C_{\rm mix})\longrightarrow H^2(C_1)
   \longrightarrow 0.
$$
Its left term is torsion of length $b-e$. Every preimage of a torsion class is torsion, giving the second increase by $b-e$ and proving (1).

## Residual comparison

Reduce the same triangles by derived base change to $k=O/r$. The original residual degree-one group is the usual finite Selmer space on the CM line. At $b>0$ the unramified local complex has one dimension in each of degrees zero and one, and the opposite singular quotient has one in each of degrees one and two. Let $d$ be the rank, zero or one, of the original residual localization at $\mathfrak q$. By duality the map from the relaxed singular direction in degree one at $\bar{\mathfrak q}$ to the original degree-two group has rank $d$. Thus $\dim H^1(C_1\otimes^L k)=s+1-d$.

If $d=1$, localization from that group to the unramified degree-one group at $\mathfrak q$ is onto. The strict cone removes one dimension and adds one from degree zero, giving $s$. If $d=0$, the same cone gives either $s+1$ or $s+2$. To decide between the two, use local reciprocity.

In the case $d=0$ let $x$ be a relaxed residual class with nonzero singular projection at $\bar{\mathfrak q}$. Pair $x$ with its conjugate pullback via multiplication into $k(1)$. All other places give zero by the usual isotropic conditions. At $\mathfrak q$ and $\bar{\mathfrak q}$ the local invariants are equal: graded interchange of the degree-one factors and conjugation of the chosen Tate generator each give a minus sign, and natural conjugation preserves local invariants. Their sum is zero by global reciprocity. As two is a unit the individual pairings vanish. The conjugate singular component pairs perfectly with the unramified line at $\mathfrak q$, so the unramified localization of $x$ there is zero. It was already zero on the original space. Hence strictness adds the full invariant dimension without losing a direction, giving $s+2$. If $b=0$ both changes are acyclic also residually. This completes the comparison.
