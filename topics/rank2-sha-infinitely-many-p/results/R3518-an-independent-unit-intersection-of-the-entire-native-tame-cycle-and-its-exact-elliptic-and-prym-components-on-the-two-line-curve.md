# R3518 — An independent unit intersection of the entire native tame cycle and its exact elliptic and Prym components on the two-line curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-an-independent-unit-intersection-of-the-entire-native-tame-cycle-and-its-exact-elliptic-and-prym-components-on-the-two-line-curve.md)。以下保留全部证明正文。

# An independent unit intersection of the entire native tame cycle and its exact elliptic and Prym components on the two-line curve

Let $Y=X_0(32q^2)$, $Z=X_0(32q)$ and $X=X_0(32)$ with normalized form $k$. Use the [integral native cycle](../notes/2026-12-14-the-original-complete-cusp-cycle-on-the-two-line-curve-with-a-fixed-rank-zero-endpoint-and-an-integral-comparison-at-every-good-depth.md)
$$
 A=\sum_{a\in(\mathbf Z/41q)^\times}\chi(a)\widetilde w(a\bmod q)\,
                   \gamma(a/(41q)),\qquad \chi=(\,\cdot\,/41) .
$$
Here $\gamma(r)=\{\infty,r\}$ is the oriented cusp path, $w(y)=\binom{j(y)}2$ for $j:\mathbf F_q^\times\twoheadrightarrow\mathbf Z/M$, $M=p^a$, and the even lifts sum to zero. The native image $s_*A$ under the sum of the two ends is the fixed period unit times $\chi(q)H_q(k\otimes\chi;j)u_+$ modulo $M$. Assume $p$ sufficiently large and split in $\mathbf Q(i)$, $q\equiv1\bmod8$, $\chi(q)=-1$, with identity Frobenius on $E_{41}[M]$. Thus $a_q(k)=-2\bmod M$. Take a fixed prime $t\equiv1\bmod164$ and require $j(t)$ to be a unit and $q\equiv1\bmod 4t^7$. Take $q$ sufficiently large compared with the fixed denominators below. These conditions are compatible with every prescribed original two-point Kummer marking by the preceding note. The bound on the power of $t$ is only for the finite list used here.

There is an explicit integral comparison cycle $V$ formed from finitely many fixed rational cusp paths such that
$$
                      A\cdot V=41j(t)^2 L(0,\chi_{-164})\pmod M .     \tag{1}
$$
Our convention is the complex orientation of the surface and the ordered intersection $(A,V)$; reversing the convention reverses all displayed intersections. The right side is a unit outside finitely many fixed study primes, by the class number formula for the fixed imaginary quadratic field of discriminant $-164$. It is computed without any native elliptic central derivative or usual Selmer hypothesis.

We also determine exactly where this unit can occur. The class $(T_t-a_t(k))V$ is in the common kernel of every degeneracy pushforward to the old elliptic $X$ and has intersection $\#X(\mathbf F_t)$ times (1) with the original, unchanged $A$. Conversely a fixed explicit comparison can have zero total intersection and primitive old sum image. For $V$ itself the contribution of the fixed rank-two elliptic sum factor and that of its orthogonal complement are given separately in (6) below. A unit on the whole curve consequently does not imply a unit for the original usual elliptic coefficient.

## Fixed cusp clusters

For a rational number $u$ of reduced denominator four times an odd divisor of a power of $t$, set
$$
 \sigma_u=41\gamma(u)-\sum_{b\bmod41}\gamma(u+b/41),\qquad
 v_k=\sum_{h=0}^{t^k-1}\sigma_{(h+1/4)/t^k}\quad(k\ge0).
$$
These are integral absolute cycles on $Y$, on $Z$ and on $X$. For each $\sigma_u$ the endpoints have old denominator gcd four and the same class at this cusp: the invariant for a reduced numerator $a$ and denominator $4d$ is $ad\bmod4$, and multiplying both by 41 does not change it. At $q$ all these endpoints have denominator prime to $q$, so there is only one local cusp label. Starts all coincide at $\infty$. A reduction by an odd common factor prime to the level leaves the old parameter unchanged since its square is one modulo four. One may equivalently use the 40 nonzero shifts and coefficient 40 on $\gamma(u)$.

We first compute $A\cdot v_k$ for all the fixed indices needed below. Put $D=t^k$, $L=41q$, and let $\mathscr B_q(U)$ be the polynomial modulo $(M,U^3)$ given by
$$
 \mathscr B_q(U)=\sum_{b\in(\mathbf Z/(164q))^\times}
        \chi_{-164}(b) B_1(b/(164q))(1+U)^{j(b)},\qquad
                  B_1(x)=\{x\}-\tfrac12 .
$$
All denominators are prime to $p$. Then
$$
 A\cdot v_k=\frac{41}{2}\chi_{-4}(-41q)\chi(D)
                 [U^2](1+U)^{-j(4D)}\,\mathscr B_q(U)\pmod M.        \tag{2}
$$

## The only local intersection is at the infinite cusp

The following elementary separation works also for the transfer comparison below. Consider the upward-half-plane geodesic with endpoints $\infty$ and $x=u/(sq)$, and another such geodesic with endpoint $v/s'$ or $v/(s'q)$, in either case with bounded $s,s'$ prime to $q$. Suppose a translate of the second crosses the first in the interior, by a matrix with entries $a,b,32q^2c,d$. If $c=0$ the paths are vertical and distinct or coincide. In the present comparisons they cannot coincide, since one rational endpoint has odd denominator and the other has denominator divisible by four. If $c\ne0$, the distance between the translated endpoints on the real line is given by the determinant-one formula. Write $m=32qcu-sa$; in the first case let $l=32q^2cv+ds'$, and in the second let $l=32qcv+ds'$. The condition that $x$ be strictly between the two real endpoints is
$$
                               -ss'<ml<0 .
$$
If $l=0$ one translated endpoint is infinity, resulting again in a vertical geodesic. Modulo $q$ the product $ml$ equals $-ss'$, since $ad=1\bmod q$. For $q>ss'$ the strict interval is impossible. This also works after reducing any endpoint whose displayed denominator contains a cancellable $q$, by using the first case. In our application the final cusps are different even after passing to $Y$: those of $A$ have old denominator gcd one, those of the comparison have old denominator gcd four. Only $\infty$ is shared.

At $\infty$ the local coordinate $e^{2\pi iz}$ places the outgoing ray of $\gamma(x)$ at argument $2\pi x$. For two absolute edge sums with total outgoing mass zero there, and no common ray, the local intersection is minus the sum of the first outgoing weights times the cumulative second weights at those rays. Indeed pair incoming and outgoing rays and smooth them in a small disc. Two oriented arcs with alternating endpoints intersect once with sign fixed by the complex orientation. For the horizontal arc from the negative to the positive real ray followed by the upward vertical arc the sign is $+1$, giving the stated minus sign for the cumulative count. Additivity and zero total weight make the choice of angular cut irrelevant.

Write $C_m$ for the grid of unit masses at the $m$ points $j/m\bmod1$. The measure of outgoing rays of $v_k$ is
$$
                \tau_{1/(4D)}(41 C_D-C_{41D}),
$$
since $D$ and 41 are coprime. Its cumulative at $x$ is, up to a constant, $41\lfloor Dx-1/4\rfloor-\lfloor41Dx-41/4\rfloor$. Inserting $x=a/L$ and using zero total outgoing mass of $A$, the intersection is the sum of the native weights against
$$
                  41 B_1(Da/L-1/4)-B_1(Da/q-41/4).
$$
The second term vanishes on summing the old $\chi$-coordinate for each new residue. In the first, substitute $b=4Da-41q\bmod164q$. This runs through the unit residues in the class $-41q\bmod4$. The native old character becomes $\chi(D)\chi(b)$, and the binomial exponent is $j(b)-j(4D)$. In the other class modulo four the paired term at $-b$ has opposite Bernoulli value and the same old and angular weights. Projection to the original class is therefore one half times $\chi_{-4}(-41q)$ times the full sum twisted by $\chi_{-4}$. This proves (2), including its sign.

## The explicit unit and the true degree-$q$ transfer

Since $\chi(t)=1$ and $j(4t^k)=j(4)+k j(t)$, (2) is a quadratic polynomial in $k$ modulo $M$. Its second difference is the fixed scalar
$$
 B=\frac{41}{2}\chi_{-4}(-41q)j(t)^2\mathscr B_q(0)
                       =41 j(t)^2 L(0,\chi_{-164}).                  \tag{3}
$$
For the last equality the Bernoulli distribution relation gives $\mathscr B_q(0)=-(1-\chi_{-164}(q))L(0,\chi_{-164})$. On this branch $\chi_{-164}(q)=-1$ and $\chi_{-4}(-41q)=-1$. Taking $V=v_3-2v_2+v_1$ proves (1).

The complete physical comparison using the $q$-grid in the preceding note can be decomposed before taking any elliptic projection. For $u=(h+1/4)/D$, form $B_{y,u}$ there by moving every argument of $B_y$ by $u$. Its starts stay at $\infty$. For fixed $y$ the endpoints have the same parameter at $q$, scaled from $y$ by the square of the reduced denominator of $u$, and the same old parameter at four. Thus $B_{y,u}$ is closed. Summing over all $y\ne0$ gives on $Y$
$$
                    \sum_{y\ne0} B_{y,u}
                     =\beta^!\sigma_{qu}^{Z}-\sigma_u^{Y}.           \tag{4}
$$
To see the transfer, the lifts under $z\mapsto qz$ are given on a path starting at $\infty$ by the $q$ paths with endpoints $(x+b)/q$, $b\bmod q$. Indeed conjugating the lower-level group at this map imposes that its upper-right entry vanish modulo $q$, and the $q$ upper translations give the sheets. Summing gives the two full grids of sizes $q,41q$, whereas subtracting $\sigma_u$ removes the omitted multiples. This proves (4) as an oriented path identity. Because $\beta_*A=0$ already in $H_1(Z,\mathbf Z)$, the entire first term in (4) has zero intersection with $A$. Thus the independent unit comes exactly from the fixed higher-level clusters, with the sign in (4). It is not supplied by that lower-level transfer. Weighting $B_{y,u}-2B_{ty,u}+B_{t^2y,u}$ by the native $w(y)$ multiplies (4) modulo $M$ by $j(t)^2$.

## Exact computations in the elliptic and complementary summands

The prime-to-level Hecke action on these same integral cycles gives
$$
        T_t v_0=v_1+v_0,\qquad T_t v_k=v_{k+1}+t v_{k-1}\quad(k\ge1).
                                                                        \tag{5}
$$
Apply the representatives $z\mapsto tz$ and $z\mapsto(z+b)/t$ to both sets of paths of $\sigma_u$. Multiplication by $t$ permutes the 41-grid, and the other representatives give the entire $t$-fold refinement since $t$ and 41 are coprime. On the quarter-shifted grid the multiplication term repeats the preceding grid $t$ times for $k\ge1$; at $k=0$ use $t=1\bmod4$.

Both extremal maps on $v_k$ give the same class $L_k z$ on $X$. Here $z=\sigma_{1/4}^{X}$,
$$
               L_0=1,\quad L_1=a_t(k)-1,\quad
                         L_{h+1}=a_t(k)L_h-tL_{h-1} .
$$
In $a_t(k)$ the argument denotes the fixed modular form. Indeed $q^2u=u\bmod1$ for all the shifts used, and $q^2$ permutes the 41-grid. Formula (5) then proves the recurrence on applying either map. The fixed $z$ is a nonzero integral imaginary period: translation by $1/4$ acts on $X$ by a quarter-turn, and the real period of $\sigma_0$ is $(42-a_{41}(k))L^{\rm alg}(k,1)\ne0$ in the positive-generator normalization. The good Hecke relation and $41=1\bmod4$ also give this directly at $1/4$.

For any of the two-line models with sum morphism $s$ and degree $d_+=2(q^2-1+a_q(k)^2)$, write $\Pi_s=s^!s_*/d_+$. This is the integral self-adjoint projector over $\mathbf Z_p$ onto the elliptic sum factor, which becomes the fixed rank-two twist on the rational model of the preceding note. Put $L=L_3-2L_2+L_1$. The difference endpoint pushforward of $V$ is zero integrally, and $s_*V=2Lz$. We obtain separately
$$
 A\cdot\Pi_s V=\frac{2L}{d_+}(s_*A\cdot z),\qquad
 A\cdot(1-\Pi_s)V=B-\frac{2L}{d_+}(s_*A\cdot z)\pmod M .          \tag{6}
$$
In particular the second term on the right contains the same native coefficient which enters the first. The independent source calculation (3) determines their sum.

A different explicit integral comparison lies entirely in the complementary variety. Put $V'=(T_t-a_t(k))V$. All maps from $Y$ to the fixed old $X$ obtained by the three degeneracies commute with $T_t$ and the latter acts as $a_t(k)$ on the target. Consequently $V'$ maps to zero under all three; its homology lies in the connected kernel of the joint pushforward. Using (5) on $V$ gives the second differences starting at indices 2 and 0, hence (3) gives
$$
                         A\cdot V'=(t+1-a_t(k))B\pmod M.             \tag{7}
$$
This is a unit for sufficiently large $p$, since the fixed multiplier is $\#X(\mathbf F_t)$. Thus an independent unit against the entire native $A$ can be supported entirely in the Prym.

There is also an opposite separation. Choose $b=3$ or 4 with $L_b\ne0$; two consecutive zeros cannot occur in the displayed recurrence. Put $W=(T_t-(t+1))^3v_b$. On indices at least one, the operator induced by (5) on the sequence (2) is the Laurent difference $S+tS^{-1}-(t+1)$, with $S$ the forward shift. It reduces ordinary polynomial degree by at least one. The three applications from $b\ge3$ therefore give $A\cdot W=0\bmod M$, using (2) only at indices between $0$ and $7$. On the other hand
$$
             s_*W=2(a_t(k)-t-1)^3L_b z,\qquad (d_0-d_2)_*W=0 .     \tag{8}
$$
It is primitive away from finitely many fixed $p$. The references $V',W$ thus independently control the whole-surface intersection and the old sum reading, in the respective integral lines. For (8) the contribution of the orthogonal complement is exactly the negative of the elliptic contribution modulo $M$.

The [two fixed cusp arcs](../notes/2026-12-13-two-fixed-cusp-arcs-on-full-integral-homology-and-the-exact-common-denominator-of-rational-resolvent-intersections.md) and the [uniform integral intersection of eight](../notes/2026-12-13-a-uniform-integral-intersection-of-eight-and-a-real-lower-bound-for-the-simultaneous-resolvents-on-growing-levels.md) compute geometric intersections of different marked test cycles. Here the first cycle in (1), (6) and (7) is the entire native quadratic weighting for a single fixed rank-two twist. The branch is inert at 41, where the residual trace of $k$ at $q$ is $-2$, so a $W_q=+1$ new Steinberg system is allowed. No exclusion of that system from the opposite trace branch has been used. The division of the residual complementary pairing between the other $32q$ degeneracy image and the conductor-$q^2$ new part is not determined by (6). In particular (1) and (7) do not prove the desired nonvanishing in the usual elliptic factor.
