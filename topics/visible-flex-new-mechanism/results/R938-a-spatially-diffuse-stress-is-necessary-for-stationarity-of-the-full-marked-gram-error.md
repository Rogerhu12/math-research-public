# A spatially diffuse stress is necessary for stationarity of the full marked Gram error

Let $M$ be a compact smooth surface without boundary, $g$ a fixed $C^1$ material metric, and $X_t$ a family of regular $C^2$ positions on $M$, $0\le t\le1$. Assume that the spatial derivatives through order two vary continuously with $(p,t)$. Write $h_t=X_t^*e$ and
\[
 \eta=\max_{t,p,\ |v|_g=1}|h_t(v,v)-1|>0 .
\]
Here an undeformed phase may be kept fixed provided that its Gram error is strictly less than $\eta$. The same statement holds for a closed set of such phases. Choose in advance any finite set $P\subset M$ to be fixed pointwise by every material coordinate change. One may include every positive-mass material label in a strict two-handed displacement certificate.

If, at every unfrozen time, the set of material points attaining the global value $\eta$ is at most countable, there exists an arbitrarily small smooth family of orientation-preserving material diffeomorphisms $\Phi_t$, fixing $P$ and equal to the identity at the frozen phases, such that
\[
 \max_{t,p,\ |v|_g=1}|(\Phi_t^*h_t)(v,v)-1|<\eta .
\]
Thus a maximizer that moves continuously through time can admit one single uniform improvement. More generally, failure of such a descent produces a positive equilibrium measure on the active signed unit tangent directions. At almost every time for its time marginal, its spatial marginal has no atoms. The target $g$ is fixed. All the unlabelled images, their reach, both endpoint diameters and their rigid Hausdorff distance are preserved. Any lower bound for the material displacement using only $P$ is preserved as well.

## The first variation and its active set

Use a smooth family of tangent vector fields $V_t$ vanishing at $P$ and supported away from the frozen phases. Let $\Phi_t^\epsilon$ be its time-$\epsilon$ spatial flow, with $t$ serving as an external material phase. Such tests also exist at $t=0,1$ when that endpoint is free. In local coordinates the first variation is
\[
 L_t(V;v)=V^k\partial_k h_{ij}\,v^iv^j+2h_{kj}(\partial_iV^k)v^iv^j .
\]
Both terms are required off a center. This is the Lie derivative of the actual first form of the composed position. On the compact unit tangent bundle times the phase interval, the expansion in $\epsilon$ has a uniform $o(\epsilon)$ remainder, by the stated continuity and the differentiable flow.

Let $K$ be the compact set of $(t,p,v,\sigma)$ with $|v|_g=1$, $\sigma\in\{-1,1\}$ and $\sigma(h_t(v,v)-1)=\eta$. A test with $\sigma L_t(V;v)<0$ throughout $K$ gives the asserted strict improvement. Indeed, compactness makes the upper bound strictly negative on an open neighborhood of $K$. On the compact complement of that neighborhood the original signed value is bounded strictly below $\eta$. The uniform first variation gives a single positive interval of step sizes that works on both sets. This uses a maximum over all tangent directions and both signs, including repeated eigenvalues.

If there is no such test, restrict all signed first variations to $K$ as elements of $C(K)$. Their real linear space is disjoint from the open cone of strictly negative functions. Separation by a continuous linear functional gives a nonzero nonnegative functional annihilating that linear space: opposite tests give annihilation, and strictly negative functions together with their uniform limits give positivity after orienting the functional. Normalize its value on $1$ to one. The representation theorem gives a Borel probability $\mu$ on $K$ satisfying
\[
 \int_K \sigma L_t(V;v)\,d\mu=0
\]
for all admissible tests. No stationarity of the full spatial immersion under changes of image is assumed here.

## A point cannot carry the spatial load

Disintegrate $\mu$ over its phase marginal. All spaces are compact metrizable, so the conditional probabilities $\mu_t$ exist and are carried by the active fiber for almost every $t$. There is no mass on the frozen phase set. For a fixed smooth spatial field $V$ vanishing at $P$, test with $\xi(t)V$, where $\xi$ is an arbitrary smooth scalar supported away from the frozen phases. The first variation contains no derivative of $\xi$, so $\int\sigma L_t(V;v)\,d\mu_t=0$ for almost every $t$. Take a countable $C^1$-dense set of fields in the space of smooth admissible spatial fields with its $C^1$ norm. By continuity of the integral and passage to one common full-measure set, this identity holds there for every such field.

Fix one such $t$, and suppose its material marginal charges $p$ with mass $m>0$. In a chart centered at $p$ set
\[
 A=\tfrac12 h_t(p)^{-1}\big(g(p)-h_t(p)\big).
\]
Choose a smooth cutoff equal to one near zero and zero off the unit ball. Multiply $A(z-z_p)$ by this cutoff at radius $r$ and extend by zero. The resulting field $V_r$ fixes $p$ and has differential $A$ there. For sufficiently small $r$ the support avoids $P\setminus\{p\}$; this also works when $p$ is itself one of the fixed marks. The $C^0$ size is $O(r)$ and the first derivative is bounded independently of $r$. All other material contributions are therefore bounded by a constant times the mass in the punctured radius-$r$ ball, which tends to zero. At the fiber above $p$, $V_r(p)=0$ and
\[
 L_t(V_r;v)=v^T(A^Th_t+h_tA)v=1-h_t(v,v).
\]
Every active signed direction there gives $-\eta$. The integral tends to $-m\eta$, contradicting equilibrium. Hence the spatial marginal of $\mu_t$ is diffuse. A probability carried by a countable set has an atom. This proves the theorem, including the case of countably many active material points at each phase.

## A finite positive coordinate change for the attained tangent frame

The existing [positive local material surgery](../scripts/r935_positive_local_material_surgery_at_observed_metric_peaks.py) gives compact positive maps of a two-dimensional material chart, both spatial jets and a center correction of its relative spectrum. The following rank-one version is convenient on a true face of the implicit rounded strong material. It has explicit amplitude and support. Within coordinates $z$ take vectors $u$, covectors $\ell,b$ with $\ell(u)=1$, $b(u)=0$, $b\ne0$, and fix $a,c>0$. Put $s=\ell(z-z_0)/a$, $w=b(z-z_0)/c$, $f(s)=s(1-s^2)_+^4$, $\nu(w)=(1-w^2)_+^4$, and
\[
 \Phi(z)=z+\alpha a f(s)\nu(w)u .
\]
Choose the closed support parallelogram in the interior of the actual chart and disjoint from any protected mark other than its center. Then $w$ is unchanged and the derivative in the longitudinal coordinate is $1+\alpha f'(s)\nu(w)$. On its support $f'=(1-s^2)^3(1-9s^2)$, with minimum $-16/27$ and maximum $1$. Thus $-1<\alpha<27/16$ gives a positive diffeomorphism, equal through its second jet to the identity off the support. Global injectivity follows by the strictly increasing map of each complete $s$-line, fixed outside a compact interval. Extension by the identity across the face seams gives a single global material map. Smooth variation of $\alpha$ with time, with the same strict inequalities, preserves these properties.

At the center the differential is $I+\alpha u\ell$. Choose $u$ as a $g$-unit generalized eigenvector of $h$ relative to $g$, and $\ell=g(u,\cdot)$. The two relative eigenvalues there change from $(\lambda,\lambda_\perp)$ to $((1+\alpha)^2\lambda,\lambda_\perp)$. The identical-center map in the other eigenvector may be composed when both directions need correction. In the selected strong metric the previous physical initial endpoint had the observed frame eigenvalues about $.363213$ and $.95158$ at face label $(2,-1,-.138946127946128,.16)$. Its first point target $\alpha=1/\sqrt{\lambda}-1$ is inside the stated positive interval. This statement concerns that measured frame. The transition annulus, other times, and the material locations of ordered contact partners are part of the subsequent full-field comparison. The data have not established that the continuum contact set in this example is countable. The qualitative descent theorem does not supply a numerical decrease for that candidate.

An ensuing spatial displacement of the actual image requires new curvature and ordered-ball estimates. When only material registration changes, the geometric image distance stays exactly the same. A saved lower bound for the material displacement survives because the original witness positions are unchanged at the corresponding endpoint labels; a new material alignment by itself need not preserve an arbitrary lower bound that used other labels.
