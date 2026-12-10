# The projected angular vector gives a fixed plane domain and one convex height on the true south disk

Take a sufficiently close strictly positive southern cut of the [actual spatially periodic body](R634-closing-the-spatial-period-on-the-physical-two-turn-annulus.md). Denote its orbit radius by $w_R$. Let $p$ be its fixed positive unit axis $a/|a|$ and $\Pi$ orthogonal projection onto $p^\perp$. In the plane put $Jx=p\times x$. The following statements hold on **every smooth positive regular material disk matching the complete actual spatial data** at this cut. No bound on the unknown interior principal curvatures and no interior symmetry assumption are required.

Use outward arclength $r$, $w=w(r)$, $u=w_r>0$ and the orthonormal frame $U=X_r$, $V=X_\theta/w$, $N=U\times V$. Denote the shape by $S_g$, its scaled matrix by $(S,P;P,Q)=w S_g$. The map
$$
 x=\Pi Y,\qquad Y=X_\theta=wV
$$
is a diffeomorphism onto a fixed planar disk bounded by the **measured** curve $\Pi(w_R V_b)$. The disk need only be star-shaped. The single spatial height $\psi(x)=p\cdot X$ has positive definite Hessian there and obeys a scalar Dirichlet problem with at most one solution in the class below. Both projections and the height are smooth also at the regular pole.

## A convex hull estimate for the moving rotation vector

Let
$$
 \Omega=uN+Q U-PV,\qquad H=N/u .
$$
In an oriented material unit frame,
$$
 dY(U)=u V+P N,\qquad dY(V)=-u U+Q N,
$$
using spatial identification for the two arguments. Thus $dY=\Omega\times dX$, $dX=dY\times H$ and $dY(U)\times dY(V)=u\Omega$. The fields are regular at the pole by the smooth intrinsic angular Killing field.

Every component of $\Omega$ in a constant spatial direction takes its maximum and minimum on the rim. Here are details to include the cases of a stationary component or vanishing derivative. On each local normal chart write $n=N$ and view $u$ as a function there. Since $du=-Kw\,dr=\Omega\cdot dN$, we have $\Omega=\nabla u+u n$ in that chart. Differentiating $dY=\Omega\times dX$ gives the vanishing tangential trace of $d\Omega$ as a function of the material point (take the normal component of its wedge-cross with $dX$). Thus
$$
 (dX S_g dX^{-1}):(\nabla^2 u+uI)=0 .
$$
The coefficient is positive definite. At an interior point subtract the linear harmonic $\Omega_0\cdot n$ with $\Omega_0$ the value of $\Omega$ there. The remaining solution $h$ vanishes to at least second order. If it is flat, elliptic strong unique continuation gives zero locally and then on overlapping charts on the whole disk. Alternatively in material second-form isothermal coordinates this is a scalar smooth elliptic equation with Laplace principal part. Otherwise its first homogeneous polynomial $H_m$ of degree $m\ge2$ in spherical normal coordinates is harmonic for the frozen positive definite principal matrix. In a direction $b$ with nonzero tangential projection $b_T$ the leading term of $(\Omega-\Omega_0)\cdot b$ is $\partial_{b_T}H_m$, nonzero and sign-changing: a homogeneous harmonic polynomial in two variables of degree at least two cannot depend on just one linear coordinate. In the normal direction $b=n_0$ the leading term is $(1-m)H_m$, by $n_0\cdot n=\cos d(n,n_0)$ and the tangential part $-\sin d$ in the radial direction. This too changes sign. Thus no nonconstant component has an interior extremum. In particular the entire image of $\Omega$ lies in the convex hull of its boundary values.

The [actual normal-loop measurements](R634-the-true-normal-and-parallel-tangent-frames-fill-both-entire-caps.md) give $a\cdot (QU-PV)>.40$ at the southern root. There $u<.046$ by the [slope enclosure](R634-exactly-six-normal-height-crossings-at-either-physical-turn.md) and $|p\cdot N|<.270$. Consequently $p\cdot\Omega>.448$ at the root, hence at sufficiently close cuts and on the full matching disk. Also $|\Omega|<2.37$ there by the angular and mixed enclosures $Q<2.293, |P|<.577$ from the same crossing test and the hull estimate. We obtain
$$
 \operatorname{Jac}_g x=u(p\cdot\Omega)>.448u .
$$
The horizontal angular vector on the rim has strictly increasing azimuth since
$$
 p\cdot(V\times V_\theta)=u(p\cdot N)+Q(p\cdot U)>0.
$$
It winds once by the measured positive $p\cdot(X\times V)$ and the single winding of the position. Therefore the boundary is simple and star-shaped. By signed degree and local openness the map $x$ is the claimed diffeomorphism through the entire closed disk. In particular $x=0$ only at the pole. A useful extra bound is $|\nabla_x (p\cdot Y)|\le2.37/.448$ by the normal $\Omega/|\Omega|$ of the angular-vector graph.

## The height equation

Write $Y=x+f p$, $H=h+l p$, with $h$ horizontal, and set
$$
 t=|Y|^2,\qquad R(t)=u(\sqrt t)^{-2},\qquad R'(t)=K/u^4>0 .
$$
In this formula the known slope and curvature are expressed as functions of radius $w$ using its strict increase on the southern material disk. The derivative follows from $u_r=-K w$. Both functions are smooth in squared radius including at zero. From $dX=dY\times H$ we have $h=J\nabla\psi$. The shape equation gives
$$
 dY\circ (J_g S_g)=u^2 dH ,
$$
where $J_g$ is the material positive quarter turn. In fact the tangential part on the left is $-u\,dX S_g$, the normal part is $wK N\,dr$ by $S_g J_g S_g=KJ_g$. Project horizontally, using $x=\Pi Y$ as coordinate. Taking determinants gives
$$
 \det D^2\psi=R'(t),\qquad
 (t-|x|^2)(R(t)-|\nabla\psi|^2)=(x\cdot J\nabla\psi)^2 .
 \tag{1}
$$
The second equation is the square of $fl=-x\cdot h$. At the center $N=p$ if the pole is axially normalized, and the Hessian is positive there. More generally this sign does not require axial normalization: in the $x$ coordinate the material complex structure $J_g S_g$ remains positively oriented since $x$ preserves orientation and $S_g>0$. Its matrix is $u^2 J D^2\psi$, so $\det(v,J D^2\psi v)>0$ for nonzero $v$, proving positive definiteness.

The algebraic root in (1) is selected by
$$
 |x|^2\le t\le w_R^2,\qquad R(t)\ge|\nabla\psi|^2 .
 \tag{2}
$$
It is unique wherever admissible by strict monotonicity of the product on this interval. The selected root as a function of the gradient is uniformly Lipschitz among admissible gradients on the fixed cut, even at simultaneous zeros of $f,l$. Indeed for $y=|x|^2$, $P_0=|\nabla\psi|^2$, $c_0=x\cdot J\nabla\psi$, the equation is
$$
 R(t)-P_0=c_0^2/(t-y)
$$
off $t=y$. One can extend $R$ past its upper endpoint preserving a positive lower derivative bound $m$. For a fixed $c_0$, varying $P_0$ changes the root by at most $|\delta P_0|/m$, using $t=\max(y,R^{-1}(P_0))$ when $c_0=0$ (take $y$ if $P_0<R(y)$). For $c_0\ne0$ differentiating in $c_0$ gives a derivative bounded in magnitude by $1/\sqrt m$ from $2|c_0|/(t-y)\le[R'(t)+c_0^2/(t-y)^2]/\sqrt m$. Continuity supplies the estimate also across zero. These facts prove the Lipschitz claim.

The height thus solves a single scalar Monge–Ampère equation with a Lipschitz right side in the gradient and known Dirichlet values $\psi(\Pi Y_b)=p\cdot X_b$. For two $C^2$ solutions on the closed disk with positive definite Hessians and (2), take the averaged cofactor on their linear segment on the left, and a bounded difference quotient in the gradients on the right. The difference solves a uniformly elliptic equation with bounded first order terms and no zeroth order term. Its sup norm is bounded by the boundary sup norm by the maximum principle. This proves uniqueness on the actual planar domain, without requiring its convexity. The result supplies no existence for arbitrary Dirichlet data and does not infer the sign choices in a spatial reconstruction merely from the squared equation.
