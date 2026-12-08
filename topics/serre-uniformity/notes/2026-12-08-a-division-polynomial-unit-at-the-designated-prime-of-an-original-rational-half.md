# A division-polynomial unit at the designated prime of an original rational half

Put $E:Y^2=X^3+3X$, $G=(1,2)$, and use the standard division polynomials $\psi_n$ on this equation, with $\psi_1=1,\ \psi_2=2Y,\ \psi_{-n}=-\psi_n$. Write $W_n=\psi_n(G)$ and, for $n\ne0$,
$$
                         U_n=2^{\,1-n^2}W_n^4.
$$
Let $p>37$ be the designated first exceptional prime of the negative-square family with common Cartan and quadratic resolvent field $\mathbf Q(\sqrt{-3})$. Take unequal coprime positive square powers $u=a^{2P},v=b^{2P}$ prime to six, $P=p^h$. Let $S=u^2-v^2$, $D=u^2+v^2$, and consider $P_-=(-S,2uS)$, $P_+=(S,2vS)$ on $C:y^2=x^3-3S^2x+2S^2D$. The same calculation works with the first-layer Tate residue conditions in place of exceptionality.

Write $d=\operatorname{ord}_{E(\mathbf F_p)}G$ and $A_p=v_p(B_d)$, where $B_m$ is the positive square root of the reduced denominator of $X([m]G)$ on the displayed equation for $E$. Set
$$
 T_p=\min_{m=d-1,d+1} v_p(U_m^{\,p-1}-1).
$$
Both arguments of the valuation are nonzero. The two integers $A_p,T_p$ can be evaluated with division polynomials on one fixed curve at $p$. No reduction orders at the possibly much larger conductor primes enter them.

Take $k=h+1$ under the first-layer Tate congruences $q\equiv\pm1\bmod p$ at all $q\mid ab$. More generally, $k=h+e$ works if all these congruences hold modulo $p^e$, $e\ge1$. If $P_-$ has a rational half, the odd index $N$ for that half and its branch label $s\in\{\pm1,\pm3\}$ in the [original order calculation](2026-12-08-simultaneous-order-lifting-at-the-poles-of-an-original-half-point.md) satisfy
$$
 \begin{split}
  v_p(N^2-s^2)&\ \ge\
  \max\{0,\ k-A_p,\ \min(k,A_p)-T_p\},\\
  p\mid \operatorname{ord}_{E(\mathbf F_q)}G\quad(q\mid v)
       &\ \Longrightarrow\quad \min(A_p,T_p)\ge k.             \tag{1}
 \end{split}
$$
The second conclusion also holds if $p$ divides this order at any $q\ge5$ dividing $u+v$. The switched half has the same necessary condition with $u,v$ interchanged. This adds a division-polynomial unit test when the point itself already lifts to the full required order modulo $p^k$.

## The normalization at two and three

For every nonzero odd $n$ one has the exact equality
$$
                 |W_n|=2^{(n^2-1)/4} B_n,\qquad v_3(B_n)=v_3(n).       \tag{2}
$$
At every odd prime, $G$ is integral and nonsingular on the reduced Weierstrass model. This includes the cusp model at three, since the ordinate of $G$ is a unit there. There is zero common valuation of $\phi_n(G)$ and $\psi_n(G)^2$ in $X([n]G)=\phi_n(G)/\psi_n(G)^2$. Consequently $v_q(W_n)=v_q(B_n)$. One may apply Proposition 3.9 of [*Common valuations of division polynomials*](https://doi.org/10.1017/prm.2024.7), on this minimal equation (the discriminant valuations at $2,3$ are below twelve). At three the order of the reduction is three in the nonsingular locus; $X(3G)=121/9$ gives depth one. The formal logarithm is an isometry at positive integral depth over $\mathbf Q_3$, proving $v_3(B_n)=v_3(n)$.

At two, $2G$ has abscissa $1/4$ and lies in the kernel of reduction. All odd multiples of $G$ reduce to the same singular point in the Weierstrass model: they differ from $G$ by a point in the formal group. Equivalently they are in its coset, and translation by a formal point preserves the reduction of the affine integral coordinates of $G$. This last assertion also follows directly by the formal addition formulas, expanded in $-X/Y$ at the identity. Thus $X(nG)$ is odd and $Y(nG)$ has valuation one, by $X(nG)^2+3\equiv4\bmod 8$. In particular $v_2(B_n)=0$. For odd positive $n$, the leading coefficient $n$ of the polynomial $\psi_n(X)$ is odd and its degree is $(n^2-1)/2$. Hence $v_2(\psi_n(2G))=-(n^2-1)$. The two evaluations of the composition identity at $2n$ give
$$
        \psi_2(nG)\,W_n^4=\psi_n(2G)\,W_2^{n^2}.
$$
Here the two $\psi_2$ values have valuation two. This proves the missing valuation in (2), also for negative $n$ by the sign convention.

The actual half has reduced denominator $\sqrt v$ on the model $E_*:Y^2=X^3+243X$, $G_*=(9,54)$ at the same index $N$. On $E$ its reduced denominator is $B_N=3^j\sqrt v$, where $j\in\{0,1\}$ and $s=\pm3^j$ on the same branch. For completeness the only change of abscissa is $X_*=9X$, and $B_N$ has valuation at most one at three since $\sqrt v$ is prime to three. Equation (2) makes $j=v_3(N)$. For verification, the coprime chord parameters $c,d_0$ give $AB/(c^2-3d_0^2)^2=v/u$, with $A=c^2+2cd_0+3d_0^2$, $B=c^2-2cd_0-5d_0^2$ and $X(NG)=(c^2+4cd_0+d_0^2)^2/(AB)$. When $3\mid c$, the denominator $AB$ has valuation two and its displayed numerator is a unit. When $3\nmid c$, $AB$ is a unit. These are the same branches used at the designated prime. The two cases give $[N]G\equiv[s]G\bmod p^k$. In particular $9\nmid N$ for any square endpoint prime to six.

## A second scalar from the same multiple

Every prime factor of $b$ is $\pm1\bmod p^e$, so $b^P\equiv\pm1\bmod p^{h+e}$. Since $B_1=1$, $B_3=3$, (2) gives
$$
              (W_N/W_s)^4 \equiv 2^{\,N^2-s^2}\pmod {p^k}.          \tag{3}
$$
Put $j_0=\min(k,A_p)$ and take $m=d+1$ or $d-1$, so $[m]G\equiv G$ or $-G$ modulo $p^{j_0}$. In both cases $\psi_N(mG)\equiv W_N$ and $\psi_s(mG)\equiv W_s$ because $N,s$ are odd and their division polynomials are even as functions of a point. The affine coordinates used here are integral at $p$, since the reduced points are nonzero. The numbers $W_m,W_s,W_N$ are $p$-units: $d>3$ because $G,2G,3G$ are all affine at $p>37$. Evaluating
$$
         \psi_m(nG)W_n^{m^2}=\psi_n(mG)W_m^{n^2}
$$
first for $n=N$ and then $n=s$, and using $[N]G\equiv[s]G\bmod p^{j_0}$, gives
$$
                (W_N/W_s)^{m^2-1}\equiv W_m^{N^2-s^2}\pmod{p^{j_0}} .
$$
The common $\psi_m(sG)$ is a $p$-unit since the reduction of $[ms]G$ equals $\pm[s]G\ne O$. Taking fourth powers and applying (3) yields the exact constraint
$$
                U_{d-1}^{N^2-s^2}\equiv U_{d+1}^{N^2-s^2}
                            \equiv1\pmod {p^{j_0}}.                \tag{4}
$$
The valuations defining $T_p$ are finite. For even $m$, $v_2(U_m)\equiv1\bmod4$ so $U_m\ne1$. For odd $m=d\pm1$, (2) gives $U_m=B_m^4$. The scaled model has integral multiples only at $|m|=1,3$ by (5) in the [prime-index calculation](2026-12-08-two-prime-divisors-and-the-prime-index-of-an-original-rational-half.md). Scaling preserves integrality in the direction $E\to E_*$, and $B_3=3$. Since $m\ge3$, this excludes $B_m=1$. All $U_m$ are positive and so cannot be other rational roots of unity.

Raising (4) to the power $p-1$ and applying the ordinary unit lifting formula gives the last term in the first inequality of (1). The other term follows from $d\,p^{\max(0,k-A_p)}\mid N-s$. For $q\mid v$, reduction gives $d_q=\operatorname{ord}_{E(\mathbf F_q)}G\mid N$. For $q\mid u+v$, the [two contact relations](2026-12-08-the-order-of-a-fixed-rational-point-on-both-original-contact-factors.md) give $d_q\mid N^2+1$ or $d_q\mid N^2+9$, including the triple branch. If $p\mid d_q$, these give $N^2\equiv0,-1$, or $-9\bmod p$, each distinct from $s^2\equiv1,9$. The first inequality therefore gives $A_p\ge k$ and then $T_p\ge k$. This conclusion requires one prime on the tested endpoint or one on the sum, with its reduction order divisible by $p$. It imposes no condition on the size of the remaining supports and asserts no distribution of the two valuations as $p$ varies.

## A bound on the integer index at a supersingular designated prime

Suppose $p\equiv11\bmod12$. Use the original cubic field and assume one of the even principal-series or either-parity cuspidal systems in the prime-index calculation lacks its specified new Mordell–Weil rank. For a half at a nontrivial endpoint it follows there that $|N|<p\sqrt{\log p}$ and $|N|>3$. Since $p\equiv3\bmod4$, the bijection $X\mapsto-X$ on $\mathbf F_p$ cancels the nonzero terms in the character sum for $E$ and gives $\#E(\mathbf F_p)=p+1$. Define computable integers
$$
 c=(p+1)/d,\quad M=\left\lfloor(p\sqrt{\log p}+3)/d\right\rfloor,\qquad
 o=\operatorname{lcm}_{t=d-1,d+1}\operatorname{ord}_{\mathbf F_p^\times}(U_t).
$$
Then $N=s+md$ for some $0<|m|\le M$, and
$$
                              o\mid 4m(m+sc).                      \tag{5}
$$
Indeed (4) gives $o\mid N^2-s^2=md(md+2s)$. Multiplication by $c^2$ and reduction modulo $o\mid p-1$ replaces $cd=p+1$ by $2$, giving (5).

In particular $o>4M(M+3c)$ forces $m=-sc$, hence $N=-ps$. The same conclusion follows if $o$ has an odd prime factor exceeding $M+3c$. In this case the existence of any half under the rank hypothesis forces $\min(A_p,T_p)\ge k$ **without choosing a pole of prescribed order**. In fact $G$ at every prime of the tested endpoint has order dividing $|ps|$, and that order cannot divide $3$. Hence $p$ divides each order and (1) applies. The integer sign in $N=-ps$ is relative to the same $s$ as in the original calculation.

When the stated order condition holds, it also gives a finite test at just this prime, independent of both endpoint sizes. For a half of $P_-$, form the four integers $N\in\{\pm p,\pm3p\}$, take $Q=[(N-1)/2]G+\tau$ for $\tau=O,(0,0)$, and evaluate
$$
 f(Q)=\frac{2X(Q)-\lambda^2+1}{\lambda^2-3},\qquad
 \lambda=\frac{Y(Q)-2}{1-X(Q)} .
$$
Its positive finite values give at most eight reduced ratios $\sqrt{v/u}$; the coprimality and positivity conditions recover each ordered pair $(u,v)$ uniquely. The divisors of exceptional chart points do not cause ambiguity here: the poles of the slope are $G$ and $-G$, and the chart $O$ is excluded by $|N|\ge p$. Also $\lambda^2=3$ has no rational slope. For $P_+$ interchange the endpoints. This computation is conditional on the displayed multiplicative-order criterion at $p$, whose distribution is not needed.
