# One explicit quotient coordinate separates every primitive ordinary layer at all other primes and clears the entire critical-value interpolant

On $A:y^2=x^3+B$ with $B=225$, over $K=\mathbf Q(\sqrt{-3})$, put
$$
             d=12\sqrt{-3}\,B,\qquad u(Z)=\frac{d}{x(Z)^3-8B}.         \tag{1}
$$
Let $p=\pi\bar\pi$ be a sufficiently large split ordinary prime and $T_b$ a primitive point of the connected $A[\pi^b]$ at the marked place. Write $\Delta=\mu_{p-1}$ on the connected line, $m=(p-1)/6$, and $n_b=mp^{b-1}$. Then $u(T_b)$ is an algebraic integer, a uniformizer of the degree-$n_b$ extension $K(T_b)^{\mu_6}$ at its unique place over $\pi$, and a unit at every other finite place. More strongly, for any two points in the union of all the primitive layers with distinct $\mu_6$-orbits,
$$
            u(T)-u(T')\text{ is a unit at every finite place away from }\pi.
                                                                         \tag{2}
$$
In particular (2) includes all three old bad characteristics and the other place over $p$. All values $u(T_b)$ have bounded absolute logarithmic height, independently of both indices.

Use the original conductor-ninety function $G$ and let $Z(T)=\sum_{a\in\Delta}G([a]T)$. Choose any four distinct positive levels and interpolate all pairs $(u(T),Z(T))$ on their $\mu_6$-orbits together with a zero of multiplicity $m$ at $X=0$. Denote by $P\in K[X]$ the unique polynomial of degree less than $m+\sum_b n_b$ satisfying these conditions. One fixed nonzero integer $D$, independent of $p$ and all the levels, clears the denominators of **every coefficient** of $P$. In addition,
$$
      \frac{\partial^{p-1}G(O)}{(p-1)!}\equiv
                 \frac{d^m}{p-1}\,[X^m]P \pmod{\pi^4}.                 \tag{3}
$$
The original CM Selmer bound and parity make valuation below four in (3) a sufficient condition for finiteness of the usual primary of $A/\mathbf Q$. The actual horizontal inputs have height $O_A(1)$ and the vertical inputs have height $\log p+O_A(1)$. The [integral tame interpolation](2026-12-13-a-global-uniformizer-supported-only-at-the-study-prime-and-an-external-denominator-free-four-layer-test-for-the-original-critical-value.md) had already bounded the denominators of its inputs. Here the Vandermonde factors also have no exterior prime support. The quotient used for this purpose keeps each individual $\mu_6$-orbit, including orbits lying in the same larger tame class.

## Good geometric separation in every residue characteristic

Let $U=(0,15)$ and take any nonzero two-torsion point $Q=(r,0)$, so $r^3=-B$. The addition law yields $x(U+Q)=-2r$, hence $x(U+Q)^3=8B$. The point $V=U+Q$ has order six. At every residue characteristic in a good model it has nonzero reduction, since at least one of its two prime components remains nonzero. The pole locus of (1) is its full $\mu_6$-orbit.

Fix any finite place and pass if necessary to a finite extension of good reduction. Such an extension exists since $j=0$. For good Weierstrass coordinates $x',y'$ write the original $x=a^2x'+c$. Its discriminant satisfies $d^2=a^{12}\Delta_{\rm good}$, so $a^6/d$ is a unit. Consider on the good model the invariant function
$$
 W(Z)=\prod_{j=0}^2 x'([\omega^j]Z)=a^{-6}(x(Z)^3-c^3).
$$
Inversion preserves $x'$ and $[\omega]$ gives the indicated permutation. This function has sole pole $O$ of order six even after reduction: each factor has a pole of order two with unit initial coefficient at $O$. It gives a degree-six morphism of the special fiber to the projective line. The six automorphisms remain distinct there; specialization of endomorphisms under good reduction is injective, also in residue characteristic two or three. The fixed function therefore has function-field degree exactly that of the group of automorphisms preserving it. It is the geometric quotient by this group. In particular its geometric fibers are precisely the unit orbits, allowing ramification. The value $W(V)$ is integral since $V$ misses $O$. As $1/u=(a^6/d)(W-W(V))$, the same geometric-quotient assertion holds for $u$ at this place.

At places where the study torsion is étale, reduction on the entire one-sided group is injective. None of the primitive labels reduces to $O$ or to the orbit of $V$, and distinct horizontal unit orbits cannot meet after reduction. This proves that the values are integral units and establishes (2). At the marked place every primitive label reduces to $O$. In $t=-x/y$ the expansion of $u$ starts with $d t^6$, with $d$ a marked unit. Thus $v_\pi(u(T_b))=1/n_b$. The CM action on the one-sided line gives the full $(\mathbf Z/p^b)^\times$ globally and locally at $\pi$. The valuation proves generation and the uniformizer assertion. For the height, either use the height comparison for a fixed rational map on torsion points or integrate its fixed logarithmic pole singularities over the primitive ideal lattice grid as in the tame interpolation. Its displacement from the finite old pole orbit is $\gg_A p^{-b/2}$ and a disk of radius $r$ contains $O_A(1+p^br^2)$ labels.

## Integrality of all coefficients and the genuine critical digit

Let $M_b$ be the monic minimal polynomial of $u(T_b)$ over $K$. It is Eisenstein at $\pi$. At all other places all roots of the different $M_b$ are mutually distinct units modulo the maximal ideal, by (2); the same holds within each level. For a uniform old integer $D$, the values $DZ(T)$ are integral at every finite place. Indeed $G$ has fixed torsion poles and a fixed vertical denominator, and at every place each labeled argument reduces away from the poles. These assertions apply after passage to good reduction and hence descend. At every place other than $\pi$, the Chinese remainder theorem for $X^m$ and the distinct linear factors over a splitting field now gives an integral representative of degree below the total. Its unique representative is $DP$.

At the marked place set $X=u(Z)$. The ring of integral $\mu_6$-invariant formal series is $\mathbf Z_p[[X]]$. For instance tame-linearize $t$ for the order-six action; $u$ has order six with unit leading coefficient and hence generates the invariant ring. The function $\mathcal Z(Z)=\sum_{a\in\Delta}G([a]Z)$ also vanishes to order at least $p-1$ in the original parameter, by scaling in the elliptic logarithm coordinate. In $X$ its first possible power is $X^m$, with coefficient
$$
            (p-1)d^{-m}\,\partial^{p-1}G(O)/(p-1)! .
$$
The integral $\mathcal Z$ evaluates to the actual $Z(T)$ on the marked primitive points. Its Weierstrass remainder modulo $X^m\prod_b M_b$ is $P$. This proves integrality there as well, and the coefficient of $X^m$ changes by a multiple of $\prod_b M_b(0)$, of valuation four. This proves (3). The vertical height estimate follows by averaging the simple old poles of $G$ and applying Jensen's inequality to the $p-1$ summands. The [original usual-primary criterion](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md) applies directly. Bounds on the archimedean size of the interpolated coefficient remain a separate question.