# Rank-uniform regulator bounds on the original Gaussian and Eisenstein twists

**Proved.** Write $J=j(E)$ for the invariant of the non-CM rational curve, $H=h(J)$ and $X=\log^+|J|_\infty$. Let $p$ be a sufficiently large actual nonsplit-normalizer prime.

* For rotation field $I=\mathbf Q(i)$ take $A_u:Y^2=X_0^3-uX_0$. In the notation of [the original Gaussian theorem](R2119-every-nontrivial-projective-gaussian-target-at-an-original-finite-or-infinite-cusp.md) put $t_0=b^{(p+1)/2-1}/\Delta$. Take **each** of
$$
 B=A_{-p t_0},\quad A_{t_0/(-p)},\quad A_{p^2/(b\Delta)} .
$$
  For $J=t^3$ also take each parameter multiplied by $(t-12)^2$.
* For rotation field $M=\mathbf Q(\zeta_3)$ take each of the five rational curves for any allowed $z=J,U,V$ of the [Eisenstein regulator theorem](R2119-a-regulator-lower-bound-at-every-rational-low-angle-of-the-actual-eisenstein-rotation.md).

Put $r=\operatorname{rank}B(\mathbf Q)$, $L_r=(r+1)^2\log(2r+2)$. Then $r\ge1$ and with an **absolute** $C$ one has
$$
            X\le \exp(C L_r)\,p\log(2p(1+H))\,\operatorname{Reg} B.          \tag{1}
$$
In particular for integral $J$, and any $0<\epsilon<1$, each curve satisfies
$$
 \operatorname{Reg} B\ge p^{1-\epsilon}
     \quad\text{or}\quad
 r\gg_\epsilon\sqrt{\log p/\log\log p}                                  \tag{2}
$$
for sufficiently large $p$ depending only on $\epsilon$. At bounded rank the lower bound is $\gg_r p/\log(2p)$. No hypothesis is imposed on analytic rank or on the order of a Tate–Shafarevich group.

## Genuine short logarithms in the signed case

Positive ranks are proved in the two cited results. Put $A=A_1$ in the Gaussian case, identify each $B$ geometrically with $A$, and measure the shortest complex logarithm in the fixed Euclidean metric of $A$; the choices differ by isometries. As in the Eisenstein case, we show that for $X>C_1p\log(2p)$ there is a nontorsion $Q\in B(\mathbf Q)$ with
$$
   \widehat h(Q)\le p^{C_2}(1+H)^{C_2},
      \qquad 0<\|\log Q\|\le p^{C_2}\exp(-X/(12p)).                 \tag{3}
$$
All constants here are absolute, and $C_1$ is chosen last. The Eisenstein case already gives (3) with its own fixed reference.

Use $n=p+1$, the signed anchor $\theta$ with $\theta(i)=i$ and $\Xi=\theta(\psi_{A,p})$ as in the Gaussian theorem. For $d=n/2,-n/2,n$, respectively up to switching the first two, its evaluation character $\chi$ is the quartic character cutting out $B$ on $G_I$. This is true also with the color mark when $J=t^3$. All exterior coefficient conjugates over $I$ have exactly this same $\chi$, since its values are in $I$. The large-cusp projection of that theorem has a normalized first coefficient at least $1/(6p)$ in modulus for a choice of signed source exponent $a=1\bmod4$ and a physical translate, with $a=d\bmod3$ if $3\mid n$. Write $m$ for its exterior-coefficient Hom. The width is $N=4p$ or $12p$. On the short cusp path from $c$ to the true marking $P$ the integral is nonzero by domination of the first term over the $O(p^C|q^{1/N}|^2)$ tail, and every coefficient-conjugate row on this path has integral $O(p^C|q^{1/N}|)$.

The [signed period calculation, §3](R2119-the-signed-four-level-mark-and-both-parts-of-the-original-gaussian-contact.md) gives on integral cycles, for $\sigma$ fixing $F=I(\zeta_{2n})$, the exterior scalar
$$
           \Xi(\sigma)^a\,\delta_p(\chi_{\rm cyc}(\sigma)),
$$
where $\delta_p$ denotes the Legendre symbol. The second factor must be retained on the **periods** despite its cancellation in the arithmetic Hom action. To descend, take also the unprojected seed for $\psi_A\Xi^{-a}$ at width $4p$. Indeed the finite factor on a primary Gaussian generator of an odd ideal prime to $p$ is its $\theta^{-a}$ value. On an arbitrary such generator $x$ it is, after division by $x$, the primary correction $\epsilon_x$ times $\theta(\epsilon_x x)^{-a}$. This factors modulo $4p$ since $\epsilon_x$ is determined modulo $(1+i)^3$. Its norm conductor times four divides $(4p)^2$, and its rational nebentype is again $\chi_{-4}\delta_p$. The theta series is nonzero by its first coefficient and cuspidal by the nontrivial infinity type. Equivalently one can use the lattice row with zero values off the units as in the signed calculation; removing Euler factors only dilates the lower-level theta series by the corresponding old operations. No dyadic projection or first-coefficient overlap for this reverse seed is needed.

Choose a nonzero normalized Manin period $G$ of this reverse seed. Such a period exists since zero relative periods would imply zero periods on all cycles. The same Gaussian lattice calculation gives $G^\sigma=\Xi(\sigma)^{-a}\delta_p(\chi_{\rm cyc}(\sigma))G$ for $\sigma$ fixing $F$: the primary correction of $\bar u_\sigma^{-1}$ is one, and $\theta(\bar u_\sigma^{-1})=\theta(u_\sigma)\delta_p(Nu_\sigma)$ on the reference division scalar. Both signs thus cancel in $Gm$. The period coordinates detect Hom, so $Gm$ has exterior coefficients in $F$. The common denominators of $G$ and of all periods of $m$ are polynomial in $p$, and $|G|$ and all its conjugates are at most polynomial: the fixed Gaussian $E_1^*$ has at most a simple pole at lattice points, nonzero $4N$-division arguments have distance $\gg 1/p$ from the lattice, and each Manin symbol uses a finite Fourier transform calculation of polynomial size as in the signed theorem.

For $0\le j<[F:I]$, take $b_0\operatorname{Tr}_{F/I}(\zeta_{2n}^j Gm)$, with an integer $b_0\le p^C$ clearing the common period denominators. These are actual geometric homomorphisms to $A$ by the integral period criterion. At least one integral on our path is nonzero: the matrix of powers of the distinct conjugates of $\zeta_{2n}$ is invertible, and the identity term is $G$ times the nonzero integral. This uses linear combinations of integrals on the same path, not conjugation of an integral. Each integral is bounded by $p^C\exp(-X/(12p))$.

The height proof of [the three-source theorem, §2](R2119-three-cm-sources-for-a-single-actual-eisenstein-character-and-the-height-at-infinity.md) applies to these traces. In detail, its degree estimate integrates over $O(N^3)$ translates with the Gaussian expansion bounded by a polynomial times $\sum_{\alpha\ne0}|\alpha|\exp(-2\pi|\alpha|^2\operatorname{Im}\tau/N)$ on the fixed dual lattice. Thus the degrees are polynomial. The differential coefficients up to any polynomial cutoff have polynomially bounded conjugates and polynomial common denominator by the signed slash formula and the bound for $G$. Formal integration costs the index, and the same Laurent elimination with the fixed $x_A$-series and the integral $j$-series gives the relation of polynomial bidegree and logarithmic height $p^{O(1)}$ as in that proof. The specialized points have canonical height $\ll p^C(1+H)$.

By the arithmetic action these maps are defined over $I(A[12p])$. Their values at $P-c$ belong to the compositum with $I(E[12p])$ (enlarge the fixed part if needed). Modulo torsion the values transform by $\chi$ under $G_I$, by the actual projection formula and Manin–Drinfeld. The two inert Linnik primes from the Gaussian theorem give a common torsion annihilator of size $p^{O(1)}$ over this field: the outside matrices square to the negative determinant at $p$ and the fixed low levels have bounded exponent, so reduction into the two finite residue fields suffices. Multiplying by this integer makes the transformation exact. The nonzero integral remains shorter than a shortest nonzero period, so the corresponding point is nontorsion. Untwist to $Q'\in B(I)$. Writing $c_\infty$ for complex conjugation, the rational points
$$
                 Q'+c_\infty Q',\qquad [i](Q'-c_\infty Q')
$$
cannot both be torsion. Conjugation and units preserve the chosen distance. This proves (3).

## Keeping the rank in the estimate

All targets in either family identify with one of two fixed curves over fields of absolutely bounded degree. Consequently torsion orders and the reciprocal of the smallest positive canonical height are bounded absolutely by Northcott on the references. With length $\sqrt{\widehat h}$ and successive minima $\lambda_i$, Minkowski's second theorem gives
$$
   \prod_i\lambda_i\le(C\sqrt r)^r\sqrt{\operatorname{Reg}B},
       \qquad \operatorname{Reg}B\ge \exp(-C r\log(2r)).
$$
For a saturated flag basis as in §2 of the Eisenstein regulator theorem we can take lengths $\le 2^i\lambda_i$: reduce a lift of a primitive generator in each new dimension by the earlier basis vectors, adding at most half their total length to a perpendicular part of length $\le\lambda_i$. Hence
$$
 \prod_i(1+\widehat h(P_i))\le\exp(Cr^2)\operatorname{Reg} B,\qquad
 \max_i |m_i|\le\exp(Cr^2)\sqrt{\widehat h(Q)}
$$
for $Q=\sum_i m_iP_i$ modulo torsion, by the covolume formula for the coefficients and the lower bound on lengths.

Use É. Gaudron, [*Formes linéaires de logarithmes effectives sur les variétés abéliennes* (2006), pp. 706–709, Theorem 3.1](https://lmbp.uca.fr/~gaudron/art5.pdf#page=8), precisely as in the Eisenstein regulator theorem. Take $g=r+2$ reference factors, two for a period basis, the others for bounded principal logarithms of the image of $P_i$; use the integral linear form for a shortest logarithm of a fixed torsion-killing multiple of $Q$. The two added coefficients satisfy the same bound up to $O(r+1)$ and an additive constant since the logarithms are bounded. The graph of the tangent quotient by the linear hyperplane has codimension one; the additive logarithm and auxiliary subgroup are zero. Hypothesis (1) of that theorem holds since a connected subgroup within the graph constraint has zero additive part and its abelian part maps to zero by the integral linear form, while the image of the point tuple is nontorsion.

Here are the rank costs in (8)–(11) of that theorem. Its degree $D$ is bounded and its $h_F$ is the **maximum** of the individual adjusted heights. With $\mathfrak e=\exp(1)$, the least $\log a_i$ is fixed by the period coordinates and the remaining ones can be taken to be $C(1+\widehat h(P_i))$ in increasing order. Thus the integer $a$ is absolutely bounded. In (8) the additive point is zero, so the long maximum uses only the height of the unit vector in a trivial summand, equal to zero. The hyperplane height is at most the logarithm of the largest absolute coefficient plus $O(g+\log g)$ by the primitive normal vector in the fixed product metrics (at finite places take the saturated kernel in identical tangent lattices). Thus $\log b$ may be chosen $\ll r^2+\log(2+\widehat h(Q))$. In (11) one has $\varsigma=1$, $\operatorname{codim}H_{\rm aux}=g+1$, so $c_5=(10(g+1))^{13(g+1)^2}$. The other product in $U$ costs at most $C^g\prod_i(1+\widehat h(P_i))$. The graph distance is at most a fixed multiple of the shortest logarithm norm since the nonzero integral normal has length bounded below. We conclude
$$
       -\log\|\log Q\|\le
         \exp(C L_r)\log(2+\widehat h(Q))\operatorname{Reg} B.
$$
Applying (3) gives (1), using the regulator lower bound above also for $X\le C_1p\log(2p)$. For integral $J$ we have $X=H\gg p^2$ by [R2061, A (2)](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md). Monotonicity of $H/\log(2p(1+H))$ gives $\operatorname{Reg} B\gg e^{-C L_r}p/\log(2p)$, whence (2).
