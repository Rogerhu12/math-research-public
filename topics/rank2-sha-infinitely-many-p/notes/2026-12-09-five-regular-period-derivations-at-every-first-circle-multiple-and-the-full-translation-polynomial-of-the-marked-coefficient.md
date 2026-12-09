# Five regular period derivations at every first-circle multiple and the full translation polynomial of the marked coefficient

We use $v=x_0t^3$, $x_0=-4/27$, $W=(1-v)^{-1}$, the period solutions $A,K=tB$, and the original $Y=t^6f_2 A$ in the parameter $Z=K/A$. All periods have the normalization of [the positive-period calculation](2026-12-09-positive-period-differentials-for-both-original-coefficients-at-the-same-derivative-order.md); $f_2$ keeps the complete old marking of the coefficient-225 curve. Write $y_d=[Z^d]Y$, zero for $d<0$. These values vanish outside $6\mid d$, and $y_6$ is a fixed nonzero number. Throughout $p$ is sufficiently large and good, $\epsilon=1$ for inert $p$ and $-1$ for split $p$, $r=p+\epsilon$, $h=r/3$. The coefficients are in a fixed field unramified at the primes retained.

## A fixed family for all the first multiples

For $j=2,\ldots,6$ write
$$
 \begin{split}
 c_j&=(-1)^{j-2}(j-1)\binom6j,\quad z_j=KA^{j-1},
 \quad \mathcal D_j=(D_tz_j)^{-1}D_t,\\
 g_j&=t^6 f_2W A^{j-1}/(D_tz_j),\\
 L_{j,+}&=A^j,\qquad L_{j,-}=A^{j-2}K^2 .
 \end{split}
$$
These are regular at the actual ordinary point of the algebraic Picard–Fuchs frame, $(t,A,A',K,K')=(0,1,0,0,1)$, with $D_tz_j=1$. Here ordinary point refers to the differential equation at $t=0$ and includes the inert study primes. The two columns $(A,A')$ and $(K,K')$ satisfy the same second-order linear equation there. For any integral polynomial $R$ and all $1\le l<p$ one has the simultaneous congruences
$$
 \sum_{j=2}^6 c_j
 \big[(\mathcal D_j^{p+1})^l
       \{g_j L_{j,\epsilon}^{\,l}R(Z)\}\big]_{0}
 \equiv (l(p+1))!\,[Z^{lr}]\, R(Z)Y(Z)
 \pmod {p^5}.                                                      \tag{1}
$$
The five operators and their multipliers are independent of $p$ and $l$, except for the specified derivative order and the two displayed choices of $L$. The same objects work even when $l=p-1$.

To prove this, use the one-form $\eta_l=Z^{-\epsilon l-1}Y\,dZ$. Its initial expression can have a pole at zero. After multiplying by $z_j^{l+1}$ it is regular there and equals $g_j L_{j,\epsilon}^{\,l}dz_j$. This follows from $dZ=W\,dt/A^2$. The divided derivative before summing on the left of (1) is the residue of $R(Z)\eta_l/z_j^{lp}$. For the original coefficient use instead $R(Z)\eta_l/Z^{lp}$. Thus the transformed coefficient is obtained from
$$
 [t^{lr-6}]\,R(K/A) f_2W A^{lr}B^{-lr-1}                            \tag{2}
$$
by multiplying its integrand by $A^{-jlp}$. We estimate this interpolation over the entire range, where the individual terms of (2) need not be integral.

Take the Gauss valuation at $v_p(v)=(1+1/p)/h$, so that $v_p(t)=(1+1/p)/r\ge1/p$. Both $A,B$ and their inverses have Gauss valuation zero; $A-1$ has valuation at least $1/p$. In fact for either period $F$ its first $h-1$ coefficients are integral and $v_p(F_i)+i/h\ge0$ for all $i$, by [the first Newton edges](2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md). On the present disk the contribution from $1\le i<h$ thus has valuation at least $(1+1/p)/h$, and that from $i\ge h$ has valuation at least $i/(ph)\ge1/p$. The old function, $W$ and $R(K/A)$ are integral on this disk. By the binomial expansion, $A^{-lp}-1$ has Gauss valuation at least one. The weights $c_j$ extrapolate polynomials in $j$ of degree below five to $j=0$. The error in the integrand after interpolation therefore has valuation at least five. Its Taylor coefficient in (2) has valuation at least
$$
                         5-(l-2/h)(1+1/p).
$$
Since $l(p+1)<p^2$, the factorial in (1) contributes exactly $l$. The resulting valuation is strictly greater than four, and is integral in the original unramified coefficient field. This proves (1). At precision $p^k$ one can use the same construction with $2\le j\le k+1$ and extrapolation at zero through degree $k-1$.

For $R=1$ let $C_{l,\epsilon}$ denote the left side of (1). Without an assumption on the usual primary group,
$$
  C_{l,+}\in p^2\mathcal O,\qquad C_{l,-}\in p^3\mathcal O .
$$
If the corresponding usual primary group is infinite, then simultaneously for every $1\le l<p$,
$$
  C_{l,+}\in p^4\mathcal O,\qquad C_{l,-}\in p^5\mathcal O .         \tag{3}
$$
Indeed $y_i$ is a fixed unit times a fixed unit to the $i$th power times $u_i^2/i!$, with $u_i$ the actual spherical derivatives. The inert congruence (7) and the ordinary measure estimate of [the full curvature recurrences](2026-12-09-the-curvature-recurrences-of-the-original-unary-theta-section-and-all-multiples-of-its-supersingular-angle.md) give $u_{lr}\in p\mathcal O$, improved to $p^2\mathcal O$ in (3). At split primes $v_p((l(p-1))!)=l-1$, compared with $l$ for the factorial in (1). The inert congruence for $u_{lr}/p$ already relates all $l$ to $u_r/p$; (3) counts no independent conditions without an additional rank calculation.

## Coefficientwise translation and the same principal determinant

Let $\lambda$ be an indeterminate. On the line of initial frames
$$
           P_\lambda=(t,A,A',K,K')=(0,1,\lambda,0,1)
$$
the solutions are $A_\lambda=A+\lambda K$ and $K_\lambda=K$. Keep the algebraic old function fixed. Then the translated local kernel has
$$
 Z_\lambda=\frac{Z}{1+\lambda Z},\qquad
 Y_\lambda(Z_\lambda)=(1+\lambda Z)Y(Z).
$$
Solving for $Z$ in terms of $Z_\lambda$ gives the exact binomial transform
$$
                  y_i(\lambda)=\sum_{d=0}^i\binom id\lambda^{i-d}y_d.
                                                                        \tag{4}
$$
At every positive size $m$, the Hankel matrix with entries $y_{a+b}(\lambda)$ is $T_m(\lambda)H_m(y)T_m(\lambda)^{\rm t}$, where the unitriangular matrix has $(a,s)$ entry $\binom as\lambda^{a-s}$. This follows by multiplying the two binomial expansions and using Vandermonde. Thus its principal determinant is exactly the same rational determinant for all $\lambda$.

Formula (1) holds coefficientwise in $\mathcal O[\lambda]$ at $P_\lambda$, with $Y,Z$ on its right understood as $Y_\lambda,Z_\lambda$. Indeed the Gauss estimate used in (2) remains valid with $\lambda$ of norm one: $K=tB$ has valuation at least $1/p$, so $A+\lambda K-1$ still has valuation at least $1/p$. Its constant coefficient is one. All required truncated coefficients are polynomials in $\lambda$, and $D_tz_j=1$ at every $P_\lambda$. This establishes (1) on the very translation line that preserves the determinant (4). Only the original marked point $\lambda=0$ is assumed to satisfy the arithmetic hypothesis giving (3).

The characteristic-$p$ direction on this line can also be computed. As a vertical derivation the $p$th iterate $V=D_t^p$ acts by the same linear matrix on each of the two columns of the frame. At $t=0$ the matrix follows from $A=A(x_0t^3)$ and $K=t B(x_0t^3)$. In the inert case the unique nonzero entry reads $b=(p+1)!x_0^h A_h\bmod p$ from $D_t^{p+1}A(0)$; the other three entries vanish by the degree classes modulo three. In the split case it reads $b=p!x_0^hB_h\bmod p$ from $D_t^pK(0)$. The first Newton edge gives $b\ne0$. These computations are made by reducing actual derivatives of the regular equation; an individual Taylor coefficient may have a denominator $p$. They give
$$
 V|_{t=0}=
 \begin{cases}
 b(A\partial_{A'}+K\partial_{K'})&p\text{ inert},\\
 b(A'\partial_A+K'\partial_K)&p\text{ split}.
 \end{cases}                                                        \tag{5}
$$
The old finite étale base has trivial vertical derivative. At inert $p$, $V z_j=0$ on the line $P_\lambda$, and $D_t z_j=1$ there. The characteristic-$p$ change-of-derivation identity from the positive-period note therefore gives $\mathcal D_j^p=b\,\partial_\lambda$ on this line, for all five $j$. This is tangent to the line, so restricting iterative applications of $\mathcal D_j^p$ there also gives the corresponding powers of $b\partial_\lambda$. This description concerns the characteristic-$p$ vector field; its divided characteristic-zero evaluations in (1) retain higher digits.

For the first inert multiple the complete first nontrivial translated polynomial can now be given without derivatives of any new frame:
$$
 \frac{(p+1)!\,y_{p+1}(\lambda)}{p^2}
 \equiv \frac{(p+1)!\,y_{p+1}}{p^2}
 -\!\!\sum_{\substack{6\mid d\\6\le d<p}}
       \frac{y_d}{d(d-1)}\lambda^{p+1-d}\pmod p .                   \tag{6}
$$
In fact all $d<p$ terms have $y_d$ integral, and for $2\le d<p$ one has $\binom{p+1}{d}/p=(-1)^{d-2}/(d(d-1))\bmod p$. The relevant degrees are even, $(p+1)!/p=-1\bmod p$, and the constant-term precision follows from (3). In particular the coefficient of $\lambda^{p-5}$ is a unit for every sufficiently large inert $p$. The average over $\lambda\mapsto\zeta\lambda$, $\zeta^{p+1}=1$, retains just the marked constant term of (6). More generally terms of $\lambda$-degree at least $5p$ in $(l(p+1))!y_{lr}(\lambda)$ vanish modulo $p^5$: for $d\le lr-5p$ the ratio $(l(p+1))!/d!$ supplies at least five powers of $p$, and the Hurwitz derivatives are integral. Thus the simultaneous interpolation gives the whole translated polynomial to its stated precision and explicitly retains the nonnative directions. An additional arithmetic relation on the actual determinant, or a nonzero marked coefficient for infinitely many primes, remains to be established.
