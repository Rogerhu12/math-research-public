# R2 — Exact ordinary convergence radius and the global ordinary denominator-mass identity

2026-12-14. **Proved intermediate theorem** for the same original fixed Bernoulli rows as R1. This strengthens R1's quantitative gap to the exact radius and converts the ordinary contribution to the *actual* common native denominator into an extended-real sum over the original deficient study primes. It does not prove that this sum diverges or that its support is infinite.

## 1. Statements

Keep the notation, actual fixed original functions, integral ordinary measure, and original norm from [R1](R1-native-bernoulli-radius-gap.md). In particular
$$H_{j,d,s}(t)=D^s V_{j,d}(t),\qquad
V_{j,d}(t)=\sum_{n\ge2} A_{d,n}(B_n/n)^j z(t)^n,\quad s\ge1.$$
Here d=137 or 219; j,s are fixed positive integers. At an eligible ordinary prime p let $\ell_d(p)$ be the order of the actual unit-restricted trivial-tame Mellin transform. Exclude the same fixed exceptional places as in R1/BernoulliNative. All p-adic radii use $|p|=p^{-1}$. Define the prefix denominator exponent
$$e_{j,d,s,p}(N)=\max\big(0,\ \max_{0\le n\le N}-v_p([t^n]H_{j,d,s})\big).$$
Zero coefficients have valuation +infinity and cause no cost.

**Local theorem.**
* If $\ell_d(p)\ge j$, H is integral (R1(a)), so e=0.
* If $\ell_d(p)<j$, then
$$R_p(H)=p^{-1/(p-1)},\qquad
\lim_{N\to\infty}\frac{e_{j,d,s,p}(N)}{N}=\frac1{p-1}. \tag{1}$$
The assertion is at the original ordinary place, not a radius of an auxiliary twist or a different tame branch.

**Global theorem.** For fixed j,s, use both original rows and let $Q_N^{\rm ord}$ be the smallest positive rational integer supported on the eligible ordinary rational primes which clears all their denominators of both original H through native degree N (at every completion of the fixed coefficient field above these primes). Let
$$\mathcal S_j=\{p\text{ eligible ordinary}:\ \min(\ell_{137}(p),\ell_{219}(p))<j\}.$$
Then the following is an identity in $[0,+\infty]$:
$$\boxed{\displaystyle
\lim_{N\to\infty}\frac{\log Q_N^{\rm ord}}{N}
=\sum_{p\in\mathcal S_j}\frac{\log p}{p-1}.} \tag{2}$$
The same identity holds with either single row. With the proven inert and fixed-exception estimates of BernoulliNative R1, the all-place common denominator has log O(N) if and only if the sum on the right of (2) converges. In particular an unconditional proof of superlinear growth of the all-place denominator for j=3 or 4 would prove the original G1. No such growth proof is provided here.

## 2. Sharper approximation on the actual residue discs

R1 §§4–6 gave the exact polynomial pairing
$$\int P\,d\rho
=L_H\big((1-p^{s-1}\tau_p)^j(b^s\tau_b-1)^jP\big), \tag{3}$$
where $\rho$ is the actual integral smoothed differentiated measure, b is a topological generator, $\tau_uP(x)=P(ux)$, and $L_H(\binom xn)$ is the actual n-th Amice coefficient. This identity holds even for nonintegral H and is only a finite polynomial pairing. If $\ell=\ell_d(p)<j$, $c$ is the valuation of the first nonzero Mellin coefficient, and
$$\psi(x)=\begin{cases}x^{-s}\binom{\log_p(x)/\log_p b}{\ell},&p\nmid x,\\0,&p\mid x,\end{cases}$$
then $(b^s\tau_b-1)^j\psi=0$ and $v_p(\int\psi\,d\rho)=c$ by R1's exact unit-mass computation. This is the same original test, not a new choice of a tame branch.

We improve only the approximation degree, preserving (3). Let $0<\alpha<1$. For a function F on $\mathbf Z_p$, expressed on each residue disc as
$$F(r+py)=\sum_{k\ge0} a_{r,k} y^k,$$
write $F\in\mathcal A_\alpha$ if the series are restricted and $v_p(a_{r,k})\ge\alpha k$ for all r,k. We use the weighted lower bound, not an assertion of analyticity on a single disc containing all residues. The shift $E F(x)=F(x+1)$ and $\delta=E-1$ preserve $\mathcal A_\alpha$: the possible translation of y by 1 preserves the bound because a degree k contribution to degree i≤k retains valuation at least $\alpha k\ge\alpha i$. All coefficientwise sums converge. The shift $\mathscr L=E^p-1$ is the finite difference for y→y+1 on each disc.

There exists an integer C depending on the fixed test and $\alpha$ such that $p^C\psi\in\mathcal A_\alpha$. Indeed on a unit disc r≠0 the log ratio is
$$\frac{\log_p(r+py)}{\log_p b}
=\frac{\log_p r}{\log_p b}
+\sum_{k\ge1}\frac{(-1)^{k+1}p^k}{k r^k\log_p b}y^k.$$
The coefficient valuations are $k-1-v_p(k)$, which exceed $\alpha k$ minus a fixed constant and tend to infinity after subtracting $\alpha k$. The series for $(r+py)^{-s}$ has coefficients of valuation at least k. The finite binomial polynomial in the log ratio has fixed denominator $\ell!$. Weighted lower bounds are preserved under multiplication, adding the constants, and finite addition. On the nonunit disc the function is zero. Thus the claimed C exists.

### Finite differences and the exact factorial gain

For every integer m≥0, $\mathscr L^m$ maps $\mathcal A_\alpha$ to the space with coefficient lower bound
$$v_p(a_{r,k})\ge\alpha k+\alpha m+v_p(m!). \tag{4}$$
For a monomial y^u its m-th finite difference has degree at most u−m, and all its coefficients are divisible by m!. The latter follows from
$$\sum_{v=0}^m(-1)^{m-v}\binom mv v^q=m!\,S(q,m),$$
where the integral Stirling number counts surjections onto an m-element labeled set after multiplying by m!. Alternatively this identity follows from the finite difference of x^q at 0 and the expansion in falling factorials. Expanding $(y+v)^u$ proves the coefficient divisibility and degree loss. For a coefficient at degree k only u≥k+m can contribute, hence (4). Passing to restricted series is justified by coefficientwise convergence.

Use the exact operator relation
$$\delta^p=\mathscr L-\sum_{i=1}^{p-1}\binom pi\delta^i. \tag{5}$$
For any n≥0, recursively replace a power $\delta^p$ by (5) in $\delta^n$, until the residual $\delta$ degree is <p. This writes $\delta^n$ as a finite sum of $a_{m,i}\mathscr L^m\delta^i$, $0\le i<p$, $pm+i\le n$, with
$$v_p(a_{m,i})\ge \frac{n-pm-i}{p-1}. \tag{6}$$
To see the inequality, track the weight pm+i in each individual expansion path. Replacement by $\mathscr L$ preserves the weight. Replacement by $\binom pi\delta^i$ loses p−i≤p−1 and adds at least one p-factor. Thus the number of p-factors is at least the total lost weight divided by p−1. Adding terms cannot weaken this minimum valuation. The recursion terminates since the residual $\delta$ exponent strictly decreases at every replacement. All operators commute.

Combine (4), (6), the preservation by $\delta^i$ and the elementary Legendre formula $v_p(m!)=m/(p-1)+O_p(\log(m+1))$. At x=0 this gives for the original test
$$\begin{aligned}
v_p(\delta^n\psi(0))
&\ge -C+\min_{pm+i\le n,\ i<p}
  \big((n-pm-i)/(p-1)+\alpha m+v_p(m!)\big)\\
&\ge \frac{n}{p-1}-(1-\alpha)\frac{n}{p}
      -O_{p,\psi,\alpha}(\log(n+2)).
\end{aligned} \tag{7}$$
Indeed $m\le n/p$ and $i<p$. In particular, for **every** fixed $0<\gamma<1/(p-1)$, choose $\alpha$ sufficiently close to 1. Absorbing the logarithmic loss in the remaining linear margin gives a constant $C_\gamma\ge0$ with
$$v_p(\delta^n\psi(0))\ge\gamma n-C_\gamma \quad(n\ge0). \tag{8}$$
No uniformity in p for this constant is claimed or needed.

For integer precision a>c choose $N_a=\lceil(a+C_\gamma)/\gamma\rceil$. The integer-valued polynomial
$$P_a(x)=\sum_{n=0}^{N_a-1}\delta^n\psi(0)\binom xn$$
agrees with $\psi$ modulo $p^a$ on $\mathbf Z_p$. This follows as in R1 from finite Newton expansion at nonnegative integers, with (8) on the omitted terms, and density/continuity. The integer-valuedness uses that $\psi$ takes integral values, even if its weighted analytic coefficients required the fixed factor $p^C$.

## 3. Exact local exponent, including the matching upper bound

Substituting $P_a$ in (3) and using the proof of R1 §6 gives
$$\min_{0\le n<N_a}v_p([t^n]H)\le c-a. \tag{9}$$
There is no loss in passing between the actual native coordinate and Amice coordinate: the integral inverse substitutions preserve the minimum through each finite jet. Since $N_a\le(a+C_\gamma)/\gamma+1$, for any sufficiently large N we may take $a=\lfloor\gamma N-C_\gamma\rfloor$ to have $a>c$ and $N_a\le N$. This proves
$$\liminf_{N\to\infty}\frac{e_{j,d,s,p}(N)}{N}\ge\gamma.$$
Let $\gamma$ increase to $1/(p-1)$.

The reverse bound is unconditional on the Mellin order. The original integral full Amice measure gives $n!A_{d,n}=\Omega^{-n}\int x^n\,d\mu$, hence $v_p(n!A_{d,n})\ge0$. For $2\le n\le M$ define the uniform Bernoulli denominator bound
$$b_p(M)=\begin{cases}
0,&M<p-1,\\
1+\lfloor\log_p(M/(p-1))\rfloor,&M\ge p-1.
\end{cases}$$
BernoulliNative R1 (6) proved $v_p(B_n/n)\ge-b_p(M)$ for odd p. It follows that the degree m coefficient of $D^s V_{j,d}$ in invariant z coordinate, for $0\le m\le N$ (zero if the original degree m+s is absent), has valuation at least
$$-v_p(m!)-j b_p(N+s)\ge-m/(p-1)-j b_p(N+s).$$
Indeed the derivative coefficient is $(m+s)! A_{d,m+s}(B_{m+s}/(m+s))^j/m!$.

The actual native formal logarithm $z(t)=\sum_{i\ge1}z_i t^i$ has $v_p(z_i)\ge-v_p(i)$ by termwise integration of the good invariant differential. For every i≥1, $v_p(i)\le(i-1)/(p-1)$: if $p^a\mid i$ then $(i-1)/(p-1)\ge1+p+\cdots+p^{a-1}\ge a$. Thus a coefficient of degree n in $z(t)^m$ has valuation at least $-(n-m)/(p-1)$, by adding the bounds for its m positive-degree factors (for m=0 use the constant 1). Consequently the *actual native* coefficient satisfies
$$v_p([t^n]H)\ge -n/(p-1)-j b_p(N+s),\qquad 0\le n\le N. \tag{10}$$
There is no factorial coordinate change with unpaid denominator in this estimate. At unramified good places the valuations are integral, giving
$$e_{j,d,s,p}(N)\le\lfloor N/(p-1)\rfloor+j b_p(N+s). \tag{11}$$
For fixed p, the second term divided by N tends to zero. Combining with (9) proves the limit in (1).

The coefficientwise radius formula and (10) give radius at least $p^{-1/(p-1)}$. Inequality (9) for arbitrarily large a gives indices tending to infinity with $-v_p([t^n]H)/n$ tending in lower limit along a subsequence to at least $\gamma$. Taking the limsup over all n and then $\gamma\uparrow1/(p-1)$ gives the matching upper radius. This completes (1). No converse from high Mellin order to usual Sha-infinity is used.

## 4. The actual global denominator-mass identity

For each p outside the fixed exceptional set, BernoulliNative R1 §3 proved that the conjugates of the original native V under the fixed marking field's Galois group differ by a root-unit multiplier and substitution $t\mapsto\zeta t$ by a fourth root of unity. The same is true of the differentiated H: in z coordinates conjugation multiplies the function by a root unit and substitutes $z\mapsto\zeta z$; differentiation adds only a root-unit factor. In native t the substitutions are exactly the same CM scaling as for V. Thus all completions above a given rational good p have the same coefficient valuations; equivalently one may take the maximum over them in the definition of the clearing exponent. No extra field of growing conductor is used.

Write $e_p(N)$ for the exponent of the minimal clearing integer for the two-row family at an eligible ordinary p. If $p\notin\mathcal S_j$, R1(a) gives $e_p(N)=0$. If $p\in\mathcal S_j$, the local theorem and the uniform upper bound (11) give
$$\lim_{N\to\infty}e_p(N)/N=1/(p-1),\qquad
e_p(N)\le\lfloor N/(p-1)\rfloor+j b_p(N+s). \tag{12}$$
The estimates show $e_p(N)=0$ for $p>N+s+1$, and all primes here are unramified in the fixed field. Thus $Q_N^{\rm ord}=\prod p^{e_p(N)}$ is the genuine minimal rational integer, not just a selected family of local factorial tests.

If the series in (2) diverges, then for each finite subset F of $\mathcal S_j$, the nonnegative contributions in (12) show
$$\liminf_{N\to\infty}\frac{\log Q_N^{\rm ord}}N\ge\sum_{p\in F}\frac{\log p}{p-1}.$$
Taking arbitrarily large finite sums proves that the extended limit is +infinity.

If the series in (2) converges, the summation limit is justified uniformly as follows. For $M\ge p-1$, writing $x=M/(p-1)\ge1$, one has $1+\lfloor\log_p x\rfloor\le x$ (use $1+k\le p^k$ for k≥0). Thus always $b_p(N+s)\le(N+s)/(p-1)$. For $N\ge1$,
$$0\le(e_p(N)/N)\log p\le[1+j(1+s)]\,\frac{\log p}{p-1}\quad(p\in\mathcal S_j).$$
The dominating series is summable, so termwise convergence in (12), or elementary truncation and uniformly small tails, proves (2). The argument works for the single-row set as well.

The inert and fixed-exception contribution to the all-place denominator is $O(N)$ in log, by BernoulliNative R1 §4 for V through $N+s$ and integral invariant differentiation at good places. At the finitely many bad places the fixed scaling bound is still linear after fixed differentiation. Therefore the all-place linear-log property is precisely equivalent to convergence of the sum in (2). This last conclusion only uses the already proven all-place estimates and fixed original field, not a conjectural upper bound for the ordinary-deficient set.

## 5. Exact remaining arithmetic statement

For j=3 or4, each prime of $\mathcal S_j$ is an actual successful research prime on at least one of the original curves by the registered usual-infinity ⇒ Mellin order at least four implication. An unconditional divergent denominator slope in (2) would therefore give infinitely many such p (indeed a divergent logarithmically weighted support). If G1 fails, $\mathcal S_3$ and $\mathcal S_4$ are finite and (2) supplies the corresponding finite constants. The converse is not valid: an infinite set of study primes can have summable $\log p/(p-1)$, and G1 does not force divergence. In particular merely proving log $Q_N=O(N)$ does not exclude G1.

This is a global arithmetic identity, not a proof of divergence. The complex factorial growth of the fixed H is compatible with rapidly growing integer numerators even if the denominators have only linear log. There is no established bridge from the complex growth to a forced superlinear denominator. The Bachmann boundary matrix also remains unconstructed on these actual original rows. G1 and G2 are still open.

Dependencies: R1 of this directory (actual test, formal pairing, unit mass, integrality); original R32; BernoulliNative R1 (6), §3 marking conjugacy, §4 inert/fixed valuations. All improved approximation, exact slope, and summation steps are proved here. No external finite-prime nonvanishing theorem is used.