# R2695 — The large exterior prime in the full angular lift kills every conjugation-invariant small-cofactor character

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-large-exterior-prime-in-the-full-angular-lift-kills-every-conjugation-invariant-small-cofactor-character.md)。以下保留全部证明正文。

# The large exterior prime in the full angular lift kills every conjugation-invariant small-cofactor character

For either complete norm-one lift $W_q$ of [the signed angular divisor](../notes/2026-12-12-removing-the-six-fifth-place-neighbors-and-cancelling-half-the-height-of-the-complete-angular-lift.md), over good split $q\in[X,2X]$ one has
$$
                         \mathbb E_X h(W_q)
                             \ll X(\log\log(3X))^{2/3}.              \tag{1}
$$
The bound also holds on every fixed subfamily of positive lower relative density in the dyadic intervals. Here $W_q$ reduces to the full original $Z_q^2$, or the complete squared coefficient-nine residue, in $\mathbf F_q^\times/\mu_6$. The saving comes from the exterior primes *above* the cutoff of [the double-logarithmic estimate](../notes/2026-12-12-a-double-logarithmic-mean-height-for-the-complete-angular-lift-by-exact-harmonic-weight-cancellation.md). The two choices of prime over a split exterior prime annihilate every conjugation-invariant ray class character in its complementary factor in the **same** Eisenstein coordinate.

Write $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$. Put $Y=X/(\log X)^8$. The preceding estimate bounds the mean genuine height at all primes through $Y$ by $O(X)$. The explicitly restored two-axis factor has total height $O(\log X)$. We give a separate bound for what remains.

## Regrouping on a quaternion norm sphere

In either application the varying factors of the norm-one product are
$$
                          \frac{A\bar B}{\bar A B},
                  \qquad N(A)+N(B)=cq,\quad c=1\ \text{or}\ 5,
$$
with a bounded integer exponent from a fixed finite table on $A,B$ modulo an old integer $M$, after fixing the old residue of $\pi\mid q$. For $c=1$ this is the given table. For $c=5$, multiply the original norm-$q$ matrix by the single norm-five matrix. The condition that its inverse image be integral is an old congruence at five; enlarge $M$ so this and all the old values after division by five are read from the new coordinates. Set the table to zero when the congruence fails. Summing over all ordered pairs now counts each retained line twelve times, accounting for the right units. Sign changes or interchange of the two rows only change which coordinate is called $A$. For $\ell>Y$, $\ell\ne q$, and $X$ sufficiently large, the removed axes have no such divisors: the nonzero entries on them have norms supported on $2,q$ by the norm-sphere construction. For $c=1$ the entries equal to zero occur only on deleted axes; they are never included when testing divisibility of a nonzero coordinate. If the complementary coordinate is zero, the equation $N(A)=cq$ likewise precludes any of the present exterior primes.

Let $(\ell)=(\rho)(\bar\rho)$ split, using any generator $\rho$, with $\ell>Y$. Then $\ell^2>10X$. Its signed contribution from the coordinate $A$ to the valuation of the lift is computed from
$$
     \sum_{\substack{N(t)=m\\ N(B)=cq-\ell m}}
        \left(w(\rho t,B)-w(\bar\rho t,B)\right),\qquad
                               m\le H=10X/Y.                        \tag{2}
$$
One sums over $m$, with the common unit multiplicity understood. The other coordinate has an identical expression with the sign reversed and the arguments of $w$ exchanged. No such coordinate is divisible by both primes over $\ell$ and no higher shell occurs here. The choices of old table may be treated separately, since there are only finitely many.

To expand (2), prescribe the entire ideal part $I$ of $(t)$ supported over $M$ and choose a generator $t_I$. Write $t=t_Iu$ with $u$ prime to $M$, $m=NI\cdot n$, $N(u)=n$. For fixed $B\bmod M$, $t_I$ and the old table, expand the function of the first unit argument $v\mapsto w(t_I v,B)$ in characters of $(\mathcal O/M\mathcal O)^\times$. The coefficients are bounded uniformly even as $I$ varies, since the group and table are finite. On summing over the six units multiplying $u$, only characters trivial on global units survive. Since the maximal class number is one these are ray class characters $\chi$. Their contribution contains exactly the factor
$$
    (\chi(\rho)-\chi(\bar\rho))\,r_\chi(n),\qquad
    r_\chi(n)=\sum_{\substack{N\mathfrak a=n\\(\mathfrak a,M)=1}}
                                                \chi(\mathfrak a), \tag{3}
$$
up to the fixed multiplicity. In particular all $\chi=\chi^c$, with $c$ here denoting complex conjugation on ideals, disappear before any estimation. The same conclusion holds with $A,B$ interchanged, regardless of the character decomposition in the other argument.

## The harmonic absolute coefficients

For any remaining character let $d\ge2$ be the order of $\chi/\chi^c$. For every fixed $C>0$,
$$
  \sum_{n\le H}\frac{|r_\chi(n)|}{n}
                  \prod_{r\mid n}(1+C/r)
     \ll_{M,C}(\log(2H))^{\gamma_d},\qquad
  \gamma_d=\frac1{2d}\sum_{j=0}^{d-1}|1+e^{2\pi i j/d}|
                    \le\frac23 .                                    \tag{4}
$$
Indeed $r_\chi$ is multiplicative and its prime powers are bounded by $k+1$ at $r^k$. In the Euler upper bound at $s=1$ the higher powers and the extra factors $1+C/r$ change the logarithm by $O_C(1)$. At an inert prime $r_\chi(r)=0$. At a split prime its absolute value is $|1+(\chi/\chi^c)(\mathfrak r)|$. The fixed-modulus prime ideal theorem in ray classes, with the two primes over each rational split prime counted, gives the prime harmonic sum $\gamma_d\log\log H+O_M(1)$. The mean is unaffected by counting both conjugate primes, since the absolute values agree. The finite trigonometric sum gives $\gamma_d=d^{-1}\cot(\pi/(2d))$ for even $d$ and $d^{-1}\csc(\pi/(2d))$ for odd $d$. In the odd case the largest value is attained at $d=3$, by monotonicity of $\sin x/x$ on $(0,\pi/2]$; in the even case it is strictly below $2/\pi$. This proves (4).

## Counting the two large primes

It suffices to bound the mean sum of the absolute values from (3), weighted by $\log\ell$. For fixed $m\le H$, and fixed nonzero complementary coordinate $B$ of norm $b\le 10X$, the number of possible integers $\ell\le10X/m$ such that $\ell>Y$ is prime and $q=(m\ell+b)/c\in[X,2X]$ is prime is
$$
    \ll\frac{X/m}{(\log X)^2}
               \prod_{r\mid 10mb}(1+C/r)                             \tag{5}
$$
with an absolute $C$. For the uniformity, outside $10mb$ the two forms $t,mt+b$ forbid two distinct residues at each sieve prime. Apply the elementary upper-bound Selberg sieve in an interval of length $L=10X/m$, with weights supported to $L^{1/5}$. Both tested primes are larger than the sieving primes; the fixed factor $c$ in the second form is excluded. In the Selberg denominator the primes dividing $10mb$ can be omitted at a loss at most $\prod_{r\mid10mb}(1+C/r)$: factor off their part in the unrestricted squarefree reciprocal sum, whose local factors are $1+2/(r-2)$ outside $2$. The unrestricted sum up to $L^{1/5}$ is $\gg(\log L)^2$, by the elementary Euler product asymptotic for the squarefree coefficients $2^{\omega(d)}/d$. The interval remainders are bounded by the number $2^{\omega(d)}$ of classes; the total Selberg remainder is $O(L^{2/5}\log^{O(1)}(2L))$. These estimates prove (5) since $m\ll\log^8 X$. We only need an upper bound, so we may have forgotten all original split and old congruences at this stage.

Averaging the singular factor of $b$ incurs a bounded constant:
$$
       \sum_{0<N(B)\le10X}\ \prod_{r\mid N(B)}(1+C/r)\ll_C X.       \tag{6}
$$
To prove this expand over squarefree integers $d\mid N(B)$. For each prime factor choose a prime ideal dividing $B$; there are at most $2^{\omega(d)}$ choices and their product ideal has norm at least $d$. An ideal of norm at most $10X$ contains $O(X/N\mathfrak a)$ nonzero elements of norm up to $10X$ by class number one and the planar lattice bound; larger ideals contribute none. Thus the expansion costs at most a constant times $X\sum_d(2C)^{\omega(d)}/d^2$ over squarefree $d$, proving (6).

Now multiply (5) by $\log(10X)$, sum $B$ by (6), and divide by the number $\asymp X/\log X$ of split $q$. The remaining contribution is bounded by a fixed multiple of
$$
 X\sum_{I\ {\rm old}}\frac1{NI}
     \sum_{\chi\ne\chi^c}
       \sum_{n\le H/NI}\frac{|r_\chi(n)|}{n}\prod_{r\mid n}(1+C/r).
$$
The old ideals have convergent reciprocal sum, and their primes affect the singular correction by only a constant. By (4) this is $O(X(\log(2H))^{2/3})$. A fixed positive-density subfamily has the same estimate by positivity after (3). Since $H=10(\log X)^8$, adding the already controlled small exterior primes proves (1).

This gain uses cancellation among the actual generators of each small complementary norm, and the disappearance of the genus characters in (3) is exact. The estimate controls the height of the global representatives. It leaves open the prime support of their multiplicative orders after reduction at $q$.
