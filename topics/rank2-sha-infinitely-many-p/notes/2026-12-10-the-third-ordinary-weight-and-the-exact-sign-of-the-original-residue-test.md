# The third ordinary weight and the exact sign of the original residue test

Keep the fixed degree-ninety section \(U\) for \(E_{225}:y^2=x^3+225\), the series \(D,V,H,L,C\), and all markings in [the two-weight test](2026-12-10-two-ordinary-taylor-coefficients-of-the-native-unary-section-and-a-test-with-denominators-prime-to-the-study-prime.md). In particular
\[
 p=6k+1,\quad r=p-1,\quad
 D=(1+t)^{-1/2}=\sum d_jt^j,\quad
 V=\sum_{j\ge0}\frac{d_j}{6j+1}t^j,\quad
 C=P L^{90}D,\quad C_0=0.
\]
We exclude the same fixed finite set of primes as that source. Put \(d=d_k\), \(V_0=V-dt^k/p\), and
\[
 \ell=[t^k]C\log V_0,\qquad
 A_2=[t^{2k}]CV_0,\qquad
 x=C_k/p-\ell\pmod p,\qquad y=A_2-d\ell\pmod p.                 \tag{1}
\]
Here \(C_k\in p\mathbf Z_{(p)}\), as already proved by the original first positive-weight interpolation. All quantities other than the displayed divided coefficient are calculated in the residue field. The two-weight result proved that \(y\ne0\) is sufficient for the finiteness of the entire usual \(p\)-primary group. On its fixed completely split Chebotarev set, it obtained
\[
                         (y+dx)^2=4d^2x^2.                        \tag{2}
\]
The third positive weight removes the two possible signs in that calculation:
\[
                             y=dx.                              \tag{3}
\]
This is an exact refinement of that finite test. It does not establish that the test is nonzero at infinitely many primes.

## The third coefficient, with its actual exponent

Define the integral coefficient
\[
                         g_3=p[z^{3r}]U.
\]
The factorial \((3r)!\) has valuation two. The rank-two lower bound for the bounded primitive Katz series therefore gives this integrality, just as in (6) of the two-weight source.

The series \(C\) and \(V_0\) are integral through degree \(3k<p\). For \(H=-\sum d_jt^j/(6j-1)\), none of the denominators \(6j-1\), \(1\le j\le3k\), is divisible by \(p\): a possible multiple would have coefficient \(5\bmod6\), and \(5p>18k-1\). The differential equation \(6tL'/L=DH-1\) gives the integrality of \(L\) in these degrees by recursion, with divisors \(6j\) that are units. For \(V\), the only singular term in this range is the one removed from \(V_0\).

The residue change from the physical additive coordinate is
\[
 [z^{6i}]U=[t^i]CV^{-(6i+1)}.
\]
At \(i=3k\) its exponent is \(2-3p\). The resulting exact expansion, using \(C_0=0\), is
\[
\begin{split}
g_3={}&p[t^{3k}]CV_0^{\,2-3p}
 +(2-3p)d[t^{2k}]CV_0^{\,1-3p}\\
 &+\frac{d^2}{p}\binom{2-3p}{2}[t^k]CV_0^{-3p}.                   \tag{4}
\end{split}
\]
The term using three deleted monomials has coefficient \(C_0\) and is zero. The first term in (4) is zero modulo \(p\). Since \(2k<p\), the second term reduces to \(2dA_2\). In the last term one must retain one more digit:
\[
 \binom{2-3p}{2}=1-\frac92p+\frac92p^2,\qquad
 [t^k]CV_0^{-3p}\equiv C_k-3p\ell\pmod {p^2}.
\]
The factor \(C_k\in p\mathbf Z_{(p)}\) makes the term \(-9C_k/2\) disappear modulo \(p\). Thus
\[
             g_3=d^2(C_k/p-3\ell)+2dA_2
                         =d(dx+2y)\pmod p.                       \tag{5}
\]

For clarity, at a general weight \(hr\) the residue exponent is \(h-1-hp\). It is \(1-hp\) only when \(h=2\). This distinction is essential: replacing it by \(1-hp\) at the fourth weight would incorrectly produce an independent coefficient of \(C/V^2\). No such fourth-weight identification is used here.

## Comparison with the first marked weight

Use the fixed splitting set from the two-weight source, containing the field of its fixed primitive normalization constants and a sixth root of \(225\). In its marked convention
\[
 \overline{\Omega}_p^{\,p-1}=d^{-1},\qquad d\ne0.
\]
This identity is obtained from the degree-\(p\) term of the strict formal-group isomorphism; the individual Igusa period is not set equal to a rational number. All original Euler factors at the first and third positive weights are one modulo \(p\).

Let \(\mathcal A(T)\) be the bounded integral Katz series in that source, and \(v\) its marked positive-weight argument, with \(v_p(v-1)=1\). Since \(\mathcal A(T)\in (T)^2\),
\[
 \mathcal A(v^3-1)/p^2\equiv
                   9\mathcal A(v-1)/p^2\pmod p.                  \tag{6}
\]
No nonzero leading coefficient is assumed in this congruence.

The normalized factorials in the interpolation satisfy
\[
                 r!\equiv-1,\qquad (3r)!/p^2\equiv-1\pmod p.
\]
For the second identity, the multiples \(p,2p\) contribute \(2\) after division by \(p^2\). The other factors consist of two complete nonzero residue blocks and a block ending at \(p-3\). Wilson's theorem gives \(2(p-3)!\equiv-1\pmod p\).

Consequently the first normalized Hermite coefficient is \(-x\), the third is \(-g_3\), and the period ratio is \(d^{-4}\). The fixed remaining constants in the primitive formula have ratio one on this splitting set. Applying the complete interpolation to (6) gives
\[
                              g_3^2=9d^4x^2.                    \tag{7}
\]
Together with (5), this is
\[
                           (dx+2y)^2=9d^2x^2.                   \tag{8}
\]

Equations (2) and (8) prove (3) without choosing square roots. If \(x=0\), (2) gives \(y=0\). Otherwise (2) gives \(y=dx\) or \(y=-3dx\). The latter would change (8) into \(25=9\) in the residue field, which is impossible for \(p>3\). Equivalently one can subtract the two quadratic equations to obtain \(dx(y-dx)=0\).

One further consequence, still on the same fixed splitting set, is the concrete two-block congruence
\[
                       [t^{2k}]CV_0
                                 \equiv d_k C_k/p\pmod p.        \tag{9}
\]
It follows from (1) and (3), since the logarithmic terms cancel. The native first derivative is still tested by \(x=C_k/p-\ell=y/d_k\); equation (9) does not permit discarding \(\ell\) from that derivative. In particular the third weight supplies sign coherence for the original test, not a new independent first-coordinate section or an infinite-prime nonvanishing theorem.
