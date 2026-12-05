# R1160 — The exact charge-prime radius and complete alternate-factorial lattice

**已证明，中间结果。** The same three actual theta sections and their physical Toda determinants are used throughout.

## I. Exact radius and mixed kernel

Use the three unscaled sections of [R307, (3)](R307-jzero-three-original-sources-exact-reference-values-and-full-first-companion.md) on $E_1:y^2=x^3+1$. Write $U=\sigma^{34}P(x)$ and $\epsilon=6,0,0$ for the respective orders. Take $q=17$, normalize $v(q)=1$, and put $\rho=1/288$. The valuation bound for the same
$$
 A_N^{(1)}(x)=\sigma^{-34N}\det\big((7U)^{(i+j)}\big)_{i,j<N}
                =\sum_k a_{N,k}^{(1)}x^k
$$
is
$$
 v(a_{N,k}^{(1)})\ge
 2\sum_{i<N}v(i!)
 -\frac{N(N-1)+(34-\epsilon)N-2k}{288}.
 \tag{1}
$$
In particular its content has lower quadratic coefficient $17/288$ on the $N^2$ scale. Furthermore the two-variable kernel giving its physical Wronskian at the origin has exactly two critical mixed monomials after separate integral changes in the row and column parameter. The remaining factor extends strictly past this disk. Neither statement decides the upper quadratic coefficient of the content.

### 1. The primitive in the algebraic parameter

Put $t=x^{-1/2}$ with $t=z+\cdots$ and $L(t)=z$. Then
$$
 L'(t)=\sum_{i\ge0}b_it^{6i}=(1+t^6)^{-1/2},\qquad
 b_i=(-1)^i4^{-i}\binom{2i}{i}.
$$
Integrating $\frac{d}{dt}\zeta(L(t))=-t^{-2}L'(t)$ gives
$\zeta(L(t))=t^{-1}-\sum_{i\ge1}b_i t^{6i-1}/(6i-1)$, with constant zero by oddness. Therefore
$$
 C_k=[t^{6k}]\log(\sigma(L(t))/t)
 =\frac1{6k}\left(b_k-\sum_{i=1}^k\frac{b_i b_{k-i}}{6i-1}\right).
 \tag{2}
$$
Write $\kappa=34C_3$. It is a $17$-unit. Indeed, in (2) for $k=3$ only $i=3$ has a denominator divisible by $17$, and $b_3=-20/64$ is a unit.

We prove the stricter estimate
$$
 v(34 C_k)+\frac{6k}{320}\ge\frac1{16}\qquad(k\ne3).
 \tag{3}
$$
For $k\le240$ no $6i-1$ for $1\le i\le k$ is divisible by $17^2$: the first such $i$ is $241$. Thus if $17\nmid k$ then $34C_k$ is integral. When $17\mid k$ and $17\mid6i-1$, one has $i\equiv3$ and $k-i\equiv14\bmod17$. Doubling $k-i$ produces a carry, so $17\mid b_{k-i}$ and the entire parenthesis in (2) is integral. Since $k<289$ the factor $34$ pays for $1/k$. For $k=1,2$ in fact $v(34C_k)\ge1$, and for $4\le k\le240$ we have $6k/320\ge24/320>1/16$. For $241\le k<289$ the losses from $6k$ and $6i-1$ are at most one and two, respectively, so the left side is at least $1-1-2+6k/320>1/16$. For $k\ge289$ it is at least
$$
 1+\frac{6k}{320}-2\log_{17}k-\log_{17}6,
$$
which is increasing there and exceeds $1/16$ at $289$. This proves (3).

Let $v(\tau)=1/288$, $v(\tau')=1/320$. Since $v(n!)\le n/16$, (3) gives
$$
 \left(\frac{\sigma(L(T))}{T}\right)^{34}
       =e^{\kappa T^{18}}B(T),\qquad
 B(\tau't),\ B(\tau't)^{-1}\in\mathcal O[[t]]^\times .
 \tag{4}
$$
The exponential at $k=3$ is integral at $\tau$, since $18/288=1/16$. The coordinate $t=x^{-1/2}$ is an integral formal parameter on the unit model. Indeed, for $u=-x/y$ one has $u=t/\sqrt{1+t^6}$, an integral strict change at $17$. By the elementary height-two logarithm argument in [R1152, Section 4](R1152-the-fixed-and-inert-content-of-the-actual-theta-toda-polynomials.md), $L(\tau t)/\tau$ and its inverse are integral. In addition $L(\tau t)/(\tau t)$ is a multiplicative unit. Pulling (4) back by the strict inverse and removing this multiplicative unit shows that $(\sigma(\tau z)/(\tau z))^{34}$ and its inverse are integral. The same arguments give $(\tau z)^2x(\tau z)$ integral with constant one; the R307 polynomials then give $\tau^{-\epsilon}U(\tau z)$ integral. Apply R1152 (6) to obtain (1). As $0\le k\le17N$, Legendre's formula gives the stated lower coefficient. To transfer to $E_{17}$ use R1152's fixed homogeneity exponent $\{N(N+33-\epsilon)-2k\}/6$ once.

### 2. A two-variable normal form with an explicit strict radius

Let $F(s,t)$ be the formal group law in the algebraic parameter just used. It is integral. It satisfies $\omega F(s,t)=F(\omega s,\omega t)$ for every sixth root $\omega$, by the automorphism of $E_1$ and the choice of the linear term. Thus $F(s,t)-(s+t)$ starts in total degree at least seven, and $L(F(s,t))=L(s)+L(t)$. Set
$$
 V(T)=T^{34}P(T^{-2}).
$$
It is an integral polynomial with first term $T^\epsilon$. Formula (4) gives the exact unscaled identity
$$
 U(L(s)+L(t))=
 e^{\kappa s^{18}}e^{\kappa t^{18}}
 e^{18\kappa(s^{17}t+st^{17})}\,\mathcal G(s,t),
 \tag{5}
$$
where
$$
 \mathcal G=V(F)B(F)\exp\left(\kappa
 \left[F^{18}-s^{18}-t^{18}-18(s^{17}t+st^{17})\right]\right).
$$
The degree-eighteen part inside the last brackets is integral and divisible by $17$, since $\binom{18}{j}$ is divisible by $17$ for $2\le j\le16$. Its other terms have integral coefficients and degree at least $24$. After $s,t$ are scaled by $\tau'$, the logarithm coefficients are therefore of valuation at least $1/16$. The integrality of $F(\tau's,\tau't)/\tau'$ and (4) show that
$$
 (\tau')^{-\epsilon}\mathcal G(\tau's,\tau't)\ \in\mathcal O[[s,t]].
 \tag{6}
$$
In particular the coefficient of $s^it^j$ in $\tau^{-\epsilon}\mathcal G(\tau s,\tau t)$ has valuation at least $(i+j-\epsilon)/2880$. The two coefficients $18\kappa$ in (5) are units and each becomes of valuation exactly $1/16$ at scale $\tau$.

For every $N$ the initial $N$ rows and columns of the ordinary coefficient kernel $U(\tau(s+t))$ have precisely the same determinant as the initial coefficient kernel $U(L(\tau s)+L(\tau t))$. Indeed, composing each variable separately by $L(\tau s)/\tau$ applies two triangular coefficient matrices with diagonal one. The separate exponential factors in (5) likewise apply triangular matrices with diagonal one. Multiplying the resulting coefficient determinant by $\tau^{-N(N-1)}\prod_{i<N}(i!)^2$ returns the physical determinant $\det(U^{(i+j)}(0))_{i,j<N}$. Thus (5) at the critical radius may be used directly on that same determinant. It does not require an integral change of basis for any additional digit filtration.

## II. A finite-order integral lattice

Use the unit model $E_1$ and the original three sections $U=\sigma^{34}P(x)$ of R307. Let $p=17$, $Q=p^2$, $v(p)=1$, and put
$$
 B(m)=\sum_{a\ge1}\lfloor m/Q^a\rfloor,\qquad
 L(m)=v(m!)-B(m)=\sum_{a\ge0}\lfloor m/p^{2a+1}\rfloor .
$$
For every $m,N,k$, with $h_m=U^{(m)}(0)$ and $A_N^{(1)}=\sum_k a_{N,k}x^k$ in the integral R1149 normalization, we have
$$
 v(h_m)\ge L(m),\qquad
 v(a_{N,k})\ge 2\sum_{i<N}L(i)-B(34N-2k).
 \tag{A1}
$$
In addition, the actual origin determinant $\det(h_{i+j})_{i,j<N}$ has valuation at least $2\sum_{i<N}L(i)$, with the convention $v(0)=+\infty$. All statements are unconditional. The model $b=17$ is recovered by the exact coordinatewise exponent of R1152. These finite-order inequalities refine the quadratic coefficient $17/288$ at $b=1$.

### The integral series ring and its substitutions

For finitely many variables over $\mathbf Z_p$ let $\mathscr H$ be the degree-completed span of all monomials
$$
 p^{-\sum_j B(n_j)}\prod_j t_j^{n_j}.
$$
Superadditivity of $B$ gives closure under products. For each variable $t$, write $t_a=t^{Q^a}/p^{B(Q^a)}$. These elements satisfy $t_a^Q=p t_{a+1}$. The integral basis is exactly the set of products of the $t_a$ with each digit exponent in $[0,Q-1]$, using $B(n)=(n-s_Q(n))/(Q-1)$. Consequently modulo $p$ the ring is the degree-completed tensor product of the truncated polynomial algebras $\mathbf F_p[t_a]/(t_a^Q)$ over all variables and digits. Every residue of positive order has $Q$-th power zero by Frobenius.

For any $V\in\mathscr H$ with zero constant, put $V_0=V$ and successively $V_{a+1}=V_a^Q/p$. The preceding vanishing proves that each $V_a$ is again in $\mathscr H$ with positive order. Products of its digits show that the substitution $t\mapsto V$ preserves $\mathscr H$. All operations are valid degreewise. A univariate substitution whose linear coefficient is a unit gives an automorphism: on the filtration by order its matrix in the displayed integral basis is triangular with diagonal units, so one solves each coefficient successively.

### The actual sections in this ring

Use $t=x^{-1/2}$, $z=\mathcal L(t)$, $\mathcal L'(t)=(1+t^6)^{-1/2}=\sum b_jt^{6j}$, and the coefficients $C_k=[t^{6k}]\log(\sigma(\mathcal L(t))/t)$ from (2) in Part I above. The height-two logarithm calculation of R1152, Section 4, gives
$$
 v([t^m]\mathcal L)\ge-\lfloor v(m)/2\rfloor \qquad(m\ge1);
$$
here zero coefficients satisfy the bound as well. Since $B(m)\ge\lfloor v(m)/2\rfloor$, the strict $\mathcal L$ and its compositional inverse preserve $\mathscr H$.

As proved from the displayed primitive formula in Part I above, $34C_k$ is integral when $k\le240$, and is divisible by $p$ when $k=1,2$. For every $k\ge3$ we claim more generally that
$$
                   v(34C_k)\ge -B(6k-18).
 \tag{A2}
$$
This is immediate through $240$. For $241\le k<289$ the valuation is at least $-2$ and $B(6k-18)\ge4$. For $k\ge289$ the primitive formula gives $v(34C_k)\ge1-2\log_{17}k-\log_{17}6$. Here
$$
 B(6k-18)\ \ge\ (6k-18)/289-1
           \ \ge\ 2\log_{17}k+\log_{17}6-1,
$$
as is seen at $k=289$ and by increasing difference thereafter.

For any $r\ge0$ one has $B(18r)\ge v(r!)$. Indeed pair the two floors at $17^{2a-1}$ and $17^{2a}$ in Legendre's sum. Their sum is at most $\lfloor18r/17^{2a}\rfloor$. For $n\ge18$ this implies
$$
 B(nr)\ \ge\ rB(n-18)+v(r!).
$$
Together with (A2) it proves that $\exp(\pm34C_k t^{6k})$ belongs to $\mathscr H$ for $k\ge3$. For the first two coefficients ordinary $p$-integrality follows from $p\mid 34C_k$. Multiply the factors to conclude that $(\sigma(\mathcal L(t))/t)^{34}$ and its inverse are units of $\mathscr H$. Since $t^{34}P(t^{-2})$ is integral, $U(\mathcal L(t))\in\mathscr H$ and hence $U(z)\in\mathscr H$ by strict inversion. The first bound in (A1) follows by multiplying the Taylor coefficient by $m!$.

### The two-sided kernel and extraction in the very same polynomial

The trivariate series $U(\mathcal L(w)+\mathcal L(s)+\mathcal L(t))$ belongs to $\mathscr H$ by substitution. Therefore its $s^it^j$ coefficient multiplied by $p^{B(i)+B(j)}$ lies in $\mathscr H$ in the remaining variable $w$. Multiply its first $N$ rows and columns by these powers, then take their determinant. On the other hand, the substitutions $s\mapsto\mathcal L(s)$, $t\mapsto\mathcal L(t)$ are separately triangular with diagonal one in the ordinary coefficient matrices over $\mathbf Q_p[[w]]$. The unscaled coefficient determinant times $\prod_{i<N}(i!)^2$ is exactly the raw derivative determinant $W_N(\mathcal L(w))$ for $U$. Consequently
$$
 p^{-2\sum_{i<N}L(i)}W_N(\mathcal L(w))\in\mathscr H_w .
$$
Taking its constant proves the physical assertion. For the polynomial itself multiply by the unit $7^N(t/\sigma(\mathcal L(t)))^{34N}$ with $t=w$. The result is exactly $p^{-2\sum L(i)}w^{34N} A_N^{(1)}(w^{-2})$. On the coefficient of $w^{34N-2k}$ the ring permits precisely the loss $B(34N-2k)$. This proves the second bound in (A1).



### Generic content without the coefficient-extraction loss

In the unit model one in fact has
$
 v_{17}(\operatorname{cont} A_N^{(1)})\ge
 2\sum_{i<N}L(i) \qquad(N\ge0).
 \tag{A3}
$
Use the same prime-to-$17$ torsion translation and rigidification as [R1158](R1158-the-exact-inert-content-at-every-even-digit-length.md). For a good residue point away from the original zero divisor, let $P$ be its unramified torsion lift of order $n$, with $17\nmid n$. The normalized translated section is
$
 V=\sigma^{D}R_P(x,y),\qquad D=34n^2,\qquad V(0)=1,
$
where $R_P$ has integral Weierstrass coefficients and all pole orders at $O$ are at most $D$. In the parameter $t=x^{-1/2}$ the series $t^D R_P(t^{-2},-t^{-3}\sqrt{1+t^6})$ is integral. The proof of (A2) and the subsequent exponential argument apply to $D C_k=n^2(34 C_k)$ without alteration, since $n^2$ is a $17$-adic unit. Thus $V$ belongs to the same series ring $\mathscr H$ in the additive parameter. Its physical raw determinant has valuation at least $2\sum_{i<N}L(i)$.

The exact translation identity is
$
 A_N^{(1)}(x(P))=
 f(P)^N n^{-N(N-1)}\det(V^{(i+j)}(0))_{i,j<N},
$
where $f(P)$ and $n$ are units and the factor $7$ may be absorbed into $f$ as in R1158. These residue fibers omit only finitely many points of the supersingular special fiber. If a polynomial coefficient had smaller valuation, its primitive reduction would be nonzero at one of the remaining fibers, contradicting this inequality. This proves (A3). The bound concerns the entire polynomial; saturation or an upper estimate at $17$ still requires a separate argument.


## III. The updated quadratic coefficient in the same height bound

The improvement from the radius $1/288+1/1200$ in R1152 to the exact radius $1/288$ pays an additional $N^2/1200+o(N^2)$ at $17$ in the unit model. The original model's homogeneous factor remains counted once, as in [R1153](R1153-the-exact-archimedean-and-net-quadratic-budget-of-theta-toda.md). Thus the optimistic quadratic coefficient of that same upper bound, after also paying the two ordinary primes $7,13$, becomes
$$
 C_{\rm new}=\log(4\gamma_1)+
 \frac{L'(1,\chi_{-3})}{L(1,\chi_{-3})}
 -\frac43\log2-\frac19\log17.
$$
Without the two additional ordinary payments the bound has the same extra $\log7/3+\log13/6$ as R1153. Indeed its former coefficient of $\log17$ was $197/1800$, and the added payment on the scale $H=N(N-1)/2$ is $\log17/600$.

The coefficient remains strictly positive. With $r=\Gamma(1/3)/\Gamma(2/3)$, the exact period and Dirichlet formulas of R1153 give
$$
 e^{C_{\rm new}}=
 \frac{816\pi e^{\gamma_{\rm Euler}}}{2^{5/3}r^6\,17^{1/9}}>1 .
$$
For example, the log-convexity estimate $r\le12^{1/3}$ proved there, $2^{5/3}<4$, $17^{1/9}<3/2$, and $\pi>3$, $\gamma_{\rm Euler}>0$ already give a strict lower bound greater than one for this displayed constant. This is the coefficient of the proved upper bound; no lower bound for the actual primitive height is asserted.
