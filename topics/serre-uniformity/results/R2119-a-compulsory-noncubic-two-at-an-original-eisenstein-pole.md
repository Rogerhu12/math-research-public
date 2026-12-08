# A compulsory pole at which two is a noncube, from the original Eisenstein unit

Let $E/\mathbf Q$ be non-CM, let $J=A/H$ be its nonintegral invariant in lowest terms, and put $F_u=\mathbf Q(\sqrt{J(J-1728)})$. Suppose
$$
  F_u=M=\mathbf Q(\sqrt{-3}),\quad A\in\mathbf Z^3,\quad
  v_2J\ge6,\quad v_3(J-1728)=4.                                    \tag{1}
$$
The field condition itself puts $0<J<1728$. There is a true pole $q\mid H$ such that
$$
                   2\notin\mathbf F_q^{\times3},\qquad 3\nmid v_qH.   \tag{2}
$$
This existence holds as soon as $J$ is integral at two and three as in (1), without prescribing any one of its denominator primes. All its true poles split in $M$.

If $E$ has any genuine nonsplit-normalizer primes $>37$, take the product $P_-$ of **all their attained powers** at primes $p=2\bmod3$. The fields of these normalizers are arbitrary. Then
$$
 P_-=1\quad\text{or}\quad P_-=p,\quad
             p\mid A,\quad p=5\bmod9,\quad
             2p\in\mathbf F_r^{\times3}\ \ (r\mid H).                 \tag{3}
$$
In particular the surviving power can only be the first power, and there is at most one prime in these residue classes altogether. We shall use the actual global power in $F_u$ rather than a separate power at each $r$.

## 1. The primary generators at every actual pole

Choose either of the two roots $u+u^{-1}=2-J/432$. Then $u\in M$ and $\bar u=u^{-1}$. At each true pole $q$ the two roots have valuations $\pm v_qH$ and already lie in $\mathbf Q_q$: the equation for $u/(2-J/432)$ reduces to $X^2-X$ with simple roots when $v_qJ<0$ and $q\nmid6$. Thus $q$ splits in $M$, with a well-defined positive place for the chosen $u$. At two and three the trace is integral, hence $u$ is a unit. Here $v_3J=3$ follows by adding $1728$ to $J-1728$ in (1). The same unit statement holds at every other nonpole. Let $\mathcal O=\mathbf Z[\zeta_3]$ and use that its norm is Euclidean. For every positive prime ideal above a pole choose the unique generator $\pi_q\equiv1\bmod3\mathcal O$. Indeed $|\left(\mathcal O/3\right)^\times|=6$ and reduction of $\mu_6$ gives all six, since two different cube roots of unity have difference of valuation $1/2$ normalized at three and their negatives have opposite residues modulo the maximal ideal. Therefore
$$
                   u=\varepsilon\prod_{q\mid H}
                             (\pi_q/\bar\pi_q)^{v_qH},\qquad
                    \varepsilon\in\mu_6,\quad
                    \varepsilon=u\bmod3\mathcal O .                   \tag{4}
$$
The congruence uses the unit in the localized ring at three. Fractions of pole factors are units at both small places.

Now $v_2(J/432)\ge2$, so the trace of $u$ is even. Its reduction in $\mathbf F_4$ satisfies $X^2+1=(X+1)^2$, hence $u=1\bmod2$. At three, $(u+1)^2/u=4-J/432$ has valuation $4-3=1$. Since $u$ is a unit, $v_3(u+1)=1/2$. Its residue modulo the maximal ideal at three is $-1$, but its residue modulo $3\mathcal O$ differs from $-1$. Thus $\varepsilon=-\zeta_3$ or $-\zeta_3^2$. In particular the cubic component of the original unit is nontrivial.

Use the Eisenstein cubic residue symbol, with values identified in $\mu_3(\mathcal O)$, and take primary to mean congruent to one modulo three. Cubic reciprocity for distinct primary primes says $(\alpha/\pi)_3=(\pi/\alpha)_3$. For the rational inert primes $2$ and $p=2\bmod3$ one may use their negatives to be primary; changing a numerator by $-1$ is harmless since it is a cube. The local formula at an inert rational prime $\ell$ is reduction of the unit to the power $(\ell^2-1)/3$. These classical formulas are for the same global $\mu_3$; conjugating $\pi$ inverts $(\ell/\pi)_3$. See D. A. Cox, *Primes of the Form $x^2+ny^2$*, §4A, Theorem 4.12; the primary convention and these same reciprocity formulas are also stated in [R. Fernando, *Morehead-like restrictions on Fermat divisors*, §3](https://ravif.web.illinois.edu/fermat_divisors.pdf).

In (4), at $2$ the map $(\,\cdot\,/2)_3$ is the full reduction of $\mathbf F_4^\times$ into $\mu_3$ (exponent one). Thus
$$
             \prod_{q\mid H}(2/\pi_q)_3^{2v_qH}
                    =(u/\varepsilon\,/2)_3\ne1.                     \tag{5}
$$
The left side uses reciprocity, followed by conjugation in the denominator $\bar\pi_q$. Since $u=1\bmod2$ and $\varepsilon$ has nontrivial cubic component, its right side is nontrivial. At least one factor is nontrivial with $3\nmid v_qH$, proving (2). Reversing the initial root conjugates all symbols and preserves (2).

## 2. The remaining own coefficient and the residue at nine

Under (1) there are no small-place losses in the ordinary signed ideal class. Every pole valuation $v_qH$ is divisible by each attained layer in $P$ by the original Tate condition; this holds also for a product over different fields. Formula (4) and $\gcd(P,6)=1$ then exhibit $u$ as a global $P$-th power. Thus $m=P$ in [the simultaneous pole residue theorem](R2119-one-cubic-residue-at-every-original-pole-and-only-one-retained-minus-occurrence.md). By (2), that theorem leaves at most one $p=2\bmod3$, at its first layer, with $p\mid A$ and $(2p/\pi_q)_3=1$ for every pole $q$.

It remains to use this simultaneous condition, not just the single pole from (2). The retained $p$ is inert in $M$, prime to the denominator, and $p\mid A$. The trace $u+u^{-1}=2-J/432$ therefore implies $u=1\bmod p\mathcal O$ as above. Cubic reciprocity and conjugate inversion give a second exact equation,
$$
        \prod_{q\mid H}(p/\pi_q)_3^{2v_qH}
          =(u/\varepsilon\,/p)_3 .
$$
Multiply it by (5). As every individual $2p$ is a cube at every $q$, the product equals one. Write $\varepsilon=-\zeta_3^j$, $j=1$ or $2$. At $2$ and at $p$, the values from $u$ are one. The contribution from $\varepsilon^{-1}$ is $\zeta_3^{-j}$ at $2$ and $\zeta_3^{-j(p^2-1)/3}$ at $p$ (the latter exponent is even). It follows that
$$
              1+(p^2-1)/3=0\bmod3 .
$$
Thus $p^2=7\bmod9$, and the only residue with $p=2\bmod3$ is $p=5\bmod9$. This finishes (3). No assumption on inertness of $p$ in its Cartan quotient beyond the usual original setting has been substituted for inertness in the explicit field $M$.

## 3. A family in the original $J$-line

Take nonzero, coprime positive integers $X,Y$ of opposite parity with $3\nmid XY$. Put
$$
                   J=\frac{1728 X^6}{X^6+3Y^2}.
$$
The indicated fraction is reduced: its denominator is odd, prime to three and prime to $X$. Hence it is nonintegral, $0<J<1728$, and its numerator is $(12X^2)^3$. Its shifted value is $-5184Y^2/(X^6+3Y^2)$ and $J(J-1728)$ has squareclass $[-3]$. The valuations are $v_2J=6+6v_2X$, $v_3(J-1728)=4$. Thus all statements apply to **every** rational elliptic curve with any one of these nonintegral (hence non-CM) invariants.

If $X$ has no prime divisor $p>37$ congruent to $5\bmod9$, *every* residual representation at $p>37,\ p=2\bmod3$ is surjective. Otherwise, among all primes of that residue modulo three, the only possible failure is at a single once-occurring prime divisor of $X$ congruent to $5\bmod9$ and satisfying the pole tests in (3). The integers $X$ and $Y$ and their prime supports can grow. For example one can take $X$ a varying prime $1\bmod3$ and $Y$ any coprime even integer prime to three. This family does not assume that an exceptional prime exists. Its conclusion concerns surjectivity on the stated residue classes, without a prescribed denominator prime, a bounded prime support of $X$, or any assumed class-number property of a variable field.
