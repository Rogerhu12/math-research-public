# R1531 — 原完整角权的整椭圆Fourier对偶与真加法矩阵

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-integral-fourier-matrices-for-the-original-elliptic-traces-and-the-complete-angular-weight-of-the-quadratic-robert-test.md)。以下保留全部证明正文。

# Integral Fourier matrices for the original elliptic traces and the complete angular weight of the quadratic Robert test

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $\nu=dx/(2y)$. We give a fixed addition matrix for each of the two marked rational differentials of the [division-coordinate formula](../notes/2026-12-09-three-dyadic-pencil-maps-and-four-digits-from-fixed-division-coordinates-for-the-native-holomorphic-trace.md). Its entries are integral away from a fixed finite set and the heights of its order-$m$ determinants are $O(m^2)$. At an inert study prime, on every square $p^{2k}$, its defect in the integral reduction is exactly four for the angular component defining the supersingular test. We also compute the additive Fourier transform of the actual multiplicative angular weight in [the local quadratic Robert test](../notes/2026-12-09-the-local-quadratic-derivative-of-the-actual-robert-products-and-four-honda-coefficients-at-an-inert-prime.md). This gives a second, fixed family of rational functions at the same marked division points for the complete original residue.

Use the normalized complex lattice $\Lambda=\Omega\mathcal O_K$, the equianharmonic sigma and zeta functions, $A_\Lambda=\operatorname{area}(\Lambda)/\pi$, and $Z(z)=\zeta(z)-\bar z/A_\Lambda$. For a zero-mass finite divisor of old torsion points with coefficients $w_B$ put
$$
 G(z)=\sum_B w_B Z(z+B),\qquad \sum_B w_B=0 .
$$
The terms in $\bar z$ cancel. The functions used here are regular at $O$. For $s=1,5$ the original $G_s$ uses $w_{vA}=v^s/6$, $v\in\mu_6$, with $A$ in the orbit $\mathcal A$ of the primitive point $\Omega/90$ under $\ker\eta$. Here $\eta$ is the primitive finite character of conductor $(90)$ of the original Hecke character and $\eta(v)=v^{-1}$ on global units. Thus $G_s(vz)=v^{s-1}G_s(z)$. The bare $\zeta(z+B)-\bar B/A_\Lambda$ used in the division-coordinate formula gives exactly the same function. Fix a common multiple $M$ of the orders of the old points, with $M=90$ for both $G_s$. Enlarge the finite coefficient field and exclude bad primes of this fixed data when necessary.

## An exact tensor on a finite flat group

For $n=p^k$, $k\ge1$, put $H=E[n]$ and use its perfect alternating Weil pairing with the following choice of sign. From complex representatives $P,Q$ write
$$
 e_n(P,Q)=\exp\big(n(P\bar Q-\bar P Q)/A_\Lambda\big).
$$
Reversing the sign replaces $Q$ by $-Q$ in the Fourier transform. For a function $F$ integral on $H$, the following formula on the characteristic-zero fiber defines an **integral isomorphism** of the finite function module at an inert good $p$:
$$
             \widehat F(Q)=\frac1n\sum_{P\in H}e_n(P,Q)F(P).
                                                                      \tag{1}
$$
Here and below $p\nmid M$. To check integrality and the lattice in (1), use $t=-x/y$. In the supersingular case all of $H$ belongs to the formal group. Its algebra $A_H$ has a presentation $W[t]/(w_n(t))$ over a good unramified integer ring containing the fixed data, with $w_n$ the monic distinguished polynomial of $[n](t)$. Its degree is $n^2$, and its reduction is $t^{n^2}$. Write $[n](t)=w_n(t)U_n(t)$ with $U_n$ a unit and $\nu=b(t)\,dt$, $b(0)=1$. Differentiation of the isogeny identity gives
$$
                 w_n'(t)=n\,b(t)/U_n(t)\quad\text{in }A_H.
$$
For a separable monic polynomial $w$ the field trace of $a/w'$ is the coefficient of degree $\deg w-1$ in the representative of $a$ of degree $<\deg w$. This follows by partial fractions or interpolation. The resulting coefficient pairing is perfect over the integer ring as well: in the power basis its reversed triangular part has unit diagonal. Thus $(f,h)\mapsto \operatorname{Tr}(fh)/n$ is an integral perfect pairing on $A_H$. It remains perfect after tensoring with $A_H$ in another variable. The Weil pairing is an integral unit on $H^2$. This proves that (1) is integral. Character orthogonality and the alternating convention give $\widehat{\widehat F}=F$, first over the generic fiber and then integrally.

The rational function $G(P+Q)$ has no pole in a neighborhood of $(O,O)$. Define a matrix independent of the study prime by
$$
       K_m(i,j)=[t^i u^j]\,G(P(t)+P(u)),\qquad 0\le i,j<m,          \tag{2}
$$
where $P(t)$ is the actual formal point. Its entries are integral outside fixed primes. At every archimedean and every excluded finite place, convergence of the fixed algebraic addition germ bounds the absolute values of its coefficients by a constant to the power $i+j+1$. The determinant bound, including the archimedean factor $m!$, gives logarithmic height $O(m^2)$, also for any minor. In characteristic zero the determinant of (2) is also that of $((D^{i+j}G)(O)/(i!j!))_{i,j<m}$, since substituting the two formal logarithms is unit triangular in each variable. Reduction and ranks below are always taken in the algebraic parameter lattice (2); a change to divided derivatives can have denominators once $m\ge p$.

Take $m=n^2$. In the residue field, (2) is the tensor of the restriction of $G(P+Q)$ to $H\times H$. Its rank equals that of the map $h\mapsto n^{-1}\operatorname{Tr}_P(G(P+Q)h(P))$, by the perfect pairing. The involution $P\mapsto -P$ turns this map into convolution by $G$ with the normalized trace measure. Transformation (1) turns convolution into multiplication by $\widehat G$. These identities are checked by changing variables over the characteristic-zero fiber; all the maps are integral on the indicated modules. In the special algebra $k[t]/t^m$ multiplication by a nonzero class of order $j$ has kernel dimension $j$. We now determine this order.

## The fixed rational functions which diagonalize the addition kernel

For a nonzero old point $B$ set
$$
 \Psi_B(w)=\exp(-w\bar B/A_\Lambda)
                  \frac{\sigma(w+B)}{\sigma(w)\sigma(B)} .
$$
It is independent of the lift of $B$. On writing $w=Mz$, the resulting function on $E$ is rational and defined over a fixed algebraic field. Its multipliers under $\Lambda$ in $w$ are the finite characters attached to $B$, killed by $[M]$. Its divisor in the variable $z$ is algebraic, and its leading coefficient $1/M$ at $O$ is algebraic. These facts give algebraic descent by the one-dimensional space of functions with the specified divisor. All the functions below range over a fixed finite set because the points $[n]B$ depend only on $n\bmod M$.

For each $Q'\in H$ the exact formula, including the marked prime-to-$p$ automorphism $[M]$, is
$$
       \widehat G([M]Q')=F_{n}(Q'),
       \qquad F_n(z)=\sum_B w_B\,\Psi_{[n]B}(Mz).                  \tag{3}
$$
The sum on the right is regular at $O$ since its pole residues add to zero. For the proof, first take $Q\ne O$. The function $\sum_P e_n(P,Q) Z(z+B+P)$ has zero antiholomorphic part by orthogonality. Its poles and transformation by translations from $H$ are exactly those of $n\Psi_Q(n(z+B))$. The residues agree at $z=-B$ and hence everywhere under translation. Their difference is a constant in a nontrivial character space and therefore zero. Take $Q=[M]Q'$ with the complex representative $M q'$ and $nq'\in\Lambda$. Interchanging the two variables of sigma replaces $\Psi_{Mq'}(nB)$ by $\Psi_{nB}(Mq')$ times $\exp(((nB)\overline{Mq'}-(Mq')\overline{nB})/A_\Lambda)$ or its inverse. This factor is one since $MB$ and $nq'$ are both in $\Lambda$. At $Q'=O$ the finite part on the right is $\sum_Bw_B Z(nB)$; on the left the ordinary distribution identity $\sum_P Z(z+B+P)=nZ(n(z+B))$ gives the same value. This proves (3) on every point. The reduction in a formal neighborhood of zero is integral outside a fixed set of primes so that equality also holds on the finite flat scheme. Multiplication by $M$ is an automorphism there.

For $G_s$, the order of $F_n$ at zero is exactly $4$ for $s=5$ and $6$ for $s=1$, uniformly after omitting finitely many primes. Here is the nonvanishing calculation. Its rotation weight is $s-1$. For $s=1$ the possible constant is zero: the sum is the primitive original weight-one value at $L(E_{225},1)=0$, up to a nonzero sixth-root factor from multiplication of the full orbit by $n$. For either $s$, take $k=5$ when $s=5$, and $k=7$ when $s=1$. The coefficient at degree $k-1$ is the fixed nonzero normalization $(-M)^{k-1}$ times
$$
       \sum_{\gamma\in\Lambda,\ \gamma\ne0}\gamma^{-k}
                       \sum_B w_B\,\exp((\gamma\overline{nB}
                                        -\bar\gamma nB)/A_\Lambda) , \tag{4}
$$
with the sign of the finite additive character consistently determined by the theta convention. Indeed the Kronecker identity identifies $\Psi_B(w)$ with the Eisenstein–Kronecker series $K_1(w,B,1)$ after cancelling the exponential. Differentiating at degree $k-1\ge4$ gives the absolutely convergent lattice series; equivalently sum the principal parts of its poles after that many derivatives. The latter series has absolute convergence and the same quasi-periods, and its possible constant with a nontrivial character is zero. See [Bannai–Furusho–Kobayashi, Theorem 2.5](https://www.math.nagoya-u.ac.jp/~furusho/paper/BFK.pdf).

The inner sum is the additive transform of the full primitive multiplicative character on $\mathcal O_K/(90)$, extended by zero on the nonunits, times a fixed scalar. The alternating pairing with the lattice is perfect modulo $90$. At each local conductor a nonunit frequency has zero sum: multiply the summation variable by an element in the last principal-unit kernel where the primitive character is nontrivial. Unit frequencies give a character times the nonzero primitive Gauss sum; the nonzero value follows also by finite Fourier inversion and transitivity on the units. Thus the outer sum is supported on elements prime to $90$. Under multiplication of $\gamma$ by $v\in\mu_6$ the inner sum changes by $v^s$, so the quotient by $\gamma^k$ is invariant under changing generator. Class number one now identifies (4) with a nonzero constant times an ideal Euler product whose Euler terms have absolute values $(\mathrm N\mathfrak l)^{-k/2}$. Its absolute convergence gives a nonzero value. These leading coefficients are algebraic by (3), and the finitely many possible values are units at all sufficiently large study primes. This gives the exact rank statement
$$
   \operatorname{corank}_{k}K_{p^{2h}}(G_5)=4,\qquad
   \operatorname{corank}_{k}K_{p^{2h}}(G_1)=6
       \qquad(h\ge1,\ p\text{ sufficiently large and inert}).      \tag{5}
$$
In the second formula $G_1$ names the weight-zero elliptic function even at an inert prime. It does not replace the weight-four elliptic function of the original supersingular fourth-digit criterion.

One can compute the full elementary divisors on the finite flat group as well. In $A_H$, the right side of (3) is $t^j$ times a unit for $j=4,6$ respectively. This follows from its exact characteristic-zero vanishing to order $j$ and the unit leading coefficient just proved. The substitution by $[M]$ preserves that ideal. Consequently the cokernel of the integral convolution map is
$$
             W[[t]]/(t^j,[p^h](t))
                  \simeq W\ \oplus\ (W/p^h W)^{j-1}.               \tag{5a}
$$
Indeed for $p>j$ the formal logarithm and inverse are integral through degree $j-1$. They identify the ideal generated by $[p^h](t)$ in this truncated ring with $(p^h t)$. Thus the finite flat addition tensor has one zero elementary divisor, exactly $j-1$ nonzero divisors of valuation $h$, and $p^{2h}-j$ units. Its tensor is taken modulo the distinguished polynomial in **each** variable. Formula (2) is instead the truncation modulo $t^m,u^m$. The two reductions agree in characteristic $p$. Their equivalence modulo higher powers of $p$ would require a further argument.

## Additive Fourier transform of the actual angular derivative

Use the actual initial old point of the local quadratic Robert construction. Its possible sixth-root rotations range over a finite set as the study prime varies. The same integral transform applies to the elliptic-unit function
$$
             J(z)=\sum_{A\in\mathcal A}D\log f(A+z)
$$
and the chosen smoothing ideal $\mathfrak l=(\lambda)$ prime to $(90p)$ in the local quadratic Robert test. With its reciprocal Robert function one has
$$
 D\log f(z)=\sum_{C\in E[\lambda]} Z(z+C)-(\mathrm N\lambda) Z(z).
$$
Both sides are elliptic, with the same residues and poles; oddness gives the constant. Thus $J$ has the representation $G$ used above by old marks $B=A+C$ and $A$, with total weight zero, and one may take $M=90\mathrm N\lambda$. Both $J(0)$ and $\widehat J(0)$ vanish. In fact the first is the original primitive central zero after smoothing, and the second is $\sum_Bw_B Z(nB)$. Multiplication by $n$ permutes $E[\lambda]$ and carries $\mathcal A$ to a single sixth-root rotate. The zeta distribution along $[\lambda]$ and multiplication of $\mathcal A$ by $\lambda$ then express the result as a linear combination of sixth-root multiples of the same central zero.

Now take $n=p^2$, $H=E[p^2]$ with one marked generator $R$ for the $\mathcal O_{K,p}/p^2$-module. Write a unit label $x=[u](1+p[a])$ with $u\in\mathbf F_{p^2}^\times$, $a\in\mathbf F_{p^2}$ and Teichmüller lifts in brackets. Put $j(x)=\kappa(a-a^p)\in\mathbf F_p$ for the fixed nonzero trace-zero $\kappa$ of the marked anticyclotomic index. For any rational-valued function $w$ on $\mathbf F_p$ put $W(xR)=w(j(x))$ on units and zero elsewhere, with $\bar w=p^{-1}\sum_{b\in\mathbf F_p}w(b)$. Then
$$
                 \widehat W=W-\bar w+p^2\bar w\,1_{\{O\}} .         \tag{6}
$$
This formula is exact in characteristic zero on geometric points, without asserting integral extension of the individual indicator functions. To see it, units with any fixed $j$ label form a union of primitive cyclic lines with their non-generators removed. For an arbitrary primitive line $L$ in a symplectic module $(\mathbf Z/n)^2$, the transform of its generator indicator is
$$
              1_{L}-p^{-1}1_{(pL)^\perp}.
$$
In fact $L=L^\perp$, has size $n$, and the subgroup $pL$ has size $n/p$. For a primitive point the second term ranges through the $p$ lifts of its line modulo $p$; on those lifts $j$ takes each value once, by its rational-line kernel. This gives $W-\bar w$ there. At a nonzero point of $pH$ the first term sums over the $p$ lifts of its one residual direction; the second sums over all $p+1$ residual directions with their lifts. Thus the result is $-\bar w$. At zero the result is $(1-p^{-1})p(p+1)\bar w$, giving (6).

With the original convention $w(b)=\binom{\langle b\rangle}{2}$ on representatives $0,\ldots,p-1$, the value of $\bar w$ is $(p-1)(p-2)/6$. The angular test itself satisfies
$$
 \frac1p\sum_{x\in H}W(x)J(x)
       =\frac1p\sum_{x\in H}W(x)\widehat J(x)
       =\frac1p\sum_{Q'\in H}W([M]Q') F_n(Q').                    \tag{7}
$$
Indeed the finite Parseval identity pairs $\widehat W(-x)$ with $\widehat J(x)$ in our convention. The former is even. The two correction terms in (6) disappear by $\sum_x\widehat J(x)=n J(0)$ and $\widehat J(0)=0$. In fact $W([M]Q')=W(Q')$ because the rational unit $M$ leaves the anticyclotomic index unchanged. Thus (7) retains the entire native marked sum, including its division by $p$ and the original smoothing. The integrality and equivalence of its nonzero residue to the unit condition on the divided local Euler class are those of formula (13) in the local quadratic Robert test. Equation (7) holds before taking the residue.

At all depths $n=p^r$ with $r\ge2$ the same line calculation gives a useful extension. Give each primitive cyclic line a weight whose sum on each set of $p$ children of a line modulo $p^{r-1}$ vanishes. Extend the weights to values on their generators and put zero on nonprimitive points. This entire function is fixed by (1). On a primitive point the correction is its parent average. On a nonprimitive point each of the two membership conditions in the line formula depends only on the parent line, so its total vanishes. In particular primitive anticyclotomic character weights of exact wild depth have this exact property. This comparison retains all compatible elementary angular differences, not just the single value at one torsion point.

More explicitly, put $L_c(x)$ for the line modulo $p^c$ through the primitive part of $x$. Let $w_c$ be the average of the prescribed level-$r$ weights over all level-$r$ lines above each depth-$c$ line, and $w_0$ the overall mean. For $x$ of exact order $p^c$, $1\le c\le r$, the depth-$c$ contribution to the transform is
$$
 p^{r-c}\big(w_c(L_c(x))-w_{c-1}(L_{c-1}(x))\big).
$$
To these contributions on their disjoint primitive shells add
$-p^{r-2}w_0\,1_{E[p]}+p^r w_0\,1_{\{O\}}$. This follows by counting the lines containing $x$ and the lines satisfying $x\in(pL)^\perp$. For $c\ge2$ the respective numbers are $p^{r-c}$ and $p^{r-c+1}$. At $c=1$ the second number is $(p+1)p^{r-1}$; at zero every line contributes $1-p^{-1}$. This also proves the preceding self-duality assertion at every depth with the two endpoint corrections included. For the actual function $J$, the traces of $\widehat J$ over both $E[p]$ and $\{O\}$ vanish: orthogonality gives $\sum_{E[p]}\widehat J=p^{2-r}\sum_{E[p^{r-1}]}J$, and the old distribution and original central zero annihilate the latter sum.

The matrix (2) therefore achieves a quadratic global height budget in an integral parameter lattice, with an explicitly computed bounded defect. The local quadratic Euler-class test also has the exact second realization (7) in the same additive Fourier theory. A nonzero residue in (7) for infinitely many inert primes would suffice for the original finiteness problem. The bounded defects (5) and the nonzero leading term (4) do not determine that residue.