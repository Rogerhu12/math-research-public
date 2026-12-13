# All native prime-power numerators on one rational line have simultaneous independent doubling corrections and force asymmetric deep Frobenius congruences at their primitive poles

Fix any finite set $\mathcal N$ of distinct prime powers $N=p^b$ on the sufficiently large strong split subray for $A=E_{225}$, and the old torsion translation $U$ of prime order $\ell$. Let $Y_N^0$ be the original centered integral graph numerator in its projective field $L_N$. Use a single fixed nontorsion point $P_1\in A(\mathbf Q)$ and the same integer $j\ge1$ throughout:
$$
 W_N=[N]U,\qquad P_{j,N}=Y_N^0+[N(j+N)]P_1,\qquad R_{j,N}=W_N+P_{j,N}.
$$
The $N$-Kummer class is exactly that of the original numerator for every $j$. Let $u_{j,N,S}$ be the [coherent unpowered doubling correction](2026-12-13-an-exact-unpowered-doubling-law-and-an-integral-torsion-label-coordinate-at-one-fixed-external-place-for-every-large-split-study-prime.md) for $P_{j,N}$ at any doubly primitive $S\in A[N]$. For all sufficiently large $j$ these values are jointly multiplicatively independent modulo roots of unity across every indicated conductor and label. More quantitatively, uniformly in integer exponents,
$$
 h\left(\prod_{N,S}u_{j,N,S}^{a_{N,S}}\right)
     \ge \sum_{N,S}|a_{N,S}|
                   \big(\widehat h_A(R_{j,N})-o_{\mathcal N,P_1,U}(j^2)\big).
                                                                            \tag{1}
$$
Here $\widehat h_A(R_{j,N})=N^2 j^2\widehat h_A(P_1)+O_{\mathcal N,P_1,U}(j+1)$. The threshold in $j$ may depend on the whole finite conductor set. Each label has its own positive mass of external primes witnessing (1), even after any further fixed finite set of places is omitted.

At every such witnessing place the underlying good prime of $K$ satisfies the stronger ray and local Kummer conclusions below. In particular an inert rational prime among these witnesses always has trivial relative native Frobenius. A witness with the indicated asymmetric split congruence certifies finite usual primary at the corresponding study prime.

## Removing all other zeros and poles on a single rational progression

Work over a common number field $H$ containing $K(U)$ and all the full $N$-torsion, hence also the $L_N$ and the actual $Y_N^0$. Omit all archimedean, old, study and bad places from the external places below. For $N\ne M$ the point
$$
                  D_{N,M}=[M]R_{j,N}-[N]R_{j,M}
$$
is independent of $j$ and is nontorsion. Indeed $\operatorname{Tr}_{L_N/K}Y_N^0=O$ by its negative graph involution. Taking the trace from a common Galois field to $K$ kills both numerator terms, and the old terms are torsion. The remaining term is a nonzero multiple of $[MN(N-M)]P_1$. The same trace argument shows that $P_{j,N}$ is nontorsion for every $j\ge1$.

As a rational function of $R$ the correction at level $M$ and fixed label $S'$ is
$$
     \frac{x(S'-R)-x(R-W_M)}{x(R)-x(R-W_M)} .
$$
Its possible zeros and poles are among a finite set of torsion points: the arguments of $x$ can equal $O$, the denominator can have equal $x$-coordinates when $[2]R=W_M$, and equality in the numerator requires $[2]R=S'+W_M$ since $S'\ne W_M$. The same containment holds after reduction at good primes away from the finitely many characteristics dividing the relevant orders, since $x$ is the quotient by negation there. Suppose one of these support conditions $\bar R_{j,M}=\bar T$ and $\bar R_{j,N}=\bar S$ hold at the same place. Then $D_{N,M}$ reduces to the fixed torsion point $[M]S-[N]T$. This can occur at only finitely many places, since $D_{N,M}$ is nontorsion and distinct algebraic points have different reductions away from finitely many places. Enlarge $H$ to contain the finitely many $T$ if necessary. There is thus one finite exceptional set independent of $j$ outside which every place with $\bar R_{j,N}=\bar S$ is a unit place for every other layer.

At the same level $N$, the other labels are units at such a place as well. The pole is at $\bar S=\bar R_{j,N}$, whereas the two zeros are $\bar W_N$ and $2\bar S-\bar W_N$ of order divisible by $\ell$. The fixed normalization for this particular evaluation has unit denominator by the same coprime orders. Its pole has order exactly twice the formal depth of $R_{j,N}-S$.

For each particular $(N,S)$ the Néron height of $R_{j,N}-S$ is $\widehat h_A(R_{j,N})$. Outside the excluded set its local contributions are nonnegative and supported exactly where $\bar R_{j,N}=\bar S$. At each of the finitely many excluded places the contribution is $o(j^2)$. This is Siegel's elliptic approximation theorem applied to the sequence of $H$-points $R_{j,N}-S$, whose canonical heights grow quadratically; see [Silverman, The Arithmetic of Elliptic Curves, Chapter IX, §§2–3](https://doi.org/10.1007/978-0-387-09494-6_IX). Equivalently the contribution of any one place to the positive logarithm of $x$ is little-oh of its global $x$-height. This proves the claimed mass per label. Summing its distinct pole contributions in the absolute-logarithm formula for $2h$ proves (1). The same argument after omitting places over a prescribed rational prime $r$ proves independence together with $r$ and hence Baker–Brumer nonvanishing of every nonzero algebraic-coefficient $r$-adic logarithm combination, for sufficiently large $j$ depending also on $r$.

## Arithmetic of every primitive pole

For a place with $\bar R_{j,N}=\bar S$ pass **down** to its place $w$ of the individual field $F=K(U,A[N])$, where the equality already holds, and let $\mathfrak l$ be the prime of $K$ below $w$. Write $f=[k_w:k_{\mathfrak l}]$ and
$$
 x=\psi_A(\mathfrak l),\quad y=\bar\psi_A(\mathfrak l),\quad
 r_x=v_p(x^{p-1}-1),\quad r_y=v_p(y^{p-1}-1),\quad d=\min(r_x,r_y).
$$
Take the connected embedding, so $y$ is the coefficient of the rational reference class. Outside the fixed old data,
$$
                      g_x=v_p(x^f-1),\qquad g_y=v_p(y^f-1)
$$
are the two cyclic exponents of $A(k_w)[p^\infty]$. Both are at least $b$. The original ordinary Kummer class has zero opposite component. Since $W_N$ and $P_{j,N}-Y_N^0$ are $N$-multiples over $F$, equality of reductions identifies the ordinary class of $Y_N^0$ modulo $N$ with that of $\bar S$. A primitive point of order $p^b$ in a cyclic group of order $p^g$, $g\ge b$, has order $p^{(2b-g)_+}$ modulo $p^b$. It follows that
$$
     g_y\ge2b,\qquad
     k_w=(2b-g_x)_+,\qquad
     g_x\ge b+\min(b,\nu_p).                                           \tag{2}
$$
Here $p^{k_w}$ is the exact order of the relative Frobenius in the native splitting extension, as follows also from the unramified finite-field Kummer map when the $N$-torsion is rational over $k_w$. The last inequality uses the exact global order $p^{b-\min(b,\nu_p)}$ of the original numerator.

In fact
$$
               d\ge b,\qquad v_p(f)=0,\qquad g_x=r_x,\quad g_y=r_y.     \tag{3}
$$
Indeed the CM torsion residue degree over $K$ has $p$-valuation $(b-d)_+$, by taking the orders of the two units modulo $N$. The extra old field for $U$ has degree prime to $p$. Thus $g_x=r_x+(b-d)_+$ and $g_y=r_y+(b-d)_+$. If $d<b$, their minimum is $b$, and (2) forces $g_x=b$ and $k_w=b$. But the [native rational-reference Frobenius calculation](2026-12-13-the-exact-unrestricted-external-frobenius-distribution-and-simultaneous-size-budget-for-the-native-ordinary-division-fields.md) gives $k_w=0$ if $y\not\equiv1\bmod p$, and $k_w\le d$ otherwise. The harmless further prime-to-$p$ residue degree coming from $U$ preserves the order. Both bounds exclude $k_w=b$. This proves (3).

In particular every witness with $r_x<2b$ gives a nonzero digit of the original class, and such a witness must have $y\equiv1\bmod p$. If $\nu_p=\infty$ then all primitive poles in the entire moving family satisfy $r_x,r_y\ge2b$: the principal parts of both CM coordinates already split at depth $2b$ at the underlying $K$ prime. For an inert rational prime one has $x=y$ and (2) forces both exponents to be at least $2b$ regardless of $\nu_p$. The mass in (1) guarantees many primitive intersections as $j$ varies. It does not assert that any of their split primes satisfy $r_x<2b$.
