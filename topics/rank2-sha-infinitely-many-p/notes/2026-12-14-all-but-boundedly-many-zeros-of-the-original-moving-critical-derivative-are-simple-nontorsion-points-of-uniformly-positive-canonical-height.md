# All but boundedly many zeros of the original moving critical derivative are simple nontorsion points of uniformly positive canonical height

Let $G$ be the genuine conductor-ninety rational function on $E:y^2=x^3+225$ and let $D$ be its number of simple poles. At all sufficiently large ordinary primes the original $\Theta_p=\partial^{p-1}G/(p-1)!$ has $Dp-O_G(1)$ distinct simple nontorsion zeros. These can all be chosen away from the divisor of $G$. All their canonical heights are at least a fixed $c_G>0$. Thus the *original* algebraic function $G/\Theta_p$ has at least $Dp-O_G(1)$ distinct simple poles of uniformly positive canonical height.

More generally the uniform assertions hold with $\partial^nG/n!$ and $D(n+1)$ for every large integer $n$. There is one fixed finite set containing every torsion zero of all these functions. The total multiplicity of all nonsimple zeros on each moving divisor is bounded independently of $n$. The assertions do not require a prediction for the original critical trace.

## A fixed disk omitted by the zeros and all their conjugates

On the complex torus use the physical flat coordinate and lift the pole set periodically to $\mathcal S\subset\mathbf C$, with residues $r_Q$. For $n\ge2$ the uniformly locally absolutely convergent formula off $\mathcal S$ is
$$
                (-1)^n\partial^nG(z)/n!
                       =\sum_{Q\in\mathcal S}r_Q(z-Q)^{-n-1}.
$$
It follows from the partial fractions of the original completed zeta function; the linear completion disappears. The residues take finitely many nonzero values. Choose a fixed closed disk of positive radius in a region with a unique strictly nearest pole, away from the pole itself, with the ratio of nearest to second-nearest distance at most a fixed $\rho<1$. Relative to the nearest term the whole tail is $O_G(\rho^{n-2})$ uniformly, by summing a convergent inverse third power. Thus no large-order derivative vanishes on this disk. The same dominance, now up to the pole, gives zero-free fixed punctured neighborhoods of all poles.

All the divisors are defined over $K=\mathbf Q(\sqrt{-3})$. Hence every $K$-conjugate of each of their algebraic zeros avoids the open interior of the first disk. The small-points equidistribution theorem of Szpiro, Ullmo and Zhang says that the conjugate measures of any sequence of distinct points of $E(\overline K)$ of canonical heights tending to zero converge to Haar measure. The fixed omitted disk makes such a sequence impossible. This proves finiteness of the union of the torsion zeros and a strictly positive uniform lower bound for the heights of the nontorsion zeros.

[Szpiro, Ullmo and Zhang, *Équirépartition des petits points*, Inventiones Mathematicae 127 (1997), 337–347](https://doi.org/10.1007/s002220050123). For the general complex zero distribution under invariant differentiation see [Bøgvad, Shapiro, Tahar and Warakkagun, *The translation geometry of Pólya's shires*](https://staff.math.su.se/shapiro/Articles/TranslationPolya.pdf).

## Only a bounded amount of multiple vanishing

On a compact fundamental region outside the punctured pole disks, let $d_i(z)$ be the ordered distances to the periodic sites. The sites giving the first three distances come from a fixed finite list. The set $\mathcal B$ where three or more sites are jointly closest consists of finitely many Voronoi vertices modulo the lattice. There is a fixed $c>0$ such that
$$
             \log(d_3(z)/d_1(z))\ge c\min(1,\operatorname{dist}(z,\mathcal B)).
$$
Indeed after partitioning into finitely many closed order regions, the nonnegative difference $d_3^2-d_1^2$ is affine on each. Its zero set consists only of vertices, since three distinct collinear sites cannot be equidistant and three noncollinear ones have a unique circumcenter. On each local cone at a zero, the affine difference is positive on its compact set of unit directions. Away from those cones compactness gives the estimate.

Retain the two closest sites in the expansions of consecutive derivatives. Write $\lambda_i=(z-Q_i)^{-1}$. The matrix with rows $(1,1)$ and $(\lambda_1,\lambda_2)$ has a uniformly bounded inverse on the compact region: its two sites stay distinct, the distances are bounded above and below, and only finitely many site pairs occur. The first retained coefficient has size $|r_{Q_1}|d_1^{-n-1}$. The tails of both rows, divided by $d_1^{-n-1}$, are bounded by a fixed constant times $(d_1/d_3)^{n-2}$. Therefore for a sufficiently large fixed $A$, the two successive derivatives cannot both vanish outside the union of the vertex disks of radius $A/n$. In particular all multiple zeros lie in those disks.

At a vertex $v$ let $Q_1,\ldots,Q_k$ be its exactly closest sites at distance $R$. On $z=v+w/n$ the normalized derivative, multiplied by $(-1)^n R^{n+1}/n!$ if starting from $\partial^nG$, has the following property: on every subsequence one can extract a further subsequence converging locally uniformly in $w$ to
$$
                    \sum_{i=1}^k c_i\exp(-w/(v-Q_i)),\qquad
                               |c_i|=|r_{Q_i}|>0 .
$$
Take a convergent subsequence of the finitely many unit phases $(R/(v-Q_i))^{n+1}$; every other site is exponentially suppressed. Distinct exponents make the limit nonzero as a function, by the Vandermonde determinant at zero. Choosing a radius between $A$ and $A+1$ avoiding its zeros and using the argument principle proves a uniform bound, counting multiplicity, in every disk $|w|\le A$. Otherwise a subsequence with unbounded count would contradict this limit. There are finitely many vertices. This proves the claimed bound for nonsimple zeros, including their full multiplicities.

The pole order at each of the $D$ original sites is precisely $n+1$. Subtraction of the bounded multiple zeros, the fixed finite list of torsion points and the fixed support of the divisor of $G$ leaves $D(n+1)-O_G(1)$ distinct simple nontorsion zeros, as asserted.
