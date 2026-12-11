# A global power equation and a small polynomial test at the split exceptional prime for every rational division step

Suppose the original exceptional prime $p$ is sufficiently large and splits in $M=\mathbf Q(\omega)$, with $(p)=(\pi\bar\pi)$. Use [the asymmetric contact theorem](R2119-the-same-main-term-for-each-asymmetric-cm-annihilator-on-all-three-original-fibers.md) with $R=[p^t]G$ and $P$ the image of $G$ on $C_1:y^2=x^3+1$. In the identification of $\mathbf Z[\omega]$ with endomorphisms take the tangent action, so $[\omega](x,y)=(\omega x,y)$. Define
$$
  \theta=1+2\omega,\qquad k=(p-1)/6,\qquad
  U(Q)=\frac{x(Q)^3+28}{4\theta^3},
  \qquad F_\pi(X)=\pi\prod_{T\in(C_1[\pi]-\{0\})/\mu_6}
                                        (X-U(T)).
$$
The product is over the $k$ orbits under the automorphisms fixing the origin. For $0\le h<t$ write $P_h=[p^h]P$, $s_h=x(P_h)^3\in\mathbf Q$ and $u_h=U(P_h)\in M$. Normalize discrete valuations on $M$ to have value group $\mathbf Z$.

**Theorem.** The polynomial $F_\pi$ is integral over $\mathcal O_M$ with coefficients in that ring. There is a **single**
$$
                w=2^i\theta^j,\qquad 0\le i\le8,\quad 0\le j\le9
$$
for the entire chain, given by the denominator exponents of $u_0$ at $(2),(\theta)$. At every step one has
$$
       w^k F_\pi(u_h)=z_h^p,\qquad z_h\in M^\times,\qquad
                      (w^k F_\pi(u_h))^6\equiv1\bmod p^2\mathcal O_{M,(p)}. \tag{1}
$$
Here the congruence means at both primes above $p$. The numerator ideal of $z_h$ uses only split true poles of the original invariant, and none occur in its denominator with the same orientation.

In particular the following expression, as a **polynomial** in $S$, is integral locally at $\pi$ and reduces to a polynomial of degree exactly $k$:
$$
      D_{p,w}(S)=
        \frac{\left(w^k F_\pi((S+28)/(4\theta^3))\right)^6-1}{\pi}
                              \pmod{\pi}.                          \tag{2}
$$
It vanishes at every $s_h\bmod p$. There is a second test. Put
$$
        V(S)=w^k F_\pi((S+28)/(4\theta^3)),\qquad
        N(S)=V(S)\overline{V}(S)
$$
with conjugation on coefficients. The polynomial $N$ also has degree exactly $k$ modulo $p$, and
$$
                       N(s_h)\equiv\pm1\bmod p^2 .                 \tag{3}
$$
For every candidate residue where $N'$ is nonzero, (3) leaves at most one lift modulo $p^2$. All the polynomial data can be chosen before the original curve. The bounds on $w$ do not use a height bound.

## 1. The quotient coordinate at every finite place

The $U$-coordinate is adapted to the two bad primes. At two take $x=\sqrt[3]4 X$, $y=2Y+1$, giving $Y^2+Y=X^3$ and $U=(X^3+7)/\theta^3$. At three take $\rho^2=\theta$, $x=\rho^2 X-1$, $y=\rho^3Y$. This gives
$$
            Y^2=X^3+\theta X^2-X,\qquad
                      U=(Y^2+27/\theta^3)/4 .
$$
Both equations have good reduction at the specified place. Elsewhere use $C_1$ itself. In each case $U$ has its only pole at the identity and a formal point of positive depth $d$ has $v(U)=-6d$, with the same valuation used on both sides. On geometric special fibers equal finite $U$ values mean a single automorphism orbit. At two the three $X$ choices are cycled by $\omega$ and the two $Y$ choices by inversion. At three the two $Y$ choices differ by sign, and $[\omega]$ on $X$ induces translation by the nonzero residue of $(1-\omega)/\theta$. Away from six this follows from the short equation.

Let $T$ run through the defining orbits. They have size six because no nonidentity sixth-root automorphism can fix a point of order $p$. They are permuted over $M$, so the polynomial has coefficients in $M$. Away from $p$ the points are nonformal by prime-to-residue-characteristic torsion. At $\bar\pi$ the tangent multiplier of $[\pi]$ is a unit, so no nonzero kernel point is formal there either. At $\pi$ the isogeny has degree $p$ and zero differential in reduction, hence is purely inseparable. The reduction of $[\bar\pi]$ is étale. Thus all the nonzero $[\pi]$-kernel points are formal, with depth $1/(p-1)$ in the normalization $v_\pi(p)=1$. Indeed in the power series of $[\pi]$ over the unramified local base the linear coefficient has valuation one, all degrees below $p$ have coefficients divisible by $\pi$, and the degree-$p$ coefficient is a unit. Consequently the $k$ roots have valuation $-1/k$ at $\pi$. The leading factor $\pi$ now proves integrality everywhere and shows that **only the constant coefficient survives modulo $\pi$**, and that coefficient is a unit.

At $p$ no $P_h$, including $P_t$, is formal, since $J=-1728x(P_t)^3$ cannot have a pole at $p$. Moreover the whole chain avoids the $\pi$-kernel in reduction at $\bar\pi$, since $[\pi]$ divides $[p]$ and another multiplication by $p$ takes each such contact to a pole. It follows from the preceding observations that $s_h$ is $p$-integral and $F_\pi(u_h)$ is a unit at both primes above $p$ for $h<t$.

## 2. From every local valuation to a global power

At a place away from $p$, if $P_h$ is formal then $P_t$ has exactly the same positive formal depth, and $v(F_\pi(u_h))=k v(u_h)$ by the integral roots. At two and three the condition of being formal is independent of $h$, since over the fixed good models and the extension for the sixth root of $D$ the residue field degree is bounded absolutely and the reduced group has order less than $p$ for large $p$. When nonformal at these two primes, $U(P_h)$ cannot agree with any $U(T)$ in reduction since this would force order $p$. Thus the two possible negative valuations are exactly canceled by $w^k$, with no positive contribution. To verify the stated bounds, $v_2(J),v_3(J)\ge0$ by the true pole restriction, giving $v_2(s_t)\ge-6$ and $v_3(s_t)\ge-3$. Now $v_{(2)}(4)=2$, $v_{(\theta)}(3)=2$ and $v_{(\theta)}(\theta^3)=3$. These give $i\le8$, $j\le9$.

At a place over $q\nmid6p$ where $P_h$ is formal one has $v(u_h)=v_q(J)$ with rational normalization, a multiple of $p$ by the true pole theorem. The remaining possible nonzero valuations are positive and arise from reduction of $P_h$ to a nonzero $[\pi]$-kernel point. Distinct orbits remain distinct in reduction. The quotient coordinate is étale there, since $x,y$ are both units. Thus the valuation of the single vanishing factor equals the depth from the corresponding lifted torsion point, hence equals $-v_q(J)/6$ after multiplication by $p^{t-h}$, which preserves that depth. In particular it too is a multiple of $p$. These are precisely the oriented primitive poles for one division step, as in the asymmetric contact theorem applied to $P_h$ and $[p^{t-h}]P_h$ with $(a,b)=(1,0)$. More explicitly, the nonzero CM annihilator of the reduced point is $(\pi)$ and cannot be conjugation-invariant. The primes therefore split in $M$ and at each one only one orientation contributes.

All valuations of $w^k F_\pi(u_h)$ are divisible by $p$. Since $\mathcal O_M$ is principal and the sixth roots of unity are $p$-th powers in $M$, this proves the power assertion.

## 3. Both local power tests

Every prime in the numerator or denominator of $z_h$ lies above a true pole of $J$. The Tate condition gives $q\equiv\pm1\bmod p$ for all such rational primes. Hence the **rational norm** of $z_h$ is $\pm1$ modulo $p$, even for the fractional ideal. Raising to the $p$-th power gives (3).

To evaluate the constant reduction of $F_\pi$, use the point $Q_0=(0,1)$. Its order is three. At every prime away from $3p$ it is nonformal and cannot specialize into the nonzero kernel of $[\pi]$, also at two. At three the input $U(Q_0)=7/\theta^3$ has valuation $-3$ in the normalization above. At primes above $p$ the same constant-unit and étale-kernel arguments of §1 apply, since $Q_0$ has order prime to $p$. Thus
$$
                     \theta^{3k} F_\pi(7/\theta^3)\in\mu_6 .
$$
In particular $V(0)^6\equiv1\bmod\pi$ because $6k=p-1$. By §1 the reduction of $V$ at $\pi$ is constant, so $V(s_h)^6\equiv1\bmod\pi$. Its $p$-th power description upgrades this to modulo $\pi^2$ by the binomial theorem in the unramified completion. Equation (3) transfers the same sixth-power congruence to $\bar\pi$ by conjugation, proving (1).

Finally $V(S)=V(0)+\pi W(S)$ where $W$ is integral at $\pi$ with leading coefficient $(w/(4\theta^3))^k$, a unit there. Expansion gives (2) with nonzero degree-$k$ coefficient $6V(0)^5(w/(4\theta^3))^k$ modulo $\pi$. At $\pi$ the conjugate polynomial $\bar V$ has degree $k$ with unit leading coefficient, giving the assertion on $N$. The residue of $N(s_h)$ determines its sign in (3) since $p$ is odd, and the uniqueness assertion follows by a first-order Taylor expansion. These tests do not rule out simultaneous solutions for unbounded $p$.
