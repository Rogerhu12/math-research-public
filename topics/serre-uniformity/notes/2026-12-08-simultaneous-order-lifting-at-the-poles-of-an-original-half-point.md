# A simultaneous prime-power lifting condition on the reductions of a fixed point

Use the [individual half-point cover and its fixed rank-one curve](2026-12-08-global-half-point-bounds-for-the-original-negative-square-poles.md). Thus $u,v$ are coprime, positive, prime to $6$ and unequal; here both are squares. Set $C:y^2=x^3-3S^2x+2S^2D$, $S=u^2-v^2$, $D=u^2+v^2$, and $P_-=(-S,2uS)$. On the fixed curve $E:Y^2=X^3+3X$ put $G=(1,2)$. For each $q\ge5$ let $d_q$ be the order of $G$ over $\mathbf F_q$. The integer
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

The previous note proves by elementary two-isogeny descent and good reduction that $E(\mathbf Q)$ has rank one, with rational torsion $\{O,T\}$, $T=(0,0)$, and the free coefficient of $G$ is odd. In fact its absolute value is one. Write $X(R)=s/t>0$ in lowest positive terms, with $M=\max(s,t)$. Under duplication the unreduced homogeneous coordinates are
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
The sign is chosen by the rational involution in the previous note. On the affine chart $d\ne0$ write $y^2=F(\lambda)$, where $F(a)=a^4-6a^2-16a-15$. The line $Y=2+(1-X)\lambda$ contains $G$ and two points $Q,Q'$ having $X=(\lambda^2-1\pm y)/2$. Its group relation is $Q'=-G-Q$. Since $G$ generates the free quotient, $2Q+G=NG$ for an odd $N$. It is nonzero. The chord joining $Q$ to $-Q'$ has slope equal up to sign to $(\lambda^3-3\lambda-4)/y$. Subtracting the sum $\lambda^2-1$ of the two $X$-coordinates gives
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
