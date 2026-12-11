# The large odd Pell index on the original curve at every prime one modulo four

**Theorem (proved).** Let $p\equiv1\bmod4$ be a sufficiently large actual nonsplit-normalizer prime, $J=A/B^p$ the reduced invariant of the original non-CM curve, $H=h(J)$ and $k=(p^2-1)/24$. There are rational functions $t,v$ on $X^+=X_{\rm ns}^+(p)$ satisfying
$$
 \mathbf Q(X^+)=\mathbf Q(j,t)=\mathbf Q(j,v),\qquad
                      t^2-pv^2=4p .
$$
At the actual point there are integers $X,Y$ such that
$$
         t=pX/B^k,\quad v=Y/B^k,\quad
         pX^2=Y^2+4B^{2k},\quad (XY,B)=1,\quad
                             (pX)^p\equiv A^k\bmod B,                   \tag{1}
$$
with a fixed choice of sign for $t$. Every odd prime divisor of $X$ is $1\bmod4$. Furthermore
$$
                  h(t)=\frac{k}{p}H+O(p\log p).
$$
If $J$ is integral, the point determines an odd integer $n>0$ for the fundamental unit $\varepsilon>1$ of $\mathbf Q(\sqrt p)$ with regulator $R=\log\varepsilon$. We have
$$
 \begin{split}
      \sqrt p\,|X|&=\varepsilon^n+\varepsilon^{-n},\qquad
             |Y|=\varepsilon^n-\varepsilon^{-n},\\
      nR&=\frac{k}{p}H-\tfrac12\log p+O\big(p e^{-H/p}\big),\\
      \frac{\sqrt p\,H}{\log p}&\ll n\ll\frac{pH}{\log p}.
 \end{split}                                                             \tag{2}
$$
In particular the index is $\gg p^{3/2}/\log p$ even at the smallest allowed heights. Its $p$-part is given exactly below. The Pell field in (2) is independent of the actual Cartan field.

## 1. A unit with negative norm

Use the line product $r$ in §1 of [the oriented norm calculation](R2119-an-element-of-norm-minus-p-in-the-real-quadratic-field-of-the-actual-cartan-twist.md), with exponents $(-1)^j$ on $z^j$, $0\le j\le p$, and the same full-level lifts. The modularity, change-of-lift and scalar formulas there are unchanged. The multiplication generator still sends $r$ to $-r^{-1}$. The sign under field conjugation is now $(-1)^{p(p-1)/2}=+1$, and the determinant $-1$ of this involution is a square. It follows that $r$ belongs to $T(X^+)$ for $T=\mathbf Q(\sqrt p)$, with its nontrivial constant conjugate equal to $-r^{-1}$. Thus
$$
                  t=\sqrt p(r+r^{-1}),\qquad v=r-r^{-1}
$$
are both rational and satisfy the asserted conic. The same sign change of both functions is allowed.

The full-level cusp orders of $r$ are $\pm k$ by §2 of the norm calculation. A noncuspidal actual value therefore has orders $\pm k v_q(B)$ at each pole, forcing splitting in $T$ by the norm, and is a unit at every other finite prime, including the unique one over $p$ by norm $-1$. In particular $B^k r$ is integral, and
$$
                 B^k r=(Y+\sqrt p X)/2
$$
with $X,Y$ rational integers by the integral basis. The prime ideals above the odd primes of $B$ occur on just one side in the ideal of $B^k r$. This gives (1) except its last congruence by taking norm and trace and using $q\nmid p$ at all these primes. Every odd prime dividing $X$ then sees $-1$ as a square, since it divides neither $B$ nor $Y$.

## 2. Separation at the cusps and heights

The local calculation of [the rational conic, §§2–3](R2119-a-rational-conic-pullback-and-a-trace-separating-every-geometric-sheet-at-the-first-correction.md) works here with $\sqrt p$ in place of $\sqrt{-p}$, since the exceptional line constant squares to $p$. In detail after inverting $r$ where necessary to make its order positive the relative first coefficient of $t$ is again
$$
                         D_f=\sum_{b\bmod p}(f(b)/p)\zeta_p^b
$$
in the full-level parameter $w=e^{2\pi i\tau/p}$. For $v$ inversion may change an overall sign, but the same relative coefficient remains since the second term has relative order $2k$. These coefficients distinguish all monic irreducible quadratics and thus the sheets of $j$, giving both field assertions. The leading coefficient of $t$ is a sign times a $p$-th root of unity. As before the cusps are conjugate, and choosing the common sign of $t^p/j^k$ there to be positive yields the last congruence of (1) at every pole.

The absolute-value identity (4) of [the uniform height calculation](R2119-a-uniform-height-for-the-oriented-trace-and-the-actual-regulator-at-integral-points.md) holds without change: the line exponents are the quadratic character of a monic irreducible quadratic, and the exceptional constant has modulus $\sqrt p$. Its estimates (5)–(6) therefore give $\log^+|t|=(k/p)\log^+|J|+O(p\log p)$ and the finite part is $k\log B$. For integral $J$ the larger of $|r|,|r|^{-1}$ has logarithm $(k/p)H-\tfrac12\log p+O(p e^{-H/p})$ since $H\gg p$. The original $r$ is a unit of norm $-1$, so the fundamental unit has norm $-1$ and the larger absolute value equals $\varepsilon^n$ with $n$ odd. This gives the first two lines of (2).

The real quadratic class number formula and the elementary bound $L(1,\chi_p)\ll\log p$ give $R\ll\sqrt p\log p$ (split the series at $p$ and use the bound $p$ on character partial sums thereafter). Conversely $\varepsilon+\varepsilon^{-1}$ is a positive integer multiple of $\sqrt p$ by norm $-1$, so $R\gg\log p$. These prove the last line of (2).

Write $\varepsilon=(u+w_0\sqrt p)/2$ in the integral basis. At the prime over $p$, normalized by $v_{\mathfrak p}(p)=2$, the identity $\varepsilon^2+1=\sqrt p\,w_0\varepsilon$ gives depth $1+2v_p(w_0)$. Since $n$ is odd, the depth of $\varepsilon^{2n}+1$ is larger by exactly $2v_p(n)$ by the binomial theorem. Using (2) thus gives
$$
                          v_p(X)=v_p(w_0)+v_p(n).
$$
This does not assume a nonvanishing conjecture about the fundamental unit.

The lower bound on the index only helps if the same very large power can be obstructed on the original marked curve. The Pell conic on its own has solutions with arbitrarily large odd index.
