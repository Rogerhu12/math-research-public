# R57.412. One Gaussian fixed divisor and nonzero rational extrapolations at both types of primes

Let $n=4t>0$. Use the polynomials
$$
 U_n(x)=\Im(x+i)^n,\qquad V_n(x)=(x^2+1)^n U_n(x).
$$
These are the $n$-th derivatives in $z$ at zero of the two fixed entire functions $e^{xz}\sin z$ and $e^{(x^3+x)z}\sin((x^2+1)z)$, respectively. Write $g_n,D_n$ for their positive fixed divisors on $\mathbf Z$, i.e. the gcd of each polynomial's integer values. We prove
$$
 \begin{split}
       (g_n)_{\rm odd}&=\prod_{p\equiv3\bmod4,\ p+1\mid n}p^{1+v_p(n)},\\
       (D_n)_{\rm odd}&=\prod_{p\ {\rm odd},\ p-\chi_{-4}(p)\mid n}
                                                     p^{1+v_p(n)}.       \tag{1}
 \end{split}
$$
Thus one fixed lattice and no prime-dependent choices suffice. We first give the common reference saturation for the two original curves, then substantially amplify (1) on prescribed windows. In particular under G1 failure, for every $t$ and $k\le t$, **one nonzero rational per curve using just $k$ signed ratios** has numerator divisible by the large-prime part of $D_{4t}$ to a power growing linearly in $k$. We will recover the true missing first derivative at every matched prime from the same rational extrapolations.

## Fixed divisors and the common saturation

The fixed divisor of an integral polynomial of degree $r$ is the gcd of its values on $0,\ldots,r$, equivalently the gcd of its first $r+1$ Newton coefficients (including order zero). This follows by binomial inversion and integrality of $\binom{x}{l}$ on all integers. Here it suffices to use $n$ and $3n$ values respectively.

For odd $p$ put $N=p-\chi_{-4}(p)$. At $x^2+1$ a unit modulo $p$, the ratio $a(x)=(x+i)/(x-i)$ runs over all nonidentity elements of a cyclic group of order $N$: the norm-one group in $\mathbf F_{p^2}$ in the inert case, and $\mathbf F_p^\times$ using either projection in the split case. This is the Cayley transform with inverse $i(a+1)/(a-1)$. Both polynomial valuations there are $v_p(a(x)^n-1)$. Thus the minimum on this locus is zero unless $N\mid n$. If $N\mid n$, the minimum is $1+v_p n$: lift any such $x$ by $x\mapsto x+pb$. The first-order variation of $a^N$ divided by $p$ modulo $p$ has coefficient $-2iN/(x^2+1)\ne0$ in $b$. Some lift has $v_p(a^N-1)=1$, and the binomial theorem gives the claimed valuation. At the two omitted split residues $U_n$ is a unit and $V_n$ has valuation at least $n$, sufficient since $1+v_p n\le n$. This proves (1).

No fixed finite subset of the lattice works for all $n$. For given integers $x_a$, take infinitely many $p\equiv-1$ modulo a common multiple of 8 and the absolute discriminants of all $\mathbf Q(\sqrt{x_a^2+1})$, omitting trivial fields. By Dirichlet and quadratic reciprocity all norms are then nonzero squares modulo these inert primes, apart from finitely many exceptions. Each $a(x_a)$ is a square in the norm-one group: divide $x_a+i$ by a square root of its norm, then square. At $n=(p+1)/2$ all these evaluations vanish modulo $p$, but both fixed divisors are units.

For $(d,b,\ell)=(137,1,137),(219,3,73)$ let $R_d^*(j)=Y_d(j)/(\ell^{2j+1}Y_b(j))$ with the signs of R401. Put
$$
                  L_n=\gcd(|Y_1(t)|,D_n^n).
$$
At any sufficiently large odd $p$ dividing $D_n$ this single integer has
$v_p L_n=v_p Y_1(t)=v_p Y_3(t)$.
At split primes both are units by R402. Inert primes use R404 (1),(2): the two central reference factors are units, and the common factor has valuation at most $v_p(n!)<n$. Consequently
$$
          \frac{Y_d(t)}{L_{4t}D_{4t}^q}
$$
is integral outside a fixed finite set for $q=1$, and for $q=2$ simultaneously for both rows under failure of G1. Indeed at a matched prime the valuation is precisely $v_pR_d^*(t)-q(1+v_pt)$; off the fixed divisor there is no cost. R398 gives the converse for $q=2$ on powers of each prime times its short step. Mere division of $Y_d(t)$ by $D_{4t}^2$ would not test the right order in the inert case.

In fact the one positive sequence
$$
 E_n=D_n/\gcd(D_n,n),\qquad
 Z_q(t)=\frac{Y_{137}(t)^2+E_nY_{219}(t)^2}{D_n^{2q}L_n^2}
$$
works for the union of the two lists. At a large matched prime $v_p E_n=1$, so the two numerator terms have opposite valuation parity and cannot cancel. For $q=2$ the set of primes in its reduced denominators over all $t$ coincides outside a fixed finite set with the primes sought in G1. Each such prime occurs with **unbounded** denominator exponent, by R398. Neither $D_n$ nor this construction requires factoring a sequence of rational numerators.

## Removing both phase choices before any interpolation

Fix $\pi=11+4i$ at $\ell=137$, $\pi=8+3i$ at $\ell=73$. Set $w=\pi/\bar\pi$ and
$$
         C_d(j)=\tfrac12(w^{2j}+w^{-2j})\in\mathbf Q,\qquad
         B_d(j)= C_d(j)\,R_d^*(j).
$$
Here $B_d$ is local notation only. For every sufficiently large $p$, in either splitting type, put $h=N/4,\ \epsilon=(\ell/p)$. Then
$$
                      w^{2h}\equiv\epsilon\bmod p .                      \tag{2}
$$
Indeed $w=\pi^2/\ell$; at split primes use $\pi^{p-1}\equiv1$, and at inert primes $\pi^{p+1}\equiv\ell$. This corrects the sign for both types. Moreover $C_d(j)=\Re(\pi^{4j})/\ell^{2j}$ is always a dyadic unit since either the real or the imaginary coordinate of $\pi$ is odd and the other even. Hence by R392 and R399
$$
           v_2(B_d(j)/j)=\kappa_d,\qquad \kappa_{137}=6,\quad
                                            \kappa_{219}=7.             \tag{3}
$$

For each matched $p$ there is a restricted series $F_{d,p}(v)$ with
$$
 F_{d,p}(0)=0,\qquad \operatorname{ord}_0F_{d,p}=m_{d,p},\qquad
 v_p([v^a]F_{d,p})\ge \delta_p a,\qquad \delta_p=1-8/(p-1),
$$
such that $B_d(hv)=F_{d,p}(v)$ exactly at inert primes for $v\ge1$, and up to an error of valuation $\ge4hv$ at split primes. Indeed set $u=w^{2h}/\epsilon$, so $u\in1+pO$, and take
$$
 F_{d,p}(v)=\frac{u^v+u^{-v}}2
 \begin{cases}
 Q_{0,d}(v/2)/Q_{0,b}(v/2)&p\ {\rm inert},\\
 (\epsilon\ell^{-2h})^v P_{d,0}(v)/P_{b,0}(v)&p\ {\rm split}.
 \end{cases}                                                         \tag{4}
$$
For the inert case use R404, R406. For the split case $\epsilon\ell^{-2h}\equiv1\bmod p$, and R402 (2),(3) apply, with $P$ in weight rather than Iwasawa variable. All exponentials of principal units have coefficient bounds $a-v_p(a!)$; the same bounds with slope $1-1/(p-1)$ apply to integral series in $(1+p)^v-1$ by multiplication. The asserted weaker slope is stable under products and inversion of series with unit constant. This proves the claim. Put
$$
                      L_{d,p}=F'_{d,p}(0)/h .
$$
It is zero precisely for an infinite usual primary, and these are also the limits of the rational $B_d(hp^r)/(hp^r)$.

## High powers in a specified nonzero extrapolation

Let $I=\{M,\ldots,M+k-1\}$ with $M,k\ge1$. Put
$$
 c_i=\prod_{l\in I,\ l\ne i}\frac{l}{l-i},\qquad
         A_d(t;I)=\sum_{i\in I}c_i\frac{B_d(ti)}{ti}\in\mathbf Q .
$$
The $c_i$ are integers: for $i=M+r$ they equal
$(-1)^r\binom{M+r-1}r\binom{M+k-1}{k-1-r}$.
They sum to 1 by interpolation of the constant. Thus (3) gives the **exact** valuation
$$
                  v_2 A_d(t;I)=\kappa_d.                              \tag{5}
$$
In particular neither rational can be zero, for any choice of the window.

For every sufficiently large $p\mid D_{4t}$ put $a_p=1+v_p t,\ b_p=8/(p-1)$. Then
$$
 \begin{split}
    v_p(A_d(t;I)-L_{d,p})&\ge e_p,\\
 e_p&=\min\left\{1+k a_p-(k+1)b_p+\sum_{i\in I}v_p(i),
               \ \min_{i\in I}(4ti-v_p(ti))\right\},                  \tag{6}
 \end{split}
$$
omitting the second term inside the minimum if $p$ is inert. To prove this, use $F_{d,p}(tX/h)/(tX)$, which is regular at zero with constant $L_{d,p}$. Its coefficient of degree $r$ has valuation at least $1+r a_p-(r+1)b_p$ by (4). The extrapolator kills degrees $1,\ldots,k-1$, and for every monomial of degree $\ge k$ the extrapolated value is divisible by $\prod_{i\in I}i$: divide by the monic polynomial $\prod_{i\in I}(X-i)$ over the integers and evaluate the remainder at zero. This pays the first term. Integrality of the $c_i$ and (4) pay the second for the actual Euler errors.

Write $D_{4t}^{>P}$ for the part at primes above a fixed $P$, and ${\rm num}$ for the reduced numerator. If G1 fails, choose $P$ sufficiently large. With $M=k$ one obtains for **all** $k,t\ge1$
$$
     (D_{4t}^{>P})^{\lfloor (1-8/P)k\rfloor}
        \ \mid\ \gcd_{d=137,219}\bigl|{\rm num}\,A_d(t;I)\bigr| .       \tag{7}
$$
Indeed the first term of (6) is at least $(1-8/P)k a_p$; the Euler term is at least $3tk$, and $a_p\le t$. If also $p>8(k+1)+1$, the exponent in (6) rounds up to at least $1+ka_p$. Both types contribute to these bounds on the very same rational numbers. R354 supplies unbounded $t$ with many primes of each type by applying it to $4t$.

At fixed $t$ and each sufficiently large matched $p$, taking $M=k\to\infty$, the valuations of these nonzero extrapolations tend to infinity exactly for the rows with infinite primary; on a finite row they eventually stabilize at the valuation of $L_{d,p}$. Thus (7) amplifies the failure hypothesis on a cross-prime object, not just the baseline analytic divisibility of arbitrary high differences. What is missing is a corresponding height bound small enough on a sequence of these objects.