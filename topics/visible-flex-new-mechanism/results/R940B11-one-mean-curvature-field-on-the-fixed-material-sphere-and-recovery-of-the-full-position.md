# R940B11. One mean-curvature field on the fixed material sphere and recovery of the complete physical position

## The scalar equation on a closed sphere

Fix an oriented material sphere with smooth metric $g$, Gauss curvature $K$ and area measure $dA$. For a symmetric covariant second form $B$ set $H=\operatorname{tr}_g B/2$ and $T=B-Hg$. Write $\mathcal P V=\operatorname{sym}\nabla V^\flat-\tfrac12(\operatorname{div}V)g$. Then
$$
 \operatorname{div}T=dH,\qquad H^2-\tfrac12|T|_g^2=K.                   \tag{1}
$$
Indeed contraction of Codazzi gives $\operatorname{div}B=d\operatorname{tr}_g B$. In dimension two the contraction retains the two independent Codazzi entries. In an orthonormal frame the eigenvalues of $T$ are $\pm|T|/\sqrt2$, giving the determinant in (1). R866 derives the corresponding Hopf equation on an annulus with two specified Enneper traces. Here the material has no boundary. [R866](R866-one-real-mean-curvature-field-and-both-marked-Enneper-Hopf-moments.md)

The admissible mean functions are exactly those satisfying the following linear compatibility conditions for the first equation:
$$
 \int H\operatorname{div}V\,dA=0\qquad(\mathcal P V=0).                 \tag{2}
$$
The space of test fields has real dimension six. Some of the displayed scalar conditions can be redundant, as for Killing fields. To see sufficiency solve for $W$, perpendicular to $\ker\mathcal P$,
$$
 \int\langle\mathcal P W,\mathcal P V\rangle\,dA
       =\int H\operatorname{div}V\,dA .
$$
The principal symbol of $\mathcal P$ at a nonzero covector, in a frame in which the covector is $(1,0)$ after rescaling, sends $(v_1,v_2)$ to the trace-free matrix with diagonal $(v_1/2,-v_1/2)$ and mixed entry $v_2/2$. Thus $\mathcal P^*\mathcal P$ is elliptic with its stated kernel, and (2) is exactly its Fredholm compatibility. Integration by parts gives $\operatorname{div}\mathcal PW=dH$. The homogeneous symmetric trace-free tensors are real parts of holomorphic quadratic differentials. The sphere has none. The conformal vector fields, in the uniformizing complex coordinate $z$, are the real fields associated to $a+bz+cz^2$ with complex $a,b,c$. Write $\mathcal L H=\mathcal PW$ for this unique trace-free tensor. This gives a fixed linear operator for every material phase. [D. J. F. Fox, *Einstein-like geometric structures on surfaces*, Lemma 3.5 and Corollary 3.7](https://www.numdam.org/item/ASNSP_2013_5_12_3_499_0.pdf)

The full remaining local compatibility is one real field,
$$
 G(H)=H^2-\tfrac12|\mathcal LH|^2-K.
$$
For an admissible change $h$ its entire increment is $2Hh-\langle\mathcal LH,\mathcal Lh\rangle+h^2-\tfrac12|\mathcal Lh|^2$. Around a true reference $H_0,B_0$ one can apply the linear solver only to the increment $h$ and retain the true $B_0$. The possible curvature bounds for the proposed tensor are two affine matrix inequalities $-\tau^{-1}g\preceq B_0+hg+\mathcal Lh\preceq\tau^{-1}g$. With Gauss satisfied this is equivalent to $|K|\le\tau^{-2}$ and $|2H|\le\tau^{-1}+\tau K$: use $(\tau^{-1}\pm\kappa_1)(\tau^{-1}\pm\kappa_2)\ge0$ and the determinant bound to exclude both eigenvalues beyond the same endpoint. Actual two-point rolling and the phase-zero diameter are further conditions.

## A spatial integration which uses the measured initial immersion

Let $X_0$ be an oriented reference isometric immersion for this same $g$, $N_0$ its unit normal, and $\Delta B=B-B_0$. For a material tangent $v$, define a three-dimensional angular velocity and a skew matrix by
$$
 \omega_v=-N_0\times dX_0((\Delta B(v,\cdot))^\sharp),
 \qquad \Omega_v z=\omega_v\times z.
$$
Thus $\Omega_v dX_0(w)=\Delta B(v,w)N_0$ and $\Omega_v N_0=-dX_0((\Delta B(v,\cdot))^\sharp)$. Choose one basepoint pose. Integrate
$$
 dQ=Q\Omega,\qquad dX=Q\,dX_0.                                         \tag{3}
$$
These equations use one global ambient three-frame. In the bundle $TM\oplus\mathbb R$ the Euclidean connection of the reference sends $(w,a)$ to $(\nabla_v w-aS_0v,\,v(a)+B_0(v,w))$, where $S_0=g^{-1}B_0$. Adding $\Omega$ gives the same formula with $B,S$. Its tangential curvature is the intrinsic curvature minus the determinant of $S$; the other entries are the two Codazzi defects and their skew partners. This proves flatness when (1) holds. The initial orthogonal $Q$ stays orthogonal with the same parity. On the simply connected sphere flatness removes the path dependence. The last one-form in (3) is closed since $\Delta B$ is symmetric, hence has a global primitive. This proves sufficiency for an isometric **immersion** with the prescribed second form. Existence alone supplies no lower bound for the reach, the material displacement or the image displacement.

For a $C^2$ immersed reference its metric may be only $C^1$. A construction using such data can work from a continuous $\Delta B$ with the two distributional Codazzi equations and the pointwise relative Gauss equation $\det_g B=\det_g B_0$. Indeed in the reference trivialization the computation above gives $d\Omega+\Omega\wedge\Omega=0$ distributionally. It can equally be checked by differentiating the two displayed actions of $\Omega$ in weak form, using only $C^1$ tangent fields from $X_0$ and continuous second forms. Local solutions of (3) in $W^{1,p}$ for $p>2$ exist by Mardare's Pfaff theorem, and glue by uniqueness and simple connectivity. Since $\Omega$ is continuous, the weak first derivatives of the continuous solution equal the continuous field $Q\Omega$, giving $Q\in C^1$ and $X\in C^2$. This low-regularity statement requires the actual continuous tensor and distributional equations; a smooth-metric spectral discretization alone does not certify them at material seams. For a continuous time family of such tensors in the uniform topology, integration on a finite collection of coordinate paths gives continuous dependence of $Q$, and (3) gives continuity of the first two spatial derivatives. [S. Mardare, *On Pfaff systems with $L^p$ coefficients in dimension two*](https://www.numdam.org/articles/10.1016/j.crma.2005.05.013/)

For a finite spherical solve there is an alternative to transporting one particular spanning tree. For each directed material edge, integrate the skew coefficient from the reference to approximate the relative rotation between its ends. Enforce both directions and all cycles in a position/frame fit, including the two polar caps. Fit a single closed Cartesian position to the transported first derivatives and to $Q[\nabla_g^2 X_0+N_0\Delta B]$. A nonzero connection defect gives path dependence and any least-squares position is then a new physical proposal. Its first two derivatives, the fixed target at all times, its rolling pairs, and both components of rigid material registration have to be read from that position.

## Why interpolation of two different exact second forms needs a nonlinear correction

Suppose $X_0,X_1$ are $C^2$ isometric immersions of a connected closed oriented surface in $\mathbb R^3$, comparing their induced oriented normals. If $\operatorname{rank}(B_1-B_0)\le1$ everywhere, the immersions differ by one rigid motion. No differentiability of the second forms is needed.

Define $A(p)\in SO(3)$ by $A\,dX_0=dX_1$ and $A N_0=N_1$, and $b(p)=X_1(p)-A(p)X_0(p)$. Both fields are $C^1$. Their differentials satisfy $A^TdA=\Omega$ and $db=-dA\,X_0$, so the map $p\mapsto(A,b)$ has rank exactly $\operatorname{rank}(B_1-B_0)$, as does $p\mapsto A$. On its rank-one open set, constant rank gives a $C^1$ curve $(A(c),b(c))$ of Euclidean motions, with $A'\ne0$. The parameter can be a fixed linear matrix functional $c=\ell(A)$ on a neighborhood. At every point in a level plaque,
$$
 A'(c)X_0+b'(c)=0 .
$$
Since $A^TA'$ is a nonzero skew three-matrix, the solution set is one affine straight line. Each plaque immerses as an open part of that line. Two transversals in one chart through distinct points on the same plaque provide two $C^1$ points of its neighboring lines. Thus their lines have the form $a(c)+u e(c)$ with $a,e$ of class $C^1$ and $|e|=1$.

Continue along the connected maximal regular leaf. On overlapping plaque charts their motion curves coincide on an open parameter interval (the overlap maps submersively to the curve). Thus the same functional $\ell$ is regular at each point of the leaf: the tangent line to the motion curve at its common value is unchanged. Along any compact leaf segment finitely many overlapping charts identify the same motion germ and the same affine lines near $c=c_0$. The admissible interval of $c$ can shrink with the segment, but $a'(c_0),e'(c_0)$ are those of the first chart. Locally $(c,u)$ are valid coordinates, with $u=(X_0-a(c))\cdot e(c)$, because the position has nonzero speed along the plaque. Consequently
$$
 1\le |dc|_g\,|a'(c_0)+u e'(c_0)|.
$$
A finite endpoint in the $u$ coordinate is at finite intrinsic distance along the unit-speed plaque, so it has a limit point on the complete material surface. At that point $dc=\ell(dA)$ cannot vanish by this bound and continuity, and the rank-one plaque continues. Therefore a nonempty leaf contains an entire Euclidean straight line in $X_0(M)$, contrary to compactness. Hence $dA=0$ everywhere, proving the claim. A choice of reversed comparison normal is handled by composing one immersion with a fixed reflection.

For two exact endpoints, the determinant of $B(s)=(1-s)B_0+sB_1$ is
$$
 \det_g B(s)=K-s(1-s)\det_g(B_1-B_0).
$$
If the endpoints differ modulo rigid motions, the preceding result makes the last determinant nonzero somewhere. Even one interior phase of this affine interpolation cannot realize $g$ everywhere. On the sphere the same conclusion holds for affine interpolation of $H$ after the exact unique Codazzi solve. A true path can instead have a changing direction in mean-curvature space. This obstruction for a prescribed interpolation gives no numerical strain threshold for arbitrary approximate positions and does not exclude nonlinear paths.

## A quantitative material upper bound when the signed mean curvature changes little

For two exact isometric immersions of a smooth compact sphere, the above uniqueness for fixed signed $H$ admits a uniform estimate. Choose a smooth uniformization $g=e^{2u}g_*$ with $g_*$ the unit round sphere, set $L=e^{\max u}$ and
$$
 C_T=e^{\max u-\min u}\big(\sqrt3+\sqrt2\,\|du\|_{\infty,*}\big),\qquad
 C_X=\frac{L}{\sqrt\pi}\left(1+2L\|H_0\|_\infty\sqrt{2+C_T^2}\right).
$$
For this pair of poses,
$$
 \inf_{Q\in O(3),\,a\in\mathbb R^3}\sup_p|X_1(p)-QX_0(p)-a|
 \le C_X\,\min_{\epsilon=\pm1}\|H_1-\epsilon H_0\|_{L^2(g)}.           \tag{4}
$$
The material labels coincide throughout. In a family, take the supremum of the right-hand side over its times. No time derivative occurs.

For the constants, subtract a round conformal Killing field from a test field $V$ to make it $L^2(g_*)$-orthogonal to that six-dimensional kernel. This changes neither $\mathcal P_gV$ nor the pairing of $\operatorname{div}_gV$ with an admissible $h$. On the round sphere such $V$ satisfies
$$
 \|\operatorname{div}_* V\|_2\le\sqrt3\,\|\mathcal P_*V\|_2,\qquad
 \|V\|_2\le 2^{-1/2}\|\mathcal P_* V\|_2 .
$$
Indeed the gradients and quarter-turned gradients of scalar spherical harmonics give an orthogonal decomposition, by Hodge decomposition on the sphere. The six modes of order one are precisely the kernel. For each higher scalar mode with $-\Delta_* f=\lambda f$, $\lambda=l(l+1)\ge6$, integration by parts gives $\|\mathcal P_*\nabla f\|_2^2=\lambda(\lambda-2)\|f\|_2^2/2$. The quarter-turned mode has the same norm and has zero divergence. These modes remain orthogonal in the $\mathcal P_*$ inner product: its squared norm is $(\|\nabla V\|_2^2-\|V\|_2^2)/2$, by integrating the round Ricci identity. The two claimed ratios follow. Since $\mathcal P_g V=e^{2u}\mathcal P_*V$ and $\operatorname{div}_gV=\operatorname{div}_*V+2du(V)$, $\|\operatorname{div}_gV\|_{2,g}\le C_T\|\mathcal P_gV\|_{2,g}$ for the chosen representative. Testing the weak equation for $h=H_1-H_0$ with its own potential gives $\|\mathcal Lh\|_{2,g}\le C_T\|h\|_{2,g}$ and
$\|\Delta B\|_{2,g}\le\sqrt{2+C_T^2}\|h\|_{2,g}$.

Let $A(p)$ be the relative rotation of the two actual tangent planes and normals. For each material tangent $v$, the Frobenius norm of $A^TdA(v)$ is $\sqrt2|\omega_v|$. Dirichlet energy in dimension two is conformally invariant. Round Poincaré with first eigenvalue two therefore gives
$\|A-\bar A_*\|_{2,*}\le\|dA\|_{2,g}/\sqrt2$
for the matrix-valued arithmetic mean $\bar A_*$. Choose an actual value $Q=A(p_*)$ whose distance to $\bar A_*$ is at most the round root-mean-square distance. Thus $\|A-Q\|_{2,g}\le2L\|\Delta B\|_{2,g}$. In particular $Q$ really is orthogonal.

Set $Y=X_1-QX_0$. The Laplace equations for the two immersions give $\Delta_*Y=2e^{2u}[h N_1+H_0(A-Q)N_0]$. The round zero-mean Green kernel of $-\Delta_*$ is $-(\log((1-x\cdot y)/2)+1)/(4\pi)$: away from the source radial differentiation gives $-\Delta_*G=-1/(4\pi)$, and the logarithmic residue gives a unit source. Its $L^2(g_*)$ norm for each fixed $x$ is $1/\sqrt{4\pi}$, since $(1-x\cdot y)/2$ is uniform on $[0,1]$ under round probability and $\int_0^1(\log t+1)^2dt=1$. Applying Cauchy–Schwarz to $Y-\bar Y_*$ and using $\|e^{2u}z\|_{2,*}\le L\|z\|_{2,g}$ proves (4) with the positive sign of the orientation comparison. Reflecting $X_0$ by a fixed ambient reflection reverses its induced signed $H_0$, keeps its metric, and supplies the other orthogonal component.

A macroscopic material displacement for an exact same-metric family consequently requires a definite $L^2(g)$ change in signed mean curvature against both global normal choices at some time (or along a maximizing sequence). For a numerical family, a bound on its three metric entries in $C^0$ does not alone control the difference of its mean curvatures or its Laplace operators. Applying (4) to that numerical family requires the hypotheses above or a separate stability estimate.

For the smooth trial paths one further classical invariant can be imposed at no cost in the number of unknown fields. Along a time-differentiable smooth exact bending of a closed surface, $\int H\,dA$ is constant. Hence its increment has area mean zero in addition to (2). This row selects the smooth-path model; the preceding two-immersion estimate requires neither time differentiability nor this row. [V. Alexandrov, *On the total mean curvature of non-rigid surfaces*](https://arxiv.org/abs/0812.0053)
