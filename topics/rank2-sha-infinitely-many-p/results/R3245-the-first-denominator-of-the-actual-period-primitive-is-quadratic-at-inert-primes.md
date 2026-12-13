# R3245 — The first denominator of the actual period primitive is quadratic at inert primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-first-denominator-of-the-actual-period-primitive-is-quadratic-at-inert-primes.md)。以下保留全部证明正文。

# The first denominator of the actual period primitive is quadratic at inert primes

Use $A,P,Q=tq,L,R,\mathcal U$ in the [Picard–Fuchs formula](../notes/2026-12-13-cancellation-of-one-picard-fuchs-solution-in-the-original-heat-primitive-and-the-exact-two-local-radii.md), so
$$
 (2t\partial_t+5)\mathcal U=R
       =\frac{8(3d)^3}{3}\frac{A}{t^3 L q^{3/2}},\qquad d=90 .
$$
For **every sufficiently large inert prime** $p$, put $M=p(p+1)$. Then
$$
     [t^n]\mathcal U\in\mathbf Z_p\quad(0\le n<M),\qquad
                        v_p([t^M]\mathcal U)=-1 .                       \tag{1}
$$
The Euler divisor $2n+5$ has about $p/3$ multiples of $p$ in the indicated range on the support $3\mid n$. All cancel. The radius of a primitive alone gives no such assertion about its initial coefficients. The proof uses that the cusp expansion of the original theta form is supported on squares.

## One Cartier identity on the fixed algebraic cover

Write
$$
   \mathcal H(t)=[x^{p-1}](x^3+tx+1)^{(p-1)/2}\pmod p .
$$
On the algebraic curve of $A(t)$ over $\overline{\mathbf F}_p$, adjoining $\sqrt{\mathcal H}$ as necessary, let $\mathscr C$ denote Cartier on differentials. Then
$$
  \Phi=\sqrt{\mathcal H}\,L\,\frac{\mathscr C
             (A\mathcal H^{-3/2}dt/L)}{dt}
                  \quad\text{satisfies}\quad d\Phi=0 .                 \tag{2}
$$
All statements may be made on the component obtained by reducing the fixed characteristic-zero algebraic function $A$, with its specified expansion at zero. We give the cusp argument including the weight factors.

Use a cusp variable $s=\exp(2\pi i\tau_Y)$, the continued real period $I_\Omega(t)$ and $W=I_\Omega/(2\pi i)$. In a cusp expansion over fractional powers of $s$ we have
$$
 \frac{dt}{L}=6W^2\,\frac{ds}{s},\qquad
                   \mathcal H=W^{1-p}\bmod p,\qquad
 \Theta_* = A(t)W^{1/2}=\sum_{j\in\mathbf Z} g_j s^{j^2/(2d)} .          \tag{3}
$$
The first identity follows by differentiating the period ratio from the Picard–Fuchs formula. Indeed $d\tau_Y/dt=\pi i/(3 I_\Omega^2 L)$. For the third, the [heat Fourier expansion](../notes/2026-12-13-a-common-heat-primitive-for-the-supersingular-graph-polynomials-and-paired-terminal-coefficients-at-both-types.md) and $I_\Omega=\Omega P(1-dY/(2\mathcal A))$ give the stated equality with the old periodic coefficients multiplied by a constant, and $g_{-j}=g_j$.

Here these expansions can be reduced at all sufficiently large primes. To see this directly, in the lattice coordinate $u=\exp(2\pi iz/I_\Omega)$ the Weierstrass coordinate has expansion
$$
 W^2 x=\frac1{12}+\frac{u}{(1-u)^2}
 +\sum_{n\ge1}\left(\frac{s^n u}{(1-s^n u)^2}
   +\frac{s^n/u}{(1-s^n/u)^2}-\frac{2s^n}{(1-s^n)^2}\right).
$$
This follows by summing the defining lattice partial fractions first along the first period, using the partial fractions of the squared cosecant. The other coordinate is $W^3 y=\tfrac12 u\,d(W^2x)/du$. Their cubic has coefficients $tW^4,W^6$ recovered by Laurent expansion at $u=1$, integral away from fixed small primes. At $s=0$ the double root is $1/12$, so $W^6$ has nonzero constant term. Thus $W^{1/2},t$ have algebraic coefficients integral at almost all primes (choose the branch of the continuation). The order of $t-t(0\text{ at the cusp})$ in $s$ is one: the normalized cubic discriminant has order one by the lattice discriminant expansion and $L$ has simple roots. The algebraic function $A$ has Puiseux expansions there with algebraic coefficients. In particular each of the finitely many $g_j$ is algebraic by (3), symmetry and periodicity. This also proves integrality at almost all primes of the entire expansion used at that cusp. One may spread out the irreducible plane equation over a number field, excluding finitely many primes to preserve geometric irreducibility and separability. Explicitly, reducible homogeneous equations of a given degree form a closed set by the finite list of projective multiplication maps. The reductions of the cusp and origin expansions thus give embeddings of the same function field. The square root in (2) can be adjoined locally at either end, as changing its sign in both positions has no effect.

For the second identity in (3), take Cartier along the elliptic fiber over a perfect closure of the coefficient field. It sends $\nu=dx/(2y)$ to $\mathcal H^{1/p}\nu$ by writing $\nu=(x^3+tx+1)^{(p-1)/2}dx/(2y)^p$. On the formal parameter $u-1$ of the displayed cubic it sends $W\,du/u$ to $W^{1/p}du/u$. Comparing gives exactly $\mathcal H=W^{1-p}$.

Now apply Cartier on the **base** at the cusp. We may work in a parameter $s^{1/N}$ with $N$ prime to $p$ clearing the fixed fractional exponents. Cartier on a Laurent series times $ds/s$ retains exponents divisible by $p$, divides them by $p$ and takes inverse Frobenius on coefficients. This rule follows from the decomposition into an exact differential plus a $p$-th power times $ds/s$, and is preserved under separable change of coordinate. The differential in (2) becomes $6W^{3p/2}\Theta_*\,ds/s$. Each exponent of $\Theta_*$ that survives has numerator divisible by $p^2$ because it is a square divided by $2d$. Consequently
$$
       \mathscr C(\Theta_*\,ds/s)=Z^p\,ds/s
$$
for a Laurent series $Z$. Substitution in (2) yields $\Phi=W^{-p/2}Z^p$, up to the harmless choice of square-root signs. This proves (2) since the cusp expansion detects differentials, with $dt/ds\ne0$.

## The exact range of comparison with the second period

Let $r=(p+1)/6$. The Hasse polynomial has a simple zero at zero and its monomials have degrees $1+3j$. Indeed the exponents of the three terms $x^3,tx,1$ are respectively $2r-1-j,1+3j,r-1-2j$. Write $c=[t]\mathcal H\ne0$. The coefficient ratio from $j$ to $j+1$ in $\mathcal H/t$ is
$$
 \frac{(2r-1-j)(r-1-2j)(r-2-2j)}
               {(2+3j)(3+3j)(4+3j)}
 \equiv -\frac4{27}\frac{(j+5/12)(j+11/12)}
                              {(j+1)(j+4/3)} .
$$
Thus $\mathcal H/(ct)$ is exactly the initial block of $q$ modulo $p$, ending just before the first numerator hits $p$.

More precisely, for a unit $V\in\mathbf F_p[[t]]$,
$$
                 q(t)\equiv \frac{\mathcal H(t)}{ct}\, V(t)^p
                         \pmod {t^{p^2-1},p}.                         \tag{4}
$$
To verify this write $q(t)=\sum q_j t^{3j}$ and $j=ip+b$, $0\le b<p$. When $3j<p^2-1$ all $p^2$ and higher contributions in the rising factorials are zero by the threshold calculation in the Picard–Fuchs formula. The two numerator thresholds for $b$ at $p$ occur before the single $4/3$ denominator threshold. Consequently the valuation is positive for every $b$ at or after the first numerator threshold. For smaller $b$ the ratio $q_{ip+b}/q_{ip}$ is congruent to $q_b$ by direct multiplication of unit factors. This proves (4) by using the coefficients $q_{ip}$ on $t^{3ip}$. We do not extend (4) to the terminal segment starting at $p^2-1$, where the $p^2$ denominator can intervene.

## Vanishing of every required resonant coefficient

At the origin work with $t^{1/2}$. For nonnegative $n$ the term $t^{n+3/2}dt$ survives Cartier exactly when $p\mid 2n+5$, and then gives $t^{(2n+5)/(2p)-1}dt$. The input $\omega=A\mathcal H^{-3/2}dt/L$ starts at $t^{3/2}dt$. Hence $\Phi$ is regular here. Its constant is zero: the first possible contribution has $n=h=(p-5)/2$, and by (4) it is a nonzero scalar times the inverse Frobenius of $[t^h]R$. This coefficient vanishes modulo $p$ by the already proved integral short jet of $\mathcal U$ in the Picard–Fuchs formula. No smaller exponent survives. The exponents of $\Phi$ are integers since $2n+5$ and $p$ are odd and $\sqrt{\mathcal H}$ starts with $t^{1/2}$. Equation (2) now gives
$$
                \operatorname{ord}_t(\mathscr C\omega/dt)\ge p-1/2 .
$$
In particular every coefficient of $\omega$ at $t^{n+3/2}dt$ with $p\mid2n+5$ and $n<p^2+(p-5)/2$ vanishes. Multiplication by the $p$-th power of a regular unit preserves this vanishing. By (4), the corresponding coefficients of $R$ therefore vanish for $n<p^2-1$.

For $3\mid n$ and $p\mid2n+5$, the possible indices are exactly
$$
                       n=(p-5)/2+3pi,\qquad i\ge0 .
$$
The last one below $M=p(p+1)$ is $p^2-(3p+5)/2$, at $i=(p-2)/3$. The next is $p^2+(3p-5)/2>M$ for $p>5$. Thus there is no required index in the segment omitted from (4). Also $p^2\nmid2n+5$ on the entire support below $M$, since a positive multiple of $p^2$ congruent to $5\bmod6$ is at least $5p^2$. The coefficients of $R$ before $M$ are integral by (1) of the Picard–Fuchs formula and its first-loss calculation. Division by $2n+5$ now proves integrality of $\mathcal U$ through $M-1$. At $M$, the coefficient of $q$ has valuation $-1$ and all preceding coefficients are integral. The constant factor of $R q^{3/2}$ is a unit and $p\nmid2M+5$, proving the last assertion of (1).

This leaves the actual residue after division by $p$ at $h$, with the lower terms in the original graph functional. The cancellation in (1) takes place before deciding whether that residue gives a unit for the original angular derivative.
