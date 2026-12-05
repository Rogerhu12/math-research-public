# R29 supplement: both full negative probes from a finite list of fixed one-variable germs

**Proved intermediate result.** 2026-12-05. All three slots of both original moments are retained at fourth-digit precision. This does not establish their horizontal nonvanishing.

For \(d=137,219\), use the original \(M_d(-k)\), \(e_{p,k}\), \(h_{5,d}\), \(m=p-1=4n\), and \(S_p\) of [R29 (7), (10), (11)](R29-fixed-hypergeometric-series-for-both-original-negative-moments.md). Retain \(X=-4t^4\) and the fixed series
\[
 B(X)=\sum_{\ell\ge0}\frac{(1/2)_\ell}{\ell!(4\ell+1)}X^\ell,\quad
 H(X)=-\sum_{\ell\ge1}\frac{(1/4)_\ell}{4\ell(3/4)_\ell}X^\ell,\quad
 L(X)=\log B(X),\quad G_{k,d}(X)= B_k F_{k,d}(X)/h_{5,d}.
\]
Here \(B_k=4X\partial_X+k\); \(G_{1,d}\) is the full normalized rational Robert source, and \(G_{2,d}\) includes its first primitive, as in R27 (1). Both have rational coefficients and zero constant. Then for all sufficiently large ordinary \(p\) and both \(k=1,2\), put \(e_i=i+k/m\). The following congruence uses *untruncated* fixed germs in every extraction:
\[
\begin{split}
 \frac{M_d(-k)}{e_{p,k}h_{5,d}}\equiv
 \sum_{i=1}^3 \frac{(-S_p)^i}{im+k}\binom{3+k/m}{3-i}
     \sum_{\substack{a,b\ge0\\a+b\le3}}
      \frac{(kp/m)^a (p e_i)^b}{a!\,b!}
       [X^{in}]\big(G_{k,d}\,B^{i-k} L^a H^b\big)
                     \pmod {p^4}.                                      \tag{1}
\end{split}
\]
Only the three prime-dependent coefficient indices and the displayed rational scalars vary. The one occurrence of a negative power \(B^{-1}\) is at \(i=1,\ k=2\). The resonant divisor \(ip\) at \(i=k\) is retained. Individual coefficients of the fixed germs may have a denominator divisible by \(p\); all uses of (1) are with the displayed factors.

### Removing the cutoff exactly before estimating

Use the full polynomials \(P_\pi=X^n+\pi A_\pi\), \(Q_\pi=X^nP_\pi(1/X)\), and define formal series
\[
 E=P_\pi/\pi=A_\pi+X^n/\pi,\quad C=B\exp(pH),\quad
 D=B(\Phi_\pi)\exp(H(\Phi_\pi)),\quad \Phi_\pi=X(P_\pi/Q_\pi)^4 .
\]
All four series \(A_\pi,E,C,D\) have constant one and \(E=C/D\) by the formal identity preceding R29 (9). Start with the three original terms of R27 (5) and write \(A_\pi=E-X^n/\pi\). In its \(j\)-th term the binomial expansion of \(A_\pi^{j+k/m}\) needs at most \(j-1\) factors \(X^n/\pi\), since the source \(G_{k,d}\) has zero constant. This is an exact formal coefficient identity. Set \(i=j-s\) when \(s\) such factors were chosen. The resulting coefficient of \((- \pi)^i[X^{in}] E^{e_i}G_{k,d}\) is
\[
 \sum_{s=0}^{3-i}\frac{\binom{i+s+k/m}{s}}{(i+s)m+k}
   =\frac1{im+k}\sum_{s=0}^{3-i}\binom{i+s+k/m-1}{s}
   =\frac1{im+k}\binom{3+k/m}{3-i}.                                  \tag{2}
\]
Both equalities hold in characteristic zero, including \(i=k\).

### The error when \(E\) is replaced by \(C\)

Work in the ring truncated after degree \(3n<p\), and give \(X^\ell c\) weight \(v_p(c)+\ell/n\), with \(v_p(\pi)=1\). A lower bound on all term weights is preserved by addition, and bounds add under multiplication. Here \(E\) and \(E-1\) have nonnegative weight since \(A_\pi\) is integral and \(X^n/\pi\) has weight zero. For \(e\in\mathbf Z_p\), \(E^e\) has nonnegative weight by the ordinary formal binomial series; the input \(E-1\) has zero constant. The denominator \(Q_\pi\) is a unit with integral inverse. Every term of \(P_\pi\) has weight at least one. Consequently \(\Phi_\pi\) has weight at least \(4+1/n\).

Every \(H_\ell\) through \(\ell=3n\) is \(p\)-integral. Indeed a denominator factor \(4j-1\) divisible by \(p=4n+1\) occurs first at \(4j-1=3p\), or \(j=3n+1\). Also \(3n<p\). For \(B\) the sole possible loss in this range is the single factor \(p\) at \(\ell=n\), from \(4\ell+1\). In particular \(B\) has nonnegative weight. The coefficients of \(B(Y)\exp H(Y)\) through degree \(3n\) are integral for degrees below \(n\) and of valuation at least \(-1\) thereafter; the possible exponential denominators are units. After composition with \(\Phi_\pi\), every nonconstant term of \(D\) has weight \(\ge4+1/n\), for large \(n\). Hence \(D^{e_i}-1\) has this lower bound as well. The source \(G_{k,d}\) is integral through \(3n\) by R27 and has positive order. Thus \(E^{e_i}(D^{e_i}-1)G_{k,d}\) has weight at least \(4+2/n\). At index \(in\) its coefficient has integral valuation at least \(5-i\), also for \(i=3\). Multiplying by \(\pi^i\) and dividing by \(im+k\), with at most one lost digit, bounds the change by \(p^4\). The binomial coefficient in (2) has unit denominator. This justifies \(E^{e_i}\to C^{e_i}\) simultaneously in all the merged terms. In particular, the exceptional \(B_n\) has been accounted for before any reduction.

### Reducing to the fixed germs

We have, coefficientwise in characteristic zero,
\[
 C^{e_i}=B^{i-k}\exp\bigl((kp/m)L+p e_i H\bigr).
\]
The exponent inside the last exponential has zero constant and weight at least one: \(H\) is integral in the required range and \(L\) has nonnegative weight there by the expansion of \(\log B\), since all its contributing denominators are \(<p\). Both \(B^{i-k}\) and its possible inverse have nonnegative weight by formal binomial expansion in \(B-1\). The terms of total exponential degree at least four therefore have weight \(\ge4\). Multiplication by \(G_{k,d}\) increases this to \(\ge4+1/n\); all their factorial denominators that can enter degree \(3n\) are units. At index \(in\) the discarded contribution again has valuation at least \(5-i\) before applying (2). This leaves exactly the ten monomials indexed by \(a+b\le3\) in (1).

Finally \([X^{in}]C^{e_i}G_{k,d}\), and the coefficient after the exponential truncation, each has valuation \(\ge1-i\) by the same nonnegative weight and the positive order of \(G_{k,d}\). As \(S_p-\pi\in\pi^5\) and both numbers have valuation one, \(S_p^i-\pi^i\) has valuation at least \(5+i-1\). Thus replacing \(\pi\) in (2) loses no precision in (1), even with the resonant denominator. This proves the congruence for both signed original markings without any assumption on their valuations.

For \(k=1\), vanishing in (1) modulo \(p^4\) is equivalent to the native CLS fourth divisibility; an infinite usual primary group forces the two \(k\)'s for its row to vanish modulo \(p^4\). The inputs in (1) retain \(L=\log B\), and the third-degree terms include its square and cube. Neither their marked cancellations nor a changed rank for a fixed determinant is implied by eliminating the moving cutoff.


In particular the fixed list includes a reciprocal of the elliptic logarithm and its logarithm. No D-finiteness, algebraic diagonal description, or new global Padé height budget follows merely from the finite list in (1).
