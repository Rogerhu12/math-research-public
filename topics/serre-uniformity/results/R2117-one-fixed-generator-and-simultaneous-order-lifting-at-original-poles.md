# R2117 supplement: one fixed rational generator and simultaneous order lifting at the original poles

**已证明。** This gives necessary conditions for each of the two individual rational halves, and a conditional consumer on the original cubic field. It does not assume or assert a uniform bound for elliptic Wieferich primes.

Use the [original half-point parameterization and its actual unramified classes](R2117-global-half-point-bounds-and-unramified-classes-at-original-poles.md). The fixed-curve rank and generator calculation needed here is proved below. Thus $u,v$ are coprime, positive, prime to $6$ and unequal; here both are squares. Set $C:y^2=x^3-3S^2x+2S^2D$, $S=u^2-v^2$, $D=u^2+v^2$, and $P_-=(-S,2uS)$, $P_+=(S,2vS)$. On the fixed curve $E:Y^2=X^3+3X$ put $G=(1,2)$. For each $q\ge5$ let $d_q$ be the order of $G$ over $\mathbf F_q$. The integer
$$
     a_q=-\tfrac12 v_q\!\left(X([d_q]G)\right)\ge1
$$
measures the depth of this particular multiple in the formal group over $\mathbf Q_q$. In particular $a_q\ge k$ means that $[d_q]G$ reduces to the identity over $\mathbf Z/q^k\mathbf Z$.

If $P_-$ has a rational half, there is one nonzero **odd integer** $N$ with
$$
 d_q\mid N,\qquad
 v_q(N)=v_q(d_q)+\tfrac12v_q(v)-a_q
                   \quad(q\mid v),\qquad
 N^2<6\log v+27.                                                  \tag{1}
$$
This implies the simultaneous inequality
$$
    \prod_{q\mid v}q^{\max(0,v_q(v)/2-a_q)}\le |N|.
$$
The switched statement at all $q\mid u$ tests $P_+=(S,2vS)$.

## The exact generator and real height

First we determine the rank and torsion of the fixed curve. For the two-isogeny on $E_0$ the usual square-class images on $E_0$ and on $E'_0:Y^2=X^3-12X$ are respectively $\{1,3\}$ and $\{1,-3,-2,6\}$. On $E_0$ the real coordinate is nonnegative and the rational two-torsion represents $3$. On $E'_0$ the two-torsion represents $-3$, the point $(-2,4)$ represents $-2$, and a class $2$ would give $n^2=2a^4-6b^4$ with coprime integers $a,b$, impossible modulo $16$. The two-isogeny rank formula gives rank one. The groups modulo $5,7$ have orders $10,8$, giving rational torsion $\{O,(0,0)\}$. Write $T=(0,0)$. Over $\mathbf F_7$ all three nonzero two-torsion points are rational, so the group has exponent at most four. Both $G$ and $G+T$ reduce to points of order four, since $2G=(1/4,-7/8)$ reduces to $(2,0)$. Hence the free coefficient $n_0$ of $G$ in any basis is odd.

We now prove that the free coefficient has absolute value one. Write $X(R)=s/t>0$ in lowest positive terms, with $M=\max(s,t)$. Under duplication the unreduced homogeneous coordinates are
$$
      (s^2-3t^2)^2,\quad 4st(s^2+3t^2).
$$
Their greatest common divisor divides $36$: at $2$ a common factor requires $s,t$ odd and $v_2(s^2-3t^2)=1$; at $3$ it requires $3\mid s$ and $v_3(s^2-3t^2)=1$. Any other common prime contradicts $(s,t)=1$. The maximum of the two coordinates is between $(4/9)M^4$ and $16M^4$. For the lower bound use the numerator if $s\ge3t$ or $s<t$, and the denominator when $t\le s\le3t$. Telescoping the doubling formula for a nontorsion point gives
$$
  \tfrac12h(X(R))-\tfrac16\log81\ \le\ \widehat h(R)\
       \le\ \tfrac12h(X(R))+\tfrac16\log16.
$$
Here $h(s/t)=\log M$. From $X(2G)=1/4$ and $X(4G)=2209/784$, it follows that $1/6<\widehat h(G)<0.29$. If its free coefficient had absolute value at least three, a free generator would satisfy $\widehat h<0.29/9$, so the numerator and denominator of its $X$-coordinate would both be at most four. Its denominator must be a square by the integral Weierstrass equation. The positive possibilities yielding rational $Y$ are $X=1,3,1/4$, and these are exactly the pairs $\pm G,\ \pm(G+T),\ \pm2G$. None could generate a group in which $G$ had index at least three.

## One integer for all prime powers

A rational half produces a rational parameter $\lambda=c/d$ in lowest terms with
$$
 L=c^2-3d^2,\quad A=c^2+2cd+3d^2,\quad B=c^2-2cd-5d^2,
 \qquad AB/L^2=v/u .
$$
The sign can be chosen positive: the rational involution $(c:d)\mapsto (-(c+3d):c+d)$ sends $(A,B,L)$ to $(2A,-2B,-2L)$ before removal of a common factor, and hence changes $AB/L^2$ to its negative. Its exceptional parameters $c/d=-1,\infty$ have absolute value one and are excluded by $u\ne v$. On the affine chart $d\ne0$ write $y^2=F(\lambda)$, where $F(a)=a^4-6a^2-16a-15$. The line $Y=2+(1-X)\lambda$ contains $G$ and two points $Q,Q'$ having $X=(\lambda^2-1\pm y)/2$. Its group relation is $Q'=-G-Q$. Since $G$ generates the free quotient, $2Q+G=NG$ for an odd $N$. It is nonzero. The chord joining $Q$ to $-Q'$ has slope equal up to sign to $(\lambda^3-3\lambda-4)/y$. Subtracting the sum $\lambda^2-1$ of the two $X$-coordinates gives
$$
      X(NG)=\frac{(c^2+4cd+d^2)^2}{AB}.                          \tag{2}
$$

At $q\mid v$ the forms $A,B,L$ are pairwise coprime outside $6$, and $\lambda$ is integral while $\lambda^2-3$ is a unit. Since $F(\lambda)=(v/u)(\lambda^2-3)^2$, the coordinate difference $X(Q)-X(Q')$ has valuation exactly $v_q(v)/2$. The common reduction of $Q,Q'$ satisfies $2\bar Q=-\bar G\ne O$, so its ordinate is a unit. On this residue disk $X-X(Q')$ is a local parameter with unit derivative, as is the translate of the formal parameter on $E$ by $Q'$. The depth of $Q-Q'=NG$ is therefore exactly $v_q(v)/2$. In the formal group of good reduction at $q\ge5$, multiplication by a nonzero integer increases positive integral depth by its $q$-valuation, by the formal logarithm. Since $d_q\mid N$, this proves the local equalities in (1), including the possibility $q\mid d_q$.

For the numerical bound, the positive form $A=(c+d)^2+2d^2$ gives $|B|\le\sqrt3 A$ and $|c^2+4cd+d^2|\le\sqrt{3/2}\,A$ by diagonalizing the two real forms relative to $A$. Also $|AB|=\delta^2v$ with $\delta\mid6$, so $A\le36v$. Equation (2) gives $h(X(NG))\le\log(\sqrt3(36v)^2)$. With the height inequalities just proved and $\widehat h(G)>1/6$ this yields $N^2<6\log v+27$.

## Consequences at the first prime and at full depth

Suppose now that $v=b^{2P}>1$, $P=p^h$, $p>37$. If $a_q<P$ for every $q\mid v$, then $(1)$ implies $b\mid N$, since $P v_q(b)-(P-1)\ge v_q(b)$. Consequently $b^2<12P\log b+27$ is necessary. If all the actual poles satisfy the Tate congruence $q\equiv\pm1\bmod P$, then $b\ge2P-1$: $q=P\pm1$ is even. For $P\ge41$ one has $x^2>12P\log x+27$ at all $x\ge2P-1$. For example the difference increases with $x$ on this interval, and at its lower endpoint one may use $\log(2P-1)\le(P-1)/6$, by monotonicity starting at $P=41$. Hence a rational half requires
$$
             [d_q]G=O\bmod q^P\qquad\text{for some }q\mid v .     \tag{3}
$$
The ordinary first-layer Tate condition suffices when $P=p$. With a deeper common endpoint power and only a first-layer exceptional image, one may apply (3) with $P=p$; the stronger depth in (3) requires its displayed congruence or the independent numerical inequality for $b$. The weighted equalities (1) do not require any Tate congruence.

Thus the initial residues and their orders can be tested beyond the parity criterion, using one fixed rational point and only primes from the specified endpoint. For instance, if both endpoints are nontrivial square $P$th powers, the first layer is exceptional and each side has $a_q<p$ at all its poles, both classes are nontrivial and their product is nontrivial by R2095. The unramified and matched two-Selmer consequences in the previous note then apply with their stated local hypotheses. The argument does not require an infinitude or density theorem about primes satisfying an elliptic Wieferich condition. It leaves open the case in which poles meet the simultaneous divisibility requirements.

## The order at the exceptional prime, and rank over the original cubic field

Assume $u,v$ are square $P$th powers and the first-layer Tate congruence at all poles. Write $k=h+1$ for this hypothesis, or $k=2h$ if the Tate congruences hold modulo $P$. The first layer alone with $P=p$ gives $k=2$. Define
$$
  D_{p,k}=\operatorname{ord}_{E(\mathbf Z/p^k\mathbf Z)}(G)
          =d_p\,p^{\max(0,k-a_p)} .
$$
For the same $N$ as in (1), the first small-prime type $j=0$ in (2) of the [three-form calculation](R2117-three-quadratic-forms-and-filtered-support-bounds.md) requires $D_{p,k}\mid N-1$ or $D_{p,k}\mid N+1$. Its second type $j=1$ requires $D_{p,k}\mid N-3$ or $D_{p,k}\mid N+3$. Thus the least common multiple of the actual orders $\operatorname{ord}_{E(\mathbf Z/q^{v_q(v)/2}\mathbf Z)}G$ at $q\mid v$ has greatest common divisor with $D_{p,k}$ dividing $1$ or $3$ in the respective cases. For instance, if some $q\mid v$ has $p\mid d_q$, then necessarily $a_p\ge k$.

To check the branch at $p$, write $u=a^{2P},v=b^{2P}$. The prime factors of $a,b$ are all $\pm1\bmod p$, so both endpoints are $1\bmod p^k$ under the corresponding Tate congruence. The sign in the parameter of this note gives $f(c/d)=v/u$, which is $1\bmod p$. In the $j=0$ alternative of the three-form calculation the root $c+d=0\bmod p$ would give $f=-1$. Hence $p^k\mid d$ and $p\nmid c$. Equation (2) gives $X(NG)\equiv1\bmod p^k$; on the smooth curve its ordinate is then congruent to $2$ or $-2$ modulo $p^k$. In the $j=1$ alternative the root $c=3d\bmod p$ would again give $f=-1$. Thus $c/d\equiv-3/2\bmod p^k$. At this parameter $F(-3/2)=9/16$, so the two ordinates of the quartic satisfy $y\equiv\pm3/4\bmod p^k$. The explicit line and $X$-coordinate formulas give $Q\equiv G$ or $-2G\bmod p^k$. This proves the assertions for $NG=2Q+G$ in both cases.

If $v>1$ then $N\ne\pm1,\pm3$, since $NG$ is in the formal group at every prime dividing $v$, whereas $X(G)=1$ and $X(3G)=121/9$. Therefore $|N|\ge D_{p,k}-3$. If $a_p=1$, then $D_{p,k}\ge p d_p$. The denominator of $X(d_pG)$ is divisible by $p^2$, so the same height comparison as before gives
$$
 d_p^2\widehat h(G)\ge\log p-\tfrac16\log81,\qquad
 \log v\ge N^2\widehat h(G)-4.33 .
$$
Consequently
$$
 \log v\ge p^2(1-3/(p d_p))^2(\log p-\tfrac16\log81)-4.33
           >\tfrac12p^2\log p\qquad (p\ge41).                      \tag{4}
$$
Indeed $(1-3/p)^2>0.85$ and $(\log81)/6<0.2\log p$ throughout that range.

For an actual non-CM exceptional curve in the negative-square branch of the [original square-$c_4$ CM comparison](R2112-the-size-and-two-three-descent-of-the-actual-CM-target.md), the cubic field $F_C$ of a nonzero two-torsion point is an $S_3$ cubic field, with quadratic resolvent $k=M=\mathbf Q(\sqrt{-3})$, also the original Cartan field $K$. The reduced denominator is $n=(uv)^2$ since $J=-432(S/(uv))^2$ and $(uv,6S)=1$. Thus (4) gives $\log n>p^2\log p$ on the original first layer, already when the other endpoint is $1$. This exceeds the two explicit finite-place thresholds for missing augmentation components:
$$
 \frac{p(p-1)}4\log p,\qquad
 \frac{p(p-1)}4\log\left(\frac{p(p+1)}{p-1}\right).
$$
The first applies to **every** even principal series $\{\alpha,\alpha^{-1}\}$ with $\operatorname{ord}\alpha>4$, and every corresponding weight-two new system of exact level $p^2$ and trivial character. The second applies to **both parities** of the depth-zero cuspidal types indexed by $\beta$ with $\operatorname{ord}\beta>4$ and the corresponding exact-level systems. The cubics may have negative discriminant in both finite-place arguments. In the cuspidal case the specified augmentation representation is $W\epsilon_K^e$, where $W$ is the standard representation of this same $S_3$ and $\epsilon_K$ is the quadratic sign. Here $k=K$, so $W\epsilon_K\simeq W$. All these systems consequently acquire new Mordell–Weil rank over the same $F_C$. [Principal-series denominator theorem](../notes/2026-12-07-the-entire-denominator-and-height-from-one-original-two-neighbor-packet.md) and [cuspidal denominator theorem, including imaginary quadratic resolvent, §§6, 8, 10](../notes/2026-12-07-the-norm-circle-at-a-pole-and-the-entire-cuspidal-two-neighbor-packet.md).

For example, when both endpoints exceed one and $a_p=1$, the failure of new rank in even one of the stated systems excludes each individual half. The two classes are then independent, and give the ordinary unramified and matched two-Selmer conclusions at their stated dyadic thresholds. This implication holds for arbitrarily large contact conductor. The proof places its alternative at the original prime and the original cubic field; a priori universal absence of such rank growth or of the case $a_p\ge2$ is open.


## Exact scope and frozen derivation

The rank-one and torsion proof above, the height comparison, and the one-integer identities are unconditional for the indicated square endpoints. The congruences at $p$ consume the actual original Tate congruences. A chosen deeper endpoint power without those congruences does not increase the image depth. The final packet conclusion uses $a_p=1$ and, for a given half, that its opposite endpoint exceeds one. It concludes new rank over this same $F_C$; it supplies neither an upper bound for that rank nor a double-central-zero claim for negative discriminant.

The original unramified and matched two-Selmer applications retain all the local hypotheses in [R2117](R2117-global-half-point-bounds-and-unramified-classes-at-original-poles.md). Two failed half tests alone do not exclude an exceptional representation. Their product is already nonzero by the original sum-of-points result. When $w=v_2(u^2-v^2)\ge8$, the two ordinary unramified classes exist; when $w\ge9$ and the actual fields match the comparison target, the two classes lie in its genuine $\operatorname{Sel}_2$. Marked splitting adds the stated residue conditions from that result.

The derivation is frozen in [the order-lifting note](../notes/2026-12-08-simultaneous-order-lifting-at-the-poles-of-an-original-half-point.md), commit 3d08298fd5f34ed553c31d95598b3b0e47a22353, blob f2a72ae1c40384f0ee73206721f7c8f5478133f9. The elementary rank calculation is also recorded in the [half-point note](../notes/2026-12-08-global-half-point-bounds-for-the-original-negative-square-poles.md), commit a9d095b5f15ba794ce603b103f6bbd32c73a4296, blob 7e050c6e2ff7f17cfe4edc3c68ccb0693f42a9e2. No statement on a density or a uniform exponent for the remaining high-order lifts is used.
