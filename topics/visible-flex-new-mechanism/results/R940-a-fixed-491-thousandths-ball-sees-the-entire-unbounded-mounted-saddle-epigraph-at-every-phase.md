# A fixed ball of radius .491 sees the entire unbounded translation epigraph at every phase

In the stationary plateau frame let $O=(.08,-1.965,.525)$. On the entire original moving graph, with outward normal pointing below the epigraph, one has
$$
 (X-O)\cdot N>.491,\qquad 1/10\le\mu\le10,\qquad(x,y)\in\mathbb R^2 .
$$
The whole ball $B(O,.491)$ is in the kernel of the epigraph, meaning that every segment from that ball to any point of the epigraph stays in the epigraph. The same ball belongs to the fixed solid on the other side of the stationary fillet construction, which is convex. These statements concern the two original complete solids separately.

## One-dimensional terminal estimate

Use the native orthogonal world axes before mounting. Put $S=.92$, $a=.075$, $\ell=\pi/4$, $p=\mu a$, $q=-a/\mu$, $c=\sqrt{1-p^2}$, $e=\sqrt{1-q^2}$, and $h=\sqrt{1-a^4}$. Relative to the material point $(\ell,\ell)$, the coordinates $(x_o,y_o,z_o)$ of $O$ in these axes are the sum of $O_i$ times the three rows
$$
 T=(c,0,p),\quad
 [(0,e,q)+a^2T]/h,\quad
 (-p e,-c q,c e)/h .
$$
Write the graph as $z=f(X)+j(Y)$. Its separate slopes are monotone increasing and decreasing, respectively, and are constant beyond the two junctions in each variable. Each generating height is even, hence its two junction heights agree. The positive horizontal junction coordinates are
$$
 X_e=S\int_0^\ell\sqrt{1-p^2\sin^2(2x)}\,dx,\qquad
 Y_e=S\int_0^\ell\sqrt{1-q^2\sin^2(2x)}\,dx .
$$
For the concave generator $j$, the tangent value at $Y_e+y_o$ from a contact $Y$ has derivative $(Y_e+y_o-Y)j''(Y)$. Its maximum occurs at one of the two affine ends. Thus its relative tangent height is at most
$$
 M_y=\max\{(q/e)y_o,\;-(q/e)(2Y_e+y_o)\}.
$$
The maximum magnitude of its slope is $|q|/e$. Bound $Y_e$ above with the first ten negative terms of the binomial expansion of $\sqrt{1-z}$ and the exact sine moments $\binom{2k}{k}/4^k$. The negative sign of $q$ makes an upper bound on $Y_e$ sufficient.

For the first generator, retain the actual slope at $-\ell\le x\le\ell$. Its relative tangent height is
$$
 M_x=-Sp\cos(2x)/2+(x_o+S I_x)t_x,\qquad
 t_x=\frac{p\sin(2x)}{\sqrt{1-p^2\sin^2(2x)}},\quad
 I_x=\int_x^\ell\sqrt{1-p^2\sin^2(2v)}\,dv .
$$
Use $c(\ell-x)\le I_x\le\ell-x$. Each of the two exterior affine lines has its tangent at the corresponding endpoint. A lower bound for
$$
 (z_o-M_x-M_y)/\sqrt{1+t_x^2+(q/e)^2}
$$
above $.491$ implies the desired support inequality on the entire graph.

The integer source uses denominator $2^{54}$, outward integer square roots, $223/71<\pi<22/7$, and a degree-19 sine polynomial with an outward remainder of $37/2^{54}$. Its 4,824 terminal rectangles cover $(\mu,x/\ell)\in[.1,10]\times[-1,1]$. It visited 9,647 rectangles with maximum depth 20. The least lower numerator is $8845101664105602$ on the common denominator $18014398509481984$. This rectangle has $\mu\in[9.883984,9.922656]$.

## Visibility

Every $y\in B(O,.491)$ lies strictly on the epigraph side of every tangent plane in the radial sense $N(p)\cdot(p-y)>0$. The boundary point vertically above or below $y$ shows $y$ lies inside the epigraph. At every intersection of a ray from $y$ with the graph, the ray crosses transversely toward the exterior. It cannot cross back, which proves the segment assertion. For the stationary piece, the entire ball $B(O,.001)$ lies in the core $\overline B(C,1.69)\cap\{z\ge .49\}$, as follows directly from its specified coordinates. The $\,.49$ offset of this convex core therefore contains $B(O,.491)$.

For one auxiliary inward center $a$, one outer center $b$, site radius $R$, and a proposed common central ball $B(O,c_0)$, the further cross-piece test is the scalar quadratic
$$
 |b-O-s(a-O)|^2\ \ge\bigl(R+c_0+s(R-c_0)\bigr)^2,\qquad 0\le s\le1 .
$$
It follows by taking the convex hull of the central ball and $B(a,R)$. The global epigraph estimate discharges all comparisons internal to that epigraph. Exterior balls from a different physical piece and independent separators still require their own inequalities.

The integer source is [the full two-parameter support certificate](../scripts/r940_certify_a_491_thousandths_star_kernel_of_the_whole_time_mounted_saddle_epigraph_in_two_scalar_variables.mjs). The exact stationary-core and site placement appear in [the independent footprint verifier](../scripts/r940_cover_the_previous_focal_plane_sections_with_ninety_one_centers_visible_from_the_same_large_central_ball.py).
