# The absolute 219-by-3 comparison and the finite-field resultant for the eight original coefficients

Use the primitive covector $\Lambda$ of the [38-state 219 Hamilton certificate](R108-supplement-the-explicit-original-219-hamilton-vector.md) and the complete $H_Q$ of R18, including both equal lifts of its four-term ternary period. In [the signed correlation](R134-the-original-219-by-3-table-as-a-signed-jacobi-correlation.md) its Gaussian-rational scalar is
$$
                                  A=-1.                                       \tag{1}
$$
It follows in particular that the original first moment equals
$$
 \sum_x j_Q(x)H_Q(x)=-\frac{\epsilon_3-\bar\pi^{-1}}{2e s_Q}
                \sum_{a\in\mathbf F_Q^\times}j_Q(a)P_{219}^{\rm op}(aS_{219})
$$
with the marked primitive normalization of R134. This identity and the following finite-field formula apply for all sufficiently large good $Q=\pi\bar\pi=1\bmod8$.

Keep the opposite prime used in [the 137 trace calculation](R133-a-finite-field-resultant-and-the-absolute-original-hamilton-normalization.md), $i_Q=i\bmod\bar\pi$, $\delta=3-8i$, $\epsilon_3=(Q/3),\ e=(Q/73)$, $s_Q=a_Q(\Pi)/(\bar\pi+e\pi)$. The original $\Pi=\operatorname{AI}(\rho\tau_3\eta^c)$ has $\eta$ ramified on the $i=27\bmod73$ diagonal. Consequently, for the primary $\bar\pi=x+iy$ reducing to zero at $i_Q$, $s_Q=\epsilon_3 (x-27y\mid73)$. This uses the conjugate old character in the specified outgoing form. Let $m=Q-1,\ n=m/4,\ P=P_{219}$, and $P_3=U^3t,\ t(0)=1,\ t^2=1-\wp^{-2}$, from the [degree-three reference](R134-supplement-the-degree-three-reference-and-the-complete-old-factors.md). Define in $\mathbf F_Q[C]/(C^n-1)$
$$
 T_Q(C)=2e s_Q \sum_{j=1}^{n-1} P^{(m-4j)}(0) P_3^{(4j)}(0)
                          (\bar\delta_X^4)^j C^{-j}.                         \tag{2}
$$
Then $H_Q(u)\bmod\bar\pi=T_Q(u^4)$ for every $u\in\mathbf F_Q^\times/\mu_4$.

Choose once a finite Gaussian alphabet $\mathscr D$ containing the sum of eight allowed signed entries of the actual original vector. For instance, each untwisted compact value is one half of the difference of two signed values of the 38-state covector. Each primitive entry thus has real part of absolute value at most 3 and imaginary part of absolute value at most 2, and is a Gaussian integer by the original signed orbit certificate. The rectangle $|\Re g|\le24,|\Im g|\le16$ suffices. For large $Q$ the alphabet embeds into $\mathbf F_Q$ at the named Gaussian prime. Put $G_g=\operatorname{monic\,gcd}(C^n-1,T_Q(C)-g)$. For either $L=\Re$ or $L=\Im$, the true R107 angular product in its canonical fourth-power embedding is
$$
              {\cal B}_{L}(Q)^4=\prod_{g\in\mathscr D}
                       \big((-1)^{\deg G_g}G_g(0)\big)^{L(g)}.               \tag{3}
$$
Indeed $C^n-1$ is separable and its roots run over the image of all original angular labels under $u\mapsto u^4$. The signed constant term is exactly the product of the roots belonging to that fibre.

## Divided trace

The opposite generators satisfy $S_3=[73]S_{219}$ by the original ratio of doubled degrees $876/12$. At angular label $u$ the second argument in R134 is $[b]T$ with $T=aS_{219}$ and $b=\bar\delta_X i_Q/u\bmod Q$; use any integral lift. R133's local calculation applies to the integral germ $P(L(z))P_3(bL(z))$ on the connected $\bar\pi$-kernel. The R134 factorization $P_3=U([1+i]\,\cdot)U$ and its fixed arithmetic rigidification at zero give the smooth arithmetic value on every point in this calculation. In the tame-linearized parameter there $L(z)=z+O(z^Q)$, and $z_\star^{Q-1}/\bar\pi\equiv-1$ for any nonzero formal point. Averaging over its $Q-1$ Teichmüller multiples and using the zero constant term gives exactly
$$
  \bar\pi^{-1}\sum_TP^{\rm op}(T)P_3^{\rm op}([b]T)
      \equiv[z^{Q-1}]P(z)P_3(bz)\pmod{\bar\pi}.                            \tag{4}
$$
Here formal compositions are evaluated before reducing; the last coefficient is in the original additive flat variable. The equality is for an element of the unramified ground field after the tame averaging. The two endpoint coefficients vanish modulo $Q$: $P(0)=0$, and the same divided trace with $b=0$ is zero by the exact zero-mass identity for $P$. All positive degrees are multiples of four and $k!(Q-1-k)!\equiv-1\bmod Q$ there. Thus R134, (4) and (1) yield (2), with the sign from Wilson included.

## An absolute Gaussian integer and its bound

The argument only needs two first-layer values equal to $4$ up to sign. Use the primes $881,929$ below. They and every entry of the finite verification are individually good for the trace and depth-one comparison: each is prime to $2\cdot3\cdot73\cdot23040$, exceeds $876$, and has the two nonvanishing leading coefficients $P^{(4)}(0)=-23040,\ P_3(0)=1$ modulo $Q$. The fixed global vector comparison on the derived group is already established before this step. Its application at these individual places uses the bounded ordinary theta, split norm identity, original arithmetic rotation and the cofinal-to-first descendant argument. The required deep old modulus is supported at $2,3,73$, and all Gaussian generators used here are invertible there. No exceptional study prime from a Selmer or residual theorem enters (4).

At any odd finite place away from the chosen $Q$, every nonzero $Q$-division point has nonzero reduction of $Q$-power order on the good doubled curve. R133's divisor calculation gives $U_{\rm ar}$ a unit value and $X=\wp^{-2}$ an integral value there. The fixed integral polynomials give $P=U^{219}tA_{219}(X)$; $t^2=1-X$ implies integrality of $t$ there, also at the second unit multiple in the trace. The corresponding statement for $P_3$ follows from $P_3=U^3t$. At the dyadic place with $v(2)=1$, R133 gives $v(U_{\rm ar})=-1/2,\ v(X)=0$ on every such nonzero point. Thus $v(t)\ge0$ also there, and the product of the two actual values has valuation at least $-111$. The zero-point summand vanishes. At each of the two primes the independent table below has a coefficient $H_Q=\pm4$. Solve R134's (1) for $A$ using this coefficient and choose the other auxiliary if its residue characteristic is the valuation under consideration. This proves $2^{112}A\in\mathbf Z[i]$.

In the complex Gaussian metric $\|U\|_\infty\le1$ by R133. Hence $\|P_3\|_\infty\le1$ by its twofold product, and $\|P\|_\infty\le\sqrt{288}$, since $-P(z)^2=J_{219}(z,z)$ is the complete R43 sum of exactly 288 nonzero terms of absolute metric norm at most one. Norms respect the Hermitian changes of degree in this identity. R87 equates these norms with the ordinary complex absolute values at the actual opposite division points. At $Q=881$, using the $880$ nonzero terms and $|H_Q|=4$, R134 therefore gives
$$
            |A|\le440\sqrt{288/881}<256,\qquad
            N\big(2^{112}(A+1)\big)<2^{242}.                                \tag{5}
$$

## Finite verification

The [companion certificate](../scripts/r135-absolute-219-calibration.mjs) invokes the existing complete 38-state Hamilton certificate including its ternary-neighbor calculation. For each indicated $Q$ the least positive square root $i_Q$ and least positive primitive generator $g$ agree with that certificate. At every angle $u=g^k$ the script verifies the actual equality in $\mathbf F_Q$
$$
 H_Q(g^k)+2e s_Q[z^{Q-1}]P(z)P_3\big(\bar\delta_X i_Q g^{-k}z\big)=0.       \tag{6}
$$
It also verifies that for each $Q$ some coefficient of $H_Q$ is $4$ or $-4$. For the independent analytic side the original complete $A_{219}$ table, $R=1/\wp,\ R''=2-6R^2,\ (U'/U)'=R,\ X=R^2,\ t^2=1-X$ give all coefficients through $Q-1$. The recurrence checks all field denominators; the factor $i_Q^4=1$ drops out after the signed argument is taken to the fourth power. The 25 tested prime ideals have norms
$$
 881,929,937,953,977,1009,1033,1049,1097,1129,1153,1193,1201,
 1217,1249,1289,1297,1321,1361,1409,1433,1481,1489,1553,1601 .
$$

Here are explicit nonzero original coefficients, one at every prime. The residue embedding is the least positive square root of $-1$; $g$ is the least primitive generator and the actual angle is $g^k$.

| $Q$ | $i_Q$ | $g$ | $k$ | $H_Q(g^k)$ |
|---|---|---|---|---|
| 881 | 387 | 3 | 13 | -4 |
| 929 | 324 | 3 | 2 | -4 |
| 937 | 196 | 5 | 0 | 4 |
| 953 | 442 | 3 | 8 | -4 |
| 977 | 252 | 3 | 4 | 4 |
| 1009 | 469 | 11 | 0 | 4 |
| 1033 | 355 | 5 | 18 | -4 |
| 1049 | 426 | 3 | 6 | 4 |
| 1097 | 341 | 3 | 4 | -4 |
| 1129 | 168 | 11 | 0 | -4 |
| 1153 | 140 | 5 | 0 | 4 |
| 1193 | 186 | 3 | 4 | 4 |
| 1201 | 49 | 11 | 16 | 4 |
| 1217 | 78 | 3 | 0 | -4 |
| 1249 | 585 | 7 | 2 | 4 |
| 1289 | 479 | 6 | 1 | 4 |
| 1297 | 36 | 10 | 1 | -4 |
| 1321 | 257 | 13 | 4 | 4 |
| 1361 | 614 | 3 | 2 | -4 |
| 1409 | 452 | 3 | 6 | -4 |
| 1433 | 542 | 3 | 11 | 4 |
| 1481 | 465 | 3 | 0 | 4 |
| 1489 | 225 | 14 | 1 | 4 |
| 1553 | 339 | 3 | 2 | 4 |
| 1601 | 40 | 3 | 13 | -4 |

All 7554 original coefficients were checked. In particular the relevant $\pm4$ entries at $881,929$ occur respectively at exponent $13,2$ and are both $-4$. Formula (4) and R134 identify $A\equiv-1$ at every one of these prime ideals. Their distinct norms have product
$$
 80793339907305497699212480328655534831765053389382995079018405914282983806153
 >2^{255}.
$$
If $2^{112}(A+1)\ne0$, its norm is divisible by this product, contradicting (5). This proves (1). The resultant in (3) computes the original auxiliary angular order; its growth on the auxiliary progression required to produce unbounded study primes is still open.

## Sources and independent evaluation

The fixed polynomial is [R43's complete source](R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md); the smooth-value norm and intersection formula are [R85](R85-the-original-signed-fourier-cells-as-a-bounded-height-opposite-division-tower.md). The root independently executed the full 25-prime, 7554-entry comparison against the originally published 38-state certificate. The global reviewer additionally generated the unary coefficients from $s''=-2s^3$, $s'(0)=1$, and $P_3(z)=U((1+i)z)U(z)$, and compared all entries. These finite computations certify the common constant because of the explicit prior bound (5). They do not establish nonvanishing at infinitely many study primes.
