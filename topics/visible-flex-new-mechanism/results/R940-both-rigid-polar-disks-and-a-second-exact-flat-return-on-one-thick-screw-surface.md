# A single moving surface with the enlarged rigid two-pole disk and the second flat annulus

**Proved.** The [rigid disk with both poles](R940-one-rigid-disk-on-the-moving-two-pole-handle-and-the-curvature-and-area-still-required-outside-it.md), of area $>23.84$ and positive Gauss mass $>7.82$, is compatible with the [second exact flat return](R940-two-disjoint-flat-annuli-on-one-exactly-isometric-thick-two-boundary-screw.md). Retain all those enlarged angular sectors on one genus-one surface with two boundary components. For every pitch $-.245\le h\le1.557$ the embedding is $C^2$ with the same material metric and both opposite-center bounds at $.87$. The initial diameter is $<8.6578$, and the terminal material displacements of both signs exceed $.30D_0$. Spatial $C^2$ continuity in pitch holds. This includes the full flat stadium annulus, both of the old polar neighborhoods, and the entire moving hyperbolic waist on a narrow fixed width.

## Two disjoint changes on the physical screw

Take the [first exact hyperbolic return](R940-an-exactly-isometric-thick-punctured-torus-with-a-closed-hyperbolic-return.md) with [its constant curvature window](R940-the-exact-hyperbolic-return-continues-through-a-full-width-of-3-10-with-reach-at-least-0-99.md), [negative pole](R940-an-exact-positive-curvature-pole-and-more-than-15-27-units-of-return-area-on-the-same-moving-handle.md), [positive elbow and hemisphere](R940-two-genuine-polar-disks-on-the-same-exactly-isometric-thick-punctured-torus.md) and the enlarged sectors cited above. In this construction use the first station $w_1=121\pi/48$ and the radius-one reference waist, replacing the flat first circle in the two-annulus construction. The second station is $w_2=\pi/192$, with stadium radius $.88$ and half-length $.09$.

The two changes to the periodic warp $j$ have disjoint compact supports, including the translates by $2\pi$. Each is made with the same unchanged transverse coefficient and spin. Each anchor neighborhood is unaffected by the other change up to a single spatial rigid motion depending on pitch, because the other change affects only integration constants there. The signed derivatives of both global primitives remain antiperiodic, so the old screw closes with both changes present. Its first jets converge uniformly to the original ones as the two supports shrink. The hyperbolic and flat frame closures, all control zones and the two rigid disk extensions can thus be used unchanged in their own anchor frames. All local crossing estimates remain those of the two separate constructions. What needs checking is the mutual position of the two new bodies over the complete pitch interval, including the initial diameter.

## Two distances suffice for the full angular ranges

Use the old zero-width unmodified screw curve $X$ and its exterior normal $N$. At station 1 take origin $O_1=X_1-N_1$ and the ordered orthonormal frame
$$
 e=X'_1/|X'_1|,\qquad N_1,\qquad J=e\times N_1 .
$$
Write $O_2=X_2-.88N_2$ in these coordinates as $(x,y,z)$. Every inward center of the limiting stadium is within $.10$ of $O_2$ and every outward one within $1.84$. No orientation bound on its axis is needed here.

The [directed program](../scripts/r940_both_spherical_poles_and_the_second_stadium_share_a_single_opposite_center_window.js) uses the old relative integration with station 1 at zero phase, 768 latitude cells and eight integration subcells each. For station 2 take the intersection of the two adjacent closed boxes for each component of position and normal. The 23 pitch intervals have lengths at most $.08$. In each one also take 24 equal closed subintervals of $[0,\pi/2]$ for the elbow center. All 23 intervals pass without splitting and give
$$
 \sqrt{y^2+z^2}>4.27242,\qquad
 \min_{0\le t\le\pi/2}|O_2-(2\sin t,0,2-2\cos t)|>3.81858 .
$$
At the initial pitch the same calculation yields
$$
           -.685<x<-.567,\qquad 2.439<y<2.662,\qquad 4.031<z<4.155.
$$

On the negative neck, $0\le s\le1.98$, the radius of a signed center from the first axis is $H(s)\pm .87\sqrt{1-G(s)^2}$ with $H=\cosh(s/\sqrt{10})$, $G=H'$. Here $H<1.203$ and $0\le G<.212$. The negative sphere radius is $H(1.98)/\sqrt{1-G(1.98)^2}<1.232$. Thus through the neck, thin waist in the limit, and sphere, inward and outward radial bounds are respectively $.37$ and $2.11$. Against the two opposite signs of the stadium the radial gaps exceed
$$
             4.27242-.37-1.84>2.06,\qquad
             4.27242-2.11-.10>2.06 .
$$
Every center of the positive elbow and terminal hemisphere is at distance $.13$ inward or $1.87$ outward from a point of the quarter circle in the second test, including its terminal point. The ordered opposite-center separations against the stadium are therefore greater than
$$
               3.81858-\max(1.84+.13,.10+1.87)=1.84858 .
$$
All four bounds exceed $1.74$. They cover even all azimuths on the indicated reference pieces, independently of which angular sectors pass the old screw tests.

Initially the negative return inward centers have first coordinate between $-2.61$ and $.01$ by the negative pole estimate. Their distance to any stadium inward center is less than
$$
         \sqrt{2.61^2+(\sqrt{3^2+4.3^2}+.37)^2}+.10<6.31 .
$$
The quarter-circle coordinates each vary between zero and two in the first and third components, so the positive-side inward comparison is less than
$$
              \sqrt{3^2+3^2+4.3^2}+.13+.10<6.28 .
$$
These are below the limiting diameter budget $6.91771$ of the first body. All new mixed margins are strict and persist for sufficiently small fixed choices of supports, widths and controls. The earlier estimates control the other pairs. In particular the actual surface diameter at the initial pitch can stay below $8.6578$. The original central material points survive, and there is still a positive-width analytic screw patch for the unmarked motion criterion in a future closure.

The two transverse loops have disjoint inward compressing disks. For the first this follows from the hyperbolic waist proof and for the second from the [stadium projection argument](R940-two-disjoint-flat-annuli-on-one-exactly-isometric-thick-two-boundary-screw.md#two-actual-disjoint-compressing-disks). Each is contained inside inward open balls apart from its boundary. The two disks are near their respective plane models of radii at most $1$ and $.97$, whose centers are separated by at least $4.27242$. The enlarged rigid disk does not identify any free sides. Two exterior material disks remain to be constructed with the common metric and the quantitative rolling requirement.

The four principal return arguments are also available in the first text entry of the individual sources for the [geodesic crossing](https://github.com/Rogerhu12/math-research-public/blob/b23f2fb12c7ec64e4b322cbe7717b176338f3e34/topics/visible-flex-new-mechanism/computations/marked-disk-A.json), [full annulus](https://github.com/Rogerhu12/math-research-public/blob/df0c273c73b74d58d5e0b9c7581ff8e0dcbe16f4/topics/visible-flex-new-mechanism/computations/marked-disk-A.json), [negative end](https://github.com/Rogerhu12/math-research-public/blob/b997e920ad2a9fbb1cdc79f82f1b8616843615a2/topics/visible-flex-new-mechanism/computations/marked-disk-A.json), [elbow end](https://github.com/Rogerhu12/math-research-public/blob/1c6b6956a21a/topics/visible-flex-new-mechanism/computations/marked-disk-A.json).
