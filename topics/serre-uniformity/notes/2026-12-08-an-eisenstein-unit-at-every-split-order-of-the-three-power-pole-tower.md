# An Eisenstein unit at every split primitive order of the original three-power tower

Let \(p>37\) be an exceptional prime of the original negative-square-pole curve
\[
 C:y^2=x^3-3S^2x+2DS^2,\qquad S=u^2-v^2,\quad D=u^2+v^2 .
\]
The distinct positive endpoints are coprime and prime to \(6p\). Here \(p\equiv2\bmod3\) and \(r\equiv\chi_{-3}(r)\bmod p\) at each original pole \(r\mid uv\). Suppose the endpoint powers are actual equalities
\[
 u=a^{\,2^k3^s p^h},\qquad v=b^{\,2^k3^s p^h},
 \qquad k\ge0,\ s,h\ge1 .
\]
Call a prime \(q\nmid6p\) active if \(q\mid S\) and \(3\nmid v_q(S)\).

**Theorem.** If one prime divisor \(r\) of either \(a\) or \(b\) is different from both \(1\) and \(-1\bmod9\), each of the \((k+2)sh\) orders
\[
                  2^j3^i p^t,\qquad 0\le j\le k+1,\quad
                         1\le i\le s,\quad1\le t\le h             \tag{1}
\]
occurs as \(\operatorname{ord}_q(a/b)\) at a distinct active prime \(q\). Every such \(q\) splits in \(M=\mathbf Q(\sqrt{-3})\), and \(q\ge2^j3^ip^t+1\). The conclusion applies when both bottom roots are cubes in \(\mathbf Q_3\), provided one of their constituent primes meets the condition. It also applies when all pole primes are inert in \(M\) and at least one is \(2\) or \(5\bmod9\).

There is an unconditional statement about the exact common three-power of the valuations. For each pole \(r\mid ab\) let \(f_r=1\) if \(r\equiv1\bmod3\) and \(f_r=2\) otherwise. Put
\[
                  d_0=\min_{r\mid ab}v_3(r^{f_r}-1).
\]
At each order in (1) some \(q\) satisfies \(3^{d_0}\nmid v_q(S)\). The set of poles is nonempty because \(a,b\) are distinct. The bound is independent of the two level indices and counts an active prime when \(d_0=1\).

## A cubic factor in the Eisenstein integers

Write \(\omega=\zeta_3\), so \(\mathcal O_M=\mathbf Z[\omega]\) is Euclidean for the norm. For \(j_0=0,\ldots,k\) and fixed \(i,t\) put
\[
 m=2^{j_0}3^{i-1}p^{t-1},\qquad X=a^m,\qquad Y=\sigma b^m,\qquad \sigma=\pm1.
\]
Both signs leave \(X,Y\) odd. Since \((\omega^2)^p=\omega\), the element
\[
        \alpha=\frac{X^p-\omega Y^p}{X-\omega^2Y}
\]
is integral. Its norm is the positive integer
\[
        N\alpha=
        \frac{X^{2p}+X^pY^p+Y^{2p}}{X^2+XY+Y^2}
        =\Phi_{3p}(X,Y).                                        \tag{2}
\]
Neither 2 nor 3 divides (2). At 2 the numerator and denominator are odd. Modulo 3 the polynomial \(\Phi_{3p}(z,1)\) reduces to \(\Phi_p(z,1)^2\), which is nonzero on \(\mathbf F_3^\times\) for \(p>3\). Modulo \(p\) it reduces to \(\Phi_3(z,1)^{p-1}\), which has no zero in \(\mathbf F_p\) because \(p\equiv2\bmod3\). The integers \(X,Y\) are units at each of these primes. A prime dividing \(XY\) is absent by the constant and leading coefficients of the homogeneous polynomial.

For any rational prime \(q\) dividing (2), \(X/Y\) has exact multiplicative order \(3p\) modulo \(q\). In particular \(q\equiv1\bmod3p\). The two roots of \(Z^2+Z+1\) in \(\mathbf F_q\) are distinct. Exactly one of them equals \((X/Y)^p\), and \(X/Y\) itself has order greater than three. Consequently precisely one of the two primes of \(M\) over \(q\) divides \(\alpha\), its exponent equals \(v_q(N\alpha)\), and \((\alpha),(\bar\alpha)\) are coprime.

Suppose every exponent in (2) is divisible by \(3^d\), for some \(d\ge1\). Unique factorization gives \(\alpha=\eta\gamma^{3^d}\) with \(\eta\in\mu_6\) and \(\gamma\in\mathcal O_M\). The residue field at 2 is \(\mathbf F_4\); all its nonzero cubes equal one. Directly from the original odd marks,
\[
       \alpha\bmod2=\frac{1-\omega}{1-\omega^2}=-\omega\bmod2,
       \qquad \eta=\pm\omega .
\]
It follows in \(M^\times\) that
\[
         \beta=\frac{\alpha}{\omega^2\bar\alpha}
               =(\gamma/\bar\gamma)^{3^d}.                       \tag{3}
\]
At any prime above an original pole \(r\mid Y\), one has \(\alpha\equiv X^{p-1}\) and hence \(\alpha/\bar\alpha=1\bmod r\). At \(r\mid X\), the value is \(\alpha\equiv\omega^2Y^{p-1}\), so \(\alpha/\bar\alpha=\omega\bmod r\). All denominators are units, including those of \(\gamma/\bar\gamma\). Thus at **either** endpoint the reduction of (3) is a nontrivial cube root of unity. A cyclic group of order \(r^{f_r}-1\) can contain this element in its \(3^d\)-power subgroup only if
\[
                           3^{d+1}\mid r^{f_r}-1                  \tag{4}
\]
for every \(r\mid ab\). With \(d=d_0\) this is impossible. For \(d=1\), condition (4) is exactly \(r\equiv\pm1\bmod9\). This identifies the obstruction before any estimate for the sizes or number of poles.

For \(\sigma=-1\), the order \(3p\) of \(X/Y\) gives order \(6p\) of \((a/b)^m\), hence order exactly \(2^{j_0+1}3^i p^t\) of \(a/b\). For \(\sigma=1\), taking \(j_0=0\) gives order \(3^i p^t\). This uses the elementary formula for the order of a power and the fact that \(m\) has no other prime factors. The lifting-the-exponent lemma gives \(v_q(\Phi_{3p}(X,Y))=v_q(S)\): the vanishing primitive factor is simple modulo \(q\), no lower order factor vanishes there, and going up to the integer exponent \(2^{k+1}3^s p^h\) adds only factors \(2,3,p\), all prime to \(q\). Distinct orders require different \(q\). This proves both statements, including when \(a=1\) or \(b=1\). For a larger common exponent having an additional prime divisor one must account separately for its possible contribution to the top valuation.

## A second test when all pole primes are \(1\) or \(-1\bmod9\)

Suppose \(p\equiv5\bmod12\), and fix \(0\le j_0\le k\). Let \(r\ge5\) divide \(a^{2^{j_0+1}}+b^{2^{j_0+1}}\). Then \(r\nmid3pab\): modulo \(p\) the endpoint ratio is \(1\) or \(-1\), hence its indicated even power cannot be \(-1\). For all the choices of \(i,t,\sigma\) above, \(z=X/Y\bmod r\) is a fourth root of unity of exact order four. Work at a chosen place of \(M\) above \(r\). As \(z^p=z\), formula (3) reduces to
\[
      \beta=\left(\frac{z-\omega}{\omega z-1}\right)^2
            =\big(2+\sqrt3\big)^{\pm2}.                          \tag{5}
\]
Indeed \(\sqrt3=z(\omega-\omega^2)\) is one square root of 3, and the fraction is one of \(-2+\sqrt3,-2-\sqrt3\), which are inverse. Changing \(z\) or the prime of \(M\) inverts the unit or leaves its class unchanged. Every denominator in (5) is nonzero by the different orders.

If \(2+\sqrt3\) in this residue field is a noncube, both factors at every \(i,t\) tested by this \(j_0\) must be active. For \(j_0=0\) this gives both orders \(3^i p^t,2\cdot3^i p^t\) for all \(i,t\). For \(j_0>0\) the negative sign always gives the new precise order \(2^{j_0+1}3^ip^t\). An analogous test applies to divisibility of all valuations by \(3^d\), by asking whether this unit is a \(3^d\)-th power. This criterion is at a divisor of the indicated sum of two squares and allows arbitrary support at the poles. For \(p\equiv11\bmod12\) one has \(z^p=-z\) and the same expression for \(\beta\) reduces to one.

The tests in this note concern the genuine orders carrying the factor \(3^i\). The two orders \(p^t,2p^t\) without that factor are covered separately by [the two original cyclotomic norms](../results/R2114-two-homogeneous-cyclotomic-norms-and-the-first-active-layer.md) and [the split-pole cubic residue criteria](2026-12-08-cubic-residues-at-a-pole-and-primitive-split-factors-of-the-original-common-power.md).
