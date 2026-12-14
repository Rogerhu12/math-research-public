# Normal height and material diffeomorphism tests on the actual thick forty-span motion

## A two-derivative sufficient test

**Proved.** Start with the [forty-span motion](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md#stronger-geometry-at-every-time) $X_t$ on the material sphere. Use its outward normal $N$, induced metric $G$, second form $B=N\cdot d^2X$, shape operator $A=G^{-1}B$ and third form $C=B G^{-1}B$, suppressing $t$. Then
$$
                 dN=-dX A,\qquad \|A\|\le 1/R,\qquad R=.298749.
$$
All spatial norms below are for $G$ unless another metric is displayed. The surface is $C^{2,1}$ with uniform bounds as checked [at the polar charts and across the spline pieces](./R940-an-exact-area-form-and-the-sharp-transverse-mirror-comparison-by-material-Hamiltonian-flows.md#application-to-two-whole-sphere-families). In particular $\nabla B$ exists almost everywhere and is essentially bounded.

Consider the following inputs.

* One fixed continuous positive comparison metric $g$ and one relative error threshold $\epsilon>0$.
* A family of real functions $h_t$ continuous in spatial $C^1$, bounded in spatial $C^{1,1}$. A family of diffeomorphisms $\psi_t$ continuous in spatial $C^1$. Require the functions to be invariant and the maps equivariant for the three coordinate mirrors. The maps fix the six axial labels.
* For the entire time interval require $|h|\le .0049$ and $|dh|\le .010$. At the two endpoint times require $|h|\le .000155$ over the whole sphere.

Define $L=I-hA$, $q=L^{-1}\nabla h$, $z=\sqrt{1+|q|^2}$ and the two tensors
$$
\begin{aligned}
 H &= G-2h B+h^2 C+dh\otimes dh,\\
 K &= B-h C+\nabla^2 h+dh\otimes B(q,\cdot)+B(q,\cdot)\otimes dh
               +h\,(\nabla B)(\cdot,\cdot,q).
\end{aligned}                                                        \tag{1}
$$
Here $(\nabla B)(v,v,q)=(\nabla_v B)(v,q)$. Assume the first test holds strictly for every point and time and the second almost everywhere in space at **each** time:
$$
\begin{aligned}
 (1-\epsilon)P&\prec H\prec(1+\epsilon)P,
       \qquad P=(\psi^{-1})^*g,\\
                         zH&\succeq\ \pm b K,\qquad b=.29869.           
\end{aligned}                                                        \tag{2}
$$
Both signs are required. Then there is a motion, continuous in spatial $C^2$, by smooth embeddings of the whole material sphere. It satisfies all of
$$
\begin{aligned}
       &(1-\epsilon)g\prec F_t^*e\prec(1+\epsilon)g\quad\text{for every }t,\\
       &D_0<2.98678,\qquad \operatorname{reach}(F_t)\ge .298686>.100002D_0
                                             \quad\text{for every }t,\\
       &\delta_{\rm mat}>.30004 D_0,\qquad \delta_{\rm E}>0
                                             \quad\text{at one common time}.
\end{aligned}
$$
One may take the smooth maps arbitrarily close in spatial $C^1$ to $(X_t+h_tN_t)\circ\psi_t$. The tests permit arbitrary sizes of the second derivatives of the material maps. The constructed realizations need no spatial differentiability of these input maps beyond $C^1$. Numerical independent normal amplitudes at isolated positions do not supply the functions in (2). The theorem neither gives inputs at one ppm nor proves fixed-parameter refinement.

## Normal graph calculation

Write $Y=X+hN$. Since $\ell=1-.0049/R>.98359$, the positive symmetric endomorphism $L$ satisfies $L\succeq\ell I$. At all points
$$
        dY=dX L+N\,dh,\qquad M=\frac{N-dX q}{z},\qquad Y^*e=H ,
$$
where $M$ is the consistently oriented normal of this immersion. At a point of twice differentiability choose a local field $v$ parallel at the point. The tangential component of $D_v(dY(v))$ in the old frame is
$$
             dX\left[-2\,dh(v)A v-h(\nabla_v A)v\right].
$$
The old normal component is $B(v,Lv)+\nabla^2 h(v,v)$. Pairing with $M$ gives $K(v,v)/z$. Thus the second test is exactly the pointwise focal inequality wherever the second derivatives exist. The formula uses the old third derivatives only in the term multiplied by $h q$. The first test gives the desired metric inequality in the material labels after composition.

## Convex sufficient inequalities at fixed material map

For fixed $\psi$, choose a prescribed bound $\alpha\le .0049$ for $|h|$, allowed to depend on point and time. Let $\Lambda$ bound $|(\nabla_v B)(v,w)|$ for unit $v,w$. It suffices for the focal test to impose
$$
  G-2h B\ \pm b\,(B-h C+\nabla^2 h)
    \ \succeq\big(.534\,|dh|^2+.304\,\alpha\Lambda\,|dh|\big)G .         \tag{3}
$$
Indeed $H=G(L\cdot,L\cdot)+dh\otimes dh$ and
$$
 zH-(G-2hB)\succeq dh\otimes dh+\ell^2(z-1)G.
$$
For a unit $v$, complete the square between $dh(v)^2$ and either sign of $2b\,dh(v)B(q,v)$. The loss is at most $(b/R)^2|q|^2$. With $z-1=|q|^2/(1+z)$, $|q|\le |dh|/\ell$, and $z_{\max}=\sqrt{1+(.010/\ell)^2}$, the remaining two losses are bounded using
$$
          \frac{(b/R)^2}{\ell^2}-\frac1{1+z_{\max}}<.534,
            \qquad b/\ell<.304 .
$$
This proves (3) is sufficient, including the almost-everywhere interpretation for $\Lambda$.

The upper metric test in (2) is convex in $(h,dh)$ for fixed $P$. For the lower test one can use any fixed scalar and covector $(a,\xi)$ at each point and time. Replace $H$ there by
$$
          G-2hB+(2ah-a^2)C+\xi\otimes dh+dh\otimes\xi-\xi\otimes\xi .
$$
The omitted matrix $(h-a)^2 C+(dh-\xi)\otimes(dh-\xi)$ is positive semidefinite. The resulting lower test, the original upper test and (3) form convex sufficient conditions involving the value, differential and Hessian of the normal height. The fields $a,\xi$ need no integrability for this implication.

## Smoothing with curvature control before the material change

In round material coordinates the family $Y_t$ is continuous in spatial $C^1$ and uniformly bounded in spatial $C^{1,1}$. It need not be $C^2$. Use a smooth nonnegative probability kernel on $\mathrm{SO}(3)$ supported within $\eta$ of the identity and invariant under conjugation by orthogonal matrices. Such kernels are obtained by normalizing smooth cutoffs of the squared Frobenius distance to the identity for Haar measure. Average $Y_t(Up)$ against the kernel to obtain $Y_{t,\eta}(p)$. The three material reflections are the coordinate reflections in the round sphere chart, so the averages preserve equivariance. The averaged family is continuous in spatial $C^k$ for every finite $k$. Indeed in a smooth local choice of rotations taking a fixed unit point to $p$, change the integration variable to put all spatial derivatives on the kernel. These averages converge in $C^1$ uniformly in time.

For clarity about the focal bound, write $v$ for a round unit vector at $p$. Use the round covariant Hessian for the three ambient components, so rotation sends the test vector to $Uv$ without connection errors. The signed second-form evaluations of the average are
$$
  M_\eta(p)\cdot\nabla_{\rm rd}^2Y_\eta(p)[v,v]
  =\int M(Up)\cdot\nabla_{\rm rd}^2Y(Up)[Uv,Uv]\,d\mu_\eta(U)+o(1) .
$$
The $o(1)$ is uniform. The Hessians are essentially bounded and the normals differ uniformly by $o(1)$ throughout the kernel because the original first jets are uniformly continuous and the immersion has a uniform positive lower singular value. Differentiation under the average is valid first in distributions by the uniform $C^{1,1}$ bound. For each fixed $p$ the orbit map $U\mapsto Up$ is a submersion, so changing Hessian representatives on a spatial null set has no effect. Equivalently the estimates can be proved almost everywhere in $p$ first and then extended by smoothness of the averaged field. Pairing with $M$ removes any tangential connection term. By (2) the absolute value of the integral is bounded by
$$
 b^{-1}\int |dY(Up)Uv|^2\,d\mu_\eta(U)
                = b^{-1}|dY_\eta(p)v|^2+o(1) .
$$
Thus for all sufficiently small $\eta$ each principal curvature of $Y_{t,\eta}$ has magnitude less than $1/.298686$.

For $\psi_t$ use the same averaging in its ambient three components on the unit sphere, followed by normalization to length one. The approximants $\psi_{t,\eta}$ converge uniformly in spatial $C^1$ and hence are local diffeomorphisms for small $\eta$. Compactness and simple connectivity turn them into diffeomorphisms. Reflection symmetry and uniform convergence preserve each axial label. Set $F_t=Y_{t,\eta}\circ\psi_{t,\eta}$. The strict metric test survives by compactness and $C^1$ convergence. Smoothing before composition avoids any bound on second derivatives of the material maps in the focal argument.

## Verification of the full physical tube and both displacements

Use the [anisotropic transfer criterion](./R940-an-anisotropic-linear-flow-gives-a-larger-position-and-normal-window-on-all-142-links.md) with the **original** uncorrected 142-link motion as its reference. Each forty-span point is within $.00014$ of that reference at the same time. Along any unit-speed geodesic of the forty-span sphere, the second derivative of the old signed distance has absolute value at most $6.6977$ by its two-sided tube and the curvature bound $1/R$ here. As in the position-only proof there, the height estimate in both geodesic directions bounds the sine of the normal angle at nearest projection by $\sqrt{2(.00014)(6.6977)}$. The normal dot product does not vanish and the projection covers the old sphere diffeomorphically. The orientation with positive dot product is outward, as follows also by contracting the signed height in the old tube. Therefore the distance between the two unit normals is less than $.0434$.

For $Y$, the additional errors at matching points of $X$ are bounded by
$$
               |Y-X|\le .0049,\qquad |M-N|\le |q| \le .010/\ell .
$$
The combined errors are at most $.00504$ in position and less than $.05357$ in normal. Both are strictly within $.0054$ and $.054$. The same windows hold for sufficiently small $\eta$. Arbitrary relabeling does not affect these matches, so the transfer criterion and the focal bound prove embedding and reach at least $.298686$ for every time.

Choose smoothing with total endpoint position errors from $X$ below $.000160$ **before** composition, possible by the endpoint height bound. As images are unchanged by composition, $D_0<2.98646+2(.000160)=2.98678$. The marked axial pair is fixed in the material changes and the original increase in its half-chord exceeds $.896484760639$. The resulting increase exceeds
$$
              .896484760639-2(.000160)>.30004(2.98678) .
$$
Continuity gives a positive interval of attained half-chords above the required gain. Their increases bound the marked displacement from below by the triangle inequality. Each axial half-chord is a critical value of radial distance on the corresponding image by the reflections. Indeed the axial point is fixed by two reflections and its tangent plane is perpendicular to the axis by equivariance and immersion. Apply Sard's theorem to squared radial distance on the initial smooth image and choose an attained positive value whose square is not an initial critical value. The unique inversion centers are zero, so congruence would preserve these critical values. Consequently the unmarked displacement is positive at that same time.
