# The order of a fixed rational point on both original contact factors

Let $u,v$ be coprime distinct positive squares, prime to $6$. Let $U=u+v$, $V=u-v$, $S=UV$ and $D=u^2+v^2$. For $q\ge5$ and $n\ge1$ put
$$
 d_{q,n}=\operatorname{ord}_{E(\mathbf Z/q^n\mathbf Z)}G,\qquad
               E:Y^2=X^3+3X,\quad G=(1,2).
$$
An active prime of either factor means one whose valuation in that factor is positive and prime to $3$ in the sense $3\nmid v_q(S)$. Define $L_U,L_V$ as the least common multiples of $d_{q,v_q(S)}$ for the active primes on the respective factors, using value one for an empty set. The original marked points are $P_+=(S,2vS)$ and $P_-=(-S,2uS)$ on $C:y^2=x^3-3S^2x+2S^2D$.

If either point has a rational half, then
$$
                         \gcd(L_U,L_V)\mid18.                      \tag{1}
$$
At every $q\ge5$ dividing $U$, including primes of valuation divisible by three, the order $d_{q,1}$ has no prime divisor congruent to $3\bmod4$ other than $3$. Thus one such divisor of even a single $d_{q,1}$ excludes **both** halves. Two active contacts on opposite factors with a common order divisor $\ell>3$ also exclude both halves, with either quadratic character of $\ell$ modulo four. These are tests on the two genuine positive-contact factors. They allow all remaining contact and pole primes to vary.

## A common multiple for every local test

Use the [rational parametrization and fixed generator](2026-12-08-simultaneous-order-lifting-at-the-poles-of-an-original-half-point.md). For a half of $P_-$ there are relatively prime $c,d$, with
$$
 A=c^2+2cd+3d^2,\quad B=c^2-2cd-5d^2,\quad L=c^2-3d^2,\quad AB/L^2=v/u.
$$
There is a single odd integer $N$ such that
$$
 X(NG)=\frac{(c^2+4cd+d^2)^2}{AB},\qquad N^2<6\log v+27 .
$$
For a half of $P_+$ take the switched parametrization, using $u/v$ in place of $v/u$ and $u$ in the height bound. All the contact conclusions below are unchanged by that switch. At finite $\lambda=c/d$ let $y^2=F(\lambda)=\lambda^4-6\lambda^2-16\lambda-15$. If $Q$ is the point on $Y=2+(1-X)\lambda$ with $X(Q)=(\lambda^2-1+y)/2$, the two choices of $y$ give $2Q+G=\pm NG$.

The two exact identities are
$$
 AB-L^2=-8d^3(2c+3d),\qquad AB+L^2=2(c+d)^3(c-3d).             \tag{2}
$$
At all primes under consideration $AB,L$ are units. On each side of (2) the two indicated factors are disjoint outside $2,3$ by $(c,d)=1$. Write $m=v_q(S)>0$.

* For $q\mid V$, the branch $q\mid d$ has $3v_q(d)=m$. The expression for $X(NG)$ is congruent to $1$ modulo $q^{m/3}$, and the corresponding ordinates reduce to the distinct units $\pm2$. Hence $NG=\pm G\bmod q^{m/3}$. On the other branch $\lambda=-3/2\bmod q^m$. At this parameter $y=\pm3/4$, so $Q=G$ or $-2G$ and $NG=\pm3G\bmod q^m$.
* For $q\mid U$, the nonzero square endpoints force $q\equiv1\bmod4$. Fix either square root $i$ of $-1$ in $\mathbf Z_q$. The branch $q\mid c+d$ has $\lambda=-1\bmod q^{m/3}$. At $\lambda=-1$, $F=-4$ and $X(NG)=-1$, giving $NG=\pm[i]G\bmod q^{m/3}$. On the other branch $\lambda=3\bmod q^m$. Here $F(3)=-36$ and $X(NG)=-121/9=-X(3G)$. Thus $NG=\pm[3i]G\bmod q^m$.

For the last lift one may substitute $y=\pm6i$ and $\lambda=3$ first over $\mathbf Q(i)$ in the formula for $Q$. Over that field $2Q+G$ is one of the two points with abscissa $-X(3G)$. At the actual prime the two quartic roots remain distinct units because $q\nmid6$; the explicit formula for $Q$ and the group law of the smooth integral elliptic curve preserve the congruence to depth $m$. This treats primes where the ordinate of $3G$ itself reduces to zero.

At an active prime only the branch with exponent $m$ occurs. The equality in $E(\mathbf Z/q^m\mathbf Z)$ for $q\mid V$ gives $d_{q,m}\mid N-3$ or $d_{q,m}\mid N+3$. For $q\mid U$, apply $[N]\pm[3i]$ to the equality from (2), giving $d_{q,m}\mid N^2+9$. Consequently
$$
                 L_V\mid N^2-9,\qquad L_U\mid N^2+9,             \tag{3}
$$
which proves (1). Only the inactive primes can require the $m/3$ depth and coefficient $1$ instead. Modulo $q$ the integer $d_{q,1}$ for any prime of $U$ divides $N^2+1$ or $N^2+9$. Either divisibility precludes each prime $3\bmod4$ greater than $3$. The old order lcm from the actual denominator side of this same half divides $N$; its gcd with either active contact lcm therefore divides $9$.

If both halves are excluded and $F_C=\mathbf Q\sqrt[3]{U/V}$ is cubic, the two positive descent classes are independent because their product is not a square by the original sum-of-points calculation. At $v_2(S)\ge8$, they give $4\mid h(F_C)$ by the individual unramified calculation. In the matched case at $v_2(S)\ge9$, they give two independent classes in the actual rational $\operatorname{Sel}_2$ of the rational three-kernel curve. One may apply either conclusion to reject an input with too small a measured class group or Selmer group.

## A contact of precise order on the original first layer

Each fixed prime $p>37$ with $p\equiv2\bmod3$ admits arbitrarily large active contacts of precise order $4p$ in the ratio of the original endpoint roots which fail the single-prime test. For instance take $\ell=7$. Choose a positive-density set of primes $q$ split in
$$
 D_0=\mathbf Q(E[7],\zeta_{24p},A_M[p],A_I[p],\sqrt[p]{432}),
$$
and acting nontrivially by translations on $[7]^{-1}G$. Here $A_M:Y^2=X^3+1$ and $A_I:Y^2=X^3-X$. We justify this compatibility even when $7$ divides $p-1$ or $p+1$.

Over $D_1=\mathbf Q(E[7])$, the group from $[7]^{-1}G$ is the full natural module $E[7]$ by primitivity of $G$, prime-to-seven degree of $D_1/\mathbf Q$, and irreducibility of the CM representation. Moreover its conjugation action is nontrivial even for elements fixing $B_0=\mathbf Q(i,\sqrt{-3})$; $7$ is inert in $\mathbf Q(i)$ and tame inertia at $7$ gives the $\mathbf F_{49}^{\times}$-action. The compositum over $B_0$ of both $p$-CM modules and the cyclotomic fields is abelian; its product with the abelian CM field $B_0D_1$ is still abelian over $B_0$. Any intersection with the full translation extension would give, by normality over $\mathbf Q$, the entire irreducible translation module, impossible for an abelian extension over $B_0$. The last radical $\sqrt[p]{432}$ over the compositum adds degree dividing $p$, coprime to $7$. Adjoining $B_0$ to $D_1$ itself costs at most four and hence loses no translation. This proves the claim by Chebotarev. At such $q$ all of $E[7]$ is rational and $G$ is not seven-divisible locally, hence $7\mid d_{q,1}$.

Fix one of these $q$ and take a unit $z$ modulo $q^2$ whose image has exact order $4p$ and for which $v_q(z^{2p}+1)=1$. Such a lift exists by the unit derivative. Choose positive prime bases $a,b$, distinct and prime to $6pq$, with $a/b=z\bmod q^2$. They can simultaneously be chosen to split completely in both of the indicated $p$-CM fields and in $\mathbf Q(\zeta_{24p},\sqrt[p]{432})$. The latter fixed fields are unramified at $q$ and their compositum has trivial intersection with $\mathbf Q(\zeta_{q^2})$, which is totally ramified at $q$. These field conditions therefore impose no restriction on the chosen ratio modulo $q^2$. More prime bases can be inserted on either side, setting the indicated ratio on the products by the same argument.

With $u=a^{2p}$ and $v=b^{2p}$ this gives $q\mid U$ once, and $q\nmid V$. The primitive order $4p$ is measured on $a/b$ itself. For a genuine cubic and an ordinary class group conclusion one may additionally prescribe $v_2(a-b)=T$ at any sufficiently large $T$ with $3\nmid T$, keeping $a,b$ equal modulo $2^T$ and different modulo $2^{T+1}$. Cyclotomic intersection with the fixed finite pole-testing field stabilizes on the $2$-power tower, and the $q^2$ condition is independent. Then $v_2(S)=T+2\ge9$ and $v_2(U/V)=-T$ is not divisible by three. In particular the construction permits arbitrarily large $q$ and contact conductor, without imposing an elliptic Wieferich hypothesis on $p$. With prime bases of exponent exactly $2p$, the reduced denominator $(uv)^2$ has pole exponents $4p$; its divisibility test leaves only $p$ among primes greater than $37$. The verified nondivisibility and class group constraints apply to the constructed curves independently of whether that remaining prime is exceptional.
