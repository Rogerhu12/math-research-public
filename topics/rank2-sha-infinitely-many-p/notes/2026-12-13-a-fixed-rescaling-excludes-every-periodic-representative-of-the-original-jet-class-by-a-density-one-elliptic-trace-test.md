# A fixed rescaling excludes every periodic representative of the original jet class by a density-one elliptic trace test

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$, $t=-x/y$ and $g=G/\sqrt{-3}$ as in the [centered coordinate theorem](2026-12-13-centered-integer-coordinates-for-the-original-jet-class-and-the-obstruction-from-the-three-two-torsion-poles.md). Fix one good split prime $\ell>5$ and discard it along with the old finite set $S$. There is a fixed positive integer $C=\ell^a$ with the following properties. Use the coordinate $w=t/C$ and the same centered integer digits, now for the series $g$ in $w$. Its representative $R_{S,C}(w)$ in the [original finite quotients](2026-12-13-a-sharp-square-root-set-of-actual-endomorphisms-and-the-exact-exponential-growth-of-the-global-original-jet-class.md) is either zero or has the entire unit circle as a natural boundary. It is zero exactly when every retained ordinary mark has $d_p(G)\ge4$.

More precisely, take any nonconstant rational function $F=Q(w^6)$ regular at $w=0$, such that as a function of $w$ its finite poles are simple roots of unity. A polynomial part is allowed. On the fixed ray of degree-one primes $(\pi)$ with $\pi\equiv1\bmod6\mathcal O$, the elliptic trace
$$
 B_F(\pi)=\sum_{U\in A[\pi]}F(U)-\pi\bar\pi F(O)                     \tag{1}
$$
is nonzero on a set of relative natural density one. The same $C$ and ray work for every individual $Q$ satisfying the hypotheses. Density is asserted separately for each $Q$.

## Geometry of all allowed poles at two places

The three zeros of $t$ are $O,B,-B$, where $B=(0,15)$ has order three, and the three poles are the nonzero points of order two. Each zero and pole is simple. This also holds on the reduction at $\ell$, with all six points distinct over the residue closure. For example the tangent line $y=15$ meets $A$ triply at $B$. Fix a complex and an $\ell$-adic embedding of $\overline{\mathbf Q}$. For all algebraic $T$ with $t(T)\in C\mu_\infty$, the reduction of $T$ is that of a unique $T_0\in\{O,B,-B\}$ and the parameter of $T-T_0$ has $\ell$-adic valuation exactly $a$. This follows from the simple integral zero in each translated formal chart. Choose $a$ so that this disk is torsion-free under the formal logarithm. If two such points $T,T'$ differ by torsion, then $T-T'=T_0-T'_0$, since their difference after the correction lies in that torsion-free disk. None of these points is torsion.

As $a$ increases, the complex locus $|t|=C$ lies in arbitrarily small neighborhoods of the three two-torsion poles. The differences of its points consequently lie in arbitrarily small neighborhoods of $A[2]$, disjoint from $\{B,-B\}$. Fix $a$ large enough for both conditions, for the convergences below, and for $|t|=C$ to avoid the finitely many finite branch values. In the entire set
$$
                   \mathcal T=\{T:t(T)\in C\mu_\infty\},
$$
two points congruent modulo torsion must now be equal. This also applies to $T'$ replaced by $[u]T'$ for any $u\in\mu_6$, since $t([u]T')=u t(T')$.

## Interpolating the first kernel trace at an auxiliary place

Write the complex lattice as $\Lambda=\Omega\mathcal O$ in the coordinate of the algebraic invariant differential. Use $E_1^*(z)=\zeta_\Lambda(z)-c\bar z$, $E_2=\wp_\Lambda$, and the normalized higher derivatives $E_k$ with leading term $z^{-k}$. On the equianharmonic lattice no linear holomorphic correction is needed. For each nonzero $\alpha\in\mathcal O$,
$$
        \sum_{U\in A[\alpha]}E_k(z+U)=\alpha^kE_k(\alpha z).
$$
For $k=1$ the difference is periodic and odd, and the poles and antiholomorphic derivatives cancel. Differentiation gives the other identities. Partial fractions for $F$ use these functions translated to the poles, with algebraic principal coefficients in the invariant coordinate. The simple residues sum to zero. The polynomial part in $w^6$ has only even-order principal terms at two-torsion by negation, while the proper part has its simple poles in $\mathcal T$. For $\alpha\equiv1\bmod6$, the contribution of terms of order $k\ge2$ to $B_F(\alpha)$ is a fixed algebraic coefficient times $\alpha^k-N\alpha$, since these old points are fixed. Constant summands have zero trace difference.

For a simple pole $T$ the contribution per unit residue is the value at $Z=-T$ of
$$
             \Phi_\alpha(Z)=\alpha E_1^*([\alpha]Z)
                                      -N\alpha E_1^*(Z).             \tag{2}
$$
This is an algebraic rational function on $A$ over $\overline{\mathbf Q}$. Its antiholomorphic terms cancel, and all its principal parts are algebraic at algebraic points in the invariant coordinate. The rational principal-parts problem descends by linear algebra, and oddness fixes the constant.

Write $Z=T_0+\exp_A v$ in the $\ell$-adic chart above. Let $k_{T_0}(u)$ denote the holomorphic part of $E_1^*(T_0+u)$, with its constant $E_1^*(T_0)$ when $T_0\ne O$. At $\pm B$ the constant is zero because a nontrivial cube root of unity fixes the point and acts by its inverse on $E_1^*$. At $O$ the principal term is $1/u$ and the constant is zero. These algebraic Laurent expansions are obtained by integrating $-\wp(T_0+u)$ in the formal exponential coordinate. They converge on a sufficiently small punctured $\ell$-adic disk, as integration divides coefficients by integers and does not decrease the convergence radius. Because $\alpha T_0=T_0$, (2) has in that coordinate the algebraic Laurent expansion
$$
             \alpha k_{T_0}(\alpha v)-N\alpha k_{T_0}(v).
$$
The identity follows first from the complex expansion of the same rational function, where the two $\bar v$ terms cancel, and then in the chosen completion. All $v$ in use have the same sufficiently large valuation $a$.

It follows that for $\alpha\equiv1\bmod6$, prime to $\ell$,
$$
            B_F(\alpha)/\alpha=L(\alpha)+D\bar\alpha                 \tag{3}
$$
at the chosen embedding into $\overline{\mathbf Q}_\ell$. Here $L(s)$ is a power series convergent on the closed $\ell$-adic unit disk up to a possible simple pole at zero, and $D$ is fixed. The finitely many coefficients and evaluation points needed all lie in a common finite local extension, since the algebraic points do and the convergent formal operations preserve its completeness.

Prime ideals on the ray in the theorem have unique generators $\pi\equiv1\bmod6$. The two images of $(\pi,\bar\pi)$ in $(\mathbf Z_\ell^\times)^2$ are Haar equidistributed. Indeed the prime ideal theorem in the fixed ray classes modulo $6\ell^h$, the Chinese remainder theorem, and class number one give uniform frequencies on all the residue rectangles, for each fixed $h$. Primes of residue degree two have density zero. If $D\ne0$, the zero set of (3) has Haar measure zero by taking fibers. If $D=0$ and $L$ is nonzero, this follows from the one-variable identity theorem or Strassmann after multiplying by $s$. The zero set is closed, so finite residue neighborhoods give upper density zero for its sampled primes. The only alternative is $L=0$, $D=0$, in which case $B_F(\alpha)=0$ for **every** $\alpha\equiv1\bmod6$ prime to $\ell$.

## A scalar trace identity on the full CM lattice is impossible

We exclude this last alternative. In the finitely generated $\mathcal O$-module of points generated by the finitely many poles $T_i\in\mathcal T$ write
$$
          T_i=S_i+\sum_j a_{ij}P_j,\qquad a_{ij}\in\mathcal O,
$$
where $S_i$ are torsion and $P_j$ lift a free basis modulo torsion. This uses that $\mathcal O$ is a PID. Every row $\mathbf a_i$ is nonzero. Choose a positive integer $m_0$ divisible by $6\ell$ and by all orders of the $S_i$. On the progression $\alpha\equiv1\bmod m_0$, the vectors $([\alpha]P_j)_j$ are dense in the product complex torus, with arbitrarily large $|\alpha|$ in every open set. Indeed its dual lattice is a free rank-one fractional $\mathcal O$-module in each factor. A character trivial on the subgroup generated by $m_0\mathcal O(P_j)_j$ gives a CM-linear combination of the $P_j$ killed by a nonzero integer, by testing against both lattice generators in $\mathcal O$. Independence modulo torsion excludes that character. Removing a finite number of elements does not affect density. The case of no such poles is interpreted with the one-point torus.

If the polynomial part of $Q(w^6)$ has positive degree $m$ in $w$, then $m\ge6$ and the old two-torsion terms give $c_m\alpha^m+O(|\alpha|^{m-1}+N\alpha)$ with $c_m\ne0$. Indeed their common leading coefficient is nonzero and their order-$m$ lattice sum is $(2^m-1)\sum_{\lambda\in\Lambda\setminus0}\lambda^{-m}\ne0$ by the absolutely convergent Hecke Euler product, as in the centered coordinate theorem. On an open subset of the product torus whose closure avoids all pole loci, the moving simple terms at $[\alpha]T_i$ are bounded before multiplication by $\alpha$. Arbitrarily large $\alpha$ there contradict $B_F(\alpha)=0$.

It remains to treat simple poles only. In the complex formula for (1) the terms have the form $cN\alpha+\alpha H(([\alpha]P_j)_j)$, where
$$
         H(\mathbf Z)=\sum_i r_i
              E_1^*\left(-S_i-\sum_j a_{ij} Z_j\right)
$$
and $r_i$ are the nonzero residues. Boundedness on the same open subset gives $c=0$. Density and continuity imply $H=0$ off its pole divisors, hence as an integrable function on the torus. Each term is locally integrable since it is a pullback of a simple singularity by a surjective submersion.

The Fourier coefficients of $E_1^*$ at every nonzero dual-lattice frequency are nonzero. In distributions its $\bar\partial$ is a nonzero delta mass at the origin minus its mean, by the elementary Cauchy kernel identity. Thus a summand with row $\mathbf a_i$ has nonzero Fourier support exactly the nonzero multiples $\lambda\overline{\mathbf a_i}$ with $\lambda\in\Lambda^\vee$. Translation by $S_i$ changes the coefficients by nonzero phases. Among the rows on a fixed proportionality line write $\mathbf a_i=\delta_i\mathbf v$ with $\mathbf v$ primitive. Choose $\delta_i$ minimal under divisibility among these finitely many nonzero elements. Test at the frequency $\xi\overline{\mathbf a_i}$ for a generator $\xi$ of $\Lambda^\vee$ over $\mathcal O$. Only rows with $\delta_j\mid\delta_i$ can contribute, hence only associates of $\mathbf a_i$. If $\mathbf a_j=u\mathbf a_i$, then $T_j-[u]T_i$ is torsion, so the two-place separation proves $T_j=[u]T_i$ and $S_j=[u]S_i$. The residues satisfy $r_j=u r_i$ by invariance of $F$ and $E_1^*([u]z)=u^{-1}E_1^*(z)$. Therefore all contributing terms are identical and have the same nonzero Fourier coefficient. This contradicts $H=0$. We have proved (1) is nonzero on relative density one.

## Consequence for the original coordinates

Changing $t$ to $w$ scales each degree by an $S$-unit. The triangular construction and the digit bounds in the centered coordinate theorem therefore apply without change in the $w$ variable. If the representative is rational its tight integer coefficients are eventually periodic, so its finite poles are simple roots of unity. The support in degrees divisible by six makes it rational in $w^6$. It has zero constant. At every retained ordinary mark its unit mass equals that of $g$, which is zero. Indeed the difference lies in the fourth unit-difference image at all truncations; the unique fraction-field preimages are compatible and integral. The indicator of the units annihilates that image. On the first connected kernel the resulting equality is exactly $B_{R_{S,C}}(\pi)=0$. The rational function and its integral power series agree there because the nonzero connected parameters have absolute value less than one and $C$ is a local unit. The relative density-one theorem excludes every nonconstant rational representative. The Pólya–Carlson alternative and the support statement from the centered coordinate theorem now give the assertions. Deciding whether the zero representative can persist after a finite enlargement of $S$ still requires a nonzero original logarithmic moment.
