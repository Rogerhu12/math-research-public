# R1377 — 惰素参考周期的绝对估值与所有对角首位

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-absolute-supersingular-reference-period-and-all-the-leading-diagonal-digits.md)。以下保留全部证明正文。

# The absolute supersingular reference valuation on the complete anticyclotomic weight tower

Let \(K=\mathbf Q(\sqrt{-3})\), \(D=E_{-648}\), \(R_0=E_{5625}\), with \(E_d:y^2=x^3+d\). Use the actual primitive coefficients
\[
 H_C(m)=6m!\left(2\pi/\sqrt3\right)^m
 (f_C/\Omega_C)^{2m+1}N(f_C)^{-m} L_K(\phi_C^{2m+1},m+1),
 \qquad C=D,R_0,\quad 6\mid m .
\]
The differential is \(dx/(2y)\); \(\Omega_C\mathcal O_K\) is its period lattice, and \(f_C\) is the chosen primitive conductor generator. Fix a sufficiently large inert prime \(p\equiv5\bmod6\). Use compatible embeddings of the finitely many old marks and write
\[
 \kappa_C=\binom{(p-1)/2}{(p-2)/3}d^{(p+1)/6}\in\mathbf F_p^\times .
\]
For **every** \(k\ge0\), with \(m=(p+1)k\), we have the integral congruence
\[
 \frac{H_C(m)}{(k!)^2}\ \equiv\
 \kappa_C^{2k}\binom{(p+1)k}{k}^{\!2} H_C(0)\pmod p .             \tag{1}
\]
The numerator of the original first central digit is the case \(k=1\). When \(k\) and \(pk\) add without a base-\(p\) carry, the reference has the **exact** valuation \(2v_p(k!)\). In particular, for \(m_r=(p+1)p^r\),
\[
                         v_p H_{R_0}(m_r)=2(p^r-1)/(p-1)            \tag{2}
\]
at every \(r\ge0\). Thus the entire signed weight comparison gives an absolute measurement on \(D\). The rapidly increasing reference term in (2) must be subtracted before reading the order of the signed function.

## The complete leading part of both period series

We use [the signed comparison and fixed Picard–Fuchs source, (6)](../notes/2026-12-08-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md), including all the original torsion sections in the algebraic \(F_C(t)\). With \(\Delta=4t^3+27d^2\), let \(A,B\) solve \((\Delta y')'+7ty/4=0\), normalized by \(A(0)=B'(0)=1,\ A'(0)=B(0)=0\). Their combinations give \(s=B/(6dA)\), \(W_0=AB'-A'B=27d^2/\Delta\), and
\[
 H_C(m)=m![s^m]A(t(s))F_C(t(s)).
\]
These \(A,B\) are power series in the parameter of the fixed marked algebraic family, independent of \(p\). The residue change \(ds=W_0\,dt/(6dA^2)\) gives in characteristic zero
\[
 \frac{H_C(m)}{m!(6d)^m}
   =[t^m]\ F_C(t)W_0(t)\left(\frac{t}{B(t)}\right)^{m+1}A(t)^m .
                                                                    \tag{3}
\]
In particular the last exponent is \(m\). The old algebraic function \(F_C(t)\) has integral Taylor series at all sufficiently large \(p\). One reason is that the marked sections are étale over the complete local power series ring. On each, a fixed division-unit logarithmic derivative at a smooth point represents the reduced zeta value after division by the fixed integer \(c^2-c\), with \(c>1\) congruent to 1 modulo the fixed level. The established finite sum is taken with its original character. Its constant is exactly \(H_C(0)\). Also \(W_0(0)=1\) and \(W_0\) has integral Taylor coefficients at these primes.

We control all degrees of \(A\) and \(B/t\). Put \(h=-4/(27d^2)\) and use the rising factorial \((a)_j\). The Picard–Fuchs recurrence gives
\[
 A_{3j}=h^j\frac{(1/12)_j(7/12)_j}{(2/3)_j\,j!},\qquad
 [t^{3j}](../notes/B/t)=h^j\frac{(5/12)_j(11/12)_j}{(4/3)_j\,j!}.
\]
All other degrees vanish. For clarity, in the product indexed by \(i=1,\ldots,j\), the two numerator slots up to \(p\)-units are \(12i-11,12i-5\) for \(A\), and \(12i-7,12i-1\) for \(B/t\). The denominator slots are \(i,3i-1\) and \(i,3i+1\), respectively. At any modulus \(P=p^b\), \(b\ge1\), each of these linear forms contributes one divisibility per complete block of \(P\) indices. The contributions to valuation from all complete blocks therefore cancel at this modulus. On the terminal block of length less than \(P\), the slot \(i\) contributes no divisibility. At most its other denominator slot contributes once. Hence the net loss at each modulus is at most one, regardless of the number of complete blocks. If \(P>3j+1\) there is no positive denominator multiple at all. For degree \(l=3j\) this proves
\[
 v_p([t^l]A),\ v_p([t^l](../notes/B/t))\ \ge -\lfloor\log_p(l+1)\rfloor .
\]
For \(l>p+1\) the right side is strictly greater than \(-l/(p+1)\). If the logarithm has integer part \(e\ge2\), use \(p^e-1>e(p+1)\); the case \(e=1\) is immediate.

For \(l\le p+1\) only the slot \(3i-1=p\) in \(A\) can contribute a denominator; it first occurs at \(l=p+1\). In the second series \(3i+1\) cannot equal \(p\) since \(p\equiv2\bmod3\), and no other positive multiple of \(p\) occurs there in this range. At \(i\le(p+1)/3\) the two numerator forms for \(A\) are positive and less than \(4p\). A multiple of \(p\) would have to be \(p,2p\), or \(3p\), congruent to either 1 or 7 modulo 12. For \(p\equiv5\bmod12\) their residues are \(5,10,3\); for \(p\equiv11\bmod12\) they are \(11,10,9\). Thus
\[
                              a_C=p[t^{p+1}]A\in\mathbf Z_p^\times .
\]
Choose \(\varpi^{p+1}=p\). The preceding bounds imply the following reductions of entire series over the ramified integer ring:
\[
 A(\varpi X)\equiv1+a_C X^{p+1},\qquad
 B(\varpi X)/(\varpi X)\equiv1\pmod{\varpi}.                       \tag{4}
\]
The coefficient estimates give (4) in every degree, including beyond \(p^2\). The second series has integral inverse with constant 1. Both \(W_0(\varpi X)\) and \(F_C(\varpi X)\) reduce to their constants. Put
\[
 Q_{C,k}=\frac{p^k H_C((p+1)k)}{((p+1)k)!(6d)^{(p+1)k}} .
\]
Since \(\varpi^m=p^k\), formulas (3) and (4) show for every \(k\ge0\) that
\[
             Q_{C,k}\in\mathcal O_{\mathfrak p},\qquad
 Q_{C,k}\equiv H_C(0)\binom{m}{k}a_C^k\pmod p .                   \tag{5}
\]
The computation first takes place modulo \(\varpi\). Both sides of (5) lie in the original fixed number field of the marks and basis. Excluding its finitely many ramified primes, its completion is unramified at \(p\). Positive valuation there means divisibility by \(p\), proving the indicated precision.

## Factorials, carries, and the original signed function

The exact integer ratio
\[
 \frac{m!}{p^k(k!)^2}=\binom{m}{k}\frac{(pk)!}{p^k k!}
\]
has valuation \(v_p\binom{m}{k}\). The last quotient is the product of all units in each of \(k\) complete successive blocks of \(p\) integers and reduces to \((-1)^k\) by Wilson's theorem. Multiplying (5) by this ratio and by \((6d)^m\) gives the right hand side of (1) with \(-(6d)^{p+1}a_C\) in place of \(\kappa_C^2\). For \(R_0\) these two factors agree modulo \(p\) by \(k=1\) in [the two-slot reduction (1)](../notes/2026-12-08-the-supersingular-two-slot-reduction-of-the-actual-high-central-hecke-values.md), since \(H_{R_0}(0)\) is a unit away from finitely many primes. This determines the same factor for \(D\) without dividing by its zero central value: from the displayed hypergeometric product \(a_C\) scales with \(d^{-2(p+1)/3}\), so \(-(6d)^{p+1}a_C\) scales with \(d^{(p+1)/3}\); the explicit formula for \(\kappa_C^2\) has precisely this dependence. Thus (1) follows for both original curves.

In particular, if the addition of \(k\) and \(pk\) has no carries, Kummer's binomial valuation gives \(v_p\binom{m}{k}=0\), and (1) gives (2) and its general no-carry version by Legendre's factorial formula. This includes every \(1\le k<p\), in addition to all \(k=p^r\). With a carry, (3)–(5) still give the lower bound \(v_p(H_C(m)/(k!)^2)\ge v_p\binom{m}{k}\), and in fact at least one extra power of \(p\) whenever the right hand side of (5) vanishes modulo \(p\).

Write \(d_p=\operatorname{ord}_{\gamma-1}\mathscr L_D\), \(b_p=v_p([(\gamma-1)^{d_p}]\mathscr L_D)\), with the integral signed generator of the previous comparison. By that comparison, on the tower \(k=p^r\) equation (2) gives the exact absolute asymptotic
\[
 v_p H_D((p+1)p^r)=2(p^r-1)/(p-1)+(r+1)d_p+b_p \qquad(r\gg_p0).
\]
The same comparison gives for each no-carry \(k\) the bound
\[
 v_p H_D((p+1)k)\ \ge\ 2v_p(k!)+d_p(1+v_p k).
\]
Here the reference is nonzero by (1), with no appeal to complex nonvanishing at the individual \(k\). An infinite usual \(\Sha(D/\mathbf Q)[p^\infty]\) implies \(d_p\ge4\). If \(H_{R_0}(m)=0\) for a different \(k\), the common local regulator argument in that comparison gives \(H_D(m)=0\) as well: the reference signed function is a unit, so vanishing of its dual exponential forces the common basis evaluation to vanish. Consequently for *all* \(k\ge1\) the infinite usual group would imply
\[
                          v_p Q_{D,k}\ge 4(1+v_p k).
\]
Indeed (5) gives \(v_p Q_{R_0,k}\ge0\), and the ratio of the \(Q\)'s differs from the ratio of the primitive central values only by a unit. This includes indices with arbitrarily many base-\(p\) carries.

One can express the last consequence as vanishing modulo \(p^4\) of an entire angular projection on the scaled formal disk. Take the inverse of \(\mathfrak s_C(X)=B(\varpi X)/(\varpi A(\varpi X))\), a power series with integral coefficients and tangent 1. The analytic coordinate used above is \(s=\varpi\mathfrak s_C(X)/(6d)\). Define
\[
 \mathcal G_C(Z)=A(\varpi\mathfrak s_C^{-1}(Z))
                   F_C(\varpi\mathfrak s_C^{-1}(Z)).
\]
Averaging \(\mathcal G_C(\tau Z)\) over \(\tau^{p+1}=1\), with the factor \(1/(p+1)\), gives \(\sum_{k\ge0}Q_{C,k}Z^{(p+1)k}\). The constant for \(D\) is zero. Thus if its usual primary group is infinite, every coefficient of this full unramified series vanishes modulo \(p^4\); the coefficient indexed by \(k\) has the additional \(4v_p k\) gain just proved. This is a condition on the original marked family at each such prime. An upper bound for \(d_p\) on an infinite set of primes is still required.
