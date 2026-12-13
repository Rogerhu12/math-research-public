# Short balanced paths of small prime isogenies compute the original quadratic moment with optimal angular denominators

Let $p=\pi\lambda$ be an ordinary prime of the original $E:y^2=x^3+225$ and let $\Delta=\mathbf F_p^\times/\mu_6$. The [first-layer formula](2026-12-13-the-native-quadratic-moment-uses-one-etale-point-three-fixed-old-functions-and-cm-division-polynomials-of-linear-degree.md) involves a table of carries $\delta_u$. The [trace-zero primitive](2026-12-13-one-cm-division-logarithmic-derivative-of-quarter-power-degree-computes-the-native-quadratic-moment-without-any-fermat-quotients.md) recovers it by cyclic inversion, and [four fixed inputs](2026-12-13-four-fixed-logarithmic-differentials-of-degree-at-most-seven-compute-the-original-quadratic-moment-at-infinitely-many-ordinary-primes.md) suffice on a rough shifted-prime family. We give positive rational path weights that remove the unknown constant in each of several edge readings simultaneously. They apply before taking the native quadratic expression, and their total absolute coefficient mass is controlled by the diameter for the chosen inputs.

For all ordinary $p\in[X,2X]$ except $O(X^{7/10})$, every angular carry can be computed with path mass $O(\log p/\log\log p)$ from rational prime isogenies of degree at most $(\log p)^{O(1)}$. In the construction the rational weights on the paths for $u$ have least possible common denominator exactly $\operatorname{ord}_{\Delta}(u)$. For any fixed $\varepsilon>0$, finitely many fixed isogenies suffice with path mass $O_\varepsilon(p^\varepsilon)$ at $\gg_\varepsilon X/\log^2 X$ ordinary primes in each sufficiently large dyadic interval.

## Balanced path formula on the genuine table

Use $T_1$, $\kappa$, the étale CM scalar $v(a)$ and the mean-zero element $\eta$ of the full first-layer residue algebra as in the cited notes. The input for a prime-to-$p$ CM integer $a$ is the function on labels
$$
     H_a(v)=v^{-1}(Na)^{-1}(D\log\Psi_a)([v]T_1),\qquad
     \xi(v)=\sigma_v\eta/\kappa .
$$
Here $v$ also denotes any numerical representative of its class. The CM transformation of the logarithmic derivative makes $H_a$ independent of the six-unit representative, and $\eta$ is six-unit invariant. The first-layer cocycle and the removal of the scalar give
$$
       \xi(v\,v(a))-\xi(v)=H_a(v)-\overline H_a,\qquad
       \overline H_a=|\Delta|^{-1}\sum_{w\in\Delta}H_a(w).             \tag{1}
$$
Thus $\delta_u/\kappa=\xi(u)-\xi(1)$. For a forward edge multiply the current label by $v(a)$ and record $H_a$ at the starting label. For a reverse edge record minus $H_a$ at the ending label. Along any word leading from $1$ to $u$, the sum of these records differs from $\delta_u/\kappa$ by $\sum_a n_a\overline H_a$, where $n_a$ are the signed exponent counts of the word.

Suppose every label $v$ has a word $s(v)$ of length at most $L$ from a fixed alphabet of generators and their inverses. For $d=\operatorname{ord}_{\Delta}(u)$ take the $d$ signed words with exponent vectors
$$
                   n_h=s(hu)-s(h),\qquad h\in\langle u\rangle ,
$$
where the notation on the right denotes exponent vectors of the indicated words. Concatenating the inverse word for $h$ and the word for $hu$ realizes this difference with length at most $2L$. Each such word reaches $u$, and $\sum_h n_h=0$ since $h\mapsto hu$ permutes the subgroup. Therefore the mean with weights $1/d$ of the true edge sums is exactly $\delta_u/\kappa$, with no scalar inputs. Its sum of absolute edge coefficients is at most $2L$. This works with the identity label as well, using the zero word. Substitution in the three-function formula computes the complete original quadratic moment modulo $p$.

There is an integral obstruction to improving the path denominators. In any rational combination of paths from $1$ to $u$ whose coefficients sum to one and whose mean exponent vector vanishes, clear a denominator $D$. The resulting integral linear combination of exponents maps under the group presentation to $u^D=1$. Hence $d\mid D$, even if negative weights and paths of arbitrary length are permitted. This is an optimality assertion for eliminating independent unknown constant edge terms by paths, irrespective of special identities between particular elliptic inputs. In particular, for a generating label any such rational path formula still uses the full denominator $|\Delta|$.

## A polylogarithmic alphabet and short positive words at density one

We give the analytic input for the first count. Take $\sigma=9/10$, $T=(\log X)^{20}$ and $x=(\log X)^{100}$. By Montgomery's density theorem for primitive Dirichlet characters the number of primes $p\in[X,2X]$ having a nonprincipal character with a zero of real part at least $\sigma$ and ordinate at most $T$ in absolute value is $O(X^{7/10})$. Indeed the density bound summed to $Q=2X$ is
$$
      \ll (Q^2T)^{3(1-\sigma)/(2-\sigma)}
                                (\log(QT))^{O(1)},
$$
whose power of $X$ here is $6/11$. Nonprincipal characters of prime modulus are primitive. See Hugh L. Montgomery, [Topics in Multiplicative Number Theory, 1971, chapter on density theorems](https://doi.org/10.1007/BFb0060851).

Fix a nonnegative nonzero smooth function $w$ supported in $(1/2,1)$. For every other prime and every nonprincipal $\chi\bmod p$, the smoothed explicit formula gives
$$
       \left|\sum_\ell (\log\ell)w(\ell/x)\chi(\ell)\right|
                         \ll x(\log X)^{-3},                           \tag{2}
$$
with the sum over primes. For clarity, start with the prime-power sum with the von Mangoldt function. Mellin inversion of $-L'/L$ and displacement of the line of integration to $\operatorname{Re}s=-1/2$ give the zero sum $-\sum_\rho x^\rho\widehat w(\rho)$ and an error $O_w(1+x^{-1/2}\log(p+2))$. The functional equation bounds the logarithmic derivative on the displaced line by $O(\log(p(|t|+2)))$, and a possible trivial zero at zero gives $O_w(1)$. The zero count in a unit height interval is $O(\log(p(|t|+2)))$ and the Mellin transform has rapid decay uniformly on the critical strip. Hence the low zeros cost $O_w(x^\sigma\log(p+2))$ and the high zeros $O_w(x T^{-2}\log(pT))$. Removing the higher prime powers costs $O_w(\sqrt{x}\log^2 x)$. These bounds give (2).

Normalize the positive weights $(\log\ell)w(\ell/x)$ to a probability measure on $\mathbf F_p^\times$. Its normalizing sum is $\asymp_w x$ by the prime number theorem. All its nonprincipal character averages are $O_w((\log X)^{-3})$. Fourier inversion shows that the distribution of a product of $k=\lceil\log(2X)/\log\log X\rceil$ independent steps assigns positive mass to **every** residue: the absolute sum of all nonprincipal contributions relative to the principal one is at most $(p-2)(C_w(\log X)^{-3})^k<1$. This gives a positive word of length $k$ for every element of $\Delta$ with generators rational primes $\ell\le x$, whose CM isogeny degrees are $\ell^2$. The analytic weights are used only to establish existence of the words. The elliptic formula itself uses just the rational weights $1/d$ above.

## Keeping the entire source alphabet fixed

Use the rough shifted-prime family from the cited four-source theorem: $\gg X/\log^2X$ ordinary primes in $[X,2X]$ have $|\Delta|=(p-1)/6$ with least prime divisor exceeding $X^{9/40}$ (a fixed positive factor in this last threshold does not affect the argument). Use $r\ge4$ distinct fixed rational primes, including $2,3,5,7$. For all but a power-saving set their images generate $\Delta$ on this family. Indeed if the first four generate a subgroup of size at most $O(X^{1-9/40})$, pigeonholing a box of exponent vectors gives a nonzero relation of sup norm $O(X^{(1-9/40)/4})$ modulo $\mu_6$. The prime-divisor count in the next paragraph bounds the number of exceptional primes by $O(X^{(1-9/40)5/4+o(1)})=o(X/\log^2X)$. A proper subgroup on the rough family has index at least the least prime divisor of $|\Delta|$, hence would be exceptional.

Let $\mathcal L\subset\mathbf Z^r$ be the lattice of exponent relations modulo $\Delta$. Outside $O_r(X^{1-c_r})$ primes, its first minimum in the sup norm exceeds $Y=X^{1/(r+1)-\delta}$ for any fixed small $\delta>0$. For any nonzero exponent vector of sup norm at most $Y$ a relation requires a marked prime over $p$ to divide one of the six nonzero differences obtained after clearing the negative exponents and subtracting a unit multiple. The logarithm of each absolute norm is $O_r(Y)$, hence the number of possible rational prime divisors in the dyadic interval is $O_r(Y/\log X+1)$. Summing over the $O_r(Y^r)$ vectors proves the exceptional-set bound. On the generating family the lattice determinant is $|\Delta|\le p$. Minkowski's second theorem then bounds its last minimum by $O_r(p/Y^{r-1})$. Independent relations of this size span a sublattice whose fundamental parallelepiped already gives a coset representative of sup norm $O_r(p/Y^{r-1})$ for every label; using a sublattice does not obstruct finding a short representative modulo the larger lattice. Thus all words can be taken of length $O_r(p^{2/(r+1)+(r-1)\delta})$. First choose $r$ large and then $\delta$ small. Removing the power-saving exceptional set from the rough family proves the stated fixed-alphabet version.

The compression controls the normalized edge coefficients before squaring in the quadratic trace. It supplies neither a uniform bound for the denominators after that square nor nonvanishing of the original aggregate at infinitely many study primes.
