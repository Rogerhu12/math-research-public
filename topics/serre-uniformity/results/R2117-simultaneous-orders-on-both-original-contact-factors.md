# R2117 supplement: simultaneous orders on both original contact factors

**Status: proved.** The same integer multiple of one fixed rational generator is used at every pole and contact. The three-primary argument below sharpens the source note's bounds $18,9$ to $6,3$.

Let $u,v$ be coprime distinct positive squares, prime to $6$. Let $U=u+v$, $V=u-v$, $S=UV$ and $D=u^2+v^2$. For $q\ge5$ and $n\ge1$ put
$$
 d_{q,n}=\operatorname{ord}_{E(\mathbf Z/q^n\mathbf Z)}G,\qquad
               E:Y^2=X^3+3X,\quad G=(1,2).
$$
An active prime of either factor means one whose valuation in that factor is positive and prime to $3$ in the sense $3\nmid v_q(S)$. Define $L_U,L_V$ as the least common multiples of $d_{q,v_q(S)}$ for the active primes on the respective factors, using value one for an empty set. The original marked points are $P_+=(S,2vS)$ and $P_-=(-S,2uS)$ on $C:y^2=x^3-3S^2x+2S^2D$.

If either point has a rational half, then
$$
                         \gcd(L_U,L_V)\mid6.                      \tag{1}
$$
At every $q\ge5$ dividing $U$, including primes of valuation divisible by three, the order $d_{q,1}$ has no prime divisor congruent to $3\bmod4$ other than $3$. Thus one such divisor of even a single $d_{q,1}$ excludes **both** halves. Two active contacts on opposite factors with a common order divisor $\ell>3$ also exclude both halves, with either quadratic character of $\ell$ modulo four. Moreover the order at any prime of $U$ has three-primary part of order at most three; on the triple branch it has no three-primary part. These are tests on the two genuine positive-contact factors. They allow all remaining contact and pole primes to vary.

## A common multiple for every local test

Use the [rational parametrization and fixed generator](R2117-one-fixed-generator-and-simultaneous-order-lifting-at-original-poles.md). For a half of $P_-$ there are relatively prime $c,d$, with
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
which first gives $\gcd(L_U,L_V)\mid18$. The action of $[i]$ gives the sharper statement (1). At any active prime of $U$, let $G_3$ be the three-primary component of the reduction of $G$ in $E(\mathbf Z/q^m\mathbf Z)$. If $3\nmid N$, the integer $N^2+9$ is a three-adic unit and $G_3=0$. If $N=3k$, the actual point equality is
$$
       [3]([k]\mp[i])G_3=0.
$$
Apply $[k]\pm[i]$ and obtain $[3(k^2+1)]G_3=0$. Since $3\nmid k^2+1$, the order of $G_3$ divides $3$. Thus $v_3(L_U)\le1$. Combining this with the preliminary divisor $18$ proves $\gcd(L_U,L_V)\mid6$. The same argument works modulo $q$ for any simple-branch contact, including an inactive one. At the triple branch the order divides $N^2+1$, which is always a three-adic unit. This proves the announced three-primary restriction at every $q\mid U$.

Only the inactive primes can require the $m/3$ depth and coefficient $1$ instead. Modulo $q$ the integer $d_{q,1}$ for any prime of $U$ divides $N^2+1$ or $N^2+9$. Either divisibility precludes each prime $3\bmod4$ greater than $3$.

Let $L_{\rm pole}$ be any least common multiple of the actual local orders already known to divide this same $N$, for example the order lcm from the actual denominator side in the linked fixed-generator theorem. Then
$$
          \gcd(L_{\rm pole},L_U)\mid3,\qquad
          \gcd(L_{\rm pole},L_V)\mid3.                           \tag{4}
$$
Here is the argument at a single contact, which also handles the full depth. Put $d=d_{q,m}$ and $g=\gcd(d,N)$; the point $H=[d/g]G$ has exact order $g$ and $[N]H=0$. The active contact relation is either $[N]G=\pm[3]G$ or $[N]G=\pm[3i]G$. It forces $[3]H=0$, in the Gaussian case because $[i]$ is an automorphism. Hence $g\mid3$. Taking the maximum of each prime valuation over the contact orders proves (4). At a triple-branch contact the same proof, with coefficient $1$ at its true depth $m/3$, makes the respective gcd equal to one. No different integer multiple is selected for any of these tests.

If both halves are excluded and $F_C=\mathbf Q\sqrt[3]{U/V}$ is cubic, the two positive descent classes are independent because their product is not a square by the original sum-of-points calculation. At $v_2(S)\ge8$, they give $4\mid h(F_C)$ by the individual unramified calculation. In the matched case at $v_2(S)\ge9$, they give two independent classes in the actual rational $\operatorname{Sel}_2$ of the rational three-kernel curve. One may apply either conclusion to reject an input with too small a measured class group or Selmer group.

## A contact of precise order on the original first layer

Each fixed prime $p>37$ with $p\equiv2\bmod3$ admits arbitrarily large active contacts of precise order $4p$ in the ratio of the original endpoint roots which fail the single-prime test. For instance take $\ell=7$. Choose a positive-density set of primes $q$ split in
$$
 D_0=\mathbf Q(E[7],\zeta_{24p},A_M[p],A_I[p],\sqrt[p]{432}),
$$
and acting nontrivially by translations on $[7]^{-1}G$. Here $A_M:Y^2=X^3+1$ and $A_I:Y^2=X^3-X$. We justify this compatibility even when $7$ divides $p-1$ or $p+1$.

Over $D_1=\mathbf Q(E[7])$, the group from $[7]^{-1}G$ is the full natural module $E[7]$ by primitivity of $G$, prime-to-seven degree of $D_1/\mathbf Q$, and irreducibility of the CM representation. To spell out the descent, if $G=[7]Q$ over a finite extension of degree prime to seven, trace gives $[d]G=[7]Q_0$ over $\mathbf Q$. Bezout for $d,7$ would make $G$ seven-divisible over $\mathbf Q$, contrary to the proved primitive generator. Thus the translation group is nonzero. It is a Galois-stable subgroup of $E[7]$ and hence the full module. At the inert good prime seven, fundamental-character inertia makes this residual module irreducible. Moreover its conjugation action is nontrivial even for elements fixing $B_0=\mathbf Q(i,\sqrt{-3})$; $7$ is inert in $\mathbf Q(i)$ and tame inertia at $7$ gives the $\mathbf F_{49}^{\times}$-action. The compositum over $B_0$ of both $p$-CM modules and the cyclotomic fields is abelian; its product with the abelian CM field $B_0D_1$ is still abelian over $B_0$. Any intersection with the full translation extension would give, by normality over $\mathbf Q$, the entire irreducible translation module, impossible for an abelian extension over $B_0$. The last radical $\sqrt[p]{432}$ over the compositum adds degree dividing $p$, coprime to $7$. Adjoining $B_0$ to $D_1$ itself costs at most four and hence loses no translation. This proves the claim by Chebotarev. At such $q$ all of $E[7]$ is rational and $G$ is not seven-divisible locally, hence $7\mid d_{q,1}$.

Fix one of these $q$ and take a unit $z$ modulo $q^2$ whose image has exact order $4p$ and for which $v_q(z^{2p}+1)=1$. Such a lift exists by the unit derivative. Choose positive prime bases $a,b$, distinct and prime to $6pq$, with $a/b=z\bmod q^2$. They can simultaneously be chosen to split completely in both of the indicated $p$-CM fields and in $\mathbf Q(\zeta_{24p},\sqrt[p]{432})$. The latter fixed fields are unramified at $q$ and their compositum has trivial intersection with $\mathbf Q(\zeta_{q^2})$, which is totally ramified at $q$. These field conditions therefore impose no restriction on the chosen ratio modulo $q^2$. More prime bases can be inserted on either side, setting the indicated ratio on the products by the same argument.

With $u=a^{2p}$ and $v=b^{2p}$ this gives $q\mid U$ once, and $q\nmid V$. The primitive order $4p$ is measured on $a/b$ itself. For a genuine cubic and an ordinary class group conclusion one may additionally prescribe $v_2(a-b)=T$ at any sufficiently large $T$ with $3\nmid T$, keeping $a,b$ equal modulo $2^T$ and different modulo $2^{T+1}$. Cyclotomic intersection with the fixed finite pole-testing field stabilizes on the $2$-power tower, and the $q^2$ condition is independent. Then $v_2(S)=T+2\ge9$ and $v_2(U/V)=-T$ is not divisible by three. In particular the construction permits arbitrarily large $q$ and contact conductor, without imposing an elliptic Wieferich hypothesis on $p$. With prime bases of exponent exactly $2p$, the reduced denominator $(uv)^2$ has pole exponents $4p$; its divisibility test leaves only $p$ among primes greater than $37$. The verified nondivisibility and class group constraints apply to the constructed curves independently of whether that remaining prime is exceptional.

## The oriented square roots and the designated residual prime

Write $a_0=\sqrt u,b_0=\sqrt v$. For the half of $P_-$ fix $r=b_0/a_0$ and use the single rational ordinate $y=(\lambda^2-3)r$ when forming $Q$ and $NG=2Q+G$. This fixes the relative signs across all contacts. For active primes of $a_0-b_0$ we have $r=1\bmod q^m$ and $\lambda=-3/2\bmod q^m$. Thus $y=-3/4$, $Q=-2G$ and $NG=-3G$ modulo $q^m$. For active primes of $a_0+b_0$, the value $r=-1$ gives $Q=G$ and $NG=3G$ instead. The least common multiples of the actual local orders on these two subsets of $V$ therefore have greatest common divisor dividing $6$. The assertion remains true when testing $P_+$ since interchanging $a_0,b_0$ preserves both conditions $r=\pm1$.

For $q\mid U$ choose the place $\mathfrak q$ of $\mathbf Q(i)$ dividing $a_0+i b_0$. Then $r=i\bmod\mathfrak q^m$. At the simple branch $\lambda=3$, the two points on the line have coordinates $(4+3i,-7-9i)$ and $(4-3i,-7+9i)$. Subtracting the latter from the former gives $(-121/9,1342i/27)=-[3i]G$. At the triple branch $\lambda=-1$ the two points are $(-i,1-i)$ and $(i,1+i)$ and their difference is $(-1,2i)=[i]G$. Consequently the same Gaussian integer $N+3i$ annihilates the reduction of $G$ modulo every $\mathfrak q^m$ of the active oriented subset of $U$. At the triple branch $N-i$ annihilates $G$ modulo $\mathfrak q^{m/3}$. The switched half uses the reciprocal of $r$ and reverses these two signs simultaneously. This is a restriction on the same $N$ and the indicated factors of the original Gaussian integer.

At any such $q\ne p$ split in $E[p]$, let
$$
    h_{\mathfrak q}=(\operatorname{Fr}_{\mathfrak q}-1)T,\qquad [p]T=G
$$
over the algebraic closure of the residue field. Since Frobenius acts as the identity on $E[p]$, this vector is independent of $T$. The connecting map to $E[p]$ is additive and commutes with the chosen $[i]$, which is defined over that residue field. Therefore any nonzero $h_{\mathfrak q}$ at any prime of $U$ must be an eigenvector of $[i]$ over $\mathbf F_p$. At active primes in the indicated orientation the relation is $(N+3i)h_{\mathfrak q}=0$ with one fixed $N$. For $p=3\bmod4$ there is no such eigenline. For $p=1\bmod4$ a vector with two nonzero components in the $[i]$-eigenspaces already precludes either half. Two nonzero vectors at different active contacts lying on opposite oriented eigenlines also preclude either half. In the latter test choose the identification of $i$ by $a_0+i b_0$ at each place; changing the tested half reverses the sign at every place, which leaves the incompatibility intact.

These alternatives can use the designated residual prime in place of $7$ even when full good-CM Frobenius tests are prescribed. For fixed $p>37$, $p\equiv2\bmod3$, take
$$
 B=\mathbf Q(i,\sqrt{-3}),\quad
 K=B(\zeta_{24},\sqrt[4]{3},A_M[p],A_I[p]).
$$
This finite Galois field has degree prime to $p$: over $B$ the character values lie in the two split or nonsplit CM Cartans, and the root fields added have $2$-power degree. It contains $E[p]$ by quartic twisting and contains $\zeta_p$. The group of $K([p]^{-1}G)/K$ is the whole of $E[p]$, by primitivity, prime-to-$p$ descent and irreducibility as in the [quartic endpoint calculation](../notes/2026-12-08-a-quartic-residue-at-the-other-endpoint-of-an-original-half-point.md). In particular this remains true at split Gaussian $p$: the two inertia characters on the axes are distinct and complex conjugation exchanges the axes. Adjoining $\sqrt[p]{432}$ over $K$ gives a cyclic group of order dividing $p$. Its intersection with the translation extension is Galois over $\mathbf Q$. A common nontrivial quotient would be a one-dimensional $\mathbf F_p$-quotient of the irreducible conjugation module $E[p]$, which is impossible. Hence at primes completely split in $K(\sqrt[p]{432})$ the translation vector can be prescribed arbitrarily up to conjugation. Nonzero for inert $p$ and two nonzero coordinates for split $p$ are invariant conditions. For one prescribed eigenline work with primes of $B$ first, so that the orientation is fixed, and prescribe the root quotient modulo $q^2$ to match the selected embedding of $i$. Indeed in $\mathbf F_q^\times$ a primitive $4p$-th root $z$ can be chosen with $z^p=-i$ in the selected embedding. Then $a/b=z\bmod q$ gives $\mathfrak q\mid a^p+i b^p$. Lift off the single fourth-root congruence modulo $q^2$ as above to get valuation exactly one. Distinct such primes and their local root conditions may be combined by the same unramified intersection and Chinese remainder argument.

There is also a realization entirely on the two factors of $V$. Take two such primes with nonzero translation and $q\equiv1\bmod 2p$. The order $d_{q,1}$ at each is divisible by $p$. Prescribe exact order $p$ for the root ratio $a/b$ at the first and $2p$ at the second, with simple lifts modulo the distinct prime squares. For $u=a^{2p}$, $v=b^{2p}$ the respective contacts are active primes of $a^p-b^p$ and $a^p+b^p$. The common divisor $p>3$ contradicts the bound $6$. This construction can preserve the same complete CM and $432$ requirements on the contacts and all poles.

## Scope of the original-point conclusion

All order tests above are necessary conditions for rational divisibility of the two specified points on the given original curve. Their failure can be consumed by the previously proved unramified two-class or actual matched two-Selmer hypotheses, exactly as stated. The constructed contacts show that these tests operate on unbounded original supports while preserving the listed first-layer CM and Tate conditions. They are not exceptional counterexamples. Neither the existence of arbitrarily many such test primes nor the incompatibility for these constructed families gives an absolute bound for every original exceptional prime. The branch where all orders and oriented Kummer classes are compatible remains in [open.md](../open.md).
