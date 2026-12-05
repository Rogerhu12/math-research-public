# The asymptotic size of the same marked global jet ideal

**已证明（中间结果）。** Use [R50's actual finite-$S$ rectangular ideal](R50-one-original-rectangular-ideal-for-all-ordinary-primes.md), including its native ordinary and inert divided-power lattices.

Let $m=\min(N,M)$, and let $\mathfrak b_{N,M,d}$ be the ordinary-support ideal (A) of the fixed original two-variable Kronecker germ, for $d=137$ or 219. Use the same set ${\cal P}$ of good split study primes throughout. Then, in the extended nonnegative reals,
$$
 \lim_{m\to\infty}\frac{\log {\rm N}_{K/\mathbf Q}\mathfrak b_{N,M,d}}m
  =2\sum_{\substack{p\in{\cal P}\\\Sha(E_d/\mathbf Q)[p^\infty]\ {\rm finite}}}
                 \frac{\log p}{p-1}.                                  \tag{1}
$$
The limit holds along arbitrary rectangles whose shorter side tends to infinity. Replacing the ideal by $\mathfrak b_{N,M,137}\cap\mathfrak b_{N,M,219}$ gives the same formula with the union of the two success sets. In particular a finite set of successful ordinary primes would give a positive algebraic value for the exponential of the limit, namely the finite product of the powers $p^{2/(p-1)}$ over that set (with empty product 1).

It suffices to sharpen (8) on the actual bounded-integral lattice. For every fixed $p\in{\cal P}$ and either place above it, at a finite usual prime we show
$$
 v_{\mathfrak p}(\mathfrak b_{N,M,d})=\frac m{p-1}+O_{p,d}(\log(m+2)).
                                                                    \tag{2}
$$
The upper bound is (D) and $v_p(m!)\le m/(p-1)$. The proof of the lower bound uses functions on the actual normalized two-dimensional **additive** Amice measures in R50 (4)–(5) and its native identification after (5). Define
$$
 \phi_s(x)=1_{\mathbf Z_p^\times}(x)\binom{\ell(x)}s,\qquad
 \ell(x)=\log_p\langle x\rangle/\log_p(1+p),\qquad s=0,1,2.
$$
At a finite usual prime one of the two tests
$$
 h(v,a)=\phi_2(v)\phi_0(a),\qquad h(v,a)=\phi_1(v)\phi_1(a)            \tag{3}
$$
has nonzero integral against the native marked measure. Indeed its principal Mellin series is unit times $B((1+S)^{-1}-1,T)$. There are no constant or degree-one coefficients, and its two pure coefficients agree up to the common nonzero scalar. If the $X^2$ coefficient of the actual usual line is nonzero, the first test detects it. If it vanishes then the opposite pure coefficient also vanishes, and the nonzero anticyclotomic coefficient implies the $XY$ coefficient is nonzero, detected by the second test. Translating either principal logarithmic coordinate translates a binomial polynomial by a constant; all newly introduced terms here have total degree less than two, so the original Igusa multiplier and the scalar $-\lambda_p$ in (5) preserve the conclusion. Both factors in (3) vanish on the nonunit locus and at 0, as required for the axis-subtracted germ. The marked integral is a fixed nonzero element $\tau\in W$. For every allowed $b,c$ at this $p$, the adjoint operators to $D_{b,1}^3$ and $D_{c,2}^2$ annihilate the selected test identically: in the unit coordinates they are third and second differences by $\ell(b)$ and $\ell(c)$. On nonunits the test is zero and these dilations preserve that locus. Thus (3) is one functional for the entire pooled lattice.

Here is the quantitative estimate needed for approximating these actual functionals by global finite jet functionals at $p$. If $\phi_s=\sum_{n\ge0}a_n\binom{x}{n}$, then
$$
                     v_p(a_n)\ge n/(p-1)-O_p(\log(n+2)).             \tag{4}
$$
On a unit cell $x=r+py$, $1\le r<p$, expand
$\ell(r+py)=\ell(r)+\log(1+py/r)/\log(1+p)$.
Its $y^n$-coefficient for $n>0$ has valuation $n-1-v_p(n)$. The convergent ordinary power coefficients of its binomial polynomials of degree at most two therefore have valuation at least $n-C_p\log(n+2)$ for all $n$, by multiplication and the unit $2!$. Expanding on that cell in $\binom yj$, the $j$-th local Mahler coefficient $c_j$ consequently has valuation at least $j+v_p(j!)-C'_p\log(j+2)$. Indeed $y^n=\sum_{j\le n}j!\,{n\brace j}\binom yj$ with integral Stirling numbers and the tails converge uniformly.

The global Mahler coefficients of $1_{x\equiv r\bmod p}\binom{(x-r)/p}{j}$ have generating series
$$
       \frac{T^{r+pj}(1+T)^{p-r-1}}{((1+T)^p-T^p)^{j+1}} .
$$
This is the ordinary Newton-coefficient transform $(1+T)^{-1}\sum_{x\ge0}f(x)(T/(1+T))^x$, followed by the geometric binomial sum on $x=r+py$. The denominator before its negative integral power is $1+p U(T)$ with $U\in\mathbf Z_p[T]$ of degree at most $p-1$ and zero constant. The coefficient of degree $h\ge0$ in its inverse $(j+1)$-st power has valuation at least $\lceil h/(p-1)\rceil$, uniformly in $j$, by its integral binomial expansion. At degree $n$ only $pj+r\le n$ contributes. Adding the above estimate for $c_j$ and accounting for the numerator of degree $r+pj+p-r-1$ gives
$$
 v_p(a_n)\ge \frac n{p-1}
   +\min_{0\le j\le n/p}\left(v_p(j!)-\frac{j}{p-1}
                                -O_p(\log(j+2))\right)-O(1).
$$
Legendre's digit-sum formula now proves (4), including $\phi_0$.

Truncate the two factors of (3) to Mahler degrees $N,M$, obtaining $h_{N,M}$. Its uniform error is $p^{-m/(p-1)+O_p(\log(m+2))}$, since each binomial weight is integer-valued, the coefficients are integral, and the minima of the bounds in (4) over $n>N$ and $n>M$ have these estimates. It still vanishes on both axes $v=0$ or $a=0$, since the original $\phi_s(0)=0$ is already its constant Mahler coefficient. It can therefore be evaluated on the positive $N,M$ native jet alone after the two integral Igusa coordinate substitutions. Against the actual native marked measure its value has valuation $v_p(\tau)$ for all sufficiently large $m$. Against every element of the local sum of images ${\cal I}_{N,M}\otimes W$ its valuation is at least $m/(p-1)-O_p(\log(m+2))$. For this assertion lift each integral jet preimage to an integral series, for example by zero extension in the true native coordinates, and then to the corresponding bounded Amice measure. The untruncated (3) evaluates to zero on each resulting full image measure. Its finite replacement differs by at most the uniform bound, as all these preimage measures have integral norm. Finite sums, with arbitrary integral coefficients, preserve the bound. The finite integral reads only the given jets, independent of the lifts. Applying this same linear functional to the defining inclusion for an element of (A) of minimal local valuation proves the lower bound in (2).

Finally at every infinite usual prime the exponent is identically zero by (B). For dominating all the primes in the norm computation, (D) gives the simple bound $0\le v_{\mathfrak p}(\mathfrak b_{N,M,d})/m\le4/(p-1)$ on its whole range: for $x=m/(p-1)\ge1$ we have $1+\log_p x\le x$ for study $p\ge3$; outside that range the exponent is zero. Sum over the two Gaussian primes above each split $p$. If the positive series on the right of (1) converges, the last bound on its actual support gives dominated convergence. If it diverges, summing (2) over each fixed finite subset and taking the liminf proves divergence to $+\infty$. For the ideal intersection simply take the maximum of the two local exponents; its limit is $1/(p-1)$ exactly on the union. This proves (1). It does not give an independent archimedean or algebraic value for the limit or show that its prime support is infinite.