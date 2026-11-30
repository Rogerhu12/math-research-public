# R1177. The two prescribed rigid collars disagree on a real parabolic arc of the R1165 channel, and an exact spatial replacement crosses the whole turning piece on that sector

Consider one channel of the closed R1165 material sphere with the fixed metric $g_*=F_0^*e$. An exact $C^2$ immersion which is a marked rigid copy $T_i F_0$ on an inner open channel collar and a marked rigid copy $T_oF_0$ on an outer open channel collar must have the same two **proper** rigid transformations $T_i=T_o$. It suffices to prescribe the inner collar on the negative horizontal-coordinate half-period and the outer one on any nonempty open part of its strictly positive-curvature component described below. More generally the two prescribed copies must agree pointwise on an explicitly located open arc of the intermediate parabolic ring, including their first derivatives by continuity. The proof requires no continuation across that ring and no derivative of the candidate's second fundamental form. Thus the relative translations in R1173 and R1175 at a nonzero phase obstruct every exact three-dimensional correction retaining those specific open collars. Their finite distortion maps and their two-sided tube assertions remain as given. Free caps and a free turn, as in the physical search proposed for Run148, do not have these boundary conditions. The proof supplies no $10^{-6}$ stability estimate.

For a constructive replacement §4 changes the actual two outer shoulder-end frames together. It gives a finite exact isometry on the entire negative-coordinate half-period of the whole outer return, including two positive-width shoulder segments, every point through the real axial dwell, and both true two-jet seams. The two exit curves are genuine spatial data of the same immersion. We compute the failure of its planar-directrix rule to give the complete angular deck, and specify the unfixed exterior data. There is also an integral restriction independent of the collar argument: the real intermediate frame of R1173 has a material-registration-invariant metric-error floor exceeding $.0019$ on the whole closed surface.

## 1. A half-period in the actual affine metric

Use $k_x=1.003,k_y=.997$, $A=1.37,S=2.85,a=.32,R=1.05,\delta=10^{-7},\eta=10^{-6}$, the original smoothed clipped line $\Theta$ and clamped septic $P_7$. Write
$$
 \alpha(l)=\Theta(l-2.51)+\delta[2P_7(l/S)-1],\quad
 r=A+\int_0^l\cos\alpha,\quad Y=\int_0^l\sin\alpha .
$$
On $\pi<\phi<2\pi$ the actual horizontal coordinate $V=k_y r\sin\phi$ is negative. Here the whole pre-bend $g(V)$ is identically zero, including through the R1165 turning piece and its vertical cutoff. The initial lower channel is exactly
$$
 F_0(l,\phi)=L(r(l)\cos\phi,r(l)\sin\phi,Y(l)),\qquad
                 L=\operatorname{diag}(k_x,k_y,1).
$$
The upper channel has the corresponding reflected height. The intrinsic metric is generally not diagonal in $(l,\phi)$. Nevertheless the second fundamental form of $L F$ equals that of $F$ times $1/|L^{-t}n|$ with the corresponding unit normals. The pre-affine second form of a unit-speed meridian is, up to common sign, $\alpha'\,dl^2+r\sin\alpha\,d\phi^2$; the actual asymptotic line equation is unchanged. There is one $l_z$, with $|l_z-2.51|<.000002$, at which $\alpha=0$. On $0<l<l_z$ the curvature is strictly negative and the two actual angular characteristic speeds have absolute value
$$
                    k(l)=\sqrt{\alpha'(l)/(r(l)|\sin\alpha(l)|)} .   \tag{1}
$$
On $l_z<l<S$ the curvature is strictly positive. The weak clock is strictly increasing in the open interval, including near either end. No fictitious isotropic metric or constant-curvature speed is substituted for this affine datum.

The total single-sided angular cost in (1) from $0$ to $l_z$ is below $.64$. Up to $2.51-Ra-\eta$ one has $\alpha'\le 2\delta(2.19)/S$, $|\sin\alpha|>.3145$, $r\ge1.37$, giving a cost below $.0014$. The first rounded transition of width $2\eta$ has $\alpha'<.953$, $|\sin\alpha|>.314$ and costs below $.000004$. On the rest, $r>3.43$, $\alpha'\ge1/R$, and $\sin x\ge .982x$ for $0\le x\le .320001$. Changing from $l$ to $-\alpha$ gives cost at most $2\sqrt{.320001R/(3.43\cdot.982)}<.633$. This bound stays finite at the actual parabolic circle. It leaves, for example, the entire angular arc
$$
                    \pi+.66<\phi<2\pi-.66 .                       \tag{2}
$$

## 2. Local uniqueness at the regularity of the actual immersion

We give the reduction used on each strictly signed patch, because applying a differentiated classical Codazzi energy directly to a merely continuous second form would add an unproved regularity assumption. The fixed metric on compact subpatches of either open half-period region has the required derivatives: its formula uses the integral of a clamped line convolved with the compact piecewise polynomial even kernel $(15/16\eta)(1-(x/\eta)^2)^2$, and the smooth local weak clock. The convolved line is $C^3$ with locally Lipschitz third derivatives (indeed its second derivative is a sum of translates of the kernel). In particular the metric has at least $C^{3,1}$ regularity here and $K$ is $C^1$. This statement uses the given reference; a general $C^2$ immersion alone would not imply it.

At a point of known agreement with the smooth reference choose local coordinates $x,y$ whose $x$-curves are affinely parametrized geodesics of $g_*$, their direction at the point chosen nonasymptotic and near the angular direction. Thus $\Gamma^i_{xx}=0$. These coordinates are obtained by shooting from a short smooth transversal; locally the coordinate map and metric have sufficient derivatives for $C^1$ Christoffel coefficients (one may use that the displayed kernel actually makes $\Theta$ of class $C^{3,1}$ and $F_0$ of class $C^{4,1}$, hence in the original coordinates the geodesic vector field is at least $C^{2,1}$; for the Christoffels in the new coordinates the third coordinate derivatives exist bounded a.e., giving locally Lipschitz coefficients, which suffice below). More explicitly $\Theta''$ is the difference of two translates of the $C^{1,1}$ kernel divided by $R$, so $\Theta$ is $C^{3,1}$. In the original coordinates $\Gamma$ is $C^{2,1}$. The geodesic flow and the coordinate map/inverse are $C^{2,1}$; $\Gamma$ transformed with the second coordinate derivatives is locally Lipschitz. Curvature is pulled back as a scalar. These regularity bounds are local in the strictly signed domain.

Let $w$ be a fixed world height of the candidate, in the normal direction of the reference at the point. On a small neighborhood $w_{xx}\ne0$ and $1-|\nabla w|_{g_*}^2>0$ for both heights, since the two fields agree to second order at the point. The Darboux equation is
$$
 \det(w_{ij}-\Gamma^k_{ij} w_k)=
             K\det(g_{ij})[1-|\nabla w|_{g_*}^2]=D.               \tag{3}
$$
For a $C^2$ isometric immersion this is the Gauss equation and $\nabla^2_g w=(n\cdot e)\,II$. For precision the intrinsic Gauss identity at this regularity follows distributionally from the $C^1$ tangent frame, or by smoothing the immersion on compact subsets: the second forms converge uniformly, the Christoffels of the induced metrics converge uniformly and their derivatives converge in distributions. The exterior derivatives in the curvature expression can be taken on the connection forms; multiplication by the coframe and integration by parts only uses its converging first derivatives. The continuous right and left sides of the resulting Gauss identity then agree pointwise.

Make the partial Legendre substitution $p=w_x$, $u(p,y)=xp-w$. Its inverse satisfies $x=u_p,w_y=-u_y$ and is $C^1$, with $u$ of class $C^2$. Write $A_1=\Gamma^k_{xy}w_k$ and $B_1=\Gamma^k_{yy}w_k$, evaluated at those actual arguments. Multiplying (3) by $u_{pp}$ gives exactly
$$
 u_{yy}+2A_1u_{py}+(A_1^2+D)u_{pp}=-B_1 .                       \tag{4}
$$
Crucially there is no product of Hessian entries left: $\Gamma_{xx}=0$. Its coefficients depend locally Lipschitz-continuously only on $p,y,u_p,u_y$. On a common neighborhood of the matching transformed point the difference of the two potentials thus solves a linear second-order equation with locally Lipschitz principal coefficients and bounded first-order terms: keep the candidate coefficients in its principal operator and multiply their differences by the bounded reference Hessian. Lipschitz differences can be written as bounded multiples of the first-derivative differences using their scalar product with that difference divided by its squared norm, taking zero when it vanishes. This avoids assuming differentiability at a polynomial join.

For $K<0$, (4) is strictly hyperbolic. Its two characteristic speeds in $(p,y)$ are $A_1\pm\sqrt{-D}$. Pulling back by $p=w_x$ gives $dx/dy=(A_1-w_{xy}\pm\sqrt{-D})/w_{xx}$, precisely the two asymptotic lines of the original immersion. Local uniqueness on a space-like arc where the two potential Cauchy traces agree is the elementary energy estimate for (4). In more detail, straighten the time slices locally and use $(u_y+A_1u_p,\sqrt{-D}\,u_p)$ for the first-order difference variables, with the difference potential added if required. The spatial principal matrix is symmetric with eigenvalues $A_1\pm\sqrt{-D}$ (a common sign depends on which side carries the spatial derivative). On a compact strictly hyperbolic patch the Lipschitz coefficients and bounded lower terms give $d\mathcal E/dy\le C\mathcal E$ on a shrinking interval with lateral speeds strictly outside the reference cones and hence outside the candidate cones in a small neighborhood of agreement. Boundary fluxes have the favorable sign. The same energy works after a smooth time-coordinate change transverse to those cones: its energy on a space-like section is a uniformly positive quadratic form obtained by contracting the preceding current with the section normal. A $C^1$ graph of a matching Cauchy curve in transformed coordinates suffices by the integral flux formula. Thus identical position and first derivatives of the height on the space-like arc give identical heights on the next small strict cone. Changes of coordinate made separately for the two heights agree with their differentials on the boundary of the region of open agreement because the full second jets agree there by continuity. Local inversion recovers equality in the original material coordinates.

For $K>0$ the same difference operator is locally uniformly elliptic. In a sufficiently small neighborhood convert its leading expression to divergence form; derivatives of its Lipschitz coefficients only add bounded drift. The two-dimensional unique continuation theorem of Alessandrini, Theorem 1.1 in *Strong unique continuation for general elliptic equations in 2D*, applies: leading matrix locally bounded and uniformly elliptic with bounded inverse, lower terms bounded on the compact subpatch and hence in the stated $L^q$ classes for $q>2$. Equality on an open subset continues across the neighborhood. See https://arxiv.org/pdf/1004.4527, pp. 1–2. There is no appeal to an elliptic Cauchy **existence** theorem.

Equality of a height here gives equality of the entire position beginning from the known open set. In fact $g_*-dw^2$ is positive definite in this coordinate patch. The other two position components constitute two local Euclidean plane developments of precisely this metric. Their composition is a plane local isometry and thus the restriction of a single Euclidean isometry; the known open set fixes it. Equivalently one may compare three independent nearby world-height directions in the same strictly signed neighborhood. This also gives equality of the actual two-jets by continuity.

## 3. The contradictory meeting traces

Start anywhere in the prescribed open inner collar at $l=l_a>0$ strictly before its end. For any compact upper station $b<l_z$, work in a closed angular wedge trimmed slightly at the two original sector sides, with half-loss larger than $\int_{l_a}^l k$: take side speeds $(1+\epsilon)k$ and a positive initial trimming width. The initial immersion is the rigid reference on a neighborhood of the base of this wedge. Its agreement extends to the entire wedge up to $b$. For completeness, take the supremum of full-agreement levels. On a compact cross-section at a putative last level all true second jets agree by continuity, including both lateral endpoints by limits from the interior. The two characteristic speeds there are the reference ones. A finite cover by the neighborhood estimates of §2 continues the agreement past this level. At a lateral side the prescribed strictly faster inward boundary puts the small backward cone inside the wedge at the previous level. Enlarging this side margin infinitesimally or using the favorable outward energy flux gives the same conclusion at the two corners. This proves the continuation claim on each compact truncated wedge; it does not require uniform energy constants as $b\uparrow l_z$. The geometry of the space-like base also persists under the partial Legendre coordinate change, by the characteristic pullback just computed. Sending $b$ to $l_z$ and using (1) proves $F=T_iF_0$ up to the circle on (2). Both sides of the weak-phase bend strips are irrelevant here: none meets this negative-$V$ domain.

In the connected open rectangle $(l_z,S)\times(\pi,2\pi)$ the initial curvature is strictly positive. Beginning in the actual outer collar, local elliptic uniqueness and the preceding reconstruction show $F=T_oF_0$ throughout it. To justify the open-closed step, at any limit point in the rectangle of open agreement the full two-jets are equal. The local Legendre estimate applies there, in a chart meeting an open agreement set, and extends it to a whole neighborhood. At $l_z$ take limits of the position, tangent and second derivatives from the positive side. On (2) the same true marked arc has both rigid images:
$$
                T_iF_0(l_z,\phi)=T_oF_0(l_z,\phi).
$$
Its three noncollinear points fix a proper rigid transformation uniquely. With improper ones allowed, the common tangent and meridional second normal data also settle a putative reflection: the meridional normal curvature at $l_z$ is nonzero and the tangent plane is horizontal at that ring, so its reflection does not preserve the meridional second jet. The pure translations already disagree in their positions alone. Only open subsets of the same given material and their limiting traces were used. No weak limit of approximate metrics, rate of phase differentiability, convexity of a whole body, or analyticity of the candidate is needed.

## 4. An exact nonrigid outer return on the sector containing the test arc

We replace the incompatible exterior pose by a single spatial immersion which continues through the physical turn to the opposite shoulder. Use the true pre-affine arclength variable $v$ increasing from the lower station $l=2.65$, through $S$, along the full original R1165 turn with its actual meridian clock, and through the upper shoulder in decreasing $l$ down to its station $2.65$. Denote its continuous reference meridian by $(r(v),Z(v))$. Here $r'^2+Z'^2=1$ and $Z'>.13$ on both shoulders, while on the turn $Z'=\sin\psi\ge\sin(a+\delta)$. At either seam the derivatives through second order agree. The true reference on $\pi\le\phi\le2\pi$ is $(r C_0,Z)$ where
$$
   C_0=(k_x\cos\phi,k_y\sin\phi),\quad
   c=|C_0|,\quad j=|C_0'|.
$$
Even at the bounding azimuths $V=0$ the pre-bend vanishes on a material neighborhood since $g$ starts above $.0449$.

For $0\le t\le1$ take $h=.36t^2$. Define one director and one actual height function by
$$
 \rho=(c^2-h)^{1/2},\qquad
 \vartheta(\pi)=\pi,\quad
 \vartheta'=\frac{\sqrt{j^2-\rho'^2}}{\rho},\qquad
 C_t=\rho(\cos\vartheta,\sin\vartheta),
$$
$$
 Z_t(v)=Z(v_{\rm in})+
       \int_{v_{\rm in}}^v\sqrt{Z'(s)^2+h\,r'(s)^2}\,ds,\qquad
                  F_t(v,\phi)=(r(v)C_t(\phi), Z_t(v)).             \tag{5}
$$
All square roots are uniformly real on this same domain. Indeed $\rho>\sqrt{.997^2-.36}>.796$, $|\rho'|\le .006/.796<.00755$, $j\ge.997$, and $Z'\ge.13$. At $h=0$ the chosen positive polar orientation gives exactly $C_0$ and $Z_0=Z$, with all their marked derivatives. For all $h$,
$$
 |C_t'|^2=j^2,\qquad C_t\cdot C_t'=C_0\cdot C_0',\qquad
 |C_t|^2=c^2-h .
$$
Consequently the three actual metric entries are
$$
  |F_\phi|^2=r^2 j^2,\quad F_v\cdot F_\phi=rr'C_0\cdot C_0',
  \quad |F_v|^2=r'^2(c^2-h)+Z'^2+hr'^2
                            =r'^2c^2+Z'^2 .                        \tag{6}
$$
They all equal the *actual spatial affine* reference ones, including its nonzero mixed entry. No longer is a rigid positive-curvature collar being attached. Both boundary data consist of full position, tangent frame and second jets of the same field: in addition to (5), they are $(r'C_t,Z_t')$, $(rC_t',0)$, $(r''C_t,Z_t'')$, $(r'C_t',0)$ and $(rC_t'',0)$. At the two interior true shoulder-turn seams $Z_t''=(Z'Z''+h r'r'')/Z_t'$ takes the same two-side values, without resetting a height integration constant. Strict monotonicity of $Z_t$ separates meridional stations. The angular sweep is below $\pi(1.003/.796)<2\pi$, so each sector is embedded with its side boundaries. The map is strongly continuous in $C^2$ on the compact closed sector. The endpoint angular and radial data are genuine free data for further matching, rather than independently chosen poses on each latitude.

This is a finite change of the returning block. The two end radii are equal by mirror symmetry. Their common-azimuth vertical distance increases by more than $.12$ at $h=.36$: on the two shoulder intervals $2.65\le l\le2.83$ each has $0<Z'<.31$, $r'^2=1-Z'^2$, and the increase of speed is
$$
 \sqrt{.36+.64Z'^2}-Z'\ge\sqrt{.36+.64(.31)^2}-.31>.339 .
$$
Their combined length is $.36$, and the contribution on the rest is nonnegative. Even on the two real turning-piece mouths the marked distance strictly increases since $r'\ne0$ on open portions between them. Thus this outer return is already nonrigid within the sector, independently of how its complementary part is eventually filled.

The missing angular data matter. At $h=.36$ one has $\rho<.804$, hence $\vartheta'>1.239$. Simply reflecting or copying (5) as a complete reference ellipse would produce angular advance strictly between $2\pi$ and $4\pi$ over a full material period. Moreover the actual positive-$V$ half contains the two narrow pre-bent spatial bands, and their true metric is not the one used in (6). Formula (5) supplies a common exact returning sector rather than a full-period or closed-sphere solution. Continuing it inward across $l_z$ by the same positive square root would not give the true initial descending meridian on the other side; even at $l_z$, $Z_t''$ for this convention need not converge to $Z_0''$. The stated stations at $2.65$ strictly avoid that unsupported closure.

## 5. An obstruction even for arbitrary whole-sphere re-registration of the short movie

This last estimate concerns the actual R1173 surface, independently of (5). Choose its real intermediate phase $t^2=D_b/2$, where $1.03<D_b<1.478$. In both marked strips $1\le l\le1.6$ the graph-height derivative $m_t=0$ at every longitude by the original shallow and deep cutoff tests. In those strips $|z_{0,l}|>.3145$, $g_{*,ll}<1.007$, so $|\nabla_{g_*}z_0|^2>.098$. The determinant lemma applied to R1173's exact tensor $g_*-dz_0^2$ says that the area loss per unit initial area exceeds $.050$ there. Elsewhere the area loss is nonnegative. The two true strips have initial area density at least $.993r$ and $r>2.31$; the two least singular-value factors of the actual affine map followed by the small initial vertical shear give the density estimate. Thus the complete sphere loses more than $2(2\pi)(.6)(.993)(2.31)(.050)>.86$ in actual area.

The entire initial area is below $405$. Before the affine and pre-bend, the maximal radial coordinate is below $4.85$, and the total generating-curve length is below $13.0$: two cap radii up to $1.37/\cos(a+\delta)$ each, two channels of length $2.85$, and the turn of length $.002+1.70+1.06(\pi-2(a+\delta))$. The two marked graphs add below $.001$ even by the gross slope bound. Multiplying $2\pi(4.85)(13.001)$ by $1.003^2(1+.00027)^2$ still gives below $405$. Every genuine re-registration of the full closed surface keeps its total area. If both relative metric eigenvalues were everywhere at least $1-\epsilon$, its area would be at least $(1-\epsilon)$ times the reference area. Consequently at this phase the whole relative Gram error of **every** material diffeomorphism of that fixed short image exceeds $.86/405>.0021$. This applies even to maps crossing the cap seams. It does not restrict independent changes of the physical image and is distinct from the exact open-collar forcing proved above.

The practical requirements left by these results are physical. One must allow a genuinely changing shape in the region formerly prescribed as two different rigid copies, and one must change the short image itself to recover the missing area. Neither better evaluation of the original shape nor a more general longitude registration removes either debt in its applicable class. The three-dimensional field (5) gives two simultaneous exact outgoing shoulder traces on the previously decisive sector; the rest of the angular period, the two inner charts, and the full normal product for any assembled completion remain to be solved.
