# Positive powers for both the moving field and the missing rotation index

**Proved.** In the notation and hypotheses of [the analytic Gross theorem](R2119-nonvanishing-on-the-gross-class-and-rotation-family-and-the-actual-conductor.md), allow
$$
  d=|D_K|\le p^{1/1000},\qquad C\le p^{1/32},\qquad B\le p^{1/32},
$$
with no class number restriction. Then its nonvanishing (1) holds for all sufficiently large $p$, with an absolute ineffective threshold. Consequently [the actual-curve conclusion](R2119-a-moving-rotation-field-and-exact-cancellation-of-positive-odd-shifted-contacts.md), including the cancellation of the odd positive shifted contacts, holds for
$$
 d\le p^{1/1000},\qquad (p+1)/m\le p^{3/100}
$$
in place of its two subpower bounds. The specified conditions at two, at three on the order, and on the two-part for that cancellation are unchanged. All exponents here are merely convenient.

We treat the real contribution separately for **every** rotation power. This removes any need to discard ideals above a smoothness threshold for positivity. The nonreal contribution still uses both averages.

## 1. The Euler identity

Use the notation of (4)–(10) of the analytic theorem, with $\mu=\xi_j=\nu^j\sigma$, and
$$
 \eta=(\chi_k\circ N_{K/\mathbf Q})\mu^2.
$$
Both $\eta$ and $\eta^2$ are nontrivial at $p$ since the order of the projective residue character of $\mu$ tends uniformly to infinity. Their finite characters are trivial at infinity. As usual a superscript $(S)$ deletes the rational primes in $S$ even from imprimitive series. For $\Re s>1$, the Dirichlet series of the real part (meaning $y=0$), before the factor $1/a$ and the smooth weight, is
$$
 D_j(s)=L^{(S)}(s,\chi_k)L^{(S)}(s,\chi_K)
     L_K^{(S)}(s,\eta)\,\frac{1}{\zeta^{(S)}(2s)}
     \prod_{\substack{\ell\mid d\\\ell\notin S}}
          (1+\chi_k(\ell)\ell^{-s})^{-1}.                             \tag{1}
$$
Indeed $\mathfrak a$ in (9) gives the first two factors by the real quadratic norm formula. At split primes the primitive ideal $\mathfrak c$ gives the sum of the two one-sided geometric series with their common constant counted once. The two character values are inverse, giving exactly the Hecke factor times $1-\ell^{-2s}$. At an inert prime the Hecke factor cancels the zeta correction. At a ramified prime $\mathfrak l^2=(\ell)$ so $\mu(\mathfrak l)^2=1$ and the last correction removes the leftover. Write $e(t)$ for the combined coefficients of the last two corrections. They satisfy
$$
                   \sum_t |e(t)|t^{-3/4}\le p^{o(1)}
$$
by absolute convergence of $\zeta(3/2)$ and $2^{\omega(d)}=p^{o(1)}$ up to an absolute power.

## 2. Uniform cancellation at three separate lengths

For the three $L$-series in (1) let the coefficients, with the deletions made, be $a_i(u)$, in order. For $X\ge p^{\theta_i}$ we claim
$$
 \left|\sum_{u\le X}a_i(u)\right|
 \ll X p^{-1/2000},\qquad
     (\theta_1,\theta_2,\theta_3)=(.32,.01,.63).                     \tag{2}
$$
In addition, for $X\ge p^{10}$ the sums are $O(p^3\sqrt X)$. We give details to make explicit the dependence on the varying field, the class group and the exceptional primes.

For the second series, inclusion-exclusion over the rational primes of $S$ costs $p^{o(1)}$ by $\prod_{\ell\in S}\ell\le 2pB$. The undeleted sum is bounded by $d$ by periodicity.

For the third series take an integral ideal $\mathfrak l$ of norm $w\ll\sqrt d$ in the inverse of each ordinary class. For each class sum over $\beta\in\mathfrak l$, $0<|\beta|\le R=\sqrt{wX}$, dividing by the number of units, to represent $(\beta)/\mathfrak l$. On all of $\mathcal O_K$ the summand, including the membership and coprimality tests, has the form
$$
                 g(\beta)\rho(\beta\bmod p),\qquad |g|\le1,
$$
with $\rho$ a nontrivial multiplicative character of $\mathbf F_{p^2}$, extended by zero. The function $g$ is periodic modulo $D\mathcal O_K$, $D=2wB$, prime to $p$. Indeed $w\mathcal O_K\subset\mathfrak l$. At a prime in $S$ other than $p$ the required valuation of $\beta$ equals that of $\mathfrak l$, and its unit part need only be known modulo the local conductor of $\eta$, or the prime itself for a coprimality test. The factor $2B$ is divisible by all these powers. At $p$ one has $p\nmid w$ and the conductor exponent is one. For two admissible generators use the principal quotient, whose Hecke character value is the inverse product of its ramified unit values. This proves the factorization, absorbing a class-dependent constant in $g$. It works for $\eta^2$ as well. The zero generator is counted with value zero.

By the Chinese remainder theorem the sum over a complete period modulo $pD$ vanishes. Tiling in the integral basis $1,(1+\sqrt{-d})/2$, the boundary tiles are contained in a strip of width $O(pD\sqrt d)$ about the circle. Since distinct algebraic integers have distance at least one, for $X\ge p^{10}$ this gives $O(p^3\sqrt X)$ even summed over all $O(\sqrt d\log(2d))$ classes. For the first two series the same large bound follows directly from periodicity and deletion.

It remains to treat series 1 and 3 up to $X=p^{10}$. In series 1 the model is the same with $\beta$ a positive integer at most $X$, $D=2B$, $\rho=\chi_k$ on $\mathbf F_p$, and $g$ the remaining coprimality test. Put $b_0=1,2$ respectively for series 1 and 3, $q=p^{b_0}$, and $M=X,wX$ respectively. In each ring take sets $\mathcal A,\mathcal B$ of nonzero elements of absolute value at most $p^{.22},p^{.045}$ respectively, taking positive integers for the rational case. Their sizes $A,L$ satisfy
$$
    p^{.22b_0-.0005}\ll A,\qquad p^{.045b_0-.0005}\ll L
$$
by counting in the integral basis. Their elements remain distinct and nonzero modulo $p$. Denote the disk or interval by $\Omega$. Translate by $Dab$ for every $a\in\mathcal A,b\in\mathcal B$ and average. All shifts have length $\ll p^{.29675}$, so the boundary error by unit spacing is
$$
      O(p^{.29675})\quad\hbox{or}\quad O(Rp^{.29675})
$$
respectively. This is $O(Xp^{-.01})$ even after summing over the classes. Since $g$ is unchanged, factoring out the character of $Da$ and taking absolute values bounds the translated average by
$$
  \frac1{AL}\sum_{z\in\mathbf F_q} I(z)
         \left|\sum_{b\in\mathcal B}\rho(z+b)\right|,\quad
 I(z)=\#\{(\beta,a)\in(\Omega\setminus\{0\})\times\mathcal A:
                      \beta/(Da)\equiv z\bmod p\}.
$$
In this expression $\Omega$ is intersected with the ambient ring. One has
$$
 \sum I\ll MA,\qquad \sum I^2\ll MA(1+M p^{.22b_0}/q)p^{o(1)} .
$$
For the second estimate count $\beta_1a_2\equiv\beta_2a_1$. Fix the first product with its factors. There are $O(1+Mp^{.22b_0}/q)$ possible second products by spacing $p$ in the ring. Each is nonzero of polynomial norm, with $p^{o(1)}$ factorizations by the ordinary divisor bound applied to its ideal and the bounded unit group.

Finally
$$
 \sum_z\left|\sum_{b\in\mathcal B}\rho(z+b)\right|^{24}
                  \ll qL^{12}+\sqrt q L^{24}\ll\sqrt q L^{24}.
$$
On expansion at most $O(L^{12})$ tuples have no singleton. The rest give the Weil multiplicative character bound over a finite field for a rational function with at most 24 zeros and poles and a simple zero or pole. Removing the points of cancelled factors changes each sum by at most 24. This uses the classical Weil bound, in its usual rank-one Kummer form (A. Weil, *On some exponential sums*, Proc. Natl. Acad. Sci. USA 34 (1948), 204–207). Hölder with powers $1-2/24,1/24,1/24$ on the first, second and twenty-fourth moment bounds the average by
$$
      M p^{o(1)}
        \left(\frac{\sqrt q}{MA}
             +\frac{p^{.22b_0}}{\sqrt q A}\right)^{1/24}.
$$
For the rational character the parenthesis is $O(p^{-.039})$ and for ideal characters $O(p^{-.069})$. Summing the latter over classes costs at most $p^{.001+o(1)}$ relative to $X$. This proves (2).

## 3. Replacing the weight by its value at zero

For fixed $j$ the real contribution in (6) averaged over $\lambda$ is
$$
    \sum_{u_1,u_2,u_3,t\ge1}
       \frac{a_1(u_1)a_2(u_2)a_3(u_3)e(t)}{u_1u_2u_3t}
         V\big((u_1u_2u_3t/H)^2\big).
$$
Cut off each $u_i$ below $p^{\theta_i}$ and $t$ below $p^{.01}$. For the weighted sum we may first cut all variables at $p^{10}$ with negligible error by rapid decrease, $p\ll H\le p^{1.017}$ for large $p$, and absolute convergence with any extra fixed positive power in the denominator. Up to these polynomial lengths, the total absolute harmonic weights per variable are $p^{o(1)}$ by $|a_i(u)|\le\tau(u)$ and §1. For the tail in each $u_i$ use dyadic partial summation and (2), since the total variation and supremum of the scaled weight are uniformly bounded. For $t$ the absolute estimate in §1 saves $p^{-.0025+o(1)}$. Thus the cuts cost $O(p^{-.0004})$. The same cuts in the product of the values at one cost the same by (2) and the large-$X$ estimates beyond $p^{10}$, summing each series separately.

The product of the four short lengths is $p^{.97}$, so the estimate $V(x)=P(1)+O(\sqrt x)$ replaces the weight at further cost $O(p^{-.03+o(1)})$. We have proved a real contribution
$$
                         P(1)D_j(1)+O(p^{-.0004}).                  \tag{3}
$$

## 4. A positive uniform lower bound

All the Hecke Euler factors paired by rational prime are positive on the real axis above one by anticyclotomicity. The large-$X$ argument of §2 applies to $\eta^2$ with the same deleted primes. Hence for real $s\ge1$
$$
 |(L_K^{(S)})'(s,\eta)|\ll\log^3 p,\qquad
 |L_K^{(S)}(s,\eta^2)|\ll\log^2p,
$$
by the divisor bound in harmonic sum form to $p^{10}$ and partial summation afterwards. Also $\zeta_K(1+u)\ll u^{-1}\log p$ for $0<u<1$, by periodicity of $\chi_K$ beyond $d$. For $s=1+(\log p)^{-24}$, the nonnegative trigonometric polynomial $3+4\cos x+\cos(2x)$ applied prime ideal by prime ideal to Euler logarithms gives
$$
 1\le \zeta_K(s)^3 |L_K^{(S)}(s,\eta)|^4 |L_K^{(S)}(s,\eta^2)|.
$$
It follows that $L_K^{(S)}(s,\eta)\gg(\log p)^{-77/4}$ and the cost of moving to one is $O((\log p)^{-21})$. The two rational character factors at one are each $\gg_\epsilon p^{-\epsilon}$ by Siegel's theorem, allowing also the deletions, since $\prod_{\ell\in S}(1-1/\ell)\ge p^{-o(1)}$. The remaining factors are positive and $\gg_\epsilon p^{-\epsilon}$ by (1). Thus $D_j(1)\gg_\epsilon p^{-\epsilon}$ for every fixed $\epsilon>0$, uniformly in $j$.

## 5. The other part and the actual quotient

Use the two-norm argument in §1 of the moving-field theorem. One may truncate at $2\sqrt{N\mathfrak A}\le p^{1+1/40}$ by rapid decay. For each class the box length increases by the factor $\sqrt w\ll p^{.00025}$ and remains below $p^{1+1/32}$. In the lattice proof the direction and the two possible lines are unaffected by this enlargement, using $w$ as in that theorem. The bounds for the polynomial-size coefficients and units are uniform. Thus per direction and class the weighted cost is at most $\sqrt w\,p^{-1/16+o(1)}$. Per order $t$ one has $O(Ct)$ directions in each class; the $1/\varphi(t)$ weights and divisor count give a total
$$
                \ll p^{-1/16+.00025+.0005+1/32+o(1)}
                   \ll p^{-.029}.
$$
Combining with (3) proves the claimed nonvanishing. On the actual curve the bound $24h(K)(p+1)/m$ for the kernel is $O(p^{.0305}\log p)\le p^{1/32}$ for sufficiently large $p$. The common-order result and the local conductor calculation of §3 of the moving-field theorem now apply without further losses. This gives the stated positive-power range. It does not give an upper bound on the external conductor or force a large enough order at every point.
