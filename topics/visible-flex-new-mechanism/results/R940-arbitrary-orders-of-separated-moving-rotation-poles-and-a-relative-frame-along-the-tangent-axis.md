# Removing the order-one restriction by following a relative frame

**Proved.** In the [simple-pole theorem](./R940-no-flex-of-a-closed-immersion-has-separated-simple-rational-rotation-poles-in-any-degree.md) allow each moving pole any fixed positive order, possibly different for different poles. The leading coefficient at a moving pole must be nonzero at every material point. The distinct moving pole locations are still separated on the compact labeled cover, also from the fixed possible poles. Fixed locations may have arbitrary bounded orders, including cancellations. Use $C^2$ material partial fraction coefficients and labels, and the same $C^3$ closed immersion and global exact coframe hypothesis. Then again all the positions are rigid motions.

In particular a genuine exact solution by rational material rotations must evade regularity of the moving pole data, for instance by a collision, change of order or disappearance. Merely giving a nonconstant conjugate pair a higher multiplicity everywhere cannot suffice. Arbitrary fixed poles by themselves suffice for no flex even with order drops. This assertion concerns one rational family. A growing sequence of time spaces need not fall under it.

## The connection near a tangent right axis

Follow the normalization and labeled cover in the linked proof. For a nonconstant pole $\lambda$ of order $k$ use
$$
 R(x,t)=A(x)(t-\lambda(x))^{-k}+O((t-\lambda(x))^{1-k}),\qquad A=h b^T.
$$
The leading term of orthogonality again gives the two null lines. Use $m,\nu,s,\tau,\alpha$ as there, so $m$ is the real oriented unit axis of the right line, $s=m\cdot\nu$, $\tau=b\cdot\nu$, $\alpha=b\cdot dX$. Closure at order $k+1$ implies $d\lambda\wedge\alpha=0$.

On $|s|<1$, the connection $\Omega=R^T dR$ has at most a **simple** pole, regardless of $k$. Indeed if at some point it had order $q>1$ then $dR=R\Omega$ at order $k+q$ would imply $A\Omega_{-q}=0$. The axial vectors of $\Omega_{-q}$ would have to be parallel to $b$. Closure of the coframe forces all these axial vectors to be tangential, while $\tau\ne0$ when $|s|<1$. This is impossible.

With $w$ the axial one-form of the simple coefficient (zero if absent), $dR=R\Omega$ gives $b\times w=k\,d\lambda\, b$. Just as in (3) of the linked proof, symmetry of the second form and the tangential condition imply
$$
 w=c\alpha\,(\nu\times b),\qquad
 k\,d\lambda=-c\tau\alpha,\qquad
 D=\operatorname{res}_{\lambda} II_t=k\,d\lambda\otimes\alpha/\tau .
$$
The simple-pole tensor $D$ is Codazzi on this open region. The scalar factor $k$ cancels in the transport equation.

## Choosing the entire trajectory

We spell out why the global choice in the simple-pole proof survives the possible failure of closure of $A\,dX$. On each component of $s\ne0$ use the conformal structure in which $\alpha$ spans the complex $(1,0)$ covectors. Explicitly the real and imaginary parts of $\alpha$ are an oriented orthonormal coframe for an auxiliary metric, defined locally up to positive rescaling and independent of the generator of the line. Use oriented isothermal charts of that metric. Then $d\lambda\wedge\alpha=0$ is exactly the Cauchy–Riemann equation. Hence on such a component $\lambda$ is constant or an open map with regular points dense.

As before, take the minimum imaginary part $a$ over all nonconstant upper half-plane labels and choose a point in $\overline{\{d\lambda\ne0\}}$ with minimizing value $p$ for one label. Local constancy regions can be followed to their boundary. The chosen point has $s=0$ by the open mapping property. In the frame of (5) of the linked proof, $\alpha=e^1+i s e^2$. The Codazzi equation just obtained gives, wherever $d\lambda\ne0$ in the band $|s|\le1/2$,
$$
 e_2(s)=s(1-s^2)\omega(e_1),\qquad e_2\lambda=i s e_1\lambda .
$$
Both the regular-trajectory proof and its extension by density in the linked transport argument now apply verbatim: on $s=0$ the transverse derivative $e_1\lambda$ satisfies a homogeneous scalar ODE, while on neighboring nonconstant components the estimate $|e_2 s|\le C|s|$ persists across the critical points by holomorphy. We obtain a trajectory $x(u)$ at all $u\ge0$ with unit velocity $dX(x')=m(x(u))$, $s=0$ and $\lambda=p$ identically.

## Cancelling all negative powers along this trajectory

Although $A m=0$, the vector $Rm$ itself could a priori have a pole of order $k-1$. Set
$$
 U(u,t)=R(x(0),t)^T R(x(u),t),\qquad m_0=m(x(0)).
$$
On a fixed disk about $p$ containing no other pole along the trajectory the coefficient $\Omega(x')$ is holomorphic, because its only possible negative coefficient is proportional to $\alpha(x')=0$. Thus
$$
 \partial_u U=U\,\Omega(x'),\qquad U(0,t)=I
$$
extends $U$ holomorphically across $p$ for every finite trajectory segment. For example Picard iteration there converges uniformly on compact time disks and bounded $u$-intervals by the exponential series estimate. The extension lies in $SO(3,\mathbb C)$ by the polynomial identities. Crucially the extended matrices are bounded **uniformly for arbitrary $u$** on a smaller closed disk. The original product formula is uniformly bounded on its boundary by compactness, separation and the partial fraction representation. Apply the maximum principle entry by entry.

Using $R(x(u),t)=R(x(0),t)U(u,t)$, compare the leading coefficients. This gives
$$
 A(x(u))=A(x(0))U(u,p).
$$
Consequently $U(u,p)m(x(u))$ is perpendicular to $b(x(0))$ and has bilinear squared norm one. Its scalar product with $m_0$ is therefore $1$ or $-1$ since the perpendicular plane is spanned by $b(x(0)),m_0$. At zero it is $1$, hence $1$ for every $u$.

Average $m_0\cdot U(u,t)m(x(u))$ from $0$ to $T$, dividing by $T$. On the real interval the average is bounded in absolute value by the intrinsic diameter divided by $T$, because the extra factor $R(x(0),t)^T$ is a single real orthogonal matrix independent of $u$. At $p$ the average equals one. The uniform local bounds on the punctured strip $|\operatorname{Im}t|<a$ with the fixed pole values deleted and the added disk about $p$ now give the same holomorphic compactness contradiction as in the simple-pole proof. This excludes every moving location.

There remain only fixed potential poles with bounded orders. The differentials lie in a finite linear space spanned by their partial fraction coefficients. The [finite-fiber result for all closed immersions](./R940-a-finite-complex-fiber-for-any-closed-immersion-in-fixed-material-coordinates.md) now gives rigidity. On embedded surfaces the earlier [real finite-space theorem](./R940-the-exact-closed-embeddings-in-one-fixed-finite-dimensional-material-space-are-isolated-up-to-rigid-motion.md) suffices for this last step.
