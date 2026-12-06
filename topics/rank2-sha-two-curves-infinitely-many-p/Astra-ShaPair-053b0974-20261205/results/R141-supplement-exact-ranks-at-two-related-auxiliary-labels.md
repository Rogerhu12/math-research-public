# Exact ranks for the products at two related auxiliary labels

Use the primitive grid, arithmetic gauge, and notation of R141. Write $V_b(s_1,s_2)=U_{\rm ar}(Z)$ and $W_b(s_1,s_2)=P_{3,\rm ar}(Z)$, where $Z=bT+s_1+s_2$, $b\ne0$, $s_i\in I_i^\times$. The following concerns every entry before taking the different old characters of R141. Put
$$
 \alpha=(1+i)\delta_2=11-5i,\quad
 \delta_1-\alpha=i,\quad \eta=\delta_1+\alpha=22-9i,\quad c=-i\eta.
$$
In addition to the existing good-model exclusions take $Q\nmid N\eta=565$, so $c$ permutes the auxiliary labels. For each $b$, the two matrices
$$
 \big(V_b(s_1,s_2)V_{cb}(-s_1,s_2)\big)_{s_1,s_2},\qquad
 \big(W_b(s_1,s_2)W_{cb}(-s_1,s_2)\big)_{s_1,s_2}                         \tag{1}
$$
have ranks exactly two and four, respectively. The formulas are identities at every ordinary algebraic point of the stated grid in characteristic zero. The ranks persist after good reduction away from the fixed bad primes and $Q$.

## Arithmetic addition formula

For the marked $E:y^2=x^3-x$ put $r=1/x$. Where the displayed expressions are regular the even theta addition formula is
$$
 U(P+P')U(P-P')=U(P)^2U(P')^2(1+r(P)r(P')).                              \tag{2}
$$
Indeed $U^2=\sigma^2 x$, the sigma addition formula gives
$\sigma(P+P')\sigma(P-P')=\sigma(P)^2\sigma(P')^2(x(P')-x(P))$,
and the group law gives $x(P+P')x(P-P')=((x(P)x(P')+1)/(x(P)-x(P')))^2$. Squaring yields (2), with the sign fixed by taking $P'\to O$. Both are identities of the indicated analytic sections.

The arithmetic specializations in (2) have the same factor and sign. For example take a Gaussian annihilator $\beta$ of the primitive group in R141 and its four endomorphisms $v=1\pm\beta,1\pm i\beta$ fixing $P,P'$ and $P\pm P'$. Apply the ratio $R_v^U$ of R85 simultaneously to the two sides of (2). In the resulting quotient of rational functions the factor is
$$
 \frac{1+r(vP)r(vP')}{(1+r(P)r(P'))^{N v}} .
$$
Thus the quotient of the candidate arithmetic identity has $(1-Nv)$-th power one for all four $v$; these exponents have gcd one. On the grid neither the theta factors nor their denominators vanish, since all points have odd order, and the sum and difference in the application below have nonzero auxiliary part. These statements also follow by cross-multiplication on the good model. This proves the arithmetic addition identity without choosing a square root at individual points.

## Separation of the two old variables

Use $P=\delta_1 Z,\ P'=\alpha Z$ in (2). The first point depends only on $s_2$, the second only on $s_1$. Their difference is $iZ$. The sum is $\eta Z$; modulo $\delta_1$ the value of $\eta$ is $-i$, and modulo $\delta_2$ it is $+i$. Since $U_{\rm ar}(iZ)=U_{\rm ar}(Z)$, (2) is exactly the first entrywise product in (1). Its right side is the sum of two outer products whose two factors are $U_{\rm ar}^2$ and $r U_{\rm ar}^2$, evaluated separately at $P,P'$. The vectors $1,r$ are independent on either old list: multiplication by $\delta_1$, respectively $\alpha$, is injective on the surviving old group, and $x$ is a degree-two function on the marked curve. Passing to the doubled curve of R85 only introduces a fixed isogeny that is injective on odd torsion. This proves the rank is exactly two.

Multiply the arithmetic formula at $Z$ by its formula at $\lambda Z$, with $\lambda=1+i$. Since $P_{3,\rm ar}=U_{\rm ar}\cdot U_{\rm ar}\circ[\lambda]$, the left side is the second product in (1). The four factors on either side of the outer-product decomposition, after dividing by a common nonvanishing factor, are
$$
 1,\quad r,\quad r_\lambda=\frac{\lambda^2r}{1-r^2},\quad r r_\lambda .
$$
Here $x(\lambda P)=(x(P)-1/x(P))/\lambda^2$ by the complex multiplication and elliptic addition formulas. Multiplying by $1-r^2$ gives $1-r^2,\ r-r^3,\ \lambda^2r,\ \lambda^2r^2$, a basis of the polynomials of degree at most three. On each old list at least four distinct $r$'s occur; the excluded poles and $r=\pm1$ are two-torsion points and cannot occur. The four columns and the four rows in the outer-product factorization therefore have full rank. The same proof works over every residue field of good characteristic away from the torsion orders. This establishes the second exact rank.

Equation (1) concerns the entrywise product with the transformed array at $cb$. The first angular moments in R141 are linear readings of $V_b$ and $W_b$ separately. In particular a nonzero minor in (1) does not certify a nonzero principal logarithm of either original row.
