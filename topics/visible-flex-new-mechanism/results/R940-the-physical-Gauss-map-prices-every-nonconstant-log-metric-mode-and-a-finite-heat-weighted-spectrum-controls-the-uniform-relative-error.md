# The physical Gauss map prices every nonconstant log-metric mode

Work on a complete smooth oriented sphere in a genuine registered conformal coordinate $U:M\to S^2$, using the round unit metric $\sigma$. Write $(U^{-1})^*g=\rho\sigma$, orient the Gauss map $N:M\to S^2$ consistently with $F$ and let $Y_{\ell m}$ be round-area-orthonormal real spherical harmonics. Define the signed curvature moments
$$
 C_{\ell m}=\int_M Y_{\ell m}(U)K\,dA
           =\int_M Y_{\ell m}(U)N^*d\omega .
$$
The conformal curvature equation gives for every $\ell>0$
$$
 \int_{S^2} Y_{\ell m}\log\rho\,d\sigma
     =\frac{2C_{\ell m}}{\ell(\ell+1)} .
$$
In particular the static metric is rotational in the two-physical-pole gauge exactly when all $m\ne0$ signed curvature moments vanish. In a movie registered using the two pinned hard points and one prescribed tangent, equal nonconstant signed-curvature moments determine the metrics up to a spatially constant scale. Equality of the actual complete areas determines that scale, providing an exact global alternative for registered physical spheres whose Gauss maps are allowed to change orientation on any number of patches. A sphere chart obtained only by a finite numerical solve needs an independent conformality and orientation audit before applying this identity to the smooth input.

## Uniform relative metric error from finitely many modes

Set $u=\log\rho-\mathrm{avg}_\theta\log\rho$ for the static sphere. Assume reach at least $r$ and $\rho\leq B$. The earlier [balanced-chart compactness argument](R940-bounded-thickness-controls-the-entire-angular-density-tail-and-zero-whole-area-defect-converges-to-one-fixed-axisymmetric-metric.md) supplies some uniform $B$ on a bounded-diameter class. A numerical inequality needs an actual certified bound. Then
$$
 \|\Delta u\|_\infty\leq 4B/r^2,\qquad
 \|\Delta u\|_2\leq 2\sqrt{4\pi}\,B/r^2.
$$
The second estimate uses orthogonal projection out of zonal functions before applying the norm. Let $T>0$ be the unit-sphere heat time, $\lambda_\ell=\ell(\ell+1)$, and $L\geq1$. A truncated curvature-moment reconstruction of $u$ is
$$
 S_{T,L}(x)=2\sum_{\ell=1}^L\sum_{m\ne0}
             e^{-T\lambda_\ell}C_{\ell m}Y_{\ell m}(x)/\lambda_\ell .
$$
The heat semigroup is an $L^\infty$ contraction, so $\|u-e^{T\Delta}u\|_\infty\leq T\|\Delta u\|_\infty$. The addition theorem with Cauchy–Schwarz and the telescoping identity $\sum_{\ell>L}(2\ell+1)/\lambda_\ell^2=(L+1)^{-2}$ bounds the remainder after heat smoothing. Consequently
$$
 \|u-S_{T,L}\|_\infty\leq\frac{B}{r^2}
 \left(4T+\frac{2}{L+1}e^{-T(L+1)(L+2)}\right).
$$
Taking $T=\log((L+2)/2)/[(L+1)(L+2)]$ gives $4(B/r^2)[1+\log((L+2)/2)]/[(L+1)(L+2)]$. Certified moment errors are added with the actual harmonic weights. With $\lambda=\exp(\mathrm{avg}_\theta\log\rho)$, a bound $\|u\|_\infty\le e$ gives a full relative Gram bound $e^e-1$. This target comes from the same material registration across the complete object; achieving the final problem still requires fixing a single target and convergence or a certified exact realization with its space-time thickness and motion.

For two registered phases take $u=\log\rho_t-\log\rho_0$ minus its round mean and take the difference of their curvature moments, including all $m$ at each $\ell>0$. Here the high-mode tail uses $4B/r^2$ instead of $2B/r^2$ because there are two fields. The $L^\infty$ Laplacian bound remains $4B/r^2$. If this gives $\|u\|_\infty\le e$, the spatially constant part differs from $\log(A_t/A_0)$ by at most $e$, by integrating $\rho_t/\rho_0$ against the initial physical area measure. The complete log-metric difference is bounded by $2e+|\log(A_t/A_0)|$.

## An explicit density bound on the centrally symmetric carrier

Suppose the actual physical sphere and its bounded solid are invariant under central inversion. The origin lies within the solid: by smooth Schoenflies its closure is a ball, and Brouwer's theorem applied to inversion gives its unique fixed point there. A centrally symmetric embedded sphere has no fixed point on its boundary in the present fixed-point-free material normalization. Since the nearest boundary points to the origin occur in opposite pairs, reach at least $r$ implies $|X(p)|\geq r$ on the entire boundary. Each material point is at intrinsic distance at least $2r$ from its central image.

Take the intrinsic ball $D=B_g(x,r)$. The injectivity estimate $\mathrm{inj}\ge\pi r$ holds as in the [compactness result](R940-bounded-thickness-controls-the-entire-angular-density-tail-and-zero-whole-area-defect-converges-to-one-fixed-axisymmetric-metric.md). Normalize its conformal parameter $\zeta$ to be the unit disk with center $x$. In general the conformal radius of a geodesic ball $B_g(y,R)$ in its physical metric lies between $2r\tanh(R/(2r))$ and $2r\tan(R/(2r))$, for $R<\pi r$. Indeed its Green function $-\log|\zeta|$ is bounded below by $\int_d^R [r\sinh(s/r)]^{-1}ds$ and above by $\int_d^R [r\sin(s/r)]^{-1}ds$, where $d=d_g(y,\cdot)$. This follows by Laplacian comparison, the maximum principle with the same logarithmic singularity, and the zero boundary data. Taking the regular parts at the center gives the radius estimates.

The physical ball $D$ and its antipodal copy have disjoint interiors. Thus its registered spherical image has area at most $2\pi$ and omits the antipode of $U(x)$. Choose stereographic coordinates taking these two points to $0,\infty$ and denote the resulting univalent map of the unit disk by $f$. The image contains the Euclidean disk of radius $|f'(0)|/4$ by Koebe's quarter theorem. A stereographic disk of radius above one has round area above $2\pi$, so $|f'(0)|\le4$ and
$$
 \rho(x)\ge r^2\tanh^2(1/2)/16
$$
from the physical conformal radius $2\sqrt{\rho(x)}|f'(0)|$.

For $d_g(x,y)\le r/10$ the lower Green barrier gives $|\zeta(y)|\le\tanh(.05)/\tanh(.5)<s=1/8$. The physical conformal radius of $D$ at $y$ is at most that of the containing ball $B_g(y,1.1r)$ by Schwarz's lemma; in the $\zeta$ chart it equals $(1-|\zeta(y)|^2)$ times the physical length factor. Koebe's derivative and growth bounds in the same univalent chart now give
$$
 \frac{\sqrt{\rho(y)}}{\sqrt{\rho(x)}}\le
 \frac{\tan(.55)}{\tanh(.5)(1-s^2)}
 \left(1+\left(\frac{4s}{(1-s)^2}\right)^2\right)
 \frac{(1+s)^3}{1-s} <3.13 .
$$
If $N=\lceil 10\,\mathrm{diam}_g/r\rceil$, chaining segments from a point with density at most $A/(4\pi)$ supplies the explicit $B=3.13^{2N}A/(4\pi)$. An upper bound on $\mathrm{diam}_g$ may be taken from actual material paths, or from the area budget. For example disjoint intrinsic balls of radius $r/4$ at stations $r/2$ apart on a diameter-realizing minimizing path each have area at least $a=2\pi r^2(1-\cos(1/4))$, giving $\mathrm{diam}_g\le rA/(2a)$. The entire two-sided normal tube of width $r/2$ lies in the centered ball of radius $(D_{\rm ext}+r)/2$. Integrating its normal Jacobian and using Gauss–Bonnet gives $rA+\pi r^3/3\le 4\pi[(D_{\rm ext}+r)/2]^3/3$. These worst-case bounds can be large; replacing them with registered local chart enclosures leaves all earlier formulas intact.

A local certificate avoids the large diameter power and still needs only values of the registered map. Cover by true intrinsic balls of radius $r/40$. In each ball choose two subsets $E_i^+,E_i^-$ of positive known areas. Suppose their vector means under the approximate spherical map, viewed in $\mathbb R^3$, have certified separation $b_i$ after deducting the two mean errors. For a global $L^2(dA)$ map error $\epsilon$, those deductions are at most $\epsilon/\sqrt{|E_i^+|}$ and $\epsilon/\sqrt{|E_i^-|}$. Consequently there exist two true mapped points in the ball with chordal separation at least $b_i$ (or arbitrarily close to it). The material path through the ball center has length at most $r/20$ and stays within distance $r/10$ of any other point $x$ of this ball. The local density ratio gives spherical path length at most $3.13r/(20\sqrt{\rho(x)})$. Whenever all $b_i>0$ this proves the practical bound $B=\max_i[3.13r/(20b_i)]^2$. A finite physical mesh by itself does not certify the cover, the physical ball inclusions or the map errors.

If the smooth complementary Poisson certificate gives $\|U-\widehat U\|_{L^2(dA)}\le\epsilon$ in chordal target distance, then each curvature-moment error from this map approximation is at most $r^{-2}\operatorname{Lip}_{\rm chord}(Y_{\ell m})\sqrt A\,\epsilon$. The spherical geodesic Lipschitz constant can be converted to a chordal one with the factor $\pi/2$. Actual physical integration errors are added separately. This only asks for a certified map in $L^2$ plus the physical jets and physical thickness, without a pointwise derivative accuracy claim about the approximate uniformizer.

## Variation and an independent real-mesh consistency check

For one physical variation write $\beta(v)=\omega(\dot N,dN(v))$. Differentiating the pullback of the closed area form gives $d\beta$; integration by parts on the whole closed sphere gives
$$
 \dot C_{\ell m}=\int_M dY_{\ell m}(U)\,\dot U\,N^*d\omega
               -\int_M d(Y_{\ell m}\circ U)\wedge\beta .
$$
The second term uses the first derivative of the physical variation through $\dot N$, with no second derivative of the trial field. The first term is paired with the same two global Poisson equations as the area-moment adjoint. Under a conformal variation $\delta g=\phi g$ the gauge stays fixed and $\delta C_{\ell m}=\lambda_\ell\int\phi Y_{\ell m}\,d\sigma/2$. These formulas keep the sign of the physical Gaussian curvature measure, including on the negative-curvature part of the carrier.

On actual material triangulations it is possible to compare the two sides from different fields. Signed spherical triangle areas of the three physical unit normals approximate the true signed Gauss image. On each positively oriented target triangle with nodal unit vectors $q_i$ and physical triangle area $A$, normalize $v=\sum b_iq_i$ in barycentric coordinates. The physical-to-round area ratio of this actual discrete map is exactly $2A|v|^3/|\det(q_0,q_1,q_2)|$. Integrate its logarithm times each spherical harmonic in the target measure. These two prices require independent refinement: agreement at finitely many degrees does not certify conformality, a valid global chart or the unresolved smooth curvature integrals. The smooth theorem only applies to the registered conformal map of the actual carrier.
