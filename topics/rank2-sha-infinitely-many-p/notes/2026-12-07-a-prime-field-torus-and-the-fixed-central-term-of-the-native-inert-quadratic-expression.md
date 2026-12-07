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
