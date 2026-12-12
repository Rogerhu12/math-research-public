# Linear growth of cubic rank over the full original torsion field without rotation hypotheses

Use $T=\mathbf Q(E_{\rm tors})$, $L$, $\eta,\varepsilon,\delta$ and $b_\varepsilon$ of [the unramified loss theorem](R2119-removing-all-large-torsion-slots-from-the-unramified-pair-column.md). For any fixed positive integer $m$, take $p$ sufficiently large in terms of $m$ and one unmodified good profile. For a fixed label $i$ use the list of classes
$$
     W(r_i^{3^s}),\quad W(z_i^{3^s}),\qquad 0\le s\le m,
$$
of [the adjacent-class theorem](R2119-successive-rotation-coincidences-force-unramified-cubic-rank-in-the-original-field.md). Write $k_r,k_z$ for the two separate dimensions modulo cubes in $T$.

**Theorem (proved).** Without imposing any equality on the rotated classes, we have
$$
 \begin{aligned}
       m &\le 3k_r+k_z+26 &&(\delta\ne\varepsilon),\\
       m &\le 3k_z+k_r+26+b_\varepsilon &&(\text{always}).
 \end{aligned}
$$
In particular at least $(m-26)/4$ dimensions survive over the entire original torsion field if $\delta\ne\varepsilon$ or $p\equiv1\bmod3$. The same holds if none of the actual large exceptional primes of sign $\varepsilon$ and residue $2\bmod3$ has three in the order of its own binary inertia.

## 1. The dimension of rotation differences

Use either of two pairs of triples
$$
                (x,y)=(z,r^3)\quad\text{or}\quad (r,z).
$$
In the first case $y_i=x_i/x_{i+1}$, and in the second $y_i=x_i/x_{i-1}$. Denote the ranks over $T$ for the first $m$ entries of each of these two columns by $k_x',k_y'$. They are bounded above by the respective full ranks in the theorem. For $t=x,y$ put $a_{s,i}(t)=[W(t_i^{3^s})]$ for $0\le s<m$ in $L^\times/L^{\times3}$.

Each column is independent over $L$ by the adjacent-class theorem, §2. With $\sigma$ the label rotation over $F_0$ set
$$
       d_t=\operatorname{rank}_{\mathbf F_3}
                   \big((\sigma-1)a_{s,i}(t)\big)_{s<m}.
$$
Then $d_t\le k_t'+3$. Indeed on the subspace killed over $T$ the difference operator has rank at most three by the commutator argument of [the cubic loss theorem, §1](R2119-bounding-the-raw-cubic-radicals-supplied-by-all-original-torsion.md). That argument precedes and does not require the nontrivial sign hypothesis. The complementary dimension is $k_t'$.

## 2. Sparse valuations

For every place $w\nmid3$ of $L$ take the row of valuations modulo three of the differences in the definition of $d_t$. All such rows span a space of dimension at most $d_t$. The rows for other cyclic choices of the two labels, up to reversing a sign, are already present by conjugating the place. A row has support of size at most two. Indeed for one label a nonzero valuation requires the residue of $t_i$ to have exact order $3^{s+1}$, which specifies the index uniquely. Hence at most $2d_y$ indices have unequal valuations modulo three in their $y$-triple at any such place, by taking the union of the supports of a row basis.

Consider any additional index $s$ for which a $y$-valuation is nonzero modulo three. At a witnessing place all three are equal and nonzero modulo three. All three $y_i^{3^s}$ thus reduce to primitive cube roots, necessarily the same one since the product is one. The $x_i^{3^s}$ reduce to the three distinct cube roots in some order by the ratio identities and product. Their $W$-valuations cannot all agree modulo three, by the local calculation in §1 of the adjacent-class theorem. That calculation uses only equality of the valuations modulo three in each triple at the chosen place. Hence some $x$-difference row has a nonzero entry at $s$. All its higher entries vanish, since the three $x_i^{3^{s+1}}$ reduce to one. These witnesses for different additional indices are independent by their distinct last nonzero positions, so there are at most $d_x$ such indices.

## 3. The surviving subspace

We have at least $m-2d_y-d_x$ independent $y$-classes unramified away from three, by divisibility of the valuations and local Kummer theory. Among them the kernel over $T$ has dimension at least $m-2d_y-d_x-k_y'$. In this kernel restriction to the rotation-fixed part costs at most three further dimensions, by the same commutator argument. The resulting classes transform by $\eta\xi$ since all three rotations of each combination coincide, where $\xi=\varepsilon\delta$ for $y=r^3$ and $\xi=\varepsilon$ for $y=z$. When $\xi\ne1$ the unramified loss theorem now gives
$$
       m\le 2d_y+d_x+k_y'+3+14+b_\xi
          \le 3k_y'+k_x'+26+b_\xi .
$$
The asserted bounds follow from the two vanishing cases of that theorem. The varying integer $m$ is chosen before the large-$p$ threshold. This argument imposes no assumption on the integral or nonintegral nature of the source.
