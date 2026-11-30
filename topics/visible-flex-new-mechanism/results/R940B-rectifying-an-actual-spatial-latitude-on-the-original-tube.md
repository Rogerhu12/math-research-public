# R940B. Rectifying an actual spatial latitude on the original mildly nonflat tube

The original B target on the tube is $m(t)^2dt^2+D(t)^2dp^2$, where $D(t)=2.37-\sin^4(\pi t/6.5)/512$. Here $m$ is the original positive radial speed, including the prescribed bend-clock contribution. This construction changes the physical immersion on the free tube. Both end caps and collars, the phase action, the held set, and the target on the entire shell are prescribed as before. The material proposal of run 46473206444 has no role in the following formulas.

## A spatial donor circle and its true radial speed

Let $t_*$ be an interior material radius and $a=D(t_*)$. Smooth a closed measured physical latitude, translate its mean to $c$, and rescale it about $c$ to length $2\pi a$. Write the resulting $C^5$ regular curve as $\gamma(u)$, with positive curvature, arc length $\ell(u)$, unit tangent $T$, binormal $B$, physical curvature $\kappa$, torsion $\tau_c$, and $q=\tau_c/\kappa$. Retain the orientation of the old material angle. For any $(v,p)$ such that $\ell'(u)+v q'(u)>0$ throughout the circle, solve the lifted equation

$$
\ell(u)+v q(u)=ap.
$$

The strict inequality and degree one give a unique increasing angular inverse, including at the angular seam. The rectifying position and its orthogonal coordinate derivatives are

$$
\Gamma(v,p)=\gamma(u)+v(B(u)+q(u)T(u)),\qquad
\Gamma_p=aT,\qquad \Gamma_v=B.
$$

These identities are the arc-length form of the Frenet calculation in [R9](R9-rectifying-flat-core.md). They use the physical derivatives of the donor. Curves with vanishing curvature or an unresolved increasing inverse require another donor or a smaller strip.

There are two choices on the uncut core. First take $Y=\Gamma(v(t),p)$ with $v(t_*)=0$ and $v'=\epsilon m$, where $\epsilon\in\{-1,1\}$ selects the radial orientation. Then its normalized Gram error at every point is exactly $|a^2/D(t)^2-1|$. This bound can be evaluated without any derivative of the donor or comparison with an area-averaged metric.

Alternatively put $d(t)=D(t)/a$, define $v'=\epsilon m/d$, and set

$$
Y=c+d(\Gamma-c),\qquad e=\frac{d'}{m}(\Gamma-c).
$$

In the original orthonormal material frame its two derivative vectors are $\epsilon B+e$ and $T$. In particular $G=D(t)^2$, $F/(mD)=e\cdot T$, and $E/m^2=1+2\epsilon B\cdot e+|e|^2$. Writing the derivative matrix as an isometry plus a rank-one correction proves the pointwise operator estimate

$$
\left\|g^{-1/2}(Y^*e_{\rm Eucl}-g)g^{-1/2}\right\|_{\rm op}\le 2|e|+|e|^2.
$$

A usable upper bound for $|e|$ is $|d'|(\max|\gamma-c|+|v|\max\sqrt{1+q^2})/m$. The bound holds on the strip where the lifted inverse exists and the radial law is imposed. Far-point thickness and the strain of the joining regions require their own estimates. If $D$ is constant, the construction on that core is an exact isometry. The prescribed $D$ on the B tube varies.

## Matching the original physical two-jets

Choose a closed interval about $t_*$ disjoint from the two hard collars. Replace $v$ outside an inner strip by a $C^2$ saturated coordinate, equal to the original $v$ near zero, whose full range lies strictly in the positive-lift interval. Use a $C^2$ weight $w(t)$ which is one near $t_*$ and zero outside the chosen interval. Its first two derivatives vanish at both ends of the transition. The actual replacement is

$$
X_{\rm new}=X+w(Y-X).
$$

If $Z=Y-X$, the full position correction has six entries $wZ$, $wZ_t+w'Z$, $wZ_p$, $wZ_{tt}+2w'Z_t+w''Z$, $wZ_{tp}+w'Z_p$, and $wZ_{pp}$. Hence the old position and both derivative orders agree at the outer edges. A finite combination of such corrections also joins through order two. Point metrics, both principal curvatures and signed normal balls in the transition must use these complete derivatives. Immersion there is a further requirement.

For the public finite construction, the actual seven-update B donor is sampled at the three material radii $1.625$, $3.75$ and $4.7734375$. A finite Fourier fit provides the donor position derivatives through order five. Positive-speed and positive-curvature sample checks precede construction of periodic quintic Hermite tables for $\gamma$, $B+qT$, $q$, and the lifted arc clock. The finite Hermite inverse uses a lower bound for its full derivative from the Bernstein coefficient arrays. Its implicit first and second derivatives are taken from the same clock used to solve for $u$. The compact sewing formulas then differentiate a single finite position. The continuous rectifying identities above concern the exact donor and exact clock. The finite implementation recomputes all three Gram components on the shell, including the donor core. It does not assume that separate polynomial tables preserve all the Frenet identities.

## Preserving the observed macroscopic movement

The preceding eight B7 spatial/material trials lowered their finite metric maxima and lost directed macroscopic separation. The new spatial model varies a finite collection of whole rectifying sleeves. For a current material witness $P$, a fixed support direction $a$, an opposite-phase target $QX$ and diameter pair $(X_i,X_j)$, the supporting-plane margin is

$$
a\cdot(P-QX)-0.3D_{ij},\qquad D_{ij}=|X_i-X_j|.
$$

Here $Q$ is the appropriate half-turn on the moving part and the identity on the held part. For a current inward center $Q(X-\tau n)$ with $\tau=0.1D$, the derivative of its distance from $P$, less $0.4D$, on an active diameter pair is

$$
e\cdot[\delta P-Q\delta X+\tau Q\delta n]+(0.1 e\cdot Qn-0.4)\,\delta D_{ij},\qquad
e=\frac{P-Q(X-\tau n)}{|P-Q(X-\tau n)|}.
$$

The unit normal derivative is obtained by differentiating and normalizing the two actual material derivatives in the cross product. Two observed support directions, their opposite-phase target and inner-center partners, and several current long diameter pairs enter the finite spatial step. Targets or diameters can switch after the step. Each tested full-shell candidate consequently recomputes its diameter, support witness, all-angle signed distances in both orders, principal curvatures and its three metric components. These finite trials do not certify the transitions, whole reach, or convergence on the fixed metric.
