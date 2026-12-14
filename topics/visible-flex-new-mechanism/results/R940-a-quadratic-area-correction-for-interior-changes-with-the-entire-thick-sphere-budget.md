# A quadratic area correction for interior changes with the entire thick sphere budget

## A family of admissible physical updates

**Proved.** Start with the [equal-area whole motion](./R940-a-whole-sphere-with-exact-area-everywhere-and-the-entire-metric-on-three-closed-mirrors.md). Use its physical coordinates before any material registration. Write $Y_t$ for the three-scale motion, $U$ for the world field of its fourth adjustment, $H_\lambda=I+\lambda U$ and $Z_t=H_{\lambda_t}Y_t$. Thus $Z_t$ has constant total area $A_*$, and the same twelve mirror lengths at all times.

Let $W_t$ be an equivariant physical displacement continuous in spatial $C^2$, with uniformly bounded $C^{2,1}$ norm. Keep the same reflections and reversal with exchange. Require $W_t=0$ on the three mirrors and on a neighborhood of the critical strip of the preceding proof. In particular the strip includes the affected times and all reflected copies. Write $A=d_ZW$, a map from the tangent plane of the current $Z=Z_t$ to three-space. Set
$$
 \sigma=\sup\|A\|_{\rm op},\qquad
       L_t(W)=\int_Z\sum_{i=1}^2 e_i\cdot A e_i\,dA_Z ,
$$
using any orthonormal tangent frame. Suppose
$$
       \sup |W|\le .000070,\qquad \sigma\le .0015,\qquad
       |L_t(W)|\le .0000045 \quad\text{at every time}.                    \tag{1}
$$
Off the critical strip impose the following **local** condition on $V_t=Z_t+W_t$:
$$
                       |k_i(V_t)|\le1/.29871 .                           \tag{2}
$$

Then at every time there is a unique $\tau_t$ with $|\tau_t|<.0000035$ for which
$$
                      \widetilde Z_t=H_{\tau_t}V_t
               \quad\text{has total area } A_* .
$$
The corrected family is continuous into spatial $C^2$, consists of embeddings, and satisfies
$$
 D_0<2.986775,\qquad
 \operatorname{reach}(\widetilde Z_t)\ge .29868>.1 D_0 .
$$
There is a time with both $\delta_{\rm mat}>.30013 D_0$ and $\delta_{\rm E}>0$. After equivariant registration its induced area form agrees with that of one smooth comparison metric everywhere, and the full tensors agree on the three mirrors. Each zero-first-variation displacement has the further bound
$$
                L_t(W)=0\quad\Longrightarrow\quad
                  |\tau_t|\le1.412\,\|d_{Z_t}W_t\|_\infty^2 .           \tag{3}
$$

For a scalar graph $W=sLZ$, with constant world matrix $L$, the area row $L_t(W)$ is linear in $s,ds$. The corrected graph has the same first variation as the proposed one when this row vanishes. The local curvature test (2) can be imposed by the [degree-ten matrix inequality](./R940-a-single-transverse-scalar-with-degree-ten-geometry-for-the-entire-nearby-thick-sphere.md) before the final area adjustment. For example, for any two independent smooth scalar bumps on disjoint compact patches off the mirrors and strip, there is a nonzero linear combination annihilating this row at a given time. The supports may include the forced reflected copies. Short time cutoffs away from the middle, extended by exchange, and small amplitudes then obey (1) and (2) by strict slack off the strip, where the previous focal bound is $.298744$. This supplies actual physical freedom for changing the interior shear, whose one ppm bound still has to be proved.

## A sharp elementary area remainder

Fix perpendicular unit vectors $e_1,e_2$ and a linear map $A$ from their plane to three-space. Write $B_{ij}=e_i\cdot A e_j$. Then
$$
 \left|\left|(e_1+A e_1)\times(e_2+A e_2)\right|
                -1-\operatorname{tr}B\right|\le\tfrac12\|A\|_F^2 .      \tag{4}
$$
Here the outer absolute value applies to the entire difference. For the upper estimate bound the norm of the cross product by the arithmetic mean of the two squared lengths. For the lower estimate take its signed component along $e_1\times e_2$. This is $\det(I+B)=1+\operatorname{tr}B+\det B$, with $\det B\ge-\|B\|_F^2/2$. Equality in the upper estimate occurs for a scalar dilation of the two columns. The lower estimate is exact for opposite small diagonal increments.

The derivative bound in (1) ensures immersion. Applying (4) with $\|A\|_F^2\le 2\|A\|_{\rm op}^2$ gives
$$
 \left|\operatorname{area}(V_t)-A_*-L_t(W)\right|
            \le A_*\,\|d_{Z_t}W_t\|_\infty^2 .
$$
Here and below the area of a parametrized immersion is counted with multiplicity until embedding is established. By the [original area enclosure](./R940-a-whole-sphere-with-exact-area-everywhere-and-the-entire-metric-on-three-closed-mirrors.md) we have $A_*<23.062$. Thus the initial area residual in this step is below $.00005639$.

## Uniform positive derivative for the final correction

Write $a(\tau)=\operatorname{area}(H_\tau V)$ at any fixed time. For $|x|\le1.6$ use the bounds
$$
           C_1=4.535,\qquad C_2=48.18
$$
on $\|DU\|,\|D^2U\|$ from the previous proof. All positions $Y,V$ lie in this ball since $|Y|<1.573421$, $|\lambda_t|\le p=.000021$ and $|U(x)|\le|x|$. The position and differential changes from $Y$ to $V$ obey
$$
       |V-Y|<\delta=.000104,\qquad
       \|d_Y V-I\|\le p C_1+\sigma(1+p C_1)<d=.001596 .
$$
Here $I$ is the tangent inclusion, and $d_YV$ uses the unchanged parameter of the two surfaces. Let $P_V,P_Y$ denote their tangent projections, $J$ the relative area factor. Then $|J-1|\le 2d+d^2$ and the nuclear norm $\|P_V-P_Y\|_*\le 2d$. Indeed the latter norm is twice the sine of their plane angle. A unit normal at $V$ has scalar product of magnitude at most $d$ with any unit vector $e$ at $Y$, since it annihilates $d_Y V(e)$.

The derivative at zero is the integral of $\operatorname{tr}(P_V DU(V))$ over $V$. For the corresponding integral over $Y$ the [quarter-link proof](./R940-a-whole-sphere-with-exact-area-everywhere-and-the-entire-metric-on-three-closed-mirrors.md#actual-verification-of-the-area-derivative-and-strip) gives a lower bound of $17.59$. Pulling the integral back to $Y$ gives
$$
 a'(0)\ge 17.59-23.062\left[
  2(1+d)^2(C_1 d+C_2\delta)+2C_1(2d+d^2)\right]>16.355 .
$$
The first term of the bracket pays for the change of plane and evaluation point. The second pays for the area factor.

For $|\tau|\le q=.0000035$ the second derivative of the area density on a unit area frame of $V$ has magnitude at most
$$
              2C_1^2+4C_1^2(1+qC_1)^2/(1-qC_1)^2<124
$$
by differentiating the norm of the transformed cross product. Since $\operatorname{area}(V)<23.062(1+d)^2<23.14$, this gives $a'(\tau)>16.34$ throughout the interval. The variation available in each direction exceeds $16.34q=.00005719$. Strict monotonicity gives existence and uniqueness in the stated interval. The root is continuous by compactness and uniqueness, and inherits all symmetries. If $L_t(W)=0$, (3) follows since $23.062/16.34<1.412$.

## The two curvature regions, the whole tube and the marks

For a pre-adjustment lower focal radius $r$ the post-adjustment radius is at least
$$
               r(1-q C_1)^2/(1+q C_1+r q C_2)
$$
by the normal acceleration estimate in the preceding proof. Off the strip this exceeds $.2986807$ with $r=.29871$. On the strip $V$ agrees locally with $Z$, where the preceding calculation gives focal radius at least $.298687$ and a horizontal coordinate of modulus below $.0499$. Indeed that coordinate was below $.034550$ on $Y$ and changed by a factor at most $1+p$. The better constants $C_1=1.009,\ C_2=6.62$ therefore apply there, giving a radius above $.2986817$.

To check the global tube use the [anisotropic flow criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md). The preceding proof matches every point of $Z$ to the original 142-piece reference within $.000241$ in position and $.043530$ in oriented normal. The additional motion is at most $.000070+1.6q=.0000756$. The additional differential change on $Z$ is at most
$$
                 \sigma+q(4.535)(1+\sigma)<.001516 .
$$
As above the normal-angle sine is at most this number. The compatible acute orientation, obtained by interpolating the differential with the inclusion, gives normal difference less than $.001517$. Both changes together fit the $.0054,.054$ matching window. Thus the corrected immersion is embedded and has reach at least $.29868$ at every time.

Finally $D_0<2.986623+2(.0000756)<2.986775$. The mirror curves themselves are unchanged. The half-chord and critical-value proof still gives marked gain above $.896425>.30013 D_0$ together with positive image distance by using the new initial radial critical values. Apply the [area and mirror registration theorem](./R940-an-exact-area-form-and-the-sharp-transverse-mirror-comparison-by-material-Hamiltonian-flows.md) to the corrected family. Its hypotheses on continuity in spatial $C^{1,\alpha}$ of the metrics follow by interpolation from continuity in $C^1$ and uniform $C^{1,1}$ bounds. The resulting material changes fix the axis labels and preserve both physical conclusions.