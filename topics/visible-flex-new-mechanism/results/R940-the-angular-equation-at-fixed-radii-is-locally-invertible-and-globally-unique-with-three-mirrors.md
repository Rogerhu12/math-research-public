# The full sphere in radius and one conformal multiplier per time

**Proved.** On a three-mirror material sphere, prescribe a positive radius at each material point and prescribe the conformal class of the first form. In the strictly star-shaped sector with normalized mirror axes there is at most **one** embedding. At every such embedding the angular equation is a local diffeomorphism problem with no kernel or cokernel, including for mixed extrinsic curvature and at its zeros. Consequently there is a single scalar function of the radius field whose time constancy is equivalent to a common first form. We give a spatially elliptic equation for this multiplier. It provides another route from physical approximate positions to the static metric problem. Global continuation and making the multiplier constant in time are still conditions to solve.

## Normalization and equation

Use a material sphere with the three coordinate sign changes, and the same action in space. Let $r>0$ be invariant, $\sigma$ the unit round target metric, and $g$ a fixed invariant positive metric. Normalize the direction diffeomorphism $n$ to be equivariant and fix the six axis labels. For an equivariant diffeomorphism these labels are fixed up to sign by their two stabilizing mirrors, so independent rigid sign changes suffice. This also fixes the orientation: the sign sectors between the three great circles are preserved and each edge of the first octant is taken to itself with its two ends fixed.

Every embedding $X$ with $X\cdot N>0$ has $n=X/|X|$ a diffeomorphism by the local covering argument of the [radius formula](./R940-a-squared-radius-equation-with-an-explicit-even-inverse-returning-the-physical-closed-spheres.md). Conversely $X=r n$ for any such $n$ is embedded with positive support. Write $\rho=\log r$, and use the trace-free part with respect to $g$. The equation is
$$
           \operatorname{tf}_g(n^*\sigma+d\rho^2)=0.            \tag{1}
$$
If solved, put
$$
 \Phi_g(r)=\rho+\tfrac12\log\big(\tfrac12
                \operatorname{tr}_g(n^*\sigma+d\rho^2)\big).
$$
Then $G_X=e^{2\Phi_g(r)}g$ at every label. In particular the relative Gram error against a static $e^{2b}g$ is exactly $\|\exp(2(\Phi_g(r)-b))-1\|_\infty$. All first forms and radii here are on the original material coordinates, with no free registration after comparison.

## Uniqueness at finite changes

Work in oriented isothermal coordinates $z$ of $g$ and $w$ of the target, with $\sigma=\Lambda(w)|dw|^2$. The $(2,0)$ equation of (1) is
$$
     \Lambda(w) w_z\overline{w_{\bar z}}=-\rho_z^2,\qquad
     w_{\bar z}=\frac{-\bar{\rho_z}^{\,2}}{\Lambda(w)\overline{w_z}} .
                                                               \tag{2}
$$
For clarity $\bar{\rho_z}$ denotes the complex conjugate of $\rho_z$. Orientation gives $|w_z|>|w_{\bar z}|$. Compare two solutions $w_1,w_2$ near a point of coincidence and let $h=w_1-w_2$. Subtracting the second equations gives
$$
       h_{\bar z}=\mu\,\overline{h_z}+a h+b\bar h,
                \qquad |\mu|<1                                \tag{3}
$$
on a sufficiently small neighborhood. Indeed one may take
$\mu=\bar{\rho_z}^{\,2}/(\Lambda(w_1)\overline{(w_1)_z}\,\overline{(w_2)_z})$.
At coincidence its modulus is $|(w_1)_{\bar z}|/|(w_2)_z|$, strictly less than one since both have the same product of the two derivative moduli and both preserve orientation. The remaining term is the difference of values of $1/\Lambda$ multiplied by a bounded function, hence has the asserted form. This local calculation uses $C^{2,\alpha}$ maps and radii with $0<\alpha<1$, and $g$ of class $C^{1,\alpha}$ or better.

Here is the zero argument for (3). The map $H=h-\mu\bar h$ has exactly the same zeros and local winding numbers as $h$, by the homotopy multiplying $\mu$ by any number from zero to one. Its $\bar z$ derivative is bounded by a constant times $|H|$, since $\partial_{\bar z}\bar h=\overline{h_z}$. Set $c=H_{\bar z}/H$ away from zeros and zero on them, so $H_{\bar z}=c H$. On a smaller disk take the Cauchy transform of $c$ cut off outside the larger disk, obtaining continuous $P$ with $\partial_{\bar z}P=c$ there. In detail the kernel is $1/(\pi z)$ and continuity follows by local integrability and translation in $L^1$ on bounded sets. Approximate the cut-off $c$ by smooth convolutions in any finite $L^q$, $q>2$. Their transforms converge uniformly on the disk by Hölder, and passing in the product rule for $H e^{-P}$ gives zero distributional $\bar z$ derivative. Thus $H e^{-P}$ is holomorphic, also seen by smoothing on smaller disks. Unless both maps coincide locally, every coincidence has a strictly positive integer index.

The set of local agreement, if nonempty, is both open and closed by this zero argument, hence agreement is global. Otherwise there are finitely many isolated coincidences by compactness. Their indices sum to two: the two graphs in the product of oriented spheres have classes $[M\times\{*\}]+[\{*\}\times\mathbb S^2]$ since both maps have degree one. Their intersection number is two since each factor has self-intersection zero and the two factors intersect once positively. Locally the graph intersection index is the degree of their difference in target coordinates, by subtracting one graph in the fiber. This also holds for nontransverse isolated intersections by a small local regular-value perturbation. The six axis coincidences preclude the isolated alternative.

## The angular derivative is invertible

At any normalized equivariant diffeomorphism the derivative of $n\mapsto\operatorname{tf}_g(n^*\sigma)$ has trivial kernel on equivariant variations. Indeed the linearized Hopf equation for the local target variation $h$ has form (3), now using the actual Hopf product of $n$ even if (1) has yet to be solved. The first coefficient has modulus $|w_{\bar z}|/|w_z|<1$. A nonzero solution has isolated positive zeros by the preceding argument. It is a section of $n^*T\mathbb S^2$, whose Euler number is two because $n$ is orientation preserving of degree one. Equivariance forces a zero at each of the six axis points because the two stabilizing mirrors have no common fixed tangent vector. This proves injectivity.

For surjectivity, the principal system (3) is real elliptic: freezing $\mu$ and taking $h-\mu\bar h$ reduces the symbol to the ordinary Cauchy–Riemann symbol with an invertible real change of unknown. Equivalently write the variation as $dn(W)$ and the symbol as the trace-free symmetric product of a covector with $(n^*\sigma)W$. It has index zero on the invariant spaces. Here are details of that index calculation. Vary $g$ through positive metrics to $n^*\sigma$ by the line segment, keeping all mirrors. Projection to a fixed trace-free bundle along this path is an isomorphism on each trace-free bundle since a nonzero multiple of a positive metric cannot have zero trace in another positive metric. Elliptic Fredholm theory on the compact sphere applies from $C^{2,\alpha}$ sections along $n$ to $C^{1,\alpha}$ trace-free tensors. The invariant restriction is Fredholm by the finite-group averaging projections commuting with the operators, with a constant index along this continuous path. The formulation in target coordinates uses only first derivatives of $n$ as coefficients.

At $g=n^*\sigma$ pass by $n$ to the round sphere. The derivative there is the trace-free symmetrized gradient up to the factor two. Its ordinary cokernel consists of divergence-free trace-free tensors by integration by parts and elliptic regularity. In conformal coordinates such a tensor is the real part of a holomorphic quadratic differential, since the two divergence equations are the Cauchy–Riemann equations on its independent entries. In a stereographic plane its entire coefficient decays as $O(|z|^{-4})$ by regularity at infinity, so it vanishes. Thus every invariant target has an invariant preimage by averaging. Injectivity was proved above, giving index zero throughout. This yields a bounded inverse on the stated Hölder spaces. One need not represent all $C^{2,\alpha}$ variations globally as $dn(W)$ of that same regularity to compute the symbol.

The implicit function theorem now gives a smooth map of the input fields $(r,g)$ to the normalized $n$ and multiplier near every solved input. Here $n$ varies in a chart of equivariant maps into the unit sphere, with diffeomorphisms an open condition. On overlapping neighborhoods the choices agree by the finite uniqueness just proved. Thus any continuous path of data lying in the solvable region gives a continuous path of $C^{2,\alpha}$ embeddings. For continuous time dependence into $C^2$ it also suffices to have this stronger continuity in the input spaces. In particular an actual star-shaped centered control $Y$ with these mirrors supplies a starting point at $(|Y|,G_Y)$ with $\Phi_{G_Y}(|Y|)=0$. Continuing in $g$ need only reach a single common conformal class.

## A scalar equation in the multiplier and its inverse

For smooth $r,g$ let $u=r^2/2$ and $b=\Phi_g(r)$. Define
$$
 C_b=e^{2b}g-\nabla_g^2u+db\otimes du+du\otimes db
                                  -\langle db,du\rangle_g g,\qquad
 P_b=2u e^{2b}-|du|_g^2 .
$$
Then $P_b>0$ and $b$ is exactly the normalized solution of
$$
                 \det_g C_b=(K_g-\Delta_g b)P_b.                \tag{4}
$$
This is (1) of the squared radius recovery for the actual metric $e^{2b}g$, by the connection and curvature formulas for conformal changes. Conversely any smooth invariant solution with $P_b>0$ develops to an equivariant normalized embedding: its round angular metric has all three mirror isometries, which in round coordinates are orthogonal reflections because they fix curves pointwise and are nonidentity involutions. They are distinct and commute, so their planes are orthogonal. An orthogonal frame and signs can therefore give exactly the required axes. Finite uniqueness now gives the same multiplier. The coefficient on the highest derivatives in (4) is $P_b$ times the ordinary Laplace symbol. Thus even at a parabolic point of the embedded surface the **multiplier** equation is elliptic.

In fact the linearized scalar operator in $b$ has no mirror-invariant kernel at any smooth solution. If $\beta$ were in that kernel, the variation $2\beta e^{2b}g/r^2$ of the angular metric would have zero linearized Gauss curvature by the exact identity (1) of the squared radius result. On a round sphere every such variation is a Lie derivative. To see this, first solve for the trace-free part by the round symmetrized gradient result, with the mirrors. The remainder is $2a$ times the round metric. A Lie derivative has zero curvature derivative on that sphere, so $(\Delta+2)a=0$ by the conformal formula. The only possibilities are restrictions of linear functions in $\mathbb R^3$, and none except zero is invariant under the three mirrors. For example this eigenspace description follows by integrating the Bochner identity to get $\nabla^2 a=-a\sigma$, and then $a n+\nabla a$ on the round sphere is a constant ambient vector. Thus the angular variation is induced by changing $n$ equivariantly. Its trace-free part with respect to the original $g$ vanishes, so the angular derivative injectivity gives zero variation and $\beta=0$. The scalar operator has index zero on this symmetry space by deformation of its lower-order coefficients to $\Delta_g-1$ after division by $P_b$. This proves invertibility.

## A static metric with no time-dependent choice of comparison

For a whole path of radii in this domain take the minimum and maximum of $\Phi_g(r_t)$ at each material point, denoted by $m,M$. Against **arbitrary** time-independent positive tensors the optimal relative spectral error for these embeddings is
$$
             \max_{z\in M_{\rm mat}}\tanh\big(M(z)-m(z)\big).
$$
Indeed the endpoint values along just one tangent vector already require the relative window to contain the ratio $e^{2(M-m)}$. Taking $(e^{2M}+e^{2m})g/2$ realizes the bound simultaneously in every direction. If a smoother comparison metric is desired and the error target has strict slack, smooth approximation in the positive cone suffices. In the exact case one simply takes the first induced metric. All embeddings here have the exact assigned radius function, so initial diameter and the antipodal marked chord tests of the squared radius result remain available without knowing any derivatives of the angular correction. Reach still requires the second form or another geometric argument. This formulation does not imply an open family at one fixed first form: it removes the unknown directions and leaves the requirement of constancy in time of one computed scalar field.