# The exact global height cost of arbitrarily many Fourier digits on the original rational Mordell–Weil plane

Fix $A:y^2=x^3+225$, a fixed old torsion translation $U$ of prime order as in the [full ordinary division fiber](2026-12-13-the-exact-valuations-of-every-two-sided-fourier-coefficient-of-the-full-original-ordinary-division-fiber.md), and any nontorsion $Y\in A(K)$ for $K=\mathbf Q(\sqrt{-3})$. In particular $Y$ may be any nonzero integral combination of the original independent rational points. Let $N=p^b$ on that strong split ray, $W_0=[N]U$, $W=Y+W_0$. Take a character primitive on both ordinary lines with label $S\in A[N]$. Use the [fixed coordinate derivative tests](2026-12-13-one-moving-chord-recovers-the-exact-miller-radical-and-fixed-coordinate-derivatives-recover-arbitrarily-many-simultaneous-conductor-digits.md), with completed zeta constant $c=c_S$ and
$$
 B_S(V)=\frac{y(V)+y(S)}{x(V)-x(S)},\quad
 P_0=1,\quad P_{m+1}=D_VP_m+B_SP_m,\quad
 G_m=\frac{c^m-P_m(W,S)}{c^m-P_m(W_0,S)} .
$$
Thus $G_m$ is exactly the multiplicative error when one uses the $m$ coordinate derivatives in place of the degree-two chord recovering the true radical.

There exists $\delta_{A,U}>0$ independent of $Y,p,b$ such that, for sufficiently large $p$ and every $1\le m<\delta_{A,U}N^2$, the actual error is nontrivial and satisfies
$$
 mb\log p-\log 2\ \le\ h(G_m)\
 \le mb\log p+O_A\big(m(1+\widehat h_A(Y)+\log(m+2))\big).             \tag{1}
$$
The implied constant is independent even of the fixed choice of torsion translation. In particular for fixed $Y,m$ the two-sided $mb$ digits cost $mb\log p+O_{A,Y,m}(1)$ in the absolute height, without an unspecified common factor to recover.

## Poles in the torsion label

Work first in characteristic zero with an indeterminate point $S$, keeping $V$ fixed away from $O$ and the two-torsion. The chord has poles as a function of $S$ only at $O,V$. Its apparent pole at $-V$ is removable, also along the entire anti-diagonal away from two-torsion on the product. The invariant differentiation $D_V$ therefore creates no poles away from these two divisors and increases the diagonal order by at most one. Multiplication by $B_S$ increases either pole order by at most one. Inductively $P_m(V,S)$ has pole order at most $m$ at each of $O,V$ as a function of $S$. This bound at $O$ also follows from the Laurent series below.

Use the logarithm parameter $t$ at $S=O$, so $x(S)=t^{-2}+O(t^2)$ and $y(S)=-t^{-3}+O(t)$. Direct expansion gives
$$
 B_S(V)=t^{-1}+x(V)t+O(t^2),\qquad
 P_m(V,S)=t^{-m}+m x(V)t^{-m+2}+O(t^{-m+3})\quad(m\ge1).
$$
Indeed the leading coefficient is constant, the next coefficient is zero, and multiplication by $B_S$ adds $x(V)$ to the coefficient in degree $-m+1$ at the next step. Differentiation in $V$ of the first two coefficients is zero. Because $Y$ is nontorsion and $W_0$ torsion, $x(W)\ne x(W_0)$ and both evaluations are away from two-torsion. It follows that
$$
                       P_m(W,S)-P_m(W_0,S)
$$
is a nonzero rational function of $S$ for every $m$, having at most $3m$ zeros counted with multiplicity. Its coefficients lie in the fixed field $K(U)$, for all $Y\in A(K)$.

The two primitive unit coordinates of $S$ give a $K$-orbit of cardinality $\gg_A \varphi(N)^2$ by the CM torsion image, and extension to $K(U)$ loses at most its fixed degree. This is the same primitive orbit used in the [height of the completed zeta constant](2026-12-13-a-degree-two-correction-to-the-genuine-fourier-radical-and-two-conductor-lengths-of-simultaneous-miller-precision.md). Since $\varphi(N)\ge N/2$, the orbit size exceeds $3m$ in the asserted range after fixing $\delta_{A,U}$. Hence the displayed difference is nonzero at every such primitive label. The denominator in $G_m$ is nonzero by its valuation at $p$.

## The two height bounds

On the ray, the reduction of $Y$ at either study place lies in $A(\mathbf F_p)$, whereas Frobenius acts as $2$ on $U$. Thus $W,W_0$ both have an old prime component at every place over $p$. The integral derivative argument in the preceding test gives $G_m\in1+p^{mb}{\cal O}$ above both study places. Since $G_m-1\ne0$, its product formula at all these places implies $h(G_m-1)\ge mb\log p$. The addition inequality for heights gives the lower bound in (1).

For the upper bound put $L=x(V)-x(S)$ and write $P_m=A_m/L^m$. Starting with $A_0=1$, one may use ordinary polynomials in $x(V),y(V),x(S),y(S)$ satisfying
$$
 A_{m+1}=L D_V A_m+\big(y(S)+(1-2m)y(V)\big)A_m .
$$
Here $D_Vx=2y$, $D_Vy=3x^2$, so $\deg A_m\le2m$ and the sum of absolute coefficient values grows by a factor at most $C(m+1)$ at each step. This last assertion follows by differentiating a monomial of degree at most $2m$, then multiplying by $L$ or the displayed linear polynomial. The same total degree and logarithmic coefficient bound $O(m\log(m+2))$ hold for the pair $(A_m,L^m)$. Applying the polynomial height bound to numerator and denominator in projective coordinates gives
$$
 h(P_m(V,S))\ll_A m\big(1+\widehat h_A(V)+\widehat h_A(S)+\log(m+2)\big)
$$
at $V=W,W_0$. Here the heights of each of the coordinates $x,y$ are bounded by a fixed multiple of $1+\widehat h_A$, by the Weierstrass equation and the usual $x$-height comparison. At these arguments $L\ne0$ since $S$ is of $p$-power order and $W_0$ is of different order, while $W$ is nontorsion. The two terms from $\widehat h_A(W_0),\widehat h_A(S)$ thus vanish, and $\widehat h_A(W)=\widehat h_A(Y)$.

Finally $(c^m-P_m(W,S):c^m-P_m(W_0,S))$ is a linear image, with coefficients $0,\pm1$, of the single joint point $(1:c^m:P_m(W,S):P_m(W_0,S))$. Its height is at most
$$
       m h(c)+h(P_m(W,S))+h(P_m(W_0,S))+\log2 .
$$
Both coordinates use the same $c^m$, so only one copy of its height occurs. The two-sided completed zeta estimate $h(c)=\log N+O_A(1)$ now proves (1). This computes the height cost on the fixed rational Mordell–Weil plane. The native conductor-dependent numerator need not belong to that plane, and the estimate asserts no cross-prime nonvanishing for its strict class.
