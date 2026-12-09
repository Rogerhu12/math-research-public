# Original ramified primes in the ordinary ideal classes of the cubic resolvent

**Status.** Proved as an exact ordinary ideal-class relation for the original invariant. The density comparison is conditional on the stated class character and does not prove uniformity.

Keep the original non-CM rational curve, $p>37$, $p\equiv5\bmod12$, and the isolated-prime case of the specified global cubic class
$$
 J=a(n/m)^3,\quad a=2p^j,\quad (n,m)=1,\quad m>0,\qquad
 j=2\ (p\equiv2\bmod9),\quad j=1\ (p\equiv5\bmod9).
$$
The numerator $n$ may be negative. The original curve has potentially good reduction at $2,3,p$ (true poles are at least $2p-1$). The exponents of $2,p$ in $a$ are less than three, so none of $2,3,p$ divide $m$, and the displayed fraction has numerator $a n^3$ and denominator $m^3$ in lowest terms. Set $L=\mathbf Q(\theta)$ for the real root $\theta^3=a$. This is the actual cubic resolvent $\mathbf Q(\sqrt[3]J)$ of the four cyclic order-three subgroups of the original elliptic curve. Write $K=\mathbf Q(\sqrt{-d_K})$ for its original rotation field, $d_K>0$ squarefree. All class groups are ordinary and written additively.

As $a\equiv\pm1\bmod9$ it has a cube root in $\mathbf Q_3$. The two completions of $L$ above three are $\mathbf Q_3$ and $\mathbf Q_3(\zeta_3)$; denote their primes by $\mathfrak u_3,\mathfrak v_3$ respectively. For each $r>3$ dividing $d_K$, set
$$
        \mathfrak r=(r,n\theta-12m)\mathcal O_L .
$$
This is a degree-one prime. Then in $\operatorname{Cl}(L)/2$,
$$
         \boxed{\quad
             \sum_{\substack{r\mid d_K\\ r>3}}[\mathfrak r]
                             =\delta_3[\mathfrak v_3],\qquad
        \delta_3=[\,v_3J=3\ \text{and }J/1728\equiv1\bmod9\,].
         \quad}                                                     \tag{1}
$$
The congruence is used only for a $3$-adic unit. The formula applies to arbitrary true denominators allowed by the specified cube class.

In the rotation-field case $d_K=3D_0$, $D_0$ supported on primes $5\bmod12$, each $\mathfrak r$ is the unique degree-one prime above $r$. Its class can be tested from $(p,r)$ alone. If the sum misses the span of $[\mathfrak v_3]$, the original input is excluded for every $J$ in the displayed class, even if $p$ is the only exceptional prime. With the actual $3$-adic branch, (1) gives an equality, also when $[\mathfrak v_3]\ne0$. Odd class number makes (1) automatic.

## Factorization at the original point

The original [denominator-squareclass theorem](R1927-original-denominator-squareclass-law-and-integral-entanglement.md), (1), gives
$$
       N_{L/\mathbf Q}(n\theta-12m)
                  =a n^3-1728m^3=\pm d_K y^2,\qquad y\in\mathbf Z_{>0}.
$$
Write $\omega=n\theta-12m$. At $r>3$, $r\ne p$, the discriminant of $X^3-a$ is a unit, so its factorization over the residue field gives the primes of $L$ there. If $r$ divides $n$ or $m$, the element $\omega$ is a unit at every prime above $r$ because the two integers are coprime. Otherwise a prime dividing $\omega$ must have $\theta\equiv12m/n\bmod r$ and therefore corresponds to that unique specified linear factor. Its valuation equals $v_rN\omega$. Consequently such a prime occurs to odd exponent exactly when $r\mid d_K$, and the ideal $(r,\omega)$ then equals this prime. When $r\equiv2\bmod3$, cubing is bijective modulo $r$ and the other factor of $X^3-a$ is irreducible quadratic.

There is one prime above $p$, totally ramified. The valuation of $n\theta$ there is positive, while $12m$ is a unit. At $2$, the polynomial is Eisenstein and the normalized valuation of $n\theta$ is $1+3v_2n=v_2J$; that of $12m$ is six. The original dyadic table gives $v_2J=4$ or $v_2J\ge13$, hence the valuation of $\omega$ is respectively four or six, in either case even.

At three let $c^3=a$ in $\mathbf Q_3^\times$. The complementary ramified component has $\theta=c\zeta_3$ for either choice of the local identification. The rational component $\mathfrak u_3$ has trivial class modulo two because $(3)=\mathfrak u_3\mathfrak v_3^2$. At $\mathfrak v_3$ one has $v(3)=2$ and $v(1-\zeta_3)=1$. If $v_3n=0$ then $\omega$ is a unit, and if $v_3n\ge2$ it has valuation two. For $n=3n'$ with $3\nmid n'$, it equals $3(n'c\zeta_3-4m)$. Its valuation is three if $n'c/(4m)\equiv1\bmod3$ and two otherwise. The cube of this unit is $J/1728$; a rational $3$-adic unit has cube $1\bmod9$ exactly when it is $1\bmod3$. This proves the local indicator and then (1), by taking the class of the principal ideal of $\omega$.

## A density comparison for possible ramified primes

Fix such a prime $p$ and suppose $\chi$ is a nontrivial quadratic character of the ordinary $\operatorname{Cl}(L)$ with $\chi(\mathfrak v_3)=1$. Consider single $D_0=r$ and integral $J$ in the specified class. R1927, (7), requires $r$ to split completely in the ring class field $\Gamma$ of the Gaussian order of conductor $2p$. The original dyadic condition also requires $r\equiv1\bmod8$. Among primes $r$ satisfying these two conditions and $r\equiv2\bmod3$, exactly one half (as a relative natural density) are excluded by $\chi(\mathfrak r)=-1$ in (1). These congruences give $r\equiv5\bmod12$, and $D_0$ is unbounded among the comparison primes. The comparison concerns these named necessary local tests, without asserting the existence of an original curve for any surviving $(p,r)$. For a specified $\delta_3$, either value of $\chi(\mathfrak v_3)$ is allowed and again half the primes fail the required equality.

Here are the Galois details. Via ordinary class field theory regard $\chi$ as a character of $G_L$ and induce it to $G_\mathbf Q$ on the three embeddings of $L$. The image consists of signed permutation matrices and its permutation quotient is $S_3$, with the unique quadratic field of the cubic splitting field equal to $M=\mathbf Q(\sqrt{-3})$. The product of the three signs is a character of $G_\mathbf Q$. At every unramified rational prime $t$ its value is $\prod_{\mathfrak t\mid t}\chi(\mathfrak t)$ by the cycle decomposition of Frobenius on the embeddings. This is one because $(t)$ is principal and unramified. Chebotarev thus kills the sign-product character everywhere. The kernel over $S_3$ is an $S_3$-stable subgroup of the four even sign changes, so is trivial or the full four group (the three nonzero vectors are permuted transitively). In the first case the quadratic extension of $L$ cut out by $\chi$ is the cubic normal closure $L(\sqrt{-3})$. This is impossible: the ordinary unramified class extension splits the real place and $L(\sqrt{-3})$ complexifies it. Therefore the signed image is the entire even-sign semidirect product with $S_3$, isomorphic to $S_4$ by its action on the four even sign vectors by permutations and translations.

The Gaussian ring class number is $p-1$: the order class-number formula gives $2p(1-1/p)/2$, as $p\equiv1\bmod4$ and the unit index is two. Thus $\Gamma(\zeta_8)/\mathbf Q$ has degree prime to three and is unramified away from $2,p$. Its intersection with the $S_4$ field is trivial, since the only possible nontrivial quotient of $S_4$ of order prime to three is its sign quotient, and $M$ ramifies at three. The three displayed restrictions on $r$ ask for identity Frobenius in $\Gamma(\zeta_8)$ and a transposition in the $S_3$ quotient. Above each such transposition, the unique fixed coordinate has sign $\chi(\mathfrak r)$; two of the four even sign choices give each sign. Chebotarev in the disjoint compositum yields the stated relative density.

The [two-descent theorem on actual neighbors](R2119-two-descent-on-actual-neighbors-in-the-original-cubic-resolvent.md) uses the same field and its ordinary $2$-class rank. Its general Selmer-rank bound assumes $J$ is not a local cube at three and that the twist support has a unique prime over it. Here $J$ is a local cube at three, and the indicated ramified primes of the rotation field have a linear and a quadratic factor in the cubic resolvent. Equation (1) constrains their actual Artin elements. No assumption on the rank of the invariant-point curve is introduced. The test is conditional on the indicated ideal classes and leaves the global uniformity question open.