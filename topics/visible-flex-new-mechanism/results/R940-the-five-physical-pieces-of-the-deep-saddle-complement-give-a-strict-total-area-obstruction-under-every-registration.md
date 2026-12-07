# The entire five-piece mixed annulus has explicit physical two-jets and a certified endpoint area gap

The closed surface in [the deep initial saddle construction](R940-a-deep-initial-saddle-and-a-positive-disk-on-one-thick-sphere-pass-every-hard-material-pair-distance-at-every-time.md) has two fixed material disks, each isometric throughout the motion. Its literal complementary annulus has area greater than 42 initially and less than 41 finally. A common metric with symmetric relative error $\epsilon$ on this annulus would require $\epsilon>1/83$. Even after arbitrary registration of the **entire two endpoint spheres**, one must have $\epsilon>1/107$. Both conclusions concern these actual images. Changing the free surface can change the areas while keeping every previously certified hard material trajectory and the initial distance theorem.

## The two edge curves

Use the notation of the preceding result. The inner body is the radius-$b=1.85$ ball with center $c$ clipped by the upper support planes and the lower offset graph. The outer parallel radius is $R=.465$. On a true physical rim with position $F$ and outward normal $N$, the associated core contact is $A=F-RN$.

For the upper disk write $u$ for the true azimuth, $e=1-q^2$, $d=1-(\lambda+\lambda^{-1})\xi^TT\xi$ and $T=\operatorname{diag}(\lambda,\lambda^{-1})$. Its slope coordinates are $w=N_h/N_z=C(u)T(\cos u,\sin u)$, where $2q/C=2\sqrt d-e/\sqrt d$. The slope disk is strictly convex. Indeed $d>8/9$, $|d'|<.106$, $|d''|<.211$. For $h(d)=2\sqrt d-e/\sqrt d$ these give $h+h'd''+h''(d')^2>.4$. This is exactly positivity of the polar curve's signed curvature before applying the invertible positive determinant map $T$. The strict positive curvature of the true disk and its regular inner parallel give the strictly convex dual potential $H(w)=A_z+w\cdot A_h$, with $\nabla H=A_h$. Thus the whole continuation of the support envelope is the graph of $\min_{\bar W}(H(w)-w\cdot x_h)$. In the exterior its minimizer belongs to the true boundary, with $x_h-A_h$ on the outward normal ray of $\bar W$.

The unit spatial generator there is $D=(N_u\times N)/|N_u\times N|$. Its horizontal part is orthogonal to $w_u$ and points out of the slope disk. The full edge on the auxiliary sphere is
$$
v=(A-c)\cdot D,\quad L=-v+\sqrt{v^2+b^2-|A-c|^2},\quad Q=A+LD,\quad B=(Q-c)/b .
$$
The previous strict inner-ball clearance makes $L>0$ uniformly. The upper envelope graph is even and concave. Along each horizontal ray its height is nonincreasing, its central height above $c$ is at most $.655$, and its slope norm is at most $.81$. At a sphere intersection with graph height above $c$, the horizontal radius exceeds $\sqrt{1.85^2-.655^2}>1.72$ and the squared distance along the ray has positive derivative. Below the center it has positive derivative as well. The sphere edge is a simple radial graph. Its material angular parameter has positive azimuthal derivative since the smooth two-parameter ruled chart is regular and the sphere intersection is transverse.

On the lower graph use unrotated polar material labels $(r\cos u,r\sin u)$ and let $G(r,u)=|A-c|^2-b^2$. The physical rotation is around the vertical through $c$ and preserves this expression. At $r=0$ the graph is inside the sphere. For $r\ge3$ the horizontal norm of $A$ is at least $.8(.92)r-.465(.601)>1.85$. At *every* root, for all times and material angles, the directed calculation proves
$$
d_r=(A-c)\cdot A_r>.2,\quad d_u=(A-c)\cdot A_u,\quad
\det\bigl(A_h,\ d_r A_{u,h}-d_u A_{r,h}\bigr)>1/40 .
$$
Hence there is one simple root $r_*(u)$ and its physical azimuth increases strictly. Reflection gives all four quadrants. The first certificate covers the whole root set in $[0,1]\times[0,3]\times[0,\pi/2]$ with 10,763 directed boxes and maximal bisection depth 22. The earlier upper support separation at the entire lower core graph's maximum possible height ensures a nonempty full latitude band between the two edge curves.

## Physical partition and derivatives

From the upper rim to the lower rectangle the five physical pieces, in order, are:

1. The developable surface $F+\ell D$, $0\le\ell\le L$, with outward normal $N$.
2. The upper circular edge rounding $Q+R\,n$, with $n$ running along the shorter great-circle arc from $N$ to $B$.
3. The part of the sphere $c+(b+R)n$ between the two edge curves. Its three charts go from the upper edge to a uniform latitude, between two uniform latitudes, and from there to the lower edge.
4. The lower circular edge rounding with its true two support normals.
5. The original physical translation graph back to the hard rectangle, on the material domain inside $r_*$ and outside the rectangle.

These cover the full complementary annulus. The outer parallel description identifies both real support normals on the rounded edges. There is no upper–lower direct contact. The two neighboring pieces agree in position and tangent plane. Their second fundamental forms can have different one-sided limits. The raw surface is $C^{1,1}$, and the earlier relative smoothing applies with arbitrarily small $C^1$ and geometric loss.

[Complete two-jet chart evaluator](../scripts/r940_develop_all_seven_actual_two_jet_charts_of_the_whole_mixed_curvature_annulus_between_the_analytic_disk_and_translation_saddle.py) evaluates the elliptic primitives, their derivatives, spherical normal arcs and the implicit lower foot in physical coordinates. It records $X,X_v,X_u,X_{vv},X_{vu},X_{uu}$, actual normal, Gram, second fundamental form and both curvatures for every chart. The square's four radial angle seams use consistent one-sided boundary labels. Run 47873245407 completed all six jobs. Five physical times were computed on three independent grids each. The finest areas in chronological order were $46.323929,44.256885,41.677112,38.623960,37.583651$. The magnitude of the largest sampled curvature on each was $1/.465$ up to roundoff, attained on a circular rounding. These numerical totals are separate from the directed endpoint proof below.

## Directed surface integrals

The upper developable area density, per $du$, equals
$$
L(D\times F_u)\cdot N+\tfrac12 L^2(D\times D_u)\cdot N .
$$
Indeed the oriented area density is affine in the generator parameter and the chart is regular. For either rounded edge let $T_Q=Q_u/|Q_u|$, $N_1,N_2$ its two endpoint normals, and $\alpha$ their angle. Its area per $du$ equals
$$
R\bigl[\alpha|Q_u|+R\tan(\alpha/2)(N_{1,u}+N_{2,u})\cdot T_Q\bigr].
$$
To see this, use great-circle angle $w$ and write $n=\cos w\,N_1+\sin w\,W$, $W=(N_2-\cos\alpha\,N_1)/\sin\alpha$. Since $T_Q$ is perpendicular to both normals, the signed density is $R(|Q_u|+R n_u\cdot T_Q)$. The sign is positive by regularity of the outward parallel and continuation from offset zero. Integrating in $w$ gives the expression above.

On a radial spherical edge the contribution to the sphere's area is $(b+R)^2\int n_z\,d\arg(n_h)$, with the lower edge subtracted. This follows by integrating $\sin\theta\,d\theta\,d\phi$ on each physical meridian. For the final graph write $S=.92$ and $E=.06$. Its material area density is between $S^2\sqrt{1-E^4}$ and $S^2$. Its parameter area is $2\int_0^{\pi/2}r_*^2\,du-4(.72)(.75)$. The formulas require only two one-dimensional edge integrals per endpoint. They do not assume a single material angle is a shared azimuth of the two curves.

[The directed integration program](../scripts/r940_certify_the_complete_conformal_area_gap_by_directed_integrals_of_the_two_true_seams_of_the_mixed_curvature_annulus.py) bounds the lower elliptic primitive by a 16-term binomial expansion with explicit absolute tail, and encloses the root separately from each side. It propagates the true implicit derivative $r_*'=-G_u/G_r$ through all surface terms. Run 47875314456 proved the strict predicates against the unrounded Arb intervals, using 1,024 and 512 cells per quadrant initially and finally. Jobs 146825304679 and 146825304158 returned success. The machine-readable summaries and hashes are available in the run under the two endpoint artifact names.

In two dimensions a relative quadratic-form bound $(1-\epsilon)g\le g_t\le(1+\epsilon)g$ bounds area density by the identical factors. The two complement areas therefore force $(1+\epsilon)/(1-\epsilon)>42/41$. The hard material areas agree exactly, and their sum is less than $12$, since it is at most $1024\pi q^2+4(.72)(.75)(.92)^2$. The ratio of the complete endpoint areas consequently exceeds $54/53$, yielding the registration-independent $\epsilon>1/107$. Strict inequalities persist for sufficiently small relative smoothings with fixed hard open subpatches. The connector's five physical pieces and the hard-pair distance certificate remain available as source geometry for a genuinely changed free metric.
