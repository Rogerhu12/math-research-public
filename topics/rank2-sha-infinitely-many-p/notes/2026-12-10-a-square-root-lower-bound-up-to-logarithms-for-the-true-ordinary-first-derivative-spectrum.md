# A square-root lower bound up to logarithms for the true ordinary first derivative spectrum

Use the fixed surface and the genuine reduced $p-1$ opposite-ray lifts in the [finite-field mass theorem](2026-12-10-a-uniform-power-lower-bound-for-the-finite-field-mellin-support-of-the-true-first-ordinary-ray.md), together with the individual logarithmic digits of the [first derivative theorem](2026-12-10-many-nonzero-ordinary-tame-logarithmic-derivatives-in-the-actual-residue-field.md). There are two sharper uniform conclusions. The mass functions for the original numerator and the reference remain jointly independent up to distinct CM norms $c\sqrt{p/\log p}$. For either one of the two sections $S$, set $s(P)=S_{\bar\pi}(P)\bmod\pi$ and take $m(P)$ to be its first logarithmic residue-class integral. For each $\epsilon>0$ the combined family
$$
         s([\alpha]P),\quad m([\alpha]P)^p,\qquad
     N\alpha\text{ distinct},\quad
     N\alpha\le c_{S,\epsilon}\frac{\sqrt p}{(\log p)^{5/2+\epsilon}}
                                                                    \tag{1}
$$
is linearly independent over $\overline{\mathbf F}_p$ for every sufficiently large good split prime. In particular the actual mass has $\gg\sqrt p/(\log p)^{3/2}$ nonzero tame coefficients. The actual first derivative, and each $m^p+c\,s$, has at least
$$
                         \gg_{S,\epsilon}
                         \frac{\sqrt p}{(\log p)^{7/2+\epsilon}}     \tag{2}
$$
nonzero tame coefficients. The projections and nonvanishing here are in the residue field.

## Counting the points that reach a component leaving the curve

Let $\mathcal T$ be the set of the $p-1$ original nonzero rigidified lifts on the punctured dual line. Suppose its points lie on a curve $Z$ of degree $D$ in the fixed very ample polarization of the ruled surface. The fixed map $\Phi=\Phi_2$ permutes $\mathcal T$. For each irreducible horizontal component $C$ of $Z$ of degree $e$, the marked Riemann–Hurwitz and projection formulas (4)–(5) of the mass theorem say
$$
                         \deg_H(\Phi^jC)\gg 4^j/e .
$$
Only the horizontal components meeting the punctured surface are needed. It follows that some image leaves $Z$ in at most $J\ll\log(2D)$ steps, since $e\le D$.

Consider the union of the horizontal components for which $\Phi C$ is already outside $Z$, and intersect this union with $\Phi^{-1} Z$. Call the resulting finite set $B$. The two curves have no common component by construction, so the *one-step* Bézout bound gives $|B|\le4D^2$. Starting at a point of $\mathcal T$ on any horizontal component and following that component up to just before its first exit shows that one of $\Phi^jP$, $0\le j<J$, belongs to $B$. Every one of these points still belongs to $\mathcal T$. On $\mathcal T$ each iterate is a bijection; hence at most $|B|$ of the original points enter $B$ at a specified time $j$. The vertical components cover at most $O(D)$ further original points. Therefore
$$
                            p-1\ll D^2\log(2D).                      \tag{3}
$$
In particular the curve cut out by a mass relation, whose degree is at most a fixed multiple of the maximum norm, gives the first assertion. The argument works for a joint relation in $C$ and $V$ because their top fiber coefficients are independent, as proved in the mass theorem.

## Eliminating the first digits with two coprime CM degrees

For $p\nmid N\beta$ write $q_\beta=(\bar\beta^{1-p}-1)/p\bmod\pi$. There is a generator $\beta$ of an ideal of split rational prime norm with
$$
                     N\beta\le(\log p)^{2+\epsilon},\qquad
                                  q_\beta\ne0.                       \tag{4}
$$
For the proof choose one generator for each split rational prime below $Z_0=(\log p)^{2+\epsilon}$, and assume every conjugate generator is a Teichmüller unit modulo $\pi^2$. Choose $k_0=\lfloor\log(p^2/16)/\log Z_0\rfloor$ distinct such primes in all possible ways. Products of the corresponding conjugate generators are distinct by unique ideal factorization. Each has absolute value at most $p/4$ in the complex embedding, so distinct products remain distinct modulo $\pi^2$: the shortest nonzero element of this ideal has absolute value $p$. The number of products is at most $p-1$ by the Teichmüller assumption. On the other hand the number of split primes is $\gg Z_0/\log Z_0$, and the binomial lower bound gives log count at least $(2(1+\epsilon)/(2+\epsilon)+o(1))\log p$. This contradiction proves (4).

Keep $\gamma=17$ as a rational endomorphism. It has norm $289$ and is coprime to $\beta$, since $17$ is inert in $K$. In the three rows of the first derivative proof use $t=1,\beta,\gamma$ in place of $1,\beta,\beta^2$. In each row the endomorphism in the summands is $\alpha t$. The same three columns annihilate $(b(P)+c,1,-1/B(P))$ at each true lift. It remains to check that their determinant is nonzero with this choice, since the positive degrees need no longer be in their previous order.

Write $\Sigma=\operatorname{supp}(\operatorname{div}_0 S)$, so $1\le|\Sigma|\le90$ in the good special fibre. If the largest occurring norm has a nonzero moment coefficient at $\alpha_0$, the highest fiber term again reduces, up to nonzero factors, to the determinant of the rows $(1,\text{constant}+q_t,H_{\alpha_0t})$. In its expansion $H_{\alpha_0\gamma}$ has coefficient $\pm q_\beta\ne0$. This function has a pole absent from $H_{\alpha_0}$ and $H_{\alpha_0\beta}$. Indeed, for any $B_0\in\Sigma$ the fiber $[\gamma]^{-1}B_0$ has $289$ distinct points. Multiplication by $\beta$ is injective on that fiber, so at most $2|\Sigma|+1$ of its points are in $\Sigma$, map into $\Sigma$ by $\beta$, or equal the origin. Lift any other point under $[\alpha_0]$. At this lift $H_{\alpha_0\gamma}$ has a pole of nonzero residue, while both other terms are regular. This argument uses the zero divisor of the actual old section.

If the largest pure mass norm strictly exceeds the largest moment norm, assign the middle column to the row with the largest of $1,N\beta,N\gamma$. These three norms are distinct. In the other two rows the leading minor is proportional to $H_{\alpha_a t_1}-H_{\alpha_a t_2}$ for $t_1=1$ and $t_2$ equal to either $\beta$ or $\gamma$, where $\alpha_a$ is the largest moment norm representative. A pole of the second outside the first exists because the size of the inverse image of $\Sigma$ increases by $Nt_2$ and the only further possible pole is the origin. The chosen $t_2$ has norm at least seven. This establishes nonvanishing in both cases. If all moment coefficients are zero, use the mass bound directly.

The determinant has at most a single vertical pole over the origin, by the cancellation at the old points in $f_{\alpha t}H_{\alpha t}$. Its maximal pole order at infinity is now bounded by
$$
                      (\max N\alpha)(1+N\beta+289).
$$
Therefore (3)–(4) prove (1), decreasing the positive constant when necessary. Counting distinct split prime norms as in the mass theorem proves (2). These are lower bounds on the number of nonzero first logarithmic twists for each ordinary study prime. The central derivative corresponds to one specified tame character.