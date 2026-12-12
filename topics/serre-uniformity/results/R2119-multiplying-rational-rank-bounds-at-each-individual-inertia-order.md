# Free rank at each individual inertia order from a partial component image

Let $J=\operatorname{Jac}(X_{\rm ns}^+(p))$, $p>73$, and let $L$ be a finitely generated torsion-free good-Hecke-stable subgroup of $J(F)/{\rm tors}$ for a number field $F$. Write $g_0=g(X_0(p))$. For $s^v\Vert p-1$, $v>0$, let $M$ be a good-Hecke-stable subgroup of the $s$-primary part of [the supersingular component quotient](R2119-the-full-supersingular-relation-for-tame-isogeny-targets.md) $C_p$. Suppose there is a surjective good-Hecke-equivariant map
$$
                              L\longrightarrow M,
$$
and that $M$ contains $(\mathbf Z/s^v)^N$ as an additive subgroup. There is no requirement that $M$ exhaust $C_p$.

Use the following lists of orders $\mathcal D_s$, and two integers $D_d,c_d$ per order:
$$
\begin{array}{c|c|c|c}
  \text{case}&d\in\mathcal D_s&D_d&c_d\\ \hline
  s\text{ odd}&s^j,\quad 1\le j\le v&\varphi(s^j)/2&1\\
  s=2,\ v\ge2&2&1&2\\
  s=2,\ v\ge2&2^j,\quad 2\le j\le v-1&2^{j-2}&1\\
  s=2,\ v=1&2^{v_2(p+1)}&2^{v_2(p+1)-2}&1
\end{array}
$$
The middle two rows form a single list when $v\ge2$ and $s=2$. Then $D_d=[\mathbf Q(\zeta_d+\zeta_d^{-1}):\mathbf Q]$ and $\sum_{d\in\mathcal D_s}c_d=v$.

**Theorem (proved).** For every $d\in\mathcal D_s$, the summand of $L\otimes\overline{\mathbf Q}$ on which the two inertia eigencharacters at $p$ of the attached newforms have order $d$ has dimension at least $D_dN$. This counts the multiplicities on $L$. If $L\otimes\mathbf Q$ is cyclic for the good Hecke action, at least $D_dN$ distinct normalized forms occur at this order, counting coefficient embeddings. The assertion applies simultaneously at any set of primes $s\mid p-1$, with separate choices of maps and $N$.

**Proof.** Set $L_s=L\otimes\mathbf Z_s$. Take the simultaneous tame trace $Z$ at $p$ on its good-Hecke algebra as in [the odd prime-power theorem](R2119-every-odd-prime-power-principal-system-in-each-deep-primitive-layer.md) and [the dyadic theorem](R2119-every-dyadic-inertia-system-in-each-deep-primitive-layer.md). Under the given map $Z$ acts by $2$ on $M$. Indeed simultaneous Chebotarev approximation to inertia includes the prime-level forms acting on $B^0$ with trace two there. Passing to $C_p$ and its submodule then gives the identity on $M$. The same approximation gives an integral operator on $L_s$. All these trace statements concern the two-dimensional Galois representations of the newforms, without identifying the Galois action on the Mordell–Weil group with those representations.

Localize by the product of the completed Hecke factors where $Z$ reduces to two in the residue field. This is a direct summand $L_s'$ still mapping onto $M$, since on every omitted summand $Z-2$ is invertible. In characteristic zero its possible inertia orders are precisely confined to $\mathcal D_s$ by the local calculations in the two linked theorems. In detail the eigenvalues reduce to one, so their exact order is a nontrivial $s$-power. For odd $s\mid p-1$ the type is principal, while at two the normalizer invariance condition gives exactly the listed possibilities.

For each order let $P_d$ be the monic minimal polynomial of $\zeta_d+\zeta_d^{-1}$. It has $P_d(2)=s^{c_d}$, by the cyclotomic evaluation at one for $d>2$, and $P_2(X)=X+2$. Fix $d$ and apply to $L_s'$ the integral operator
$$
                          H_d=\prod_{i\in\mathcal D_s,\ i\ne d}P_i(Z).
$$
The image lattice $W_d=H_dL_s'$ has rational span supported exactly on the order-$d$ portion of this summand. Its image in $M$ is $s^{v-c_d} M$, which contains $(\mathbf Z/s^{c_d})^N$. This is the step that requires full prime-power order of the input vectors. Since $Z-2$ kills $M$ we obtain
$$
                  c_d N\le\operatorname{length}_{\mathbf Z_s}
                               W_d/(Z-2)W_d .
$$
Each eigenvalue of $Z-2$ on $W_d$ has valuation $c_d/D_d$, by the cyclotomic valuation or the direct value $-4$ in the quadratic case. None vanishes. The determinant formula makes the right side $(c_d/D_d)\operatorname{rank}_{\mathbf Z_s} W_d$, proving the dimension bound. After extension to an algebraic closure this dimension is bounded above by the full multiplicity for order $d$ on $L$, and orders are disjoint for different primes in the list. Finally, a cyclic module over a product of characteristic-zero fields has multiplicity at most one per embedding. This proves the last claims.
