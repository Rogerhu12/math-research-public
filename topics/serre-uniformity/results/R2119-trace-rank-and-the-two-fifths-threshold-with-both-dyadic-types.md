# Trace rank and the two-fifths threshold with both dyadic types

**Theorem (proved).** In both [the Steinberg-at-two multiplicity theorem](R2119-many-nonzero-periods-in-every-regular-principal-series-at-the-ramified-prime.md) and [the sign-at-two multiplicity theorem](R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order.md) one may use the stronger lower bound
$$
                            t\gg(p/h_c^2)^{1/3}                      \tag{1}
$$
whenever $M=Dc^2\le p$ and $p/h_c^2$ exceeds a sufficiently large absolute constant. It holds for every regular principal series, with the specified angle fixed. The first theorem retains either prescribed sign at two.

Consequently in each of the settings of [the ramified binary product exclusion](R2119-a-power-exclusion-for-the-ramified-binary-cubic-product-with-variable-base-order.md) and [the two dyadic exclusions without a common quadratic field](R2119-two-dyadic-power-exclusions-without-a-common-quadratic-field.md), using their respective definitions of $M$, one has
$$
    MD^{3/2}\log^6(2D)\log^2(2M)\gg p/\log^3p,\qquad
                        M\gg p^{2/5}/\log^{22/5}p .                 \tag{2}
$$
At fixed $K$ the bound is $M\gg_K p/\log^5p$. These estimates do not require any limit on the order of the angular characters.

## Proof

Take $Y=\lfloor(p/h_c^2)^{1/3}\rfloor$ and all odd $3\le n\le Y$. In the two marked-period proofs the Hecke recursion and the oriented diagonal computation only require $Mmn<p^2$ for the levels considered, and $n<p$. Indeed $MY^2\le p^{5/3}<p^2$. Put $u_n=h_{cn}$. In the second proof use $W_n$ there. In the first use the sum or difference of the two orientations divided by $\sqrt2$, so that the identity contribution to the squared norm is the same, $u_n/12$. Divide the resulting vectors by $\sqrt{u_n}$ and let $G$ be their Hermitian Gram matrix. For all $m,n$ the entrywise calculation in those proofs gives
$$
     G_{mn}=\frac{\mathbf1_{m=n}}{12}+E_{mn},\qquad
                   |E_{mn}|\le4\sqrt{u_m u_n/p}.
$$
For the two-orientation projection there are four error terms, each with coefficient of absolute value $1/2$. This explains the uniform constant. The entries need not give strict diagonal dominance in this longer range.

Write $k=\lfloor(Y-1)/2\rfloor$. Since $\sum_{n\le Y}u_n\ll h_c Y^2$,
$$
  \begin{aligned}
       \operatorname{tr}G&\ge k/12-O(h_cY^2/\sqrt p)
                                 =k/12-O(\sqrt Y),\\
       \operatorname{tr}(G^2)&=\sum_{m,n}|G_{mn}|^2
                        \ll k+\frac{h_c^2Y^4}p\ll Y .
  \end{aligned}
$$
The first equality with an error uses $h_cY^{3/2}\le\sqrt p$. For sufficiently large $Y$, Cauchy on the nonzero eigenvalues gives $\operatorname{rank}G\ge(\operatorname{tr}G)^2/\operatorname{tr}(G^2)\gg Y$. The marked vectors are Hecke translates or linear combinations thereof in the original period span. Its multiplicity-space rank is at most the number of nonzero periods. This proves (1).

For (2) one may again assume $M\le c_0p/\log^2p$ with $c_0$ sufficiently small. All base orders used have discriminant of magnitude at most $81M$ and $h_c^2\ll M\log^2(2M)$. Reduce $c_0$ to ensure the size hypothesis in (1). In every type and angle, combining (1) with the integral-point and short-correspondence comparisons of the cited exclusions gives
$$
             \left(\frac p{M\log^2(2M)}\right)^{1/3}
                       \ll t\ll \sqrt D\log^2(2D)\log p .
$$
This proves the first bound in (2) by cubing. The second follows by $D\le M$ and $M\le p$, with $M>p$ immediate. In these applications the trace argument supplies complex multiplicity alone. Finite-place reduction uses the independent first-coefficient calculation on the actual marking curve.
