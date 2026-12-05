# A nearly optimal common multiplication for the fixed elliptic determinant on most primes of each window

**Proved intermediate result.** Write $P$ for a large real window bound; studied primes satisfy $P\le p<2P$, $p\equiv1\bmod4$, with the usual fixed exclusions. Fix the derivative $J\ge3$ of R35, and an integer $1\le q\le P/100$. There is one list of distinct positive rational integers $a_1,\ldots,a_M$, each dividing one positive integer $L$, such that
$$
 M\ll P(q+\log P),\qquad
 \max_i a_i/\min_i a_i\le e,\qquad
 \log L\ll\log P\,\log\log P.                                           \tag{1}
$$
For all but $P^{2/3+o(1)}$ rational primes in the window, every residue class modulo $p$ other than zero occurs at least $q$ times (and hence so does every fourth-root orbit when $p$ is split). The same list serves both original marked curves. The determinant with $b_j=L/a_j$ therefore has the characteristic-zero confluence identities of R35 (4)–(5), all the matched partial minors there are nonzero, and there are at least $q$ complete low angular layers. Every assertion requiring factorials to be $p$-units, including the adjacent-jet estimate, retains its explicit R35 hypothesis on the maximal class population and jet range. In particular $q\le P/100$ alone does not bound the maximal population below $p$. As $J$ is fixed, $J+q<p-1$ throughout the window for all sufficiently large $P$. No new nonvanishing of the original fourth digit is assumed in this construction.

### The exceptional primes for one large pool

Take $Y=(\log P)^3$ and the primes ${\cal S}$ in $[Y,2Y]$, with $K=|{\cal S}|\asymp Y/\log Y$ by the prime number theorem. We shall need every real $t$ in a **fixed** bounded interval $[-D,D]$, specified below. For a character modulo $p$, let
$$
 S_{\chi}(t)=\sum_{\ell\in{\cal S}}\chi(\ell)(\ell/Y)^{it}.
$$
Set $k=\lfloor2\log P/\log(2Y)\rfloor$. At fixed $t$, the $k$-th power is a Dirichlet polynomial in $\chi(n)$ supported on $n\le P^2$, with squared coefficient norm at most $k!K^k$. Each underlying multiset of prime factors has at most $k!$ orderings by unique factorization; summing the squares of the numbers of orderings is therefore bounded by $k!$ times their total $K^k$. The complex weights have modulus one.

For coefficients $c_n$ in this range,
$$
 \sum_{P\le p<2P}\sum_{\chi\bmod p,\ \chi\ne1}
       \left|\sum_n c_n\chi(n)\right|^2\ll P^2\sum_n|c_n|^2.
$$
For each such primitive character use its finite Gauss expansion; summing the resulting squares over primes' characters and including the principal character only on the additive Fourier side bounds the sum for each $p$ by $(p-1)/p$ times the sum of squared exponential sums at $a/p,\ 1\le a<p$. All those distinct fractions have circle spacing at least $1/(4P^2)$. The claimed bound follows from Montgomery–Vaughan, *The large sieve*, Mathematika **20** (1973), 119–134, Theorem 1 (1.4), pp. 119–120, [author text](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf), [DOI](https://doi.org/10.1112/S0025579300004708).

At each point of any fixed finite grid, the number of pairs $(p,\chi\ne1)$ with $|S_\chi(t)|>K/4$ is consequently at most
$$
 O(P^2)(16k/K)^k=P^{2/3+o(1)}.
$$
Indeed $\log(K/k)=(2+o(1))\log\log P$ and $k=(2/3+o(1))\log P/\log\log P$. The derivative of $S_\chi/K$ has modulus at most $\log 2$. Use a grid on $[-D,D]$ of spacing at most $1/(100\log2)$. Discard every prime with some exceptional grid pair. Their number satisfies the same bound, and all remaining nonprincipal character means on the full pool have modulus less than $1/3$ for all $|t|\le D$.

### A single small prime pool and distinct prime products

Put $T=\lceil100\log P\rceil$ and choose $K'=10^4T$ distinct primes uniformly without replacement from ${\cal S}$; eventually $K'<K$. With positive probability the mean on this one subpool differs from the original mean by at most $1/10$ simultaneously for the real and imaginary parts in complex modulus (for example require each component to lie within $1/20$) at every good $(p,\chi,t)$ on the grid. For completeness, expose the ordered sample one element at a time. The conditional expectation martingale for its final sum of any real coordinate has differences bounded by $2$: two possible next choices can be coupled by transposition in the remaining random permutation, changing the total by at most $2$. The elementary bounded-difference exponential inequality therefore gives failure probability at most $2\exp(-K'/3200)$ for a single real coordinate at tolerance $1/20$. The $O_D(P^2)$ grid/character pairs and both coordinates are covered by a union bound. The derivative bound still applies to this subpool. Fix a choice so that its complex mean has modulus at most $1/2$ for all the indicated $t$ and all nonprincipal characters at the good primes.

A random label $a$ is the product of a uniformly chosen $T$-element subset of these $K'$ primes. Its value uniquely specifies that subset. For $z_\ell=\chi(\ell)(\ell/Y)^{it}$, the mean of $\chi(a)(a/Y^T)^{it}$ is $e_T((z_\ell))/\binom{K'}T$. On $|u|=2T/K'$, the product $\prod_\ell(1+u z_\ell)$ has log modulus at most $T+4T^2/K'$: use $|\sum z_\ell|\le K'/2$ for the linear term and $\sum_{j\ge2}|u|^j/j\le |u|^2$ for the rest. Cauchy's coefficient bound, $\binom{K'}T\ge (K')^T e^{-T^2/K'}/T!$, and Stirling give
$$
   |\mathbf E[\chi(a)e^{it\log a}]|
       \le 3\sqrt T\,2^{-T}\exp(5T^2/K')\ll P^{-10}
       \quad (|t|\le D).                                              \tag{2}
$$
The factor $Y^{itT}$ has modulus one. In particular the products need no repeated prime in $L$.

### One common archimedean interval

Use $w(u)=(1-4u^2)(\sin(Cu)/(Cu))^4$, with its limiting value at zero. This is at most ${\bf1}_{[-1/2,1/2]}(u)$ at every real $u$. Its integral is positive for a sufficiently large fixed $C$: changing variables leaves $C^{-1}\int(\sin v/v)^4dv-4C^{-3}\int v^2(\sin v/v)^4dv$, with both integrals finite and the first positive. The Fourier transform in the $e^{itu}$ convention is integrable and supported on $[-4C,4C]$. Indeed the fourth sinc power has transform a constant times the fourfold convolution of an interval indicator, a compactly supported $C^2$ piecewise cubic. Multiplication by $u^2$ takes its second derivative up to sign and constants. Now fix $D=4C$ in the previous estimates, and write $c=\int w>0$.

Let $W_x=\Pr(|\log a-x|\le1/2)$ and $w_x=\mathbf Ew(\log a-x)$. The full support of $\log a$ is in an interval of length $T\log2$. Enlarge it by one on each end to form $I$. On $\mathbf R\setminus I$ one has $W_x=0,w_x\le0$, so $\int_I W_xdx=1,\int_I w_xdx\ge c$. Some $x\in I$ therefore has $w_x\ge(c/2)W_x+c/(2|I|)$, and $W_x\gg1/T$. The choice of $x$ uses only the single distribution of integer products.

For a good $p$, any nonzero class $v$, character orthogonality and Fourier inversion in (2) give
$$
 \Pr(a\equiv v\bmod p,\ |\log a-x|\le1/2)
      \ \ge\ \frac{w_x}{p-1}-O(\|\widehat w\|_1P^{-10}).
$$
The implied constant is absolute for this fixed $w$; dividing the $p-2$ character errors by $p-1$ loses no power. Condition on the indicated archimedean interval. The probability of each nonzero class is at least $c_1/p$ for some fixed $c_1>0$, using the simultaneous lower bounds for $w_x/W_x$ and $W_x$. The largest conditional mass of any individual integer is $\le W_x^{-1}/\binom{K'}T\ll T/\binom{K'}T$. The unconditional class mass is at most $1/(p-1)+O(P^{-10})$ by (2) at zero, hence the conditional class mass is also $O(T/p)$.

Draw $M=\lceil C_1 P(q+\log P)\rceil$ independent samples from the conditional distribution, with an absolute sufficiently large constant $C_1$. The count of each good nonzero residue is binomial of mean $\ge c_1M/(2P)$; the standard exponential Markov bound $\Pr(X<\mathbf EX/2)\le\exp(-\mathbf EX/8)$ suffices for the union over $O(P^2)$ residues and primes. The same upper-tail bound, with adjusted constant, bounds every angular class multiplicity above by $O(T(q+\log P))$ if needed. Repetitions have probability $O(M^2 T/\binom{K'}T)=o(1)$, since $M=O(P^2)$ and $\binom{K'}T\ge(K'/T)^T>P^{10}$. All the requirements thus hold simultaneously with positive probability. Fix any successful list. This is an existence proof by finite sampling, without a conjecture on least character nonresidues or on generators.

### The global divisor and the actual Taylor coefficients

Take $L=\prod_{\ell\ {\rm in\ the\ small\ pool}}\ell$; an extra factor 2 is harmless. No tested prime divides any label or $L$, and $\log L\le K'\log(2Y)=O(\log P\log\log P)$. With positive $a_i/a_j\in[e^{-1},e]$, the entrywise common polar bound of R35 becomes
$$
 \deg\operatorname{div}_\infty {\cal H}_{A,B}
 \le e^2(\deg\operatorname{div}_\infty D^J f) M^2 L^2
 \le M^2\exp(O(\log P\log\log P)).
$$
The order of $\log L$ in (1) cannot be reduced in this common-divisor construction. The number of Gaussian divisors of a positive integer $L$, up to units, is at most $\tau(L)^2$, by checking split, inert and ramified rational primes. Also $\log\tau(L)=O(\log L/\log\log L)$: split the rational factors at $\sqrt{\log L}$; the small primes contribute $O(\sqrt{\log L}\log\log L)$, and the remaining total exponent is $O(\log L/\log\log L)$. At one split prime alone coverage requires $M\ge(p-1)/4$ distinct classes, so $\log L\gg\log P\log\log P$. These estimates concern the positive common multiplication and do not assert a matching lower bound for the degree of the rational determinant after all cancellations.

Here are the finite places of the explicit Vandermonde factor. Put $x_i=a_i^4$ and $d_\ell=\#\{i:\ell\mid a_i\}$ for each source prime. Its valuation is exactly
$$
 v_\ell(V(x)V(x^{-1}))=
       2\sum_{i<j}v_\ell(a_i^4-a_j^4)-4(M-1)d_\ell .
$$
All labels are squarefree; the negative part is at most $4d_\ell(M-d_\ell)$ because the pairs divisible by $\ell$ each supply at least four to the sum. Outside the small pool the factor is integral. Hence its logarithmic denominator is at most $4M\sum_\ell d_\ell\log\ell\le4M^2 T\log(2Y)$. The bound $a_i/a_j\le e$ controls only the complex size of the pair factors. For a partition $\kappa$ of $b$, $s_\kappa(x^{-1})=L^{-4b}s_\kappa((L/a_i)^4_i)$, so $L^{4b}$ clears every Schur weight separately. R35 (6) removes the Vandermonde exactly.

Let $C_b$ denote the coefficient on the left of R35 (6). Every $C_b$, $b\ge0$, is a nonzero rational number in this construction. In fact R6 (1) shows
$$
  \operatorname{sgn}(h_{4\ell+1,d}/h_{5,d})=(-1)^{\ell-1}.
$$
The power $\bar\lambda^4$ is negative, and the real absolutely convergent Hecke value is positive: nonreal conjugate factors pair and each real local inverse Euler factor is positive. Every Schur value at positive variables is positive, by its tableau expansion. All partition terms in R35 (6) therefore have the same sign. In particular
$$
 \log|C_0|=2M^2\log(d|\lambda|/\beta)+O_{d,J}(M\log M),
$$
by the uniformly bounded above and below Hecke Euler products in R6 and the ratio of factorials $(4\ell)!/(4\ell-J)!$. Here $\beta=2\int_0^1(1-u^4)^{-1/2}du\le\pi$, directly by substituting $x=u^{-2}$ in the real period; thus the squared-order leading constant is positive on both marked curves.

For the direct transfer of the *known* native divisibilities, write $n=(p-1)/4$, $S_0=[\ell_0,\ell_0+M-1]\cap\mathbf Z$, $K_p=\#(S_0\cap n\mathbf Z)$. Each such original Taylor factor with $s=4\ell\in(p-1)\mathbf Z_{>0}$ already gives the neutral moment **exactly** after the ordinary Euler unit:
$$
 M_d(s)=\Omega_1^s\left(1-(p/d)\pi^{s+1}/p\right)
                 h_{5,d}(4\ell-J)!\,c_\ell .
$$
This is the additive projector on the nonunits and the full distribution identity of R35. Let $E=2$ in general or $E=4$ under infinite usual primary group, with integral $\Gamma_1(Y)=Y^E H_E(Y)$. Each of the first $H=\min r_u\le\lfloor M/n\rfloor$ complete layers, restricted to $r=J+h<p-1$, can be paired with a distinct $\ell\in S_0\cap n\mathbf Z$. The fully normalized shell and origin factors are then $H_E(T_r)$ and $H_E(T_s)$, respectively; their difference is divisible by $p^{1+v_p(r-s)}$. When $q=o(P)$ one has $M=o(P^2)$, so $r,s$ in this pairing are $p$-units for all sufficiently large $P$. If $H_E(0)$ is a unit then both moments have exactly $E$ digits. The common residue is the same $H_E(0)$; higher vanishing is possible, and none is assumed. The additional two guaranteed digits from the paired factors in $C_0$, summed over the window with logarithmic weights, amount to at most $O(M)$, since $K_p\le 4M/(p-1)+1$ and $\sum_{P\le p<2P}\log p=O(P)$. This accounts for the known depth increase $2\to4$, not an upper bound for the true valuation of the rational integer numerators.

More explicitly, a partition of size $b$ can remove $w$ of the original $K_p$ indices only if
$$
 b\ge w\delta+(n+1)w(w-1)/2,\qquad
 \delta=\ell_0+M-n\left\lfloor(\ell_0+M-1)/n\right\rfloor .
$$
Deleting $w$ distinct such indices requires at least distances $\delta,\delta+n,\ldots,\delta+(w-1)n$ from the first new index available above $S_0$; the $w$ distinct replacements add at least $0,\ldots,w-1$. Thus the original Taylor factors themselves already transmit $p^E$ from at least $K_p-w$ indices in each partition term, before the true factorial denominators. If $4(\ell_0+M+b)<p^2$, the factorial cost is at most $F_p(S_0)+4b/p+\sqrt b$, where $F_p(S)=\sum_{\ell\in S}\lfloor(4\ell-J)/p\rfloor$. Indeed the number of deleted indices of any kind is at most $\sqrt b$, by the minimum cost $k^2$ of moving $k$ distinct top indices into the exterior, and shifting index $x$ to $y$ changes its floor by at most $4(y-x)/p+1$. Conversely in the ratio $C_b/C_0$ the prefix through $\ell_0+M-1-b$ cancels exactly whenever $b<M$, for every partition. This removes its original neutral factors as well. The remaining at most $b$ consecutive origin positions contain at most $b/n+1$ neutral weights, and the at most $b$ consecutive exterior positions obey the same bound. The common-divisor savings and the actual nonzero fixed coefficients thus do not yet provide a net cross-prime divisibility beyond the native factors already exhibited in these Taylor products.