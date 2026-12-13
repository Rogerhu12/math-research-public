# A long bend with one whole stationary side and only two unpaid disks

**Proved.** Change the initial planform of the [four-disk carrier](R940-four-whole-side-disks-filled-at-one-metric-by-a-moving-transverse-cylinder-and-four-controlled-flat-strips.md). Two entire side disks, including all the high filling on one side of a transverse section, can be stationary and paid for at the same metric as a moving equatorial band through the whole other side. The equator includes a material mark which crosses from the circular end to the inner bend. The stationary part by itself extends through $1.10$ radians of the initial bend up to arbitrarily small trimming. The common region has area **greater than 90**. The two disks still requiring a common metric are on just one moving bend. In the ideal limit this bend is homogeneous in the angular coordinate in each pose.

There are smooth embedded spheres with this assignment and
$$
       D_0<9.964,\qquad \inf_t \operatorname{reach}>1,\qquad
       \delta_{\rm mat}>3.084,\qquad \delta_{\rm E}>1.611.
$$
Both displacements occur at the same last clock. One can keep the area form, volume and integrated mean curvature fixed throughout. We give also an exact contraction on the initial side for paths from the stationary cut to any point of the initial inner rim. The contraction concerns a one-sided length test and does not supply an isometry on either unpaid disk.

## 1. A planform beyond a half turn

In planar coordinates $(x,z)$ put $T(v)=(\cos v,\sin v)$ and $n(v)=(\sin v,-\cos v)$. Use the parameters
$$
 B=2.93,\quad b=1.004,\quad H=2.69,\quad h=.24,\quad
 \alpha=1.10,\quad F=3.65,\quad G=1.92,\quad D=BF=10.6945.
$$
At clock $t$ decreasing from $F$ to $G$, put $C=D/t$. The axis consists of
$$
 B(n(v)-n(0)),\quad -\alpha\le v\le0,
 \qquad
 C(n(v)-n(0)),\quad 0\le v\le t.
$$
It is a single circular arc initially. Its two portions have fixed lengths, and only the second changes. Denote the axis by $\gamma_t$ and take the body
$$
                 (\gamma_t\times[-H,H])+\overline B_b^3,
$$
with height $y$ in the remaining coordinate. We use the boundary of this body.

Here the planar radius through which all normal rays and end cones are single is at least $2.025$. Indeed compare axes at two ordered angles $u<v$. For $v-u\le\pi$ project the chord on $T((u+v)/2)$. The projection is at least $2B\sin((v-u)/2)$ since arclength per unit angle is everywhere at least $B$. Opposite displacements by normals of lengths below $2.025$ cannot cancel it, and any outward tangential components at the two ends increase the projection or leave it unchanged. For $v-u\ge\pi$ the ordinary distance is at least
$$
               2B\sin((v-u)/2)\ge 2B\sin(4.75/2)>4.0649 .
$$
For a single arc this is immediate. When $u<0<v$, write the chord as the reference radius-$B$ chord plus $(C-B)(n(v)-n(0))$. The latter vector makes angle $|u|/2$ with the reference chord and has nonnegative projection onto it. This proves the claim including the two end cones. In particular the reach of the planar axis is at least $2.025$.

Projection to the height interval is independent, so the core has the same lower bound. Its distance level $b$ has two-sided normal radius at least $\min(b,2.025-b)=1.004$ by the distance-level argument in [Section 1 of the tapered construction](R940-a-concave-end-taper-and-65-units-of-one-hyperbolic-metric-on-the-two-turn-sphere.md). All smooth pieces and their tangent joins therefore have the required strict margin in the ideal limit. The body is a ball, also seen by starting with the product of a rectangular plate and its open normal interval on the two faces and attaching the rounded edge bands and corners. The same charts give a sphere throughout. The initial diameter satisfies
$$
          D_0=2\sqrt{B^2+H^2}+2b<9.96313.
$$
The core contains two points opposite in the circular projection and in height, which proves attainment.

## 2. Hard pieces, crossing of a material seam and witnesses

Take the whole stationary side through the transverse cut at angle zero. On the other side prescribe the full vertical product of the planar perimeter through $|y|\le h$. At fixed height measure arclength $m$ from the outer meeting with the cut along the outer parallel, then around the end, then back along the inner parallel to the other meeting. The lengths on these parts are $D+bt$, $Q=\pi b$ and $D-bt$. Thus the total $2D+Q$ is fixed. The metric is $dm^2+dy^2$. In the cap part the angular position $\beta=(m-D)/b$ of the normal is independent of the clock. Put $E_t=C(n(t)-n(0))$. The world position in the plane is
$$
 X_t(m)=
 \begin{cases}
 C(n(v)-n(0))+b n(v),&v=m/(C+b),\quad 0\le m\le D+bt,\\
 E_t+b n(\beta),& D+bt\le m\le D+bt+Q,\\
 C(n(v)-n(0))-b n(v),&v=(2D+Q-m)/(C-b),\quad D+bt+Q\le m\le2D+Q.
 \end{cases}
$$
On the stationary side use its physical points as labels. The common area in this ideal assignment is
$$
 \alpha B(4H+2\pi b)+2\pi b(H+b)+2h(2D+\pi b)>90.0948.
$$
The first term follows by integration over the two walls and the two shoulder semicircles, since the signed contributions of the different radii cancel. The second term is the vertical half cylinder at the stationary end with the two quarter spheres. The third term is the whole moving product.

At height zero take the stationary cap mark
$$
        A=B(n(-\alpha)-n(0))+b n(-\alpha-1.26)
$$
and the other mark $m=D+b(F+1.88)$. The latter starts on the cap at angle $F+1.88$ and finishes **on the inner parallel**, at arclength
$$
               2D+Q-m\ \in\ (8.29653,8.29655)
$$
from the inner cut. Direct substitution gives
$$
      2.72457<|X_F(m)-A|<2.72459,\qquad
      8.89405<|X_G(m)-A|<8.89408 .
$$
Thus half the increase is greater than $3.0847$, even when comparing by arbitrary improper motions. In the last pose the two axial endpoints in opposite heights, with the ball contributions, give diameter at least
$$
 \sqrt{|E_G-B(n(-\alpha)-n(0))|^2+4H^2}+2b>13.1885.
$$
Hence half the diameter increase exceeds $1.6126$. All the displayed elementary enclosures follow, for example, by using $3.14159265358<\pi<3.14159265360$ and Taylor polynomials through degree 40 with error $6^{41}/41!$ for the trigonometric functions (or by reducing the arguments first).

On either side of the moving belt in height the remaining initial disk consists of a side rectangle in angular and meridian coordinates and the corresponding end portion. Its boundary consists of the stationary cut and one rim through the outer bend, end and inner bend. There is no remaining disk beyond the stationary cut.

## 3. A contraction to the moving inner side

Set $R=B+b$, $r=B-b$ and $H_0=H-h$. Use the upper disk, and measure meridian arclength $d$ from the upper outer rim. Put
$$
       U=2H_0+Q,\qquad
       q(d)=b\cos\left(\min\left(\pi,\frac{(d-H_0)_+}{b}\right)\right).
$$
The initial side, before the end portion, has coordinates $(\theta,d)\in[0,F]\times[0,U]$ and metric
$$
                   dd^2+(B+q(d))^2\,d\theta^2.
$$
At the new clock map this rectangle to the corresponding new side by
$$
              (\theta,d)\longmapsto
                    \left(\frac{r\theta}{C-b},d\right).
$$
This lies in the new angular range since $(C-b)t=D-bt\ge D-bF$. It fixes the full initial cut, and matches all material labels on the initial inner rim. In fact it matches the arclength parametrization on the whole cylindrical inner wall. The longitudinal stretch
$$
             \frac{r(C+q(d))}{(C-b)(B+q(d))}
$$
is at most one by $(C-B)(q(d)+b)\ge0$, and precisely one on that inner wall. The transverse stretch is one and the cross term vanishes.

Thus any side path between the cut and the inner rim has a curve of no greater length in the new shell with the exact target endpoints and endpoint normals. This includes arbitrary backtracking within the side. The new normal along that curve has angular speed at most one in arclength. The contraction therefore pays the whole family of two-normal spatial projection inequalities in [Section 1 of the cut comparison](R940-an-exact-middle-cylinder-and-all-spatial-end-normal-inequalities-on-four-free-disks.md), for those paths. No assertion about paths through the far cap or the other rim pairs is needed for this contraction. For smooth realizations the limiting comparison holds up to an arbitrarily small additive error in distance, by uniform first-jet convergence on side charts (or by trimming the stations inside the smooth portions and using short end connections).

## 4. Smooth realization and fixed integrals

Here are details for keeping an exact common open region despite the ideal joins. Use the local signed-distance smoothing and area-registration argument of [Sections 3 and 5 of the concave-height proof](R940-a-concave-end-taper-and-65-units-of-one-hyperbolic-metric-on-the-two-turn-sphere.md). We specify how it applies when the angle at the terminal passage changes.

* In a fixed small tube convolve the signed distance to the boundary with a smooth nonnegative radial kernel of small compact support, and take the zero level. This is smooth in space and continuous in all spatial derivatives in the clock. The original level is uniformly $C^{1,1}$, with the preceding strict two-sided radius. The gradients converge uniformly, and on the shrinking support the Hessian norm is at most $1/(1.004-o(1))$ almost everywhere before convolution, by the two normal balls or the parallel-surface formula. Thus there is a uniform strict principal curvature margin on the new levels. The levels are embedded normal graphs with small first jets. Separated pairs retain the strict normal-ball margin for any fixed intermediate radius below $1.004$. On sufficiently close pairs use the uniform small-slope graph charts and the strict Hessian margin to retain a radius strictly greater than one. These arguments hold also for uniformly small further smooth changes in two derivatives.
* Trim the stationary assignment to a cut at a small fixed negative angle with an open stationary collar. Locality makes the smoothed surface there and to its left exactly stationary for sufficiently small smoothing. On the entire low band, for instance through $|y|\le 2.2$, the smoothed surface is **exactly** a vertical product. Indeed the signed distance there uses only the planar distance to the arc minus $b$. The two stationary meetings of the cut with this planar curve can be marked in the fixed collar. The portion of the perimeter going from one to the other around the moving end has length tending uniformly to the constant $2D+Q$ plus the two added stationary lengths.
* Correct that perimeter length to its exact initial value. Move the planar arc by one small normal bump on the outer parallel in an interior angular interval about $t/2$, using the same bump along the vertical product through $|y|\le 1.9$ and cutting off smoothly before $|y|=2.2$. The first variation of length is bounded away from zero by the fixed sign and uniform nonvanishing of the curvature on that interval. The scalar implicit function theorem gives a continuous correction tending uniformly to zero in two spatial derivatives. Thus arclength parametrization between the stationary meetings gives exactly one material product, agreeing in the stationary collars at **both** meetings. The desired labels can use as origin the outer distance from the trimmed cut to the old cut in the ideal planform. This realizes the witness above up to vanishing errors. The allowance between the assigned height and the product height leaves an open neighborhood. The stationary piece still contains the left terminal mark, with arbitrary convergence to its ideal position.

For clarity the material prescription on the two remaining disks extends over the sphere before any area correction. A short clock step identifies the neighboring smooth shells by normal graph projection. On the prescribed domain its difference from the actual identification tends to zero in every fixed smooth norm with the clock step, for fixed smoothing. Use cutoffs within the open prescribed collars in surface charts to interpolate that small difference to zero, projecting back to the new level. This is a diffeomorphism by smallness in first derivatives, and agrees exactly on the assigned region. Use a finite subdivision and concatenate the identifications. One may keep the larger open collars slightly shortened in this construction.

The ideal total area, volume and integrated mean curvature are constant. For example compute the volume at parallel radius $a$ close to $b$ by slicing in height. Each slice is the planar neighborhood of the axis at radius $w=\sqrt{a^2-(|y|-H)_+^2}$ where this is real. Its area is $2w(\alpha B+D)+\pi w^2$ by the normal coordinates and the two end cones. The volume and its first two derivatives therefore do not depend on the clock. The derivatives give the area and twice the integrated mean curvature with the usual outward parallel convention, by the normal Jacobian on the smooth pieces. Each upper and lower disk also has constant area, by reflection, stationarity and the common moving product.

After smoothing the discrepancies from the corresponding initial values tend uniformly to zero. For the integrated mean curvature this follows also by convergence in two derivatives off the ideal seams and the uniform curvature and area bounds in arbitrarily small seam neighborhoods. On each free disk use three disjoint smooth normal bumps about the middle of the moving bend. Take the outer and inner vertical walls at height magnitude $2.30$, and the upper or lower shoulder at a normal angle of $\pi/4$ from the outer direction. They are away from the first perimeter correction. The different signs of the two nonzero cylindrical mean curvatures, their zero Gaussian curvatures and the nonzero Gaussian curvature on the shoulder give uniform independence of the three variation columns for area, volume and integrated mean curvature. These columns are localized integrals of $(2H_{\rm mean},1,K)$ times the bump. Choose small fixed supports first and then sufficiently small smoothing. In fixed charts on the supports all required derivatives converge. The implicit function theorem therefore restores each disk area and assigned halves of the two remaining discrepancies by corrections tending uniformly to zero in two derivatives. Relative area registration inside the free disks as in the cited proof now keeps the material area form fixed and preserves the open assignments, all physical estimates and the strict inequalities of the statement.

There is a larger common assignment if desired for the geometric construction alone. Use inner vertical strips through $|y|\le1.65$ for the initial inner arclengths up to $(B-b)F$ with arbitrarily small trimming at their far end. They stay in the product and the material coordinate from the stationary inner meeting remains exact. This adds area arbitrarily close to $2(1.65-h)(B-b)F>19.82$. The correcting supports and disk topology are unchanged. Such an enlargement would require separate checks of the constraints on a future filling.
