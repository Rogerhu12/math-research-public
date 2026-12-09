# R1561 — The analytic tail and integral frame of the original Euler kernels

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-full-second-disk-tail-and-the-surviving-first-pole-smith-factors-of-the-native-kernels.md)。以下保留全部证明正文。

# A larger analytic disk after removing the whole first pole circle, and the surviving Smith factors of the native kernels

Keep the fixed complete six-term algebraic function \(f_2\), \(v=-4t^3/27\), \(W=(1-v)^{-1}\), and the periods
\[
 A={}_2F_1(1/12,7/12;2/3;v),\qquad
 B={}_2F_1(5/12,11/12;4/3;v).
\]
Write \(C=W/(AB)\), \(\theta=v\,d/dv\), and
\[
 T_+=(3\theta+5)^{-1}(f_2WA/B^2),\quad
 T_-=(3\theta+7)^{-1}(f_2W/A),\quad P_\pm=CT_\pm .
\]
These are the original first Euler kernels of [the two fixed ladders](../notes/2026-12-09-the-two-fixed-euler-ladders-their-ordinary-parent-trace-and-nonzero-block-hankel-minors-of-linear-size.md). Use \(P_+\) at an inert prime and \(P_-\) at a split prime of \(\mathbf Q(\sqrt{-3})\). These two fixed functions remain distinguished; the theorem does not combine their good local properties into a single function.

Omit the fixed exceptional primes of the old algebraic function and normalizations, and take \(p>17\). Set
\[
 h=(p+1)/3,\quad \delta=1\quad\hbox{in the inert case},\qquad
 h=(p-1)/3,\quad \delta=0\quad\hbox{in the split case};
 \qquad M=ph.
\]
Let \(S_p\in\mathbf Q_p(v)\) be the sum of the actual principal parts at all first-circle poles of the native \(P\), as in [the full first-pole trace lattice](../notes/2026-12-09-two-explicit-gauss-determinants-and-the-complete-first-pole-lattices-and-residue-digits-of-the-original-euler-kernels.md). Thus it includes precisely the \(h\) zeros of \(A\) in the inert case, or of \(B\) in the split case. Put \(H_p=P-S_p=\sum_j b_{p,j}v^j\). This subtraction uses the complete residues, not their constant reductions.

## Statement of the analytic bound

The series \(H_p\) is analytic on the closed disk of radius
\[
                         r=p^{-4/M},
\]
and its Gauss norm satisfies
\[
             \|H_p\|_r\le p^{\,\delta-4(p-2)/M}.
 \tag{1}
\]
In particular, for every \(j\ge0\),
\[
             v_p(b_{p,j})\ge-\delta+\frac{4(p-2-j)}{M}.
 \tag{2}
\]
The coefficients of \(H_p\) are in \(\mathbf Q_p\); their integral valuations allow rounding the right hand side upwards. In the split case (2), for example, makes every coefficient through index \(p-3\) divisible by \(p\). In the inert case those coefficients are at least integral. The two conclusions include the full analytic remainder of the original kernels.

We use the period estimates proved by threshold counting in [the first Newton calculation](../notes/2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md). At inert \(p\), the first \(A\) edge has length \(h\) and loss one, the first \(B\) edge has length \(M\) and loss one, and on \(v_p(v)=1/M\) the unique dominant \(A\) term is \(A_hv^h\). At split \(p\), all coefficients of \(A\) are integral, while the first \(B\) edge has length \(h\) and loss one; another negative parameter level cannot occur before index \((p^2-1)/3\). The algebraic \(f_2\) and \(W\) are integral power series at all primes now considered.

## Full bounds for the two Euler numerators

First suppose \(p\) is inert and write \(R=f_2WA/B^2\). The Newton bounds give
\[
 v_p(A_i)+i/M\ge-1+1/p,\qquad v_p(B_i)+i/M\ge0.
\]
Formal coefficient recursion therefore gives the latter bound also for \(B^{-1}\) and \(B^{-2}\). This assertion does not invert \(B\) as an analytic function on its zero circle: it bounds the coefficients of its Taylor inverse. Multiplying the series gives, for every \(i\),
\[
                       v_p(R_i)\ge-1+1/p-i/M.                 \tag{3}
\]
For \(i<M\) there is the stronger bound \(v_p(R_i)\ge-1\): \(B\) and its inverse are integral to this order and \(A\) has at most its first negative parameter level. For \(i<h\), \(R_i\) is integral.

The original rank-two mass identity makes the Euler division at \(n=h-2\) integral. It is the only index below \(h\) at which \(p\mid3i+5\). After \(h\), the next such index is \(i=4h-3\), where \(3i+5=4p\). No \(p^2\) divides \(3i+5\) before \(M\): the first possible positive multiple in the right residue class is \(2p^2\). It follows that, for \(i<M\), the largest possible \(r\)-weighted coefficient of \(T_+\) is bounded by
\[
                    p^{\,2-4(4h-3)/M}
                      =p^{\,2-16/p+12/M}.                    \tag{4}
\]
Indeed coefficients below \(h\) are integral; the ones not using the new Euler resonance cost at most \(p r^h\), which is bounded by (4) for \(p>17\).

For completeness all later coefficients are smaller. Put \(b=v_p(3i+5)\) and take \(i\ge M\). By (3) their norm is at most
\[
                    p^{\,1-1/p+b-3i/M}.
\]
If \(b\le2\) this is at most one. If \(b\ge3\), then \(3i\ge p^b-5\), and
\[
              3i/M\ge (p^b-5)/M\ge b+1\quad(p>17).
\]
The last inequality follows first for \(b=3\) and then by multiplication by \(p\); its left side grows faster than the right side. Hence these coefficients also have norm at most one. This proves the full bound (4), not just its initial window.

Now suppose \(p\) is split. Here \(R=f_2W/A\) is integral at every index. Again the original mass identity cancels the sole first Euler division at \(n=h-2\). The next index with \(p\mid3i+7\) is \(4h-1\), and the first possible \(p^2\) division is \((p^2-7)/3>M\). For \(i<M\) this proves
\[
                          \|T_-\|_r\le
                          p^{\,1-4(4h-1)/M}
                           =p^{\,1-16/p+4/M}.                \tag{5}
\]
The exponent is positive for \(p>17\), so it also bounds all integral terms. For \(i\ge M\), set \(b=v_p(3i+7)\). Then \(b-4i/M\le0\): it is immediate for \(b\le2\), and for \(b\ge3\) use \(3i\ge p^b-7\). Thus (5) includes the entire series.

## Weierstrass division and the actual principal parts

Let \(F=A\) in the inert case and \(F=B\) in the split case, and write \(F^\circ\) for the other period. On the disk of radius \(r\), the unique dominant term of \(F\) is \(F_hv^h\), with \(v_p(F_h)=-1\). At inert \(p\) this follows from the unique dominance on the larger circle of radius \(p^{-1/M}\): higher indices only lose relative size on moving inward, and lower indices are integral. At split \(p\), indices before the second negative parameter level have loss at most one, and hence cannot tie the \(h\)-th term. For an index whose coefficient can have \(b\ge2\) negative levels, the bound \(i\ge(p^b-1)/3\) gives \(4i/M-b>0\); this also excludes a tie. The coefficient bound on the number of negative levels is precisely the threshold bound in the cited Newton proof.

Consequently the factorization on this disk can be written
\[
                     F=F_h Q_p V_p,
\]
where \(Q_p\in\mathbf Q_p[v]\) is the monic polynomial of the \(h\) first roots, and \(V_p,V_p^{-1}\) have Gauss norm one. The roots all have valuation \(1/h\); hence \(Q_p\) is Eisenstein and \(\|Q_p\|_r=r^h\). The factor \(F^\circ\) and its inverse have norm one on this disk. In the inert case this uses \(r<p^{-1/M}\); in the split case it follows from the integral constant-one period \(A\).

Write
\[
              P=\frac{E_p}{Q_p},\qquad
              E_p=\frac{WT_\pm}{F^\circ F_h V_p}.
\]
Weierstrass division on this closed disk gives \(E_p=Q_p H_p+R_p\), with \(\deg R_p<h\) and
\[
                      \|H_p\|_r\le r^{-h}\|E_p\|_r.
\]
The proper rational function \(R_p/Q_p\) has exactly the residues of \(P\) at the \(h\) simple roots and has no polynomial part. It is therefore the previously defined \(S_p\). Division and the factorization commute with the Galois action, so all displayed functions have coefficients in \(\mathbf Q_p\).

Combining (4) or (5) with \(|F_h^{-1}|_p=p^{-1}\) and \(r^{-h}=p^{4/p}\) gives respectively
\[
 \|H_p\|_r\le p^{1-12/p+12/M}
                 =p^{1-4(p-2)/M},\qquad
 \|H_p\|_r\le p^{-12/p+4/M}
                 =p^{-4(p-2)/M}.
\]
This proves (1) and (2).

## Exact large negative Smith factors of the full kernel

Let \(K_m=(P_{i+j})_{0\le i,j<m}\), with \(m\ge2h\). Define
\[
 d=2m-h-1=qh+b,\quad0\le b<h,\qquad
 \tau=\delta+\frac{4(2m-p)}M,\quad a=\lfloor\tau\rfloor .
\]
The whole tail matrix lies in \(p^{-a}M_m(\mathbf Z_p)\), by (2). The full first-pole trace calculation gives for its complementary polar matrix a zero block of size \(m-h\) and the \(h\) Smith valuations
\[
       -q-1\text{ with multiplicity }b,\qquad
       -q\text{ with multiplicity }h-b.                       \tag{6}
\]
These remain the \(h\) smallest Smith valuations of the **full** \(K_m\). All its other valuations are at least \(-a\), including infinite valuation for zero invariant factors.

Here is the necessary strict separation. Put \(x=m/h\ge2\). Since the relevant integers have denominator \(h\), \(q\ge2x-2\), while
\[
                     \tau<1+8x/p.
\]
For \(p>17\) and \(x\ge2\), \((2-8/p)x-3>0\); thus \(q>\tau\), and in particular \(q>a\). Put the polar matrix into Smith form using integral unimodular changes. They do not increase the norm of the tail matrix. The upper \(h\)-square block is \(D+B_{11}\), where \(D\) has (6), and \(D^{-1}B_{11}\) has entries divisible by \(p\). This block therefore has exactly the Smith factors of \(D\). Its inverse is in \(p^qM_h(\mathbf Z_p)\). Integral block elimination is valid because its products with the off-diagonal blocks are integral. The resulting complementary block is
\[
                 B_{22}-B_{21}(D+B_{11})^{-1}B_{12}
                     \in p^{-a}M_{m-h}(\mathbf Z_p),
\]
as \(2a-q<a\). This proves the assertion, including the effect of every off-diagonal term.

If \(D_p(K_m)\) denotes the sum of the negative Smith exponents, its complete bound in this range is
\[
       d\ \le D_p(K_m)\ \le d+(m-h)\max(0,a).                 \tag{7}
\]
The leading \(h\) factors (6) are unconditional; the bad-primary center condition does not remove them. The smaller block still contains further arithmetic information. This proof supplies its full analytic norm allowance but does not declare it to be a scalar multiple of the native endpoint.

The argument applies to the native sign at each prime and to the same fixed principal matrix of that sign. It gives no bound for the logarithmic first circle of the opposite sign, and (7) is not yet a completed global denominator estimate for a single fixed rational determinant over all primes.


## 补证：Positive-period differential identities for both original coefficient tests

完整补证原稿见 [来源笔记](../notes/2026-12-09-positive-period-differentials-for-both-original-coefficients-at-the-same-derivative-order.md)。以下保留全部证明正文。

# Positive period differentials for both original coefficients at the same derivative order

Let $v=-4t^3/27$, $W=(1-v)^{-1}$, and take $A,B$ with Gauss parameters $(1/12,7/12;2/3)$ and $(5/12,11/12;4/3)$, respectively. Set $K=tB$, $Z=K/A$, $Y(Z)=t^6f_2(v)A(v)$ and $y_i=[Z^i]Y$, with $y_i=0$ for $i<0$. Here $f_2$ is the complete oriented old function of the coefficient-225 curve. We retain its polynomial section, the full 648-element old marking and all six isogeny terms as normalized in [the two Euler ladders](../notes/2026-12-09-the-two-fixed-euler-ladders-their-ordinary-parent-trace-and-nonzero-block-hankel-minors-of-linear-size.md). The Wronskian in the $t$-coordinate gives $dZ/dt=W/A^2$. Fix a sufficiently large good prime. Put $\epsilon=1$ at inert primes and $\epsilon=-1$ at split primes, and set $r=p+\epsilon$, $h=r/3$, $n=h-2$.

Both marked coefficients can be recovered to any fixed precision from the same derivative order $p$ on a finite family of algebraic vector fields. The input coordinates and one-forms use nonnegative powers of the periods. The same formula applies simultaneously to polynomial tests of any prescribed degree.

## The coordinate changes and their exact coefficients

Fix integers $k,L\ge1$. For $j=2,\ldots,k+1$ put
$$
 \begin{split}
 c_j&=(-1)^{j-2}(j-1)\binom{k+1}{j},\\
 z_j&=tA^{Lj-1}B^{j+1},\\
 \omega_{j,\epsilon}&=t^{6-\epsilon} f_2 W A^{Lj-1+\epsilon}B^{j-\epsilon}\,dt .
 \end{split}                                                       \tag{1}
$$
We have $z_j=t+O(t^2)$. For a polynomial $P$ with integral coefficients let
$$
 g_{j,\epsilon,P}=\frac{P(Z)\omega_{j,\epsilon}}{dz_j},
 \qquad \mathcal D_j=(D_tz_j)^{-1}D_t,\qquad D_t=d/dt .
$$
If $\deg P\le2L-2$, all powers of $A$ and $B$ in $P(Z)\omega_{j,\epsilon}$ are nonnegative, for both signs. Each numerator belongs to a fixed finite-dimensional differential module over the algebraic base. Indeed $A$ and $K$ are the elliptic period solutions, $B=K/t$, and products belong to tensor powers over the finite algebraic field of the old marking. Integrating such a differential adjoins one primitive. The reparametrized derivative acts as a rational vector field on the period frame; this operation is distinct from differentiation in the linear module over the original base.

In these notations
$$
 [Z^r]\,P(Z)Y(Z)\ \equiv\
 \frac1{p!}\sum_{j=2}^{k+1}c_j\,(\mathcal D_j^p g_{j,\epsilon,P})(0)
 \pmod {p^k}.                                                       \tag{2}
$$
Every term divided by $p!$ on the right is separately integral. The operators and weights are common to all the stated tests. In particular $L=1$ reads the original coefficient. With $L=m$ and $P=Z^{a+b}$ the same formula holds for every entry of $(y_{r-a-b})_{0\le a,b<m}$.

To check all factors, $(\mathcal D_j^p g)(0)/p!$ is the $z_j^p dz_j$ coefficient of $g\,dz_j$, or equivalently the residue of $g\,dz_j/z_j^{p+1}$. The physical left side is the residue of $P(Z)Y(Z)dZ/Z^{r+1}$. In the $t$ chart the latter is
$$
 [t^{r-6}]\ P(Z) f_2W A^r B^{-r-1}.                               \tag{3}
$$
Substitution of (1) in the former residue gives exactly (3) with the additional factor
$$
                             (A^L B)^{-jp}.                          \tag{4}
$$
In particular the exponent of $A$ in (3) is $r$: $Y$ contributes a factor $A$ and the Wronskian contributes $A^{-2}$.

All the coefficients of the periods, their unit inverses and the old marking needed through $t^{r-6}$ are integral. For the periods this only uses the range through $v^n$, strictly before the first possible denominator at $h$. The algebraic old series is integral outside a fixed finite set. In this truncated ring $(A^L B)^{-p}=1+e$, $e\in pR$: all nonconstant powers after reduction and Frobenius have $t$-degree at least $3p$. The $c_j$ are the Lagrange interpolation weights at zero for the nodes $2,\ldots,k+1$. Hence $\sum c_j=1$ and $\sum c_j\binom jd=0$ for $1\le d<k$. Expansion of (4) as $(1+e)^j$ proves (2).

A second positive differential uses the shorter index $p-2$. For the constant test define
$$
 \widetilde z_j=t/(AB^{j-1}),\qquad
 dH_j=t^{3-\epsilon} f_2W A^{2+\epsilon}B^{2j-3-\epsilon}\,dt,
 \qquad H_j(0)=0 .
$$
Taking the residue of $dH_j/\widetilde z_j^{\,p-2}$ gives
$$
 (p-2)[\widetilde z_j^{\,p-2}]H_j
 =[t^{r-6}] f_2W A^r B^{(j-1)p-\epsilon-1}.
$$
The additional factor relative to (3) is $B^{jp}$. The same interpolation weights again give $y_r$ modulo $p^k$.

## The derivation on the algebraic frame

One can form $D_t$ in the differential field of $A,K$, their first derivatives and the algebraic old function. The elliptic Picard–Fuchs system determines its action over the algebraic base. The rational expressions involving $K/t$ are evaluated along the original marked arc with $K/t=1$ at the origin. Formula (3) justifies the required evaluation of its integral jets.

In the rational function field of the good frame in characteristic $p$ one has
$$
 \mathcal D_j^p H=(D_t z_j)^{-p}
       \left(D_t^p H-\frac{D_t^p z_j}{D_t z_j}D_t H\right).         \tag{5}
$$
Indeed the $p$th power of a derivation is a derivation. Expanding $(fD_t)^p$ by the product rule shows that $(fD_t)^p-f^pD_t^p$ has order at most $p-1$. Since this difference is a derivation, all terms of orders $2,\ldots,p-1$ vanish: if the highest such order is $a$, the $a$-fold commutator with multiplication by $t$ reads $a!$ times its leading coefficient. There is no order-zero term. Evaluating the remaining multiple of $D_t$ on $z_j$, with $\mathcal D_j z_j=1$, proves (5). The derivation $D_t^p$ kills $t$ and the finite separable algebraic base over the residual rational function field, so it is vertical for the period connection. Equation (5) concerns the characteristic-$p$ operator. Equation (2) divides an actual characteristic-zero evaluation by $p!$ of valuation one and retains its higher integral digits.

For $k=4$ the resulting sum reads both original coefficients to their first distinguishing precisions. On the inert side $v_p(y_{p+1})=1+2v_p(N_p(1))$ in the physical normalization; on the split side $v_p(y_{p-1})=2v_p(u_{p-1})$ with the spherical derivative $u_{p-1}$. The Euler-ladder comparison gives two extra powers in each lower bound under the corresponding infinite-usual-primary hypothesis. The constant test inherits these bounds. The polynomial-test identity identifies the other entries without claiming those extra powers for them.

## Removal of the first inert period from the transverse input

Write $G=f_2 W/B$, $U=A/B$, $H_+=W/B^2$, $C=W/(AB)$, and $\theta=v\,d/dv$. Define $T_+=(3\theta+5)^{-1}(GU)$ and $S_0=(3\theta+6)^{-1}G$ with their Taylor constants specified by these equations. The Wronskian says $U-3\theta U=H_+$. Consequently
$$
 D_+=T_+-US_0=(3\theta+5)^{-1}(H_+S_0),\qquad
 P_{1,+}=CT_+=CD_++(3\theta+5)D_+ .                               \tag{6}
$$
The right-hand definition of $D_+$ uses no $A$. At $3n+5=p$, Euler integration by parts gives the exact marked coefficient relation
$$
       [v^n]P_{1,+}U^p=(p+1)[v^n]C D_+ U^p .                       \tag{7}
$$
Indeed $3\theta U^p=p(1-C)U^p$. Moving $3\theta$ from $D_+$ to $U^p$ in the coefficient in (6) gives $[v^n](3\theta+5)D_+\,U^p=p[v^n]CD_+U^p$.

## The small integral block of the Gauss comparison

For the comparison $M_F$ of [the first-pole calculation](../notes/2026-12-09-two-explicit-gauss-determinants-and-the-complete-first-pole-lattices-and-residue-digits-of-the-original-euler-kernels.md), take $F=A$ at inert primes and $F=B$ at split primes. Since $a+b=c$ the exact Gauss coefficients simplify to
$$
 \lambda_i=\frac{(a+i-1)^2(b+i)^2}
 {(c+2i-2)(c+2i-1)^2(c+2i)}.
$$
The first nonnegative $j$ with $c+j=0\bmod p$ is $h-1$: $c+h-1=p/3$ in both cases. Neither numerator vanishes for $1\le i\le h$ for all sufficiently large $p$. Indeed for the $A$ parameters and $p=5,11\bmod12$ the first numerator congruences, after clearing $12$, correspond to the positive multipliers $5,11$ of $p$ in one order or the other. For the $B$ parameters and $p=1,7\bmod12$ the same two multipliers occur. Thus the first index is at least $(5p-11)/12>h$ for large $p$. Since $h$ is even and $2h<p$, the sole negative valuation through $i=h-1$ occurs at $i=h/2$ and is $-2$. The exact product formula gives
$$
 v_p\det H_m(M_F)=
 \begin{cases}0&m\le h/2,\\ h-2m &h/2<m\le h.\end{cases}
$$
In the first range the entire matrix is integral and invertible. In the second it has exactly $2m-h$ elementary divisors of valuation $-1$ and $h-m$ of valuation zero. In fact the first pole coefficient of $M_F$ occurs at $h-1$, with valuation $-1$ by the logarithmic-derivative formula and $pF_h$ a unit. Through $2h-2$ all its coefficients have valuation at least $-1$: $F,F^{-1}$ are integral below $h$ and have at most one denominator up to $2h-1$, and the first denominator from $F'$ occurs at $h-1$. The bottom right block of size $2m-h$ is $p^{-1}$ times an integral invertible matrix by its first anti-diagonal. The cross blocks are integral. Its Schur complement is integral, and the displayed determinant valuation makes that complement a unit. This determines the comparison throughout the first band. The corresponding small Schur block for the actual $P_1$ still depends on the earlier genuine marked Hankel moments. Arithmetic nonvanishing of the marked coefficient for infinitely many study primes remains open.


## 补证：Both divided p-th derivatives at a genuine regular algebraic frame point

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-regular-algebraic-frame-for-both-original-divided-p-th-derivatives.md)。以下保留全部证明正文。

# Both original coefficients as a p-th derivative at a regular algebraic frame point

Use the original \(f_2\), \(x_0=-4/27\), \(v=x_0t^3\), \(W=(1-v)^{-1}\), and period solutions \(A\), \(K=tB\) of [the positive-period coefficient identities](../notes/2026-12-09-positive-period-differentials-for-both-original-coefficients-at-the-same-derivative-order.md). Thus \(Z=K/A\), \(Y=t^6 f_2A\), \(y_i=[Z^i]Y\), and
\[
                         dZ=W A^{-2}\,dt .
\]
At a sufficiently large good prime put \(\epsilon=1\) in the inert case and \(\epsilon=-1\) in the split case, and \(r=p+\epsilon\). The original \(y_r\) includes the full marked theta section and both Hermite factors. We give a refinement in which all coordinates, forms, and reparametrized vector fields are regular at the actual algebraic frame point. In particular no specialization of \(K/t\) on a punctured ambient frame is needed.

## The regular Picard–Fuchs frame

The two periods satisfy the ordinary equation
\[
         D_t^2 F=3x_0t^2W D_tF+\frac{7x_0}{16}tWF,\qquad F=A,K .
 \tag{1}
\]
Indeed substitute \(v=x_0t^3\) in the Gauss equation with \(a=1/12\), \(b=7/12\), \(c=2/3\). The apparent coefficient \((2-3c)/t\) cancels, and \(9ab=7/16\). The second solution of that Gauss equation is a constant multiple of \(tB\), so it obeys the same equation.

Take independent frame coordinates \((a,b,a_1,b_1)\), standing for \((A,K,D_tA,D_tK)\), and the equation
\[
                       ab_1-ba_1=W .
\]
Over the algebraic base of the complete old marking define
\[
 D_t t=1,\quad D_ta=a_1,\quad D_tb=b_1,\quad
 D_ta_1=3x_0t^2W a_1+(7x_0/16)tWa,\quad
 D_tb_1=3x_0t^2W b_1+(7x_0/16)tWb .
\]
This preserves the determinant equation since \(D_tW=3x_0t^2W^2\). The distinguished point is
\[
                         x=(t,a,b,a_1,b_1)=(0,1,0,0,1).
\]
It is a smooth point of the frame and the vector field is regular there. One may take a fixed finite étale level cover near the smooth elliptic fiber at \(t=0\) to realize the old marking and \(f_2\). It remains étale and \(f_2\) remains regular after inverting a fixed integer. The formal horizontal leaf at \(x\) gives precisely the normalized \(A,K\). All constructions below are on an open neighborhood of this fixed point, after discarding only finitely many primes.

## A finite collection of regular coordinates

Fix \(k,L\ge1\). For \(j=2,\ldots,k+1\) set
\[
 c_j=(-1)^{j-2}(j-1)\binom{k+1}{j},\qquad
 z_j=K A^{Lj-1},
\]
and let \(P\) be a polynomial with integral coefficients of degree at most \(2L-2\). Define
\[
 \omega_{j,\epsilon,P}
    =t^6 f_2W\,P(K/A)\,A^{2Lj-2+\epsilon}K^{1-\epsilon}\,dt,
 \qquad
 g_{j,\epsilon,P}=\omega_{j,\epsilon,P}/dz_j,\qquad
 \mathcal D_j=(D_tz_j)^{-1}D_t .
 \tag{2}
\]
In these formulas \(A,K\) denote the frame coordinates when appropriate. Every monomial in the numerator of (2) has nonnegative \(A\) and \(K\) exponents. For \(P=Z^d\) these exponents are \(2Lj-2+\epsilon-d\) and \(1-\epsilon+d\). The first is at least \(2L-1\), using \(j\ge2\), \(\epsilon\ge-1\), and \(d\le2L-2\). The second is nonnegative.

Moreover \(z_j(x)=0\) and \((D_tz_j)(x)=1\). Thus both \(g_{j,\epsilon,P}\) and \(\mathcal D_j\), as well as \(\mathcal D_jg_{j,\epsilon,P}\), are regular at \(x\) over the same fixed localization of the integers. Their definition on this frame uses no \(K^{-1}\), \(t^{-1}\), or inverse formal-coordinate series. The inverse of \(D_tz_j\) is an ordinary regular function on the open set where it is nonzero.

The precise coefficient identity is
\[
 [Z^{p+\epsilon}]P(Z)Y(Z)\equiv
 \frac1{(p+1)!}
 \sum_{j=2}^{k+1}c_j\,
     \bigl(\mathcal D_j^p(\mathcal D_j g_{j,\epsilon,P})\bigr)(x)
                              \pmod {p^k}.
 \tag{3}
\]
Every term divided by \((p+1)!\) is separately integral. The operators and \(c_j\) are the same for all the prescribed polynomial tests and both signs; the two numerators retain their specified exponents. For fixed \(k,L\) this is a fixed finite collection of regular algebraic data. Taking \(L=m\) reads all the entries \(y_{r-a-b}\) with \(0\le a,b<m\). This last statement does not assert that the algebraic degrees stay fixed as \(m\) increases.

## Exact residues and the interpolation

Along the distinguished leaf \(z_j=t+O(t^2)\). Consequently the summand in (3), including its factorial, is
\[
  [z_j^{p+1}]g_{j,\epsilon,P}
        =\operatorname{Res}_{t=0}
                 \frac{\omega_{j,\epsilon,P}}{z_j^{p+2}} .
\]
Substitute \(K=tB\) only for this coefficient calculation. The expression becomes exactly
\[
 [t^{r-6}]P(Z)f_2W A^r B^{-r-1}\,A^{-Ljp}.                    \tag{4}
\]
Indeed the exponent of \(K\) in the quotient is \(-p-\epsilon-1\), while that of \(A\) is
\[
 (2Lj-2+\epsilon)-(Lj-1)(p+2)=p+\epsilon-Ljp .
\]
The original coefficient is the same residue without \(A^{-Ljp}\), since
\[
 P(Z)Y(Z)\frac{dZ}{Z^{r+1}}
       =t^{5-r}P(Z)f_2W A^rB^{-r-1}\,dt .
\]
This proves every factor in (4), including the factorial and the shift from derivative order \(p+1\) to \(p\) applied to \(\mathcal D_jg\).

Only period coefficients through \(v^{(p+\epsilon)/3-2}\) occur. They, their constant-one inverses, the required \(Z\)-jets, and the old marking are integral there. In this truncated ring
\[
                              A^{-Lp}=1+e,\qquad e\in pR,
\]
because \(A\) has constant one, its nonconstant \(t\)-degrees are multiples of three, and Frobenius places them in degree at least \(3p\). The \(c_j\) are the interpolation weights at zero for the nodes \(2,\ldots,k+1\). Hence
\[
 \sum_jc_j=1,\qquad
 \sum_j c_j\binom jd=0\quad(1\le d<k),\qquad
                       \sum_jc_j(1+e)^j\equiv1\pmod {p^k}.
\]
Applying this to (4) proves (3) and the separate integrality assertion. The fixed old denominators and any denominators of a chosen rational polynomial test can be included in the finite exceptional set.

## The characteristic-p operator and the divided value

On this genuine regular neighborhood, for any regular function \(H\), the Jacobson identity takes the form
\[
 \mathcal D_j^pH=(D_tz_j)^{-p}
       \left(D_t^pH-\frac{D_t^pz_j}{D_tz_j}D_tH\right)
                                  \quad\hbox{in characteristic }p.
 \tag{5}
\]
The identity follows either by the product-rule argument in the cited positive-period proof or by noting that both sides are derivations, with leading coefficient \((D_tz_j)^{-p}\), and both kill \(z_j\). The difference of \((fD_t)^p\) and \(f^pD_t^p\) is a multiple of \(D_t\); the commutator argument uses \(D_tt=1\). All its terms now specialize at \(x\) without a punctured-coordinate qualification. The operator \(D_t^p\) is vertical over the separable algebraic base: it kills \(t\), and a derivation killing that rational-function base also kills its finite separable extensions.

Formula (3) is nevertheless a characteristic-zero divided evaluation. Its denominator has valuation one. With \(k=4\), it retains the complete original coefficient through both distinguishing precisions: the unconditional inert valuation is at least one and the infinite-usual-primary condition raises it to at least three; the corresponding ordinary valuations are at least two and at least four. These statements concern the interpolated constant test. Formula (3) identifies all other prescribed tests but does not give them the same extra divisibility.

Thus the two original arithmetic coefficients have been placed at the same regular frame point and the same \(p\)-th derivative order, with the full division by \(p\) retained. Additional work is required to compute that divided operator or to propagate its one marked value to enough independent entries. Neither the characteristic-\(p\) identity (5) nor the extra divisibility of the single constant test asserts vanishing of the whole \(p\)-curvature or algebraicity of the full horizontal leaf.


## 补证：Five fixed derivations for every first-circle multiple and the determinant-preserving shear

完整补证原稿见 [来源笔记](../notes/2026-12-09-five-regular-period-derivations-at-every-first-circle-multiple-and-the-full-translation-polynomial-of-the-marked-coefficient.md)。以下保留全部证明正文。

# Five regular period derivations at every first-circle multiple and the full translation polynomial of the marked coefficient

We use $v=x_0t^3$, $x_0=-4/27$, $W=(1-v)^{-1}$, the period solutions $A,K=tB$, and the original $Y=t^6f_2 A$ in the parameter $Z=K/A$. All periods have the normalization of [the positive-period calculation](../notes/2026-12-09-positive-period-differentials-for-both-original-coefficients-at-the-same-derivative-order.md); $f_2$ keeps the complete old marking of the coefficient-225 curve. Write $y_d=[Z^d]Y$, zero for $d<0$. These values vanish outside $6\mid d$, and $y_6$ is a fixed nonzero number. Throughout $p$ is sufficiently large and good, $\epsilon=1$ for inert $p$ and $-1$ for split $p$, $r=p+\epsilon$, $h=r/3$. The coefficients are in a fixed field unramified at the primes retained.

## A fixed family for all the first multiples

For $j=2,\ldots,6$ write
$$
 \begin{split}
 c_j&=(-1)^{j-2}(j-1)\binom6j,\quad z_j=KA^{j-1},
 \quad \mathcal D_j=(D_tz_j)^{-1}D_t,\\
 g_j&=t^6 f_2W A^{j-1}/(D_tz_j),\\
 L_{j,+}&=A^j,\qquad L_{j,-}=A^{j-2}K^2 .
 \end{split}
$$
These are regular at the actual ordinary point of the algebraic Picard–Fuchs frame, $(t,A,A',K,K')=(0,1,0,0,1)$, with $D_tz_j=1$. Here ordinary point refers to the differential equation at $t=0$ and includes the inert study primes. The two columns $(A,A')$ and $(K,K')$ satisfy the same second-order linear equation there. For any integral polynomial $R$ and all $1\le l<p$ one has the simultaneous congruences
$$
 \sum_{j=2}^6 c_j
 \big[(\mathcal D_j^{p+1})^l
       \{g_j L_{j,\epsilon}^{\,l}R(Z)\}\big]_{0}
 \equiv (l(p+1))!\,[Z^{lr}]\, R(Z)Y(Z)
 \pmod {p^5}.                                                      \tag{1}
$$
The five operators and their multipliers are independent of $p$ and $l$, except for the specified derivative order and the two displayed choices of $L$. The same objects work even when $l=p-1$.

To prove this, use the one-form $\eta_l=Z^{-\epsilon l-1}Y\,dZ$. Its initial expression can have a pole at zero. After multiplying by $z_j^{l+1}$ it is regular there and equals $g_j L_{j,\epsilon}^{\,l}dz_j$. This follows from $dZ=W\,dt/A^2$. The divided derivative before summing on the left of (1) is the residue of $R(Z)\eta_l/z_j^{lp}$. For the original coefficient use instead $R(Z)\eta_l/Z^{lp}$. Thus the transformed coefficient is obtained from
$$
 [t^{lr-6}]\,R(K/A) f_2W A^{lr}B^{-lr-1}                            \tag{2}
$$
by multiplying its integrand by $A^{-jlp}$. We estimate this interpolation over the entire range, where the individual terms of (2) need not be integral.

Take the Gauss valuation at $v_p(v)=(1+1/p)/h$, so that $v_p(t)=(1+1/p)/r\ge1/p$. Both $A,B$ and their inverses have Gauss valuation zero; $A-1$ has valuation at least $1/p$. In fact for either period $F$ its first $h-1$ coefficients are integral and $v_p(F_i)+i/h\ge0$ for all $i$, by [the first Newton edges](../notes/2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md). On the present disk the contribution from $1\le i<h$ thus has valuation at least $(1+1/p)/h$, and that from $i\ge h$ has valuation at least $i/(ph)\ge1/p$. The old function, $W$ and $R(K/A)$ are integral on this disk. By the binomial expansion, $A^{-lp}-1$ has Gauss valuation at least one. The weights $c_j$ extrapolate polynomials in $j$ of degree below five to $j=0$. The error in the integrand after interpolation therefore has valuation at least five. Its Taylor coefficient in (2) has valuation at least
$$
                         5-(l-2/h)(1+1/p).
$$
Since $l(p+1)<p^2$, the factorial in (1) contributes exactly $l$. The resulting valuation is strictly greater than four, and is integral in the original unramified coefficient field. This proves (1). At precision $p^k$ one can use the same construction with $2\le j\le k+1$ and extrapolation at zero through degree $k-1$.

For $R=1$ let $C_{l,\epsilon}$ denote the left side of (1). Without an assumption on the usual primary group,
$$
  C_{l,+}\in p^2\mathcal O,\qquad C_{l,-}\in p^3\mathcal O .
$$
If the corresponding usual primary group is infinite, then simultaneously for every $1\le l<p$,
$$
  C_{l,+}\in p^4\mathcal O,\qquad C_{l,-}\in p^5\mathcal O .         \tag{3}
$$
Indeed $y_i$ is a fixed unit times a fixed unit to the $i$th power times $u_i^2/i!$, with $u_i$ the actual spherical derivatives. The inert congruence (7) and the ordinary measure estimate of [the full curvature recurrences](../notes/2026-12-09-the-curvature-recurrences-of-the-original-unary-theta-section-and-all-multiples-of-its-supersingular-angle.md) give $u_{lr}\in p\mathcal O$, improved to $p^2\mathcal O$ in (3). At split primes $v_p((l(p-1))!)=l-1$, compared with $l$ for the factorial in (1). The inert congruence for $u_{lr}/p$ already relates all $l$ to $u_r/p$; (3) counts no independent conditions without an additional rank calculation.

## Coefficientwise translation and the same principal determinant

Let $\lambda$ be an indeterminate. On the line of initial frames
$$
           P_\lambda=(t,A,A',K,K')=(0,1,\lambda,0,1)
$$
the solutions are $A_\lambda=A+\lambda K$ and $K_\lambda=K$. Keep the algebraic old function fixed. Then the translated local kernel has
$$
 Z_\lambda=\frac{Z}{1+\lambda Z},\qquad
 Y_\lambda(Z_\lambda)=(1+\lambda Z)Y(Z).
$$
Solving for $Z$ in terms of $Z_\lambda$ gives the exact binomial transform
$$
                  y_i(\lambda)=\sum_{d=0}^i\binom id\lambda^{i-d}y_d.
                                                                        \tag{4}
$$
At every positive size $m$, the Hankel matrix with entries $y_{a+b}(\lambda)$ is $T_m(\lambda)H_m(y)T_m(\lambda)^{\rm t}$, where the unitriangular matrix has $(a,s)$ entry $\binom as\lambda^{a-s}$. This follows by multiplying the two binomial expansions and using Vandermonde. Thus its principal determinant is exactly the same rational determinant for all $\lambda$.

Formula (1) holds coefficientwise in $\mathcal O[\lambda]$ at $P_\lambda$, with $Y,Z$ on its right understood as $Y_\lambda,Z_\lambda$. Indeed the Gauss estimate used in (2) remains valid with $\lambda$ of norm one: $K=tB$ has valuation at least $1/p$, so $A+\lambda K-1$ still has valuation at least $1/p$. Its constant coefficient is one. All required truncated coefficients are polynomials in $\lambda$, and $D_tz_j=1$ at every $P_\lambda$. This establishes (1) on the very translation line that preserves the determinant (4). Only the original marked point $\lambda=0$ is assumed to satisfy the arithmetic hypothesis giving (3).

The characteristic-$p$ direction on this line can also be computed. As a vertical derivation the $p$th iterate $V=D_t^p$ acts by the same linear matrix on each of the two columns of the frame. At $t=0$ the matrix follows from $A=A(x_0t^3)$ and $K=t B(x_0t^3)$. In the inert case the unique nonzero entry reads $b=(p+1)!x_0^h A_h\bmod p$ from $D_t^{p+1}A(0)$; the other three entries vanish by the degree classes modulo three. In the split case it reads $b=p!x_0^hB_h\bmod p$ from $D_t^pK(0)$. The first Newton edge gives $b\ne0$. These computations are made by reducing actual derivatives of the regular equation; an individual Taylor coefficient may have a denominator $p$. They give
$$
 V|_{t=0}=
 \begin{cases}
 b(A\partial_{A'}+K\partial_{K'})&p\text{ inert},\\
 b(A'\partial_A+K'\partial_K)&p\text{ split}.
 \end{cases}                                                        \tag{5}
$$
The old finite étale base has trivial vertical derivative. At inert $p$, $V z_j=0$ on the line $P_\lambda$, and $D_t z_j=1$ there. The characteristic-$p$ change-of-derivation identity from the positive-period note therefore gives $\mathcal D_j^p=b\,\partial_\lambda$ on this line, for all five $j$. This is tangent to the line, so restricting iterative applications of $\mathcal D_j^p$ there also gives the corresponding powers of $b\partial_\lambda$. This description concerns the characteristic-$p$ vector field; its divided characteristic-zero evaluations in (1) retain higher digits.

For the first inert multiple the complete first nontrivial translated polynomial can now be given without derivatives of any new frame:
$$
 \frac{(p+1)!\,y_{p+1}(\lambda)}{p^2}
 \equiv \frac{(p+1)!\,y_{p+1}}{p^2}
 -\!\!\sum_{\substack{6\mid d\\6\le d<p}}
       \frac{y_d}{d(d-1)}\lambda^{p+1-d}\pmod p .                   \tag{6}
$$
In fact all $d<p$ terms have $y_d$ integral, and for $2\le d<p$ one has $\binom{p+1}{d}/p=(-1)^{d-2}/(d(d-1))\bmod p$. The relevant degrees are even, $(p+1)!/p=-1\bmod p$, and the constant-term precision follows from (3). In particular the coefficient of $\lambda^{p-5}$ is a unit for every sufficiently large inert $p$. The average over $\lambda\mapsto\zeta\lambda$, $\zeta^{p+1}=1$, retains just the marked constant term of (6). More generally terms of $\lambda$-degree at least $5p$ in $(l(p+1))!y_{lr}(\lambda)$ vanish modulo $p^5$: for $d\le lr-5p$ the ratio $(l(p+1))!/d!$ supplies at least five powers of $p$, and the Hurwitz derivatives are integral. Thus the simultaneous interpolation gives the whole translated polynomial to its stated precision and explicitly retains the nonnative directions. An additional arithmetic relation on the actual determinant, or a nonzero marked coefficient for infinitely many primes, remains to be established.


## 补证：The complete inert angular square and its actual negative-integer interpolation values

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-complete-restricted-translation-of-the-inert-angular-square-and-its-negative-integer-values.md)。以下保留全部证明正文。

# The complete restricted translation of the inert angular square and its negative integer values

Use the fixed spherical section $U(z)$ of the coefficient-225 curve and its Hurwitz derivatives $u_n$. At every sufficiently large good inert prime put $r=p+1$. We keep the actual constant $b\in\mathcal O^\times$, $W_p(z)=e^{-bz^r/p}U(z)=\sum w_d z^d$, and the restricted angular function $N_p(X)$ of [the original curvature and radius calculation](../notes/2026-12-09-the-curvature-recurrences-of-the-original-unary-theta-section-and-all-multiples-of-its-supersingular-angle.md). Here $W_p$ denotes the corrected theta series. In particular $w_0=0$, all its terms have degree divisible by six, $w_6\ne0$ is a fixed unit outside finitely many primes, and
$$
 v_p(w_d)\ge-\lfloor d/(5(p-1))\rfloor,\qquad
 N_p(X)=\sum_{i\ge1}(X-1)_{i-1}(p/b)^{i-1}w_{ir}.
$$
The falling factorial is $(X)_i=X(X-1)\cdots(X-i+1)$. The marked period coefficients of [the regular-frame translation](../notes/2026-12-09-five-regular-period-derivations-at-every-first-circle-multiple-and-the-full-translation-polynomial-of-the-marked-coefficient.md) have the form $y_n=c_0 a^n u_n^2/n!$, with the same fixed scale $a=(-540)^{-1}$ and the original fixed normalization $c_0\ne0$. Take $y_n(\lambda)=\sum_{d=0}^n\binom nd\lambda^{n-d}y_d$, the translation that preserves every principal Hankel determinant. We construct a restricted two-variable interpolation for this entire marked family and compute its full norm-one angular projection.

## A convergent bivariate series

Put
$$
 D_{ij}(\lambda)=[s^{ir}t^{jr}]\,e^{\lambda st}W_p(as)W_p(t)
 \qquad(i,j\ge1)
$$
and
$$
 \begin{split}
 S_p(X,\lambda)&=
 \sum_{i,j\ge1}(X)_i(X)_j
      \left(\frac{p}{a^r b}\right)^i
      \left(\frac pb\right)^j D_{ij}(\lambda),\\
 B_p(X,\lambda)&=(b/p)^2 S_p(X,\lambda)/X^2 .
 \end{split}                                                       \tag{1}
$$
Both belong to $\mathcal O\langle X,\lambda\rangle$. For every integer $l\ge1$, $n=lr$, the exact value is specified by
$$
 \frac{n!y_n(\lambda)}{c_0}
   = \frac{(n!)^2}{(l!)^2}
         \left(\frac{a^r b^2}{p^2}\right)^l S_p(l,\lambda).        \tag{2}
$$
Indeed the left side is $(n!)^2[s^n t^n]e^{\lambda st}U(as)U(t)$. Substituting the two corrected Gaussian factors and reindexing their powers as $l-i,l-j$ gives precisely (2). Terms with $i=0$ or $j=0$ vanish because $W_p(0)=0$. At $\lambda=0$, (1) separates and gives $B_p(X,0)=N_p(X)^2$ exactly.

Here are the uniform estimates establishing the two-variable interpolation, including its value at $X=0$. A nonzero coefficient of $\lambda^e$ in $D_{ij}$ has $e\le\min(i,j)r-6$. After the two explicit powers of $p$ in the summand of $S_p$, its valuation is at least
$$
 i+j-v_p(e!)-
 \left\lfloor\frac{ir-e}{5(p-1)}\right\rfloor-
 \left\lfloor\frac{jr-e}{5(p-1)}\right\rfloor.                     \tag{3}
$$
Set $R=r/(p-1)\le 9/8$ for $p\ge17$. If $i\ge j$, using $v_p(e!)\le e/(p-1)$ and $e\le jr$ bounds (3) below by $(1-R/5)i+(1-4R/5)j$. The symmetric bound applies in the other order. This grows linearly with the larger index and exceeds two whenever the larger index is at least three. For $i,j\le2$ the $w$ coefficients in (3) are integral. If either index is one, $e<p$; if both are two, $e<2p$. Thus (3) is at least two everywhere, and at least three unless $i=j=1$. Division of the two falling factorials by $X^2$ is integral. This proves all claimed convergence. At a fixed precision $p^k$ for $S_p$ it suffices to take $\max(i,j)<2k$, so the entire interpolation at that precision is polynomial in $X$ of degree less than $4k$ and uses only derivatives of the corrected original theta series of index less than $2kr$. This conclusion holds for all $X$, including negative arguments.

## The leading two orders on the entire translation line

For all $1\le l<p$ the complete first translated polynomial satisfies
$$
 \frac{(lr)!\,y_{lr}(\lambda)}{p^2}
 \equiv l^2(l!)^2(a^r b^2)^{l-1}
              \frac{r!\,y_r(\lambda)}{p^2}\pmod p.                 \tag{4}
$$
This is coefficientwise, including the nonconstant characters of $\lambda$. Only $(i,j)=(1,1)$ contributes to $S_p\bmod p^3$. Also $(lr)!/p^l=(-1)^l(l!)^2\bmod p$, by partition into $l$ complete blocks of length $p$ followed by $l$ factors. Apply (2) at $l$ and at $1$. The result gives (4), whose constant term agrees with the original one-coordinate curvature recurrence.

For $S_p\bmod p^4$ just the four pairs $1\le i,j\le2$ suffice. The lower bound following (3) exceeds three when $\max(i,j)\ge4$. When the larger index is three, both corrected coefficients are integral since $3r<5(p-1)$ for the retained primes. If $m=\min(i,j)\le3$, then $e\le mr-6<mp$, giving $v_p(e!)\le m-1$ here. This yields valuation at least four. The $(2,2)$ term must genuinely be kept. Its coefficient at $e=2r-6$ in $D_{22}$ is $a^6w_6^2/(2r-6)!$, of valuation $-1$. The remaining three pairs cannot reach this $\lambda$-degree. Consequently the coefficient of $\lambda^{2r-6}$ in $B_p\bmod p^2$ is $p$ times a unit times $(X-1)^2$. This is an actual second-order direction of the translated family, and its character is nontrivial on $\mu_r$.

## The full native projection

Let $e_r$ denote the average over $\lambda\mapsto\zeta\lambda$ for $\zeta^r=1$. It is integral and simply retains the powers of $\lambda^r$. Then the following is an identity of restricted series:
$$
 (e_r B_p)(X,\lambda)
 =\sum_{d\ge0}
 \frac1{(dr)!}\left(\frac{\lambda^r p^2}{a^r b^2}\right)^d
           (X-1)_d^2\,N_p(X-d)^2 .                                \tag{5}
$$
Indeed the coefficient of $\lambda^{dr}$ in $D_{ij}$ is
$a^{(i-d)r}w_{(i-d)r}w_{(j-d)r}/(dr)!$, zero unless $i,j\ge d+1$. Shift each index down by $d$ in (1), split off $(X)_d$ twice and use $(X)_d(X-d)=X(X-1)_d$. Both residual sums are exactly the defining single angular interpolation. The preceding Gauss-norm convergence justifies the regrouping.

In particular at the original full endpoint,
$$
 (e_r B_p)(0,\lambda)=
    \sum_{d\ge0}\frac{p^{2d}(d!)^2}{(dr)!(a^r b^2)^d}
                 N_p(-d)^2\,\lambda^{dr}.                          \tag{6}
$$
If $N_p(0)=0$, the constant term vanishes. Moreover $N_p(X)\bmod p$ is constant by its defining integral estimates, so in this case $N_p(X)\in pX\mathcal O\langle X\rangle$. Every coefficient with $d\ge1$ in (6) consequently gains at least $2(1+v_p(d))$ over the valuation of the displayed explicit prefactor. The primitive function $N_p$ is not identically zero, by the full finite order theorem for [the degree-fourteen section](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) and its stated change of normalization. Its evaluations at the negative integers cannot all vanish, by restricted analyticity. Hence (6) is a nonzero series at every retained inert prime, including when its constant term vanishes.

Equations (5) and (6) keep the original angle in both slots and account for the other nonnegative powers of the averaged parameter. Infinitude of the usual primary group constrains the marked constant term; the exact translated coefficients contain the different arguments $-d$ of the same arithmetic function. To infer finiteness for infinitely many study primes one would still need a comparison forcing a nonzero translated value back to that particular constant term, or another arithmetic input. The whole translated period at nonzero $\lambda$ has not been identified with the original Hamilton specialization.


## 补证：The actual analytic angular loss and the integral finite Fourier extraction of both orientations

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-size-of-the-analytic-angular-multiplier-and-an-integral-finite-fourier-extraction-of-both-inert-orientations.md)。以下保留全部证明正文。

# The size of the analytic angular multiplier and integral extraction of the two finite Fourier orientations

Let $p>5$ be inert in $K=\mathbf Q(\sqrt{-3})$, put $q=p^2$, $r=p+1$, and write $\mathcal O=\mathbf Z_{p^2}$. Conjugation on $\mathcal O$ is denoted by a bar. We use $v_p(p)=1$. Retain the original corrected unary theta function, the unit $b$ and the restricted endpoint $N_p(X)$ of [the angular translation formula](../notes/2026-12-09-the-complete-restricted-translation-of-the-inert-angular-square-and-its-negative-integer-values.md). In that formula the coefficient of $\lambda^{dr}$ at $X=0$ is
$$
 \frac{p^{2d}(d!)^2}{(dr)!(a^r b^2)^d}\,N_p(-d)^2, \qquad d\ge0. \tag{1}
$$
Here $a=(-540)^{-1}$. In particular the marking of (1) is the one of the original coefficient-225 curve and $d=0$ gives $N_p(0)^2$. We compare the cost of two ways of testing a mixed angular power. The finite statement below specifies all the test values needed after summation.

## The analytic multiplier on an entire division disk

Use the Honda parameter of the height-two Lubin–Tate group with logarithm $\ell(T)=\sum_{i\ge0}(-p)^{-i}T^{q^i}$. Only absolute values enter the estimate, so signs do not affect it. At the closed disk of radius $p^{-\eta_n}$, where $\eta_n=1/((q-1)q^{n-1})$, the Gauss valuation of $\ell$ is $q/(q-1)-n$. In fact $q^i\eta_n-i$ has equal minimum at $n-1,n$. This is a norm of a series, also at levels where its values at every division point are zero.

Consider the angular part of the analytic shear
$$
 \mathcal E_\lambda(T_1,T_2)
   =\sum_{d\ge0}\frac{\lambda^{dr}}{(dr)!}
       \ell(T_1)^{dr}\ell(T_2)^{dr}.
$$
If this series is bounded on the closed product disk, its Gauss valuation is at most
$$
 r\bigl(v_p(\lambda)+q/(q-1)-n+\eta_n\bigr)-1.                  \tag{2}
$$
One can also read (2) as a bound on its coefficient seminorm without assuming boundedness. Indeed the coefficient of $T_2^r$ comes from $d=1$ alone and is $\lambda^r\ell(T_1)^r/r!$. The Gauss valuation of a product of convergent one-variable series is additive. Weighting by the radius in the second variable and using $v_p(r!)=1$ proves (2). Thus paying at most $2n$ units of valuation loss uniformly on that disk requires
$$
 v_p(\lambda_n)\ \ge\ (1-2/r)n-q/(q-1)-\eta_n+1/r.
$$
With integral arguments $\lambda_n$ meeting this condition, the sum of the positive-degree terms of (1) has valuation at least $(r-2)n-O_p(1)$. Indeed $N_p$ is integral, $a,b$ are units and $v_p((dr)!)\le dr/(p-1)<2d$. This calculation uses the norm of this particular multiplier. In an integral theta-group representation finite phases can be tested separately.

## An oriented finite Fourier identity

Let $u\in\mathcal O$, and identify its two orientations as $u,\bar u$. For integral $z\in\mathbf Z_p$, use the binomial series $(1+S)^z$. The finite angular average
$$
 K(S;u)=r^{-1}\sum_{\zeta\in\mu_r}
                     (1+S)^{\operatorname{Tr}(\zeta u)}
$$
is integral. At $S=\zeta_{p^n}^{a'}-1$ it is exactly the average of the corresponding finite additive characters. With $w=\log(1+S)$ the identity $[w^{2d}]K=(u\bar u)^d/(d!)^2$ holds when $2d<r$. Indeed among the weight differences from $-2d$ to $2d$ only zero survives, and its binomial coefficient is $\binom{2d}d$. In particular $[S^2]K=u\bar u$. The congruence $\bar u\equiv u^p\bmod p$ relates this coefficient to the first holomorphic angular power only after reduction.

Here is an exact extraction of $u^{dr}$ itself. Fix $\delta=\sqrt{-3}$, $\xi=1+p\delta$ and $s=(\xi/\bar\xi)^r$, so $v_p(s-1)=1$. Put $\partial=(1+S)d/dS$. For $d\ge1$ define
$$
 F_i=\frac{\bar\xi^{-idr}}{q-1}\sum_{\tau\in\mu_{q-1}}\tau^{-dr}
 \left.\partial^{dr}(1+S)^{\operatorname{Tr}(\tau\xi^i u)}
 \right|_{S=0}.
$$
The derivative in this formula is an ordinary iterate, with no factorial denominator. In the binomial expansion of the trace power, write $k$ for the exponent of $u$. The tame exponent is $k+p(dr-k)-dr=(p-1)(dr-k)$, hence $r\mid k$. Consequently
$$
 F_i=\sum_{j=0}^{d}\binom{dr}{jr}\,
             u^{jr}\bar u^{(d-j)r}s^{ij}.
$$
With $\mathsf E F_i=F_{i+1}$ this yields
$$
 \left.\prod_{j=0}^{d-1}(\mathsf E-s^j)F_i\right|_{i=0}
      =\prod_{j=0}^{d-1}(s^d-s^j)\,u^{dr}.                          \tag{3}
$$
The scalar on the right has valuation $d+v_p(d!)$, since $v_p(s^k-1)=1+v_p(k)$. Interchanging bars extracts $\bar u^{dr}$ with the same cost. The numerator of (3) is an integral linear combination of tests; it can therefore be taken through an integral sum over labels. For $1\le d<p$ its exact scalar valuation $d$ equals $v_p(p^{2d}(d!)^2/(dr)!)$ in (1). Equality of these two valuations concerns the displayed scalar factors; it supplies no identification between two different sums over labels.

## Precision from values at finite additive characters

Let $M=\sum_e c_e[e]$ be a finite sum with coefficients in the integers of a finite unramified extension of $\mathbf Q_p$. Let $z_e\in\mathbf Z_p$ and let $f\in\mathbf Z_p[X]$. Suppose all the Fourier tests $\sum_e c_e\zeta_{p^n}^{a'z_e}$ have valuation at least $D$, for $0\le a'<p^n$ and $0\le D\le n$ integral. Then
$$
 v_p\left(\sum_e c_ef(z_e)\right)\ge D-1.
$$
If $\sum_{x\in\mathbf F_p}\bar f(x)=0$ the bound is $D$.

For the proof reduce the input labels to integer representatives modulo $p^n$, changing the required moment by an element of $p^n$. The inverse Fourier weights are $p^{-n}\sum_{x\bmod p^n}f(x)\zeta_{p^n}^{-a'x}$. Write $p^h$ for the conductor of a nontrivial additive character. Average over digits above level $h$. For integers $j\ge0$, the normalized averages $p^{-m}\sum_{i=0}^{p^m-1}i^j$ have valuation at least $-1$. To see this, write $i^j$ as an integral sum of $k!\binom{i}{k}$. The normalized sum of the latter is $\frac{k!}{k+1}\binom{p^m-1}k$, whose valuation is at least $-1$. For $j=1$ the average is integral. Taylor expansion of $f(x+p^hi)$ therefore gives $f(x)$ modulo $p^h$, for $h\ge1$. This introduces an integral error in the inverse weight.

For $h\ge2$ write $x=c+p^{h-1}e$ and sum first over the $p$ choices of $e$. The constant term disappears. The linear term, after dividing by $p^h$, has valuation at least $-1/(p-1)$ because the sum of $e$ times a primitive $p$th root to the power $e$ has valuation $1-1/(p-1)$. Every higher Taylor term is integral after normalization. For $h=1$ the crude bound is $-1$. The improvement is strict if $\sum\bar f=0$, by reduction of the unnormalized sum modulo the maximal ideal. For the trivial character, the same conclusion follows by first averaging down to the $p$ residue classes. Fourier inversion proves the assertion, with the strict bound rounded up because the final moment lies in the unramified field.

Apply this to $z_e=\operatorname{Tr}(\tau\xi^iu_e)$ and $f(X)=X^{dr}$. In the range $1\le d<(p-1)/2$ the sum of $\bar f$ on $\mathbf F_p$ vanishes, since $dr\equiv2d\bmod(p-1)$. Thus all the indicated finite character tests at precision $D$ recover $\sum c_eu_e^{dr}$ at precision at least $D-d-v_p(d!)$ via (3). The hypotheses quantify over the same labels, all $a',\tau$ and $0\le i\le d$, with the finite phase inserted before summing. A bound for a single already summed Hamilton section does not by itself give these additional tests. Their realization by the original two marked geometric directions is the remaining comparison.

## 补证：The complete integral spectrum and every principal-character value of the original inert graph

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md)。以下保留全部证明正文。

# The complete signed finite flat spectrum and all principal-character values of the original inert theta graph

Fix a sufficiently large good inert prime for $E:y^2=x^3+225$. Write $\mathcal O$ for the unramified coefficient ring, $r=p+1$ and $g$ for the chosen generator of the principal norm-one units in $\mathcal O_{K,p}$. Use the two original slot lines with the fixed conductor and both seven cutoffs. The exact shell computation takes its Jacobi argument at $(0,p^m Z)$ after rational transport, with the second-slot vector $V^{(6)}$. The input for the present calculation is the first-slot vector $U$ and its action $\rho$ on the rigidified formal line. We use (2)–(4) of [the connected graph at the study place](../notes/2026-12-09-the-complete-first-hamilton-shell-in-the-connected-theta-group-and-its-reduction-to-a-fixed-space-of-sections.md), (3)–(4) of [the finite angular calculation](../notes/2026-12-09-an-integral-difference-equation-and-the-finite-norm-one-orbit-sums-for-the-supersingular-unary-theta-section.md) and (1)–(5) of [the single exceptional fiber calculation](../notes/2026-12-09-the-one-supersingular-unary-period-and-the-full-content-of-every-balanced-hamilton-shell.md).

Put $T=\rho(g)$, $L=T-1$, $U_{\mathscr T}=\sum_{\epsilon\in\mu_r}\rho(\epsilon)U$, and $\lambda=-2\log_p(g)/p$. Take the integral parameter $t$ linearizing $\mu_r$ and its invariant unit frame $e_*$ with $e_*(0)=1$. The invariant formal sections are $\mathcal B=\mathcal O[[s]]e_*$ for $s=t^r$. The cited first-slot calculation proves that $L:\mathcal B\to s\mathcal B$ is an integral isomorphism of topological modules. Modulo $p$ it sends a leading term $c s^i$ to $\kappa_* c s^{i+1}$, with the same nonzero $\kappa_*$ for all $i\ge0$. Let
$$
 F_*=\lambda L^{-1}U_{\mathscr T},\qquad J_p^{\rm in}=F_*(0).
$$
Thus $J_p^{\rm in}=-2N_p^U(0)/b$, where $b$ is the original unit in the supersingular angular Gaussian. A nonzero $J_p^{\rm in}$ is equivalent to finiteness of the usual primary group over $\mathbf Q$.

## The original section as one integral power series

Let $\operatorname{pr}S=S-S(0)e_*$. Define $B=L^{-1}\operatorname{pr}$. It satisfies $BL=1$ and $LB=\operatorname{pr}$ on the entire invariant line. The map
$$
 \Lambda=\mathcal O[[Y]]\longrightarrow\mathcal B,\qquad
       D(Y)\longmapsto D(L)e_*
                                                               \tag{1}
$$
is an isomorphism of topological $\Lambda$-modules. Indeed $K_g(0)=1$ and the substitution for $s$ has first coefficient $g^r\equiv1\bmod p$. Modulo $p$, $L$ raises $s$-order by one. More explicitly $L(s^i\mathcal B)\subset p s^i\mathcal B+s^{i+1}\mathcal B$, by the substitution $s\mapsto g^rs+O(s^2)$ and the unit frame multiplier of constant term one. Hence $L$ raises $(p,s)$-adic order by at least one. The inverse of (1) has coefficients $(B^jS)(0)$, by writing $S=S(0)e_*+LBS$ and iterating. The remainder $L^jB^jS$ tends to zero. The same identities give uniqueness; the successive coefficients, and the map (1), are continuous.

Write $\Delta(Y)$ for the element corresponding to $F_*$. Then $\Delta(0)=J_p^{\rm in}$ and $U_{\mathscr T}$ corresponds to $Y\Delta(Y)/\lambda$. A different invariant unit frame of the same rigidified value corresponds to a unit of $\Lambda$ with constant term one. In particular the following evaluations specify their frame.

For every $d\in\mathbf Z_p$ put $h_d=g^{rd}$, $y_d=h_d^{-1}-1$. The operator $\operatorname{pr}(h_dT-1)=L(h_d+(h_d-1)B)$ is again an isomorphism from $\mathcal B$ to $s\mathcal B$. The second factor is invertible by the geometric series since $h_d-1\in p\mathcal O$. Its inverse applied to $F_*$ gives the unique integral $F_d$ with
$$
 (h_dT-1)F_d=\lambda U_{\mathscr T}+(h_d-1)F_d(0)e_*,
 \qquad h_dF_d(0)=\Delta(y_d).                                  \tag{2}
$$
The second equality follows either from that geometric series or from evaluating the corresponding $\Lambda$ identity at $y_d$.

To identify this value with the original corrected characteristic-zero derivatives, let $M_p^S(X)$ be the integral angular interpolation of the cited exceptional fiber calculation. It satisfies $M_p^{TS}(X)=g^{rX}M_p^S(X)$: this holds on the nonnegative integers by Taylor pullback and extends by restricted analyticity. The tame average gives $M_p^{U_{\mathscr T}}(X)=r(p/b)X N_p^U(X)$. For a unit frame one has $M_p^{e_*}(X)\equiv1\bmod p$. Indeed the constant summand is one; the summands with $i\ge1$ contain $(p/b)^i$ times an angular coefficient of valuation at least $-\lfloor ir/(5(p-1))\rfloor$. Apply the linear interpolation to (2) and set $X=-d$. For $d\ne0$ this gives
$$
 N_p^U(-d)=
 \frac{b}{\lambda r p}\frac{1-g^{-rd}}{d}\,
       M_p^{e_*}(-d)\,\Delta(g^{-rd}-1).                           \tag{3}
$$
The factor displayed in front of $\Delta$ is an analytic unit, also at $d=0$ by removal of the zero of the numerator. Its value there is $-b/2$, recovering the signed endpoint. Thus (3) identifies the negative shifts of [the translated native square](../notes/2026-12-09-the-complete-restricted-translation-of-the-inert-angular-square-and-its-negative-integer-values.md) in the same first-slot integral module.

## The signed quotient at every division level

Let $\mathcal B_m$ be the sections in the invariant frame on the full finite flat group $C[p^m]$, invariant under the same $\mu_r$ action. Restriction from $\mathcal B$ is onto: the formal group ring maps onto the ring of the division group, and the tame averaging idempotent is integral. Put
$$
 \Psi_m(Y)=Y\prod_{h=1}^m\Phi_{p^{2h-1}}(1+Y).
$$
The kernel of the composite of (1) with this restriction is exactly $(\Psi_m)$, so
$$
                  \mathcal B_m\simeq \Lambda/(\Psi_m).             \tag{4}
$$
Here is the geometric calculation proving (4). At the origin $T$ acts by one. At a primitive point $R$ of order $p^h$, the scalar on the fiber of $T^{p^{h-1}}$ is $\xi_h(t_*R)^c$ for $c=-\log_p(g)/(p\delta)$. In the actual CM Tate marking it is a primitive $p^h$th root specified by a fixed unit times the norm of the coordinate of $R$ modulo $p^h$. This uses the half-Weil factor in the graph. Without it the resulting list of characters would change.

Modulo $\mu_r$ the set of primitive points of a given norm in $(\mathbf Z/p^h)^\times$ is a single orbit of length $p^{h-1}$ under $g$. In fact the unit norm map is onto, and its kernel is the product of $\mu_r$ and the principal norm-one group modulo $p^h$. On the corresponding fiber lines the characteristic polynomial of $T$ is $X^{p^{h-1}}-\xi_h(t_*R)^c$: a weighted cyclic permutation has this polynomial by multiplying its nonzero weights around the orbit. The displayed phase runs exactly once through the primitive $p^h$th roots as the norm varies. It follows that every primitive $p^{2h-1}$th root appears once and these exhaust this stratum. The total generic characteristic polynomial of $L$ is consequently $\Psi_m$.

The invariant finite module is $\mathcal O$-free, being a summand of the full finite free module by the tame idempotent. The generic annihilation therefore holds integrally. The polynomial $\Psi_m$ is distinguished and the source quotient has $\mathcal O$-rank $\deg\Psi_m$. The same number is the rank of the target by the preceding enumeration. The integral surjection is thus an isomorphism. This proof includes the finite flat lattice at the origin.

## Actual Fourier quotients and a uniform limit

For $\chi$ of order $p^{2h-1}$ write $\alpha=\chi(g)$, and choose any $R$ on the norm orbit with $\alpha^{p^{h-1}}=\xi_h(t_*R)^c$. In the fixed fiber frame define
$$
 C_{\alpha,R}(S)=\sum_{i=0}^{p^{h-1}-1}
                     \alpha^{-i}(T^iS)(R).
$$
It satisfies $C_{\alpha,R}(TS)=\alpha C_{\alpha,R}(S)$ by the physical stabilizer identity. It is nonzero as a functional on the corresponding generic orbit since all its weights are nonzero and it includes the evaluation at a fixed orbit representative. Thus $C_{\alpha,R}(e_*)\ne0$ by (4), which makes $e_*$ a cyclic generator. The following are exact values over the finite splitting field:
$$
 \Delta(\alpha-1)=
 \frac{\lambda}{\alpha-1}
       \frac{C_{\alpha,R}(U_{\mathscr T})}{C_{\alpha,R}(e_*)}.
                                                                  \tag{5}
$$
The two fiber multipliers and their choice of evaluation point cancel in this ratio. In particular (5) uses the same original section and seven cutoffs in all primitive conductors. All sufficiently high odd-conductor quotients (5) are nonzero since $\Delta$ is nonzero. Indeed $N_p^U$ is not identically zero by the full angular order of the spherical section, as used in the translated-square calculation, and (3) then implies the assertion by Weierstrass preparation. Explicitly if $\Delta=p^\mu D(Y)E(Y)$ with $D$ distinguished monic of degree $\ell$ and $E$ a unit, then the length over $\mathcal O$ of the primitive-layer quotient by the $\Lambda$-span of $U_{\mathscr T}$ is exactly
$$
        \mu\,\varphi(p^{2h-1})+\ell+1
$$
for all sufficiently large $h$. The primitive-layer module here means $\Lambda/(\Phi_{p^{2h-1}}(1+Y))$ from (4). Its quotient length is the valuation of the norm of $Y\Delta(Y)/\lambda$. At a primitive root the uniformizer $\alpha-1$ has valuation $1/\varphi(p^{2h-1})$. For $\varphi(p^{2h-1})>\ell$ the leading monomial of $D(\alpha-1)$ strictly dominates, which proves the length formula.

One can recover all the principal-character values directly from (5), with a depth estimate uniform in the mark. Put $A_m(Y)=\Psi_m(Y)/Y$. There is a unique polynomial $D_m$ of degree below $\deg A_m$ interpolating the values (5) at the zeros of $A_m$. It is integral by Weierstrass division of the integral $\Delta$ by $A_m$. For every $d\in\mathbf Z_p$,
$$
       \Delta(g^{-rd}-1)\equiv D_m(g^{-rd}-1)\pmod {p^m}.          \tag{6}
$$
Every factor $\Phi_{p^j}(g^{-rd})$ has valuation one, by lifting the exponent for $d\ne0$ and because $\Phi_{p^j}(1)=p$ at $d=0$. This proves (6). It also proves the stronger precision $m+v_p(y_d)$ for the remainder upon division by $\Psi_m$ when $d\ne0$ and the origin value is supplied. These estimates use all the primitive orbits through level $m$ and no arbitrary Fourier data at the even conductor layers.

In characteristic-zero Tate labels the two displacements of the actual graph are $(R',B)=(\epsilon g^j B/t_*,B)$ modulo $p^m$. Thus a holomorphic monomial $(R'B)^{dr}$ factors there as $t_*^{-dr}B^{2dr}g^{jdr}$ for nonnegative integer $d$; this is an identity of the marked residue-ring labels. The shift $h_d$ in (2) is precisely the principal-character factor in this expression. Neither that label identity nor the integral Fourier reconstruction (6) asserts that a scalar power of the Tate label $B$ is an integral global function on the finite flat elliptic group. The extracted second-slot reference in the original shell is still $V^{(6)}$. Vanishing of the exceptional value $\Delta(0)$ is compatible with the nonvanishing of all sufficiently high primitive quotients, and (6) retains their signed interpolation weights. Proving that the constant term is nonzero at infinitely many study primes remains open.


## 补证：The full Rubin characteristic ideal and exact integral graph degree

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md)。以下保留全部证明正文。

# The complete Rubin characteristic ideal in the integral theta coordinate of the original curve

Let $E=E_{225}:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ be a sufficiently large good inert prime. We omit only the finite old exclusions in [the original wild toric comparison](../notes/2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md), [the spherical section and its seven cutoff](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) and [the complete signed finite flat spectrum](../notes/2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md). Put $r=p+1$, $\Lambda=\mathcal O[[Y]]$ over the marked unramified coefficient ring, $Y=\gamma-1$ for the same generator as the principal norm-one unit $g$. Keep the integral signed local generator in Rubin's function $\mathscr L_{225}$. In the Artin orientation specified below the equality of integral principal ideals is
$$
             (\mathscr L_{225})=(Y^2\Delta(Y)^2)
                              \quad\text{in }\Lambda .              \tag{1}
$$
Here $\Delta$ is the coordinate from the original inert graph, with both fixed old cutoffs retained. In particular $\Delta(0)=-2N_p^U(0)/b$. Reversing the Artin convention on one presentation means applying $Y\mapsto(1+Y)^{-1}-1$ on that side. The proof establishes the whole ideal, including the vertical $p$-factor.

## Comparison on every primitive orbit

Start in the common degree-360 spherical line on the coordinate curve $E_1$. Use the real normalized sections $s_C=-27s_{225}(2z)/64$ and $s_R=a_{5625}(2z)$ normalized so $s_R(0)=1$, with all their respective old $2,3,5$ rows. Write $S_i=\sum_{\epsilon\in\mu_r}\rho(\epsilon)s_i$ for the corresponding invariant vectors. In the same rigidified invariant frame write $D_i(Y)$ for the integral coordinate of $S_i$ given by the finite-flat spectrum, (1). Thus $D_R(0)=r$ is a unit and $D_C(0)=0$.

Let $\xi$ be any character of order $p^{2m-1}$ with $\alpha=\xi(g)$. Equations (4)–(9) of the wild toric comparison identify its actual Schrödinger vector with the sum over the norm-one orbit of one primitive torsion displacement. The stabilizer acts through the given primitive norm character. Its Gaussian evaluation on a displacement $v$ times a formal section has common multiplier $\widehat B(v)$ in the two rows. Under $v\mapsto t v$ the point becomes $[\bar t]P_v$, and the quotient of multipliers is exactly the first-slot rigidified action $\rho(\bar t)$ in the common algebraic frame, by (7) there for all $t$, including the principal units. Hence after summing the tame orbit the two readings of the primitive vector are, up to the same nonzero factor,
$$
       C_{\alpha,P_v}(S_i)=
         \sum_{j=0}^{p^{m-1}-1}\alpha^{-j}(T^jS_i)(P_v),
                 \qquad T=\rho(g).
$$
Indeed one may use $t=\epsilon g^{-j}$ in that orbit, and the inverse power is the actual character weight. Changing the algebraic frame to the invariant frame multiplies the evaluated fiber by the same scalar in both rows. Equivalently this is the unique $\alpha$-eigenfunctional on the selected orbit, with the complete half-Weil stabilizer retained. In this convention $\gamma$ corresponds to $g$ and the two rows evaluate at the same $Y=\alpha-1$.

Because the invariant frame $e_*$ is a cyclic generator on the finite flat quotient, $C_{\alpha,P_v}(e_*)\ne0$. Therefore the ratio of the two full primitive evaluations is
$$
             D_C(\alpha-1)/D_R(\alpha-1).
$$
The denominator is a unit. This assertion concerns the ratio after the common frame has canceled; an individual Gauss sum need not be a unit.

Equation (9) of the wild toric comparison gives the ratio of the two signed Rubin functions as one fixed $\Lambda^\times$ times the square of this ratio, at every such character. It includes the real old normalizations, the primitive Hecke factors and the common signed Coates–Wiles evaluation. In particular no varying choice of complex square root is needed. The integral reference $\mathscr L_{5625}$ is itself a unit for the retained primes by the nonzero normalized rank-zero central value. After multiplication by $D_R(Y)^2$, the two sides are bounded series agreeing at infinitely many finite characters. Their difference must vanish by Weierstrass preparation. It follows that
$$
                         (\mathscr L_{225})=(D_C^2).                 \tag{2}
$$

## Returning to the actual first line with its split-seven test

For any of the fixed CM pullbacks $[\alpha]$ of degree prime to $p$ in this comparison, the map on the formal curve is an integral automorphism. Pullback from a symmetric rigidified line to its pullback line intertwines $\rho(g)$, first for global norm-one ratios by functoriality of the rigidifications, then for their $p$-adic limits. The invariant module on each of these lines is free of rank one over $\Lambda$ as in the signed finite-flat calculation. Alternatively the pulled-back unit frame gives this directly from the source line. The image of any rigidified unit frame has value one at the origin, hence its coordinate in any other rigidified invariant unit frame is a $\Lambda$-unit. The fixed dilation $[2]$, any further common prime-to-$p$ calibration, and the scalar $-27/64$ therefore affect the coordinate by units.

Writing $7=\lambda_7\bar\lambda_7$, the split cutoff before any further common dilation is exactly
$$
      [\bar\lambda_7]^*s_{225}-\beta_7[\lambda_7]^*s_{225},
$$
with the two pullback lines identified by their equal forms and rigidifications as in (7)–(9) of the spherical-section calculation. The opposite marked orientation interchanges $\lambda_7,\bar\lambda_7$. After factoring out $[\bar\lambda_7]^*$, the second operator is $\rho(\lambda_7/\bar\lambda_7)$. The tame component acts trivially on the invariant projection; its principal component equals $g^a$ for $a\in\mathbf Z_p$. The exact factor is consequently $1-\beta_7(1+Y)^a$, a unit at every retained prime since $\beta_7$ is fixed algebraic of complex absolute value $7^{-1/2}$ and $1-\beta_7\ne0$. This accounts for the prescribed seven test on the first slot. The unit-content second reference is the one already extracted in the actual shell. Finally $U_{\mathscr T}$ has coordinate $Y\Delta(Y)/\lambda$ with $\lambda=-2\log_p(g)/p$ a unit. Equation (2) gives (1).

## The full signed degree and finite integral reads

Theorem 1.5 of Burungale, He, Kobayashi and Ota, [*Hecke L-values, definite Shimura sets and mod $\ell$ non-vanishing*](https://arxiv.org/pdf/2408.13932), gives $\mu(\mathscr L_{225})=0$. Indeed $K$ has class number one, the arithmetic CM character has infinity type $(1,0)$ in the chosen orientation, and over the Hilbert class field $K$ it belongs to the elliptic curve $E$ defined already over $\mathbf Q$. Thus it satisfies the Q-curve condition. The prime is good, inert and does not divide $6h_K$. Use their associated integral signed normalization, as in the ratio comparison above. By (1),
$$
 \mu(\Delta)=0,\qquad
 \lambda(\mathscr L_{225})=2+2\ell,\qquad
 \ell=\operatorname{ord}_{Y=0}(\Delta\bmod p)
       =\operatorname{ord}_{s=0}(F_*/e_*\bmod p).                  \tag{3}
$$
The last equality holds because modulo $p$ the operator $T-1$ raises each successive $s$-order by exactly one with fixed nonzero initial multiplier. In particular the invariant angular projection of the actual $U$ has first nonzero reduction in degree $\ell+1$ in $s$. The conclusion holds at every retained inert prime and requires no upper bound on that degree relative to $p-1$. When $\ell=0$ the usual primary group is finite; for $\ell>0$ one must still determine the characteristic-zero constant term of $\Delta$. In the primitive-layer length formula of the finite-flat spectrum, the term $\mu\varphi(p^{2m-1})$ therefore vanishes unconditionally and the eventual length is exactly $\ell+1$.

One can also bound a finite sample of the negative angular shifts without knowing the zeros individually. Put $y_j=g^{-rj}-1$, $0\le j\le\ell$. There exists a $j$ in this range with
$$
                    v_p N_p^U(-j)\le \ell+v_p(\ell!).              \tag{4}
$$
To prove it take the divided difference of order $\ell$ of $\Delta$ at the $y_j$. For a monomial $Y^i$ it is zero below $\ell$, equals one at $\ell$, and for $i>\ell$ it is the complete homogeneous symmetric polynomial of degree $i-\ell$ in the nodes. This follows from partial fractions of $\prod(1-y_j X)^{-1}$, or by the monomial divided-difference recurrence. The nodes belong to $p\mathcal O$, so the resulting series converges and its residue is the unit coefficient $[Y^\ell]\Delta\bmod p$. On the other hand the individual Lagrange denominator at $y_j$ has valuation $\ell+v_p(j!)+v_p((\ell-j)!)$, since $v_p(y_j-y_i)=1+v_p(j-i)$. At least one of the evaluations of $\Delta$ has the claimed bound, and the finite-flat spectrum, (3), transfers it by the explicit unit to $N_p^U(-j)$. Under the infinite-primary hypothesis the $j=0$ entry is zero, so (4) selects a nonzero positive $j$. This locates a shifted value with controlled precision while leaving the original unshifted nonvanishing question open.


## 补证：Exact fixed-prime Smith lattices of the original first and sixth Euler kernels

完整补证原稿见 [来源笔记](../notes/2026-12-09-exact-fixed-prime-denominator-lattices-of-the-original-first-and-sixth-euler-kernels.md)。以下保留全部证明正文。

# Exact fixed-prime denominator lattices of the original first and sixth Euler kernels

Keep the fixed coefficient-225 degree-90 theta section of [the polynomial computation](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). The finite statements below concern the actual rational coefficients of [the fixed even Euler kernel](../notes/2026-12-09-one-fixed-even-euler-operator-detects-the-pole-lattice-change-at-both-reductions.md), with precisely its original change of variable. They use no hypothesis about an infinite usual primary group.

For a rational matrix \(H\), write \(D_p(H)=\sum_i\max(0,-e_i)\) and \(A_p(H)=\sum_i\max(0,e_i)\), where the \(e_i\) are its Smith exponents over \(\mathbf Q_p\), with respect to the indicated standard integral source and target lattices. Thus \(v_p(\det H)=A_p(H)-D_p(H)\) for a nonsingular square matrix. No row scaling is left in the reported exponents.

Let \(H_m(F)=([v^{i+j}]F)_{0\le i,j<m}\). The following exact values hold. Here \(P_1=P_{1,+}\) at \(p=17,23\) and \(P_1=P_{1,-}\) at \(p=19,31\), whereas \(\mathcal B=v^{-2}(D_Z^2-1)^{-6}Y\) is the same fixed germ in every row.

| \(p\) | \(m\) | \(D_p(H_m(\mathcal B))\) | \(A_p(H_m(\mathcal B))\) | \(D_p(H_m(P_1))\) | \(A_p(H_m(P_1))\) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 17 | 16 | 111 | 0 | 25 | 0 |
| 17 | 32 | 347 | 0 | 57 | 0 |
| 17 | 48 | 646 | 0 | 89 | 0 |
| 19 | 16 | 86 | 0 | 25 | 10 |
| 19 | 32 | 357 | 0 | 57 | 11 |
| 19 | 48 | 653 | 0 | 89 | 1 |
| 23 | 16 | 90 | 0 | 23 | 0 |
| 23 | 32 | 290 | 0 | 55 | 0 |
| 23 | 48 | 546 | 0 | 87 | 0 |
| 31 | 16 | 68 | 0 | 21 | 6 |
| 31 | 32 | 229 | 0 | 53 | 22 |
| 31 | 48 | 495 | 0 | 85 | 23 |

All these matrices are nonsingular. The negative exponents of the first kernel in this table consist of exactly the \(h=(p+\epsilon)/3\) exponents of its first pole circle. The remaining exponents in the displayed first-kernel columns are either zero or one. The sixth kernel has many additional negative exponents; its first pole contribution cannot be substituted for its entire denominator lattice. These are finite assertions, not an asymptotic lower bound.

## Recovering the exact original coefficients

There is a short construction over \(\mathbf Q\) which does not involve a numerical theta value. On \(y^2=x^3+1\) put \(w=x^{-1/2}\), \(s=w^6\), \(D=(1+s)^{-1/2}\), \(z=wV\), \(H=w\zeta(z)\), and \(L=\sigma(z)/w\). The already established equations give, coefficient by coefficient,
\[
 V_j=\frac{D_j}{6j+1},\qquad H_j=-\frac{D_j}{6j-1},\qquad
 (L^{90})_j=\frac{15}{j}\sum_{k=1}^j(DH)_k(L^{90})_{j-k}\quad(j>0).
\]
All constant terms are one. Use the complete fixed polynomial \(P(s)=s^{15}P_{225}(s^{-1})\), where
\[
\begin{split}
P_{225}(X)={}&X(X+1)(X-8)^2(X+4)
 (X^3-96X^2+48X+64)\\
&\cdot\{32(X+1)^2(X^2+20X-8)-27X(X+4)^3\}
 (7X^2-4X+16).
\end{split}
\]
The coefficient \(a_{6j}=[z^{6j}]S(z)\) of the original section
\(S=\sigma^{90}P_{225}(x^3)\) is exactly
\[
 a_{6j}=[s^j]\;P(s)L(s)^{90}D(s)V(s)^{-6j-1}.
\]
This is the coefficient-residue change \(dz=D\,dw\), so it includes the complete divisor and old factors. In particular \(a_6=35\). Put
\[
 C=35^2\,6!\,540^{-6},\qquad
 y_{6j}=C^{-1}540^{-6j}(6j)!\,a_{6j}^{\,2}.
\]
These are the coefficients of the original \(Y(Z)\); \(y_6=1\).

Set \(x_0=-4/27\), and use the two fixed Gauss periods
\[
 A={}_2F_1(1/12,7/12;2/3;v),\qquad
 B={}_2F_1(5/12,11/12;4/3;v),\qquad Z=tB/A,\quad v=x_0t^3.
\]
For each positive integer \(j\), the term \(Z^{6j}/v^2\) is exactly
\(x_0^{-2j}v^{2j-2}(B/A)^{6j}\). Therefore the three germs calculated are
\[
\begin{split}
\mathcal B&=\sum_{j\ge1}
 \frac{y_{6j}x_0^{-2j}v^{2j-2}(B/A)^{6j}}{((6j)^2-1)^6},\\
P_{1,+}&=\frac{x_0^2}{(1-v)B^2}
 \sum_{j\ge1}\frac{y_{6j}x_0^{-2j}v^{2j-2}(B/A)^{6j}}{6j-1},\\
P_{1,-}&=\frac{x_0^2}{(1-v)A^2}
 \sum_{j\ge1}\frac{y_{6j}x_0^{-2j}v^{2j-2}(B/A)^{6j}}{6j+1}.
\end{split}
\]
The constants of the last two are respectively \(1/5\) and \(1/7\).
Only \(j\le48\) is required for the complete coefficient window through
\(v^{94}\), which contains every matrix in the table. Thus these formulas
give finite rational operations with no discarded relevant tail.

## The finite valuation certificate

The [complete script](../scripts/check_original_fixed_prime_euler_budgets.py), committed as
\(\mathtt{b66c344a1c866de3d9d86e7512cd6862b2d994f8}\), performs all coefficient operations with exact rational numbers. Its execution occurred solely in [Actions run 48429218560, job 148750975784](https://github.com/Rogerhu12/math-research-public/actions/runs/48429218560/job/148750975784), triggered by
\(\mathtt{d31195cde003cff295bc271b45d0f0be00ff1cf2}\).
The complete output and JSON artifact also contain sizes \(8,12,24,40\), together with every individual Smith exponent.

For clarity, the modular part gives exact exponents, not a floating-point estimate. For each matrix choose \(S\) so that \(p^S H\) is integral, and reduce its exact rational entries modulo \(p^{160}\). In the remaining square block choose an entry of minimum valuation \(b\), divide the entire block by \(p^b\), lower its working modulus by that same power, and use this unit pivot to clear its column with integral elementary operations. Repeating gives the Smith exponents of the scaled matrix. Subtract \(S\) from every exponent at the end. Every selected pivot was nonzero at the remaining precision. Accordingly its valuation and all the resulting invariant factors are determined by the finite reduction and agree with those of the exact rational matrix over \(\mathbf Q_p\). A zero block at the available precision would instead stop the script without a certificate.

There is an independent, already proved local check of the reconstruction at every displayed \(p>17\) and \(m\ge2h\). If
\[
 2m-h-1=qh+b,\qquad 0\le b<h,
\]
the first \(h\) exponents of \(H_m(P_1)\) must be \(-q-1\), \(b\) times, and \(-q\), \(h-b\) times, by [the full analytic tail theorem](../notes/2026-12-09-the-full-second-disk-tail-and-the-surviving-first-pole-smith-factors-of-the-native-kernels.md). The script checks these exact exponents, and every such check passed.

The arithmetic still requiring a proof is a usable all-prime estimate for one and the same nonzero determinant under the hypothesized extra native divisibilities. The table supplies exact original data for that problem. In particular it does not replace the fixed-prime logarithmic parts of the sixth kernel by the finite-rank pole part of the first kernel, and it does not infer any infinite set of study primes from the finite matrix computations.
