# R2029 Reconnecting all eight meridian strips through the two complete moving collars

R2025 offered a choice between complete negative-curvature rim collars and retaining connected arms. Both can be obtained on the **same material network** by changing the starts of the arms. Every planar panel carries a strip across the entire collar, then a transition to zero intrinsic curvature, then actual Cartesian extrusion into the arm. The ordinary straight segment of an old arm has to give up a short part of its length. The spherical embeddings retain the thickness, initial diameter and both motion tests. The interiors between the strips remain free.

## A symmetric centre in the panel solution

Use R2025 with the mirror choices on the belt and put the centre of a planar interval at $x=0$. The two characteristic traces on this interval have opposite positions and opposite tilts. Therefore the construction interchanges a and b under $x\mapsto-x$, keeping v. This follows already from the formulas and uniqueness of the correction iteration. In the notation of that result, at the panel centre
$$
 m(0,t)=0,\qquad c_1t\le |n(0,t)|\le c_2t
$$
with uniform positive constants for small $t>0$. Indeed on $a=b$, $x_a=-x_b$ has magnitude comparable to $1/D$, $v_a=v_b$ tends to $1/2$, and $p^2/D$ is comparable to t.

We need regularity of this solution near $a=b>0$. Here are details because mere continuity of the second form would not be enough for the next Cauchy problem. In the panel contraction of R2025 rescale $(a,b)$ by $\rho^3$, v by $\rho^3$ and keep x unscaled. On the fixed unit triangle the new first right side is $\rho^{-3} b_0(\rho^3 v)x_a x_b$. It is analytic in $\rho$ at zero with leading order four, since $b_0(v)$ has a convergent series in $v^{1/3}$ starting at power seven. The shift in the leading panel data is proportional to $\rho$. The same absolute-value contraction estimates hold for complex $\rho$ sufficiently small, using a fixed branch about the positive leading v and the factors $\rho^4$ for the corrections. Equivalently divide both corrections by $\rho^4$ before the iteration and take the removable values at zero. The uniformly converging iterations give analytic radial dependence of both values and first derivatives, including all radial derivatives on smaller disks. Away from the edges these solutions are smooth. Indeed the mixed derivative is given by (1) of R2025, and the radial derivatives of each first derivative then recover the pure second derivatives by subtracting the mixed term and dividing by a or b. Repetition, or using radial and ratio coordinates in that equation, recovers all orders. These statements are uniform with continuous dependence on the phase data. Inversion near the centre is regular.

## Moving from negative to zero curvature

Keep $p=t^2$ up to $t=\eta/2$, with $\eta>0$ small. Between there and $\eta$ take p smooth and positive, bounded by $C\eta^2$, and equal to $\eta(\eta-t)$ near the last endpoint. Set it zero beyond. As before solve $Z''+p^2Z=0$ and use
$$
 A=1/Z,\quad dy/dt=A^2,\quad B=A_y/A,\qquad
 g=A^2dx^2+dy^2 .
$$
Thus $A_{yy}=p^2/A^3$, and for $y\ge y_0=y(\eta)$, A is affine with strictly positive slope $b=O(\eta^5)$. This prescribed metric above the complete collar will be needed only near $x=0$.

On the centre axis keep the original data through $t=\eta/3$. Starting at $\eta/4$ still in that overlap, take $m(0,t)=0$ and continue n smoothly, with its sign and magnitude comparable to $\eta$, making it constant near $\eta$. This can be done continuously in phase by cutting off to the value at $\eta/3$ before $\eta/2$. For this continuation the equations with x as time are
$$
 n_x=m_t,\qquad
 m_x=\partial_t[(m^2-p^2)/n]-B n,\qquad
 l=(m^2-p^2)/n .                                                \tag{1}
$$
On compact positive-p subintervals they are strictly hyperbolic with speeds $(m\pm p)/n$, so the smooth Cauchy problem supplies a uniform small x width. Near the last endpoint use instead the analytic Cauchy problem extending the **left** analytic formulas through $\eta$ temporarily. The coefficient of the normal derivative is the identity, and the only denominator n stays nonzero initially. Uniform analytic bounds on a smaller common complex neighborhood give a common width. Use that solution only up to $\eta$. On interior overlaps smooth hyperbolic uniqueness gives equality after shrinking the width. The same argument matches the original panel on an overlap near $\eta/4$. All the intervals away from the two chosen overlaps are compact for fixed $\eta$. Thus this step gives a genuine open strip, of width allowed to depend on $\eta$. Reflection makes m odd in x and n even.

The second form is $(A l,m/A,n/A^3)$ in $(x,y)$. Integrate the frame as in R2013, agreeing with the collar. The centre is a plane meridian. More precisely it is a geodesic by the metric, and the unit x vector is parallel along it, also in space since $m=0$. The normal curvature there is $n/A^3$. At $t=\eta$, put $h=m/n$. Since both $p^2$ and its derivative vanish and $m(0,\eta)=0$, equation (1) gives
$$
 h(x,\eta)=-B(\eta)x+O(x^3).                                   \tag{2}
$$

## The exceptional flat junction

For $y\ge y_0$ develop the flat metric by
$$
 z=R\cos(bx)-R_0,\qquad e=R\sin(bx),\qquad
 R=A(y)/b,\qquad R_0=A(y_0)/b .
$$
The centre uses $e=0,z=y-y_0$. Write $(Z_1(u),E(u))$ for the curve $y=y_0,\ x=u$ here, and denote its actual spatial position and tangent isometry by $P(u),J(u)$ with J acting on $(dz,de)$. The second form is of rank one on this curve. Its null line is $\partial_x-h\partial_t$ on the left. In developed coordinates it is spanned by $(k(u),1)$, where at the junction
$$
 k(u)=\frac{-\sin(bu)-A h\cos(bu)}{\cos(bu)-A h\sin(bu)}=O(u^3).
$$
The linear cancellation follows from (2) since $AB=b$. In particular $k'=O(u^2)$. The second form is $c(u)(dz-k\,de)^2$ there, with $c(0)=n(0,\eta)/A(y_0)^3$.

For small $e>0$ use the rulings
$$
 z=Z_1(u)+k(u)(e-E(u)),\quad
 F=P(u)+(e-E(u))J(u)(k(u),1),\quad 0\le u\le E^{-1}(e).
$$
They fill from the junction curve up to $z=0$ without overlap. Indeed the derivative in u of z is
$$
 Z_1'-k E'+k'(e-E)=-A(y_0)b\,u+o(u)
$$
uniformly near the origin for fixed $\eta$. The opposite half follows by reflection. The derivative $J'$ annihilates $(k,1)$ by flat coordinates and the null line. Thus $dF=J(u)(dz,de)$. The second form in the filled region is
$$
 c(u)\frac{Z_1'-k E'}{Z_1'-k E'+k'(e-E)}
 (dz-k\,de)^2 .
$$
It agrees on the incoming boundary and tends uniformly to $c(0)dz^2$ at $u=0$. This follows also by differentiating J using the second form at the incoming boundary. Consequently there is actual $C^2$ matching, including at the tangent ruling. The formulas need not be inverted differentiably at $u=0$. The position and first derivatives have the indicated traces, and the second derivatives have continuous limits there, so integration to the edge gives the claimed jets.

For $z\ge0$ use an ordinary Cartesian extrusion in e of a unit speed plane curve in z. Its starting frame is $J(0)$ and its starting normal curvature is $c(0)$. This completes the local isometric transition. In particular merely adjoining the old extrusion directly at the curved junction, without the intervening ruled piece, would not match the entire incoming second form.

## The closed assembly and its labels

Choose $\eta$ much smaller than the short straight inserted at the belt in R1997. On the first part of the new z extrusion continue the centre curvature continuously to zero over length $O(\eta)$ and add a smooth compensating term on another such interval so that its total angle change together with $0\le y\le y_0$ is zero. Both bounds are $O(\eta)$ for curvature and $O(\eta^2)$ for the total absolute turning, uniformly in phase. This follows from the centre estimates above. Keep the rest of the initial straight. Its far end has the original tangent and a position difference tending uniformly to zero. Use the two R1997 shooting controls to recover the exact two endpoint equations at the old total length and polar height. Their invertibility and the switch argument there apply to these small changes. This preserves the original product cap, as well as availability of the separate radius variation on the long turn. The new centre profile varies continuously, and converges in spatial $C^2$ to the old one as $\eta$ decreases. Here the original belt smoothing and inserted straight have been fixed first.

The material chart is independent of phase. Use $(x,y)$ through the junction and in the flat development, then the ordinary arm chart $(e,z+y_0)$. The latter starts at a **fixed** distance along the surviving straight. This works because $A,b,y_0$ are common. Identify the material strips with the original ones by
$$
 (\xi,\zeta)=(x,y)+\chi(y)(e-x,z+y_0-y),
$$
where $\chi$ is zero through the junction and rises smoothly to one on a fixed subinterval of the surviving straight. These differences are small in $C^2$ since $A-1,A_y$ are small and $R(\cos bx-1)=O(bx^2)$. The identification is locally invertible and fixes the centre arclength. Area on the retained transition is common at every phase, with density $A$ in the collar chart. It need not be the old Euclidean area.

The following cutoff order permits an arbitrarily small available transverse width.

1. Start with the R2025 input before inserting collars. In the original reserved widths replace the axial centre curves by the newly shot curves, first as ordinary extrusions with a fixed transverse cutoff. During the initial straight use transverse distance
$$
 \xi A(\zeta)/[1+\chi(\zeta)(A(\zeta)-1)]
$$
instead of $\xi$. This scale equals one past the identification. All adjustments cost $o(1)$ in $C^2$, with unchanged rim jets and no change near the cap. In the new chart this reference has **exactly** the same centre positions and first derivatives as the desired strip, since $\xi_x=1+\chi(A-1)$ at $x=0$.
2. Insert both entire R2025 collars through $t=\eta/10$, blending back by $t=\eta/5$. Their formula here is independent of the later taper. Both surfaces have the same two rim jets and the new references converge in $C^2$ to the old surfaces. The scaled cutoff estimate of R2013 is therefore $o(1)$. The two maps being blended still have the same positions and first derivatives on the centre.
3. Insert each exact strip with a transverse cutoff of width $\epsilon$ chosen after fixing $\eta$. It is identical to the inserted collar near the rim and to the reference beyond the flat identification. Along the centre their second jets differ by $o(1)$. Indeed $m=0,\ |n|=O(\eta),\ |l|=p^2/|n|=O(\eta^3)$ through the junction by the centre bounds, and the metric derivatives, development corrections and initial curvature are small. For fixed $\eta$, choose $\epsilon$ within the available strip so the second derivative discrepancy stays below its small centre bound plus $\eta$, by uniform continuity over the clock. The lower jet discrepancies gain factors $\epsilon^2$ and $\epsilon$ by exact centre agreement. The transverse cutoff thus costs $o(1)$ independently of how narrow the strip is.

Use the mirror copies and lower rotation with disjoint panel windows. This gives a common metric on the complete belt, both entire new collars, a positive-width strip from each panel centre all the way to its cap, and both active product caps. Each of the eight remaining regions has a prescribed common-metric neighborhood on all its edges. The strict reach and diameter margins persist by uniform $C^2$ proximity, and the retained belt labels and long-turn variation give the two witnesses. This does not control the three Gram entries in the remaining regions.
