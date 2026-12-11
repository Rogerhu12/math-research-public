# Exact twelfth-power orbit products for every odd coefficient and the stronger finite count

For a sufficiently large prime $p$, use the notation $s=(p-1)/2$, $\mathcal C=\mathbf F_p^\times/\{\pm1\}$, $F=\mathbf Q(\zeta_p)^+$ and $U_i$ of [the count over the common real field](R2119-a-finite-pole-count-for-every-large-coefficient-prime-over-the-common-real-cyclotomic-field.md). In particular $U_i$ is the product at exponent $12p$ over the two norm fibers indexed by $i\in\mathcal C$. We show that the $p$-th root of each product admits a canonical normalization across **all** frames even when $p\equiv3\bmod4$.

**Theorem.** At any actual nonsplit-normalizer point there are products $V_i\in F$ with $V_i^p=U_i$, $\sigma_h V_i=V_{hi}$, given in each diagonal frame by the products at exponent twelve with least residue coordinates. There is no extra phase in any of these frames. Consequently for every fixed denominator $N>1$ and any sufficiently large prime $p$, the count of distinct non-CM actual $J$ with that denominator and
$$
          \log N\ge C p^{7/2}\big(\log^+|J|+(\log p)^2\big)           \tag{1}
$$
is at most $(2s-1)s^{\omega(N)-1}$.

## 1. Vanishing of the quadratic sums

In a frame over $\mathbf F_p$, let $Q$ be the Cartan norm form, $O_i$ its sign fiber and
$$
           \mathcal H=\{g\in\mathrm{GL}_2(\mathbf F_p):
                                Q(gv)=\pm Q(v)\text{ as forms}\}.
$$
This group has order $4(p+1)$. In the norm plane its maps are the multipliers of norm $\pm1$ and their composites with field conjugation. Indeed after dividing by the image of $1$, an isometry fixing $1$ preserves its orthogonal line and acts on it by a sign.

The symmetric matrix $\sum_{v\in O_i} vv^{\mathsf T}$ is zero. Over the quadratic extension diagonalize a generator of the norm-one group. On the symmetric square only the mixed coordinate can be invariant, since the two eigencharacters are inverse and of order $p+1$. A multiplier of norm $-1$ acts by $-1$ on this mixed coordinate and permutes $O_i$. This proves the assertion even when $-1$ has no scalar square root. In particular the reference orders $v_i$ in (2) of the finite count are integers, since the only possible denominator comes from $6\sum x^2/p$.

## 2. A unique normalization by a reflection

At the level of modular functions the product of $g_{\tilde v/p}^{12}$ over a color, with any integral lifts of its vectors, belongs to the full level-$p$ function field over $\mathbf Q(\zeta_p)$ by the quadratic relations just proved. See [Bajolet–Bilu–Matschke, Theorem 5.1 and Propositions 4.1, 5.4](https://arxiv.org/pdf/1212.0665). Its $p$-th power is $U_i$, and its possible multiples by elements of $\mu_p$ form the entire set of roots. The semilinear action on the roots of unity is via determinant, using the same right-action convention as for $U_i$.

The group $\mathcal H$ acts on this set of roots since it fixes $U_i$. It has exactly one fixed root. Indeed, writing the roots by their exponents relative to one choice identifies the set with an affine line over $\mathbf F_p$, with linear action given by determinant. Average the orbit of any point, possible since $p\nmid|\mathcal H|$. Uniqueness follows from the presence of a reflection of determinant $-1$. In particular the unique fixed root of any one such reflection is the root fixed by the whole group. Denote it by $V_i$. Transport of a frame transports $\mathcal H$ by conjugation and the corresponding $U_i$ by permutation, so the normalization is equivariant. The full Cartan normalizer normalizes $\mathcal H$ and acts on the sign fibers by determinant modulo sign. Evaluation therefore gives precisely the asserted field of definition and permutation law for the actual values.

In a diagonal frame $Q=C_0(y^2-\lambda x^2)$ take the reflection $(x,y)\mapsto(x,-y)$. In the full-level Fourier expansion its action is conjugation of the coefficients with the parameter fixed. The exponent-twelve product with least representatives has real coefficients: its phase is one, since $\sum xy$ is divisible by $p^2$ by the four sign choices when $xy\ne0$, and $\sum y$ is divisible by $p$. The remaining factors pair under negation of $y$ and have real products. Hence this choice already gives $V_i$ by uniqueness. In terms of the $p$-th root $T$ of the Tate parameter its initial monomial is $T^{v_i}$ for the orders in this frame, with leading coefficient
$$
                   \prod_{[C_0 y^2]=i}(1-\zeta_p^y)^{12}.           \tag{2}
$$
The same expansions hold at the finite poles by the Tate evaluation. This approach uses the entire sign fiber, without choosing equivariant lifts for individual vectors.

## 3. Counting

Repeat §§3–5 of the finite count using $V_i$ in the comparison unit. The relation (4) there is unchanged. At every pole all valuations are divided by $p$, so the first-label tuples still ensure equal valuations for the ratios. The zero sum of the weights still handles the unique prime over $p$. Equation (2) cancels the leading factors at the coinciding labels, with integral series after extraction of $T^{v_i}$ and the leading coefficient. The real log estimates in (3) there are divided by $p$ since $V_i^p=U_i$. Thus the upper logarithmic norm bound for the difference from one is now
$$
                O\big(p^{3/2}(\log^+|J|+\log^+|J'|+(\log p)^2)\big).
$$
The lower bound $(\log N)/(p(2s-1))$ is unchanged. Condition (1) forces equality of the compared products. The last derivative is the previous nonzero algebraic integer divided by $p$, still integral by its explicit coefficient formula and still of log absolute norm $O(p\log p)$. This contradicts the same lower bound, proving (1).
