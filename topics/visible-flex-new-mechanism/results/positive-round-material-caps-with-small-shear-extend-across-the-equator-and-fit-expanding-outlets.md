# Positive round-material caps across the equator from small prescribed rim shear

The acute cap used in the [free-meridian formulation](a-free-meridian-volterra-chart-eliminates-the-whole-angular-mean-gauss-and-selects-its-positive-cap.md) is convenient for the globally solvable single-chart gnomonic Dirichlet problem. A different positive construction covers **any** $0<\alpha<\pi$, including a hemisphere and caps larger than a hemisphere. It applies in an open neighborhood of the actual round shape in the space of physical rim shears. Its true domain is the entire spherical disk, including the pole. It can attach to a bridge whose circumferences are still increasing at the outlet.

## Spherical cap theorem

On the unit round material disk $D_\alpha$ let $r$ be angular polar distance, $u$ the azimuth, $s=\sin\alpha$, $c=\cos\alpha$. The two orthonormal rim directions are increasing $u$ and inward $-\partial_r$. Fix $k\ge4$, $0<\beta<1$. Among zero-average, $\pi$-periodic rim functions $m\in C^{k-2,\beta}$ sufficiently near zero there is a positive complete shape on $D_\alpha$ with the prescribed shear, and it depends smoothly on $m$. Its tangent and radial boundary entries are then fixed on this branch. The local existence radius and estimates can be chosen uniformly for $\alpha$ in any compact subinterval of $(0,\pi)$. They do not require $c$ to be positive, or nonzero.

Write $J$ for the zero-mean periodic primitive of $m$. On the unit sphere let $A(h)=\sigma^{-1}(\nabla^2_\sigma h+h\sigma)$. A covariant derivative commutator for sectional curvature one makes $\nabla^2h+h\sigma$ Codazzi for every smooth $h$. Substituting the spherical metric $dr^2+\sin^2r\,du^2$ at $r=\alpha$ gives
$$
 A_{u,\mathrm{in}}=-s^{-1}\partial_u(h_r-(c/s)h).
$$
Consequently $h=1+w$ solves the required problem if
$$
 \det A(1+w)=1\text{ on }D_\alpha,\qquad
 B_\alpha w:=w_r-(c/s)w=-sJ\text{ on }\partial D_\alpha.
$$
The free integration constant in the shear boundary equation is harmless: adding a multiple of $\cos r$ leaves the entire shape unchanged, and $B_\alpha(\cos r)=-1/s$. Thus the indicated constant is a genuine gauge choice even at $\alpha=\pi/2$. The functions $w$ are half-turn invariant. An additional reflection of the waist is preserved when $m$ is odd under that reflection.

At $w=0$ the derivative of the interior operator is $\Delta_\sigma+2$. The pair $(\Delta_\sigma+2,B_\alpha)$ is Fredholm of index zero from the half-turn invariant $C^{k,\beta}$ functions to half-turn invariant interior $C^{k-2,\beta}$ and boundary $C^{k-1,\beta}$ data. Indeed $(\Delta_\sigma-1,\partial_\nu+1)$ is a Schauder isomorphism on this compact smooth disk, by coercive Robin existence, regularity and the maximum principle; its inverse commutes with the half turn. The interior and boundary zeroth-order differences are compact between these spaces.

To check the kernel, separate smooth azimuthal Fourier modes. The unique regular radial solution up to scale for the constant mode is $\cos r$. For each integer $j\ge1$ it is proportional to
$$
 z_j(r)=\tan^j(r/2)(j+\cos r).
$$
Direct substitution gives $z_j''+\cot(r)z_j'+(2-j^2/\sin^2r)z_j=0$. The regular Frobenius solution is unique at the pole (the other solution diverges for $j\ge1$, and is logarithmic for $j=0$). $B_\alpha(\cos r)=-1/s$ and
$$
 \frac{B_\alpha z_j}{z_j(\alpha)}
  = \frac{j-c}{s}-\frac{s}{j+c}
  =\frac{j^2-1}{s(j+c)}.
$$
For $j\ge2$ this never vanishes on $0<\alpha<\pi$. The $j=1$ solutions are linear spatial coordinate gauges and are excluded by the half turn. Thus the derivative is invertible. The determinant is smooth in the indicated Hölder spaces, and $A(1)=I$ is strictly positive. The implicit function theorem provides the asserted solution; elliptic regularity also gives smooth solutions for smooth data. To include varying $\alpha$ rigorously, use geodesic normal polar coordinates on the disk of radius $1$ in a fixed tangent plane, scaled by $\alpha$. The pulled-back coefficients and boundary operator depend smoothly on $\alpha$ on each compact subset of $(0,\pi)$, including at the pole in Cartesian coordinates. The parameter version of the same theorem and a finite subcover give a uniform local branch.

A simply connected disk with smooth positive $A$ satisfying Codazzi and $\det A=1$ develops by Gauss–Weingarten into an actual isometric immersion. Fix its physical rigid frame at one reference point. Smallness of $m$ gives $A$ close to $I$ and then a position $C^2$-close to the round cap by integration along a finite collection of smooth coordinate paths and the Frenet equations for its first two derivatives. The round cap of any fixed $\alpha<\pi$ is an embedded compact disk with boundary. Openness of embeddings in the $C^1$ topology therefore gives a genuinely embedded positive cap for sufficiently small data. This cap statement supplies no numerical reach for a reflected closed body.

## Matching the free meridian

Given the true outlet $P=p(d)>0$ and $-1<V=p'(d)<1$, set $R=P/\sqrt{1-V^2}$ and $\alpha=\arccos(-V)$. The appropriate shear input to the **unit** sphere theorem is $m=R m_{\rm bridge}$. The branch produces a definite boundary entry $\mathcal L_\alpha(m)$ in its angular direction. A full bridge solving Gauss and Codazzi joins this real disk in its first and second forms exactly when
$$
 R\ell_{\rm bridge}=\mathcal L_\alpha(Rm_{\rm bridge})
 \quad\text{on the whole rim},\qquad
 p''(d)=-(1-V^2)/P .
$$
The shear is then matched by construction and the positive angular entry and equal Gauss determinants force the meridian entry. Dilation by $R$ gives the actual shape scale $1/R$. Single-valued physical registration uses the closed lower circle and the flat-connection argument in the preceding theorem. At $V=0$ the selected cap is a genuine hemisphere. At $V>0$ the bridge may terminate while still expanding; the circumferential maximum then occurs **inside the attached disk**. An unchanged strictly negative-curvature outlet cannot attach straight to this positive piece: the displayed scalar still requests the actual positive terminal curvature and the full-circle condition remains.

The [earlier complete shear theorem](R938-the-full-shear-determines-the-positive-round-disk-and-its-largest-curvature-is-on-the-rim.md) proves stronger global uniqueness among positive solutions on its acute gnomonic domains. Here the local spherical Robin branch crosses the equator without that chart or its global uniqueness assertion. No size of the implicit-function neighborhood is asserted for the current J12 outlet. The surviving whole-rim function, the physical cap's placement against the remaining body, and the closed family's geometric and material margins still need to be achieved on one object.
