# R1838 — The global inert Frobenius primitive in the original factorial content lattice

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-global-inert-frobenius-primitive-in-the-original-factorial-content-lattice.md)。以下保留全部证明正文。

# The global inert Frobenius primitive in the original factorial content lattice

Let $h_n$ be the actual Hermite derivatives, $H(T)=\sum h_{2k}T^k/k!$, and enlarge the fixed exceptional set $S$ to include primes up to 67 and the divisors of $d$. Let $F(T)=\sum a_kT^k$ be the series of [the global Euler primitive](../notes/2026-12-10-one-rational-euler-primitive-on-all-inert-critical-disks-without-a-tame-projector.md), formed from $I^2H(dT)$ with the increasing-prime (smallest on the left) ordered factors
$$
 V_p f(T)=f(T^{p^2}/p^{p-1}),\qquad E_p=(1+p^{-3}V_p)(1+p^{-1}V_p)
$$
at the retained inert primes. Use the original factorial content from R1614,
$$
 D(j)=\prod_{\substack{p\notin S\\p\ {\rm inert}}}
 p^{v_p(j!)-v_p((p\lfloor j/(p+1)\rfloor)!)},\qquad v_j=h_j/D(j).
$$
The $v_j$ are $S$-integral. Put $k_{\rm sp}=\prod_{p\notin S,\ {\rm split}}p^{v_p k}$ and $r_{\rm in}(k)=\prod_{p\notin S,\ {\rm inert},\ p\mid k}p$. For $k>0$ define
$$
       Y_k=k_{\rm sp}^2r_{\rm in}(k)^6\,\frac{k!}{D(2k)}a_k.       \tag{1}
$$
At every retained split prime all $Y_k$ are integral. At each retained inert $p$ all $Y_k$ are integral exactly when the usual $p$-primary group of $E_{225}$ is infinite. When it is finite, their $p$-denominators are unbounded. The identity word before the two explicit $k$-factors is $d^kv_{2k}/k^2$.

At an inert $p$ put $r=p+1$ and
$$
 w(k)=v_p(k!)-v_pD(2k),\qquad \rho(k)=k/r-w(k),\qquad b=2k\bmod r,\quad 0\le b<r .
$$
In the [signed heat return](../notes/2026-12-10-a-single-rational-heat-germ-with-disjoint-native-and-nonnative-inert-frobenius-spectra.md) $\rho(k)$ is the valuation of the integral factor $C_b(k)$, by $v_p((pm)!)=m+v_p(m!)$ for $m=\lfloor 2k/r\rfloor$. Its factorial recurrence gives
$$
                 \rho(p^2k)=\rho(k)+{\bf1}_{b>0}.                    \tag{2}
$$
Thus $V_p$ in the coefficient norm with exponent $w$ loses exactly one position if $b>0$, and zero otherwise. A summand of $E_p$ loses at most six, and its nonconstant terms occur only at indices divisible by $p^2$.

For the pure $p$ factor write $k=p^{2h}u$ with $v_p(u)\in\{0,1\}$. In the normalized disk the coefficient before the two $E_p$ differences is
$$
 \frac{C_b(u)K_b(u)\lambda_b^h}{(p^{2h}u)^2}\,R_b(p^{2h}u),\qquad
 \lambda_0=1,\quad\lambda_b=-p\ (b>0).
$$
The factor $d^k$ contributes a fixed Teichmüller unit on this orbit and a restricted exponential unit absorbed in $R_b$. Passing from the disk norm to $w(k)$ subtracts $\rho(u)+h{\bf1}_{b>0}$ from the valuation. In the nonnative classes the two differences kill Taylor degrees zero and one when $h\ge2$. For each degree $j\ge2$ the surviving term, after subtracting that valuation, is bounded below by
$$
                 (2j-4)h+2-4j+(j-2)v_p(u)\ \ge -6 .
$$
For $h=0$ the pure term has valuation at least $-2v_p(u)$. For $h=1$ its original term has valuation at least $-4-2v_p(u)$, and the translated term loses at most four from its value at $u$. This proves the same bound, with integrality when $p\nmid k$. In the native class vanishing of the true first derivative is precisely $\operatorname{ord}_0R_0\ge2$. It makes the raw primitive integral relative to $w$ since the original $C_0(u)$ is still present, and (2) gives a loss of at most four under $E_p$. With a nonzero first derivative the pure response instead has valuation $-2h+O_p(1)$ for $u=r/2$. The multiplier at its leading eigenvalue $p^{-2}$ is $(1+p^{-1})(1+p)$, nonzero.

Legendre's formula gives
$$
  w(x)\le x/(p-1),\qquad
  w(x)\ge x/(p+1)-3-2\log_p(2x)\ge x/(2(p+1))\quad(x\ge32p).
$$
The middle estimate follows by bounding the digit sums for $x$ and $p\lfloor2x/r\rfloor$. The last follows at $32p$ and then by monotonicity. For $x<32p$ we have $2x<p^2$ and
$$
   w(x)=\lfloor x/p\rfloor-\lfloor 2x/p\rfloor+\lfloor 2x/(p+1)\rfloor\ge0.
$$
For $x<p$ the last two floors coincide, since $2x=p$ is impossible. For $x\ge p$ they differ by at most one. For any occupied foreign multiplier $M>1$, a product of squares of primes exceeding 67, it follows that $w(Mj)\ge w(j)$. Indeed for $Mj<32p$ one has $j<p$, and otherwise the assertion follows from the two bounds. If the foreign primes are all greater than $p$, then $M\ge(p+1)^2$ and $w(Mj)-w(j)\ge2v_pj$. This pays the entire original division by $j^2$ for nonidentity inner words. Their foreign scalars are $p$-units. Applying $E_p$ then costs at most six, paid by (1) wherever it occurs. All outer factors preserve the estimate since they preserve $v_p(k)$. On $k=p^{2h}r/2$ every foreign multiplier divides $r/2$. Each fixed $M>1$ gives $w(k)-w(k/M)\gg_p k$, by the digit-sum estimate in both directions with error $O_p(\log(2k))$. Thus no foreign summand cancels the native pole. At split $p$ every substitution is foreign, $v_p(k!)$ is increasing, and the multipliers preserve $v_p(k)$. This proves (1).

There is also an exact return to the original integer-weight square. Set
$$
       J(T)=\sum_{k>0}\frac{a_k^2}{\binom{2k}k}T^{2k},\qquad Q(T)=\sum_{n>0}h_n^2T^n/n!.
$$
Since the odd Hermite derivatives vanish, squaring the identity word gives precisely $16I^4Q(dT)$. At every finite place
$$
       \frac{(2k)!}{D(2k)^2}[T^{2k}]J=
       \left(\frac{k!}{D(2k)}a_k\right)^2 .
$$
All local conclusions transfer by squaring, including the unbounded denominators. For $R=\operatorname{rad}H(dT)<1$, the radius of $F-I^2H(dT)$ is at least one. The identity coefficient has exponential rate $R^{-1}$ in index $k$. Its cross term with the error has rate at most $R^{-1}$ and its square has rate $R^{-2}$. Since $\binom{2k}k^{1/k}\to4$, the radii in the actual $T$ variable satisfy
$$
             \operatorname{rad}\bigl(J-16I^4Q(dT)\bigr)\ge2\sqrt R,\qquad
             \operatorname{rad}J=2R .
$$
The positive rational squares therefore preserve the dominant complex coefficient scale and the finite denominator test.