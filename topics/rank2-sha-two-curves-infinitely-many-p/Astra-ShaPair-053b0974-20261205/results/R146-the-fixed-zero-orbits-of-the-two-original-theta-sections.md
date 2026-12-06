# R146 — The fixed zero orbits of the two original positive theta sections

Work over $K=\mathbf Q(i)$ on $E_1:y^2=x^3-x$ with $\omega=dx/(2y)$, marked origin $O$, $T_0=(0,0)$, $X=x^{-2}$, and derivative $D=d/\omega$. These are the original R136/R139 single-period coordinates. The quotient by the four Gaussian units has coordinate $X$. From the full R43 coefficients define polynomials of positive leading coefficient 2 by exact division:
$$
 A_{137}=-16X(X^2-2X+5)g_{31},\qquad
 A_{219}=-64X(X+1)(X^2-2X+5)(X^2+6X-3)g_{48}.
$$
For each root of either $g_n$ take one of the four points above it. The 31 and 48 resulting points are jointly independent over $\mathbf Z[i]$ modulo torsion. Their respective spans after tensoring with $K$ are absolutely irreducible 31- and 48-dimensional Galois representations. Every trace of either span to an abelian extension of $K$, including any one-dimensional old character projection, vanishes after tensoring with $K$. These assertions concern the actual fixed zeros of $P_{137}=U^{137}A_{137}(X)$ and $P_{219}=U^{219}t A_{219}(X)$; none of the zeros in these two factors is a zero of $U$ or $t$. The other zeros are torsion. Indeed
$$
x(2P)=\left(\frac{x(P)^2+1}{2y(P)}\right)^2.
$$
The factor $X^2-2X+5$ gives $2P=\pm[i]P$, hence the two Gaussian kernels of norm five. At $X=-1$, $2P=T_0$, so these points are four-torsion. Finally $X^2+6X-3=-\psi_3(x)/x^4$, with $\psi_3(x)=3x^4-6x^2-1$, so it gives the eight nonzero three-torsion points. The remaining marks $O,T_0$ and the zeros of $t$ are two-primary torsion, with the multiplicities specified in R43. Thus the two large factors give exactly the non-torsion parts of the complete original zero divisors.

## The permutation and CM representations

The accompanying exact script reads the complete integer arrays in R43. The following are squarefree factor degrees at split rational primes; either place of $K$ gives the indicated permutation type:
$$
\begin{array}{c|c|l}
 n&r&\text{degrees}\\\hline
31&229&31\\
31&193&2,29\\
31&61&1,1,1,2,2,3,6,15\\
48&5&48\\
48&197&5,6,6,31\\
48&337&1,2,45\\
48&149&1,1,2,3,6,35 .
\end{array}
$$
The 31-cycle makes the action transitive and primitive since 31 is prime. The 29th power of the second permutation is a transposition. For the second polynomial the 48-cycle gives transitivity and the 30th power at 197 yields a 31-cycle. In a nontrivial system of equal blocks both the number of blocks and their size would be at most 24. An element of order 31 would then act trivially both on the blocks and inside each, a contradiction. The 45th power at 337 is a transposition. In a primitive group the graph formed by all conjugates of a transposition is connected (its nontrivial connected components would be blocks); its transpositions generate the full symmetric group. Thus the two coordinate splitting fields have groups $S_{31}$ and $S_{48}$ over $K$.

Set $w=y/x$. At the roots in question,
$$
              w^4=(1-X)^2/X,\qquad x=w^2/(1-X),\qquad y=wx.
$$
All these roots are simple and different from 0 and 1. The splitting field of the four lifts above each root has group $G$ over $K$ mapping onto $S_n$ with diagonal kernel $D_0\subset\mu_4^n$. Gaussian multiplication permutes the four lifts since $[i](x,y)=(-x,iy)$. Each chosen root lift consequently defines a coordinate in the monomial representation $V=K^n$ which records both the permutation and the Gaussian scalar on the chosen points.

There are genuinely distinct diagonal characters. At 61 the three linear roots of $g_{31}$ are $9,30,31$. With $L=30$ the least common multiple of the computed factor degrees, Frobenius to this power is in $D_0$. Its multipliers on $w$ at the three roots are
$$
        ((1-X)^2/X)^{(61-1)L/4}=1,-1,-1
$$
in that order. For $g_{48}$ at 149 the linear roots are $91,145$, $L=210$, and the multipliers are $-1,+1$. All roots and the four lifts are unramified here: the polynomials are squarefree of their original degree, have nonzero values at 0 and 1, and fourth roots of units are étale at these odd places. For the point coordinates the multipliers are the inverses of those for $w$, which does not change either test. Since $S_n$ is doubly transitive, all the $D_0$-characters on the coordinates of $V$ are pairwise distinct. Over an algebraic closure of $K$, every invariant subspace for the diagonal group is therefore a sum of coordinate lines; transitivity gives absolute irreducibility of $V$.

The map $e_j\mapsto P_j$ into $E_1(\overline K)\otimes_{\mathbf Z[i]}K$ is equivariant. If all its images vanished, all lifts would be torsion. The full torsion extension of the CM curve with all endomorphisms defined over $K$ is abelian: the Tate representations take values in the units of the commutative Gaussian coefficient rings. This cannot produce a coordinate splitting field of group $S_n$. The map is therefore injective. Upon passage to the compositum of the two splitting fields both representations remain irreducible by inflation. Their dimensions are different, hence their intersection is zero. The same argument separates both from the span of the rational Mordell–Weil markings on either original curve transported to $E_1$: the latter are defined over fixed multiquadratic extensions. More generally any invariants under an abelian extension would give, by normality and irreducibility, a representation factoring through an abelian group, impossible even after extending coefficients. Traces here are rationalized point traces, not norms of algebraic function values.

## The exact normalized pencil and its frame

For the actual 137 pencil, $B_0(z)=U(\delta z)$, $C_0(z)=U(\bar\delta z)$, $I=E_1[\delta]$, $\delta=11-4i$. The unshifted ratios $P_{137}/B_0,C_0/B_0$ factor through $X$, hence their image has genus zero. Write $R=C_0/B_0$. If all original old translates are retained in order, the map
$$
                z\longmapsto \big(R(z+s)\big)_{s\in I}
$$
has image with normalization $E_1$. Indeed $R$ has simple poles at $(T_0+I)\setminus\{T_0\}$, and simple zeros at the corresponding complement in $T_0+E_1[\bar\delta]$, since the two kernels meet only at zero. A translation stabilizing the pole set belongs to $I$ and fixes the unique omitted point, hence is trivial. The group $I\rtimes\mu_4$ acts faithfully on the normalized image, which has genus at most one by Riemann–Hurwitz. Faithfulness on $I$ follows from the pole calculation and any element in the kernel must centralize $I$, forcing its $\mu_4$ part to be trivial. On a genus-zero curve a member normalizing a cyclic 137-group must preserve its two fixed points and consequently acts on the cyclic group by identity or inversion. Here $[i]$ induces order four, a contradiction. The map to its elliptic normalization is a translate of an isogeny whose kernel fixes $R$, proving the assertion.

The actual old operation on ratios is $\Theta=\sum_s\chi(s)t_s^*$; the Weyl lifts on the theta line preserve $B_0$. All translations have identity action on the Jacobian and $\sum_s\chi(s)=0$. In fact the underlying signed graph correspondence on $E_1\times E_1$ is principal: it is pulled back under the difference map from $\sum\chi(s)[s]$, of degree and Abel sum zero (with the harmless sign from the convention for graphs). This does not say $\Theta R=0$ as a function: its calibrated nonzero value is $P_{137}/(\kappa B_0)$. After deleting the fixed zeros of $B_0$ its nonzero frame bundle is a product with $\mathbf G_m$, in the trivialization fixed by the same Weyl lifts. Thus the ordinary induced map on the abelian quotient is zero also in this framed comparison.

## What the cube line does at a genuine zero

For each individual lift $P$ in the large factors, the whole four-point contribution, normalized to value one at $O$, is the genuine rational function
$$
           f_P(z)=1-X(z)/X(P),\qquad
       \mathrm{div}_z f_P=\sum_{\epsilon\in\mu_4}[\epsilon P]-4[T_0].
$$
Let $\mathcal L=\mathcal O([O])$ with its symmetric rigidification. For a translated theta line, after dividing by its fibre at $O$, the theorem of the square gives $\mathcal L_z\otimes\mathcal P(z,-\epsilon P)$ in the conventional sign for the Poincaré bundle. The four Poincaré factors multiply canonically to the trivial rigidified line since $\sum_\epsilon\epsilon P=0$; the denominator has the same property since $4T_0=0$. Thus this actual group of four fixed zeros contains no surviving mixed Poincaré **line** with the moving point $z$. This calculation includes all four original lifts at the same argument. It preserves the nonconstant section $f_P(z)$ and the original outside arithmetic frame $U_{\rm ar}(z)$. Neither a sum of independent diagonal heights of the four lifts nor a replacement of the additive angular values by their logarithms implements this normalization.

There is also an exact first derivative at the individual marked zero. Relative to $\omega$ the conormal coefficient there is
$$
                  (Df_P)(P)=-D\log X(P)=4y(P)/x(P)=4w(P).
$$
Consequently the product of these conormals over every four-lift orbit for all roots of $g_n$ is
$$
       4^{4n}\frac{g_n(1)^2}{\operatorname{lc}(g_n)g_n(0)}
       =
       \begin{cases}-2^{307}/17&n=31,\\-2^{477}&n=48.\end{cases}
$$
Indeed the four Gaussian scalars on $w$ have product $-1$; the script checks $(g_n(0),g_n(1),\operatorname{lc})=(-17,2^{30},2),(-1,-2^{47},2)$. These constants are for the normalized individual factors. The derivative of the whole original section at one zero includes all other factors and its frame. The two constants are multiplicatively independent modulo torsion, but this calculation does not identify their logarithms with the first angular coefficients. The latter still evaluate the original section **additively** on moving division points.


## Exact input and verification

The coefficients are the complete original arrays from [R43](R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md), including every common torsion factor. The [standalone script](../scripts/r146-positive-theta-zero-orbits.mjs) performs exact integer division, computes squarefree factor degrees by successive polynomial gcds with $X^{r^j}-X$, checks the required Frobenius phases on the four lifts, and verifies the exact constants and conormal products. These finite certificates determine the two Galois actions by the group arguments above; no assertion about infinitely many study primes is inferred from a sample.

Root and the dedicated global reviewer each read the complete proof and independently executed the full checker. The finite pencil and its actual frame are those of [R136](R136-the-original-imaginary-angular-factor-and-the-fixed-isogeny-pencil.md), with the two original section normalizations of R43. The statement gives fixed zero-orbit independence and the precise cancellation of the mixed line. It gives no new nonzero original angular coefficient, no new successful study prime, and no conclusion about the infinitude or finiteness of the usual Tate–Shafarevich groups.
