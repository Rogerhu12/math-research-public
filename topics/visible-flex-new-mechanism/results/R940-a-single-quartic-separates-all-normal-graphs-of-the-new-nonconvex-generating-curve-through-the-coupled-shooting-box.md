# A quartic separator and the complete normal tube of a nonconvex torus

**Proved.** Use the [second and fourth angular shooting experiment](../notes/2026-12-13-two-angular-equations-on-a-new-nonconvex-meridian-and-the-mean-geometry-of-its-torus.md), at zero physical amplitude. Every torus in the full simultaneous box
$$
 -.283887\le c_+\le-.283886,\quad
 .263147\le c_-\le.263149,\quad
 -1.387161\le d_-\le-1.387159
$$
is a $C^2$ embedded torus of diameter below $11.852$ and reach at least $1.187$. In particular this applies equally to any exact common root in that box. Existence of a root and extension to nonzero amplitude are separate.

## A planar rolling test involving one offset only

Let $R=3.249$, $h=4.373$, $s=1.187$. On the upper half of each side write $x=\sin t$, $z=h\cos t$, $0\le t\le\pi/2$. For $\sigma=\pm1$ set
$$
 r=R+.146x^2+.203x^4+
 \sigma x(2.3-c_\sigma x^2+d_\sigma x^4+e_\sigma x^6+
                  g_\sigma x^8+l_\sigma x^{10}),
$$
where
$$
 (d_+,e_+,g_+,l_+)=(.096,-.440,.387,-1.897),\qquad
 (e_-,g_-,l_-)=(.761,.035,.206).
$$
Continue each side to $t=\pi$ by these formulas. At the two tips, use signed $x$ with sign $\sigma$. The first two jets there agree, so these arcs form a closed $C^2$ parametrized meridian. Write
$$
 p=r_x,\quad q=r_{xx},\quad
 L^2=p^2(1-x^2)+h^2 x^2,\qquad
 D=h[xq(1-x^2)-p].
$$
The signed planar curvature in increasing $t$ is $D/L^3$. At normal distance $b$ toward the other side the two offset curves have coordinates
$$
 X_b=r-b\,\sigma h x/L,\qquad Z_b=\cos t\,(h-b\,\sigma p/L).
$$

Here are the four strict tests used simultaneously:
$$
 r>s,\qquad r^2+h^2(1-x^2)<5.926^2,\qquad
 L^6>s^2 D^2,
$$
$$
 \sigma\{X_s-\psi(Z_s)\}/x>0,\quad
 \psi(Z)=R-(.112-.450Y)(1-Y),\qquad Y=Z^2/(h-s)^2. \tag{1}
$$
The tip test is interpreted by continuous extension. In particular $L>0$ everywhere. For $|b|\le s$ the tangent of the offset is a strictly positive multiple of the original tangent by the curvature bound. Hence $Z_b$ decreases strictly from $h-b$ to $-(h-b)$ on each full side. This statement does not require radial monotonicity of $r$ along the side. Thus each side at that offset is a graph in $Z$. Differentiating $X_b$ with respect to $b$ at fixed interior height $Z$ gives $-\sigma L/(h x)$, since the normal is $\sigma(z',-r')/L$ with primes in $t$. The outer graph moves strictly left and the inner strictly right as $b$ increases.

For a given height $Z$ admitting any graph point, the greatest allowed $b$ is $\min(s,h-|Z|)$. If $|Z|<h-s$ the two graphs are strictly separated at this greatest offset by (1). If $|Z|\ge h-s$ they meet there at just their common tip. Monotonicity at fixed height proves that the two families of graphs have disjoint ranges at that height except for the identified tip, and that each family takes every attained radius only once. The entire normal map is therefore injective, including the base curve. All offset radii are positive by $r>s$. Revolution introduces no further intersections because the azimuth can be recovered uniquely. Every point at distance less than $s$ from the compact surface has a nearest foot on a normal, hence a unique such foot. This proves the reach assertion. The second strict test bounds the distance from the origin, proving the claimed diameter. The same argument works for any two such graph sides satisfying the curvature and positive-radius tests and strict separation at the single inward offset.

## Directed coverage

Use the [integer interval script](../scripts/r940_separate_both_entire_normal_graphs_of_the_shot_torus_by_one_quartic.js) without arguments under Node. The endpoints of each polynomial coefficient interval are interpreted via the corresponding integer fractions in the script. Each operation encloses with denominator $2^{96}$ by directed integer division or integer square root. All numerical comparisons that accept an interval are strict integer sign tests. The expressions use $x$ alone on $[0,1]$. Squaring the height covers both reflected halves. At $x$ near zero set
$$
 B=\frac{h^2-p^2}{L(L+\sigma p)},\qquad H=h-s\sigma p/L .
$$
Whenever this denominator is certified positive, $1-\sigma p/L=x^2 B$, whence
$$
 \frac{1-Y}{x}
 =\frac{x}{(h-s)^2}\{H^2-2s(h-s)B-s^2 x^2 B^2\}.
$$
The code evaluates $(r-R)/x$ as a polynomial throughout. Dyadic bisection visits both children of every unresolved interval. Reproduction gives 321 positive leaves to depth 12 for the outer side, and 346 to depth 11 for the inner side, with no unresolved interval. Every test uses the original three parameter ranges, so no conditioning on a particular numerical solution occurs.

The zero-amplitude torus itself is rotational and its circle motion has zero aligned displacement. The strict inequalities give a geometric starting region for the angular equations. They give no specified radius of convergence or amplitude for those equations.
