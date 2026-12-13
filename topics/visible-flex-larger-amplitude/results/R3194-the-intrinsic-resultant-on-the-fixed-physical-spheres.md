# R3194. The intrinsic resultant on the fixed physical spheres

**Proved for the actual fixed initial metrics.** The intrinsic resultant of R3186 is nonzero almost everywhere on the initial sphere of R2151 and on every immersed initial sphere obtained by adding fields of the following kind in the same coordinates. Up to a set of area zero, take a countable cover by regular open rectangles with polynomial dependence on physical radius, of degree at most 14 on the shoulder and 26 on the disk. These degree bounds are for the **added position**. Its angular coefficients may be arbitrary $C^5$ functions locally. Assume spatial $C^2$ globally as before.

This includes the B sphere, the R2698 sphere, the joint R3002 and R3127 initial spheres and the unmodified sphere. Indeed the added spline layers are piecewise radial quintics, with trigonometric angular functions. Thus the intrinsic condition for R3186, R3226 and R3242 is settled on these inputs. In particular **no isometric $C^2$ immersion of any of these metrics has an open patch foliated by straight segments in a $C^1$ direction field**. There is no degree restriction on that immersion. The near-maximizer conditions and quantitative iteration in R3242 remain to be proved for a refining sequence.

## Which radial coefficients matter

Use $x=\log r$, with $r>0$ the ordinary (unnormalized) shoulder or disk radius, and longitude $\theta$. Within a piece put $w=1/r$ and $n=25,47$ in chart order. Write $X$ for the physical initial map. The original R2151 spectral position at zero has radial degree at most $n$ by R2966. The native polynomial and the regularity correction of degree at most five can be omitted from the high coefficients. The same holds for the additional fields in the assertion. This is a formal expansion of each piece, with no geometric assumption on a continuation of that piece.

Take $U_i=w^n\partial_i X$, $V_{ij}=w^n\partial_i\partial_j X$ with indices $0,1$ denoting $x,\theta$. All are regular at $w=0$. Let
$$
 G_{ij}=U_i\cdot U_j,\quad N=U_0\times U_1,\quad d=N\cdot N,\quad
 K=\det(N\cdot V_{ij})/d^2.
$$
Where $d(0,\theta)\ne0$, all divisions allow ordinary power series. The physical metric and Gaussian curvature are $g=w^{-2n}G$, $k=w^{2n}K$. The Christoffel symbols are $G^{i\ell}U_\ell\cdot V_{ab}$ for upper index $i$ and lower indices $a,b$.

The R3186 geodesic derivative $L$ on a polynomial in coordinate velocities $v^0,v^1$ preserves a common power of $w$. More precisely
$$
 w^{-a}L(w^a f)=v^0(-w\partial_w-a)f+v^1\partial_\theta f
 -\Gamma^i_{j\ell}v^jv^\ell\partial_{v^i}f.
$$
Thus, for the binary forms
$$
 A=5(Lk)^2-4kL^2k+16k^3 g(v,v),\qquad B=LA,
$$
we can compute
$$
 R=\operatorname{Res}_v(w^{-4n}A,w^{-4n}B)
$$
by power series with no negative shifts of radial index. This differs from the physical resultant by $w^{-20n}$. In particular the coefficient at index $j$ depends only on the radial degrees $n,n-1,\ldots,n-j$ of the initial position and angular derivatives through order five. The last order suffices because $k$ uses only two position derivatives by the displayed Gauss formula, and the forms use at most three more.

## Two rigorous evaluations

Use the R2151 frozen matrices with their exact seam conditions, the initial spectral words and $\theta=1/3$ radian. The following wide open intervals contain the coefficients. The subscripts are powers of $w$.

Chart | $d_0$ | Curvature coefficient | Resultant coefficient
---|---:|---:|---:
Shoulder | $(2.932,2.933)10^{-12}$ | $K_1\in(1702510,1702511)$ | $R_{10}\in(2.009,2.010)10^{81}$
Disk | $(1665558699,1665558700)$ | $K_2\in(-2.354,-2.353)10^{-5}$ | $R_{20}\in(1.634,1.635)10^{-23}$

[Run 49081775443, part 0](https://github.com/Rogerhu12/math-research-public/commit/fb2893bc4d52b9b2540c95c6ce9a706d62d4ebd3). Use the two GEODESIC_ELIMINATION lines. Reconstruct the Chebyshev and Jacobi words by the polynomial recurrence and binomial formula of R2966. The program starts at 3072 bits and sets Arb precision to 1792 bits for the series calculation, including reconstruction of the corrected basis. It keeps 16 and 42 radial coefficients respectively and six angular Taylor coefficients at the fixed longitude. In the series product drop terms at or beyond those lengths. For division by $d$, solve coefficients of $d\,d^{-1}=1$ in increasing bidegree. Longitude differentiation consumes one angular order, so the constant angular coefficient after the indicated differentiations is enclosed. The determinant uses three shifted rows of the quadratic and two of the cubic, expanded over permutations. Only nonzero inclusions in the table are needed, with no assertion that earlier coefficient enclosures containing zero represent exact zeros. Report SHA-256

    25bc45e71918957f17d2348709a9372167b1149423abcee785ce24016562e553

The displayed $R$ entries use only degrees at least $15$ and $27$ respectively. The functions $d_0$ and these two coefficients in their respective charts are thus independent of the unknown lower fields. They are trigonometric polynomials or quotients thereof with denominators powers of $d_0$. The evaluation proves that after clearing the denominators neither required numerator vanishes identically. Off finitely many longitudes the indicated expansions therefore exist and the corresponding resultant coefficient is nonzero. The evaluation longitude need not belong to the physical rectangle under consideration because the high coefficients are common to all rectangles on that chart.

At each such longitude the physical resultant is rational in radius on the rectangle and is nonzero as a rational function by the expansion. It vanishes at only finitely many radii there. Fubini proves the assertion over the entire countable cover. For the no-ruling conclusion use the R3186 transverse Jacobi argument on any subrectangle of a proposed patch. Its unit ruling direction would give a common projective zero of the two forms throughout a nonempty open set. The $C^5$ assumption within rectangles supplies the differentiations used by that argument.
