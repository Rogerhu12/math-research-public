# A fourth-power radical for a rational cube with an independent actual Cartan field

**Proved.** Let $E/\mathbf Q$ be non-CM with $J=j(E)=t^3$, $t\in\mathbf Q$. Let $M=\mathbf Q(\sqrt{-3})$ and let
$$
       L=\mathbf Q\big(\sqrt{-3(t^2+12t+144)}\big)
$$
be its actual mod-three projective Cartan field. Let $K\ne L$ be any actual nonsplit-normalizer field at exceptional coefficients above 37 and $P=\prod_i p_i^{h_i}$ the product of any of its distinct attained levels. Write $D_H=|\operatorname{disc}H|$ and $R=\operatorname{rad}(6D_K D_L)$. For every $\epsilon>0$,
$$
                           R\gg_\epsilon P^{4-\epsilon}.            \tag{1}
$$
In particular the product of the primes $q\ge5$ with positive odd $v_q(J-1728)$ satisfies the same lower bound, and its radical outside all selected coefficients is $\gg_\epsilon P^{3-\epsilon}$. Both $D_L,D_K$ may grow without a relative size restriction or an exceptional-character omission. Constants may be ineffective. The [strict moving-field bound](R2119-the-moving-four-line-field-and-the-true-linear-shifted-support.md) gives a higher power of the full shifted radical in its small-discriminant windows. Here the radical measures just the union of the two actual quadratic ramification supports.

## The original order-four test

The [directed Cartan theorem](R2082-directed-cartan-signs-and-fourth-power-support-in-the-original-cube-numerator.md) identifies $L$, and the [moving four-line calculation, §§1–2](R2119-the-moving-four-line-field-and-the-true-linear-shifted-support.md) proves $L\ne M$, with both fields imaginary. If $r\ge5$ is prime to $6D_KD_L$, split in $L$ and inert in $M$, each Frobenius lift is an odd rotation on the four original three-lines: it lies in the rotation group and its projective permutation is odd by its determinant modulo three. The group of nonsplit rotations in $\mathrm{PGL}_2(\mathbf F_3)$ is cyclic of order four, so the element has order four. Its linear trace on $E[3]$ is nonzero, since a trace-zero matrix has scalar square. A pole cannot give such a lift: the Tate semisimplification has eigenvalue ratio $r=-1\bmod3$, and a matrix with these distinct eigenvalues has projective order two even after a scalar twist. Thus a degree-one good-model lift exists, with integer trace $a\ne0$, $|a|\le2\sqrt r$. No such $r$ can equal a selected coefficient because its degree-one good supersingular trace would vanish. If $r$ is also inert in $K$, then the outside-normalizer trace gives $P\mid a$. In particular there is no such $r<P^2/4$.

The odd ramification outside six of both the actual $K$ and $L$ is contained in the stated shifted support. For $K$ this is the actual normalizer inertia calculation; for $L$ it also follows directly from its formula. At a prime at which $t$ has negative valuation the quadratic expression in $t$ has even negative valuation. At other primes $q\ge5$ dividing $t^2+12t+144$, the other factor $t-12$ is a unit since its value at $12$ in the quadratic factor is $432$. Hence an odd exponent in $D_L$ gives a positive odd exponent in $J-1728=(t-12)(t^2+12t+144)$. The exponents at two and three cost only an absolute factor.

## Four rational Dirichlet factors

Write $s=\chi_L,\eta=\chi_M,\lambda=\chi_K$ for rational quadratic characters and star all Euler products by removing primes dividing $R$. First suppose $K\ne M$. The three imaginary quadratic characters are pairwise different and independent: the product of two distinct imaginary quadratic characters is even. On ideals of $L$ pull $\eta,\lambda$ back by the norm. At every undeleted prime ideal of norm below $P^2/4$ these two signs are not both negative. A rational residue degree two squares both signs, while a degree-one prime with two negative signs was excluded above. Consequently the two local multisets $\{1,\eta\lambda\}$, $\{\eta,\lambda\}$ on $L$ agree to all Euler powers in this range. Restriction of the ideal series to rational norm coefficients gives exact short coefficient equality between
$$
 \zeta^* L^*(s) L^*(\eta\lambda)L^*(s\eta\lambda)
 \quad\text{and}\quad
 L^*(\eta)L^*(s\eta)L^*(\lambda)L^*(s\lambda).                    \tag{2}
$$
Here each $L^*(\chi)$ denotes a rational Dirichlet series in a common complex variable; $s$ in a character slot means the quadratic character of $L$. The formula follows from the Euler factors of a quadratic base change. On the left only the first factor is principal; all four on the right are nonprincipal.

At an odd $q\ge5$ dividing $D_LD_K$, the unique nontrivial quadratic inertia of $\mathbf Q_q$ occurs in exactly two of the four primitive characters on either side. If both fields ramify at $q$, the product $s\lambda$ is unramified there; if only one ramifies the two incidences are immediate in (2). Thus the conductor products, with primitive characters taken before deletion, are both $\ll R^2$. This count is the reason the shared ramification need only be charged once in $R$.

For completeness use $X=R^{1/2+\delta}$ and a fixed positive smooth weight in $(1/2,1)$. Each nonprincipal primitive quadratic character of conductor $f$ saves a fixed power on a dyadic length $H\ge f^{1/4}R^{\delta/12}$, including common deletion at $R$, by [the rational four-character Burgess calculation](R2119-a-four-character-burgess-witness-for-the-actual-binary-field-with-all-poles-removed.md). The odd conductor is squarefree, the dyadic conductor bounded; deletion follows by Möbius and divisor tails. In every four-variable dyadic block with length product comparable to $X$, the right side has at least one variable at its saving length since $\prod f\ll R^2$. Summing that variable first gives $O(XR^{-c(\delta)})$ after trivial sums in the others. On the left discard with the same saving any block where a nonprincipal variable is long. Equivalently cut each such variable smoothly at $f^{1/4}R^{\delta/6}$. In the remainder their length product is $O(R^{1/2+\delta/2})$, so the principal variable has length $\gg R^{\delta/2}$. Elementary summation with deletion supplies its positive density $\prod_{q\mid R}(1-1/q)$ and a power-saving error. The cut harmonic sums of the three characters extend to their deleted $L(1,\chi)$ with power-saving tails by dyadic Burgess and completion, as in the cited calculation. The residue in this main term is $\gg_\tau R^{-\tau}$ for every $\tau>0$ by Siegel's quadratic lower bound and the deleted Euler factors. Therefore (2) differs by norm at most $O_\delta(X)$.

If $K=M$, use on $L$ just the principal series and the nonprincipal norm-pulled $\eta$. They agree locally up to $P^2/4$ by the same detector. Their rational factorizations are $\zeta^*L^*(s)$ and $L^*(\eta)L^*(s\eta)$; the conductor products are now $O(R)$. The two-variable version gives, more strongly,
$$
                            R\gg_\epsilon P^{8-\epsilon}           \tag{3}
$$
by taking $X=R^{1/4+\delta}$; the long-factor threshold proof is identical with two slots. This uses $L\ne M$. In all cases coefficient equality below $P^2/4$ proves (1). For bounded $R$ only finitely many character tuples occur, and each fixed comparison has a bounded differing coefficient. No quantitative distribution of primes in a moving quadratic field or restriction on its class number is needed.
