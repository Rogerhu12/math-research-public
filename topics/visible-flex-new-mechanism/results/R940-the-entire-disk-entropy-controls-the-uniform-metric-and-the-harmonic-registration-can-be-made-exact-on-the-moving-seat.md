# The entire disk entropy controls the uniform metric, and harmonic registration can be made exact on the moving seat

The registered material trace on the common waist is $e^{2\pi i s/P}$, where $s$ is arclength, $P$ is its period, and each hemisphere has its inward radial convention. The complete physical hemispheres can have different radial area profiles. Their metrics agree on the full original shoulder and moving seat. This result supplies a sufficient, quantitative route from two whole-disk computations to a uniform bound on the tensor and an exact material registration on the seat.

## The two scalar errors

On one true smooth physical disk $(D,h)$ let $U$ be the harmonic extension of that trace onto the unit disk $\mathbb D$. Assume it is an orientation-preserving diffeomorphism with nonsingular derivative up to the boundary. Let $G=(U^{-1})^*h$, let $\lambda_+\geq\lambda_->0$ be its two Euclidean eigenvalues and put
$$
 \rho=\sqrt{\det G},\qquad
 \ell=\tfrac12\log(\lambda_+/\lambda_-),\qquad
 \bar\rho(r)=(2\pi)^{-1}\int_0^{2\pi}\rho(re^{i\theta})\,d\theta .
$$
Here $U_\#dA_h=\rho\,dx\,dy$. With $E=\tfrac12\int_D |dU|_h^2\,dA_h$, the two full-disk integrals are
$$
 e=E-\pi=\int_{\mathbb D}(\cosh\ell-1)\,dx\,dy,\qquad
 k=\int_{\mathbb D}\rho\log(\rho/\bar\rho)\,dx\,dy .
$$
The first formula follows by writing the energy in the image coordinates of $U$. The second quantity is nonnegative because $\rho$ and $\bar\rho$ have the same angular average. In particular
$$
 \|\ell\|_2^2\leq2e,\qquad
 \|\rho-\bar\rho\|_2^2\leq 2M k
 \quad\text{if }0<m\leq \rho\leq M .
$$
For the second inequality apply Taylor's formula to $x\log x$ on $[m,M]$, subtract its tangent at $\bar\rho(r)$ and integrate. The linear term integrates to zero at each radius, and the second derivative is at least $1/M$. Thus $\|\log(\rho/\bar\rho)\|_2^2\leq2M k/m^2$.

For a scalar $f$ of Hölder exponent $\alpha\in(0,1]$ with seminorm $L$, every $0<a\leq1$ gives the explicit bound
$$
 \|f\|_\infty\leq L a^\alpha+\frac{2}{\sqrt\pi\, a}\|f\|_2 .
$$
For each center $z$ the intersection $B_a(z)\cap\mathbb D$ contains the disk of radius $a/2$ with center $(1-a/2)z$. Averaging on this smaller disk proves the estimate up to the physical boundary. Angular averaging preserves the Hölder bound of $\rho$ when two nearby radii are compared on the same ray. Thus $[\log(\rho/\bar\rho)]_\alpha\leq 2[\rho]_\alpha/m$. The logarithmic error of the radial metric $\bar\rho(|z|)I$ is exactly
$$
 \sup_{z\in\mathbb D}\max_\pm |\log(\lambda_\pm/\bar\rho)|
 =\sup_{z\in\mathbb D}\left(|\log(\rho/\bar\rho)|+\ell\right).
$$
In particular with uniform positive $m$, finite $M$, and uniform Hölder bounds on $\rho,\ell$, small values of the two nonnegative scalars control this supremum with the displayed constants. One may optimize $a$ in each bound separately. No angular truncation is involved. Zero $e,k$ imply $G=\bar\rho I$ for each smooth disk without imposing uniform family estimates.

For a differentiable shape variation define $\mu=U_\#dA_h$. For smooth $\rho>0$ the exact first variation of $k$ is $\int\Phi\,d\dot\mu$, with $\Phi(z)=\log(\rho/\bar\rho)$. This follows either by differentiating the two terms $\int \rho\log\rho-\bar\rho\log\bar\rho$, or by disintegrating on circles. Thus the complete pressure calculation in [the two-adjoint shape formula](R940-two-global-adjoint-potentials-give-the-full-physical-shape-pressure-and-a-zero-defect-stationarity-criterion.md) extends to this objective with this potential and its physical pullback. Its normalization is the chosen fixed area scale. This potential directly penalizes density variation at every frequency. The analyticity argument for the positive-weight moment kernel in the separate stationarity theorem uses that specific kernel.

## Exact registration on a genuine open seat

Assume the complete hemisphere has the prescribed collar $dv^2+J(v)^2 ds^2$, $J>0$. Set $y=\int_0^v J(t)^{-1}\,dt$, $\sigma=2\pi/P$, and use a fixed full collar $0\leq y\leq L$. The natural conformal coordinate is $U_0(s,y)=e^{i\sigma s-\sigma y}$. The material trace agrees exactly, and $f=U-U_0$ is componentwise harmonic on this flat conformal cylinder, with zero boundary values at $y=0$. Write
$$
 f(s,y)=a_0 y+\sum_{n\ne0} a_n\sinh(k_n y)e^{in\sigma s},
 \qquad k_n=|n|\sigma .
$$
Each complex coefficient at the upper boundary has absolute value at most two by the maximum principle for $U$ and $|U_0|\leq1$. The global identity $E-\pi=2\int|\bar\partial U|^2$ here uses $\bar\partial=(\partial_s+i\partial_y)/2$ in the collar and conformal source charts elsewhere. On the $n$th term the magnitude of its coefficient after $\bar\partial$ is $k_n|a_n|\exp(\operatorname{sign}(n)k_n y)/2$. Parseval therefore gives
$$
 |a_0|\leq\sqrt{2e/(P L)},\qquad
 |a_n|\leq\min\left\{\frac{2}{\sinh(k_n L)},\
 \frac{2\sqrt e}{\sqrt{P k_n(1-e^{-2k_n L})}}\right\}.
$$
For $y\leq L'<L$, a mixed derivative of order $b$ of the nonconstant modes is bounded by the sum over $n\ne0$ of that minimum times $k_n^b\cosh(k_n L')$. The zeroth mode has the elementary bounds $L'|a_0|$ and $|a_0|$ for orders zero and one. These sums admit geometric tail estimates for every fixed $b$. Choosing finitely many initial modes and then bounding the tail proves convergence to zero as $e\to0$. A fixed margin $L-L'>0$ matters for this conclusion. The bound applies to both hemispheres separately. The trace alone would provide no uniform continuation estimate at $y=L$.

Choose $L_{\rm seat}<L_1<L_2<L$ with the complete moving panel support and an open rigid attachment collar in $[0,L_1)$. Choose a fixed smooth $\chi(y)$ equal to zero through $L_1$ and one from $L_2$ onward. Replace $U$ on this part of the disk by $U^\sharp=U_0+\chi f$ and take the old $U$ beyond it. For small $e$, the full differential is nonsingular and positively oriented on $[0,L_2]$ by the explicit $C^1$ bound and $\min|dU_0|>0$ there. Convexity of the unit disk places every interior image point in the interior. Its boundary degree is one, so the resulting map is a diffeomorphism. It equals $U_0$ with all derivatives on the moving seat. If a different charge of regularity is desired at the physical pole, this change is supported away from the pole.

On the changed collar $h$ is the exact prescribed tensor and the two maps are close in $C^1$ by the stated estimate. Elsewhere the map is unchanged. Consequently $G^\sharp$ differs uniformly from a radial tensor whenever the displayed uniform discrepancy for $G$ tends to zero under the uniform bounds above. More explicitly, compare $G^\sharp$ to the old $\bar\rho$ at the changed image point using the positive Jacobian lower bound for $U_0$, the $C^1$ error, and $[\bar\rho]_\alpha$ to move the evaluation point. The new angular mean $\bar\rho^\sharp$ changes the bound by a quantity tending to zero and equals exactly $J(v)^2/(\sigma^2 r^2)$ on the concentric seat annulus. On its common waist both halves use the same exact metric and open coordinate convention. The two radial metrics define one smooth radial sphere metric for smooth disk data.

## What a frozen metric certificate would require

For a varying sequence of physical carriers, a uniform Hölder modulus and positive upper and lower density bounds give a uniformly convergent subsequence of the radial means on both disks. The metrics agree with the exact true seat formula near their common seam. To obtain a smooth frozen material metric one must either specify a single smooth radial profile and bound all new registered metrics against it, or prove adequate regularity of the limiting radial profile. To obtain an exact $C^2$ embedding one must additionally prove the requisite convergence or a regularity theorem for the physical maps. The $C^2$ compactness or mean-curvature estimates in the separate compactness results give possible sufficient hypotheses. A finite residual, an $L^2$ energy convergence without uniform metric control, and a merely $C^{1,1}$ limiting carrier each leave a different part of this program open. The saved four-step surface provides a discrete pressure and a finite geometric acceptance test. It supplies no certified continuum values of $e,k,[\rho]_\alpha,[\ell]_\alpha$.

If the physical disks are already genuine $C^2$ immersions, an exact common density also allows a direct regularity upgrade for the material identification. Assume the harmonic registrations and their inverses are locally $W^{2,p}$, $p>2$, and are nonsingular up to the relevant boundary. The composition $\varphi_t=U_t^{-1}U_0$ is then a $W^{2,p}$ isometry between the physical $C^1$ metrics $h_0,h_t$. Differentiating the exact metric identity weakly and using symmetry of second derivatives gives
$$
 \partial_{ij}\varphi_t^a
 =\Gamma(h_0)^k_{ij}\,\partial_k\varphi_t^a
  -\Gamma(h_t)^a_{bc}(\varphi_t)\,\partial_i\varphi_t^b\,\partial_j\varphi_t^c .
$$
The right side is continuous, so $\varphi_t$ is $C^2$. If the physical immersions vary continuously in $C^2$ and these identifications vary continuously in $C^1$, the same formula gives their continuity in $C^2$ in the material charts. In the static circle-invariant case the same argument applies to $U^{-1}R_tU$, where $R_t$ rotates the target disk. Thus the exact physical starting metric can itself serve as the common metric, even if the intermediate area profile was first recovered at lower regularity. This argument requires actual $C^2$ physical embeddings and does not upgrade merely $C^{1,1}$ ones.

In the exact radial sphere case there is a further regularity conclusion in the canonical disk chart itself. Let $\rho$ be the exact positive radial density of a $C^2$ physical immersion, initially in $W^{1,p}$ with $p>2$ after a $W^{2,p}$ conformal reparametrization. The weak Gauss equation reads $-\Delta\log\rho=2(K\circ U^{-1})\rho$. It follows, for example, by taking the oriented $W^{1,p}$ orthonormal frame made from the physical conformal derivatives divided by $\sqrt\rho$; its scalar connection is the rotated derivative of $\log\sqrt\rho$, and the normal part of its distributional curvature is the determinant of the second form. The products are locally integrable and mixed distributional derivatives commute. The right side is continuous because the original immersion is $C^2$, and it is radial because its distribution is radial. Writing the regular solution at the origin gives
$$
 (\log\rho)'(r)=-\frac{2}{r}\int_0^r t\,K(t)\rho(t)\,dt .
$$
It follows that $\log\rho$ is actually $C^2$ in the two-dimensional polar chart, with $(\log\rho)''(0)=-K(0)\rho(0)$. Away from the origin the same conclusion follows from the ordinary radial equation directly. The exact canonical radial metric is therefore $C^2$ on both disk charts and matches smoothly to the known waist metric on its open annulus. Applying the Christoffel formula with this target shows $U^{-1}$ is $C^2$ as well. This is special to an exactly radial metric; a general merely continuous right-hand side for a planar Poisson equation would not give this $C^2$ conclusion.

## Qualitative uniformity from physical thickness

For the class of genuine spheres with a fixed positive lower reach, a fixed enclosing ball and a fixed embedded open waist collar, the Hölder and inverse bounds used above also have a qualitative compactness explanation. Use the finite tangent-plane graph covering and stable disk identifications in [the whole-carrier compactness proof](R940-a-minimizer-of-the-two-disk-symmetry-defect-exists-among-thick-spheres-with-a-geometric-mean-curvature-budget.md). On smaller fixed Euclidean subcharts the graphs have uniformly Lipschitz first derivatives; $I+Df^T Df$ is uniformly elliptic and uniformly Lipschitz. One can use these local graph pieces directly, avoiding differentiation of the global nearest-point identifications a second time. The harmonic functions take values in the closed unit disk. Interior $W^{2,p}$ estimates on smaller graph pieces, for any finite $p$, and the fixed boundary collar give uniform local $C^{1,\alpha}$ bounds. For example difference quotients give $W^{2,2}$, hence all finite $L^p$ bounds on first derivatives in dimension two, and the uniformly Lipschitz coefficients in nondivergence form give $W^{2,p}$ on a further smaller piece. Extract a subsequence of the graphs and harmonic functions in $C^{1,\alpha}$ for a smaller $\alpha$. Their living overlap and boundary identifications give the unique registered harmonic map of the limiting disk.

The limiting Lipschitz metric admits nonsingular $C^{1,\alpha}$ isothermal charts. In these charts the convex-target harmonic disk theorem and Lewy's theorem give positive Jacobian in the interior. At the waist the prescribed tangential derivative is nonzero and the Hopf boundary lemma for $|U|^2$ gives nonzero outward radial derivative. Thus the inverse derivative is bounded on the compact limit. A contrary sequence of stations with a degenerating inverse would have a subsequential chart limit contradicting one of these two facts. The finite covering, uniform local Hölder bounds and stable inverse charts now yield positive lower and finite upper density bounds and Hölder bounds for $\rho$ and $\ell$ in the registered disks. One can also formulate this conclusion for any family with these explicit graph-compactness and collar hypotheses. These compactness constants need quantitative enclosures for a finite computation. They allow true $e,k\to0$ to imply registered uniform tensor convergence before any $C^2$ regularity claim for the physical limiting surface. They do not supply that last extrinsic regularity.
