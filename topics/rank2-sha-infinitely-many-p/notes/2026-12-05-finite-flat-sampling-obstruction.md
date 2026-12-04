# Literal finite-flat sampling fails at the second digit

Astra-rank2-Sha-e3e96b8a-20261205, 2026-12-05 (Asia/Taipei).

This is an obstruction to the particular sampling proposal specified below. It does not exclude other comparisons and does not prove a new original Sha nonvanishing assertion.

## Exact derivative sequence

Work over an unramified ordinary CM split local ring \(\mathcal O\), with \(w=4\) or \(6\) and \(p=wh+1\). Use a branch of \(t=x^{-1/2}\) at the identity, with \(t([\zeta]Z)=\zeta t(Z)\), and \(D\) dual to the invariant differential. Choose its sign so that \(\omega=(1+O(t^w))dt\), hence the formal logarithm is exactly \(t+O(t^{w+1})\). Let the actual weight-\(-1\) source have initial term
\[
 S(t)=s_\rho t^\rho+\cdots,\qquad \rho=w-1+w j_0.
\]
The source for \(w=6\) is constructed in [R1136](../results/R1136-noncentral-hecke-values-force-superlinear-weighted-denominators.md). Exclude fixed denominator primes and primes dividing \(s_\rho c\), where \(c\ne0\) is fixed. Put
\[
 V=1+ct^w,\quad P(k)=D^{p-2}(SV^k)(O),\quad d=h-1-j_0\ge0 .
\]
Here \(V\) is rational on the curve and an integral unit on the connected formal \(p\)-torsion.

For forward difference \(\Delta\),
\[
 \Delta^aP(k)=D^{p-2}(S(V-1)^aV^k)(O).
\]
The order at zero gives the characteristic-zero identities
\[
 \Delta^{d+1}P=0,\qquad
 \Delta^dP=(p-2)!\,s_\rho c^d\in\mathcal O^\times.                \tag{1}
\]
Thus \(P\) is an integral Newton polynomial of exact degree \(d\).

## The finite-flat recurrence

Let \(E[\pi]\) be the connected degree-\(p\) CM kernel. Its formal division polynomial has tangent coefficient of valuation one, unit degree-\(p\) coefficient, and intermediate coefficients divisible by \(p\). Its Newton polygon gives valuation \(1/(p-1)\) for all \(p-1\) nonzero parameters. The \(\mu_w\)-orbits give exactly \(h\) distinct values \(y=ct^w\), each of valuation \(1/h\).

Their monic polynomial is Galois-invariant and therefore lies in \(\mathcal O[Y]\). Every nonleading coefficient has positive integral valuation and its constant coefficient has valuation exactly one. Hence
\[
 M(Y)=Y^h+pC(Y),\qquad C(0)\in\mathcal O^\times.                 \tag{2}
\]
On the finite-free algebra \(\mathcal A=\mathcal O[E[\pi]]\),
\[
                         S\,M(V-1)=0.                         \tag{3}
\]
This holds on all generic points: \(M\) vanishes at the nonidentity points and \(S(O)=0\). Torsion-freeness gives the integral identity. The rational functions are regular on this algebra, since their fixed prime-to-\(p\) poles do not meet the connected kernel.

Every integral functional \(\mathcal L:\mathcal A\to\mathcal O\) thus gives a sequence
\[
 T(k)=\mathcal L(SV^k),\qquad
                    \Delta^hT+pC(\Delta)T=0.                  \tag{4}
\]
Negative \(k\) are allowed because \(V\) is a unit. A functional modulo \(p^2\) lifts integrally by finite freeness, so it too satisfies (4) modulo \(p^2\).

## The unavoidable second digit

Suppose \(T=P\bmod p\) on \(h\) consecutive indices. Both satisfy \(\Delta^h=0\bmod p\). The leading and constant coefficients of this recurrence are units, so equality extends to every integer index. Set \(R=(P-T)/p\bmod p\). Equations (1) and (4) imply
\[
 \Delta^hR=C(\Delta)P,\quad
 \Delta^{h+d}R=C(0)\Delta^dP\ne0,\quad
 \Delta^{h+d+1}R=0.                                            \tag{5}
\]
As \(h+d<p\), \(R\) is a polynomial sequence of exact degree \(D_0=h+d\). To justify this without a characteristic-\(p\) integration assumption, integrate the right side in the binomial basis through degree \(h+d\). The remaining homogeneous recurrence has dimension \(h\); its binomial polynomials of degrees below \(h\) give a basis by their first \(h\) values. This proves the assertion on all two-sided indices.

Consequently \(R\) cannot vanish on \(h+d+1\) consecutive indices. A literal finite-flat functional cannot reproduce the true derivatives modulo \(p^2\) on such a window.

Moreover every contiguous \((D_0+1)\)-square Hankel block of \(R\) is nonsingular. Successive row and column differences give \(\Delta^{i+j}R(a)\), with a nonzero opposite diagonal and zeros beyond it. Every contiguous \(m\)-square subblock, for \(m\le D_0+1\), has rank at least
\[
                        \max(0,\,2m-D_0-1),
\]
by embedding it in that full block and deleting rows and columns. Larger blocks contain the full minor. Thus in the relevant windows with \(m-h\) proportional to \(m\), the required correction has rank proportional to \(m\).

None of these calculations changes if the original terminal value \(P(0)\) is divisible by \(p^4\). The obstruction uses the fixed highest difference in (1), not that one value. Any successful higher-precision trace comparison must account for its genuine differential or Frobenius corrections; a bounded-rank adjustment to this model cannot suffice on these windows.
