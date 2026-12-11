# Simultaneous lower bounds for the two coordinates of the short Eisenstein factor

Use the actual odd-line hypotheses of [the large oriented cube](R2119-a-large-cube-in-the-eisenstein-order-of-conductor-p-with-both-small-residue-classes-prescribed.md), with $M=\mathbf Q(\omega)$, $\mathcal O=\mathbf Z[\omega]$, $H=\log|J|$ and $J=6912c^3(1-c^3)$. Take either the oriented factorization there or its reduction by removing every possible cube from the shorter factor:
$$
                    c-\omega=\eta\xi^3,\qquad \eta,\xi\in\mathcal O.
$$
Thus in the second case all prime ideal valuations of $\eta$ are $0,1,2$. We use the complex absolute value.

**Theorem.** For arbitrary nonzero $a,b\in\mathcal O$ write $A=|\eta|\max(|a|,|b|)^3$. Then
$$
 |\eta a^3-\bar\eta b^3|
             \gg A^{1/4}\exp\left(-C\frac{\log^2(2A)}H\right)         \tag{1}
$$
with absolute $C$. In particular for $\max(|a|,|b|)\le\exp(H/p)$ the right side may be replaced by a constant times $A^{1/4-C'/p}$. For either short factor $\eta=u+v\omega$,
$$
              \min\{|v|,\ |2u-v|\}\gg |\eta|^{1/4-C'/p}
                                     \gg p^{1/4}/(\log p)^{3/8}.    \tag{2}
$$
In (1) no condition on the prime divisors of $a,b$ is needed.

## 1. Two consecutive approximations

Here is a construction over the rational numbers. Put $s=1/3$ and, for $n\ge0$, set
$$
       P_n(z)=9^n\sum_{k=0}^n\binom{n+s}{k}\binom{2n-k}{n}(-z)^k,
       \qquad Q_n(z)=P_n(z)\big|_{s\mapsto-s}.
$$
Both have integer coefficients. For primes other than three the first binomials are integral by approximating their upper arguments by nonnegative integers locally. At three their denominator exponents are at most $k+v_3(k!)\le2n$. In absolute value the coefficients are at most $C_0^{n+1}$ for an absolute constant by bounding the first binomial by $\binom{n+1}{k}$.

For the branch with value one at the origin,
$$
             Q_n(z)(1-z)^s-P_n(z)
                    \text{ has order exactly }2n+1 .               \tag{3}
$$
Indeed, up to the factor $9^n(-1)^r$, the coefficient of degree $r$ in the first product is
$$
    \sum_{k=0}^{\min(n,r)} \binom{n-s}{k}\binom{2n-k}{n}\binom{s}{r-k}.
$$
For $r\le2n$ extend the sum through $r$, since the additional middle binomials vanish. The extended sum is
$$
 \begin{aligned}
  [x^ny^r](1+x)^{n+s}(1+x+y)^{n-s}(1+y)^s
    &=\sum_{i=0}^n\binom{n+s}{n-i}\binom{n-s}{i}\binom{n-i}{r}.
 \end{aligned}
$$
For $r>n$ this is zero. For $r\le n$ combining the first and third binomials and using Vandermonde's identity gives $\binom{n+s}{r}\binom{2n-r}{n}$. At $r=2n+1$ the extended sum is still zero but the extension adds exactly one nonzero term $\binom{n-s}{2n+1}\binom{-1}{n}$. This proves (3).

In particular $P_nQ_{n+1}-P_{n+1}Q_n$ is a nonzero constant times $z^{2n+1}$ by its degree and (3), since $Q_{n+1}(0)\ne0$. On $|z|\le1/4$ the error in (3) is bounded by $C_1^{n+1}|z|^{2n+1}$ by the coefficient bound and the maximum principle on the circle of radius $1/2$ after division by $z^{2n+1}$.

## 2. An integral lower bound

Write $X=|\xi|$, $Y=\max(|a|,|b|)$ and $B=|\eta a^3-\bar\eta b^3|$. By [the split-support theorem](R2119-a-quadratic-lower-bound-up-to-logarithms-on-the-split-part-of-the-odd-cubic-unit-line.md), the product of primes $q\ne3$ with $3\nmid v_q(c^2+c+1)$ is $\gg p^2/\log^3 p$. These are split and occur on one side only of $c-\omega,c-\omega^2$. Thus $\eta/\bar\eta$ is not a cube, $B\ge1$, and $|\eta|\gg p/(\log p)^{3/2}$ for both choices. Also
$$
                     \log|\eta|\ll H/p,\qquad \log X\asymp H        \tag{4}
$$
by the oriented factorization, unchanged as bounds on removing further cubes.

We can take $B<A/8$, as otherwise (1) is immediate. Hence $|a|\asymp |b|$ and $z=1-\bar\eta b^3/(\eta a^3)$ has $0<|z|<1/4$. Put $f=(1-z)^{1/3}$ with the branch of (3). From $\eta\xi^3-\bar\eta\bar\xi^3=\omega^2-\omega$ we obtain
$$
    \left|\left(\frac{b\xi}{a\bar\xi}\right)^3-f^3\right|
                              \ll\frac1{|\eta|X^3}.
$$
As $|f|$ is bounded below, the three roots are separated by an absolute constant. For some $\zeta\in\mu_3$,
$$
                 \left|\frac{\zeta b\xi}{a\bar\xi}-f\right|
                                      \ll\frac1{|\eta|X^3}.
$$
Multiply $P_n(z),Q_n(z)$ by $(\eta a^3)^n$ to obtain $P'_n,Q'_n\in\mathcal O$. Then
$$
                 T_n=Q'_n\,\zeta b\xi-P'_n\,a\bar\xi\in\mathcal O.
$$
At least one of $T_n,T_{n+1}$ is nonzero by the determinant in §1, so their maximum absolute value is at least one. For an absolute $C_2\ge2$, (3) and the error bound give
$$
         |T_n|\le C_2Y\left(\frac{U^n}{|\eta|X^2}+XV^{-n}\right),
         \qquad U=C_2A,\quad V=A/(C_2B^2).                         \tag{5}
$$
Here one uses $|\eta a^3|\asymp A$ and $|z|=B/|\eta a^3|$.

If $V\le1$, the claimed bound already holds. Otherwise take $n=\lceil\log(4C_2YX)/\log V\rceil$. The second term in (5), including its prefactor, is at most $1/4$ for both indices. Hence $X^2\ll YU^{n+1}$. Taking logarithms and multiplying by $\log V$ yields
$$
          (2\log V-\log U)\log X\ll\log^2(2A)
$$
since $1\le Y\le A^{1/3}$ and $B\ge1$. Now $2\log V-\log U=\log A-4\log B-3\log C_2$, proving (1) by (4).

The small-multiplier statement follows since $\log(2A)\ll H/p$ there. Finally take $a=1$ and $b=1,-1$ to obtain (2) from the lower bound for $|\eta|$ in §2. This gives restrictions on both short factors and their small multiples. It does not exclude all their possible directions.
