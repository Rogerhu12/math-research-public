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
