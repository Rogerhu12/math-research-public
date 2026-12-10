# R1675 — A free cyclic Selmer lattice and its entire divisible defect

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-free-cyclic-selmer-lattice-and-the-entire-divisible-defect-of-every-one-line-switch.md)。以下保留全部证明正文。

# A free cyclic Selmer lattice and the entire divisible defect of every one-line switch

Keep the setting of [the cyclic support theorem](../notes/2026-12-10-prescribed-selmer-lines-at-every-depth-and-the-exact-character-support-of-the-cyclic-kernel.md), except that **no nonvanishing of any derivative** is required. More precisely take a cyclic slope field $D/F$ of degree $p^M$ totally ramified at all its distinct admissible conductors, with $p^M\mid\ell+1$ at each. Assume the residual Selmer group over $F$ with exactly those transverse conditions has **total dimension one**. Write $D_s$ for the degree-$p^s$ subfield, $z=\sigma-1$ for a generator minus one, $\Lambda=\mathbf Z_p[\operatorname{Gal}(D/F)]$, $N=1+\sigma+\cdots+\sigma^{p^M-1}$, and put
$$
 H=\ker(\operatorname{Res}_{D/F}E\to E),\qquad
 H_s=\ker(\operatorname{Res}_{D_s/F}E\to\operatorname{Res}_{D_{s-1}/F}E)
 \quad(1\le s\le M).
$$
The dual of the **full usual** $p$-primary Selmer group of $H$ over $F$ is free of rank one over $\Lambda/(N)$. The switched Selmer group at precision $M$ is cyclic of order exactly $p^M$. If $I$ records the indices with $H_s(F)$ of positive rank, then
$$
 \begin{aligned}
 \left(H(F)\otimes\mathbf Z_p\right)&\simeq\Lambda/(\prod_{s\in I}\Phi_{p^s}(\sigma)),\\
 \Sha(H/F)[p^\infty]^\vee&\simeq
             \Lambda/(\prod_{s\notin I,\ 1\le s\le M}\Phi_{p^s}(\sigma)).
 \end{aligned}                                                       \tag{1}
$$
In particular every defect here is **divisible** on the discrete side. Its corank is the sum of $\varphi(p^s)$ over exactly the missing layers. More precisely the injection of the point lattice modulo $z$ in the switched group has image its unique subgroup of order $p^{|I|}$.

## The primitive layers

Write $\mathcal S(B)=\operatorname{Sel}_{p^\infty}(B/F)$. All varieties above have no rational $p$-torsion. For $B=H_s$ the $z$-Selmer group is the residual switched group. Indeed $H_s[z]$ is the diagonal $E[p]$ and the [primitive-layer local calculation](../notes/2026-12-10-the-primitive-layers-and-the-cyclic-integral-mordell-weil-lattice-in-deep-ring-class-fields-of-the-original-curve.md) is unchanged for several primes totally ramified at each level. The $z$-Selmer group identifies with $\mathcal S(B)[z]$: the coefficient inclusion is injective globally, and locally the finite condition is the kernel of the map to $H^1(F_v,B)$ in both definitions. We use the same observation for $H$, whose $z$-Selmer group is the switched group on $E[p^M]$ by the [equal-depth local calculation](../notes/2026-12-10-a-prescribed-primitive-shafarevich-class-as-the-entire-kernel-over-one-dihedral-ring-class-field-of-minimum-degree.md).

The dual of $\mathcal S(H_s)$ is cyclic over the discrete valuation ring $\mathcal O_s=\mathbf Z_p[\zeta_{p^s}]$ by Nakayama. We show it cannot be finite. Otherwise it is nonzero and comes entirely from the finite usual primary group $C$ of $H_s$.

Use the product polarization on the ambient restriction of scalars. For $\delta=\sigma^{p^{s-1}}$, the map $\delta-\delta^{-1}$ induces a skew isomorphism up to prime-to-$p$ isogeny
$$
                     \psi:H_s^\vee\longrightarrow H_s .
$$
Here the superscript on the variety means the dual variety. Indeed its source is the quotient by the repeated blocks of size $p$; in split coordinates $\delta-1$ identifies this quotient with the kernel of block sums, and $1+\delta^{-1}$ is a unit on $p$-completions. Its transpose is its negative, by the permutation action. The map commutes with $\sigma$ and changes sign under a reflection $\tau$ of the dihedral group. Use the usual Cassels–Tate pairing with the dual variety to set
$$
             B(x,y)=\langle x,\psi^{-1}y\rangle,\qquad
             A(x,y)=B(x,\tau y)\qquad (x,y\in C).
$$
Here inversion is on primary groups. By transpose functoriality and the antisymmetry for dual varieties, $B$ is symmetric and perfect. It is invariant under simultaneous $\sigma$, and $B(\tau x,\tau y)=-B(x,y)$ by equivariance of the global pairing. Consequently $A$ is perfect alternating and $A(\sigma x,y)=A(x,\sigma y)$. Every element of $\mathcal O_s$ is self-adjoint for $A$. But $C$ is cyclic over this ring: on the finite group the dimensions of the kernel and cokernel of $z$ coincide. If $g$ generates, $A(ag,bg)=A(g,abg)=A(abg,g)$, which vanishes by alternation at odd $p$. This contradicts perfection. Therefore $\mathcal S(H_s)^\vee$ is free of rank one over $\mathcal O_s$. In particular each $H_s$ either has rank one over this ring and zero usual primary group, or has rank zero with the entire Selmer group accounted for by divisible classes.

## The full lattice and intermediate subfields

Let $X=\mathcal S(H)^\vee$. It is a module over $R=\Lambda/(N)$. As the switched conditions are cartesian and the residual group has dimension one, $\dim_{\mathbf F_p} X/(p,z)X=1$. Hence $R$ surjects onto $X$. Rationally $H$ is isogenous to the product of the $H_s$ by the distinct cyclotomic factors, compatibly with the action. Isogeny induces an isomorphism on rationalized Selmer duals, by composition with a quasi-inverse after clearing denominators. The preceding paragraph therefore gives $\operatorname{rank}_{\mathbf Z_p}X=\sum_s\varphi(p^s)=p^M-1$. The kernel of the surjection is zero since $R$ is free of exactly this rank over $\mathbf Z_p$. In particular $X/zX\simeq\mathbf Z/p^M$.

The completed point lattice is cyclic by its Kummer injection modulo $z$. Its rational support and saturation give the first formula of (1) by monic division. In the dual Selmer sequence the quotient of $X$ by the dual usual primary is the dual of the divisible point subgroup. It is torsion-free over $\mathbf Z_p$, supported on $I$ with multiplicity one (dualization preserves these rational constituents). Thus the dual usual primary inside $R$ is the saturated ideal generated by $\prod_{s\in I}\Phi_{p^s}(\sigma)$. Cancelling this monic polynomial gives the second formula of (1).

All assertions apply also to $D_j$ with $1\le j\le M$: the residual group is unchanged and its occurring primitive point layers are $I\cap[1,j]$. In particular, when the original cyclic support theorem applies with common order $c$, the exact value of its $w$ is $M$ and the entire usual primary of $H$ vanishes if and only if $|I|=M$. The upper bound of $c$ on the number of missing layers alone need not give this vanishing.
