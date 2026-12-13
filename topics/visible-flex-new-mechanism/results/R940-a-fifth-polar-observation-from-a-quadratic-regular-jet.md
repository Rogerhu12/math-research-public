# A fifth polar observation from a quadratic regular jet

**Proved.** Use the local hypotheses of the [fractional pole calculation](./R940-a-single-exponential-price-for-two-phase-rows-at-a-pole-with-fractional-radial-curvature.md). Take one more half-turn invariant regular Codazzi field $L$ with $(\operatorname{cof}_g B):L=0$, whose central value is zero but whose quadratic Taylor term is nonzero. Its stress $\operatorname{cof}_g L$ has zero terms at degrees $\delta,2\delta$ in the radial projection, $\delta=10/3$. At degree $\delta+2$ it has a coefficient of absolute value comparable to $\mu^m m^{-\delta}$ at every sufficiently large angular frequency $2m$. This holds for every positive unequal polar tensor. For a meridian-even such field its **mean** at degree $\delta+2$ is nonzero as well. This gives an additional regular row beyond the two central tensors, as needed for two separate optical conditions.

## Homogeneous equations

Write the Cartesian coordinates as $x_1,x_2$, take $A=B(0)=\operatorname{diag}(\lambda_1,\lambda_2)$, $\lambda_1>\lambda_2>0$, and set
$$
 D=\lambda_1\lambda_2,\quad C=(\sqrt{\lambda_1}+\sqrt{\lambda_2})/2,
 \quad\mu=(\sqrt{\lambda_1}-\sqrt{\lambda_2})/(2C),\quad
 w=x_1+i x_2,\quad \zeta=C(w+\mu\bar w).
$$
Let $p=2+\delta$, $a=p/2$, $U=K_\delta/(p^2\sqrt D)$ and use the signed Fourier index $n$ for $e^{2in\theta}$. In the notation of (5) of the fractional calculation define
$$
 c_n(d)=(-1)^{|n|}\prod_{h=0}^{|n|-1}
                      \frac{h+1+d/2}{h-d/2}.
$$
In particular $c_{n+1}(p)/c_n(p)=(a+n+1)/(a-n)$ on **all** integers. The degree-$\delta$ part of $B$ is $D^2H$ with
$$
                  H=r^p\sum_{n\in\mathbb Z}
                     \frac{U\mu^{|n|}}{c_n(p)} e^{2in\theta}.
$$
We use $D^2$ for the Cartesian Hessian. By the regular expansion in that proof $L$ has no odd polynomial terms, and its parts at $\delta$ and $2\delta$ are zero since $L(0)=0$. At degree two its two rows have ordinary zero curl, and $(\operatorname{cof} A):L_2=0$. Hence $L_2=D^2P$ where $P$ is a homogeneous quartic harmonic for $(\operatorname{cof} A):D^2$. Equivalently $P$ is a linear combination of $\zeta^4$ and $\bar\zeta^4$, conjugate coefficients for a real field. The even subspace has $P$ proportional to $\Re\zeta^4$.

At degree $\delta+2$ the ordinary curl again vanishes. Indeed the connection has order one, its first fractional term has degree $\delta+1$, and both $L_\delta,L_0$ vanish. The cofactor in dimension two is linear in the entries of $B$, and the orthogonality equation is independent of the metric multiplier after clearing the determinant. Hence $L_{\delta+2}=D^2J$ with
$$
          (\operatorname{cof} A):D^2J
                     =-(\operatorname{cof}D^2P):D^2H.                    \tag{1}
$$
The homogeneous solution of degree $p+2$ is unique. The multiplier $r/R$ in the radial stress pairing has no contribution to the term of degree $\delta+2$ for the same vanishing reasons. Thus its desired coefficient is $(p+2-4m^2)J_m$.

## Exact five shifts

First take $P=\zeta^4$. The right side of (1) is
$$
      48 C^4(w+\mu\bar w)^2
                  (\partial_{\bar w}-\mu\partial_w)^2 H.
$$
This follows by the rank-one Hessian of $\zeta^4$ and the identity
$i\sqrt{\lambda_2}\partial_1-\sqrt{\lambda_1}\partial_2
   =2i C(\partial_{\bar w}-\mu\partial_w)$.
Applying the angular inverse (5) of the fractional calculation gives
$$
 J_m=\frac{48 C^4 U}{(p+2)^2\sqrt D\,c_m(p+2)}\, T_m,\qquad
 T_m=\sum_{n\in\mathbb Z}\sum_{s=0}^4
      R_s(n)\mu^{|n|+s+|m-n-2+s|}.                                      \tag{2}
$$
The five polynomials are
$$
 \begin{aligned}
 R_0(n)&=(a+n+1)(a+n+2),&
 R_1(n)&=-2(2n+1)(a+n+1),\\
 R_2(n)&=6n^2-2a(a+1),&
 R_3(n)&=2(2n-1)(a-n+1),\\
 R_4(n)&=(a-n+1)(a-n+2).
 \end{aligned}
$$
Indeed the $n$th homogeneous monomial in $H$ can be written locally as $w^{a+n}\bar w^{a-n}$. Taking $i$ powers of $\mu$ from the first square and $j$ from the second gives output index $n+2-i-j$. For $s=i+j$ multiply the binomial coefficient product by
$(-1)^j(a+n)_{\underline j}(a-n)_{\underline{2-j}} c_{n+2-s}(p)/c_n(p)$,
where the subscripts are falling powers. The successive ratio above gives exactly the displayed polynomials. All sums in (2) converge absolutely.

## Large frequencies and the mean

For fixed $0<\mu<1$ and $m\to+\infty$,
$$
           T_m=\mu^{m-2}\left(\frac{(1-\mu^2)^4}{3}m^3+O(m^2)\right),
       \qquad T_{-m}=\mu^{m+2} O(m^2).                                  \tag{3}
$$
Indeed for each $s$ the exponents in $T_m$ are constant at $m-2+2s$ for $0\le n\le m-2+s$. The outer tails are bounded by the corresponding exponential times $O(m^2)$ using the geometric series with two powers of the distance to this interval. The quadratic coefficients of $R_s$ are $(1,-4,6,-4,1)$, giving the first result on summing the cubic main terms. In $T_{-m}$ take $-m-2+s\le n\le0$. Now the exponents are all $m+2$ and the cubic terms cancel. The computation for $P=\bar\zeta^4$ interchanges $m$ with $-m$. Since $|c_m(p+2)|\asymp m^{p+3}$ by its product, (2)–(3) give the claimed estimate for any real nonzero pair of conjugate coefficients of $P$. The upper bound holds also for complex coefficients, with a constant times their sum of moduli. In particular changes of the quadratic jet with zero central value have uniformly bounded normalized effects at either sign of frequency.

For the mean put $x=\mu^2$ and $\alpha=a(a+1)$. At $m=0$ the parts of $T_0$ for $s=0,1,2$ respectively are
$$
 \begin{split}
   A_0&=\alpha x(3-x)/(1-x)+2x(1+x)/(1-x)^3,\\
   A_1&=-2x(1+6x+x^2)/(1-x)^3,\\
   A_2&=12x^2(1+x)/(1-x)^3-2\alpha x(1+x)/(1-x).
 \end{split}
$$
For $s=0$ the three indices $-2,-1,0$ give $x(3\alpha+2)$, then the paired coefficients of $x^{k+1}$ at $k,-k-2$ are $2\alpha+2(k+1)^2$ for $k\ge1$. For $s=1$ the pair $k,-k-1$ contributes $-2(2k+1)^2 x^{k+1}$ for every $k\ge0$. The third line follows from the even polynomial and $\sum_{k\ge1}k^2x^k=x(1+x)/(1-x)^3$. Reflection $n\mapsto-n$ gives the last two parts $x A_1,x^2 A_0$. Therefore
$$
           T_0=(1+x^2)A_0+(1+x)A_1+A_2
                        =\alpha x(1-x)^2>0.                              \tag{4}
$$
Both conjugate choices give the same mean. Since $K_\delta\ne0$, this proves the even mean assertion.

At a real meridian mirror base this mean observation is independent of the mean of any even regular stress with nonzero central value. The latter has nonzero Cartesian trace by perpendicularity to the unequal positive $A$, whereas the new one starts at zero and its projected mean has a nonzero fractional coefficient by (4). Together with the singular mean of the [singular-pair proof](./R940-the-singular-polar-pair-separates-at-every-mode-including-a-radial-mean-test.md) this gives three independent radial observations whenever these three even rows occur on one background. At high frequency (3) gives a new column at degree $\delta+2$ after using the two columns for degrees $\delta,2\delta$ on the central pair. Its effects on the other central rows still need to be bounded in the moving phase equation.
