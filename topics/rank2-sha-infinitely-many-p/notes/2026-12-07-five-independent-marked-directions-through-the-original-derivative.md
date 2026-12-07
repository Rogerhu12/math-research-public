# Five independent marked directions through the actual degree-34 derivative

Let $E:y^2=x^3+B$, $B=17$, $\delta=\sqrt{-3}$, $X=x^3$, $\lambda=2+\delta$, $D=d/dz$ with $dz=dx/(2y)$. With $P$ monic, the original section is
$$
 S=\sigma^{34}x^2P(X),\qquad
 P(X)=\prod_{\alpha\in A}(X-\alpha),\qquad
 A=\{-B,8B,B(2+6\delta)/7,B(2-6\delta)/7\}.
$$
For a good split prime $p>7$ use the original ordinary coordinate $z=\Omega_p\log(1+T)$, the Amice measure $\nu_H$ of a bounded germ $H$, and the extended test function $L(u)=1_{\mathbf Z_p^\times}(u)\log_p\langle u\rangle/\log_p(1+p)$ (zero on $p\mathbf Z_p$). The original derivative is $J_p(S)=\int L\,d\nu_S$.

## One simultaneous five-parameter deformation

Take the five rational functions
$$
 q_0=1/x,\qquad q_\alpha=1/(X-\alpha)\quad(\alpha\in A).
$$
Their orders at the origin are $2,6,6,6,6$. For $\mathbf a=(a_i)\in(\mathbf Z_p^\times)^5$ mark them independently in the same product:
$$
 S_{\mathbf a}(z)=S(z)\prod_i\frac{q_i(a_i z)}{q_i(z)},\qquad
 \mathcal J_p(\mathbf a)=\int L\,d\nu_{S_{\mathbf a}}.
$$
The variables are formal-group dilations, with $T\mapsto (1+T)^{a_i}-1$. Every $q_i$ in the original formal parameter is the indicated power of that parameter times an integral unit; the roots $\alpha$ are integral away from $7$. Each quotient in the product thus has bounded Amice series. On the diagonal point $\mathbf 1$ the function equals $J_p(S)$ exactly.

Here is an all-depth analyticity justification for simultaneous variation. Write $Q_i(T)=q_i(z)$ in the Amice coordinate and $B_0(T)=T^{20}S(z)/\prod_i Q_i(T)$. Since $\operatorname{ord}_0 S=6$ and the sum of the five indicated orders is $26$, $B_0$ is bounded. Then
$$
 T^{20} S_{\mathbf a}(z)=B_0(T)\prod_i Q_i((1+T)^{a_i}-1).
$$
For $\Delta g(x)=g(x+1)-g(x)$ choose a locally analytic function $g$ with $\Delta^{20}g=L$. Explicitly shift the Mahler coefficients of $L$ up by twenty, inserting zeros in the first twenty places. Pascal's identity gives the asserted difference, and the positive exponential decay characterizing local analytic functions is preserved by a finite shift. This uses [Colmez–Wang, the Mahler-coefficient criterion of Amice](https://webusers.imj-prg.fr/~pierre.colmez/amice.pdf). Acting on functions, convolution with the measure of Amice series $T^{20}$ is precisely $\Delta^{20}$. Consequently
$$
 \mathcal J_p(\mathbf a)
 =\int g\big(u+\textstyle\sum_i a_i v_i\big)\,d\nu_{B_0}(u)\prod_i d\nu_{q_i}(v_i).
$$
In this equation $\nu_{B_0}$ denotes the measure with Amice series $B_0(T)$. On a sufficiently small parameter polydisc the integrand can be expanded uniformly: partition the compact integration domain by the finitely many residue balls on which $g$ is analytic, and shrink the parameter polydisc once more inside those radii. Bounded integration therefore gives a locally analytic function of all five marks, with its convergent Taylor expansion also defining a germ over $\mathbf C_p$.

On the $i$-th axis the single marked product is $(S/q_i)(z)q_i(a_i z)$; both factors have bounded measure. The genuine additive integral on this axis uses $u+a_i v\in\mathbf Z_p^\times$. The [one-mark derivative identity](2026-12-07-a-nonzero-marked-derivative-through-the-original-zero-mass-plane.md) applies and gives, with $N_p(H)=\int_{\mathbf Z_p^\times}u^{-1}d\nu_H$,
$$
 \frac{\partial\mathcal J_p}{\partial a_i}(\mathbf1)
 =\frac{\Omega_p}{\log_p(1+p)}N_p(S\,D\log q_i).
$$
All five source sections are holomorphic. In the degree-34 basis $\sigma^{34}xy$ times a polynomial in $X$ they equal
$$
 -2P(X),\qquad -6X\,P(X)/(X-\alpha)\quad (\alpha\in A).
$$
They form a basis of polynomials of degree at most four: at each $\alpha$ the corresponding term is nonzero, and all the other terms vanish; the remaining multiple of $P$ then also vanishes in any proposed relation. The [five reflected logarithms theorem](2026-12-07-five-reflected-logarithms-and-a-marked-derivative-of-the-original-source.md) proves injectivity of $N_p$ over $\overline{\mathbf Q}$ on this space. Thus the five partial derivatives of this **one marked original product** are linearly independent over $\overline{\mathbf Q}$ at every stated prime.

If the usual $\Sha(E/\mathbf Q)[p^\infty]$ is infinite, [R295](../results/R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md) gives $\mathcal J_p(\mathbf1)=0$. The germ of its zero set over $\mathbf C_p$ is then a smooth hypersurface, and its tangent hyperplane contains no nonzero vector in $\overline{\mathbf Q}^5$ in these marked coordinates. More generally, along an analytic arc with leading displacement $c t^d$, where $0\ne c\in\overline{\mathbf Q}^5$, the first nonconstant term of $\mathcal J_p$ is $d\mathcal J_p(\mathbf1)(c)t^d\ne0$. The same holds when $c$ is multiplied by a common nonzero $p$-adic scalar. Consequently a sequence of genuine arithmetic zeros tending to $\mathbf1$ along such an arc would exclude infinite usual $p$-primary $\Sha$. No such arithmetic zero arc has been identified.

## Which integral CM marks can return by global regularity?

For a nonzero endomorphism $a\in\mathcal O_K$ let $[E[a]]$ denote the sum of the points of its kernel as a divisor. The divisors of the rational functions above, in order $0,-B,8B,+,-$, are
$$
 3[O]-[E[\delta]],\quad 2(4[O]-[E[2]]),\quad
 5[O]+[E[2]]+[E[\delta]]-[E[2\delta]],\quad
 7[O]-[E[\lambda]],\quad 7[O]-[E[\bar\lambda]].
$$
For $8B$ use $y(\delta z)=\delta^{-3}y(X-8B)/X$: the six roots are the points with nonzero projections to both $E[2]$ and $E[\delta]$. The last two equations follow from the division polynomial $r_\lambda=\lambda(X-B(2+6\delta)/7)$ and its conjugate. The three remaining multiplicities follow directly from $x$ and $y$ at their zeros.

For simultaneous integral CM marks, the moving numerator $\prod q_i(a_i z)$ thus has negative kernel labels
$$
  \delta a_0,\quad 2a_{-B},\quad 2\delta a_{8B},\quad
  \lambda a_+,\quad \bar\lambda a_- .
$$
Every positive kernel label divides strictly the negative label in the same summand, up to units. Choose a maximal negative label under divisibility, and a point of exact annihilator generated by that label, which exists as $E[a]$ is free of rank one over $\mathcal O_K/(a)$. No positive kernel label can contain that point, since its negative partner would be a proper multiple of the chosen maximal label. Thus the moving product actually has a pole at that point, even after all cancellations between different marks.

The fixed meromorphic section $S/\prod q_i$ has its zeros among the originally indicated tame points. To make $S_{\mathbf a}$ a globally holomorphic section, every maximal label must therefore divide $2\delta\lambda\bar\lambda$, since all those fixed points are killed by this endomorphism. Every other negative label divides a maximal one. In particular only finitely many integral CM marking tuples can return directly to this fixed degree, independent of $p$. For example the duplication and cubic formulas give the exact relations $q_0(2z)=4q_0 q_{8B}/q_{-B}$ and $q_{-B}(\delta z)=\delta^6 q_{-B}q_{8B}^2/q_0^6$. These functional identities respect the same divisor computation.

Finally, the auxiliary and original ordinary character projections already differ at one fixed tame place. In the $\alpha=17$ finite Weil model the character for $S$ in [R290, (13)](../results/R290-jzero-original-schwartz-local-weil-and-full-weight-square.md) has $\tau_E(-1)=1$, whereas each of the five reflected inverse-moment lines has $\tau(-1)=-1$. Any linear return commuting with this finite involution, including a level change which is spherical at $17$, preserves its sign. This observation concerns a return to a *single reflected line*; an extra marked factor with the opposite sign changes the local problem. A higher-degree Hecke trace proposed to force an arc of zeros must verify its actual global arithmetic branch and its local projection.
