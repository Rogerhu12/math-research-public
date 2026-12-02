# The shear of a true round cap determines its shape, and its largest curvature is attained on the rim

Consider the actual unit round material disk of radius $0<R<\pi/2$ from [the convex polar Dirichlet construction](R938-a-global-convex-disk-and-the-annular-area-needed-to-close-the-true-static-waist.md). Keep $s=\sin R$, $c=\cos R$ and $q=\tan R$. The annulus measures the mixed second-form entry $M$ in the unit circumferential and inward meridian frame. On the positive branch, a prescribed smooth $M$ determines **at most one** complete disk shape tensor. In the $\pi$-periodic class it can be varied freely near every existing smooth positive solution, and determines the tangential entry $L$ there. At the actual round shape the first variation of $L$ is the circular Hilbert transform of the variation of $M$. The principal-curvature budget of every such disk can be read on its single true boundary.

## 1. A Robin condition with a prescribed shear

Use the planar gnomonic coordinates $\xi=\tan r\, e_r(u)$ on $|\xi|\le q$. The preceding result obtains every positive disk from a strictly convex solution
$$
       \det D^2H=(1+|\xi|^2)^{-2}
$$
with spherical second form $b=\nabla_\sigma^2 h+h\sigma$, $h=\cos r\,H$. A linear function plus a constant in $H$ leaves $b$ unchanged. At the rim write $f=h|_R$ and $\eta=h_r|_R$. If the smooth periodic $M$ has zero mean, denote by $J$ its zero-mean primitive. The exact identity $M=-(\eta'-(c/s)f')/s$ is equivalent to
$$
     H_\rho-H/q=-csJ+cC \quad(\rho=q).                \tag{1}
$$
A constant added to $H$ changes the constant on this right side, and one can always take $C=0$. Linear functions of $\xi$ lie in the resulting homogeneous boundary kernel. These are the only freedoms in the following uniqueness statement. On the full period no general surjectivity of (1) is asserted. In the reflection class in use, $M$ is odd and $\pi$-periodic. The interior and remaining boundary data are even under the half turn $\xi\mapsto-\xi$.

## 2. The linear kernel on a disk

Let $a^{ij}$ be a smooth symmetric uniformly positive matrix on the closed plane disk, irrespective of radial symmetry. Suppose smooth real $w$ solves
$$
    a^{ij}w_{ij}=0,\qquad w_\rho-w/q=0\quad(\rho=q).
    \tag{2}
$$
Then $w$ is linear and homogeneous. The same proof works for $a\in C^1$ and $w\in C^3$.

To prove this, choose any constant plane unit vector $e$, write $j=e^\perp$ and set $v=\partial_e w$. In the fixed frame $(e,j)$ the equation (2) expresses $w_{jj}=-(a^{ee}w_{ee}+2a^{ej}w_{ej})/a^{jj}$. Differentiating the interior equation along $e$ and using that expression gives a scalar uniformly elliptic linear equation for $v$ with bounded first-order terms and zero zeroth-order term. If $v$ is constant, $w_{ee}=w_{ej}=w_{jj}=0$, so $w$ is affine. Assume for contradiction that $w$ is nonaffine. Every $v$ is nonconstant. Its maximum and minimum are attained on the boundary, with strictly positive outward normal derivative at a maximum and strictly negative one at a minimum, by the strong maximum principle and the Hopf boundary lemma.

At a boundary point take the radial and positive tangential unit vectors $\nu,\tau$. Differentiating $\nabla w\cdot\nu=w/q$ along the boundary and using $D_\tau\nu=\tau/q$ gives $D^2w(\nu,\tau)=0$. If $v$ attains a boundary extremum where $e\cdot\tau\ne0$, its vanishing tangential derivative implies $D^2w(\tau,\tau)=0$. Equation (2) now gives $D^2w(\nu,\nu)=0$. This contradicts the strict Hopf derivative of $v$. Thus the maximum and minimum of $v$ must occupy the two distinct points $qe,-qe$ in some order. They cannot coincide or have equal values. The continuous difference $\partial_e w(qe)-\partial_e w(-qe)$ never vanishes as $e$ runs around the unit circle. It has one fixed sign.

If this sign is positive, $\nabla w(qe)$ maximizes the linear functional $p\mapsto p\cdot e$ among all gradients on the closed disk. Writing the two support inequalities for $e,e'$ and adding them gives
$$
    [\nabla w(qe')-\nabla w(qe)]\cdot(e'-e)\ge0 .
$$
Take $e'\to e$ along the unit circle and divide by the squared angular difference. This gives $D^2w(\tau,\tau)\ge0$. But the maximum of $v$ at $qe$ gives $D^2w(\nu,\nu)>0$ by Hopf. With mixed entry zero, this contradicts (2). If the sign is negative, $\nabla w(qe)$ minimizes the same functional, so $D^2w(\tau,\tau)\le0$ and Hopf gives $D^2w(\nu,\nu)<0$. This too contradicts (2). Hence $w$ is affine. Its constant must vanish by the homogeneous Robin condition.

## 3. Uniqueness for all positive solutions and a local nonlinear inverse at every one

If two smooth strictly convex solutions have the same $M$, use constants to normalize their data in (1). Their difference solves (2) with $a$ the integral over the straight segment between their positive Hessians of the cofactor matrix. It is smooth and uniformly positive on the compact disk. Section 2 proves their second forms agree globally. Gauss–Weingarten development fixes the physical immersion up to one rigid motion.

For the local assertion restrict to functions invariant under $\xi\mapsto-\xi$. Assume a given smooth positive solution $H_*$ for such data; uniqueness up to affine functions allows a half-turn-even representative. Set its constant by (1). For $k\ge4$, $0<\alpha<1$, the derivative of the map from $C^{k,\alpha}$ to $C^{k-2,\alpha}$ interior data and $C^{k-1,\alpha}$ boundary data is
$$
   v\longmapsto(\operatorname{cof}(D^2H_*):D^2v,\ 
               \partial_\nu v-v/q).
$$
This is Fredholm of index zero on the even subspaces. Indeed the same interior operator with boundary condition $\partial_\nu v+v$ is an isomorphism by the uniformly oblique Schauder theorem (equivalently continue from the Laplacian with a positive outward Robin coefficient using the maximum principle and the global Schauder estimate). Higher regularity follows by boundary regularity. Its inverse commutes with the half turn. Changing the zeroth-order trace term is a compact operator from $C^{k,\alpha}(\bar D)$ to $C^{k-1,\alpha}(\partial D)$. The linear kernel established above has no nonzero even member, proving invertibility. The usual inward-normal convention reverses both signs in the oblique boundary condition of the isomorphism. See D. Gilbarg and N. Trudinger, *Elliptic Partial Differential Equations of Second Order*, Chapter 6, §6.7, Theorems 6.30–6.31. [Book](https://doi.org/10.1007/978-3-642-61798-0)

The Banach implicit function theorem makes $H$ a smooth function of all sufficiently close even boundary data in $C^{k-1,\alpha}$, at the same interior density. In particular every sufficiently close zero-mean half-turn-invariant shear $M\in C^{k-2,\alpha}$ is realized on the complete disk. Odd reflection of $M$ gives an even primitive and preserves the second reflection symmetry too. Strict convexity survives in a sufficiently small neighborhood. The remaining function to match is $L=\mathcal L(M)$ computed from $H$. No existence at arbitrary far-away shear follows from uniqueness or these local neighborhoods. The Dirichlet formulation in the preceding result remains global in its own Dirichlet input.

## 4. Exact linear response and the quadratic mean calibration

At the unit sphere $b=\sigma$, linearizing the determinant gives $(\Delta_\sigma+2)\delta h=0$. For a frequency $k\ge2$ the regular radial factor
$$
 z_k(r)=\tan^k(r/2)(k+\cos r)
$$
solves $z_k''+\cot r\,z_k'+(2-k^2/\sin^2r)z_k=0$ by differentiation; its leading term at the center is a nonzero multiple of $r^k$. At the rim $z_k'/z_k=k/s-s/(k+c)$. For boundary value $\delta f=F\cos(ku)$, the round shape identities give
$$
 \delta L=-\frac{k(k^2-1)}{s^2(k+c)}F\cos(ku),\qquad
 \delta M=\frac{k(k^2-1)}{s^2(k+c)}F\sin(ku).
$$
Rotation gives the corresponding sine phase. The regular radial constant mode for the homogeneous linearized sphere equation is $\cos r$, which represents zero shape. Thus in the half-turn class the derivative $\delta L=\mathcal H(\delta M)$ has no missing shape modes, with $\mathcal H\cos ku=\sin ku$, $\mathcal H\sin ku=-\cos ku$, and zero angular mean. The equality of the absolute Fourier multipliers of the shape traces is independent of $R$.

The angular mean can be imposed **before** solving an interior potential. If $P'=Le_\theta-cMe_r$ is the closed boundary curve from the preceding result and $\mathcal A=\tfrac12\int P\times P'$, replacing $L$ by $L+\lambda$ replaces $P$ by $P+\lambda e_r$ up to translation. Consequently
$$
  {\cal A}(P+\lambda e_r)={\cal A}(P)+2\pi\overline L\,\lambda+\pi\lambda^2 .
$$
When $1+\overline L^{\,2}-{\cal A}(P)/\pi>0$, the unique adjustment giving area $\pi$ and positive mean is
$\lambda=-\overline L+\sqrt{1+\overline L^{\,2}-{\cal A}(P)/\pi}$. Check the resulting pointwise $L+\lambda>0$ separately. It is an available angular mean direction of the *actual fixed-metric annulus* by the explicit Codazzi extension in the preceding result. If the adjusted data satisfy their exact area and the nonconstant part of their Dirichlet normal discrepancy $\mathcal D$ vanishes, their entire $\mathcal D$ vanishes. Indeed a constant discrepancy $d$ changes the actual disk prediction of $L$ to $L+d/s$ and leaves $M$ unchanged by the two boundary identities. Both traces now have area $\pi$ and positive mean, giving $d=0$. The adjustment of the annular tensor can change its Gauss defect.

## 5. Exact curvature control from the true rim

On any smooth positive Gauss–Codazzi disk at $K_\sigma=1$ let $B=\sigma^{-1}b$ and $T=\operatorname{tr}_\sigma b$. Commuting covariant derivatives using sectional curvature $+1$ in the Codazzi equation yields
$$
   (\Delta b)_{ij}=\nabla_i\nabla_j T+2b_{ij}-T\sigma_{ij}.
$$
For a direct sign check, insert $b=\nabla^2h+h\sigma$ and use the unit-sphere identity $\Delta\nabla^2h=\nabla^2\Delta h+4\nabla^2 h-2(\Delta h)\sigma$. Differentiating $\log\det B=0$ twice in an orthonormal geodesic frame, using $\operatorname{tr}(B^{-1})=T$, gives
$$
 (B^{-1}):\nabla^2 T=T^2-4+
    \sum_{a=1}^2\|B^{-1/2}(\nabla_a B)B^{-1/2}\|_{\rm F}^2\ge0 .
$$
The eigenvalues of $B$ are positive and have product one. On this compact disk $B^{-1}$ is uniformly positive, so $T$ attains its maximum on the rim. The larger principal curvature is the increasing function $(T+\sqrt{T^2-4})/2$ of $T\ge2$. Its exact whole-disk maximum is consequently the rim maximum of that expression with $T=L+(1+M^2)/L$. A strict upper budget on the genuine rim pays the same budget on the complete cap. This controls the principal curvature of the developed position. Global embeddedness, remote normal chords, the metric on the remaining annulus, and the material and unmarked displacements of the complete body are separate requirements.
