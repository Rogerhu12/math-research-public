# The original unsquared central derivative from one rational Frobenius trace and positive derivatives of the target section alone at every precision

Take the strong ordinary split primes and the original target row $A=E_{225}$ of the [integral connected-point comparison](2026-12-13-two-integral-formal-maps-on-the-original-connected-division-tower-and-the-exact-local-quotient-for-the-entire-usual-primary.md). The unary section is in the common degree-$360$ chart on $E_1:y^2=x^3+1$. Write $u_j$ for its actual $j$th derivative in $dz=dx/(2y)$, $c=a_p(E_1)$ for the ordinary rational Frobenius trace, $N=p-1$ and $\gamma=1+p$. Let $U_A(X)$ be its original unit-restricted trivial-tame measure in $X=[\gamma]-1$. The whole usual primary of $A/\mathbf Q$ is finite exactly when $U_A'(0)\ne0$ in this setting. Both the original section and the restricted measure have zero mass at the respective origins. The former follows from the order-six zero of the [actual six sigma factors](2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md), which persists in the doubled chart. The latter is the original central zero.

For $1\le h\le p-3$ there is the explicit congruence
$$
  N\log(1+p)U_A'(0)\equiv
     \sum_{k=1}^{h}{(-1)^{k-1}\over k c^k}\binom{h}{k}u_{kN}
                          \pmod {p^{h+1}}.                             \tag{1}
$$
Only derivatives of the target at its original center and the integer trace $c$ occur. In particular $U_A'(0)$ is a unit exactly when $v_p(u_{p-1})=1$. At larger finite valuations (1) tests the full derivative digit by digit. At every $h$, without an upper bound on $h/p$, the polynomial below yields the same precision from $O(h)$ positive derivatives, with highest order $O(ph)$. The implicit constants are absolute. The formulas determine the actual scalar in the fixed normalization of $U_A$, without choosing signs or dividing by a reference section.

## The disappearance of the differential period

Let $\nu$ be the genuine full measure in the [physical ordinary convolution calculation](2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md). In a formal multiplicative marking of $E_1$ write $\Omega_p$ for the derivative of that marking, so
$$
                 \int_{\mathbf Z_p} x^j\,d\nu(x)=\Omega_p^j u_j.
$$
Its mass on the nonunits also vanishes, since the full mass and the unit mass are both zero. As in the [period-free recovery on the torsion labels](2026-12-13-one-weight-p-derivative-and-a-period-free-linear-window-recover-the-entire-untranslated-angular-table-on-the-original-curve.md), the Hasse relation for the invariant differential gives $\Omega_p^{-N}\equiv c\bmod p$ in the completed unramified integers. Put $\delta=\Omega_p^{-N}/c$ and $Y=\delta x^N$, so that $Y\equiv1\bmod p$ on units. The defining Mellin derivative is the integral of $\log\langle x\rangle/\log\gamma$ over the units. The constant $\log\delta$ integrates to zero there, giving
$$
  N\log\gamma\, U_A'(0)=\int_{\mathbf Z_p^\times}\log Y\,d\nu(x),
    \qquad
  \int_{\mathbf Z_p}Y^k\,d\nu(x)=c^{-k}u_{kN}.                         \tag{2}
$$
Thus only the reduction of the period occurs in constructing the test polynomial. Its actual higher digits have disappeared before the integral is evaluated.

For $h\le p-3$ truncate $\log Y$ at degree $h$ in $Y-1$. For $j>h$ one has $j-v_p(j)\ge h+1$, including $j\ge p$. On nonunits every positive power of $Y$ is divisible by $p^N$, and the constant term integrates to zero on that part. Thus this truncated polynomial may be integrated against the full measure at precision $p^{h+1}$. Its coefficient at $Y^k$ for $1\le k\le h$ is $(-1)^{k-1}\binom hk/k$, obtained by integrating the truncated geometric series for $1/Y$, or by the binomial identity. Its constant term again integrates to zero. This proves (1).

## No upper bound on the requested precision

Put $H=h+1$, $L=2H$, $d=\lfloor\log_p L\rfloor$ and $J=\lceil(H+d)/(p-1)\rceil$. Define the rational polynomial
$$
 W_h(Y)=Y^J\big[ Y^{-J}\log Y\big]_{\deg_{1-Y}\le L}.
$$
It has degrees from $J$ to $J+L$, with denominators dividing $\operatorname{lcm}(1,\ldots,L)$. In fact the positive-degree coefficients before multiplication by $Y^J$, in the $1-Y$ coordinate, are
$$
        -\sum_{i=1}^j {1\over i}\binom{J+j-i-1}{j-i},\qquad 1\le j\le L .
$$
On units the omitted terms have valuation at least $j-\lfloor\log_p j\rfloor\ge H$ for $j>L$. On nonunits all kept terms have valuation at least $J(p-1)-d\ge H$. Therefore (2) yields directly
$$
       N\log\gamma\,U_A'(0)\equiv
          \sum_{k=J}^{J+L}[Y^k]W_h(Y)\,c^{-k}u_{kN}
                   \pmod {p^{h+1}}.                                    \tag{3}
$$
Division of the reading by $N\log\gamma$ costs exactly the one digit shown in the modulus. The congruence remains valid in the unramified coefficient ring when some rational polynomial coefficients have nontrivial $p$-denominator: the integral of the difference has the asserted precision pointwise, and the sum on the right is the exact integral of that polynomial.

For each fixed $h<p-2$, if the whole usual primary is infinite, the marked prime divides
$$
     \sum_{k=1}^h (-1)^{k-1}\binom hk
                 {\operatorname{lcm}(1,\ldots,h)\over k}
                 c^{h-k}u_{k(p-1)}
$$
to order at least $h+1$. The varying scalar $c$ in this necessary condition is the trace of Frobenius of the *fixed* curve $E_1$, of archimedean size at most $2\sqrt p$. The underlying positive-weight derivatives belong to the fixed global field of the old section. This supplies explicit arithmetic congruences for a single target at its actual center; they do not by themselves prove that one of these congruences fails at infinitely many primes.
