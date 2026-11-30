# The two interior balls exclude the lowered radius-three-quarters layout

Consider the full disk $E(p)=(p-\bar p^3/3,\Re p^2)$ through $|p|=3/4$, the stationary wall of parallel radius $S=2/5$, upper height $-29/20$ and equatorial depth $1/16$, and the coherently registered material openings in [the complementary-center calculation](R938-complementary-centers-and-a-diameter-budget-for-the-lower-wall.md). Write $D$ for the diameter of a closed embedded completion in phase zero, $\Omega$ for its bounded complementary component, and $\rho=D/10$.

The reach assumption implies that each open ball of radius $\rho$ displaced along the inward normal lies in $\Omega$. This follows first for radii below $\rho$ by the normal tube, then by taking their increasing union. Also $\operatorname{diam}\overline\Omega=D$: any maximizer for two points of the compact closure can be pushed farther along its line if one point is interior. Two inward centers $I_p,I_q$ must therefore obey $|I_p-I_q|+2\rho\le D$, by approaching the two opposite supporting points of their balls along the line of centers.

Use the hard high-axis point $p=(39/64,0,9/16)$ with outward normal $(-24/25,0,7/25)$. On the actual bottom use the unmarked $q=(-13/10,0,z_b)$ with outward normal $-e_z$. This lies within the true bottom radius $R_i>1.32$, outside all three engraved supports. The vertical integral of the equatorial pulse is exactly $1/16$; the rounding term is downward. With the displayed exact constants, $z_b< -29/20-4/5-1/16=-37/16$. The same strict bound holds for the stored binary constants: $Z_t<-1.4499$, $S>.3999$, $c>.0029$, and $\int_0^\pi\sqrt{\sin\theta}\,d\theta>1$, so the negative rounding contribution more than pays the possible $.0003$ increase. The material orientation matches both normals: its radial–angular cross product points up on the disk and upper flange, and reaches the down normal at the bottom by continuation over the stationary meridian. These hard traces fix the relative orientation. There are two choices for which global orientation points into the bounded body.

For the outward assignment just described, suppose first $D\le41/10$. Both difference components of the interior centers have the indicated positive lower bounds, so
$$
 (4D/5)^2\ge (611/320+12D/125)^2+(23/8-16D/125)^2 .
$$
This requires
$$
 \frac{384}{625}D^2+\frac{1847}{5000}D
 \ \ge\ \left(\frac{611}{320}\right)^2+\left(\frac{23}{8}\right)^2.
$$
The left side increases with $D$ and fails the inequality at $D=41/10$ by the exact positive difference $4398969/64000000$ (right minus left). Thus $D>4.1$. At the genuine stationary parallel $\theta=\pi/6$ the equatorial pulse is zero and the meridional curvature radius is $2/5+\operatorname{fl}(.003)\sqrt2<.405$. The reach bound by reciprocal absolute normal curvature forces $D<4.05$. This is incompatible with that diameter lower bound.

The alternative possible global choice of bounded side also gives an obstruction. If the prescribed upper flange is inward on its upward side, the **outward side of the marked bottom points upward**. All inward stationary balls are then centered at $q+\rho n_{\rm geom}$, exterior to the original reference convex parallel body. At the two antipodal stationary equator points of radius $R_e>1.72$ the corresponding inward center radius is $R_e+\rho$. Their two full interior balls give $D\ge 2R_e+4\rho$. Therefore $D>3.44/(1-.4)>5.7$, again contradicting the stationary curvature bound. This treats both orientations and uses no restriction on the position of the unknown connector. Changing its metric, length or overhang cannot repair this hard layout.

The full opposed-center comparison for these same prescribed pieces did pass in public run 46401319558, job 141788239049. That comparison places each pair on opposite sides. The present diameter test instead uses the two balls which **both** lie in the bounded body. The upper-height $-29/20$ candidates with active lengths $3.25$ and $3.75$ did not run a spatial solve.
