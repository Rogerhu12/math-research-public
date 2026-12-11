# Simultaneous nonprimitive slopes for the full Frobenius-fixed locus

Use the fundamental Eisenstein hypotheses of [the global trace comparison](R2119-a-positive-proportion-of-nonprimitive-dyadic-slopes-on-every-large-fundamental-eisenstein-factor.md). On the fine binary annuli of [the even slope theorem](R2119-even-annulus-slopes-and-a-residual-dihedral-exception-at-the-distinguished-binary-marking.md), §1, take **all** nonsplit-normalizer markings $e$ of $C[p]$ fixed by $\Pi$, where $C:y^2+y=x^3$ over $\mathbf F_2$. Write $M_\lambda(e)$ for the fine slope. Put
$$
 b_\lambda=\min(1,\min_e v_\lambda(M_\lambda(e))),\qquad
 B=\sum_{\lambda\mid2}\frac{[F_\lambda:\mathbf Q_2]}{[F:\mathbf Q]} b_\lambda.
$$
The canonical order-three marking is among them, with fine slope three times the coarse slope.

**Theorem.** For $\log p>10^7$ one has $B\ge0.006$. Thus on a common set of coefficient places of total degree at least $0.006[F:\mathbf Q]$ all these slopes are nonunits. If $p$ splits in $\mathbf Q(\sqrt{-2})$ then $B=1$. In the inert case put $a=a_3(f)$, $H=\Theta(1+\sqrt{-2})$, $g=H+H^{-1}$ as in the global comparison. For $q=[\mathbf Q(g,a^2):\mathbf Q(g)]\ge2$ one also has
$$
 B\ \ge\ \frac{\log(4/3)-(\log q)/(q-1)-(2\log2)/q}{4\log2}.       \tag{1}
$$
This exceeds $0.10$ for $q\ge1000$. The relative-degree bound requires no lower threshold on $\log p$.

## 1. Joint trace restriction

Frobenius pairs the lines of inert prime degree $\ell\nmid6p$ at **every** such $e$, giving $a_\ell(f)M_\lambda(e)\in2\mathcal O_{F_\lambda}$. If any $b_\lambda<1$, apply §2 of the even slope theorem at the minimizing marking to conclude that $p$ is inert. In this case §1 of the global trace comparison applied at a minimizing marking for each $\lambda$ gives
$$
 D=\sum_{\lambda\mid2}\frac{[F_\lambda:\mathbf Q_2]}{[F:\mathbf Q]}
              \max(0,1-v_\lambda(a-g))\le B .
$$
We prove both bounds for $D$ itself.

Set $z=(a^2-g^2)/4-1$ and $Z+Z^{-1}=z$. Both $H$ and $Z$ have all conjugates on the unit circle. As in §2 of the global comparison, the finite part of the logarithmic height of $z$ is at most $2D\log2$. In fact
$$
                    2h(Z)=h_{\rm fin}(z)\le2D\log2
$$
because at a finite place $\log^+|z|=\log^+|Z|+\log^+|Z^{-1}|$, and the two inverse heights are equal with no archimedean part.

## 2. The fourth moment

Let $X=H^2,\ Y=Z$ and $W=X+X^{-1}+4Y+4Y^{-1}=a^2-6$. Since $0\le a^2\le12$ at every real embedding, the polynomial
$$
                            P=36W^2-W^4
$$
takes nonnegative values on the joint conjugates. The constant coefficient is $-702$. By multiplication the sums of absolute coefficients of the nonconstant monomials $X^iY^j$ at $|j|=0,1,2,3,4$ respectively are
$$
                         322,\ 2176,\ 1664,\ 1024,\ 512 .
$$

Suppose $D<0.006$. Every nonconstant monomial $w=X^iY^j$ in this expansion has degree $s>10^5$. Indeed at a place over $p$ it reduces by §4 of the global comparison to the reduction of
$$
       w_0=U^{2i}V^j,\qquad U=(-1\pm2\sqrt{-2})/3,\quad
                                     V=(13\pm2\sqrt{22})/9
$$
for appropriate signs. In characteristic zero $w\ne w_0$ by absolute values for $j\ne0$, and by nontorsion of $U$ for $j=0$. The inverse of the difference has positive local height at that place over a field of degree at most $4s$, so
$$
 \log p\le4s\,h(w-w_0)\le4s\big(h(w)+h(w_0)+\log2\big).
$$
Here $h(w)\le|j|D\log2$, $h(U)=(\log3)/2$ and $h(V)<2$ by the reciprocal quadratics. With $|i|,|j|\le4$ the parenthesis is less than $14$, proving the claim on $s$.

For $j=0$ the normalized trace of $w$ has absolute value at most $1/s$ by summing primitive roots of unity. Otherwise §3 of the global comparison with $r=1-1/s$ bounds the normalized trace $\langle w\rangle$ by
$$
      r|\langle w\rangle|^2\le(\log s)/s+2|j|D\log2-\tfrac12\log r,
              \qquad |\langle w\rangle|<0.092\sqrt{|j|}.
$$
This would make the average of $P$ at most
$$
 -702+322/10^5+0.092(2176+1664\sqrt2+1024\sqrt3+1024)<0,
$$
a contradiction.

## 3. A shorter interval over the trace field

At a fixed embedding of $\mathbf Q(g)$ all $q$ conjugates $z_i$ of $z$ over the base field lie in one interval
$$
                         [-1-g^2/4,\,2-g^2/4]
$$
of length three. The discriminant $\Delta=\prod_{i<j}(z_i-z_j)^2$ belongs to the base and is nonzero. Replace the monomial columns of the Vandermonde matrix by the monic Chebyshev polynomials of this interval, of sup norm $2(3/4)^k$ in each degree $k\ge1$, with the constant one in degree zero. This leaves the determinant unchanged. Bounding by the column norms gives
$$
                      |\Delta|\le q^q\,2^{2(q-1)}(3/4)^{q(q-1)} .
$$
At finite places use $|z_i-z_j|\le\max(1,|z_i|)\max(1,|z_j|)$. The normalized sum of the finite logarithmic absolute values of $\Delta$ is at most $2q(q-1)h_{\rm fin}(z)$, since summing over the conjugates above the base counts $q$ times the height. The product formula gives
$$
    0\le q\log q+2(q-1)\log2-q(q-1)\log(4/3)+4q(q-1)D\log2 .
$$
This proves (1). These joint bounds leave the first regular coefficient at the same annuli to be controlled.
