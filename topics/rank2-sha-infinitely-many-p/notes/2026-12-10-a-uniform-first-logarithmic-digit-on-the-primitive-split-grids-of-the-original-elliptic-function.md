# A uniform first logarithmic digit on the primitive split grids of the original elliptic function

Let $F=f=C/U=P_{225}(x^3)/x^{45}$ be the original function on $E_1:y^2=x^3+1$. For each good inert rational prime $p>7$ put $K=\mathbf Q(\sqrt{-3})$ and normalize $v_p(p)=1$. Let $q\notin\{2,3,5,7,p\}$ be split in $K$, with $q=\beta\bar\beta$. Choose generators $P,Q$ of the two split kernels. Then
$$
 \#\{(x,y)\in(\mathbf F_q^\times)^2:
               v_p\log_p F(xP+yQ)>1\}\le 168p^2.                    \tag{1}
$$
This includes values with zero logarithm. All the other pairs have valuation exactly one. The bound is independent of the split prime, of the generators, and of the place above $p$. In particular a characteristic-zero nonvanishing proof is unnecessary for finding an individual first-digit unit on any grid with $q-1\ge13p$. The number of such pairs divided by $(q-1)^2$ tends to one with fixed $p$.

## The Frobenius quotient on the curve

The only poles of $F$ are the two points $x=0$. Their orders are both $42$. Indeed $P_{225}(X)$ has a simple zero at $X=0$ and degree fourteen with leading coefficient $35$. The coordinate $x$ is a uniformizer at each $(0,\pm1)$, and $P_{225}(x^3)/x^{45}$ has order $3-45=-42$. It is regular at infinity, with a zero of order six. The leading and trailing coefficients of the original [polynomial](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) remain units for $p>7$. Thus $F$ reduces to a nonconstant rational function of degree $84$, and its logarithmic differential is nonzero in characteristic $p$, by either pole of order $42$.

Let $\omega_E=dx/(2y)$ and $D=d/\omega_E$. In the function field in characteristic zero use
$$
       R_p=\frac{F^{p^2}}{[-p]^*F},\qquad W_p=\frac{R_p-1}{p}.
$$
For the good inert CM curve the square of rational Frobenius is $[-p]$ on its special fiber, by the characteristic polynomial $X^2+p$. As $F$ is rational over $\mathbf Q$, the pullback $[-p]^*F$ reduces to $F^{p^2}$. Thus $R_p$ is generically one on the special fiber and $W_p$ is integral at its generic point. Its rational reduction is nonconstant. In fact
$$
  dW_p=R_p\big(p\,D\log F+(D\log F)\circ[-p]\big)\omega_E,
  \qquad
  d\bar W_p=\big((D\log\bar F)\circ[-p]\big)\bar\omega_E\ne0 .
                                                                    \tag{2}
$$
Here the plus sign uses $[-p]^*\omega_E=-p\omega_E$; the composition in the second equality is of rational functions on the special fiber. Pullback by Frobenius preserves nonzero rational functions.

The pole degree of $\bar W_p$ is at most $168p^2$. The generic pole degree of $R_p$ is at most $84p^2+84p^2$, by multiplication and the degree of $[-p]$. Subtraction of a constant and nonzero scalar division do not increase the generic degree. The horizontal pole divisor on the smooth proper model has degree at most that same number, and the vertical divisor of $W_p$ on the sole special fiber is zero by (2). Equivalently one may clear the horizontal poles by their flat closures, restrict the resulting section to the special fiber, and bound its pole degree by the degree of that restricted divisor. This proves the bound, also if some horizontal poles specialize to the same point.

## Counting and the actual marked operator

On the primitive grid all zeros and poles of $F$ and its pullback in the expression for $R_p$ are avoided modulo $p$. Indeed these reductions have order $q$ whereas each old support point has order with primes among $2,3,5,7$. The same argument applies after multiplication by $[-p]$. Thus the values of $F$ are units and the reduction of $W_p$ gives its actual values modulo $p$ on this grid. For the last assertion one can work on the open smooth model where both $F$ and $[-p]^*F$ are units: their indicated difference is identically zero on the special fiber and hence divisible by $p$ on this open.

The $q$-division field is unramified above $p$. Its Frobenius over $K_p$ acts on every grid point $Z$ by $[-p]$, by the good reduction Frobenius relation on prime-to-$p$ torsion. Consequently
$$
        \log_p R_p(Z)=p^2\log_p F(Z)-\operatorname{Fr}_{(p)}
                                                    (\log_p F(Z)).
$$
Frobenius is an isometry, so the valuation is exactly $v_p(\log_p F(Z))$, including when this logarithm is zero. Since $R_p(Z)\in1+p\mathcal O$, the valuation is also $v_p(R_p(Z)-1)$. It follows that this valuation exceeds one exactly when $\bar W_p(\bar Z)=0$. The $(q-1)^2$ primitive grid points have different reductions. A nonzero rational function has at most its pole degree in distinct zeros, proving (1).

There is an integral consequence for the [original marked tangent](2026-12-10-the-complete-set-of-residual-congruent-split-characters-in-a-marked-elliptic-unit-tangent.md). Suppose $q\equiv1\bmod 6p^a$, and use a nontrivial $p$-power character $\chi$ in that tangent. On the full $q$-dimensional split module, $p^{-1}H_{\chi,p}$ is integral over the local coefficient ring. Its coefficient on the Weyl operator $G_{xP+yQ}$ is a unit for at least $(q-1)^2-168p^2$ pairs. The Weyl operators form an integral basis of the entire endomorphism matrix algebra here. To verify this, in the basis $v_t$ their traces vanish off the identity and $\operatorname{tr}(G_R G_{-S})=q$ when $R=S$, zero otherwise. Since $q$ is a $p$-adic unit this gives integral coefficient extraction, or equivalently additive Fourier inversion on each matrix diagonal. Thus for $q-1\ge13p$ the tangent on the full module has exact content $p$. More precisely, for a fixed $x\ne0$ its $x$th shifted diagonal consists of the additive Fourier transform in $y$ with unit phases and unit normalizing scalar. If all entries on that diagonal vanish modulo the maximal ideal after division by $p$, all its $q-1$ underlying coefficients do too. Hence this can happen for at most $\lfloor168p^2/(q-1)\rfloor$ nonzero diagonals.

This is a bound on the full matrix and the full primitive grids in their original local integral models. The trivial angular row on $v_0$, or a projection onto only the $p$-primary multiplicative characters of $x$, need not contain the entry detecting this content. Equation (1) alone places no upper bound on the common usual Selmer half-length.
