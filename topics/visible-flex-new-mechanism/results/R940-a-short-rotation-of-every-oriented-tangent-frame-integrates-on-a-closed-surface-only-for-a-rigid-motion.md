# A short rotation of every oriented tangent frame integrates on a closed surface only for a rigid motion

**Proved.** Let $F,G$ be $C^2$ immersions of the same connected compact oriented surface without boundary into $\mathbb R^3$, with the same first fundamental form. Define $R(p)\in SO(3)$ by $R\,dF=dG$ and the compatible action on the two oriented unit normals. Assume its rotation angle is everywhere less than $\pi$. If
$$
               \exp(s\log R)\,dF,\qquad 0\le s\le1
$$
are closed vector-valued one-forms for every $s$, then $R$ is constant and $G=RF+b$. In particular, pointwise short rotation of the full tangent frames cannot realize a change of shape. No genus, injectivity or curvature sign condition is needed.

The short rotation conclusion includes angle $\pi$ if a shortest path of rotations at each point has been chosen and its midpoint field applied to $dF$ is $C^1$. Indeed that midpoint frame determines its entire proper rotation, of angle at most $\pi/2$. Its principal logarithm doubled is a $C^1$ choice of the generator, and its length and oriented axis are $C^1$ wherever the length is positive. In the argument below use the open set of positive angle, including points of angle $\pi$, in that case.

The same conclusion holds for the **polynomial** interpolation obtained by rotating in the plane of each rotation and keeping its axis unchanged, using the degree-four factor of the [direct collar construction](./R940-a-direct-quartic-in-each-gap-retains-the-true-equatorial-tube-and-one-comparison-for-all-six-intervals.md) for angles at most $.80$. Here only the endpoints need be isometric. The polynomial fields are allowed to have their own intermediate metric errors. This concerns the specified frame fields. A general physical position quartic need not have this form. In particular the result does not rule out the actual approximate-input problem.

## A differential test

Use the open set of nonzero angle $\theta$. The angle and the oriented axis $n$ there are $C^1$. Define
$$
 \omega=n\cdot dF,\quad P=dF-n\omega,\quad Jv=n\times v.
$$
Consider the candidate fields
$$
          dF + a(s,\theta)P+b(s,\theta)JP .                          \tag{1}
$$
It suffices that at every nonzero angle in use, the following four functions of time be linearly independent over the reals
$$
                  a,\quad b,\quad a_\theta,\quad b_\theta .           \tag{2}
$$
Indeed, differentiating (1) in the material variables gives
$$
   dP=0,\qquad d(JP)=0,\qquad d\theta\wedge P=0 .                     \tag{3}
$$
The fourth equation $d\theta\wedge JP=0$ then follows as well. For the short rotation, $a=\cos(s\theta)-1$ and $b=\sin(s\theta)$. To verify (2), apply $\partial_s^2+\theta^2$ to a relation. The resulting functions are a constant and nonzero multiples of $\sin(s\theta)$ and $\cos(s\theta)$, so their coefficients vanish and the remaining relation is trivial.

Writing $N$ for the oriented normal of $F$ and $m=n\cdot N$, we get from (3)
$$
  d\omega=0,\qquad dn\wedge\omega=0,\qquad
  dn\mathbin{\cdot\wedge}P=0,\qquad dn\mathbin{\times\wedge}P=0.       \tag{4}
$$
Here the wedge with a specified product alternates the two input vectors. The first two relations are the parallel and perpendicular parts of $d(n\omega)=0$. The third follows by differentiating $n\cdot dF$, and the last by differentiating $JP$.

Where $m\ne0$, $P$ is an isomorphism onto $n^\perp$. Thus $d\theta=0$ and $S=dn\,P^{-1}$ is symmetric with trace zero, by the last two relations in (4) in an orthonormal basis of the plane. If $dn\ne0$ then $S$ is invertible, so $dn\wedge\omega=0$ forces $\omega=0$ and $|m|=1$.

Where $m=0$, take tangent vectors $X,Y$ with $dF(X)=n$ and $dF(Y)$ perpendicular to $n$ and nonzero. Then (4) gives $dn(Y)=0$, and $dn(X)$ has both dot product and cross product zero with $P(Y)$. Thus $dn=0$ there. We also have $d\theta(X)=0$.

## Compactness removes angle variation

Suppose $d\theta\ne0$ somewhere in the positive-angle set. In the whole connected component of $\{\theta>0,\ d\theta\ne0\}$ through that point we have $m=0$ and $n$ constant. Here $X=(dF)^{-1}n$ is a $C^1$ unit vector field, its flow translates the immersion along the fixed straight line direction $n$, and $\theta$ is invariant under the flow. The flow is locally isometric since it translates $F$, so $|d\theta|$ also stays constant along an orbit.

A maximal orbit cannot end in finite time. Its constant unit speed gives a limit in the compact induced metric. The limit still has the same positive angle and positive $|d\theta|$, hence lies in the same open component and allows continuation. This gives an entire straight line in a bounded image, an impossibility. Therefore $\theta$ is constant on every positive-angle component. Any such component is closed as well as open, so either $R=I$ everywhere or one positive angle holds globally.

## Compactness removes axis variation

Assume the latter case. On any component of $\{m\ne0\}$, (3) locally supplies primitives $df=P$ and $df^*=JP$. These are conjugate conformal immersions in local coordinates. To see this directly, choose a fixed vector $e$ with $e\cdot P\ne0$. The pair
$$
                     u=e\cdot f,\qquad v=e\cdot f^*
$$
is a coordinate system since the two differentials are orthogonal of equal nonzero norm in the metric of $P$. Then $P(\partial_v)=-JP(\partial_u)$, hence $f_u^*=-f_v$ and $f_v^*=f_u$. All coordinates of $f,f^*$ are harmonic in these local parameters, so $n$ is real analytic there as the signed normalized cross product. Consequently constancy on any open subset propagates throughout the component.

If the component has a boundary, it contains a nonempty open subset with $0<|m|<1$, so $dn=0$ there by (4). If the component is the entire surface the same argument applies unless $|m|=1$ everywhere. In this last case $\omega=0$, $P=dF$ and $F$ itself is locally harmonic in the displayed coordinates, contradicting the maximum principle on a compact surface. Together with the $m=0$ case this proves $dn=0$ everywhere, finishing the rigidity proof.

## The actual quartic phase satisfies the test

Let $t\in[-1,1]$, $\eta=\cos(\pi/16)$ and
$$
 1+a+ib=e^{i\theta/2}\frac{B_r(\eta t)}{\sqrt{1+r^{16}}},\qquad
     2\arg B_r(\eta)=\theta,\quad
 B_r(x)=\prod_{j=0}^3(1-2xr\zeta_j+r^2\zeta_j^2),\quad
 \zeta_j=e^{-i(2j+1)\pi/8}.
$$
As in the direct collar proof, $0<r<.08$ with nonzero derivative in the positive angle range indicated above. The scalar multiplier has endpoint values $1,e^{i\theta}$. At a fixed positive angle remove the invertible rotation and scale from $a,b$, and use the subtraction of the value at $t=-1$. Removing the derivatives of that rotation and scale from the last two columns changes them only by combinations of the first two. Thus (2) is equivalent to independence of the real and imaginary parts of $B_r(\eta t)-B_r(-\eta)$ and their two $r$ derivatives.

Put $\alpha=1/\sin(\pi/8)$ and $\beta=2+\sqrt2$. The product $\prod(1-\zeta_j z)$ is
$$
              C(z)=1+i\alpha z-\beta z^2-i\alpha z^3+z^4 .
$$
Use $B_r(\cos u)=C(re^{iu})C(re^{-iu})$. If $c_j$ are the coefficients of $T_j(x)$ in $B_r(x)$, then the even ones are real and the odd ones purely imaginary, with
$$
 \begin{split}
 c_4&=2r^4,\qquad c_3=-2i\alpha r^3(1-r^2),\\
 \frac{c_2}{c_4}&=\alpha^2-\beta(r^{-2}+r^2),\qquad
 \frac{c_1}{c_3}=\beta-1-(r^{-2}+r^2).
 \end{split}
$$
Both ratios have strictly positive derivative. The functions $T_j(\eta t)-T_j(-\eta)$ for $1\le j\le4$ form a basis of the quartics vanishing at $-1$. The two ratios therefore prove (2). Equivalently it would suffice to impose closedness at four distinct times different from $-1$, including the given endpoint $+1$ if desired.

## Scope for a solver

If the endpoints are fixed and these candidate fields are not all closed, a fixed contractible loop at a fixed time has a nonzero vector circulation. For any true position differential approximating that field in operator norm relative to the metric of $F$, the uniform discrepancy is at least the norm of the circulation divided by the loop length. Thus even uniform convergence of actual position differentials to the proposed exact frame interpolation would require congruent endpoints. This lower bound concerns the differential itself. Other choices of frames can have the same metric.
