# Directed transport of middle-phase curvature and rolling constraints through a change of material coordinates

The starting data enclose the positions and two spatial derivatives of the same affine torus at 123 specified material points, all at the middle phase. Each enclosure has its own raw local coordinates $a$. It includes the old registered material coordinates $q(a)$ and their full derivatives through order two. The original input is run 48232101046. The selected physical successor is run 48265145849. The original implicit projections are reused.

In the new registration let $q_1=x+b_1(x,y)$ and $q_2=y+b_2(q_1,y)$. Each $b_i$ is a periodic cardinal spline with exact two-marker controls. The uniform lower bounds on $1+\partial_x b_1$ and $1+\partial_y b_2$ follow from the minimum of the adjacent coefficient differences at the middle time knot. Each scalar map of a lifted circle is strictly increasing and onto. Invert the second equation first, then the first. For either inversion write $f(u,y)=v$ with $f_y\ge m>0$. A floating proposal $c$ gives the directed value enclosure

$$|y-c|\le |f(u,c)-v|/m.$$

The mean-value bound applies for every allowed $u,v$ in the input intervals. Compute the derivatives from the implicit equation at that enclosed $y$ in the same raw patch coordinates. Thus

$$
y_i=(v_i-f_u u_i)/f_y,\qquad
y_{ij}=(v_{ij}-f_u u_{ij}-f_{uu}u_i u_j-f_{uy}(u_i y_j+y_i u_j)-f_{yy}y_i y_j)/f_y .
$$

Recompose both scalar maps and compare every interval component with the old registered jet. A single nonzero determinant sign across the 123 sites fixes the orientation for testing the relative normals. Coordinates may be lifted past a period seam since each spline contribution is periodic.

For every pre-registration world change evaluate the spline at $q(a)$. For each post-registration change use $(x(a),y(a))$. Apply the subsequent supported world deformations directly to these vector-valued jets using the product and chain rules. Support-boundary cells use the first two derivatives of the positive fifth power, including the clipping point where both vanish. The two special tangent columns at each landmark use their own support radius and anchor. Their additive displacement at the landmark vanishes at the time knot. All twelve supported physical layers of this particular returned surface enter the calculation, after the four possible affine and material-spline changes.

For a site test both principal curvatures. For two distinct sites set $d=Y_j-Y_i$, $a=|d\cdot(N_i+N_j)|$ and $b=|N_i-N_j|^2$. The two ordinary tests use $2r|d\cdot N_i|/|d|^2$ and $2r|d\cdot N_j|/|d|^2$. The opposite-normal test uses $r(a+\sqrt{a^2+|d|^2 b})/|d|^2$. A directed lower bound greater than one at $r=D_0^-/10$ excludes the physical body for every allowed radius. A strict directed upper bound less than one at $r=D_0^+/10$ verifies that particular test. The preserved bank covers one phase and finitely many spatial points. The remaining material points, times and common metric require separate analysis.
