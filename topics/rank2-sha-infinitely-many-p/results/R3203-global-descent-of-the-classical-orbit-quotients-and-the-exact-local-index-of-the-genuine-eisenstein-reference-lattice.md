# R3203 — Global descent of the classical orbit quotients and the exact local index of the genuine Eisenstein reference lattice

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-global-descent-of-the-classical-orbit-quotients-and-the-exact-local-index-of-the-genuine-eisenstein-reference-lattice.md)。以下保留全部证明正文。

# Global descent of the classical orbit quotients and the exact local index of the genuine Eisenstein reference lattice

Use the two [integral tame sums on strictly descending isogenies](../notes/2026-12-13-a-single-tame-sum-of-integral-values-of-one-fixed-cusp-form-on-strictly-descending-cm-isogenies-suffices-at-conductor-p-cubed.md) and the [full ordinary derivative in their orbit lattice](../notes/2026-12-13-the-whole-original-ordinary-derivative-in-the-integral-orbit-lattice-of-a-second-fixed-classical-weight-one-form.md). There is a fixed number field $J$ containing $K$ and the old data such that $B_b(x),C_b(x)$ belong to a cyclic extension $J_b/J$ of degree $p^{b-1}$. The reference is a normal basis element over $J$. In particular the unique coordinates
$$
                         B_b(x)=q_b(\sigma)C_b(x),\qquad
                               q_b\in J[\Gamma_{b-1}]
$$
belong to a fixed number field at every depth and prime. Their image at the study place is the finite specialization of the integral ratio of the original two measures. Here $\sigma$ acts as $1+p$ on the wild slope coordinate.

Write $O_v$ for the integers in the completion of $J$ at the chosen study place. Let $w$ be its unique extension to $J_b$. With the uniformizer $p$, the exact index length is
$$
 \begin{split}
 \operatorname{length}_{O_v}\big(\mathcal O_{J_{b,w}}/
                          O_v[\Gamma_{b-1}]C_b(x)\big)
  ={}&\frac{p^{b-1}-1}{p-1}
       +v_p\big(b(p+1-a_p)+(p-1)\big)\\
     &+\sum_{a=2}^b\varphi(p^{a-1})v_p(b-a+1).                         \tag{1}
 \end{split}
$$
For fixed $b\ge2$ and all sufficiently large $p$ on the ray only the first term remains. In particular the true integral index length at conductor $p^3$ is $p+1$.

## Descent on the actual old CM curve

Enlarge $J$ once to define the source CM curve, all its endomorphisms, the old level, both algebraic forms, the differential and the common fixed denominator. One can also give the source everywhere good reduction over $J$. Exclude its finitely many ramified rational primes. On $E[p^b]$ the two CM factors have rank one over $\mathbf Z/p^b$; the action of $G_J$ on them has scalar coordinates $(s_1,s_2)$. The strictly descending subgroups are the graphs with both slope coordinates units. Their Galois labels transform by $s_1/s_2$ or its inverse according to the choice of slope. The fixed horizontal step in the construction is an endomorphism defined over $J$ and only chooses the initial slope scale. Once the strictly descending subgroup is given, the old markings and target differential of the quotient are functorially defined from the source. Hence these transformations hold for the actual algebraic values. Averaging over $\mu_{p-1}$ leaves precisely the principal-unit quotient of the slope.

Define $J_b$ by this wild ratio of the two Tate characters. It is unramified away from primes above $p$ by the good reduction of the source. At each place of $J$ above $p$ the étale CM factor is unramified, and on inertia the connected factor is cyclotomic by Cartier duality. Since $J$ is unramified at $p$, the wild ratio on inertia surjects onto the full quotient of order $p^{b-1}$, in either orientation. Thus $J_b$ has the asserted degree and is totally ramified at every place above $p$. It contains all the tame sums. Over a completed unramified enlargement at the chosen place the earlier orbit-lattice calculation shows that the orbit of $C_b(x)$ is linearly independent. It follows that its orbit is already a $J$-basis of $J_b$; this also proves descent and uniqueness of $q_b$. The two character calculations then give its stated integral local specialization. Across levels these group-ring coordinates project compatibly, since the integral measure ratio is common at the chosen embedding and the embeddings of the global coefficients are injective.

## Computation of the integral index

We may extend the local base unramifiedly to make the Igusa comparison without changing any index length. Use $|\mu_{p-1}|=p-1$ and set $e_i=\varphi(p^i)$. The valuation of the trivial Fourier resolvent $\sum_x C_b(x)$ is
$$
               b-1+v_p\big(b(p+1-a_p)+(p-1)\big).
$$
This follows from the true trivial average in the orbit-lattice calculation; the old Eisenstein empty value and common denominator are units here. For a character of exact order $p^{a-1}$, $2\le a\le b$, the valuation of its resolvent equals
$$
                        b-a+v_p(b-a+1)+a/2 .
$$
Indeed the common horizontal and diamond factors are units at the chosen place, the primitive pure-wild Gauss sum has valuation $a/2$, and the reference Mellin series is an integral unit. The change to the algebraic source differential is a unit too.

The determinant of the matrix of embeddings of a cyclic orbit is, up to sign, the product of all these character resolvents. The discriminant of the orbit basis is its square. The discriminant of the local field extension has valuation $\sum_{a=2}^b a e_{a-1}$ by the abelian conductor-discriminant formula: on inertia a character of exact order $p^{a-1}$ is a primitive finite principal-unit character of conductor exponent $a$, because the ratio is cyclotomic or its inverse there. Alternatively one can pass to the maximal unramified base and compute the different in the tame-fixed local cyclotomic field. Subtracting half the field-discriminant valuation from the orbit-determinant valuation cancels all the Gauss terms $a/2$. The remaining terms give (1), since
$$
                b-1+\sum_{a=2}^b e_{a-1}(b-a)
                                   =\sum_{i=0}^{b-2}p^i .
$$
Finally, for fixed $b$, $p\mid b(p+1-a_p)+(p-1)$ would force $b a_p=b-1$ by Hasse once $p$ is large. This is impossible for $b\ge2$. The positive factors $b-a+1$ are then also prime to $p$. This proves the fixed-depth assertion.

The critical test uses the actual orbit lattice with index (1); the maximal local integer ring has additional elements even for $b=2$. A global bound for the coordinates $q_b$ at the other finite primes that would force the original ordinary derivative to be nonzero for infinitely many study primes remains open.
