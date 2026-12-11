# Jet records at the level prime, two and infinity for the isogeny tests

**Proved.** Fix a finite set of complex multiplication invariants, stable under conjugation. We extend [the weighted jet inequality](R2119-a-weighted-many-target-jet-inequality-on-the-four-point-line.md) for the tests by cyclic quotients of one elliptic curve, as in [the split-kernel argument](R2119-uniform-saving-for-all-outside-inertia-by-summing-the-split-isogeny-kernels.md). Degrees $m$ are odd, prime to $p$, and at most $p^{1/3}$. Write $E_0$ for a chosen CM curve from this set, $j_0$ its invariant, $E$ for the non-CM source with $J=j(E)$, and take $H_1\gg p^{1/3}+\log p$ in addition to the original test height and depth requirements. Use a point of order four, or separately of order five at two, and take the auxiliary degrees prime to the chosen order. Fix one local embedding at the place in question. Only matches to targets actually included in the chosen sets are counted.

* At every finite $q\nmid m$ with $w=v_q(J-j_0)>0$, after identifying the marked torsion of the two source curves locally as below, the corresponding quotient markings give usable depth at least $w/12$ for $q\ne p$. At $p$ one can use $(w/12-2)_+$.
* At infinity when $J$ is close to $j_0$ one can use log depth at least $c\log^+(1/|J-j_0|)-C$, for fixed $c>0,C$, with the period identification of torsion. In the weighted inequality a nonnegative archimedean log depth replaces $d_{xv}\log q$ at that place.

In each case the identification on torsion is simultaneous for all the indicated degrees prime to the residue characteristic, respects pairings and transports the marked $p$-basis. The constant in the inequality may depend on the finite CM set. For several charts one applies the inequality separately. The estimates concern analytic matches at $p$ and infinity, without assuming that the full integral level-$p$ cover is étale at $p$.

## 1. An alternative good parameter at two

For the prime two use the line with a point of order five,
$$
       y^2+(1-b)xy-by=x^3-bx^2,\qquad P=(0,0),
       \qquad \Delta=b^5(b^2-11b-1).
$$
Indeed, as on the four-point line, move the marked point to zero with horizontal tangent. The second and third Weierstrass coefficients are units for a good marked point away from five, since the tangent has a third intersection distinct from the point and the point is not of order two. By scaling set $a_2=a_3=-b$ and write $a_1=1-c$. The coordinates of $2P$ and $3P$ are $(b,bc)$ and $(c,b-c)$, by the tangent and chord formulas. Thus $b=c$ at order five, and conversely that equality gives order five on the smooth locus. The normalization is unique. Direct substitution gives the displayed discriminant and
$$
                  c_4=(1-6b+b^2)^2+24b(1-b).
$$
The degree of the rational $j$-map is at most twelve and it is nonconstant. The proof of the jet inequality applies with this parameter too for $p>13$: index at most twelve in projective monodromy still forces equality, the Gauss norms of $\Delta$ are one and both nonzero roots are off the complex unit circle. The pole bound for the divided derivative of order $j$ multiplied by $\Delta^j$ becomes $L+3B+7j$ in the same notation. The scalings $X=b^{-2}x,Y=b^{-3}y$ still give an integral equation at infinity. All constants remain absolute.

At $q\ne2$ use the four-point line. With the chosen auxiliary marking on a good model of $E$ after extension, the parameter $b$ is integral and $\Delta(b)$ is a unit. On the four-point line $c_4^3-j_0\Delta$ has degree six with leading coefficient a unit at odd primes. On the five-point line it is monic of degree twelve. Since $j_0$ is integral, factoring this polynomial at the given $b$ gives a root $b_0$ at distance of valuation at least $w/12$. The discriminant there is a unit as well, so the root gives a good marked model of $E_0$. The two Weierstrass families coincide modulo this depth. At $q\ne p$ all the required prime-to-$q$ torsion is identified by étaleness, and all corresponding quotients coincide modulo the same depth by base change. This gives the claimed records on the relevant chart.

## 2. The analytic disk at $p$

We may suppose $v_p(b-b_0)>2$. Over $b_0+p^2 S$ the analytic sections of the full $p$-torsion through the points at $b_0$ exist for $|S|_p<1$. Indeed over a finite extension containing the initial points apply the integral implicit-series calculation of [the divided derivative bound, §2](R2119-uniform-divided-derivatives-at-full-level-on-a-weierstrass-parameter-line.md). In a smooth local coordinate centered at a point, multiplication by $p$ has derivative $p$ times a unit into a parameter at zero. Scaling the base by $p^2$ and the local displacement by $p$ gives the solution by the formal implicit function theorem over the integers. At points reducing to zero the formal coordinate is used. A nonzero starting point there has formal parameter of valuation at most one, so the reciprocal after division by its constant term has integral coefficients in $S$. Thus the affine coordinates have coefficients bounded by $|p|^{-3}$. The zero section is kept separately. The group identities and pairings persist by uniqueness on the generic characteristic-zero formal disk and convergence. In particular the sections remain a full marking.

All prime-to-$p$ kernel and four-point markings extend already over $b_0+s$ before scaling, by étaleness over the complete local base. The quotients by these kernels exist as good families. Their normalized four-point parameters $b'$ vary integrally in $s$ by the normal form, hence $b'(b_0+p^2 S)-b'(b_0)$ is in $p^2 S\mathcal O[[S]]$. The image torsion sections are exactly the analytic sections just described in the quotient parameter, by uniqueness of the characteristic-zero continuation. Thus the divided derivatives on the quotient chart are evaluated on the correct branch.

For clarity, write $F$ for the auxiliary combination with vector $\mathbf c$ normalized as in the weighted inequality, and $B\le n$ for its basis-coordinate degree. At a target of order at least $\mu$ and the test with first nonzero derivative $r$, expansion on the quotient chart now gives
$$
  |\partial_r F(x)|_v
       \le \max_i |c_i|_v\,p^{3B+2r}
           p^{-(\mu-r)_+(v_p(b-b_0)-2)} .
$$
Indeed the coefficient of order $j$ before rescaling is at most $\max_i|c_i|_v p^{3B+2j}$ and the divided derivative uses integral binomial coefficients. The extra cost summed at the places over $p$ is at most $(3n+2r)\log p$ per test. This is absorbed by the term $O((L+n+r)H_1)$ in the weighted inequality. This proves the $p$ assertion.

## 3. The analytic disk at infinity

Fix a period $\tau_0$ for $j_0$. On a disk with compact closure in the upper half-plane centered there, the original family has period $z$ and all the marked torsion has fixed rational period coordinates. For $J$ sufficiently close there is a period $\tau$ of $E$ with
$$
                       |\tau-\tau_0|\ll |J-j_0|^{1/e},
$$
where $e$ is the finite local degree of $j$ at $\tau_0$. This follows by a local holomorphic change of coordinate. There are only finitely many chosen centers. Continue all quotients of degree $m$ on this disk via the corresponding intermediate lattices. Their reduced period heights $\operatorname{Im}\tau'$ are $O(m)$ uniformly: the original lattice has bounded area and shortest length bounded below, and the superlattice has area divided by $m$ and shortest length at least the old minimum divided by $m$. Thus $\log^+|j'|\ll m$ by the reduced-domain expansion. On the chosen parameter line this implies
$$
           \log^+|b'|+\log^+|\Delta(b')|^{-1}\ll 1+m .
$$
Indeed the poles of $b'$ and the zeros of $\Delta$ lie over the cusp, and the assertion follows by comparing local pole orders of the fixed rational functions. We use the four-point line here.

In the proof of the divided derivative bound, the polynomial over all sheets for $\Delta^r\partial_r$ gives, at a single infinite place, an upper bound for the log of the maximum of one and all row entries of
$$
                  O((L+n+r)(\log p+1+m)+\log(n(L+n+r+1))).
$$
Explicitly its $i$-th coefficient has degree at most $i(L+3n+5r)$ and coefficient maximum at most $(n(Cp)^{C(L+n+r)})^i$. Take the $i$-th root in the monic root bound and divide by $|\Delta|^r$. This holds on the whole fixed disk for every continued marking. For the combination $\partial_r F$ add the log of the maximum coefficient and $\log(n(L+1))$ for the number of terms.

The continued $\partial_r F$ on this disk vanishes at the center to order at least $(\mu-r)_+$ whenever the transported central quotient is the target of imposed order $\mu$. This uses only holomorphy of the marked quotient map, which need not have nonvanishing derivative. By the maximum principle on a disk of fixed radius $R$ the estimate at $\tau$ gains
$$
                        (\mu-r)_+\log(R/|\tau-\tau_0|)
$$
in negative log size. The remaining cost above is absorbed by $O((L+n+r)H_1)$ and the coefficient height in the weighted inequality since $m\le p^{1/3}$. The logarithm in this gain is at least the claimed log depth after decreasing the neighborhood, and we can cap the depth at that lower bound. Averaging over embeddings and accounting for lost $r$ terms proceeds exactly as for finite places. This proves the archimedean assertion.
