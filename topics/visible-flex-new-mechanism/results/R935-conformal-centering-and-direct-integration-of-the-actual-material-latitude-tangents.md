# A prescribed material speed on the actual closed bicycle latitudes

The two sources are the returned finite twofold and noncircular threefold bodies of [the bicycle continuation](R935-closed-forward-and-backward-bicycle-transforms-of-the-two-actual-latitude-families.md). Each body is a finite angular Fourier position $X(\theta,p,t)$. Its carrier $X^\circ$ is the complete bearing and pose field before the compact Cartesian columns. The carrier has $X^\circ_p=D(\theta)U$, where $D=\ell\sin\theta\sqrt{b+(1-b)\cos^2\theta}>0$ off the poles, $|U|=1$, and $\int U\,dp=0$. Angular differentiation here uses radians. Both source descriptors have $g_{pp}=D^2$, including the noncircular middle. The other two tensor components come from the appropriate previously frozen descriptor. The two metrics and four independent histories are kept separate.

## Centering a continuum of spatial directions

For a regular angle-analytic closed latitude whose original unit tangent is $T$, one can prescribe any positive material speed $v(p)$ provided the pushforward of $v\,dp/\int v\,dp$ by $T$ assigns strictly less than half its mass to every single direction. We use the classical conformal barycenter of this measure. If $\mu$ is stable in the stated sense, there is a unique $a$ in the open unit ball such that
$$
\int M_a(T)\,d\mu=0,\qquad
 M_a(u)=\frac{(1-|a|^2)(u-a)}{|u-a|^2}-a .
$$
This is the zero of the hyperbolic gradient of the Busemann potential $\int\log(|u-a|^2/(1-|a|^2))\,d\mu(u)$. The Hessian in a hyperbolic unit frame is a positive multiple of the integral of $I-e\otimes e$ over the corresponding visual directions. At a stable measure it is positive definite. Existence, uniqueness and stability are given by Cantarella and Schumacher, [Computing the conformal barycenter, §5.1](https://arxiv.org/pdf/2004.03958). The implicit function theorem gives the same radial and temporal differentiability as the integrated data. On a compact parameter set of stable measures with these smooth data the root stays in a compact subball. At an atom of mass at least one half that theorem gives no such unique root.

For the actual parent we use a variant defined even without a whole-body immersion certificate for the added Cartesian columns. For any angle-analytic field $A$ put
$$
 T=\frac{U+P_{U^\perp}A}{|U+P_{U^\perp}A|}.
$$
Its denominator is at least one. The continuous function $T\cdot U$ is positive. If $T$ were constant, integration against $dp$ would contradict $\int U=0$. An analytic nonconstant map on the circle takes any specified value on a set of zero length. Every circle measure above is therefore atomless. This argument applies separately at every interior latitude and load of the two bodies, including nonplanar latitudes. Take $A$ to be the discrepancy $(X_p-X^\circ_p)/D$ plus time-dependent angular and radial fields, and take $v=D$. With $\mathcal{I}$ the zero-mean periodic primitive, the actual spatial construction
$$
 Y=\overline X+d+\mathcal I[D\,R\,M_a(T)]
$$
has $Y_p=D R M_a(T)$ for any latitude rotation $R(\theta,t)\in SO(3)$ and centroid change $d(\theta,t)$. Consequently $G_Y=D^2$ on that entire strictly positive-speed annulus. $E_Y$ and $F_Y$ involve derivatives of the same reconstructed field with respect to $\theta$. All terms depending on $a$ enter those derivatives. If instead one starts with a regular given $X_p/|X_p|$ and uses $v=(1-\chi)|X_p|+\chi D$, this formula gives $G_Y=v^2$ when its measure satisfies the displayed stability condition.

At fixed meridional and time parameters, each finite Rodrigues stage of the carrier is polynomial in finitely many sines and cosines of the material angle. Its final pose is constant in that angle. The old compact Cartesian columns multiply finite Fourier sums by radial gates. The new angular steering uses only the radial direction $(\cos p,\sin p,0)$, the vertical direction, and $\cos(mp),\sin(mp)$ with radial coefficients. These facts ensure the angular analyticity used in the atom argument even on a meridional seam. The original $X$ and carrier agree on both open polar neighborhoods. All new angular, pose and centroid modifications vanish there. The original zero mean fixes $a=0$, so both complete polar charts and their six spatial traces extend unchanged. On the complementary annulus the parent is a finite Fourier series in $p$ with twice continuously differentiable meridional coefficients, including across the compact-column seams. In particular $X_{p\theta\theta}$ is the angular derivative of those same continuous second radial traces. This justifies twice differentiating the primitive and the balance equation without a third radial derivative. The new forcing and center increments start at $t^2$, and the saved compact increments have zero constant and first time coefficient. The middle and first spatial velocity thus agree with the corresponding real parent. This preserves exactly the partial image conclusion recorded for that parent. At a nonzero parameter the two legs both use the same new spatial function at their original related labels. Endpoint registration uses both orthogonal components.

## A finite physical position with no radial refit

The numerical entity is specified here independently of a root-finder stopping decision. Take one fixed odd $N$ with $N>2K$ for every Fourier degree of the old position and carrier. At the actual material nodes $p_j=2\pi j/N$, start with the $T_j$ above. For a fixed number of steps replace all $T_j$ by $M_{\overline T/2}(T_j)$, where $\overline T=N^{-1}\sum T_j$. Each update maps the unit sphere into itself and its denominator is at least $1/4$. The finite procedure thus exists for every parameter, independently of discrete concentration or convergence to the continuum root. In general the product of boosts may include a common rotation. Every such rotation simply rotates the centered tangent family. We do not equate a fixed iteration count to an exact evaluation of the unique unrotated continuum center.

After a final latitude rotation put $V_j=D R T_j-X_p(p_j)$, and $\widetilde V_j=V_j-N^{-1}\sum V_i$. Let $\widehat V_k$ denote the $N$-point Fourier coefficients of $\widetilde V$. The actual finite position is
$$
X_{\rm new}=X+h g\left[d+
 \sum_{0<|k|\le(N-1)/2}\frac{\widehat V_k}{ik}e^{ikp}\right],\qquad 0\le h\le1 .
$$
It is exactly closed and analytic in the original material angle. All radial jets of the node tangents, boosts, radial gain and Fourier primitive are obtained by differentiating these same finite operations twice. This applies at arbitrary radial labels during both fitting and independent replay. There is no radial interpolation of the resulting ring family. On a polar open neighborhood all node tangents before and after the boosts are exactly $U_j$. Odd-grid exactness of the old series makes their discrete mean zero. The added primitive and centroid are identically zero there. The implementation writes that analytic zero directly. It also reuses the middle identity.

At $h=g=1$, the norm defect of the actual velocity relative to $D$ at the $N$ nodes is at most $|\overline T|$, using the final mean before subtraction. Between nodes the squared relative speed defect is an explicit real trigonometric polynomial of degree at most $N-1$. Its Fourier coefficient absolute sum bounds its maximum absolute value on the entire latitude. The independent replay obtains those coefficients on $2N-1$ angles, reporting both the nodal maximum and the floating coefficient sum at every recorded radial and temporal label. The zero-mode subtraction and the interpolation of a non-polynomial normalized velocity can therefore leave actual between-node speed errors even after accurately balancing the nodes. The finite replays also measure the full physical spectral Gram error, curvature, both signs of the ordered normal balls, the closest distinct sampled labels and the two labeled registration parities. The finite physical construction and the exact continuum normalization have separate claims.

## Absolute displacement, whole initial diameter and true labeled chords

Let $M^2=c(|d|^2+N^{-1}\sum_j|\widetilde V_j|^2)$ with $c$ equal to the stored binary value of $4.3$. Parseval and Cauchy–Schwarz give
$$
 \sup_p\left|d+\sum_{k\ne0}\widehat V_k e^{ikp}/(ik)\right|
 \le\sqrt{1+\pi^2/3}\,
       \sqrt{|d|^2+N^{-1}\sum_j|\widetilde V_j|^2}\le M.
$$
For budget $e>0$ use $g=(1+(M^2/e^2)^4)^{-1/8}$. This is smooth even at $M=0$ and obeys $gM\le e$. The new complete initial diameter is at most $D_{\rm old}+2he$ using the old whole-diameter upper bound. Both conjugate end clouds move by at most $he$ at each material point, so their rigid-aligned discrepancy drops by at most $2he$. For the uncapped choice $g=1$, the nonconstant term of the new centered target primitive has norm at most $2D(\theta)$ by the same Fourier estimate and $|T_j|=1$. The old centroid lies in the convex hull of the old image. Thus $\operatorname{diam} X_{\rm new}\le D_{\rm old}+2h(d_{\max}+2D_{\max})$ and the point displacement is at most $h(D_{\rm old}+d_{\max}+2D_{\max})$. These coarse transfers are upper bounds on the complete body, independent of sampling.

A separate directed evaluation uses the two indicated rational material labels and the actual finite boosts. At a specified angle $p$ the contribution of node $j$ to the primitive is
$$
\frac2N\sum_{k=1}^{(N-1)/2}\frac{\sin(k(p-p_j))}{k}\,\widetilde V_j .
$$
The initial and turned chord-length intervals give half their certified separation as an additional material lower bound, valid for both orthogonal components. Every new shape receives its own finite diameter, physical readout and whole-diameter upper-bound readout. No whole-time immersion, thickness or target-tolerance conclusion follows from these finite samples.
