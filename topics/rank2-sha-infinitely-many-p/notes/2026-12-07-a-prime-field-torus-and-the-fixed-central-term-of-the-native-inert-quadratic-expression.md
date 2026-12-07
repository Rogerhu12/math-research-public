# A prime-field torus sum and an exact quadratic expression for the native inert coefficient at 37

Use the fixed conductor, marking, strict variable and signs of the [integral polynomial and divided Frobenius formula](2026-12-07-an-integral-half-length-polynomial-and-a-divided-frobenius-identity-at-thirty-seven.md). In particular $E:y^2=x^3+1$, $p=6k+5$ is sufficiently large and inert, $q=p^2$, $M=(p-1)/2$, $Y$ is the original strict variable, $j=1,3$, $e_T=-w_j(T)^p$, and $a_T=\mathcal E_1^*(T)$. Let $\mathcal T$ be the full original conductor marks, and take one representative of each $\mu_6$ orbit when writing $T\in\mathcal T/\mu_6$. Put
$$
 v=y^2=1+x^3,\qquad t=1/v,\qquad
 t_T=y_T^{-2},\qquad p_T=a_T y_T/x_T^2,\qquad b_T=e_T y_Tx_T .
$$
All three values on a marked orbit are independent of its representative. There are $d=1296$ distinct $t_T$, all finite and nonzero. They remain distinct at sufficiently large good primes. Let $B$ be the integral polynomial of (1) of the preceding note. Define $P_p$ by the simultaneous conditions
$$
 \begin{split}
 P_p(t)&=- (1-t)^{-1/2} B\bigl(t/(1-t)\bigr)\pmod{t^{M+1}},\\
 P_p(t_T)&=p_T\qquad(T\in\mathcal T/\mu_6),\qquad
 \deg P_p\le M+d .
 \end{split}                                                       \tag{1}
$$
These conditions specify a unique polynomial. For each marked orbit let
$$
 Q_T(t)=\frac{P_p(t)-p_T}{t-t_T},\qquad
 K_j=\sum_T b_Tt_T,\qquad
 N_{p,j}(t)=K_jP_p(t)^2-
           \sum_T b_T(1-t_T)t_T(t-t_T)Q_T(t)^2 .
$$
Then the native coefficient satisfies
$$
 \boxed{\quad \frac{h_{3,j}^{1/p}}{C_p^2}
       =6[t^M]N_{p,j}(t)
       =\frac{6}{p-1}\sum_{t\in\mathbf F_p^\times}
                       \left(\frac{t}{p}\right) N_{p,j}(t).\quad}   \tag{2}
$$
Here $(t/p)$ is the quadratic character. The formula applies, for instance, when $p>4d+5$ and outside the finite exclusions on the fixed markings and previous formulas. The known fixed term in this native quadratic expression is
$$
             K_j=\frac{c_{6-j}}{9u_0^2},                           \tag{3}
$$
where $u_0$ is the original dyadic orientation in the [single translated rank-zero calculation](2026-12-07-one-rational-two-torsion-translate-gives-the-original-inert-coefficient-at-thirty-seven.md). Thus $K_1\ne0$ outside finitely many primes, and $K_3=0$. The remaining square sum in (2) belongs to the original coefficient, with the signs and the same $P_p$ shown. Formula (3) does not prove that the complete (2) is nonzero.

## A short algebraic representative of the exact germ

Both $t_T$ and $p_T$ are invariant under $\mu_6$, and the distinctness follows because $t$ is the quotient map by this group. The set of pairs $(t_T,p_T)$ is stable under arithmetic Frobenius, including the values of the second coordinate: for any fixed $n>1$ congruent to $1$ modulo the orders of the marks, the division identity gives $a_T=(D\log\psi_n)(T)/(n(1-n))$ in characteristic zero, with $D=d/dz$ and all functions and the differential defined over $\mathbf Q$. Thus the interpolation in (1) is defined over $\mathbf F_p$. To construct it one may add $t^{M+1}$ times the polynomial of degree $<d$ specified by the $d$ marked values to the indicated Taylor truncation. This proves existence, uniqueness and descent. The coefficients $e_T$ and the later sums still use the genuine chosen marking and residue field.

Write
$$
 Z_{\rm sh}=(x^2/y)P_p(1/y^2),\qquad
 \Xi_{\rm sh}=-y^p\sum_{T\in\mathcal T}
              e_T (Z_{\rm sh}-a_T)^2\,r_T\,dz,\qquad
 r_T=(y+y_T)/(x-x_T).
$$
In the parameter $x=s^{-2}$, $y=-s^{-3}(1+s^6)^{1/2}$, set $u=s^6$. Then $t=u/(1+u)$ and $x^2/y=-s^{-1}(1+u)^{-1/2}$. Consequently (1) gives the complete required $s^{-1}B(u)$ germ modulo $O(s^{3p+2})$. By the Fay formula and the integral coordinate proof, the residue of $\Xi_{\rm sh}$ at $O$ is exactly $h_{3,j}^{1/p}/C_p^2$. The construction only uses the prescribed local germ for this residue; no global primitive property of $Z_{\rm sh}$ is asserted. At each fixed conductor mark the numerator $Z_{\rm sh}-a_T$ vanishes and the possible simple pole disappears. The differential is invariant under $\mu_6$ by the same weights as (13) of the preceding note. Thus it descends to a rational differential on the fixed split torus in coordinate $v$, regular away from zero and infinity.

## The fixed templates and the residual divided squares

For $i=0,1,2$ put $\beta_i=\sum_{T\in\mathcal T}e_T a_T^i r_T\,dz$ and define $E_i(v)\,dv=y(x^2/y)^{2-i}\beta_i$. Since $p\equiv-1\bmod6$, the mark scalars $e_T=-w_j(T)^{-1}$ come from fixed algebraic numbers. The three functions are explicitly
$$
 \begin{split}
 E_0(v)&=\frac{v-1}{v}\sum_T\frac{b_T}{v-v_T},\\
 E_1(v)&=\sum_T\frac{b_T(1-t_T)p_T}{v-v_T},\\
 E_2(v)&=\sum_T\frac{b_T(1-t_T)p_T^2}{v-v_T},\qquad v_T=1/t_T.
 \end{split}                                                       \tag{4}
$$
These sums run over $\mathcal T/\mu_6$. Indeed $x_{\nu T}=\nu^{-2}x_T$, $y_{\nu T}=\nu^{-3}y_T$, $e_{\nu T}=\nu^{-1}e_T$ and $a_{\nu T}=\nu^{-1}a_T$. The expansions of $\beta_0,\beta_1,\beta_2$ on one six-element orbit are $6e_Ty_Tx_T x/(X-X_T)$, $6e_Ta_Tx_T^2 y/(X-X_T)$ and $6e_Ta_T^2 y_T x^2/(X-X_T)$ respectively, all multiplied by $dz$, with $X=x^3$. Now $dv=6x^2y\,dz$, giving (4).

By construction
$$
 \Xi_{\rm sh}=-v^M\bigl(E_0(v)P_p(t)^2-2E_1(v)P_p(t)+E_2(v)\bigr)\,dv .
$$
In each orbit's numerator the difference between $(v-1)/v$ and $1-t_T$ is $(v-v_T)/(v v_T)$. Completing the square therefore gives the exact Laurent polynomial
$$
                    \Xi_{\rm sh}=-v^{M-1}N_{p,j}(1/v)\,dv.         \tag{5}
$$
Taking the residue at infinity and accounting for the ramification index six at $O$ proves the coefficient identity in (2). Since $\deg N_{p,j}\le 2M+2d$ and $p>4d+5$, the only exponent of $N_{p,j}$ congruent to $M$ modulo $p-1$ is $M$. Orthogonality on $\mathbf F_p^\times$, with $t^{-M}=(t/p)$, proves the discrete formula. Equivalently every Laurent exponent of $v\,\Xi_{\rm sh}/dv$ lies strictly between $-(p-1)$ and $p-1$. A single Cartier operation on (5) retains only its $dv/v$ coefficient, with the usual $p$th root. The large-prime restriction here is an explicit support bound. Neither interpolation at the marked orbits nor the pole bound makes the sequence of polynomials $P_p$ independent of $p$.

## Identification of the fixed term on the original marking

In characteristic zero, summing all six representatives gives $6K_j=\sum_{\mathcal T} e_T x_T/y_T$. At the three points $D_\alpha=(\alpha,0)$, $\alpha^3=-1$, the addition law and $a_{D_\alpha}=0$ give
$$
 \frac{x_T}{y_T}=\frac13\sum_{\alpha^3=-1}
                   \alpha^{-1}a_{T+D_\alpha}.
$$
Indeed $\sum\alpha^{-1}=0$ and $\sum\alpha^{-1}y_T/(x_T-\alpha)=3x_T/y_T$. In the normalization based at $D_0=(-1,0)$, write $D_\alpha=[v']D_0$, $v'\in\mu_3$. Then $\alpha=-v'$ and $\alpha^{-1}=-\rho(D_\alpha)$ for the dyadic character $\rho([v']D_0)=(v')^{-1}$. With $e_T=-w_j(T)^{-1}$ the two minus signs cancel. If $\mathcal L_j^\vee=\sum w_j(T)^{-1}\mathcal E_1^*(z+T)\,dz$ is the genuine dual-weight completed-zeta sum, this gives $6K_j=(Q_\rho\mathcal L_j^\vee/dz)(O)/3$.

Use the characteristic-zero identity $Q_\theta\mathcal L_{6-j}=2u_0^2\mathcal L_j^\vee$ from the translated formula. Direct dyadic convolution gives $\rho*\theta=3\mathbf1_{\{O\}}-\mathbf1_{E[2]\setminus\{O\}}$. The complete translation sum on $\mathcal L_{6-j}$ is zero because the three nonzero dyadic weights have sum zero. Thus $Q_\rho Q_\theta\mathcal L_{6-j}=4\mathcal L_{6-j}$. Evaluating at the identity proves (3). The quadratic terms remaining in (2) need an arithmetic comparison as $p$ varies before the nonzero central value $c_5$ could imply a conclusion about the usual primary group at infinitely many primes.


## Two independent leading coefficients for the actual two-curve comparison

For $m=0,\ldots,M$ write $u_m=[t^m]P_p$. The two actual native outputs in (2), for $j=1,3$, depend affinely on their **shared** $u_M,u_{M-1}$ for large $p$, after fixing all lower $u_m$. Their $2$ by $2$ coefficient matrix is the reduction of a fixed nonsingular algebraic matrix. This does not allow varying either input of the original functions. It means that simultaneous vanishing prescribes one specific pair of values once the lower coefficients are given.

To see this, expand the orbit formula as $N_{p,j}=A_jP_p^2-2B_jP_p+C_j$ in rational functions of $t$, using
$$
 A_j=K_j-\sum_T\frac{b_T(1-t_T)t_T}{t-t_T},\qquad
 B_j=-\sum_T\frac{b_T(1-t_T)t_Tp_T}{t-t_T}.
$$
They are regular at zero. In characteristic zero put $P_\infty=y\zeta(z)/x^2$ in this coordinate, and $D_j=A_jP_\infty-B_j$. For every fixed $r$, $P_p\bmod t^{r+1}$ agrees with the reduction of $P_\infty\bmod t^{r+1}$ once $p$ is sufficiently large: the missing entry $k_0$ in the integral formula goes to infinity, and the remaining binomial coefficients are reductions of the characteristic-zero ones. Thus a variation $s t^{M-r}$ through the mod $t^{M+1}$ input changes the right-hand side of (2) by $12s[t^r]D_j$, provided $2(M-r)>M$. If a polynomial satisfying all the marking conditions is wanted after this comparison, one reinterpolates its terms above degree $M$; these cannot affect (2).

By (4), $tD_j=E_0P_\infty-E_1$. The fixed Fay identity identifies
$$
 D_j(t)=\tfrac16 y(z)\sum_{T\in\mathcal T}e_T F_{-T,2}(z).
$$
Indeed the sum of the $F_{-T,2}$ is $\zeta\,\beta_0/dz-\beta_1/dz$. Write $V_{j,r}=[z^{6r+3}]\sum_Te_TF_{-T,2}$. Since $y=-z^{-3}+O(z^3)$ and $t=z^6+O(z^{12})$, the two rows $([t^0]D_j,[t^1]D_j)$ are obtained from $(V_{j,0},V_{j,1})$ by the same invertible triangular transformation. The [Bannai–Furusho–Kobayashi expansion, Theorem 3.2](https://arxiv.org/pdf/0807.4007) expresses $V_{j,r}$ as $A^{-1}\sum_Te_Te^*_{1,6r+4}(-T,0)$, with $A$ the lattice area divided by $\pi$. These double-index numbers are absolutely convergent sums of $\bar z/z^{6r+4}$ over the appropriate translated lattice. Grouping the six generators of each ideal gives a common nonzero period factor for each column times the following Euler values.

Write $\omega=(-1+\sqrt{-3})/2$. For $m=4,10$, take the unique generator $\alpha=a+b\omega\equiv1\bmod 2\sqrt{-3}$ of each integral ideal coprime to $f$. The congruence is $a$ odd, $b$ even and $a+b\equiv1\bmod3$. This choice is possible and unique because the six units map bijectively to $(\mathcal O_K/2\sqrt{-3})^\times$. Let $\eta(2)=1+\omega$ on $\mathbf F_{37}^\times$, cyclic with generator $2$, and put
$$
 L(m,j)=\sum_{\alpha}\eta\big((a+10b)/(a+26b)\big)^j
                            \frac{\bar\alpha}{\alpha^m}.
$$
The two residues of $\omega$ at $37$ are $10,26$. The original twist character is $\eta$ or $\eta^{-1}$ on the ratio. Indeed the local extension obtained by extracting a sixth root of $37$ is totally ramified of degree six at each split place, and the product character is trivial on the rational diagonal. The latter follows also from $\psi_{37^j}((n))=\psi_0((n))$ for rational positive integers coprime to the conductor, by the conjugate split factors and the common value $-\ell$ at inert primes. A primary generator contributes no base-character factor. Thus the columns of $(V_{j,r})$ are proportional to the corresponding columns of $(L(6r+4,j))$ using one common orientation (the index $1$ is $1$ or $5$, and $3$ is $3$). Each individual value is nonzero by its absolutely convergent Euler product. The following elementary bounds also separate their ratios in both orientations.

For $|\alpha|\le50$ the lower and upper endpoints after multiplying the real part of the sum by $10^{12}$ are as follows. The full sums are real because conjugation pairs the generators and inverts the ratio character.

| $m$ | $j$ | lower | upper |
|---:|---:|---:|---:|
| 4 | 1 | 939978979118 | 939978979827 |
| 4 | 3 | 1078788828188 | 1078788828897 |
| 4 | 5 | 996824457078 | 996824457787 |
| 10 | 1 | 1000289722158 | 1000289722868 |
| 10 | 3 | 1000000631558 | 1000000632268 |
| 10 | 5 | 999710452478 | 999710453188 |

The primary lattice coset has Voronoi cell area $6\sqrt3$ and circumradius $2$, by scaling the Eisenstein lattice by $2\sqrt{-3}$. For $R=50$ the absolute tail is at most
$$
 \frac{2\pi}{6\sqrt3(m-3)}(1+2/R)^{m-1}(R-2)^{3-m}.
$$
In fact a point $z$ in the cell at $|\alpha|>R$ has $R-2<|z|\le(1+2/R)|\alpha|$. Integrating $|z|^{1-m}$ over the entire exterior gives the bound, which is below $0.015$ for $m=4$ and $10^{-12}$ for $m=10$. The table therefore gives
$$
 L(4,j)L(10,3)-L(4,3)L(10,j)<0\qquad(j=1,5).
$$
All entries of the jet matrix are algebraic by their rational-mark expressions. Its nonzero determinant remains nonzero except at finitely many primes. This proves the claimed independence for the two original curves. The table can be recomputed by the following integer summation, with a lower and upper rounding for each real summand.

```python
from itertools import product

scale = 10**12
indices = [(m, j) for m in (4, 10) for j in (1, 3, 5)]
lo = dict.fromkeys(indices, 0)
hi = dict.fromkeys(indices, 0)
log37 = {pow(2, i, 37): i for i in range(36)}


def multiply(x, y):
    a, b = x
    c, d = y
    return a*c - b*d, a*d + b*c - b*d


def power(x, n):
    ans = (1, 0)
    while n:
        if n % 2:
            ans = multiply(ans, x)
        x = multiply(x, x)
        n //= 2
    return ans


count = 0
for a, b in product(range(-58, 59), repeat=2):
    norm = a*a - a*b + b*b
    if norm > 2500 or a % 2 != 1 or b % 2 or (a+b-1) % 3:
        continue
    u, v = (a+10*b) % 37, (a+26*b) % 37
    if not u or not v:
        continue
    count += 1
    phase = (log37[u] - log37[v]) % 6
    for m, j in indices:
        num = multiply(power((1, 1), (phase*j) % 6),
                       power((a-b, -b), m+1))
        num_real = scale * (2*num[0] - num[1])
        den = 2 * norm**m
        lo[m, j] += num_real // den
        hi[m, j] += -((-num_real) // den)

assert count == 712
for key in indices:
    print(*key, lo[key], hi[key])
```


## The two actual endpoint inputs in the fixed comparison

Keep the natural $B$ in (1) and put $N=(p-2)/3=M-k_0$, $k_0=(p+1)/6$. Let $L_N(u)=[\log H(u)]_{\le N}$, with the same formal expansion at zero as in the integral formula. These two inputs are
$$
 u_M=(-1)^{M+1}B(-1),\qquad
 u_{M-1}+M u_M=(-1)^M B'(-1).                                  \tag{6}
$$
Indeed $[t^m]P_p=-[u^m](1+u)^{m-1/2}B(u)$ for $m\le M$ by the change of variable $t=u/(1+u)$ in the residue; at $m=M,M-1$ the relevant powers reduce to $-1,-2$. Since $B$ has degree at most $M$, these coefficients give (6). Its fixed lower-polynomial contributions are
$$
 B_0(-1)=(-1)^{k_0}c\big(q_p(2)/3-1\big),\qquad
 6B_0'(-1)=-c(-1)^{k_0}-B_0(-1).
$$
The latter follows by differentiating $B_0$ in (1) of the integral formula. In $B=B_0+c u^{k_0}L_N$ the two remaining inputs are exactly $L_N(-1)$ and $L_N'(-1)$, with invertible diagonal multipliers. These are actual truncations, and the derivative here is the derivative of the Taylor polynomial.

There is a single critical fiber for both quantities. Define $d_0=3M+1$, let $A_H$ be (9) of the preceding note and put
$$
 A(x)=-cA_H(-x),\qquad Q(w)=\frac{A(1-w)-1}{w^{M+1}},
 \qquad \mathscr L_p(w)=\sum_{i=1}^{p-1}w^i/i.
$$
Then $A(0)=0$, $A(1)=1$ and $A'=(c/2)(1-x^3)^M$. In particular $Q$ is a polynomial of degree $p-1$ with nonzero constant. It is separable: the three finite critical values of $A$ are the distinct cube roots of unity (use $A(\omega x)=\omega A(x)$), and the root $w=0$ of $A(1-w)-1$ has exact multiplicity $M+1$. With the sums taken over all the geometric zeros of $Q$ in the chosen algebraic closure, the true endpoint values are
$$
 L_N(-1)=-\sum_{Q(w)=0}\mathscr L_p(w),\qquad
 3L_N'(-1)=\sum_{Q(w)=0}w^{p-1}-d_0 .                           \tag{7}
$$
To prove these evaluations, factor $H(-s^3)=\prod_{\gamma:A(\gamma)=0}(1-\gamma s)$, using its constant one and the formula for $A_H$. Truncating the logarithm through $s^{p-1}$ gives the polynomial identity $L_N(-s^3)=-\sum_\gamma\mathscr L_p(\gamma s)$. Its value and derivative at $s=1$ use $\gamma\mathscr L_p'(\gamma)=(1-\gamma)^{p-1}-1$, valid also by continuity as a polynomial identity. The sum of any polynomial of degree strictly less than $d_0$ over a complete fiber of $A$ does not depend on the fiber: the Newton sums up to that degree are determined by the leading coefficients before the constant term. Therefore change from the fiber $A=0$ to $A=1$ in both evaluations. The elementary reflection $\mathscr L_p(1-w)=\mathscr L_p(w)$ follows by reducing $(1-w^p-(1-w)^p)/p$; both sides of the polynomial lift expression are integral. The removed root $w=0$ contributes zero to both sums. This gives (7).

The same degree-$p-1$ polynomial has a fixed central coefficient and a known order-six torsion mark:
$$
 [w^M]Q=-\tfrac12,\qquad Q(3)=0,\qquad
 Q(w)+3^{-M}w^{p-1}Q(3/w)=-w^M .                               \tag{8}
$$
Here the mark comes from the point $(2,3)$ of order six on the given model. Its double is $(0,1)$, whose completed zeta value vanishes by cubic symmetry. Zeta duplication then gives $a_{(2,3)}=-1$ from $0=2a_{(2,3)}+3\cdot2^2/(2\cdot3)$. Hence $R(2,3)=C_p(1/3)^p$ and $A_H(2)=C_p$, giving $A(-2)=1$ and $Q(3)=0$ (exclude $p=2,3$). Also $Q(1)=-1$. To see the reciprocal identity, write $b_i=[w^i](w^2-3w+3)^M$. Differentiation gives $(M+1+i)[w^i]Q=-(c/2)b_i$, and $b_{2M-i}=3^{i-M}b_i$. For $i\ne M$, the two derivative denominators are negatives of one another modulo $p$, yielding the reciprocal identity off its central term. Evaluating at $w=1$ identifies the central coefficient as stated. The root $w=3$ alone supplies a term $\mathscr L_p(3)=-3q_p(3)+2q_p(2)$ in the logarithm sum and a term one in the derivative sum. The other roots contribute in (7); no fixed-degree field for those roots or nonvanishing of the complete native expression follows from (8).
