# Physical normal deformations on a flat buffer control finite true-waist harmonic moments of a complete cap

**状态：已证明的有限维实体可控性。整体严格几何余量与无穷阶可行族不由此自动产生。**

Use the normalized Green coordinate on the three-mirror sphere of the [whole-circle theorem](three-mirrors-select-the-only-conformal-waist-circle-and-preserve-four-true-material-marks.md). The upper material disk has pole $P$, a flat product collar $(s,v)$ with $0\leq v\leq b$, waist $v=0$, and physical arclength $s\pmod L$. Write $U=\log|z|\leq0$ for its Dirichlet Green potential, normalized to have outward boundary flux $2\pi$; $U=0$ at the waist and $v$ increases into the cap. The probability density for the normalized uniform measure $ds/L$ is
$$
w(s)=-\frac L{2\pi}\partial_v U(s,0)=\frac L{2\pi}\frac{d\theta}{ds}>0,\qquad \int_Cw\,ds/L=1.
$$
Orient $\theta$ to increase with $s$. At the boundary the unit round metric has angular line element $d\theta$, so $w=(L/(2\pi))/\sqrt{\lambda(1,\theta)}$. Consequently $\max w/\min w=\exp(\Omega_C/2)$, where $\Omega_C$ is the angular oscillation of $\log\lambda$ on this true waist.

### A nonsingular pole read and its lower bound

For any continuous $\psi$ on the true waist let $u_\psi$ be the regular Dirichlet harmonic function with boundary values $\psi$. In the unit disk coordinates its value at the center is the angular mean (or use the Green identity as above):
$$
u_\psi(P)=\int_C \psi(s) w(s)\,ds/L.
$$
Thus no evaluation of a derivative of the singular Green function is required to measure a boundary moment. If $\int_C\psi\,ds=0$ and $|\psi|\leq1$, set $a=u_\psi(P)$. Then
$$
 \Omega\ \geq\ \Omega_C\ \geq\ 8\,\operatorname{artanh}(|a|/2).
$$
In fact, for a positive mean-one density with minimum $m$, maximum $M$ and $R=M/m$, convexity and the chord bound on $|w-1|$ give
$\int |w-1|\leq 2(M-1)(1-m)/(M-m)$. At fixed $R$ this expression is maximal for $m=1/\sqrt R$, as follows on writing its half as $(R+1-Rm-1/m)/(R-1)$. The result is $2(\sqrt R-1)/(\sqrt R+1)=2\tanh(\Omega_C/8)$, which bounds $|a|$. The constant-density case follows by continuity. A certified nonzero read on one actual cap excludes the exact full circle on that fixed mirrored sphere with flat waist; the theorem gives an explicit lower bound on the canonical full-phase distortion as well. Finite mesh reads require their own error bounds.

### A positive finite-data upper bound on the whole rim

Fix $s=0$ at the positive $x$ axis. Since the physical mirror symmetries send $s$ to $-s$ and $s+L/2$, the sine and odd Fourier coefficients of $w$ vanish. In complex normalization $\widehat w_n=L^{-1}\int_C w(s)e^{-2\pi ins/L}\,ds$, the even coefficients are real and equal the ordinary harmonic read with $\psi(s)=\cos(2\pi ns/L)$. In particular all $n=2,4,\ldots$ reads vanish if and only if the harmonic angle at the waist is exactly $2\pi s/L$ up to its anchored origin.

The unmeasured tail needs no estimate from the remote cap. Put $c=2\pi/L$, and $v$ distance into the actual product collar. The mean of $U(v,\cdot)$ satisfies the one-dimensional flat Laplace equation with $U(0)=0$ and mean derivative $-c$; hence it equals $-cv$. The function $U(b,\cdot)$ is strictly negative, giving $|\widehat U_n(b)|\leq cb$. Nonzero angular Fourier modes in the cylinder solve $U_n''-(cn)^2U_n=0$ and vanish at $v=0$. Therefore
$$
|\widehat w_n|=\frac{|n|\,|\widehat U_n(b)|}{\sinh(c|n|b)}
 \ \leq\frac{c|n|b}{\sinh(c|n|b)},\qquad n\ne0 .
$$
Taking any known lower bound on the true product half-width is sufficient. For any $N$, combine bounds for the measured even moments with
$$
\|w-1\|_\infty\leq 2\sum_{\substack{2\leq n\leq N\\ n\ {\rm even}}}|\widehat w_n|
 +2\sum_{\substack{n>N\\n\ {\rm even}}}\frac{cnb}{\sinh(cnb)} .
$$
An elementary directed residual bound follows from $1/\sinh x\leq2e^{-x}/(1-e^{-2x_0})$ for $x\geq x_0>0$, followed by a differentiated geometric series. If the right side is $d<1$, then $\Omega_C\leq2\log((1+d)/(1-d))$. This upper bound concerns the entire rim; a nonconstant density at an interior Green latitude can still dominate the whole-sphere error. In particular small boundary moments on their own give no fixed-metric refinement of the full cap. For exact constant boundary flux the cylinder Fourier equations also give $U=-cv$ on the complete protected collar, so in the anchored chart its ordinary phase is the true physical arclength shift there.


### Surjectivity using actual symmetric shapes on an available buffer

Suppose the upper cap has the **physical** product representation
$$
X(s,v)=\gamma(s)+v e_z\qquad (s\pmod L,\ 0<v<b)
$$
with $\gamma$ a regular, unit-speed planar closed curve. Use the outward unit normal and define the sign of $II$ by $\dot g=-2 f\,II$ for the ambient normal variation $f n$. On this product its principal forms in the arclength frame are $g=ds^2+dv^2$ and $II=\kappa(s)\,ds^2$, with signed $\kappa$ for this choice of normal. Take any nonempty available open patch $B$ away from the protected smaller waist collar and away from both ends, on which $\kappa\ne0$. Its two vertical mirror images and all their compositions must also be available. A nonsymmetric choice can be made first and then symmetrized. One can take a still smaller patch in $B$ if needed. The horizontal reflection gives the lower cap from the upper one. Assume a smooth embedded reference here; this finite design argument is independent of the exact low-regularity isometry criterion.

Choose distinct positive even mode numbers $n_1,\ldots,n_m$. While the true waist positions and labels, pole label and three spatial mirrors are fixed as specified, the map from these physical shapes to
$$
\big(u_{\cos(2\pi n_js/L)}(P)\big)_{j=1}^m
$$
is a submersion when restricted to a suitable **finite $m$-parameter** family of smooth actual normal deformations supported on $B$ and its symmetry copies. In particular the attainable moments contain an open neighborhood of the current vector. This does not assume that the unperturbed moments vanish.

For the derivative fix any boundary mode and write $u=u_\psi$. In the fixed material chart let $h=\dot g$. The derivative of the Dirichlet pairing is
$$
\dot{\mathcal A}(u,\phi)=\int\left[\tfrac12\operatorname{tr}_g(h)\,g-h\right](\nabla u,\nabla\phi)\,dA_g .
$$
The gradients here use the initial $g$. For the normal field this equals $2\int f II^\circ(\nabla u,\nabla\phi)dA_g$, where $II^\circ=II-\tfrac12(\operatorname{tr}_gII)g$. The derivative $\dot u$ has zero boundary because the original collar and its labels remain fixed; it satisfies $\mathcal A(\dot u,\phi)=-\dot{\mathcal A}(u,\phi)$ for zero trace tests. The weak normalized Green formula is $\mathcal A(U,\dot u)=-2\pi\dot u(P)$. Combining the two identities yields the **physical derivative**
$$
\dot m_\psi=\dot u(P)=\frac1\pi\int f II^\circ(\nabla u,\nabla U)\,dA_g .
$$
For example one may replace $U$ in this computation by zero-boundary potentials of smooth unit-mass mollifications at $P$, and then pass to the limit. The source of the shape derivative is supported away from $P$ and the boundary, and the Green derivatives converge smoothly on that support. Equivalently use Green's identity on the cap with a shrinking pole disk removed. A pure conformal change of the metric in the same material chart gives zero derivative and preserves the ordinary harmonic moments exactly when the waist boundary data and pole label stay fixed.

If the finite moment differential had a nonzero left-null vector $(c_j)$, set $W=\sum_j c_j u_j$. All the cosine data are even under both vertical mirrors, so $W$ and $U$ are invariant under them. The scalar density $II^\circ(\nabla W,\nabla U)$ is likewise invariant (use the physical outward normal, transported by each ambient reflection). A test function of arbitrary sign supported inside $B$ can be averaged over the vertical mirrors, without changing its integral against this density. Hence that density vanishes pointwise on $B$. On the product this says
$$
U_s W_s-U_v W_v=0\quad\hbox{on } B .
$$
On the **entire connected flat cylinder** the functions $U,W$ are harmonic. On its lifted strip the two periodic derivatives $U_s-iU_v$ and $W_s-iW_v$ are holomorphic in $s+iv$. Their product has real part zero on a nonempty open set, so by the Cauchy–Riemann equations and analytic continuation it is a single purely imaginary constant $i c$ throughout the strip. At $v=0$, $U_s=0$ and $U_v<0$ by the boundary maximum principle. The limit of the identity therefore gives $W_s=-c/U_v$ on the entire physical rim. If $c\ne0$, this has a strict fixed sign, contradicting $\int_C W_s\,ds=0$. Hence $c=0$. Since $U_s-iU_v$ is nonzero near the rim, $W$ is constant there and its actual boundary value $\sum c_j\cos(2\pi n_js/L)$ is constant. Orthogonality of the distinct nonzero modes gives $c_j=0$ for every $j$, the required contradiction.

Thus one may choose $m$ symmetric smooth speeds $f_j$ whose finite differential is invertible. The actual family $X_a=X+(\sum_j a_j f_j)n$ on the upper cap, extended by the given reflection, is smooth in the parameters, agrees on open collars with the original surface, and remains embedded for sufficiently small $a$ in this compact setting. Its finite Dirichlet maps depend differentiably on $a$, by differentiating the uniformly elliptic zero-boundary solution operator. Pole evaluation is continuous under this variation, since the metrics are fixed near $P$ and harmonic interior estimates apply there. The ordinary inverse function theorem proves the asserted open image. Any strict global reach, diameter and displacement margins already present survive sufficiently small $C^2$ changes. For a supplied nonzero finite residual this gives actual descent in its Euclidean norm, and gives an exact zero if the origin belongs to the resulting inverse neighborhood. No uniform radius of that neighborhood, norm bound for the operators as $m$ grows, or passage to all modes has been proved.

The choice of available buffer is material. A smaller unmodified product can keep the waist arclength, mirror axes and open rigid sector exactly. If an existing computation requires the entire longer flat buffer or adjoining prefix to remain fixed, the controls above cannot be placed there. One may instead define a different complete design with an actual additional product buffer, re-establish its diameter, curvature, cross-cap reach and fixed metric, and apply the result there. None of these deformations preserve the old full metric by design. Even exact control of **every boundary moment** specifies the canonical phase only on the flat collar; the nonradial scalar on the other Green latitudes and the resulting all-time common metric still require their own solution.

The same actual finite shape family can be enlarged to prescribe these rim measurements simultaneously with finitely many whole-sphere nonzonal area moments. The proof uses a second physical block with zero boundary derivative. [Joint finite submersion and full-domain closure criterion](finite-global-area-moments-in-the-three-mirror-chart-are-physically-controllable-and-detect-all-latitudes.md)
