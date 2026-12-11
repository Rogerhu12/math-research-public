# R2001 — One rational power series with the exact denominator of every prefix for the original angular classes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-rational-power-series-with-the-exact-denominator-of-every-prefix-for-the-original-angular-classes.md)。以下保留全部证明正文。

# One rational power series with the exact denominator of every prefix for the original angular classes

**已证明的中间结论，主问题尚未完成。**

We work with the fixed curve $E:y^2=x^3+225$. We construct a single ordinary power series over $\mathbf Q$ with positive complex radius of convergence. There are no local logarithms or varying local projectors in its definition. At each sufficiently large prime, the exact denominator of every prefix of complete blocks is determined by the valuation of the original angular derivative, and conversely. The construction uses the fixed old weights of [the Jacobian calculation](../notes/2026-12-10-removing-the-complete-cm-euler-factor-with-a-single-fixed-jacobian-logarithm.md) and the cusp calculation of [R1994](../notes/2026-12-11-two-fixed-cusp-residue-sequences-with-a-unit-reference-at-every-inert-prime-and-the-simultaneous-polynomial-content.md).

## A fixed integer law and bounded angular factors

Write $K=\mathbf Q(\delta)$, $\delta^2=-3$. For $m\ge1$ let $d_m$ be the largest divisor of $m$ prime to six for which the following identities hold in $\mathcal O_K/d_m$ for every $z$:
$$
                z^{2m}=z^m,\qquad z^m=\bar z^m.                 \tag{1}
$$
Equivalently take the gcd of $m$ with all coordinates of the two differences in an integral basis, and remove factors of two and three. Only residue classes modulo $m$ need be used. For $p>3$,
$$
     v_p(d_m)=
      \begin{cases}
        v_p(m)&p\text{ inert and }p^2-1\mid m,\\
        0&\text{otherwise}.
      \end{cases}                                                \tag{2}
$$
Indeed at a split prime the idempotent $(1,0)$ violates the second equation modulo $p$. At an inert prime the first equation on the cyclic multiplicative group requires $p^2-1\mid m$. Under that condition every unit raised to $m$ is one even modulo $p^{v_p(m)+1}$, and every nonunit has $m$-th power divisible by the same modulus, by $m\ge v_p(m)+1$.

For any rational $y$ write $\langle y\rangle=y-\lfloor y+1/2\rfloor$. Define
$$
               b_m(z)=\left\langle
                    \frac{z^m-\bar z^m}{\delta d_m^2}
                       \right\rangle\quad (z\in\mathcal O_K).
$$
These numbers belong to $d_m^{-1}\mathbf Z$ and have absolute value at most $1/2$. Indeed the coefficient of $(1+\delta)/2$ in $z^m$ is $(z^m-\bar z^m)/\delta$. This centering takes place on individual lattice points, before any angular sum or cusp extraction.

## The series

Use the forty-eight unit classes $c\bmod180$, in increasing order of their least positive representatives $c_j$, $1\le j\le48$. Write $Q=(\alpha,\beta)$ for a lattice point of the original quaternion sum, $x_Q=\alpha\beta$, $n_Q=N\alpha+N\beta$, $w_c$ for its fixed periodic integer weight, $f_c$ for the fixed CM vector, and $f_1=q+O(q^2)$. We can simplify the auxiliary cusp parameter because modularity of that parameter is unnecessary here. Put
$$
       H=\frac{q}{(1-q)f_1(q)},\qquad B=qH .
$$
Thus $H(0)=1$ and $f_1H=q/(1-q)$ has every positive coefficient equal to one. Take any positive integer $D$ clearing all coefficients of $f_1$, which exists by the finite old array formula. In particular $D/H\in\mathbf Z[[q]]$. Define
$$
 \begin{split}
      A_{m,c}&=[q^m]\left(\frac{D}{H}\right)^m
                  \sum_Q w_c(Q)b_m(x_Q)q^{n_Q},\\
      A(t)&=\sum_{m\ge1}\sum_{j=1}^{48}
                         A_{m,c_j}t^{48(m-1)+j}.                  \tag{3}
 \end{split}
$$
The denominators in block $m$ divide $d_m\mid m$. They are trivial at every prime dividing $D$ if $D/H$ has all coefficients divisible by that prime. The latter condition can always be imposed at any finite list of exceptional primes by enlarging $D$, since $v_p(d_m)\le m$. The coefficients have absolute value at most $C^m$ for fixed $C$. In fact on any fixed sufficiently small circle $|q|=r>0$ the angular sums are bounded uniformly by $\tfrac12\max |w_c|\sum_Q r^{n_Q}$, and $D/H$ is bounded. Apply the Cauchy estimate. Thus $A$ is analytic at zero.

## Exact denominator

At all sufficiently large inert primes put $\rho_p=v_p(\beta_p)$, with $v_p(0)=+\infty$ and $\beta_p$ normalized as in R1994. Write $D_M^*$ for the least common denominator of the first $48M$ coefficients. Then
$$
 \boxed{\displaystyle
     v_p(D_M^*)=\max(0,h_p(M)-\rho_p),\qquad
     h_p(M)=\max\big(\{0\}\cup
         \{h\ge1:(p^2-1)p^{2h}\le M\}\big).}                     \tag{4}
$$
No split prime occurs. These formulas hold simultaneously for every $M$, with the same finite exclusions.

To prove (4), suppose $p^2-1\mid m$, $v=v_p(m)\ge1$. Let $T_{m,c}$ be the original harmonic sum using $w_c(Q)(x_Q^m-\bar x_Q^m)$, and put
$$
     R_{m,c}=\operatorname{CT}\frac{T_{m,c}}{mB^m},
                \qquad L_{m,c}=\operatorname{CT}\frac{f_c}{B^m}.
$$
By (3) and the integer dropped in each centering,
$$
       A_{m,c}\equiv \frac{D^m m}{\delta d_m^2}R_{m,c}
                                            \pmod{\mathcal O_{K,p}}. \tag{5}
$$
We have $R_{m,c}\equiv\beta_p L_{m,c}\bmod p^v$. Indeed the expansion for each unit and the estimate on nonunits give $T_{m,c}/m\equiv D_c\bmod p^{v+2}$ with $D_c$ the original angular series. Now $D_c=\beta_p f_c+\theta P_c$ with integral $P_c$, by [R1984](../notes/2026-12-11-the-full-angular-primitive-from-the-three-exact-backtracking-multiplicities-at-every-inert-prime.md) and [R1987](../notes/2026-12-11-uniform-overconvergence-and-the-unprojected-supersingular-class-of-the-entire-original-angular-differential.md). The constant term of $B^{-m}\theta P_c$ is $m\operatorname{CT}(B^{-m}P_c\,\theta B/B)$. This argument uses only the integral cusp expansion of $H$ and its inverse.

For any such $m$,
$$
                   v_p(L_{m,c})\ge\lceil v/2\rceil.              \tag{6}
$$
In $[q^m]f_cH^{-m}$, a nonzero coefficient at $n$ of $f_c$ requires $v_p(n)=2d$, and has valuation at least $d$ by $Uf_c=-pVf_{c/p}$. This suffices when $2d\ge v$. Otherwise the coefficient of $H^{-m}$ at $m-n$ has valuation at least $v-2d$, by differentiating. The combined valuation is then at least $v-d>v/2$. For $v=2h$ and $m=Np^{2h}$, the terms with $p^{2h}\mid n$ give explicitly
$$
          (-p)^{-h}L_{m,c}\equiv
                        [q^N] f_{c/p^h}H^{-N}\pmod p
$$
by $U^{2h}f_c=(-p)^h f_{c/p^h}$ and rationality of $H$. In particular for $N=p^2-1,\ c=p^h\bmod180$, the right side is
$$
           [q^{p^2-1}]\, f_1H/H(q^{p^2})=1 .
$$
This removes any order restriction on $h$.

The factor preceding $R_{m,c}$ in (5) has valuation $-v$, by (2). Therefore every denominator exponent is at most $\max(0,\lfloor v/2\rfloor-\rho_p)$, and equality is attained at the displayed $m,c$. If $p^2-1\nmid m$ or $p\nmid m$, integrality follows from (2). Since $p^2-1$ is prime to $p$, the earliest possible block for $\lfloor v/2\rfloor\ge h$ among relevant indices is precisely $(p^2-1)p^{2h}$. This proves (4).

## Growth and global boundedness

Remove a fixed finite exceptional set $S$ containing two, three and the exceptions to (4) and its proof. Denote by $D_M^{(S)}$ the part of $D_M^*$ prime to $S$. Then
$$
     \lim_{M\to\infty}\frac{\log D_M^{(S)}}{\log M}
       =\frac12\,\#\{p\notin S:\ p\text{ inert and }
                             \text{Ш}(E/\mathbf Q)[p^\infty]\text{ finite}\}
                           \quad\text{in }[0,+\infty].            \tag{7}
$$
Indeed for each fixed prime with finite $\rho_p$ its individual contribution tends to $1/2$. At infinite $\rho_p$ it is zero. The equivalence of finite $\rho_p$ and finiteness of the full usual primary is the original angular criterion. For infinitely many contributing primes, take any finite subset for a lower bound on the liminf. The omitted part of $D_M^*$ divides $\prod_{p\in S}p^{\lfloor\log_p M\rfloor}$.

Consequently infinitely many finite usual primaries among the inert primes are equivalent both to growth of $D_M^*$ faster than every power of $M$ and to failure of global boundedness of $A$, in the sense that no positive integer $b$ makes $A(bt)$ integral. For the latter equivalence, a finite set of denominator primes can always be cleared by such a scaling since the block denominators divide $m$, and every prime appearing in a denominator must divide a successful $b$.

Unconditionally $\log D_M^*=O(M^{1/4})$. Indeed sum $\log p$ over $h\ge1$ and $p$ with $p^{2h+2}\le2M$ using (4). The elementary Chebyshev estimate gives $O(M^{1/4})$ at $h=1$ and $O(M^{1/6}\log M)$ for the other $O(\log M)$ values. This is an upper bound. The required superpolynomial lower bound on the denominators is still open.
