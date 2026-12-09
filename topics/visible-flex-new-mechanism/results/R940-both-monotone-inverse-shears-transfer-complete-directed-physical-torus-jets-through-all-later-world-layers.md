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

For every pre-registration world change evaluate the spline at $q(a)$. For each post-registration change use $(x(a),y(a))$. Apply the subsequent supported world deformations directly to these vector-valued jets using the product and chain rules. Support-boundary cells use the first two derivatives of the positive fifth power, including the clipping point where both vanish. The two special tangent columns at each landmark use their own support radius and anchor. Their additive displacement vanishes at the stored world center. A separate interval evaluation handles the true material point's distance from that center. All twelve supported physical layers of this particular returned surface enter the calculation, after the four possible affine and material-spline changes.

For a site test both principal curvatures. For two distinct sites set $d=Y_j-Y_i$, $a=|d\cdot(N_i+N_j)|$ and $b=|N_i-N_j|^2$. The two ordinary tests use $2r|d\cdot N_i|/|d|^2$ and $2r|d\cdot N_j|/|d|^2$. The opposite-normal test uses $r(a+\sqrt{a^2+|d|^2 b})/|d|^2$. A directed lower bound greater than one at $r=D_0^-/10$ excludes the physical body for every allowed radius. A strict directed upper bound less than one at $r=D_0^+/10$ verifies that particular test. The preserved bank covers one phase and finitely many spatial points. The remaining material points, times and common metric require separate analysis.

## Two original endpoint positions through the frozen center fields

Start with the two identified material positions inside the original interval boxes, including each Euclidean projection-error radius. Evaluate all accepted cardinal displacements rationally at those material coordinates. Both triangular material shears fix them by their rational pivot identities. Evaluate all affine-plus-spline world maps on the position boxes and then every supported displacement on the resulting intervals, using the stored binary world centers as exact model inputs. In a mask's small central region the cancellation-free expression for $1-(1+5q)(1-q)^5$ is $q^2(15-40q+45q^2-24q^3+5q^4)$. No true marked position is identified with a binary center.

At each layer let $b_t$ bound the difference between its two additive bump displacements on the genuine endpoint boxes, and let $1+s_t$ be the positive similarity factor. The actual chord length at phase $t$ differs from $(1+s_t)$ times its old length by at most $b_t$. If the initial chord is longer and exceeds the terminal chord by at least $2m$, the terminal chord is at most $D_0^+-2m$. For $s_1\ge0$, the next half-difference is at least $m-(|s_0|D_0^+ +s_1(D_0^+-2m)+b_0+b_1)/2$. An analogous estimate uses each sign when the terminal chord is longer. At every layer intersect this argument with the independent interval bounds on the four true positions. A strict positive material margin is reported only if the final result exceeds $0.3D_0^+$. The interval calculation produces an explicit true-position enclosure even when the requested margin is unresolved.

## Directed result for the actual twelve supported layers

At the same frozen physical field as run 48265145849, the propagated two-marker position intervals and the independent long-chord proof give

$$9.46901725<D_0<9.53653459,\quad \delta_{\rm mat}>2.91711250,\quad \delta_{\rm mat}-0.3D_0>0.05615212,\quad \delta_{\rm E}>1.15284042.$$

All four true endpoints passed through the actual marked and unmarked physical maps. The zero-at-a-binary-center shortcut is unnecessary. These are continuous-world endpoint and diameter bounds. They give no bound on the common-metric error or full-time reach.

At $t=1/2$, all 123 genuine directed focal tests have ratio at most $1090249273315/1099511627776<0.992$ at the new working radius. Of 15006 ordered ordinary ball tests, 14551 have upper bound below one. Of 7503 opposite ball tests, 6941 have upper bound below one. The 455 and 562 remaining tests respectively have overlapping enclosures. None has a directed lower bound above one at the minimum radius. The widest upper bounds occur at materials 49 and 44. Raw distances and normals are enclosed independently, which can substantially widen short-chord estimates.

Run 48274574302, job 148200866372, artifact 16268951419 (62838 bytes, SHA-256 `f1bd76fdb1c99f51ab576162c1df026b90a4a9dcb2f73a0158c9b35afb84aa91`). The committed input is `22e9cf5c05d3fe28302c4104f8a001b76db3eeac`. The artifact contains exact rational endpoint budgets, interval coordinates of all four marked positions after every endpoint sequence, and the 123 complete directed jets with material registration.
