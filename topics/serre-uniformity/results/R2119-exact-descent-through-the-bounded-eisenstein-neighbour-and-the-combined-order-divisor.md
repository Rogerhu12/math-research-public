# Exact descent through the bounded Eisenstein neighbour and the combined order divisor

Let $M=M_d:y^2=x^3+(3d)^3$, $d=19,43,67,163$, with the rational free generator $G=G_d$ of [R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md). Take the prime index $r>3$, prime exponent $p>37$ and $B_r=Z^p>1$ of the [original reconstruction](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md). Thus $p$ is inert in $k=\mathbf Q(\sqrt{-d})$ and the non-CM curve $F_r$ has actual $p$-torsion isomorphic to that of the fixed CM reference. Use $K_0=\mathbf Q(\zeta)$, $\mathcal O=\mathbf Z[\zeta]$, $\zeta^2+\zeta+1=0$, $\pi=1+2\zeta$. Put

$$
 \delta\equiv r\pmod3,\ \delta=\pm1,\qquad n=|\delta r-1|/6,\qquad
 X=1+(r/p)^2,\quad t=\operatorname{ord}(G\bmod p),\qquad
 \beta=(r-\delta\zeta)/\pi .

$$
Write $V_j=(j^2+\delta j+1)/3$ for integers $j\equiv\delta\bmod3$.

Choose the effective constants from the [nonreal-neighbour norm and divisor gap](R2119-a-compulsory-small-prime-of-the-nonreal-cm-neighbour-norm-in-the-four-original-mordell-sequences.md) and the [linear-neighbour comparison](R2119-two-excluded-cubic-neighbour-primes-and-a-required-prime-factor-of-the-linear-neighbour.md), enlarged as needed. Let $W=\exp(C_d X)$, $\log p>C'_d W^4$. This includes all sufficiently large actual pairs in each fixed bounded-ratio range. Let $n_0$ be the entire factor of $n$ supported on primes at most $W$, write $v=n/n_0$, and take the signed choices

$$
 b=\operatorname{sgn}(\delta r-1)(v/3)n_0,\quad
 s=\delta(1+6b),\quad \alpha_s=(s-\delta\zeta)/\pi .

$$
Here $(v/3)$ denotes the nonzero residue sign modulo 3, as $v$ has no factor 3. Let $(\gamma)$ be the entire ideal factor of $(\beta)$ over rational primes at most $W$.

Then

$$
 (\gamma)=(\alpha_s),\qquad
 u=\beta/\alpha_s\in\mathcal O,\qquad
 [u]\bar G=[\bar u]\bar G=\bar G,\qquad
                       6n_0tV_s\mid r-s .                                \tag{1}

$$
Bars on points denote reduction at one geometric place over $p$; the bar on an Eisenstein integer is conjugation. The ideal equality includes all the small-norm cases of the earlier effective primitive-divisor comparison. The last divisibility keeps the multiplicities at primes common to the reduction order and the small neighbour.

In particular $6n_0t V_s\le r+|s|$ for large pairs in this window: $s=O(W)$, whereas $r^2\gg_d p$ by the fixed height bound and $B_r\ge2^p$. For fixed $D$ and $r\le Dp$ we obtain the explicit reduction-index test

$$
 [M(\mathbf F_p):\langle\bar G\rangle]
     \ \ge\ \frac{6n_0V_s\,\#M(\mathbf F_p)}{r+|s|}
     \ \ge\ \frac{6n_0V_s}{D}(1-o_{d,D}(1)).                             \tag{2}

$$
For all sufficiently large genuine pairs here $n_0>1$ by the two excluded primes in the linked linear-neighbour result, so $V_s=1+6b+12b^2\ge37$ and $6n_0V_s\ge444$. No assertion about a uniform upper bound on this reduction index is required.

The extra factor $n_0$ comes from the pointwise linear-neighbour comparison. With $e=(v/3)$, it gives $[v]\bar G=[e]\bar G$, hence $t\mid v-e$. The defining signed equations give
$r-s=6\delta\operatorname{sgn}(\delta r-1)n_0(v-e),$
so $6n_0t\mid r-s$ before the nonreal-neighbour argument begins.

## Lifting two inverse images at the same prime

The two previous comparisons give $1<N\gamma\le W$, $n_0\le W$, $6n_0t\mid r-s$, and the following signed relative norm for every divisor $h\mid\beta$ whose norm is wholly supported above $W$:

$$
 \frac{w([h]G)}{w([\bar h]G)}\equiv\pm1\bmod p,\qquad
 c=\sqrt{(3d)^3},\quad w(P)=(y(P)-c)/(y(P)+c).
                                                                    \tag{3}

$$
The congruence is of units in $k$ at its inert prime. The chosen generator $\gamma$ may initially be any associate. Put $h=\beta/\gamma$ and $a=\alpha_s$. Since $\beta-a=(r-s)/\pi\in t\mathcal O$, the actual reductions satisfy

$$
 [\gamma][h]\bar G=[a]\bar G,\qquad
 [\bar\gamma][\bar h]\bar G=[\bar a]\bar G.                            \tag{4}

$$
Here $N a=V_s\ll W^2$, and both $a$ and $\gamma$ are odd and prime to $\pi$, each coprime to its conjugate (the trace of either $\beta$ or $a$ is $-\delta$).

Work over $L=K_0k=K_0(\sqrt{3d})$, where $M$ is isomorphic to $\mathcal E:Y^2=X^3+1$ by $X=x/(3d), Y=y/c$. For a fixed geometric place above $p$ choose characteristic-zero points $P,Q$ in the fibres

$$
                       [\gamma]P=[a]G,\qquad
                   [\bar\gamma]Q=[\bar a]G                             \tag{5}

$$
reducing to $[h]\bar G,[\bar h]\bar G$, respectively. All these points are identified on the two curves over $L$. The inverse images exist with the required reductions since $p>N\gamma$ and these isogenies at a good prime are finite étale. The points in (5) are nontorsion. Their joint degree over $L$ is at most $(N\gamma)^2$. Their canonical heights equal $Na\,\widehat h(G)/N\gamma$, since an Eisenstein endomorphism multiplies canonical height by its norm.

For clarity, none of the reduced points in the quotient (3) is $O$ or $(0,\pm c)$ in (4) for our constants. The nonzero point $[3a]G$ has height $O_d(Na)$ and coordinates in $L$; if it reduced to $O$, the denominator of its abscissa would give $\log p=O_d(1+Na)$. The same holds for $[3\bar a]G$. In fact one can use $6a$ to exclude all two- and three-torsion images as well. Thus (3) may be read in these actual ordinate coordinates.

The signed congruence gives the following equality in characteristic zero:

$$
                   Y(P)=Y(Q)\qquad\hbox{or}\qquad Y(P)Y(Q)=1 .         \tag{6}

$$
Indeed these are the two cross-multiplied identities for $w(P)=\pm w(Q)$. In the field $L(P,Q)$ the height of their difference from equality is $O_d(1+Na/N\gamma)$ for each, by the fixed ordinate map and the canonical-height bound. If that difference is nonzero and has positive valuation at the chosen place above $p$, the product formula bounds $\log p$ by

$$
                 C_d\big((N\gamma)^2+N\gamma\,Na\big).

$$
Even in a ramified extension a positive valuation contributes at least $\log p/[L(P,Q):\mathbf Q]$ to the height of the inverse. The imposed $C'_dW^4$ is more than sufficient. This proves (6) while keeping both preimages at the same prime.

## Descent at the two primes of an ordinary split norm

From (6) one has $L(P)=L(Q)$. In fact if an automorphism over $L$ fixes $Q$, it fixes $Y(P)$, so its image of $P$ is $[\zeta^i]P$ for some $i$. Applying $[\gamma]$ shows that $[\zeta^i]$ fixes $[a]G$; this point is nontorsion, so $i=0$. The converse is identical with $\bar\gamma,\bar a$. The argument applies also to each $\sigma P,\sigma Q$ with $\sigma\in G_L$, either by conjugating the equality of fields or directly from the same two equations.

Every rational prime $\ell\mid N\gamma$ splits in $K_0$ and satisfies $\ell\ge7$. Let $\mathfrak l^j\parallel(\gamma)$, with $\mathfrak l\mid\ell$; then $\bar\gamma$ is a unit at $\mathfrak l$. Fix a place of $L$ over this $\mathfrak l$ using the Lie orientation $[\zeta](X,Y)=(\zeta X,Y)$. The normalized $\mathcal E$ has good ordinary reduction there, as it is the $j=0$ curve at a split prime $>3$. The isogeny $[\bar\gamma]$ has invertible differential and extends to a finite étale isogeny of the good model; this remains so if $\ell$ divides its degree via the conjugate factor. The fibre above the integral section $[\bar a]G$ is finite étale. Therefore $I_{\mathfrak l}$ fixes $Q$ and every $\sigma Q$, all of which are elements of the same fibre. By the preceding equality of fields it fixes $P$ and every $\sigma P$ as well. No normality of $L(P)/L$ is being assumed.

For any $\sigma\in G_L$, the difference $\sigma P-P$ lies in $\mathcal E[\gamma]$. Its $\mathfrak l$-primary summand is fixed by $I_{\mathfrak l}$, since the summand projectors are defined by the CM action over $L$. There are no such nonzero fixed points. To verify this, the $\mathfrak l$-part of $\mathcal E[\ell]$ is connected in the special fibre: the differential of a generator of $\mathfrak l$ vanishes modulo $\mathfrak l$, and this is an isogeny of prime degree $\ell$. Thus every geometric $\mathfrak l$-torsion point reduces to $O$. The nonzero formal $\ell$-torsion parameters have valuation $1/(\ell-1)$, normalizing $v(\ell)=1$. For instance the model $\mathcal E$ is good ordinary over $\mathbf Z_\ell$: the polynomial $[\ell](T)/T$ has constant $\ell$, terms up to degree $\ell-2$ divisible by $\ell$, and degree $\ell-1$ coefficient a unit. Its first Newton slope gives the assertion. The absolute ramification index at the chosen place in $L$ is at most two, including the possible prime $\ell=d$, and stays so in its maximal unramified extension. It is smaller than $\ell-1$. This excludes rational $\mathfrak l$-torsion over that unramified field, and therefore rational nonzero torsion of any positive $\mathfrak l$-power order there.

Applying this argument to all the distinct connected places of the factors of $\gamma$ kills every component of $\sigma P-P$. Hence $P\in \mathcal E(L)$. Reversing all orientations, or using the equality of fields, gives $Q\in\mathcal E(L)$. The same local argument in particular shows $\mathcal E[\gamma](L)=\mathcal E[\bar\gamma](L)=0$.

## Saturation of the rational generator and the combined multiplicity

Write $\Lambda=M(L)/M(L)_{\rm tors}$, identified with the normalized Mordell group modulo torsion. The image of $G$ is primitive at each $\mathfrak l\mid\gamma$. Here is the full argument. If $G\in\mathfrak l\Lambda$, apply the automorphism of $L/\mathbf Q$ which conjugates $K_0$ to obtain $G\in\bar{\mathfrak l}\Lambda$: on the original rational model it fixes $G$ and conjugates its CM action. The two ideals are coprime, so $\mathfrak l\Lambda\cap\bar{\mathfrak l}\Lambda=\ell\Lambda$. This intersection formula follows from Bézout and holds for any $\mathcal O$-module. Taking the trace of a relation $G=[\ell]U$ up to torsion down from $L$ to $\mathbf Q$ now gives $4G\in\ell(M(\mathbf Q)/{\rm tors})$. This contradicts the rational free generator assertion of R1337 since $\ell\ge7$.

From $\gamma P=aG$ in $\Lambda$ we consequently obtain $\gamma\mid a$ in $\mathcal O$. More explicitly if $v_{\mathfrak l}(a)<v_{\mathfrak l}(\gamma)$, cancel the corresponding common power of a prime generator (nonzero CM endomorphisms are injective modulo torsion) and use Bézout for the remaining coefficient of $a$ prime to $\mathfrak l$; this would put $G$ in $\mathfrak l\Lambda$. Write $a=\gamma a_0$. Then the actual algebraic equality (5) gives $P=[a_0]G$, with no torsion error because $M[\gamma](L)=0$; likewise $Q=[\bar a_0]G$.

In the second possibility of (6), both ordinates now vanish in the good special fibre at $d$. Indeed $G$ reduces there to a nonzero two-torsion point in the normalized model since $v_d(1+A^3)=1$. Both $a_0,\bar a_0$ are odd, so they permute the nonzero two-torsion. The product of the ordinates cannot equal 1. In the first possibility, $[a_0]G=[\zeta^i\bar a_0]G$; nontorsion gives $a_0=\zeta^i\bar a_0$. As $a_0\mid a$ and $(a,\bar a)=1$, this forces $a_0$ to be a unit. This proves the ideal equality with no norm exception. Choose now the generator $\gamma=a$. The lifted points just computed reduce to $[u]\bar G=[\bar u]\bar G=\bar G$, proving the pointwise assertions in (1).

For the final rational divisor consider a rational prime $\ell\mid V_s$, with $\ell^j\parallel V_s$. Above $\ell$ exactly one of the two primes divides $a=\alpha_s$, to order $j$. Both $u-1=(r-s)/(\pi a)$ and its conjugate kill $\bar G$. Write $g=v_\ell(r-s)$. At the two primes above $\ell$, their pairs of valuations are $(g-j,g)$ and $(g,g-j)$; $\pi$ is a unit at both. On the $\ell$-primary component of $\bar G$, the $\mathcal O\otimes\mathbf Z_\ell$ ideal they generate is consequently $\ell^{g-j}(\mathcal O\otimes\mathbf Z_\ell)$. It follows that $g-j\ge v_\ell(t)$. This argument includes $\ell\mid t$ and does not require that the cyclic subgroup generated by $\bar G$ itself be CM-stable: the two operators annihilate $\bar G$ in the ambient geometric torsion group. Since $b=\pm n_0$, the formula $V_s=1+6b+12b^2$ gives $(V_s,6n_0)=1$. These multiplicities together with $6n_0t\mid r-s$ give exactly $6n_0tV_s\mid r-s$. Hasse's bound on $\#M(\mathbf F_p)$ finishes (2).

For example, fix a nonzero integer $c_0$ and consider the remaining row $p\equiv r\equiv5\bmod6$, $r=p+c_0$. Here $\#M(\mathbf F_p)=p+1$, so $t\mid p+1$. This point count follows directly because cubing permutes $\mathbf F_p$, making the quadratic-character sum of $x^3+(3d)^3$ zero. In the bounded-ratio window $s$ is bounded, and $t\mid r-s$ with $t\to\infty$ forces $s=c_0-1$. As $\delta=-1$, one has $n_0=|c_0|/6$. Thus
$$|c_0|V_{c_0-1}\mid[M(\mathbf F_p):\langle\bar G\rangle].$$
This is a necessary condition on the same original row, not a bound on that reduction index.
