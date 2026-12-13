# A sharp square-root set of actual endomorphisms and the exact exponential growth of the global original jet class

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$, $t=-x/y$, and use the original marked elliptic function $G$, regular at $O$ with $G(O)=0$. Fix a finite set $S$ of rational primes containing the bad and comparison primes and all primes in the denominators of its integral model at $O$. Enlarge $S$ by any further fixed finite set if desired. Write $R=\mathcal O[1/S]$, $J_H=tR[t]/(t^{H+1})$, and $G_H$ for the actual jet. For every split $p\notin S$ put
$$
 m_{H,p}=\lfloor H/(p-1)\rfloor,\qquad e_{H,p}=m_{H,p}+v_p(m_{H,p}!).
$$
Fix a generator $\pi_{\mathfrak p}$ of each split prime ideal. For each nonzero $\alpha\in\mathcal O$ with $|\alpha|\le5\sqrt H$ form the integral scalar and difference
$$
 c_{\alpha,H}=\prod_{\substack{\mathfrak p\mid\alpha,\ p\ {\rm split}\\p\notin S}}
           \pi_{\mathfrak p}^{\,4e_{H,p}},\qquad
 B_{\alpha,H}=c_{\alpha,H}(\sigma_\alpha-1)^4,\qquad
 \sigma_\alpha F(t)=F([\alpha]t).
$$
Define $M_H=\sum B_{\alpha,H}J_H$, $C_H=J_H/M_H$, and let $L_H$ be the order of $[G_H]$ in the finite additive group $C_H$. These definitions allow all small $\alpha$ with their actual two conjugate components. They use no chosen local generator.

At a split place over $p$ the length of the full quotient is exactly $4e_{H,p}$. At inert places it is zero. In particular no prime greater than $H+1$ occurs. The support of the actual classes as $H$ varies is exactly
$$
       \mathcal T=\{p\notin S:\ p\ {\rm split},\ d_p(G)<4\}.
$$
The original trivial-tame Mellin order at a connected mark is denoted by $d_p(G)$. Every member of $\mathcal T$ has finite entire usual $p$-primary group on $A/\mathbf Q$. The orders satisfy the following limit in the extended reals:
$$
       \boxed{\displaystyle
                \lim_{H\to\infty}\frac{\log L_H}{H}
                =\sum_{p\in\mathcal T}\frac{\log p}{p-1}.}            \tag{1}
$$
More precisely, for each $p\in\mathcal T$, uniformly as $H$ increases at fixed $p$,
$$
          v_p(L_H)=\frac{H}{p-1}+O_p(\log(H+2)).                     \tag{2}
$$
Thus superexponential growth of the order of this one original class would suffice for the main infinitude. Formula (1) pays for every denominator in its definition.

An earlier [Gaussian matrix for two curves](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R57-seventy-second-supplement-one-exact-global-gaussian-matrix-for-the-original-finite-jet-lattice.md) realizes local cubic images using CRT parameters of logarithmic size $O(H)$. The [small prime rotations](2026-12-11-generating-the-second-jet-lattice-by-small-prime-rotations-with-subexponential-loss.md) bound the loss on another moment lattice. Here the original Néron jet on $A$ has an exact fourth image, ordinary support only, optimal parameter magnitude $\asymp\sqrt H$ for scalar-weighted pure fourth differences, and the two-sided actual class estimate (2). The [elliptic Bernoulli–Hurwitz test](2026-12-09-an-elliptic-bernoulli-hurwitz-series-with-integral-coefficients-at-inert-primes-and-the-original-ordinary-fourth-order-test.md) gives a different global series supported only at ordinary certificates.

## Exact local images and optimal parameter size

At a split place $\mathfrak p$ let $g$ be a rational integer primitive modulo $p^2$ and set $T=\sigma_g-1$, acting on $J=J_H\otimes_R\mathcal O_{\mathfrak p}$. The local image of the fourth powers of all scalar unit differences is exactly $T^4J$. To see inclusion, approximate any $p$-adic unit by positive powers of $g$. The action on each finite jet is continuous, as follows in its characteristic-zero logarithm coordinate, and $TJ$ and $T^4J$ are closed. Alternatively on the nontrivial tame summands $T$ is invertible, and on the trivial summand every scalar unit acts by a binomial power of $1+T$. The determinant of $T^4$ has valuation
$$
        4\sum_{1\le n\le H}v_p(g^n-1)=4e_{H,p},                     \tag{3}
$$
by the triangular diagonal in powers of $t$ and the lifting formula. In particular $\pi_{\mathfrak p}^{4e_{H,p}}J\subset T^4J$. If $\mathfrak p\nmid\alpha$ our block therefore lands in the desired image by the unit argument. If $\mathfrak p\mid\alpha$, the scalar supplies the inclusion. A factor at the conjugate prime alone is a unit here.

For split $p\le4H$ every residue modulo $\mathfrak p$ has an Eisenstein representative $\beta$ of absolute value $\le\sqrt p$, by the covering radius of the lattice $\pi_{\mathfrak p}\mathcal O$. Choose the residue primitive. Among $\beta,\beta+\pi_{\mathfrak p}$ at least one is primitive modulo $\mathfrak p^2$: the two lifts differ by a nonzero first principal residue, and only one lift of a fixed nonzero residue is Teichmüller. Both have absolute value $\le2\sqrt p\le4\sqrt H$. The corresponding block is a unit scalar times the fourth difference of a topological generator, giving $T^4J$. For split $p>4H$ the integers of $\mathcal O$ in the disk $|\alpha|\le\sqrt H$ give more than $H$ distinct residues for large $H$. Indeed the disk contains $(2\pi/\sqrt3)H+O(\sqrt H)$ lattice points, and the difference of any two has magnitude $\le2\sqrt H<\sqrt p$. Removing zero still leaves more than $H$ residues. All nonzero residues are units. In degree $1\le n\le H$, at most $n$ are roots of $x^n-1$. Choosing a block separately for each degree yields a triangular unit minor. This is the full local image, as required by (3).

At an inert $p\le2\sqrt H$ use $\alpha=p$. Its scalar is one, and $\sigma_p-1$ is triangular invertible over $\mathcal O_p$ with diagonal $p^n-1$. For $p>2\sqrt H$, the same small disk gives more than $H$ distinct residues in $\mathbf F_{p^2}$, since a nonzero member of $p\mathcal O$ has absolute value at least $p$. Again use a triangular unit minor. This proves all claimed local images. Finitely many small $H$ may instead use the same elementary residue arguments after enlarging the fixed radius constant; the stated assertions on growth concern large $H$.

The exponent $1/2$ is necessary for any presentation by integral scalar multiples of $(\sigma_\alpha-1)^4$ required to give this full inert image. Let $p$ be inert with $m=p^2-1\le H$. Modulo $p$ truncate further at degree $m$. The tame subgroup $\mu_m$ of $\mathcal O_{K,p}^\times$ acts there and its invariant positive-jet subspace has dimension one. Indeed the tame action is semisimple and the successive monomials have characters $u^n$, $1\le n\le m$. The possible CM units act continuously on this jet: they are limits of integral multiplications, or equivalently one can extend the scalar action to $\mathcal O_{K,p}$ by finite-jet continuity. The entire local unit group commutes with the tame projector, and on the one-dimensional invariant space its action is trivial, by its top diagonal $\bar\alpha^m=1$. If all chosen $\alpha$ are units at $p$, the invariant projection of every image is therefore zero. An inert prime divisor of at least one parameter is necessary, forcing $|\alpha|\ge p$. Inert primes $p\asymp\sqrt H$ with $p^2-1\le H$ exist by the prime number theorem in the progression $2\bmod3$.

The number of blocks is $O(H)$. Their coefficients in the fixed Néron basis have archimedean log size $\le2H\log H+O(H\log\log(3H))$. Indeed the log size of $c_{\alpha,H}$ is at most $O(H)\sum_{p\mid N\alpha}\log(p)/(p-1)=O(H\log\log(3H))$. Separate primes below $\log(3H)$ by the usual prime sum and use $\log N\alpha=O(\log(3H))$ on the rest. For the fourth difference the largest substitution is $[\alpha^4]$. The logarithm and exponential of $A$ give an archimedean disk of radius $c/(1+|\alpha|^4)$ on which all five substitutions have bounded parameter. Cauchy's estimate on this disk, also for the powers up to $H$, gives the asserted bound.

## The order of the original class at every degree

Choose the same rational $g$ primitive modulo $p^2$ at both split marks, and let $Y=(\sigma_g-1)^{-4}G$, centered. Since $T^4$ is invertible on the positive jet over the fraction field, the least clearing exponent $h_H$ is exactly the nonnegative maximum of the denominator valuations of the coefficients of $Y$ through degree $H$. An integral invertible change of parameter preserves this finite coefficient norm in both directions. The two split marks give the same exponent: the curve and its logarithm are rational and $G/\sqrt{-3}$ has rational Taylor coefficients, as recorded in the Bernoulli–Hurwitz comparison. Thus $h_H=v_p(L_H)$. The local images also commute with truncation, so $L_H$ divides $L_{H+1}$.

By the [ordinary integral inverse criterion](2026-12-13-differential-independence-of-all-mixed-prime-inverses-and-the-precise-local-pole-filtration-of-the-original-source.md), or its [conductor version](2026-12-13-the-first-uncancelled-character-gives-the-exact-torsion-radius-and-one-fixed-integer-multiplier-tests-every-ordinary-study-prime.md), $h_H=0$ for all $H$ if $d_p(G)\ge4$. The primitive integral scalar version follows from the same binomial factorization of the denominator. Suppose $d=d_p(G)<4$ and write $e=p-1$. Over the ordinary unramified Igusa coefficient ring use the multiplicative coordinate $u$ and its integral additive Amice measure $\mu_G$. Let
$$
       f(x)=\mathbf1_{\mathbf Z_p^\times}\log_p^d\langle x\rangle .
$$
Its pairing with $\mu_G$ is nonzero by the definition of the central order on the units. Its degree-$H$ Mahler truncation $f_H$ in $\binom{x}{j}$ satisfies
$$
       \|f-f_H\|_\infty\le p^{-H/e+O_p(\log(H+2))},                 \tag{4}
$$
by the finite-character Mahler coefficient estimate in the [first-torsion test](2026-12-13-failure-of-the-original-ordinary-inverse-has-exactly-the-first-torsion-radius-and-is-detected-by-second-division-of-any-nontorsion-point.md). Put $\Delta f(x)=f(gx)-f(x)$. Each difference lowers the logarithmic degree on the units. Hence $\Delta^4f=0$, while $\Delta^4 f_H$ is still a polynomial of degree $\le H$, of sup norm bounded by (4).

The truncation of $Y$ defines a functional on those polynomials by pairing the $u^j$ coefficient with the $\binom{x}{j}$ coefficient. Its norm is at most $p^{h_H}$ by the finite Mahler coefficient formula. The formal equation and the finite triangular substitution give the exact equality
$$
             \langle\mu_G,f_H\rangle
                 =\langle Y,\Delta^4 f_H\rangle .
$$
The left side tends to a fixed nonzero value. This forces $h_H\ge H/e-O_p(\log(H+2))$ for every sufficiently large $H$.

For the reverse estimate write $\mu_n=\int x^n\,d\mu_G$. The coefficients of $Y$ in the ordinary coordinate are obtained by substituting $\log(1+u)$ in $\sum_{n>0}\mu_n z^n/(n!(g^n-1)^4)$. The signed Stirling coefficients satisfy $[u^j]\log(1+u)^n=n!s(j,n)/j!$ with $s(j,n)\in\mathbf Z$. Since $\mu_n$ is integral and $v_p(g^n-1)\le1+v_p(n)$, this gives $h_H\le H/e+O_p(\log(H+2))$. Together these estimates prove (2) and the support assertion. The known inequality $d_p(G)\ge2+\operatorname{corank}_{\mathbf Z_p}\Sha(A/\mathbf Q)[p^\infty]$, with even excess, proves the finiteness consequence.

Finally (3) bounds $h_H/H$ by $4p/(p-1)^2$ on the support, uniformly in $H$. If the series on the right of (1) converges, dominated convergence gives (1). If it diverges, take successively larger finite subsets of the support, use (2) on each fixed subset, and use nonnegativity for the remaining terms. This gives convergence to $+\infty$. No lower bound for the size of $\mathcal T$ is assumed or follows solely from the ambient index. The remaining arithmetic lower bound targets $L_H$ itself.
