# Reflection parity in every mixed class presentation

**Theorem (proved).** Take the module $C$ of [the mixed class calculation](R2119-the-entire-mixed-class-module-and-its-mandatory-growth.md) and its square minimal $R=\mathbf Z_p[G]$-presentation of size $r$, with $G=\langle\sigma\rangle\times\langle\gamma\rangle$, both factors of order $p^{h-1}$. The involution $c$ fixes $\gamma$ and inverts $\sigma$. Then the presentation matrix can be chosen to have every entry in
$$
       (p,\gamma-1,\sigma+\sigma^{-1}-2)\,R^{c}.
$$
Consequently
$$
 v_p|C|\ \ge\
 r\left(1+(p+2)\frac{p^{h-1}-1}{p-1}\right).
$$

Indeed the $c$-plus part of $C(F_1)$ is the tame $\omega$ part of the $p$-class group of $\mathbf Q(\mu_p)$ by transfer. It is zero: the dual Kummer radical of any everywhere-unramified $\omega$ character would be a nonzero tame-trivial virtual-unit class, whereas the latter comes from $\mathbf Q^\times/\mathbf Q^{\times p}$ by coprime descent, all its rational valuations being divisible by $p$ since the cyclotomic ramification indices are prime to $p$. Thus all $r$ minimal generators of $C$ can be chosen $c$-minus by the coinvariant theorem and averaging. The kernel $J$ of $R^r\to C$ is free of rank $r$ by that calculation, with the source endowed with the action $c(x)=-c_R(x)$. Over $\mathbf Q_p$ the map $J\to R^r$ is an isomorphism. Quotienting by the augmentation ideal over $\mathbf Q_p$ shows $J/I_GJ$ has trivial plus part over $\mathbf Q_p$, hence integrally too since it is free of rank $r$ over $\mathbf Z_p$. Again lift a basis modulo the maximal ideal as $c$-minus vectors; Nakayama and equal ranks give an $R$-basis. Images of these vectors in the chosen source have $c_R$-invariant coordinates. Because $2$ is invertible the fixed ring is generated over $\mathbf Z_p[\gamma]$ by $\sigma+\sigma^{-1}$, by the elementary recurrence for symmetric Laurent polynomials; the maximal-ideal condition gives the displayed ideal. At height $j\ge1$ there are $(p+1)p^{j-1}$ rational $p$-adic characters of exact order $p^j$, of which $p^{j-1}$ have anticyclotomic order strictly greater than cyclotomic order. In every such latter character, all three indicated generators have normalized uniformizer valuation at least two. The determinant therefore contributes at least $2r$ there, and at least $r$ on every remaining orbit, including the trivial orbit. This proves the bound by taking the determinant norm to $\mathbf Q_p$.

In a pure nontrivial anticyclotomic character the matrix lies over the local plus ring $\mathbf Z_p[\zeta+\zeta^{-1}]$. Every elementary divisor over $\mathbf Z_p[\zeta]$ consequently has even valuation. More generally, for anticyclotomic order $p^a$ and cyclotomic order $p^b$ with $0<b<a$, the image coefficient ring is contained in
$$
 \mathbf Z_p[\zeta_{p^a}+\zeta_{p^a}^{-1}]+
  (\zeta_{p^b}-\zeta_{p^b}^{-1})\,\mathbf Z_p[\zeta_{p^a}+\zeta_{p^a}^{-1}].
$$
This follows by splitting each coefficient into its plus and minus parts under inversion on both roots of unity. Any element of odd uniformizer valuation therefore has valuation at least $p^{a-b}$. The same applies to minors, so partial sums of Smith valuations strictly below this threshold are even.
