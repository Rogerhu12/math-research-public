# R940B11. Large material rotations on the complete sphere and the best single marked chord

Here $F_t$ is one fixed, regular family on the B11 material sphere. The fixed metric is the actual induced metric of the stationary B11 source. The following change produces a new family from the returned $F_t$, while keeping $F_0$ pointwise fixed. Both the input and output of the material map may cross the curved shoulders and enter either terminal disk.

## A global chart on the actual B material

Use $A=B+R$ and $L,B,R,C$ from the B source, where $C$ denotes its positive cap thickness parameter. Put $N=2(A+C+R)+L$, $l=A+C+R$ and $u=l+L$. The geographic colatitude will be $\theta=\pi s/N$. At the lower flat disk set $s=r$, along the tube set $s=u-t$, and across the upper terminal annulus and marked disk set $s=N-r$. The azimuth $p$ is the common azimuth in the original seam identifications.

On either curved shoulder let $v\in[0,1]$ increase from the tube to the flat face. Its terminal radius $r_c$ is $.32$ below and $1.16$ above. Define
$$
c_0=C,\qquad c_1=B-r_c,\qquad
b=30\left(A+C+R-r_c-\tfrac12(c_0+c_1)\right),
$$
$$
H(0)=0,\qquad H'(v)=c_0+(c_1-c_0)v^2(3-2v)+b v^2(1-v)^2 .
$$
Use $s=l-H(v)$ below and $s=u+H(v)$ above. In both cases $c_0,c_1,b>0$. The first two summands in $H'$ form a convex combination of $c_0,c_1$. Integration gives $H(1)=A+C+R-r_c$. Its second derivative vanishes at both ends, and its endpoint speeds are $c_0,c_1$.

These endpoint derivatives agree with the material charts before any candidate shape deformation. On the defining unfolded reference shoulder near $v=0$ the ratio of the two superellipse coordinate parameters is exactly $v$. Its radius is $A+O(v^5)$ and its signed outgoing height in the cap frame is $Cv+O(v^5)$. At the other end the reciprocal ratio is $1-v$. There the radius is $r_c+(B-r_c)(1-v)+O((1-v)^5)$, and the height is $C+R+O((1-v)^5)$. These expansions follow by inserting the source coordinates $(1,w)/(1+w^6)^{1/6}$ and the indicated normal offset, first with $w=v$ and then with the roles interchanged. The functions extend smoothly on each of these one-sided intervals. The original meridian coordinate $z\pm\rho$ on each cap consequently has the same two endpoint jets as the displayed $s$ with the appropriate orientation and constant. On the upper annulus and adjoining disk there is a single formula $s=N-r$. This checks both derivatives across every material seam.

Thus $\sigma=(\sin\theta\cos p,\sin\theta\sin p,\cos\theta)$ is a global $C^2$ diffeomorphism to the round unit sphere. On either open cap the azimuth and the strict radial monotonicity give the inverse. At a pole its first two Cartesian components are the true planar coordinates multiplied by $\sin(\pi r/N)/r$, a smooth positive function of $r^2$ near zero. This also proves regularity of the inverse at the poles. The construction uses the original B cap parameters and seam identifications. [Physical cap and shoulder](../scripts/r940b_tilted_blind_cap_and_curved_tube_physical_two_jets.py) · [B11 fixed material and its terminal disk](../scripts/r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere.py)

## The largest possible single-chord certificate for these rotations

For fixed $t$ write $X(\omega)=F_0(\sigma^{-1}\omega)$ and $Y(\omega)=F_t(\sigma^{-1}\omega)$. For $-1\le r\le1$ let $m_X(r),M_X(r)$ be the minimum and maximum of $|X(p)-X(q)|$ over $p,q\in S^2$ with $p\cdot q=r$. Define $m_Y,M_Y$ likewise. These extrema are attained on compact sets. Then
$$
\max_{Q\in SO(3)}\max_{p,q\in S^2}
\tfrac12\left|\,|Y(Qp)-Y(Qq)|-|X(p)-X(q)|\,\right|
=\tfrac12\sup_{-1\le r\le1}
\max\{M_Y(r)-m_X(r),M_X(r)-m_Y(r)\}.
$$
Preservation of the dot product gives the upper bound. For $|r|<1$ complete the ordered pair $p,q$ to the positive orthonormal frame whose first two columns are $p,(q-rp)/\sqrt{1-r^2}$. The rotation taking this frame to that of any other ordered pair with dot product $r$ takes both original labels to their prescribed destinations. Apply this to a minimum on one body and a maximum on the other. For $r=-1$ mapping the first member of an antipodal pair already maps the second to its required position. For $r=1$ both chords have zero length. This proves equality. For each such $Q,p,q$ the reverse triangle inequality shows that the left-hand test is a lower bound on the uniform material displacement after every rigid motion and translation, including reflections.

A directly realizable finite extension uses a constellation $v_1,\ldots,v_k$ with fixed nonnegative weights summing to one. Select two rotations $R_i,R_j$ and take $Q=R_jR_i^{-1}$. The initial and terminal samples are $X(R_i v_l)$ and $Y(R_j v_l)$ at the same material labels in the new motion. Their centered weighted least-squares residual minimized over both orthogonal components gives a further lower bound on the uniform material displacement. One tests the actual common rotation, so all selected pair assignments are compatible. A finite search supplies a lower witness for each tested pose. The equality above for the continuum single-chord test gives no upper bound on the full material displacement from an incomplete finite search.

## The physical family and its two spatial derivatives

For one selected $Q$ choose any skew matrix $K$ with $\exp K=Q$. The path $Q_t=\exp((10t^3-15t^4+6t^5)K)$ is smooth, starts at the identity, and has zero first and second derivatives at both ends. Define
$$
\Phi_t=\sigma^{-1}Q_t\sigma,\qquad
X_t=F_t\circ\Phi_t+U_t,\qquad U_0=0 .
$$
The material rotation alone preserves each instantaneous image and its reach. It pulls the physical Gram tensor back by $\Phi_t$. Every spatial correction $U_t$ in this formula must be tested on the new entire family. In particular two phase images of the material rotation alone are congruent whenever the corresponding two original phase images were congruent. The diameter of the initial body is unchanged under the stated initial condition, even with nonzero later $U_t$.

For its implementation let $W=Q_t\sigma$ in the original source chart, and let $K(y)$ now denote the unit-sphere coordinate embedding in the particular receiving chart. At a pole use its regular planar coordinates. Suppress the time index. Solve
$$
K_a J_i^a=W_i,\qquad K_a H_{ij}^a=W_{ij}-K_{ab}J_i^aJ_j^b
$$
using the left inverse of the two tangent columns. The second right-hand side is tangent since its dot product with $W$ is $-W_i\cdot W_j+(K_aJ_i^a)\cdot(K_bJ_j^b)=0$. If $Z$ is the actual original physical map written at the receiving label, the new two derivatives there are $Z_aJ_i^a$ and $Z_{ab}J_i^aJ_j^b+Z_aH_{ij}^a$, plus the derivatives of $U$. Both derive from the same physical position. The spatial-field search may use both material displacement components, distributed Cartesian harmonics, and full curvature and ordered-ball constraints. They do not identify the pulled-back Gram tensor with the previous fixed metric. That equality, the continuous reach of the corrected family, and the prescribed material amplitude require separate verification.
