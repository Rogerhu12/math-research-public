# Positive-density split valuations and saturated Kummer blocks in the fixed multiplicative Eichler coefficients

Let $K=\mathbf Q(\sqrt{-3})$. Write $u_{n,c}$ for the fixed norm-one products of [the full Eichler primitive](2026-12-10-the-complete-eichler-primitive-and-a-fixed-cm-frobenius-encoding-of-the-original-multiplicative-coefficients.md). They use the integral degree-$90$ old table $w_c(\alpha,\beta)$ of the original antisymmetric tensor $C\otimes B-B\otimes C$. We prove that a positive-density ray of split prime ideals gives triangular valuation matrices with a fixed nonzero diagonal. Their dimensions among the first $X$ coefficients grow at least as fast as $X/\log X$. At each fixed sufficiently large inert prime the same assertion holds on arbitrarily deep prescribed progressions after the actual primitive subtraction.

## First occurrence of each split ideal

One has $w_c(\beta,\alpha)=w_c(\alpha,\beta)$. Indeed left multiplication of $Q(\alpha,\beta)$ by the integral unit $\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ sends the pair to $(-\beta,\alpha)$. Its rigidified pullback fixes evaluation at $(O,O)$. The old weight is also invariant under separate sixth roots of unity, giving the assertion, including on its zero extension. For a unit residue $b\bmod180\mathcal O_K$ define
$$
 T_{b,c}(X,Y)=\sum_{x,y\in\mathcal O_K\setminus\{0\}}
       \{w_c(bx,y)-w_c(\bar b x,y)\}X^{Nx}Y^{Ny}.
$$
Choose a degree-one generator $\lambda$ of a split prime ideal, $\ell=N\lambda$ prime to $180$, and orient the valuation towards $(\lambda)$. Then
$$
           \sum_{n\ge1}v_{(\lambda)}(u_{n,c})q^n
                  =2\sum_{k\ge1}T_{\lambda^k,c}(q^{\ell^k},q).       \tag{1}
$$
In fact $v_{(\lambda)}(x/\bar x)$ is the difference of the counts of the positive powers of $(\lambda)$ and $(\bar\lambda)$ dividing $x$. The two substitutions for $x$ give the two terms in $T$. The contributions for the second coordinate are equal by the exchange relation. Formula (1) is an identity of integral formal series and uses no averaging over the split prime ideals.

There is at least one nonzero $T_{b,c}$. The original quotient $F_{89}$ has nonzero characteristic-zero derivative by [the explicit comparison at $89$](2026-12-09-a-uniform-nonzero-return-on-every-column-divisible-by-ninety-and-an-integer-growth-bound.md), using the [two certified conductor-$90$ traces](2026-12-09-two-original-conductor-ninety-traces-at-eighty-nine-and-the-vanishing-usual-primary-group.md). We only need the graph at $c=1$ after the depth shift, where there is no inversion of the auxiliary split-prime coefficient matrix or Sturm bound. The tame grid uses $89\nmid2\cdot90$, the unit reference has nonzero augmentation, and the signed finite graph and slope factorizations are equalities for these actual levels. Thus the unscaled first sum of ordinary cyclic labels is congruent to $-90\cdot89^{h-1}F'_{89}(0)$ modulo $89^{2h-1}$ for the mixed row, and has opposite first term for the reversed row. Any fixed old clearing scalar changes the valuation by a constant. Replacing the labels by their logarithmic slopes incurs an error of valuation at least $2h-1$ before multiplication by that scalar: the finitely many graph values are integral up to a common fixed denominator, so a common constant loss in this precision is also harmless. For large $h$ the principal term survives. Equation (4) of the Eichler primitive, which is a term-by-term identity also at $89$, gives a nonzero logarithm of a quotient of fixed $u_{n,c}$. At least one $u_{n,c}$ has nonzero logarithm. A norm-one element of $K$ with nonzero logarithm has nonzero valuation at a split prime, since a norm-one unit is a sixth root of unity and inert and ramified valuations vanish. Equation (1) produces a nonzero $T_{b,c}$, possibly with $b$ a positive power of the residue of that initial prime generator.

Fix any $b,c$ with $T_{b,c}\ne0$. Let $A\ge1$ be the least first degree occurring, and let $B\ge1$ be the least second degree occurring at first degree $A$. Set $d=2[X^A Y^B]T_{b,c}\in\mathbf Z\setminus\{0\}$. For every sufficiently large prime ideal with generator $\lambda\equiv b\bmod180$, write $\ell=N\lambda$. Then one has the literal identities
$$
 v_{(\lambda)}(u_{n,c})=0\quad(n<A\ell+B),\qquad
 v_{(\lambda)}(u_{A\ell+B,c})=d.                                   \tag{2}
$$
Indeed in the $k=1$ term of (1), after substitution all larger first degrees give indices at least $(A+1)\ell+1$, and all larger second degrees at first degree $A$ give strictly larger indices. For $k\ge2$ every index is at least $\ell^2+1$. The bounds $\ell>B$ and $\ell^2>A\ell+B$ suffice.

The prime ideal theorem in the fixed ray class supplies $\gg X/\log X$ rational prime norms $\ell$ with $A\ell+B\le X$. The ideals of residue degree greater than one contribute only $O(\sqrt X)$; at each rational prime at most two degree-one orientations occur. Choose one of those with the prescribed generator. Ordering the chosen $\ell_i$ increasingly, the valuation matrix of the actual points $u_{A\ell_j+B,c}$ against $(\lambda_i)$ is upper triangular with diagonal $d$. Hence it has determinant $d^m$ for $m$ points. In particular these points are multiplicatively independent even modulo roots of unity. For $p\nmid d$, a product of their powers which is a $p^a$th power must have every exponent divisible by $p^a$. The same holds in $K(\mu_{p^a})$ since the marked valuations are unramified there when $\ell_i\ne p$. The Kummer compositum of their $p^a$th roots over that field has degree $p^{am}$.

## The true primitive quotients at an inert prime

Fix a sufficiently large inert prime $p\nmid ABd$ and an integer $k\ge2$. The conditions
$$
       \lambda=b\bmod180,\qquad A\,N\lambda+B=0\bmod p^k
$$
occur together on a positive-density class of prime ideals. Namely the local norm $(\mathcal O_K/p^k)^\times\to(\mathbf Z/p^k)^\times$ is surjective for the unramified quadratic extension, and $-B/A$ is a unit. Lift such a unit by the Chinese remainder theorem to a ray generator modulo $180p^k$, and apply the prime ideal theorem. One can require $v_p(A\ell+B)=k$ exactly by choosing the norm modulo $p^{k+1}$. For fixed $p,k$ there are again $\gg_{p,k} X/\log X$ such prime norms with $A\ell+B\le X$.

Put $n_i=A\ell_i+B$. At these indices use the same primitive quotient that occurs in the actual angular comparison,
$$
                         v_i=\frac{u_{n_i,c}}{u_{n_i/p^2,c/p}}.      \tag{3}
$$
For $p^2>A$ and all sufficiently large $\ell_i$, every term in the denominator has index $n_i/p^2<\ell_i$. At an index below $\ell_i$ no nonzero coordinate can be divisible by $(\lambda_i)$ or its conjugate, since its norm would be at least $\ell_i$. The denominators of (3) at all earlier indices have the same bound. Formula (2) therefore gives the same upper triangular valuation matrix for (3), with the same diagonal $d$. Its full Kummer degree and saturation hold at every depth $a$.

If the original derivative at this $p$ vanishes, (5) of the Eichler-primitive formula gives $v_i^{p+1}\in1+p^k\mathcal O_{K,p}$ for every index in (3). The Teichmüller part of $v_i$ has order dividing $p+1$, and its principal unit part has logarithm divisible by $p^k$. It follows that $v_i$ is a $p^{k-1}$th power in $K_p$, by the local exponential and invertibility of the $p$-power map on those roots of unity. In the preceding degree-$p^{(k-1)m}$ global Kummer extension all places over $p$ then split completely. The independence statement here is global. Its proof by split valuations does not rule out simultaneous local $p^{k-1}$th powers, which are exactly what the original bad prime forces on these marked quotients.
