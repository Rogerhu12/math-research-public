# R2009 — Integral interpolation of the original angular class on the division fibres of one two-torsion orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-integral-interpolation-of-the-original-angular-class-on-the-division-fibres-of-one-two-torsion-orbit.md)。以下保留全部证明正文。

# Integral interpolation of the original angular class on the division fibres of one two-torsion orbit

**已证明的中间结论。主问题尚未完成。**

Use the curve $E:y^2=x^3+144$, the differential $\omega=dx/(2y)$ and the single integral differential $\xi=\mathcal Y$ of [R1993](../notes/2026-12-11-the-entire-original-angular-class-on-the-affine-curve-of-coefficient-144-and-the-sharp-elliptic-denominator.md). Only $E_{225}$ is the target of the usual-primary test. Work at sufficiently large inert $p$ and over an unramified field containing the old coefficients, $\mathcal O_K$ and $E[2]$, with $K=\mathbf Q(\sqrt{-3})$. Write $D$ for differentiation with respect to $\omega$. Orient the CM action by $[a]^*\omega=a\omega$. Fix $P\in E[2]-\{O\}$.

For every nonzero $a\in\mathcal O_K$ put
$$
   S_\xi(a)=\frac{1}{6a^2 x(P)}
        \sum_{\epsilon\in\mu_6}\epsilon^2
        \sum_{[a]R=[\epsilon]P}(\xi/\omega)(R).                     \tag{1}
$$
All points in these sums reduce away from $O$. The points are distinct within each inner sum in characteristic zero. Even when $p\mid a$ this is a sum over the full fibre. We prove that (1) interpolates to one analytic series in $a^6$, on a disk of radius greater than one independent of $p$ in valuation units. Its constant is exactly
$$
              -(p+1)c_\pi\kappa_p\beta_* ,                        \tag{2}
$$
with the explicit unit of [the Frobenius calculation](../notes/2026-12-11-the-exact-frobenius-unit-of-the-full-angular-trace-and-the-elimination-of-the-varying-reference.md). We recover (2) modulo $p^t$ from $O(t)$ such sums using CM multipliers of norm $O(t)$, with integral interpolation weights. The extra precision on the input differential is at most logarithmic and is zero for $50(t+4)\le(p-1)^2$.

## Diagonalization on the affine curve

Let $z$ be the formal logarithm with $dz=\omega$ at $O$, with $x=z^{-2}+O(1)$. For $j\ge2$ write
$$
                X_j=\frac{(-1)^{j-2}}{(j-1)!}D^{j-2}x .
$$
Then $X_j\omega$ has principal part $z^{-j}dz$ with no other negative powers. For every polynomial differential regular off $O$, subtracting the principal terms in this basis leaves a multiple of $\omega$, since the only possible residue vanishes. For any nonzero CM multiplier the trace on rational differentials satisfies
$$
                 [a]_*(X_j\omega)=a^{j-1}X_j\omega .              \tag{3}
$$
For $j=2$ the inverse branch at $O$ contributes $a z^{-2}dz$, all other branches are regular, and commutation with the cube roots of unity kills any holomorphic remainder. For the subsequent indices use $[a]_*(Df\,\omega)=d\operatorname{Tr}_{[a]}f$ and $\operatorname{Tr}_{[a]} f=a([a]_*(f\omega)/\omega)$. Under a unit $[\epsilon]$, $X_j([\epsilon]P)=\epsilon^{-j}X_j(P)$ by (3). The holomorphic multiple is killed by the weighted sum in (1). Thus for a polynomial differential the desired interpolation is
$$
   S_\xi(a)=\sum_{l\ge0} b_{6l+2}\frac{X_{6l+2}(P)}{x(P)}a^{6l},
       \qquad b_j=\operatorname{Res}_O z^{j-1}\xi .                \tag{4}
$$
Indeed (1) is the weighted evaluation of $[a]_*\xi/(a\omega)$ since the pullback factor for the invariant differential is $a$. The constant $b_2$ is $\mathcal B(\xi)$ of R1993. Both are one on $x\omega$, zero on $\omega$ and zero on all $X_j\omega$ with $j>2$ since those are exact.

## Uniform convergence and the first nonconstant degree

Here are estimates to justify all passages to the complete input. In the integral monomial basis $x^n\omega$, $x^n y\omega$ with respective pole orders $m=2n,2n+3$, the coefficients have valuation at least $(m-144)/37$. Indeed at precision $p^s$ the pole bound of R1993 is $37s+107$. Apply it at one more than the coefficient valuation. All terms of order $m>2$ have valuation at least one by R1993 (5).

In $u=x^{-1/2}$, choosing $y=-u^{-3}(1+144u^6)^{1/2}$, we have
$$
     z=\sum_{i\ge0}(-36)^i\binom{2i}i\frac{u^{6i+1}}{6i+1}.
$$
Consequently the contribution of a monomial of pole order $m$ to $b_j$ is zero if $m<j$, and otherwise loses at most $(m-j)/(p-1)$ digits before its coefficient is included. This follows by expanding $(z/u)^{j-1}$ and using $v_p(s+1)\le s/(p-1)$ for every $s\ge0$. The other Laurent factors are integral. Also $X_j(P)$ loses at most $(j-1)/(p-1)$ digits by the factorial valuation estimate, since $Dx=2y$ and $Dy=3x^2$. The denominator $x(P)$ is a unit. Thus the entire contribution in (4) has valuation at least
$$
          (m-144)/37-(m-1)/(p-1)\ \ge\ m/50-4                    \tag{5}
$$
for $p>400$. For $j>2$ it is also divisible by $p$. For $m\le p-1$ there is no denominator loss, and for $m\ge p$ use (5). Therefore (4) converges with its indicated coefficients, including after replacing $a$ by a variable of valuation greater than $-1/50$. Polynomial approximation gives the equality with (1) at each fixed nonzero $a$, since there are finitely many points there and their coordinates are integral. It also gives the identity of the constant with $\mathcal B(\xi)$ by the logarithmic denominator bound of R1993. Now its formula (9) and the explicit reference prove (2).

In particular, without any interpolation among different multipliers one has
$$
       S_\xi(p^h)\equiv -(p+1)c_\pi\kappa_p\beta_*
                                  \pmod{p^{6h+1}}\qquad(h\ge0).    \tag{6}
$$
The gain of six is from the actual unit projection on this one orbit. The degree of the single isogeny in (6) grows exponentially. We next replace it by isogenies of linearly bounded degree.

## A small integral interpolation grid

Put $L=50(t+4)$ and choose the smallest integer $M\ge\sqrt L$ of the form $d p^k$, $1\le d\le p-1$, $k\ge0$. Then $M<2\sqrt L$ by rounding up in units of the largest power of $p$ at most $\sqrt L$ and carrying if necessary. In the basis $1,\zeta$ of $\mathcal O_K$ with $\zeta$ a primitive cube root of unity, take the set
$$
      \mathscr A=\{i+j\zeta:0\le i,j<M\}-\{0\}
                     \quad\text{with the extra point }M .
$$
It has exactly $M^2$ distinct nonzero members, with norms at most $M^2$ by $N(i+j\zeta)=i^2-ij+j^2$. The following weights are integral at $p$:
$$
               w_a=\prod_{b\in\mathscr A,\ b\ne a}\frac b{b-a}.
$$
To see this, for $1\le h\le k$ every residue modulo $p^h$ occurs exactly $(M/p^h)^2$ times, since replacing zero by $M$ did not change those residues. For $h>k$ the grid is injective modulo $p^h$ and avoids zero there, as $M<p^{k+1}$ and $p$ is inert. Counting separately the factors with valuation at least $h$ in numerator and denominator gives $v_p(w_a)=k-v_p(a)\ge0$. Note also $v_p(a)\le k$ on the grid.

Apply Lagrange interpolation at zero in the variable $a$, including the intervening zero coefficients in (4). All powers of degree at least $M^2$ have coefficients divisible by $p^t$ by (5), and their contributions stay divisible after summation. We get the explicit test
$$
       \boxed{\displaystyle
       -(p+1)c_\pi\kappa_p\beta_*
                   \equiv\sum_{a\in\mathscr A} w_a S_\xi(a)
                                            \pmod {p^t}.}         \tag{7}
$$
Only the original differential on the affine curve is used on the right. The torsion points in (1) have order dividing $2N(a)$, by application of $[\bar a]$. The sums for conjugate points and for ramified division fibres use the displayed full trace without selecting any distinguished root.

## Precision of the trace

It is enough to supply $\xi$ on the affine tube to precision $p^{t+k}$ **as an integral differential**. To see the saving over the apparent loss of $2k$ in (1), $[a]_*$ itself preserves integral differentials on these fibres. Here is a local verification including inseparability. The target points are unramified. At any one geometric point of the special fibre above one of them, pass to a finite unramified extension and use integral parameters $T$ at a lift on the source and $U$ centered at the target. The series $U([a](T))$ is a unit times a monic distinguished polynomial $F(T)$ by Weierstrass preparation, since the reduction is finite. Its roots in the residue disk are simple in characteristic zero. At each root the derivative of this series is $a$ times a unit by invariance of $\omega$, and is also $F'$ times the same preparation unit evaluated there. Thus the sum of contributions to $[a]_*\xi/\omega$ is of the form $\sum_{F(s)=0}g(s)/F'(s)$ with $g$ integral on the disk, by writing the differential in the two parameters. This is integral by Weierstrass division and the leading coefficient formula for interpolation of the remainder of $g$ modulo $F$. The proof applies to the scaled error differential. After this trace just one division by $a$ remains, proving the asserted bound. Pointwise approximations without a common integral error section can instead use $t+2k$ digits.

Here $k\le\log_{p^2}(4L)$, and $k=0$ for $L\le(p-1)^2$. Equations (6) and (7) offer different costs for extracting the same original class. In particular, for a fixed large inert prime the whole usual primary is infinite exactly when the sums in (7) vanish at their indicated precisions for all $t$. The linear bound concerns the CM multipliers after the trace of R1993, and does not bound the degree of the preceding modular map independently of $p$. It remains to prove nonvanishing at some precision for infinitely many primes.
