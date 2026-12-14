# R3540. A 33-angle Gram test for the common physical spline reference

Consider the shoulder of a rationally corrected motion as in R3539. Add a spatial Cartesian cubic spline plus the product of a scalar cubic spline and a vector cubic spline, all tensor products in $(x,q)$. Allow the fields, including those of the initial map, to be different at different clocks, interpolating the resulting physical displacements linearly. This includes the 24-position correction in [49202650035](https://github.com/Rogerhu12/math-research-public/actions/runs/49202650035) with the same displaced initial map at every time. Use the actual initial Gram $g$ of the displaced map.

On the polynomial carrier used before paying the rational remainder suppose the two old coordinate tangents of both maps have angular harmonics of order at most 183. This allows the $92$ odd frequencies $1,3,\ldots,183$ and all lower even ones. Split at the old and new radial and temporal breaks and the angular spline breaks, including the exact stored endpoints. Subdivide further to angular lengths $\le .0219$. In each box let $z\in[-1,1]$ be the affine angle. Take **any** fixed Bernstein orders sufficient for the radial and time variables of
$$
 H_\pm=g\pm M(g_{\rm pol}-g).
$$
Here $g_{\rm pol}$ includes the new displacement and $M>1$. Exact denominators can equally be cleared by a common positive angle-independent polynomial before this step.

For each radial-time Bernstein coefficient $H$ of either sign, group terms as
$$
 H(z)=D(z)+\sum_{|m|\le366} A_m e^{imq}
      +\sum_{|m|\le183} B_m(z)e^{imq}.
$$
The first term is polynomial of degree $\le12$, the last amplitudes polynomial of degree $\le6$. Indeed coordinate differentiation preserves both the harmonic order of the old position and the bidegree bound six of the displacement. Polarizing their Gram gives exactly these three groups, even across clocks with different normal fields. Put
$$
 L=\sum_m\|A_m\|_{\rm op}+\sum_m\sup_{[-1,1]}\|B_m\|_{\rm op}.
$$
One may bound the last suprema by maximum norms of Bernstein controls, using the complex operator norm.

Let $J$ interpolate $H$ at $z_j=\cos(j\pi/32)$ for $0\le j\le32$. Then
$$
 \|H-J\|_\infty < 10^{-26}L
$$
when $L>0$, with equality zero when $L=0$. Thus 33 angular evaluations per spline interval suffice for the following sufficient test. Use enclosures of the interpolant coefficients $J=\sum_{k=0}^{32} C_k T_k$ including evaluation and interpolation error. At both ends of every chosen phase subinterval of length $h$ in $[0,\pi]$ require
$$
 \lambda_{\min}(J(\cos\theta))>
 10^{-26}L+\frac{h^2}{8}\sum_{k=1}^{32} k^2\|C_k\|_{\rm op}.
$$
The phase subdivisions can be refined using the same $C_k$. For the entire box this proves the two signs by the linear interpolation remainder on every real unit vector followed by Bernstein positivity. At $L\le10^{18}$ the angular truncation alone therefore costs at most $10^{-8}$ in signed margin, even with $M$ already applied. With the R3261 relative tangent remainder $\eta$ measured in the new initial metric, the genuine relative price is at most $M^{-1}+2\sqrt{1+M^{-1}}\eta+\eta^2$.

To prove the truncation bound, write $q=q_c+d z$. In $e^{imd\cos\theta}$ expand the two exponentials with arguments $imd e^{\pm i\theta}/2$. The combined absolute coefficients at orders $\pm k$, $k>0$, are bounded by
$$
 2 a^k e^{a^2/(k+1)}/k!,\qquad a=|m|d/2,
$$
using $(k+j)!\ge k!(k+1)^j$. For $A$ use $a\le2.01$ and discard from $k=33$ on. For $B$ use $a\le1.01$ and discard from $k=27$ on, before multiplication by its polynomial. In the latter case expand that polynomial first in Chebyshev coefficients. Their sum of norms is at most $13$ times its supremum by cosine integration. Multiplication of Chebyshev modes has absolute coefficient sum one. Hence in either case the retained degree is at most 32. Each omitted mode aliases to a single mode of degree at most 32 at the specified nodes by folding the index modulo 64, costing at most twice its norm in the interpolation error. The two multipliers are bounded above respectively by
$$
 \frac{4(2.01)^{33}(1.13)}{33!(1-2.01/34)},\qquad
 \frac{52(1.01)^{27}(1.04)}{27!(1-1.01/28)},
$$
both below $10^{-26}$. This proves the estimate without any inverse power of the shortest radial or temporal cell. The signed tests and tube checks for a complete corrected movie are still required.

The vector spline in the new normal displacement must be used as represented. A unit normal obtained by normalizing that spline is generally not cubic; such a field needs its own certified representation and remainder before applying this degree count.
