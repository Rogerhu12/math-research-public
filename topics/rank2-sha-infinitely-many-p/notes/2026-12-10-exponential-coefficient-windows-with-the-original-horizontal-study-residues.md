# Exponential coefficient windows with the original horizontal study residues

Fix the marked geometric period series $Y_0,y=Y_1/t$ and the Abel integral $G$ of the coefficient-$225$ elliptic map. In the integral marked frame $Y_0(0)=y(0)=1$ (fixed algebraic unit rescalings can be absorbed). For every $N$ there is a polynomial $T_N(t)$ over the fixed coefficient field $F$, of degree at most $N$, such that all coefficients through degree $N$ of
$$
 T_N,\qquad T_N f_+,\qquad T_N f_-,\qquad T_N f_0
                                                               \tag{1}
$$
have one common integral denominator $\le\exp(CN)$ and absolute values at every archimedean place $\le\exp(CN)$. The three series $f$ here are the [original horizontal quotients](2026-12-10-the-exact-half-factorial-cost-of-the-opposite-horizontal-denominators-at-the-original-cm-point.md). At **every** sufficiently large rational prime $N/2\le p\le N-2$, $T_N$ is integral and congruent to $1$ through that very window, at every place of $F$ above $p$. In particular the original split and inert residual tests are the individual coefficients at $p$ and $p+2$ of the corresponding rows in (1). A polynomial with algebraic integer coefficients gives the same assertions if one requires its constant to be congruent to one at the indicated primes instead of being exactly one in $F$.

Put
$$
                     P=y^3Y_0^3,\qquad P(0)=1.                   \tag{2}
$$
The choice of exponents is uniform across the three rows. The products are $P f_+=GW y^2Y_0^2$, $P f_-=GWY_0^4$, and $P f_0=GWy^4$. All four series $P,P f_+,P f_-,P f_0$ are finite products of the linear geometric periods, the one marked Abel integral and a fixed rational Wronskian. Their Taylor coefficients through $N$ have common denominator and archimedean bounds $\exp(O(N))$ by [the joint period comparison](2026-12-10-the-two-horizontal-cartier-tests-as-independent-quotients-of-geometric-periods-and-their-common-minor-denominators.md). Crucially this assertion makes no use of reciprocals of the horizontal Hodge periods.

At a good prime $p$ the earlier local period polygons bound each coefficient of $P$ and $P^{-1}$ in degree $n$ below in valuation by $-n/(p-1)$, at every marking over $p$. Indeed both $Y_0^{\pm1}$ and $y^{\pm1}$ have this common upper loss, as do their fixed powers and products by the ultrametric inequality. For $N/2\le p\le N$, $p>5$, the lower bound is better than $-3$ for $n\le N$. Allow a uniform loss of three digits.

Write $I_N$ for the good primes in the indicated interval, $D=\prod_{p\in I_N}p^3$ and $J=\prod_{p\in I_N}p^7$. In each position $n\le N$ and for each $p\in I_N$, the local number $D[t^n]P^{-1}$ is integral at every place over $p$. Pick an algebraic integer $b_n$ lifting all its residues modulo $p^7$ at once (over the full rational-prime ideal). In a fixed integral basis it is enough to choose coordinates between $0$ and $J-1$. Take $b_0=D$. Both $\log D$ and $\log J$ are $O(N)$ by Chebyshev's bound. It follows that
$$
 B_N(t)=\sum_{n=0}^N (b_n/D)t^n,\qquad
                  T_N=[P B_N]_{\le N},\qquad T_N(0)=1           \tag{3}
$$
have coefficient height and common denominator bounded as in (1). Here the brackets denote Taylor truncation. To check the study normalization, $B_N-P^{-1}$ has valuation $\ge4$ coefficientwise through $N$ at each $p\in I_N$. The coefficients of $P$ have valuation $\ge-3$ on this window. Therefore
$$
                       T_N\equiv1\bmod(p,t^{N+1})               \tag{4}
$$
in the ordinary integral truncated polynomial ring, even when $P$ itself has a denominator at the study prime. The accuracy in (3) includes this loss.

Finally $(T_N f)_{\le N}=(B_N(P f))_{\le N}$ in characteristic zero for every indicated $f$. The denominator $D$ and the coefficient bound of the single polynomial $B_N$, together with the geometric estimate after (2), prove the simultaneous exponential bound. To read an original coefficient modulo $p$, only integrality of the original series up to that coefficient is needed. The marked order seven of $G$ and the period polygon give it through $p$ for $f_+$ and through $p+2$ for $f_-$, as in [the transfer for the CM class polynomials](2026-12-10-class-polynomials-removing-the-first-horizontal-poles-and-their-transfer-at-a-different-study-prime.md). Thus (4) identifies the residual coefficients themselves.

For the integral version, take the minimal rational clearing integer $b$ for $T_N$. By (4) it is prime to every $p\in I_N$ and $\log b=O(N)$. Choose a positive integer $c\le\prod_{p\in I_N}p$ with $cb\equiv1$ modulo that product (with the evident convention for the empty product). Then $cb T_N$ is integral, preserves (4), and retains all bounds in (1).

Both $T_N$ and the common denominator used in (1) may depend on $N$. In particular a clearing denominator for all of (1) can have a factor $p$ from degrees strictly above that prime's marked readout; the marked coefficient itself is $p$-integral. The construction depends only on the true Hodge periods, not on the Abel integral or on the values of the study tests. It removes their factorial-size horizontal denominator from a common arithmetic window of length $N$. Divisibility of different individual coordinates by different primes still requires an independent argument to give infinitely many nonzero marked residues.
