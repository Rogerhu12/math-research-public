# Rational shift operators for coupled Hecke and high-order rotation characters

**Theorem (proved).** Suppose $E/\mathbf Q$ is a non-CM point with full nonsplit normalizer image at $p>37$, quadratic quotient $K$ of absolute discriminant $D\le p^2$, and binary permutation sign $\delta$. Let $d>1$ be any odd divisor of $p+1$. Give the projective rotation group $T$ a character $\psi$ of order $d$, also viewed on $G_K$. No equality of the binary sign and the Cartan sign is required. Put
$$
               \theta_a=\delta|_{G_K}\,\psi^a,\qquad
                          a\in(\mathbf Z/d)^\times.
$$
Let $L/K$ be cut out by $\psi$ and $\delta|_{G_K}$ together. Consider normalized weight-two systems $F$ at level $4p^2$ of trivial central character whose full binary type is the sign of $\mathrm{GL}_2(\mathbf F_2)$ and whose $p$-type is the regular principal series $V_\alpha$, $\alpha^2\ne1$ on $\mathbf F_p^\times$. These systems are new at both primes. For a complex embedding of a system write $e_F$ for its Hecke eigenspace projector after extension of scalars. Suppose for **each** $\alpha^2\ne1$ and **each** primitive $a$ there are at least $t\ge1$ complex systems of this type satisfying
$$
                 e_F(J_0(4p^2)(L)\otimes\mathbf C)^{\theta_a^{-1}}=0.  \tag{1}
$$
Then
$$
             j(E)\in\mathbf Z,\qquad
             1+h(j(E))\ll p^2\log p/t,\qquad
                         t\ll\sqrt D\log^2(2D)\log p .               \tag{2}
$$
The constants are independent of $d$. The systems are allowed to depend on the angle $a$. In particular we do not impose linear disjointness between the Hecke fields and $\mathbf Q(\zeta_d)$.

## 1. Cyclic coordinates of actual points

Take $X=X_0(4p^2)$ and $A=J_X$. On a common middle curve the markings are ordered pairs of distinct lines at both two and $p$. At either prime the dual of the first quotient followed by the second quotient has cyclic kernel of the squared order. Combining at the two primes gives the indicated moduli interpretation. Write $B$ for an ordered pair of binary lines and $\epsilon(B)$ for its permutation sign relative to a fixed pair, using the regular action of $S_3$ on the six pairs. On the $p$-lines take labels $j(C)\in\mathbf Z/d$ increasing under rotation by its discrete logarithm for $\psi$ relative to $\zeta_d$. For each $b\in T\setminus\{1\}$ put
$$
         P_{b,j}=\sum_{B,C:\,j(C)=j}
                      \epsilon(B)[(E,B,C,bC)],\qquad P_b=(P_{b,j})_j.
$$
Each component has degree zero by the binary signs. The point $P_b$ belongs to $A^d(L)$, and its Fourier coordinate $\sum_j\zeta_d^{aj}P_{b,j}$ transforms over $K$ by $\theta_a^{-1}$. The latter identity is in the formal scalar extension, with action on points only. The field $L$ is Galois over $\mathbf Q$, and every element over the nontrivial element of $\operatorname{Gal}(K/\mathbf Q)$ has square one: on the rotations it is a reflection and on the other factor it has order at most two.

On $A^d$ use the cyclic shift $R$ taking the vector entry at $j$ to the position $j+1$. Its eigenvalue in the displayed Fourier coordinate is $\zeta_d^a$. The action of the corresponding joint Hecke and shift idempotent on $P_b$ is zero after rationalization whenever (1) holds. This is a statement about the *pair* of embeddings. The set of good pairs is Galois-stable by scalar extension on the rational Mordell–Weil module, including the action of the finite group $\operatorname{Gal}(L/K)$.

## 2. Simultaneous short operators

Fix a conjugacy orbit of regular $p$-types of size $e$, and project to it and the binary sign by the group-order multiple of the full marking central projector as in [the ordered-pair height proof, §1](R2119-a-power-exclusion-for-the-ramified-binary-cubic-product-with-variable-base-order.md). The binary sign is cuspidal: its upper unipotent subgroup of order two acts by $-1$. It does not occur in either the unramified or the Steinberg invariants, and the inflated type is the depth-zero cuspidal type of conductor exponent two. The inverse image of the diagonal split torus at two is the principal congruence subgroup there. Both marked types have a one-dimensional fixed line under the relevant split tori. Thus no old system remains. Multiply the projector also by $d$ times the projection onto all primitive shift characters: the coefficients are integral Ramanujan sums. Denote the resulting integral correspondence by $B_0$. It acts by the same nonzero integer on the desired block and has polynomial norm.

There are $s\ll p$ complex systems per type by twisting the principal series to level $4p$ and fixed nebentypus. Among the away $T_n$ with $n\le C p^2$ choose $se$ forming an invertible eigenvalue matrix on the block by Sturm, since both bad Euler factors are one. The products $B_0T_n R^j$ for those $n$ and $0\le j<\varphi(d)$ are independent on the $se\varphi(d)$ pairs by the Vandermonde matrix of primitive shift roots. The number of good pairs is at least $te\varphi(d)$.

Apply the integer box proof of [R1947 §3](R1947-short-integral-hecke-operators-and-near-linear-original-height.md) in these coordinates. Real eigenvalues of the shift products are not required. For $b'$ bad coordinates the vector space with $z_{\bar\iota}=\overline{z_\iota}$ has **real dimension $b'$**, by pairing conjugates. The max norm on real and imaginary parts is equivalent to the sup norm with factor at most $\sqrt2$. Distinct bad restrictions have sup distance at least one by the nonzero algebraic integer norm. Thus combinations with coefficients $0$ to $H$ have at most $(C p^C H)^{b'}$ distinct bad restrictions. With $\log H=C'(s/t)\log p$ rounded up and $C'$ sufficiently large, a pair of combinations has identical bad restrictions. Their difference $V$ is nonzero, kills the bad pairs and satisfies
$$
                        \log(2+\|V\|)\ll(p/t)\log p .
$$
The shift is unitary in the product norm. By (1) every $V P_b$ is an actual torsion point of the product, since all other eigenpairs have been killed. Furthermore the surviving pairs meet **every combination** of a type in this orbit and a primitive angle: one surviving pair and all its Galois conjugates suffice. Indeed the finite types are defined over $\mathbf Q(\zeta_{p-1})$ and $(d,p-1)=1$, so that the two actions on type and angle can be prescribed independently. This uses no such independence for the much larger Hecke field.

## 3. Actual cusps and both logarithms

Apply the construction in each type orbit. At the complex cusp take $x=\exp(2\pi i z/(2p))$ and at any genuine pole $\ell$ take $x=q_E^{1/(2p)}$. At finite places $v_\ell(x)\ge1/2$ by the $p$-line Tate criterion; we do not need binary inertia to vanish. In each chart subtract the actual limiting cusps in the integral components. At finite places the resulting class after $V$ is torsion by Manin–Drinfeld, so its abelian logarithm vanishes in the cusp neighborhoods after a finite splitting extension. In a surviving joint coordinate this gives zero for the weighted primitive of $F$ at angle $a$. Indeed on logarithm vectors the joint coordinate is obtained by pairing with the $F$ differential and summing against $\zeta_d^{aj}$. The scalar of $V$ is nonzero there. This remains true at any chosen embedding of the algebraic data into the local field.

For the archimedean step choose two different primes $l\equiv1\bmod p^2$ inert in $K$ of polynomial size. This permits an inert reduced residue class modulo $D$ since $p$ is unramified. Choose a further odd prime not dividing $pD$ of polynomial size (for example above $2pD$ by Bertrand) and prescribe two different reduced classes there. The Chinese remainder theorem and Linnik's theorem give the desired primes since $D\le p^2$. The cusp fields lie in $\mathbf Q(\zeta_{4p^2})$ and thus have residue degrees dividing two at both primes.

At such primes the Frobenius on $L$ has order two. Consequently the product of $T_l^2-(1+l)^2$ over the two primes kills both the actual torsion and the limiting cusp classes by good reduction and Eichler–Shimura, exactly as in [the ordered-pair height proof, §2](R2119-a-power-exclusion-for-the-ramified-binary-cubic-product-with-variable-base-order.md). It has polynomial norm and kills no complex system. The norm bound on the original logarithms is $p^{O(1)}|x|$ in the product, by the same full marking chart and $d\le p+1$. A nonzero period still has norm at least $p^{-C}$ because some component is nonzero. If $-\log|x|>C(p/t)\log p$, every acted-on logarithm is therefore zero as an integral period vector. Projecting gives vanishing of the same weighted primitives on every surviving pair. This order of operations does not use a period bound for a cyclotomic linear combination of lattice vectors.

## 4. The common first coefficient

Fix one primitive angle, say $a=1$. For each regular $\alpha$ a surviving pair with this angle was obtained in §2. The first coefficient computation of [the integrality theorem, §§2–3](R2119-integrality-from-all-split-pair-types-on-the-ramified-binary-cubic-branch.md) applies with two changes.

First, the six ordered binary pairs carry the sign line. The weighted sum is six times its projector on one marking, and the nontrivial binary unipotent acts there by $-1$. The base marking taking the first line generated by $q^{1/r}$ and the second multiplicative at both $r=2,p$ gives source parameter $x$ with full multiplicative kernel. Thus the normalized coefficient is one and the same integral type argument applies. Second, the fixed cubic character on the $p$-side is now an order-$d$ character $\kappa$ of the projective nonsplit torus. Each ordered-pair orbit still projects onto its corresponding line. All orbit and group orders are units at a pole since $\ell\equiv\pm1\bmod p$, $\ell>p+1$. For $v_\ell(x)\ge1/2$ the primitive tail after division by $x$ has positive valuation since $(n-1)/2>v_\ell(n)$ for every $n\ge2$.

The same Fourier inversion would now force the sums $\sum_r\alpha(r^2-u)\kappa(r+\tau)\zeta^r$ to vanish for every regular $\alpha$ at a pole. The missing supports of both quadratic signs are unchanged and the value at $-u$ is $\kappa(\tau)$, a unit. Thus there is no pole. Over $\mathbf C$ at least one sum has magnitude at least $1/3$, since $|\kappa(\tau)|=1$. Schur orthogonality supplies one actual pair orbit giving a first coefficient $\gg p^{-C}$, and the tail is $O(p^C|x|^2)$ by [the ordered-pair height proof, §3](R2119-a-power-exclusion-for-the-ramified-binary-cubic-product-with-variable-base-order.md) at level $4p^2$. This contradicts simultaneous vanishing in the indicated deep complex disc, proving the height bound. The final inequality in (2) follows from [R2065 (2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md).
