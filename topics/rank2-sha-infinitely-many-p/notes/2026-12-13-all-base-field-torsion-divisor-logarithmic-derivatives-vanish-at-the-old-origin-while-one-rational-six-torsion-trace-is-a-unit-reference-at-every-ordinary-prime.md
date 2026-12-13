# All base-field torsion-divisor logarithmic derivatives vanish at the old origin, while one rational six-torsion trace is a unit reference at every ordinary prime

On $E:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$, every $F\in K(E)^\times$ whose divisor is supported on torsion and avoids $O$ satisfies
$$
                           \partial\log F(O)=0.                        \tag{1}
$$
There is nevertheless a single rational elliptic function with only six-torsion poles and the opposite ordinary behavior:
$$
        h(X)=\frac{x(X)^3+900}{x(X)^3-1800},\qquad
    \partial^{p-1}h(O)\equiv a_p-(-225)^{-(p-1)/3}\ne0\bmod p        \tag{2}
$$
for every sufficiently large ordinary split $p$. All its positive derivatives of orders divisible by $p-1$ are units as well. Thus this fixed old rational reference replaces the nontorsion-divisor logarithmic derivative in the [exact-denominator test](2026-12-13-a-rational-sequence-with-exponential-real-decay-reads-the-exact-original-denominator-at-every-sufficiently-large-ordinary-prime-without-an-opposite-unit-assumption.md). It is an affine function of the [original six-unit quotient coordinate](2026-12-13-one-explicit-quotient-coordinate-separates-every-primitive-ordinary-layer-at-all-other-primes-and-clears-the-entire-critical-value-interpolant.md). Its construction uses a trace of logarithmic derivatives with nonrational scalar coefficients.

## The base-field obstruction at all torsion conductors

For $F$ as in (1) write $r_P=\operatorname{ord}_P F$. Then
$$
                      \partial\log F(O)=\sum_P r_P E_1^*(-P).         \tag{3}
$$
Indeed $\sum r_P=0$ makes the old completed-zeta sum $\sum_P r_P E_1^*(z-P)$ meromorphic elliptic with the prescribed residues. Its differential has purely imaginary periods: the real part of $E_1^*(z)\,dz$ is the differential of the real reduced-theta Green potential off the origin. The logarithmic derivative of an elliptic function with integral orders has the same real-period property. The difference is a holomorphic constant times $dz$, and vanishing of its real periods on two independent lattice periods forces zero. This proves (3).

The [primitive-source rigidity and inflation classification](2026-12-13-rigidity-of-the-primitive-source-and-the-exact-single-prime-cost-of-a-spurious-central-order.md) gives the corresponding classification for sources obeying the distribution law. Here the integer divisor row supplies the necessary Galois invariance before imposing any distribution law. Separate the finite sum by the exact annihilator ideal $\mathfrak c$ of $P$. Use a generator of $\mathfrak c$ and primitive coordinates $(\mathcal O_K/\mathfrak c)^\times$. The integer row $r_P$ is constant on orbits of the actual CM image $\Gamma$ over $K$. For every unit residue $a$ choose a lift $\alpha$ prime to the old conductor and congruent to $a$ modulo $\mathfrak c$: these requirements are compatible also when $\mathfrak c$ contains old prime powers. CM reciprocity gives $\epsilon(\alpha)\alpha\in\Gamma$ for the principal ideal $(\alpha)$. Hence the full residue unit group is $\mu_6\Gamma$. Expand the orbit row in characters of its quotient by $\Gamma$. The zeta sum kills every character except one restricting on $u\in\mu_6$ to $u$ (with the sign at $-P$ fixed). If such a character exists, its value on each lifted $a$ is forced to be $\epsilon(\alpha)^{-1}=t(\alpha)$ by its triviality on $\epsilon(\alpha)\alpha$. In particular the primitive old character factors through $\mathfrak c$: varying $\alpha$ on the omitted or lower old local levels, using CRT, shows that it must be trivial on the reduction kernel. Thus the primitive old conductor divides this $\mathfrak c$. This step prevents importing a character from a ray level where it is not defined.

The sole possible resolvent is consequently the primitive old character evaluated with the extra Euler factors removed at $\mathfrak c$. The usual CRT lattice sum of $E_1^*$ is a nonzero fixed scaling of $L^{(\mathfrak c)}(\bar\psi,1)$, obtained first in the convergent half-plane and continued to one in the completed-zeta convention. Removing Euler factors from the original value cannot change its vanishing. The original central value is zero, as in the [rank-two old CM normalization](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md). Every component of (3) is therefore zero. This proves (1) without a condition on the prime powers in the torsion divisor.

## The explicit six-torsion trace

Put $U=(0,15)$, of order three. Since $\partial y=3x^2$ in the invariant differential, the rational function $F_0=(y-15)/(y+15)$ has
$$
                        \partial\log F_0=90/x.
$$
For the three nonzero two-torsion points $V=(v,0)$ one has $v^3=-225$. The elliptic addition law gives
$$
                 h_V(X)=\frac{v}{x(X+V)}=\frac{x(X)-v}{x(X)+2v},
               \qquad h=\frac13\sum_V h_V.
$$
Taking the three partial fractions and using $\prod_{v^3=-225}(x+2v)=x^3-1800$ gives the rational function in (2). Its six simple poles are the points $\pm U-V$, all of exact order six. Each $h_V$ is $(v/90)$ times a genuine translated logarithmic derivative, and $h_V(O)=1$. The three scalars belong to the two-division field. This explains how the rational trace avoids (1).

In characteristic $p$, conjugating $\partial$ by a rational function gives the identity $\partial^{p-1}(\partial\log F)=a_p\partial\log F-(\partial\log F)^p$ on this ordinary curve. Apply it before multiplying by $v/90$. At $O$ this yields precisely $\partial^{p-1}h_V(O)=a_p-v^{1-p}$, independently of $V$, and $v^{1-p}=(-225)^{-(p-1)/3}$. This scalar is a third root of unity. The Frobenius trace cannot be one modulo $p$ because $a_p\equiv2\bmod3$ by the rational three-torsion and the Hasse bound. Nor can it be a nontrivial third root: otherwise $a=a_p$ satisfies $a^2+a+1=kp$ with $1\le k\le4$ for large $p$. Here $k\equiv1\bmod3$ and $k$ is odd, hence $k=1$. The CM Frobenius identity $4p=a^2+3b^2$ then gives $b^2=a^2+4(a+1)/3$. For $a\ge2$ this is strictly between $a^2$ and $(a+1)^2$; for $a\le-2$ it is strictly between $(|a|-1)^2$ and $a^2$. The bounded exceptional integers cannot yield a large $p$. This proves (2). Finally $\partial^{j(p-1)}h=a_p^{j-1}\partial^{p-1}h$ on the special fiber, and $a_p$ is a unit. Thus $f\partial^{n-1}h(O)/\partial^{n-1}(kG)(O)$ retains the full original reduced-denominator exponent whenever $p-1\mid n-1$, just as in the exact-denominator test.
