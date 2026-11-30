# Spatial circle data for the same broad-shoulder metric in a two-coordinate chart

Keep the R935 material with SHA-256 `5c34bc481cb0e49d647619d1a2c44b82974a53a7c1f94f913509ceef1daa0f04` and the two fixed marked disks. The earlier fixed-latitude length and curvature equations apply on a circle of fixed material radius. Here the true material height $S$ and angle $P$ can both vary along one raw physical ring $(y,p)$, with $P_p>0$ and $J=S_yP_p-S_pP_y>0$. Write the frozen metric as $a(S)^2dS^2+D(S)^2dP^2$, using the original increasing radial clock in the turn and return. Set $c=D_S/a$, $K=-c_S/(aD)$. Primes in the following circle formulas denote derivatives in the radian parameter $p$.

## A signed measurement of an actual closed ring

Let $t=X_p$, $T=t/|t|$, $n=(X_y\times X_p)/|X_y\times X_p|$. In the prescribed orthonormal frame $(\partial_S/a,\partial_P/D)$ the tangent has complex components
$$
 Z=a S_p+iD P_p,\qquad w=|Z|.
$$
The real connection one-form of this frame is $c\,dP$, as follows by differentiating the two diagonal metric entries. If the true first form is the prescribed form, the signed connection per unit angle on the actual ring is
$$
 q=n\cdot(T\times T')=c(S)P_p+\operatorname{Im}(Z'/Z)=:\omega .
$$
Since $\operatorname{Im}Z>0$ and the lift closes at $2\pi$, the argument term has zero integral. Thus
$$
 C_X=\frac1{2\pi}\int_0^{2\pi} \frac{n\cdot(t\times X_{pp})}{|t|^2}\,dp
 =\frac1{2\pi}\int_0^{2\pi} c(S)P_p\,dp .
$$
The right side lies between the minimum and maximum of $c$ along the same ring. Angular re-registration alone leaves this weighted mean at $c(S)$ when the ring lies at constant $S$. In the central interval set $d=R_1-.825$, $z=(S-Z_0)/\Delta z$, $v=30z^2(1-z)^2$ and $k=6/5$. Then $c=dv/\sqrt{\Delta z^2+k^2 v^2}$. For $0\le C\le c(Z_0+\Delta z/2)$ the two possible heights where $c=C$ have
$$
 v=\frac{\Delta z\, C}{\sqrt{d^2-k^2 C^2}},\qquad
 z=\frac{1\pm\sqrt{1-4\sqrt{v/30}}}{2}.
$$
A physical ring with mean outside the full admissible range must change its position or transverse tangent to satisfy these exact equations within this chart family. Finite sample readouts and signed derivative checks serve as search data. The normalized finite angular rule uses its actual positive sum of $P_p$ in the denominator and retains this sum and both target extrema. Curvature and the connection use derivatives of the first form, so this exact compatibility result alone gives no floor for a prescribed positive Gram tolerance.

## Both conormals and the complete Cartesian two-jet

Choose a regular closed curve $C(p)$ with $|C'|=w$. A scaled and reparametrized actual physical circle gives one possible choice. On a strict full ring with $|T'|>|\omega|$, write $U=T'/|T'|$, $Q=T\times U$. The two possible inward-to-outward radial conormals are
$$
 e_\pm=-\frac{\omega}{|T'|}U
       \ \pm \sqrt{1-\frac{\omega^2}{|T'|^2}}\,Q,\qquad n=e_\pm\times T .
$$
Both are periodic. An oriented continuous choice on a connected strict band keeps the same sign. In fact $q=-e\cdot T'$, and the curvature component $n\cdot T'$ is nonzero there. With
$$
 b=\frac{a^2S_y S_p+D^2P_yP_p}{w},\qquad v=\frac{aD J}{w},
 \qquad V=bT+v e ,
$$
the three products of $V,C'$ give the prescribed raw Gram exactly. These formulas also fix the true mixed derivative $X_{yp}=V'$ of any extension with this radial velocity.

Let $M=n\cdot V'$, $N=n\cdot C''=w n\cdot T'$. The Gauss equation now gives the radial normal acceleration
$$
 L=(M^2+K v^2w^2)/N .
$$
For the tangential acceleration form the material-frame vector
$$
 W=\big(a S_{yy}+a_S S_y^2-DD_S P_y^2/a,\quad
          D P_{yy}+2D_S S_yP_y\big).
$$
Put $u=(\operatorname{Re}Z,\operatorname{Im}Z)/w$, $u^\perp=(u_2,-u_1)$ and $A=(W\cdot u^\perp)e+(W\cdot u)T+Ln$. The full physical two-jet on this ring is $(C,V,C',A,V',C'')$. Its Gauss determinant agrees with $K v^2 w^2$. Its first radial derivatives of all three metric coefficients also agree with the prescribed ones. To see the angular part, differentiate $T$ and the material unit tangent. Their conormal projections coincide because $-e\cdot T'=\omega$. Differentiating $bT+ve$ along $p$ consequently gives the tangential part of the material mixed covariant derivative. The tangential part of $A$ is the material radial covariant derivative by its construction. Differentiating the three inner products proves the assertion. In the orthonormal basis $(e,T)$ the normal tensor has entries
$$
 h_{22}=N/w^2,\qquad h_{12}=(M/w-bh_{22})/v,\qquad
 h_{11}=(L-2bvh_{12}-b^2h_{22})/v^2.
$$
Its two eigenvalues give the curvature demand for each branch before any global interpolation. An angular point with $|T'|<|\omega|$ rules out the indicated *particular* routed curve as an exact circle of that two-jet. Equality or vanishing curvature requires separate compatibility and does not justify division by $N$.

For smooth initial ring and material data, for example $C,S,P$ of class $C^5$ on a neighborhood with a strict margin, one actual extension near $y_i$ is $C+(y-y_i)V+(y-y_i)^2A/2$. A compact radial cutoff with identity two-jet at $y_i$ pastes its difference from the current surface into an interior strip. This gives the asserted data at the circle only. For data from multiple rings on an interval, $\partial_y C'=\partial_p V$ is a necessary compatibility identity. Sampling those two derivatives separately identifies their discrepancy. Deforming a single Cartesian position and differentiating it is what supplies its one actual mixed trace throughout the strip.

## Finite bodies and the closed-shell comparison

In the public numerical input, positive angular arc densities have periodic piecewise linear primitives for the scalar angle solve. The physical source curve and its two angular derivatives are evaluated again at its recovered angles; its speed discrepancy is recorded. The alternative profiles blend that curve with a genuine oriented spatial circle before rescaling and rerouting. A failed strict sign test on any angular sample creates a recorded gap at that angle. It does not generate a conormal by clipping the requested connection. Complete finite circle traces use common periodic Hermite data. Tensor interpolation, either in a single compact strip or across a chain of selected latitudes, yields one $C^2$ spatial correction with both hard collars unchanged. The finite derivatives at selected angular nodes and the predicted radius, angle and acceleration are charged separately from the full registered-shell replay. In particular the mixed derivative of the new body is taken once from the same position in both coordinates.

Each finite step returns to the original spatial representation at both cutoffs with a zero two-jet. Both signed normals under reflection, the real half-turn separation, the diameter controlling the reach threshold and all inherited partner labels must be measured at the new body. An exact two-jet at a strict ring, or a finite decrease in a ring residual, supplies none of those global conclusions. The fixed metric, marked disks and the action $Q_{-\beta}X(y,p+\beta)$ are shared with the predecessor. The source applies the positive material transform to that whole physical body and retains a third independent grid.

## Optimal translations of the shared circles

Let $y_0<\cdots<y_N$ be the radial knots of a connected band, with $h_i=y_{i+1}-y_i>0$. At each knot let $C_i(p),V_i(p),L_i(p)$ be the position, radial velocity and radial acceleration **of the Cartesian displacement added to the fixed parent**. These periodic functions include the actual angular interpolants used by the finite field. Both end knots have zero displacement data through order two. Let $U(y,p)$ be the unique radial quintic on each interval with these six endpoint data. Keep $V_i,L_i$ fixed, and translate each interior circle by a constant vector $b_i\in\mathbb R^3$. Set $b_0=b_N=0$.

The new position at the $i$-th physical circle is its old position plus $b_i$. Its polar tangent and second angular derivative are unchanged because $b_i$ is constant around that circle. Its two radial derivatives and mixed derivative are unchanged by the fixed Hermite data. Thus the induced Gram matrix and both fundamental forms at the circle agree with their original values. In particular, a prescribed conormal or curvature there survives the translation. Between knots the actual displacement and its derivatives change.

For fixed $p$, let $V_H(y,p)$ be the cubic Hermite polynomial on $[y_i,y_{i+1}]$ with endpoint values $V_i,V_{i+1}$ and endpoint derivatives $L_i,L_{i+1}$. Direct integration of the four cubic Hermite basis polynomials gives
$$
I_i(p)=\int_{y_i}^{y_{i+1}}V_H(y,p)\,dy
 =\frac{h_i}{2}(V_i+V_{i+1})+\frac{h_i^2}{12}(L_i-L_{i+1}).
$$
Put $R_i=C_{i+1}-C_i-I_i$, $t=(y-y_i)/h_i$ and $S_5(t)=10t^3-15t^4+6t^5$. Matching the six endpoint data proves the identity
$$
U(y,p)=C_i(p)+\int_{y_i}^y V_H(v,p)\,dv+R_i(p)S_5(t).
$$
The vector $R_i$ changes to $R_i+b_{i+1}-b_i$ under the translations. Now $S_5'''(t)=60(6t^2-6t+1)$ is orthogonal to $1,t$ on $[0,1]$ and its squared integral is $720$. Since $V_H''$ is affine in $y$, the cross term vanishes. The exact cell identity is
$$
\int_{y_i}^{y_{i+1}}|U_{yyy}|^2\,dy=
 \int_{y_i}^{y_{i+1}}|V_H''|^2\,dy+\frac{720}{h_i^5}|R_i|^2 .
$$
Here $U$ is globally $C^2$ and the third derivative is taken on each open cell. No third derivative of the parent surface is required.

Write $\bar R_i=(2\pi)^{-1}\int_0^{2\pi}R_i(p)\,dp$. The angular variance of $R_i$ is invariant under the constant translation difference. Consequently the part of the angularly integrated radial third-derivative energy that depends on the translations is exactly
$$
1440\pi\sum_{i=0}^{N-1}\frac{|\bar R_i+b_{i+1}-b_i|^2}{h_i^5}.
$$
The increments $d_i=b_{i+1}-b_i$ satisfy $\sum_i d_i=0$. The unique minimum is
$$
d_i=h_i^5\frac{\sum_j\bar R_j}{\sum_j h_j^5}-\bar R_i,\qquad
b_k=\sum_{i<k}d_i .
$$
Indeed the three scalar Lagrange multiplier equations make $(\bar R_i+d_i)/h_i^5$ the same vector on every interval. Summing gives the stated vector and strict convexity gives uniqueness. In the finite representation the angular averages are evaluated directly with the antiderivatives of the shared periodic splines. A common fraction of all $b_i$ can respect a specified finite coefficient bound and preserves both end clamps.

The minimum concerns the integral of the squared radial third derivative of the added field. The physical sum of the parent and the changed field must still be checked at all material labels and phases for the three entries of the fixed metric, the principal curvatures, both ordered normal balls and the separation of the complete images.
