# Preserving the whole normal curve while repairing all projection losses

Consider any regular solution or joint limit of the [actual normal-region branches](R634-what-can-degenerate-on-the-actual-normal-domain-branches.md) at $0<\lambda\le1$, with a fixed sufficiently close strictly positive cut. Change only the log conformal factor by smooth radial functions supported in **any one open subannulus of the small connected analytic polar chart**. Keep the complete spherical normal region fixed.

* At regular solutions the differential of the material-to-normal angular correspondence has dense range in all smooth odd threefold functions. Any finite list of independent continuous linear observations on that space can be prescribed locally and exactly.
* At any joint limit with either speed vanishing the same controls restore both projections to genuine diffeomorphisms for all sufficiently small positive parameters along a smooth curve, keeping the prescribed region even at $\lambda=1$ if degeneration occurs there.

The material metric on the incident annulus, its continuation to the cut and the metric near the pole are unchanged. This changes the rotational metric inside the wing. The new correspondence still needs to match the specific incoming one.

## A compact source for the joint Dirichlet problem

Set $g_\epsilon=e^{2\epsilon\psi}g$ for a radial control $\psi$. Use the [smooth joint inverse](R634-continuation-of-the-joint-disks-through-projection-loss.md). The material form $K_\epsilon dA_\epsilon=(K-\epsilon\Delta_g\psi)dA_g$ can first be returned to the old form by a radial diffeomorphism equal to the identity off the control annulus. Match the increasing cumulative curvature integrals, unchanged at and beyond either edge by integration of the Laplacian. The symplectic chart, boundary product and invertible scalar differential apply unchanged at zero. The new metric and parallel connection depend smoothly on every finite list of metric parameters. Undo the radial diffeomorphism before taking the following differential.

On the regular interior vary at fixed material points. Write $L=dX$, $dn=-LS$, $J$ the material quarter turn. The frame variation is
$$
 \dot L=\psi L+\omega\times L,\qquad
 \dot n=\omega\times n,\qquad h=-\omega\cdot n .
$$
The change of spin connection for an oriented orthonormal pair rescaled by $e^{-\epsilon\psi}$ is $\langle J\nabla_g\psi,\cdot\rangle_g$ by conformal change. Its spatial expression is $d\omega\cdot n$. Differentiation of $h$ gives
$$
 \omega=L S^{-1}(\nabla_g h+J\nabla_g\psi)-h n .
$$
Off the source $h$ is exactly the primitive of minus the symplectic contraction since $d\Omega(\dot n,dn(e))=\langle\omega,dn(e)\rangle=-dh(e)$ there and oddness fixes the additive constant. This is independent of tangential gauge. In particular $h$ is smooth in the joint chart through the edge with zero trace by the fixed product boundary. One may integrate the closed contraction on the outer annulus since its period vanishes on the rim.

Take the normal component of $d\dot L=0$. In an oriented orthonormal pair this is the sum of the two diagonal tangential components of $d\omega$, giving
$$
 \operatorname{div}_g(S^{-1}\nabla_g h)+(\operatorname{tr} S)h
       =-\operatorname{div}_g(S^{-1}J\nabla_g\psi).
 \tag{1}
$$
The left side against $dA_g$ is precisely $\mathscr L h$ against flat area on the joint disk. With second form $\mu I$ the first form has principal entries $\mu/k_i$, the material density is $\mu/c$ and $|dn|^2=\mu\sum k_i$, $c=\sqrt K$. This gives the coefficients $1/c$ and $|dn|^2/c$. Thus we have the joint equation with a smooth compact interior source.

## No undetected odd adjoint

Let an odd threefold boundary distribution annihilate the inward normal derivatives of all such $h$ in the joint chart. Use the transposed Dirichlet inverse, absorbing the conormal weight, as in the [disjoint arc proof](R634-removing-all-projection-losses-from-one-disjoint-arc.md). Its odd solution $v$ of $\mathscr L v=0$ is smooth on the open disk. Pairing with (1) and integrating only on the source annulus gives
$$
 \int\langle S^{-1}\nabla_g v,J\nabla_g\psi\rangle_g\,dA_g=0.
 \tag{2}
$$
Use material conformal coordinates $\xi=x+iy=R e^{i\theta}$, $g=e^{2\ell}|d\xi|^2$ about the pole. The conformal factors cancel in (2). Write $B=S^{-1}$ in these coordinates and use the flat gradient. The angular average
$$
 m_v(R)=\big\langle (J\xi)\cdot B\nabla v\big\rangle_\theta
$$
is constant in the test interval since (2) is $2\pi\int m_v\psi'(R)dR=0$. Analyticity on the polar chart propagates constancy to the center where it vanishes.

The homogeneous equation there is $\operatorname{div}(B\nabla v)+e^{2\ell}\operatorname{tr}S\,v=0$. By the [actual nonzero pole jets](R634-six-boundary-signs-control-the-pole-on-the-normal-domain-branches.md) and symmetry
$$
 B=d I+\sigma\begin{pmatrix}x&-y\\-y&-x\end{pmatrix}+O(R^2),
 \qquad d>0,\quad\sigma\ne0 .
$$
Indeed the linear traceless part as a complex coefficient transforms by the square of the rotation, with real coefficient of $\bar\xi$ by reflection. The linear matrix has zero divergence.

If $v$ is nonzero, its leading term by analyticity and oddness is a nonzero real multiple of $\Im\xi^{3j}$, $j\ge1$. In the homogeneous recursion based on $d\Delta$, a degree-$l$ principal coefficient, $l\ge1$, costs $l$ degrees after taking a particular Laplace inverse and changes frequency by at most $l+2$. A derivative of that coefficient times a first derivative of $v$ also costs $l$ but shifts by at most $l$. A degree-$l$ potential costs $l+2$ with shift at most $l$. The terminal operator $(J\xi)\cdot B\nabla$ at degree zero is $d\partial_\theta$ and contributes no mean. At positive degree $l$ it costs $l$ with shift at most $l+2$. Thus for a mean through degree $4j$, every step including the terminal one must cost one degree and shift exactly three towards zero. Free harmonics at higher degrees reach a mean strictly later by the same count.

On the positive-frequency chain the degree-one principal operator is
$$
 2\sigma(\bar\xi\partial_\xi^2+\xi\partial_{\bar\xi}^2).
$$
The decreasing step on $\xi^a\bar\xi^b$ gives a nonzero real factor $-\sigma a/(2d(b+2))$ times $\xi^{a-1}\bar\xi^{b+2}$ by inversion of $4\partial_\xi\partial_{\bar\xi}$. After $j-1$ steps $a=2j+1$, $b=2j-2$. The terminal degree-one operator is
$$
 i\sigma(\xi^2\partial_{\bar\xi}-\bar\xi^2\partial_\xi).
$$
Its decreasing part gives $-i\sigma(2j+1)|\xi|^{4j}$ times a real nonzero factor. Taking the imaginary part gives a nonzero real mean at degree $4j$, contradicting (2). Therefore $v$ vanishes near the center and by unique continuation on the open disk. The boundary distribution must be zero by the same normal-jet transposition argument as in the disjoint arc proof.

## Exact consequences

Separation gives smooth-topology density of inward derivatives on the entire joint boundary. In the notation of the disjoint arc proof the relation
$$
 h_v=c\cos\gamma\,(bP-aQ),\qquad \dot x=P e,\quad \dot n=Q f
$$
holds everywhere there. At a regular solution fix $P=0$. The change of angular correspondence is obtained by composition with a fixed diffeomorphism and multiplication by a nowhere-zero smooth factor. Finite-dimensional duality followed by the ordinary inverse function theorem gives the claimed local finite prescriptions.

At simultaneous losses use the disjoint neighborhoods of $\{a=0\}$ and $\{b=0\}$ and the same desired inward derivative as in the disjoint arc proof. Density gives a single $\psi$ for which each vanishing speed increases with derivative greater than $1/2$ throughout its smaller neighborhood in the appropriate local gauge. Strict inward derivatives of the Jacobian at the zero sets and compact positivity elsewhere give diffeomorphisms for all sufficiently small positive parameters. Positivity of the changed curvature is open on the fixed compact annulus. The parallel spatial differential gives a single-valued immersion. No cost uniform in the angular frequencies, or exact infinite interpolation, follows from this argument.
