# R3515. Can two accurate arcs share an image?

The six physical initial metrics below are pairwise nonisometric. Their only $C^2$ material isometries are sign changes.

For each of two different inputs, let an embedding intertwine its three sign reflections with reflections in three orthogonal planes through a common center. Allow separate centers and frames, and require no relation between the two labellings. If the images are congruent under $E(3)$ then one relative squared-length error exceeds **.022 ppb**. Thus the .01 ppb arcs cannot switch inputs by coincidence at an equivariant join.

## Intrinsic identification

At a pole write $(x,y)=r(\cos\theta,\sin\theta)$. By the pole conditions horizontal components start with $ax,by$ and have no quadratic terms. The height starts with
$$
 c+\tfrac12(\alpha x^2+\beta y^2)+f,\qquad f=r^3\sum_{m\ {\rm even}} c_m\cos(m\theta).
$$
Higher terms are finite sums of powers times angular harmonics. Hence $K=K_0+P+O(r^2)$ with $K_0=\alpha\beta/(a^2b^2)$ and
$$
 P=(\beta f_{xx}+\alpha f_{yy})/(a^2b^2).
$$
The metric denominator changes by $O(r^2)$ and horizontal second derivatives contribute $O(r^2)$ after normal projection.

Off seams, poles and their inverse images, the isometry is smooth by geodesic coordinates so preserves $K$. Continuity extends this to the sphere. Third derivatives of the placement are piecewise bounded even near poles. Thus $K$ is locally Lipschitz and the one-sided directional derivative transforms by the differential. At a nonpolar point that derivative agrees with a linear form on an open half-plane. Nonzero $P$ is even and analytic away from zero so cannot be of that type. The poles are preserved as a pair.

The unique real irreducible factor of odd multiplicity in the rational $P^2$ is $x^2+y^2$ since $P$ is $r$ times an even-harmonic trigonometric polynomial. The differential at a fixed pole therefore preserves the Euclidean form up to scale and also preserves $\mathrm{diag}(a^2,b^2)$. Determinants give scale one. With $a^2\ne b^2$ only independent signs remain. The Christoffel symbols are locally Lipschitz by the same derivative bounds, so a point and differential determine the map by uniqueness along minimizing geodesics. The waist reflection supplies the pole swap. The pole curvatures distinguish the six metrics.

## Matching without prescribed labels

Let $L_x,L_y,L_z$ be quarter lengths of the **material** fixed circles $y=0,x=0,z=0$ respectively. At any equivariant embedding the intersection with each mirror is exactly the image of its fixed circle by injectivity. Hence its quarter length is between $\sqrt{1\pm\eta}\,L_i$ for spectral error $\eta$. For $\eta\le .022\cdot10^{-9}$ the three lengths remain distinct and ordered.

Suppose the images have been identified by any congruence. Both triples force central symmetry with the same center since two give a translation. Use that center as origin. In the closed rotation group $G$ of the image, let $H$ consist of identity and the three half turns of one triple. Its normalizer is $H$, since it permutes the axes and the perpendicular sections, whose lengths are distinct.

If $G$ were infinite, take nonidentity rotations tending to identity, passing to a limiting unit axis. Powers and closure give all rotations about it. Conjugate by $H$ to get all rotations about the signed axes so obtained. The generators add by $(e^{U/n}e^{V/n})^n\to e^{U+V}$. Adding the axis vector to its transform by a coordinate half turn isolates a nonzero coordinate. This gives a quarter turn swapping two sections, impossible.

In a finite 2-group a proper subgroup is strictly contained in its normalizer (act on its cosets by left multiplication and count fixed points modulo two). Thus $H$ is Sylow. The second triple gives another Sylow subgroup, conjugate in $G$. This conjugation preserves the image and takes the three mirror planes to the other three because inversion is common. The quarter lengths must agree in order. Consequently
$$
 \eta\ \ge\ \max_i |L_i^2-{L'_i}^2|/(L_i^2+{L'_i}^2).
$$

## Enclosures

In each row $a^2<b^2$, $P(1,0)\ne0$, $L_z<2.3$. Column radii are $1.1\cdot10^{-12}$. Use $L_x$ for R3002 versus R3127, $L_y$ for every other pair. In particular even the former $L_x$ gap is above $5.47\cdot10^{-11}$.

Input | $K_0$ | $L_x$ | $L_y$
---|---:|---:|---:
R2118 | .1517676565056 | 2.4681397738102 | 2.6230317964611
R2151 | .1540924465500 | 2.4681200221425 | 2.6227350559142
B | .1493611138021 | 2.4681221499398 | 2.6227325327837
R2698 | .1493611137545 | 2.4681221499535 | 2.6227325336054
R3002 | .1493645903514 | 2.4681221498174 | 2.6227325313753
R3127 | .1493615689432 | 2.4681221497603 | 2.6227325313800

[Run 49142490476](https://github.com/Rogerhu12/math-research-public/actions/runs/49142490476), [source](https://github.com/Rogerhu12/math-research-public/commit/9c28d367273b1b38a00f29664a155fb22a698551), part 0. Recover R2118 Hermite, R2151 corrected spectral and B spline words at zero. Append respectively R2698 $W$, R3002 $(w,W)$, R3127 $(w,W,Z_0)$ to B as in the source with checked archive hashes. Use 640-bit Arb. Read the polar coefficients through degree three on the first disk cell. For the waist bound use Cauchy and Parseval, $(\pi/2)\sqrt{\sum m^2(A_m^2+B_m^2)/2}$ in the two horizontal series. For the meridians work on the union cells in $[-1,1]$ coordinates. Truncate the two differentiated components at degree 14, charging twice the discarded coefficient one-norm to the integral. For retained squared speed $c(1+w)$ with $c$ the constant term, bisect until $\rho=\|w\|_1<1/8$. Integrate the binomial through order twelve, adding error $2\sqrt c\,\rho^{13}/(1-\rho)$. Read POLE_SIGNS, POLE_COMPARE, WAIST_BOUND and AXIS_LENGTH. SHA256 of pole and length reports

    58af3f49a2e6e1e0f8ab95eff64e680e7813d31eef131c39c99a6d9e924f3f55
    e0df0bf6359b2d7896228eb1394e620a55cf1a813acd9fadb7d4b347bb2f9507
