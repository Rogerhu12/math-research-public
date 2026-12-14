# Attaching a negative curvature profile to a cylinder

## A Cauchy problem with vanishing speeds

**Claim.** Let $\gamma_t(s)$ be a family of unit speed plane curves, periodic with fixed period or on an interval, continuous in the spatial $C^2$ norm over a compact time interval. Assume a uniform spatial Lipschitz bound for their second derivatives. Fix a unit vector $e$ perpendicular to the plane. Let $q(s)\ge0$ be a fixed smooth function. Suppose the signed plane curvature $k_t(s)$ has magnitude bounded below by a positive number on a neighborhood of the support of $q$. No sign or nonvanishing condition on $k_t$ is needed outside that neighborhood. For an interval assume $q$ has compact support in the interior, or use data extended across the endpoints.

On a common strip of positive width there is a continuous family in spatial $C^2$ with
$$
 Y_t(s,0)=\gamma_t(s),\qquad (Y_t)_r(s,0)=e,\qquad
 dY_t^\top dY_t=dr^2+J^2 ds^2,\qquad J=\cosh(rq(s)).
$$
Its Gauss curvature is exactly $-q(s)^2$, including where $q$ changes from positive to zero. Wherever $q=0$ the radial ruling is the prescribed straight line $\gamma_t(s)+re$. The resulting surface is symmetric in the plane of the initial curve. Additional reflections of the data and their parameter actions are inherited. On compact parts where two data sets agree the same construction gives the identical solution on a slightly shorter neighborhood, with a loss in the longitudinal coordinate bounded by a fixed speed times $|r|$. All of these statements apply simultaneously to any fixed finite collection of curves.

This extends the [negative curvature Cauchy argument](./R940-a-closed-thick-motion-preserving-the-actual-repaired-metric-on-a-whole-negative-waist.md#extending-the-turns-into-the-unchanged-intrinsic-metric) to localized intrinsic data for which the two speeds can coincide. In particular a whole open edge can retain a prescribed negative part and a cylindrical part through their interface.

## Equations and diagonalization

Use local orientation so the chosen plane normal to the curve is the surface normal at $r=0$. Let $A,M,C$ be the second form entries in order $ss,sr,rr$. Codazzi reads
$$
 A_r=M_s+(J_r/J)A-(J_s/J)M+JJ_r C,\qquad
 M_r=C_s-(J_r/J)M .
$$
The Gauss equation is $AC-M^2=-q^2J^2$. Near the support introduce
$$
        M=q m,\qquad C=q^2 n,\qquad
        n=(m^2-J^2)/A,\qquad A(s,0)=k_t(s),\quad m(s,0)=0 .
$$
Solve
$$
\begin{aligned}
 A_r&=q m_s+q'm+(J_r/J)A-q(J_s/J)m+q^2JJ_r n,\\
 m_r&=q n_s+2q'n-(J_r/J)m .
\end{aligned}                                                     \tag{1}
$$
This implies Codazzi directly by multiplication even at the zeros of $q$. The two variables
$$
        P=(m+J)/A,\qquad Q=(m-J)/A
$$
are smooth coordinates wherever $A\ne0$, since $A=2J/(P-Q)$ and $m=A(P+Q)/2$. In these variables (1) has two diagonal equations, one for $(u,v)=(P,Q)$ and the other for $(u,v)=(Q,P)$,
$$
 A(u_r-qv\,u_s)=q'(2n-u m)+q n J_s/J-2m J_r/J-u q^2 JJ_r n .          \tag{2}
$$
For example the principal derivative terms follow from
$n_s=(P+Q)m_s-PQ A_s-2J J_s/A$. In particular no division by $q$ occurs. All the sources, the speeds and their first derivatives in $s,r,P,Q$ are bounded on a neighborhood of the initial compact data. The two speeds need no positive separation there.

## A uniform strip and the physical frame

For clarity, take finitely many intervals covering the support with a buffer in the region $|k_t|\ge c>0$. On the circle one can use periodic data if the sign is constant and the curvature nonzero everywhere. For the local argument extend the initial values beyond each interval by constants and smoothly truncate the right sides and speeds outside a neighborhood of the initial compact range with $P-Q$ bounded away from zero. The sign of $P-Q$ is constant on a connected initial interval.

Use the sup norm and a fixed common Lipschitz bound for the iterates. Freeze the two sources and speeds of (2) at the preceding iterate and solve by integrating each scalar transport equation from $r=0$. If the spatial Lipschitz bound in $s$ is $B$, the characteristic maps at distance $\epsilon$ have Lipschitz bounds $\exp(C(1+B)\epsilon)$. For initial Lipschitz bound $B_0$ the new spatial bound is at most
$$
        (B_0+C(1+B)\epsilon)\exp(C(1+B)\epsilon).
$$
Choose $B>B_0$ and then $\epsilon$ small. The equation bounds the Lipschitz constant in $r$ as well. The same integration bounds the sup distance to the initial functions by $C(1+B)\epsilon$. Thus the truncation is inactive. Two preceding iterates at sup distance $d$ have corresponding characteristics at distance at most $C\epsilon d\exp(C(1+B)\epsilon)$. Comparing the transported initial functions and integrated sources gives a contraction for smaller $\epsilon$. All constants can be fixed over the clock. This also proves uniform continuous dependence on the initial data. The characteristic argument can be applied on domains bounded by lines of slope greater than the maximal absolute speed, giving local uniqueness and consistency in overlaps.

At a zero of $q$ we have $q'=J_s=J_r=0$. By (2) the characteristics there are stationary and both values are independent of $r$. On any open zero region use the cylinder with $A=k_t$, $M=C=0$. This agrees with (1) in the buffer even if the curvature further away reaches zero.

Here are details of reconstruction. Write $T=Y_s/J$, $E=Y_r$ and $N$ for the unit normal. At the initial curve take $T=\gamma'_t$, $E=e$ and $N$ in the prescribed orientation. Use
$$
\begin{array}{lll}
 T_r=(M/J)N,&E_r=C N,&N_r=-(M/J)T-C E,\\
 T_s=-J_r E+(A/J)N,&E_s=J_r T+M N,&N_s=-(A/J)T-M E .
\end{array}
$$
Integrate the radial equations at each $s$. They preserve the orthonormal frame. Gauss and Codazzi give the compatibility of this system almost everywhere. Differentiating the radial integral in the weak sense, the defects in the second row satisfy the homogeneous radial system with zero initial values, so the second row also holds. Its continuous right side gives a $C^1$ frame. Finally $Y=\gamma_t+\int_0^r E\,dr$ has $Y_s=JT$. This proves spatial $C^2$ regularity, continuous dependence in that topology, and periodicity for periodic data. If $q(s)=0$ the equation for $E_r$ gives the claimed straight line. Replacing $r$ by $-r$, reflecting the world and using $A$ even, $m$ odd from uniqueness gives the reflection symmetry. The same uniqueness argument applies to the other symmetries of the data.

## Retaining a full cap computation with a strict budget

Suppose now the curves are the same labeled geodesic mirror on closed embeddings $X_t$ continuous in spatial $C^2$, with the first jet prescribed above on the mirror. Suppose $\operatorname{reach}(X_t)>R>0$ with uniform strict margin, and
$$
         \sup_{t,s:q(s)\ne0} q(s)^2/|k_t(s)| < 1/R .
$$
On the mirror the two principal curvatures of the new strip are $k_t$ and $-q^2/k_t$ on the support, and $k_t,0$ elsewhere. Hence one may insert a smaller common positive width of this strip into the original full surfaces, changing them arbitrarily little in $C^1$ and retaining reach at least $R$.

Indeed $D=Y_t-X_t$ on the strip satisfies $|D|=O(r^2)$, $|dD|=O(|r|)$ uniformly. Use an even smooth cutoff $\chi$, one on an inner strip and zero outside an outer one of width $b$. Make $|r\chi'|+r^2|\chi''|<\eta$ by using a sufficiently long fixed interval in $\log |r|$. In $Z_t=X_t+\chi D$ the new first jet differs from the original by $O(b)$, and the second jet is the convex combination up to $O(\eta)$. By uniform continuity and the common first jet on the mirror, at sufficiently small $b,\eta$ both signs of the normal curvature test remain strict. This proves a common curvature upper bound $K<1/R$.

For the global reach argument the deformations stay uniformly embedded for small $b$. This follows from local graph projections using uniform $C^1$ closeness and separation of pairs outside the local charts by compactness. On pairs of labels with round distance bounded away from zero, the two-sided inequality
$$
        2R|N_Z(p)\cdot(Z_t(p')-Z_t(p))|
                       \le |Z_t(p')-Z_t(p)|^2
$$
persists by strict margin for the old family. For close pairs let $d$ be the new intrinsic distance. A minimizing unit geodesic has acceleration of norm at most $K$, and $d$ is at most a common constant times the round distance. Thus the absolute normal component of the chord is at most $Kd^2/2$ and its length at least $d-Kd^2/2$. The same inequality follows for all sufficiently short distances, uniformly since $RK<1$. It ensures reach at least $R$.

Consequently any strict relative bound for the whole induced tensors against a single fixed positive metric survives, by the uniform $C^1$ estimate. If the comparison must itself be the actual tensor of a designated pose, apply the same change to that pose and use its new tensor. A fixed comparison retained literally need not agree with the new exact metric of the strip. When the comparison is the changed designated pose, it agrees exactly throughout the strip. The construction uses a single width once chosen. It does not establish convergence by shrinking the strip.

In the [synchronized positive turn calculation](./R940-a-common-positive-turn-and-the-actual-transverse-speed-in-the-eleven-change-position-fields.md), the waist rate lies in $(.004999,3.339596)$ throughout the clock. Thus even $q=.1$ on the *entire* waist is admissible for $R=.29866$, since $.01/.004999<2.001$ and $3.339596<1/.29866$. Use the common waist arclength $s$ and transverse length $r$ as coordinates. These can be obtained from the actual angular variable $\phi$ and radial variable $v$ using $s=s(\phi)$ and $r=v\,|\partial_v X_t(0,\phi)|$ when the transverse speed is common, positive and $C^2$. The latter regularity holds for the first cell of the tensor-product inputs. Reflection fixes the unit transverse direction. This gives an exact negative waist for any such completed computation with the indicated strict margins. The application to these particular positions is conditional on the global margins. A sampled curvature test alone cannot certify them.
