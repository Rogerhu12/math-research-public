# R3606 — The factorial-weight Fermat ratio at inert primes and its first coefficient as a trace over the actual CM isogeny neighbors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-factorial-weight-fermat-ratio-at-inert-primes-and-its-first-coefficient-as-a-trace-over-the-actual-cm-isogeny-neighbors.md)。以下保留全部证明正文。

# The factorial-weight Fermat ratio at inert primes and its first coefficient as a trace over the actual CM isogeny neighbors

For $n=19,37$ consider the primitive ratio
$$
 A_n(m)=\frac{L_K(D^{2m+1}\nu_n,m+1)}
              {L_K(D^{2m+1}\nu_n^{-1},m+1)},\qquad 6\mid m.
$$
The numerator at $m=0$ comes from the original rank-two curve, and the denominator there is nonzero. For sufficiently large fixed sixfold $m_*$, $a_n(m)=A_n(m)/A_n(m_*)$ is positive rational at every sufficiently large sixfold weight. At **every sufficiently large inert prime $\ell$**, the same rational sequence has
$$
              v_\ell a_n(6j!)\ \ge\ v_\ell(j!)-O_{\ell,n}(1).          \tag{1}
$$
There is a local asymptotic expansion to each fixed order, even when the binomial multiplier in the [first inert congruence](../notes/2026-12-14-the-inert-denominators-of-the-original-fermat-coefficient-test-and-a-common-congruence-between-high-and-low-central-values.md) is divisible by a large power of $\ell$. The first possibly nonzero coefficient of the normalized numerator is a single sum of primitives at **all** the distinct $j$-invariants $\ell$-isogenous to $j=0$. Its first residue after division by $\ell$ reads the actual positive weight $\ell+1$ of the same row.

Together with the [split Katz calculation and archimedean estimate](../notes/2026-12-14-bounded-classical-fermat-ratios-with-prescribed-marked-valuations-and-no-denominator-at-any-prescribed-split-prime.md), (1) implies convergence of $a_n(6j!)$ to zero at every sufficiently large finite place. For each curve one can also take a sequence bounded at the real place and tending to zero at all those finite places. The second sequence need not consist of factorial weights.

## An expansion after all high-digit factors cancel

Use the [complete Fermat rows](../notes/2026-12-14-the-complete-fermat-central-value-tables-on-one-weight-one-modular-curve-and-their-common-cuspidal-quadratic-relations.md), with $u={}_2F_1(1/12,1/12;2/3;x)$, $v={}_2F_1(5/12,5/12;4/3;x)$, $A_\xi=(1-x)^{-1/2}H_\xi$, and
$$
 D_\xi(h)=\frac{\kappa^{3h} C_\xi^{[N]}(3h)}{E_1(\omega)}
        =[x^h]\frac{A_\xi(x)}{v(x)}
                      \left(\frac{u(x)}{v(x)}\right)^{3h}.             \tag{2}
$$
Here the rescaling in (2) is common to every row. Fix a sufficiently large inert $\ell$, $b=(\ell+1)/3$, $w=\ell[x^b]u$ and $\pi$ with $\pi^b=\ell$. Valuations have $v_\ell(\ell)=1$. For $0\le s<b$, define
$$
 B(z)=(u/v)(\pi z),\quad Z(z)=B(z)-1-wz^b,\quad
 C(z)=\left(A_\xi u^{3s}/v^{3s+1}\right)(\pi z).
$$
The functions $C,Z$ converge on a disc of radius greater than one, and on one such closed disc $Z$ has norm strictly less than one. Indeed the Pochhammer full-block estimate in the linked inert calculation bounds each hypergeometric coefficient's deficit by $O(\log(2+i))$ at degree $i$. After replacing $x$ by $\pi z$ their coefficients decay geometrically. On the unit disc $v(\pi z)$ reduces to $1$, and $u(\pi z)$ to $1+wz^b$ over the residue field of the ramified extension. These reductions follow from the same first-strip estimate, including the strict inequality $i>db$ for every deficit $d$ except $i=b$, $d=1$. Consequently $v(\pi z)$ is invertible and $Z$ has norm less than one on a slightly larger disc as well. The good-prime integrality of $A_\xi$ supplies the assertion for $C$. In particular for constants $c>0$, $C_0$ independent of $k,t$,
$$
 v_\ell([z^{bt+s}]C Z^k)\ \ge\ c(k+t)-C_0.                           \tag{3}
$$

Write $h=br+s$, $M=(\ell+1)r$, $r\ge1$. By (2) and the ordinary binomial expansion,
$$
 \frac{\ell^r D_\xi(br+s)}{w^r\binom Mr}
 =\pi^{-s}\sum_{\substack{0\le k\le M\\0\le t\le r}}
 [z^{bt+s}]C Z^k\,w^{-t}
 \frac{\binom Mk\binom{M-k}{r-t}}{\binom Mr}.                         \tag{4}
$$
Terms with an impossible lower index vanish. Denote the last fraction by $K_{k,t}(r)$. Cancelling factorials gives the following rational functions of $R$, regular at zero:
$$
 K_{k,t}(R)=
 \begin{cases}
 \displaystyle\frac{\binom Rt\binom{\ell R}{k-t}}{\binom kt},&t\le k,\\[6pt]
 \displaystyle\frac{\binom Rt\binom tk}{\binom{\ell R+t-k}{t-k}},&t>k .
 \end{cases}                                                           \tag{5}
$$
At positive integral $R=r$ these formulas give zero for the terms outside the ranges in (4) as well: if $t\le r$ and $k>M$ then $k-t>\ell r$. Only $K_{0,0}$ has nonzero constant, equal to one. Its contribution to the constant of (4) is exactly $D_\xi(s)$, by (2).

Here are error bounds at arbitrary degree. Define the formal series
$$
 \mathcal F_{\xi,\ell,s}(R)
 =\pi^{-s}\sum_{k,t\ge0}[z^{bt+s}]C Z^k\,w^{-t}K_{k,t}(R),            \tag{6}
$$
by taking each individual Taylor coefficient at zero. For $m=1+\lfloor\log_\ell(1+k+t)\rfloor$ each numerator binomial with variable top in (5) is bounded by one on $|R|\le\ell^{-m}$. This follows by writing $\binom Rj=(-1)^{j-1}(R/j)\prod_{i<j}(1-R/i)$ for $j>0$, with $1\le i<j$. The denominator with variable top is a unit there by the product $\prod_{i=1}^{t-k}(1+\ell R/i)$. The constant denominator $\binom kt$ has valuation at most $m$ by counting carries. Hence $[R^d]K_{k,t}$ has valuation at least $-(d+1)m$ by the Gauss norm bound. In view of (3), (6) exists coefficient by coefficient.

Suppose $a=v_\ell(r)$ and $\ell^a/\log(2+r)\to\infty$. For every fixed $d$ we have
$$
 v_\ell\left(
 \frac{\ell^r D_\xi(br+s)}{w^r\binom Mr}
 -\sum_{i=0}^d [R^i]\mathcal F_{\xi,\ell,s}\,r^i
 \right)\ \ge\ (d+1)a-O_{\ell,\xi,s,d}(1).                            \tag{7}
$$
To see this, cut the sum at $k+t=L_d\log(2+r)$, choosing the constant $L_d$ large. On the tail the integral binomials in (4) and $v_\ell\binom Mr=O(\log(2+r))$ give the required error by (3) and $a=O(\log(2+r))$. The same tail bound holds for the finitely many Taylor coefficients by the Gauss norm estimate. On the initial range $a>m$ for large $r$. The terms of Taylor degree at least $d+1$ in (5) then cost at most $(d+2)m$ relative to valuation $(d+1)a$. The lower bound $c(k+t)-C_0$ in (3) absorbs this loss uniformly. This proves (7) without a condition on the high base-$\ell$ digits or a radius of convergence assumption on the full formal series (6).

## The actual first conductor and its primitive trace

Take $s=0$ and either rank-two target, so $C(0)=0$. Write $d_{\xi,\ell}=[R]\mathcal F_{\xi,\ell,0}$. Terms with $t=0$ vanish. For $t\ge1$ the derivative of (5) is zero for $k>t$, and otherwise equals $(-1)^{t-1}\binom tk/t$. Consequently
$$
 d_{\xi,\ell}=\sum_{t\ge1}\frac{(-1)^{t-1}}{t w^t}
                     [z^{bt}]C(z)(1+Z(z))^t
   =\operatorname{Res}_{\rm ann} C(z)\log\frac{B(z)}{wz^b}\frac {dz}{z}.
                                                                         \tag{8}
$$
Choose a circle of radius strictly between $1$ and the overconvergence radius where $\|Z\|<1$. There $\|(1+Z)/(wz^b)\|<1$, so the logarithmic expansion genuinely converges and its Laurent residue gives the displayed sum. The primitive
$$
       I_\xi(z)=\int_0^z C(t)\frac {dt}{t}
$$
is analytic on a slightly smaller overconvergent disc, with value zero at the origin. By integration by parts and the residue theorem on this disc,
$$
                    d_{\xi,\ell}=-\sum_{B(\beta)=0} I_\xi(\beta).        \tag{9}
$$
Indeed the logarithmic derivative of the argument in (8) is $B'/B-b/z$. The latter term has residue zero against $I_\xi$. The reduction of $B$ on the unit disc is $1+wz^b$, with $b$ distinct simple roots over the algebraic closure. It has these $b$ lifted roots and no more on a slightly larger closed disc by the Gauss norm and Hensel's lemma. This specifies both the roots and the sign in (9).

The values $1728\pi\beta$ are precisely the distinct level-one CM neighbors $j(E_0/L)$, for $E_0$ of invariant $j=0$ and all lines $L\subset E_0[\ell]$. We detail the identification since an equality of reductions of period lines alone would not suffice. On the orbifold chart $y^3=x=j/1728$ take the good Weierstrass family with $g_2=3y$, $g_3=\sqrt{y^3-1}$ and discriminant $27$. Choose the square root in an unramified extension. This gives a deformation parameter on the marked supersingular disc: the elliptic stabilizer acts on $y$ by the order-three rotations and the coarse local degree is three. In a horizontal Gauss–Manin basis whose initial lines are the two CM eigenspaces, the projective Hodge coordinate is, up to a nonzero constant,
$$
                    y\,v(y^3)/u(y^3).
$$
Over the complex numbers this is the Schwarz coordinate of the modular family. The basis at the origin can be chosen algebraically since the CM action splits it. The projective coordinate vanishes at the canonical Hodge line, has nonzero first derivative by Kodaira–Spencer, and the order-three action is diagonal in the two eigenlines. These properties remove the fractional-linear ambiguity except for scaling. The equality of the resulting projective formal solutions of the algebraic Gauss–Manin equation thus holds in every characteristic-zero completion. In the supersingular disc these horizontal sections give the crystalline period map, or its equivalent dual-line description. The solutions continue there by the crystalline horizontal trivialization; $u,v$ also converge for $|x|<1$ by their coefficient bounds. The canonical point is the zero coordinate, and the other eigendirection has denominator $u=0$. [Hopkins–Gross, Theorem 1, its following remark on the Picard–Fuchs equation, and remark (2) after its construction](https://arxiv.org/pdf/math/9401220)

Each actual $\ell$-isogeny out of $E_0$ has special fiber relative Frobenius up to identification of its target. Indeed a supersingular elliptic curve has a unique subgroup scheme of order $\ell$ over the algebraic closure, its Frobenius kernel. Identify the Frobenius twist of the $j=0$ model with the same curve; changing the identification acts by a CM unit. This special-fiber isogeny conjugates the unramified CM field in the rational Dieudonné module by its nontrivial automorphism, so acts between the two distinct horizontal eigenlines. The isogeny assertion of Hopkins–Gross Theorem 1 says that an **actual lift** from one point to another carries the crystalline period of the source to that of the target under the action of this special-fiber quasi-isogeny. Applying it to the actual quotient gives the opposite line in characteristic zero, hence $u(j(E_0/L)/1728)=0$.

All the quotient curves have order of conductor $\ell$, since $\ell$ is inert in $K$. The class number of this order is $(\ell+1)/3=b$: the split between scalar and nonscalar residues gives $(\ell^2-1)/(\ell-1)$ and the unit index gives $3$. The $\ell+1$ oriented lines project in triples to these $b$ distinct invariants, by the usual ideal-lattice description (a norm-$\ell$ sublattice has multiplier order of conductor $\ell$ and its extension to $\mathcal O_K$ is the original ideal up to scalar). The invariants are integral in the ring class field of degree $b$ over $K$, and all reduce to zero. At each such point $v_\ell(j/1728)\ge1/b$ since its local ramification index is at most $b$ and $\ell>3$. The first-strip estimate for $u$ shows it has no zero when $v_\ell(x)>1/b$: every positive-degree term then has positive valuation. Hence all these values have valuation $1/b$ and lie among the $b$ roots in (9). Equality of cardinalities proves the identification. Using a prime-to-$\ell$ level frame amounts to continuing the given old germ on the chosen residual disc; the orbit of its three orbifold charts gives the same $x$-germ. Formula (9) sums over coarse invariants once each.

There is a check on (8) involving only a single actual critical value:
$$
                  d_{\xi,\ell}/\ell\equiv w^{-1}D_\xi(b)\pmod\ell.      \tag{10}
$$
Here are details controlling all the terms of the infinite sum. On the closed disc of radius $\ell^{1/(2b)}$, both $C=A_\xi(\pi z)/v(\pi z)$ and $1+Z$ have norm at most one. For $v$ each coefficient with deficit $d\ge1$ occurs at $i\ge(2d+1)b$ when $\ell$ is large, by the first-strip proof and $(\ell^a-1)/3\ge(2a+1)b$ at $a\ge2$. Its constant term is one and every other scaled term has norm less than one on this disc. For $u$, coefficients of degree $i\ge2b$ have deficit at most $i/(2b)$ by the same bound at high powers and the cost of the single $\ell$-level. Subtract $(w/\ell)x^bv(x)$ from $u(x)$: the strip $b,\ldots,2b-1$ becomes integral by (4) of the linked inert calculation. In degrees $i\ge2b$ the subtracted coefficients have deficit at most $i/(2b)$ by the stated stronger bound for $v$. Division by $v$ proves the claim for $1+Z$.

Thus the $t$-th summand in (8) has valuation at least $t/2-v_\ell(t)$, which is at least two for $t\ge4$ and large $\ell$. For $t=2,3$ the coefficients through $3b$ of $u/v-(w/\ell)x^b$ are integral. To verify this extra assertion take the reverse Wronskian
$$
           (1-3x\partial_x)(u/v)=(1-x)^{-1/2}v^{-2}.
$$
The right side is integral through $3b$. The only multiple of $\ell$ amongst $1-3i$ for $0\le i\le3b$ occurs at $i=b$, and its principal part was removed by (4); the next such $i$ is $b+\ell=4b-1$. This gives valuation at least $t$ for $t=2,3$. At $t=1$ the term is $\ell w^{-1}[x^b](A_\xi/v)(u/v-(w/\ell)x^b)$. Since $A_\xi(0)=0$, the subtracted part drops out. Through degree $b-1$, $u/v$ is integral, so its $\ell$-th power is $1$ modulo $(\ell,x^b)$. This identifies the surviving coefficient with $D_\xi(b)$ modulo $\ell$, by (2). In particular (10) concerns the true weight $3b=\ell+1$.

## Returning to the primitive ratios

For $m=6j!$ take $s=0$, $h=m/3=2j!$. For every fixed sufficiently large inert $\ell$, eventually $b\mid h$, and $r=h/b$ has $\ell^{v_\ell(r)}/\log(2+r)\to\infty$ by Legendre's formula. By (7) at degree zero the difference between $\ell^rD_\xi(h)/(w^r\binom Mr)$ and $D_\xi(0)$ has valuation at least $a-O_\ell(1)$. For $\xi=\nu_n$ the constant vanishes; for $\eta=\nu_n^{-1}$ it is a unit at all sufficiently large $\ell$, by the rank-zero centre with its old factors. The entire multiplier in this assertion cancels in $D_\xi(h)/D_\eta(h)$, regardless of its valuation. In particular (9) is the first coefficient of this latter ratio times $D_\eta(0)$ on the indicated approach to zero. Relation (7) also gives its higher-order asymptotic expansion by formal division. It does not assert that any particular coefficient in (9) is nonzero.

The period and the factor $\kappa^{3h}$ in (2) cancel **exactly** in this same-weight quotient. To recover the primitive ratio one must restore the omitted Euler factors. At a passive old split prime with generator $\alpha$ a typical factor has the shape $1-c(\alpha/\bar\alpha)^m$, with a fixed nonzero algebraic $c$ of complex absolute value $1/\sqrt q$; its conjugate occurs as well. Active conductor primes have no factor to restore. At any sufficiently large inert $\ell$ all the bases here are local units, and at factorial weights their $m$-th powers tend to one. All constant factors $1-c$ are nonzero and units away from finitely many primes. More generally this remains true if $m$ is divisible by the residue orders of these finitely many local units and $v_\ell(m)$ tends to infinity. The restoring scalar therefore tends to the ratio of the weight-zero restoring factors, a unit. The fixed normalization $A_n(m_*)$ is harmless: although the individual $A_n(m)$ may have one fixed complex period, its quotient by $A_n(m_*)$ is rational, and the fixed factor relating this rational quotient to the depleted ratios is algebraic. Indeed (2) makes each same-weight depleted ratio algebraic, and restoring its old algebraic factors does the same for the primitive value; the fixed base ratio is an algebraic number in the chosen embedding. This proves (1) for the reduced rational sequence.

For the real-place conclusion fix any finite set of sufficiently large primes, including both splitting types if desired. In $[X,2X]$ impose $6\mid m$ and all the fixed residue orders for restoration, also $3b\mid m$ for the chosen inert primes. At each chosen prime require divisibility by its least power exceeding $(\log X)^2$. The resulting modulus is a fixed power of $\log X$ at most, up to a fixed constant. For each inert prime the hypothesis for (7) holds uniformly over these weights and the valuation tends to infinity. For each split prime impose also $p-1\mid m$; the primitive Katz comparison gives the exact valuation $s_{n,p}v_p(m)+c_{n,p}$ with $s_{n,p}\ge1$. The first-moment estimate (2) of the linked split calculation applies to this progression and supplies many weights with $0<A_n(m)\le1+\epsilon$. Increasing the finite set and choosing successively large $X$ gives the claimed bounded real sequence, separately for each curve. In lowest terms every fixed sufficiently large prime eventually divides the numerator to arbitrarily high order and is absent from the denominator.

The [earlier first denominator at inert primes](R3245-the-first-denominator-of-the-actual-period-primitive-is-quadratic-at-inert-primes.md) treats a half-integral-weight heat primitive and uses the support on squares to eliminate Cartier coefficients through a quadratic range. Here (7) concerns ratios of whole original Fermat central values, and (9) identifies the first coefficient of those ratios after the full binomial division. Its integrand in the $x$ coordinate is $A_\xi(x)\,dx/(xv(x))$, with the stated horizontal period. The calculation supplies this particular primitive on the residue disc. A comparison of its trace with a global algebraic-group logarithm or with the usual Selmer group at the inert prime requires further input.
