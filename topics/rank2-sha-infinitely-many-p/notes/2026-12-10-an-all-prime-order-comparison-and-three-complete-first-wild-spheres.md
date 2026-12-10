# An all-prime order comparison and the complete first wild rows at 17, 29 and 41

Let $E_T:y^2=x^3+225$, $E_R:y^2=x^3+5625$ and $K=\mathbf Q(\sqrt{-3})$. Use the primitive integer-valued definite table $W$ for $E_T$ with $W(2,3)=2$. There is a characteristic-zero comparison valid at **every inert prime $p>5$**, including primes dividing an old normalization. Write $Y=\gamma-1$ for a generator of the wild anticyclotomic group and $S=Y^2/(1+Y)$. With the two signed distributions of [the all-sphere quadratic moment](2026-12-10-an-integral-quadratic-moment-on-every-even-sphere-of-the-original-definite-table.md), one has
$$
 \operatorname{ord}_{Y=0}\Theta_T(S(Y))
       =\operatorname{ord}_{Y=0}\mathscr L_{225}(Y).                 \tag{1}
$$
In particular the $17$-, $29$- and $41$-primary subgroups of the usual Tate–Shafarevich group of $E_T/\mathbf Q$ are all finite. The proof also gives a test for finiteness at any depth for the other inert $p>5$.

## The order over the characteristic-zero local ring

First, the integral polynomial construction of the all-sphere note, through its (5), uses only the tree, the two rational old vectors, $p>5$ and the common centering. It applies at every prime under consideration. Its constant terms are
$$
 \Theta_i(0)=-(p+1)f_i(1)/6,\qquad f_T(1)=0,\qquad f_R(1)\ne0 .
$$
The nonzero root for the reference follows from its positive complex central value, with all the local trivial toric lines retained.

To compare at the same $p$, use the two primitive interpolation formulas as in (6) of the all-sphere note, this time cross-multiplied. Over a finite coefficient field at $p$, they give
$$
 \Theta_T(S(Y))^2\,\mathscr L_R(Y)\mathscr L_R(\iota Y)
   =c_p u_p(Y)\Theta_R(S(Y))^2\,
                  \mathscr L_T(Y)\mathscr L_T(\iota Y),             \tag{2}
$$
where $\iota Y=(1+Y)^{-1}-1$, $c_p$ is a nonzero scalar and $u_p$ is a bounded unit with inverse bounded after scaling. Here is why the old exclusions for an *integral* period ratio can be discarded in this equation. Both curves have good reduction and CM character unramified at $p$. Their local representations at $p$ have the same unramified parameters with trace zero. The isomorphism of the curves scales their invariant differentials by a unit: $5625/225=25$ and $5$ has a cube root in $\mathbf Q_p^\times$, since $p\equiv2\bmod3$. Use it to transport the marked local Lubin–Tate module, its Tate generator and the signed local generator from one row to the other. Any remaining change of the signed basis is by a unit of the Iwasawa algebra, including the inverse-character copy. At exact order $p^{2m-1}$ the two Coates–Wiles factors therefore cancel in pairs after cross multiplication. On the definite side the study-place matrix coefficient, signed cyclotomic factors, torus indices and generator convention agree at that level. Each old nonsplit place sees a trivial character: at three its value on the ramified uniformizer has order dividing both $2$ and $p^{2m-1}$. The old local pairings and Betti period ratios are fixed nonzero factors. A fixed algebraic factor may have nonzero $p$-valuation and still has $Y$-order zero. The compatibility of normalized CM $L$-values follows either from algebraicity of CM periods in the normalized ratios or by evaluating the constant period ratio at a common nonzero high character; each representation has nonzero values at sufficiently deep characters of this parity. Thus the primitive equalities hold at all the characters of this parity, including the ones where either numerator vanishes. Clear the finitely many scalar denominators for this fixed $p$. Uniqueness for bounded series at infinitely many finite characters then gives (2). This comparison uses the quotient across the two CM curves and the individual formulas of [Burungale–He–Kobayashi–Ota, Theorems 4.9(b) and 4.14](https://arxiv.org/pdf/2408.13932).

For the Selmer step one works at the augmentation in the characteristic-zero DVR $K_p[[Y]]$. The assumptions in [Agboola–Howard, Introduction, Proposition 3.4 and Theorems 3.6, 4.2, 4.3](https://arxiv.org/pdf/math/0401124) are a rational CM elliptic curve with maximal order and a good inert $p>3$ in the present setting. The signed local direct sum is the theorem of [Burungale–Kobayashi–Ota](https://annals.math.princeton.edu/2021/194-3/p08). In particular (S1) and (S2) in [the signed Bockstein comparison](2026-12-09-the-supersingular-mixed-regulator-and-the-signed-bockstein-of-the-coefficient-225-curve.md) apply here without requiring the angular graph or its normalizations. The specialization of the minus complex gives the ordinary Bloch–Kato finite condition at $p$. Away from $p$ the characteristic-zero local fiber is acyclic. The dimension of the usual Selmer group over $K$ with $K_p$ coefficients is at most the $Y$-order of the signed Rubin series. For a zero Selmer space its order is zero, since there are then no nonunit elementary divisors in that DVR.

Apply this last assertion to $E_R$. The analytic rank-zero theorem gives finite usual primary groups and rank zero over $\mathbf Q$ from $L(E_R,1)\ne0$. The second summand upon quadratic base change is the $-3$ twist, rationally $3$-isogenous to $E_R$. Thus its usual $K_p$-linear Selmer group over $K$ vanishes. In (2) both reference factors now have order zero. The substitution $\iota$ preserves order, so division of the two equal orders by two gives (1). In particular $[S]\Theta_T\ne0$ gives $\operatorname{ord}_Y\mathscr L_T=2$. Its usual Selmer dimension over $K_p$ is already at least two from the independent rational points. Equality implies finite usual primary group by the Kummer sequence. Conversely, in the finite case the full signed Mordell–Weil height is nondegenerate by the signed Bockstein proof (S2)–(S4); the height argument there assumes only good inert $p>5$. This gives order two. Consequently, for every such $p$, the whole usual primary group is finite exactly when for **some** $m\ge1$,
$$
 p^{2m-1}\nmid \sum_{k=1}^{(p^{2m-1}-1)/2} k^2 h_m(k).             \tag{3}
$$
No assertion about the integral order of the primary group is used in this implication.

## Reading all of the first wild row

The [Actions certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/48457710550) ran [the exact table script](../scripts/verify_original_225_gaussian_axis_parity.py) at commit <code>3392d4ad6e1b4574018f18414c197accd8354a1f</code>, job <code>148849919951</code>. It first re-isolated the rational Hecke line, scaled it to be primitive and checked its integer eigenvalue equations on the 182 old coordinates. The three primes are $1\bmod4$, so choose $c\in\mathbf Z/p^2$ with $c^2=-1$. In the local model on $\mathcal O_K/p^2$, $a+jb$ acts by $z\mapsto az+c\,\overline{bz}$. Enumerate all $a,b\in\mathcal O_K$ with $N a+N b=p^2$ except those for which both coordinates are divisible by $p$. Their images modulo $p^2$ are free cyclic lines: at least one of the columns at $1,\omega$ is a unit modulo $p$, and the determinant vanishes modulo $p^2$. The script checked that all $p(p+1)$ lines occur exactly twelve times and that all twelve representatives give the same old weight.

For a unit generator $z$ of such a line, take the $\omega$ coefficient of $(z^{p^2-1}-1)/p$ modulo $p$. This kills rational scalars and the tame subgroup and gives an isomorphism from the remaining wild group to $\mathbf F_p^+$. Indeed on $1+p(a+b\omega)$ the map is $b\mapsto-b$. Conjugation reverses the coordinate. The scalar $c$ has no wild coordinate, so $j$ gives the centered inversion. Each $k$ occurred exactly $p+1$ times in the distinct-line list. The sum of the old weights for each $k$ is divided by six as in the all-sphere construction. All these divisions, the total zero and the equality $h_1(k)=h_1(-k)$ were checked over the integers. The half rows in increasing $k=0,\ldots,(p-1)/2$ are

| $p$ | $h_1(k)$ | $\sum_{k>0}k^2h_1(k)\bmod p$ |
|---:|---|---:|
| 17 | $-2,-1,1,3,0,-2,-4,0,4$ | 7 |
| 29 | $4,4,-4,0,-1,0,2,1,3,-5,1,-2,0,-2,1$ | 2 |
| 41 | $4,3,-2,-2,3,-2,-1,-3,-2,-1,-3,-6,0,-2,3,-1,-1,5,1,5,4$ | 15 |

The integer symmetry forces even central rows. Each of these three full circles nevertheless contains odd noncentral rows, and in all three cases the actual quadratic moment already detects (3) at $m=1$. A different generator scales its reduction by a square in $\mathbf F_p^\times$. These finite witnesses provide neither a uniform source of noncentral oddness nor nonvanishing of the quadratic moment at infinitely many study primes.
