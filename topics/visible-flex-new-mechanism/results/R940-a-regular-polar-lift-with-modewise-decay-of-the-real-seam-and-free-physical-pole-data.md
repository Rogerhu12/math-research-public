# A polar lift that avoids carrying sharp return transitions across a whole disk

Take the [fixed boundary graph and its real jets](./R940-a-fixed-smooth-graph-for-both-full-boundaries-and-the-two-polar-jets-on-the-even-roll.md). A quintic in the radial parameter extends the two jets. However, a curvature transition of width $.00072$ would enter that extension at full angular resolution far from the seam. Here is a decaying alternative with free pole jets. This is a position lift, with no assumption of solvability of the remaining metric equations.

Use radius $\rho=1-r$, seam at $\rho=1$, and the fixed angle $\alpha=2\pi u/21$. Take all three vector coefficients $(X,D,E)$ at the seam with derivatives in **inward** $r$. For a periodic function use complex Fourier coefficients indexed by $j\in\mathbb Z$. Set $m=|j|$, $b=1-\rho^2$. Define the lift by its modes
$$
 U_j(\rho)=\rho^m\left[X_j+\frac b2(D_j+mX_j)
 +\frac{b^2}{8}\{E_j+(2m+1)D_j+m(m+2)X_j\}\right].
$$
Then $U$ is a real $C^2$ disk map with the exact specified seam two-jet. It depends continuously in $C^2$ on data in $H^3\times H^2\times H^1$ of the circle. These spaces apply to the indicated moving strip for constant choice of the seam speed $d>0$. The map is smooth at the pole and throughout the open disk. One can prescribe an arbitrary additional value, linear jet and symmetric quadratic jet at the pole by smooth corrections with identically zero seam two-jet. One can also vary the interior in every frequency while keeping these pole data.

To prove this, expand at $r=0$. The first three terms of $(1-r)^m$ are $1-mr+m(m-1)r^2/2$. With $b=2r-r^2$ multiplication gives $X_j+rD_j+r^2E_j/2$ through degree two. For $1/2\le\rho\le1$, the coefficient multiplying $X_j$, differentiated $p$ times in $\rho$ and $q$ times in angle with $p+q\le2$, is bounded in modulus by a universal constant times $(1+m)^{p+q}$. For $D_j$ and $E_j$ the exponents decrease by one and two respectively. Indeed a derivative on $b$ costs at most one power of $1+m$ in
$$
 b^a\rho^{m-l}\le C_a(1+m)^{-a}\qquad(0\le l\le2),
$$
which follows from $b\le2(1-\rho)$ and $\rho^m\le\exp(-m(1-\rho))$.

Thus the differentiated series are uniformly absolutely convergent by Cauchy-Schwarz with $\sum(1+m)^{-2}<\infty$. For example for an angular cutoff $M\ge1$, the outer half-disk $C^2$ tail is at most
$$
 C M^{-1/2}\big(\|X\|_{H^3}+\|D\|_{H^2}+\|E\|_{H^1}\big)
$$
using the Fourier norms with weights $(1+m)^{2s}$. One may use just the corresponding tails of these norms. The constant need not be small enough for a useful numerical bound on the actual narrow ramps. The same estimate for differences proves continuous dependence. For the inner disk write $\rho^m e^{ij\alpha}$ as the $m$th power of a Cartesian complex coordinate or its conjugate. The remaining factors are polynomials in $1-\rho^2$. Derivatives of every fixed order on any smaller disk have exponential tails, proving the interior assertions.

For the given seam the width is piecewise polynomial and $C^2$. Its derivatives through the third order are bounded piecewise. The return has a constant frame on each gap and in the adjoining curved portions the curvature vanishes with two derivatives at the join. Along the graph the coefficients $X,D,E$ are respectively at least $C^2,C^1,C^0$, with their next derivatives bounded piecewise. The moving straight interfaces can be checked in the curved chart $s=u+qv$ with constant $q$, and on the gap by the affine physical map. On the front the same check uses $x=cu-v\sin t$. No division by the derivative of $x$ along the graph is needed. These estimates hold uniformly locally in the controls, under the strict length and ruling conditions. For instance the only jumps in the third derivative of the material width are fixed. Derivatives needed at moving gap boundaries of the position through order three, of the first jet through order two and of the second jet through order one have matching limits because of curvature vanishing. This gives the claimed Sobolev regularity and continuous dependence, by dominated convergence on a compact parameter path.

For pole adjustment write $\xi=(\rho\cos\alpha,\rho\sin\alpha)$. If the desired change is a polynomial $Q(\xi)$ of degree at most two through its jet, add
$$
 (1-|\xi|^2)^3\big(Q(\xi)+3|\xi|^2 Q(0)\big).
$$
All additional terms $(1-|\xi|^2)^3 Z(\xi)$ for smooth Cartesian $Z$ vanishing through second order at the origin retain the two jets. Examples are real and imaginary parts of complex monomials times polynomials in $\rho^2$, provided the total degree of each interior monomial is at least three. The Jacobian at the pole can thus be given a fixed positive Gram matrix. This adjustment neither controls regularity elsewhere nor fixes the metric there. A truncated Fourier series also needs a seam correction, or else a direct evaluation of the omitted lift near the seam. The tail inequality concerns exact Fourier coefficients and excludes quadrature error.
