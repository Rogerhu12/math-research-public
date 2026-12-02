# An exact northern hemisphere on the H120 metric and its nonlinear equatorial closing equation

**Proved.** Fix a sphere and its principal reflection-sector jet from [the H120 construction](R935-a-strictly-thick-analytic-mixed-sphere-with-a-complete-isometric-jet-through-degree-six.md). On its original material coordinates and its single fixed physical metric, its entire northern hemisphere admits an actual family of isometric embeddings with precisely the six specified position coefficients. The material north pole is regular. In fact the family continues to any specified latitude strictly short of the south pole, on a load interval which can depend on that latitude.

Small analytic height data on one circle within the north polar cap determine the hemisphere, up to a horizontal rigid motion. In this construction one scalar *function* on the equator determines whether reflection gives an exact closed isometric sphere. It is the height of the continued equator minus its angular mean. We prove the necessary and sufficient equation, calculate its linearization, and show that the H120 data make its residual vanish through degree six. A zero of this function for nonzero loads along a nontrivial family is still open.

## The exact polar disk

Write the circular reference immersion as $X=(\rho(z)\cos p,\rho(z)\sin p,z)$, where $\rho=\sqrt{1-z^2}V(z)$ and $V$ is positive, even and analytic. The physical reference is $X_0=LX$ with horizontal block $L_h$, vertical entry one, and fixed metric $g=dX_0^TdX_0$. Horizontal principal axes can be used. Near the north pole take circular horizontal material coordinates $x=(r\cos p,r\sin p)$ and write $X_0=(L_h x,h(r))$. Choose $0<a<d$ sufficiently small that $h$ is analytic on a neighborhood of the closed radius-$d$ disk, $D^2 h$ is uniformly definite there, and $r=\rho(z)$ is invertible away from its center. These properties follow from the elliptic H120 tip. Put $A=L_h^TL_h$, $B=A^{-1}$, $\alpha=1+\nabla h\cdot B\nabla h$. The physical metric in this disk is $A+dh\otimes dh$. We prescribe a perturbation $v(p)$ of the boundary height at $r=d$.

For a scalar $f=h+w$ write $H=g-df\otimes df$. If $H$ is positive, a planar map $P$ with $dP^TdP=H$ exists on the disk exactly when $H$ is flat. In fact the graph of $f$ in $(\mathrm{disk},H)\times\mathbb R$ has metric $g$, normal vertical component $\sqrt{1-|df|_g^2}$, and second fundamental form $\operatorname{Hess}_g f/\sqrt{1-|df|_g^2}$ up to orientation. The ambient sectional curvature of its tangent plane is $K_H\det H/\det g$, by projecting its tangent parallelogram horizontally. Gauss' equation therefore gives
$$
 K_g\det g=K_H\det H+\frac{\det\operatorname{Hess}_g f}{1-|df|_g^2}.
$$
Here $g^{-1}=B-(B\nabla h)\otimes(B\nabla h)/\alpha$, $K_g\det g=\det(D^2h)/\alpha$, and $\operatorname{Hess}_g f=D^2w+(1-B\nabla h\cdot\nabla w)D^2h/\alpha$. Expanding the two-by-two determinant gives the exact fixed-$g$ equation
$$
 (1-B\nabla h\cdot\nabla w)[D^2 h,D^2w]
 +\alpha\det D^2w+\det(D^2h)(\nabla w\cdot B\nabla w)=0,\qquad
 w|_{r=d}=v ,
$$
where $[S,T]=\operatorname{cof}(S):T$. Its Dirichlet linearization at $v=w=0$ is $[D^2h,D^2w]$. Up to one overall sign this is uniformly elliptic with no lower-order terms. The Dirichlet Schauder estimate, the maximum principle and continuity from the Laplacian give an isomorphism from zero-trace $C^{k+2,\beta}$ to $C^{k,\beta}$, with $0<\beta<1$ and any fixed integer $k\ge4$. Subtract a bounded linear extension of the boundary trace. The analytic implicit function theorem then gives a unique small solution analytic in the boundary data in these spaces. For small real data $H$ stays positive. Parallel transport an oriented orthonormal coframe for $H$ on the simply connected disk and integrate its two closed components. This produces $P$, unique up to a planar rigid motion after choosing orientation. At the center its translation and oriented frame can be prescribed subject to the Gram relation. The reference plane has metric $A$. The developing map, including the chosen frame, depends analytically on the data, as follows also by solving the parallel transport and position equations along radial segments.

Let $F^{[6]}=X_0+\sum_{i=1}^6 t^i W_i$ be H120's polynomial. Prescribe $v$ equal to its height perturbation on $r=d$. Its Gram differs from $g$ by $O(t^7)$ in each fixed spatial differentiability norm. Its height satisfies the flatness equation for its own Gram exactly, since its horizontal projection has invertible derivative on this cap. Substitution of $g$ instead gives $O(t^7)$, by smooth dependence on the metric and its first two derivatives. Uniqueness of each Taylor coefficient of the Dirichlet solution gives the same height jet through degree six. The metric of the polynomial's horizontal projection consequently agrees with $H$ through that order. At $x=0$ fix its prescribed horizontal position and correct its horizontal differential to Gram $H(0)$ while retaining its orthogonal polar factor. The correction is $O(t^7)$ by smoothness of positive square roots. The two planar developments now agree through degree six by their Christoffel transport equations along each radius. We obtain the stated full position jet on the actual cap. The trace of the construction below is independent of these horizontal rigid choices.

## Angular analyticity on any prescribed finite strip

A uniform continuation to a specified distant latitude needs more than analyticity on some small angular strip. The radial disk equation provides the required initial width. Fix a finite $R>0$ and use boundary data holomorphic and bounded on $|\operatorname{Im} p|<R+3$. They include the H120 polynomial traces, with norm tending to zero with the load for every such fixed $R$.

For a complex angle $\phi$ let $R_\phi$ be the horizontal rotation matrix. In the disk equation replace $B$ by $B_\phi=R_\phi^T B R_\phi$ and the boundary data by $v(p+\phi)$. The identity $R_\phi^TR_\phi=I$ is bilinear and holds for complex $\phi$. All operators act on the same real material disk, with complex-valued Hölder functions. Crucially the zero-state Dirichlet linearization remains exactly $[D^2h,D^2\,\cdot\,]$ for all $\phi$. The coefficients $B_\phi$ are uniformly bounded on $|\operatorname{Im}\phi|\le R+2$ modulo real periods. Cauchy estimates on the wider boundary strip control the translated boundary Hölder norms there. Applying the inverse linearization to the remaining polynomial terms is thus a contraction on one sufficiently small common ball, with the smallness allowed to depend on $R$. The solutions $w_\phi$ are uniformly bounded and depend holomorphically on $\phi$ inside that rectangle. For real $\phi$, uniqueness and the rotational invariance of $h$ give $w_\phi(x)=w(R_\phi x)$.

The corresponding horizontal metric is
$$
 H_\phi=R_\phi^T A R_\phi+dh\otimes dh-d(h+w_\phi)\otimes d(h+w_\phi).
$$
For small data it is uniformly invertible in the same compact parameter rectangle. Flatness holds for real $\phi$ and hence by analytic continuation throughout its interior. If $D$ is the normalized unrotated horizontal differential at the tip, choose $D R_\phi$ there. Its Gram equals $H_\phi(0)$ first for real $\phi$ and then for complex $\phi$. Parallel transport and integration along the finite real radial segments are holomorphic in $\phi$, uniformly on smaller closed strips, with their fixed finite number of spatial derivatives. For real $\phi$ they recover $P(R_\phi x)$. The position and its required radial Cauchy derivatives on $r=a$ therefore have a holomorphic angular continuation, and their perturbations from the reference tend uniformly to zero on $|\operatorname{Im}p|\le R+1$ with the boundary norm. They are small in the exponentially weighted Fourier sum of width $R$, by the extra unit of strip. The same reasoning works for complex load and for the load-dependent horizontal rigid gauge used to match the polynomial.

## A fixed-metric evolution through all intervening curvature changes

On the cylinder use $(z,p)$. The following three equations determine $F_{zz}$ by an algebraic three-by-three system:
$$
\begin{aligned}
 F_{zz}\cdot F_z&=\tfrac12\partial_z g_{zz},\\
 F_{zz}\cdot F_p&=\partial_z g_{zp}-\tfrac12\partial_p g_{zz},\\
 F_{zz}\cdot F_{pp}&=|F_{zp}|^2+
 \partial_z\partial_p g_{zp}-\tfrac12\partial_p^2 g_{zz}-\tfrac12\partial_z^2 g_{pp}.
\end{aligned}
$$
They follow by differentiating the Gram identities. Their determinant at the reference is $\det L\,\rho^2$, independent of angle. In particular the evolution is regular even at a parabolic parallel. Starting from cap Cauchy data, a solution of the evolution preserves *all* of $g$. In fact $C_{ij}=F_i\cdot F_j-g_{ij}$ satisfies
$$
 \partial_z C_{zz}=0,\quad \partial_z C_{zp}=\tfrac12\partial_p C_{zz},
 \quad \partial_z^2 C_{pp}=2\partial_z\partial_p C_{zp}-\partial_p^2 C_{zz}.
$$
The initial values of all $C_{ij}$ and of $\partial_z C_{pp}$ vanish because the launching latitude is interior to the exact cap.

Here is a continuation estimate on a fixed compact interval $I$ from the launch latitude to the target, with both endpoints strictly inside $(-1,1)$. Write $\mathcal R_p$ for rotation about the vertical axis and use the position variable
$$
 F=LX+L^{-T}\mathcal R_p e .
$$
After solving the three equations algebraically, put $u=(e,e_z,e_p)$. They take the form $u_z=\mathcal H(z,p,u,\partial_pu)$ with zero constant term. Its linearization is $B_0(z)u+A_0(z)\partial_pu$, with **angle-independent matrices**. Indeed each linearized dot product has one factor $L$ times a derivative of $X$ and the other $L^{-T}$ times a derivative of $\mathcal R_p e$. Thus $L$ cancels. Factoring out $\mathcal R_p$ leaves $\partial_p$ replaced by $\partial_p+J$ for a constant skew matrix $J$. The residual angular dependence in the nonlinear equations is analytic on every prescribed finite complex strip in a sufficiently small neighborhood of zero. This follows directly from the algebraic system: at zero its determinant is uniformly separated from zero on $I$ for every complex angle, and its numerator and coefficients are finite trigonometric expressions with bounded $z$-dependent factors. Reverse the sign of the independent variable and of the evolution if proceeding in decreasing $z$.

For completeness define $\|y\|_s=\sum_{m\in\mathbb Z} e^{s|m|}|y_m|_1$ and $\||D_p|y\|_s$ with the extra factor $|m|$. These Fourier norms are submultiplicative with compatible finite matrix norms. Fix $R$, let $w=\partial_pu$, and let $E=\|u\|_s+\|w\|_s$ and $E_1=\||D_p|u\|_s+\||D_p|w\|_s$. On $0\le s\le R$, for small $E$, expansion of the determinant inverse as a geometric series gives
$$
 \|\mathcal H_w-A_0(z)\|_s\le C_R E,\qquad
 \|\mathcal H\|_s+\|\partial_p^{\rm explicit}\mathcal H\|_s+
 \|\mathcal H_u w\|_s\le C'_R E .
$$
The constants are uniform on $I$. To see this directly, bound the fixed trigonometric coefficients on width $R+1$, expand the nonconstant-state part of the determinant about its nonzero angle-independent value, and use the algebra norm termwise. The same argument applies after one explicit angular derivative.

Apply the Fourier cutoff $|m|\le N$ to $u_z=\mathcal H$. It commutes with $\partial_p$ and has norm at most one. The differentiated right-hand side is the cutoff of $\partial_p^{\rm explicit}\mathcal H+\mathcal H_u w+\mathcal H_w\partial_p w$. Differentiating the weighted norms along distance $\tau$ from launch gives the upper derivative estimate
$$
 D^+E\le \big(s'+\sup_I\|A_0\|+C_R E\big)E_1+C'_R E .
$$
Set $b=1+\sup_I\|A_0\|$, $R=2+b|I|$, $s=R-b\tau$. Once this $R$ is fixed, choose $\delta$ so that $C_R\delta<1/2$ and all the preceding expansions apply, and take initial $E<\delta e^{-C'_R|I|}/2$. The polar construction gives this smallness on the required width. Gronwall now bounds $E<\delta$ throughout the interval uniformly in $N$, with $s\ge2$. No estimate here asserts a uniform load as a target tends to a pole.

For clarity, passage to the untruncated solution uses the positive remaining strip. The Fourier tails converge uniformly in any smaller norm, with all fixed angular derivatives on a still smaller strip. The equations give equicontinuity in $\tau$ there. Arzelà–Ascoli and the convolution algebra give a solution in the limit, and the equations for the first and third components preserve $u_3=\partial_pu_1$. Uniqueness on the interval follows locally from the same shrinking-strip estimate for a difference. Indeed the term with the angular derivative of the difference has bounded principal coefficient; the differences of coefficients multiply derivatives of the other solution, which are bounded on a narrower strip by Cauchy estimates. Start on an interior positive width, decrease it with slope larger than the principal coefficient bound, and apply Gronwall with zero initial difference. Repeat on finitely many short subintervals, resetting the width from the common positive strip at each new point. This also identifies the continuation with the polar solution on their launch overlap. The finite systems are holomorphic on a common small complex load disk. Compactness on smaller load disks by the Cauchy estimates and the preceding uniqueness give holomorphic dependence of the limit on the load. More generally the same bounds give local boundedness on a ball of the wider boundary-data space and holomorphy on each complex line, hence holomorphy as a map to a smaller fixed strip. Smooth spatial regularity follows by angular differentiation on smaller strips and the evolution equations.

The six load coefficients on every such band are the prescribed $W_i$. The polynomial has Gram residual $O(t^7)$ with all required derivatives, so it satisfies the three evolution equations through order six. The exact solution has its initial Cauchy entries through order six by the cap construction. At each successive order the difference solves the zero-data homogeneous linearized evolution, whose uniqueness follows from the same estimate (or Fourier mode by Fourier mode since its coefficients are independent of angle). Taking the target to be the equator proves the hemisphere statement. Taking any fixed target closer to the south pole proves the stated extension. On each resulting compact material domain these maps are embeddings at sufficiently small load by $C^1$ openness.

## Closing by reflection

For the solution issued from boundary data $v$, denote by $\mathcal T(v)$ its physical vertical coordinate on $z=0$ minus its angular mean there. It is a single periodic function, defined for small data in the above wider-strip space. At $z=0$ the reference has $g_{zp}=0$, $\partial_p g_{zp}=0$, $\partial_z g_{pp}=0$ and $g_{zz}=1$. These facts follow from $\rho'(0)=0$ and the block form of $L$. Exact isometry gives $F_z\cdot F_p=0$ and
$$
 F_z\cdot F_{pp}=\partial_p g_{zp}-\tfrac12\partial_z g_{pp}=0.
$$
If $\mathcal T(v)=0$, the physical equator lies in a horizontal plane. Its reference ellipse has everywhere nonzero planar curvature, which persists for a sufficiently small $C^2$ change. Thus $F_p,F_{pp}$ span the horizontal plane and $F_z$ is a constant unit vertical vector along the equator. Reflect the northern solution in that physical plane and in the material coordinate $z$. The two halves agree in position and first derivative. They also agree through second order directly: $F_{zp}=0$ and $F_{zz}\cdot F_z=\partial_z g_{zz}/2=0$ on the equator, so $F_{zz}$ is horizontal. Alternatively the evolution on a neighborhood across $z=0$ and its uniqueness identify the reflected solution with the smooth continuation. The material reflection preserves the reference metric. Hence the resulting closed sphere is exactly isometric to the same $g$. Conversely the equator of any such reflected gluing is fixed by the horizontal plane reflection, and its trace is constant. This gives necessity and sufficiency for this closure. Sufficiently small closed embeddings obtained this way retain the original strict reach margin by $C^2$ openness of the strict ordered tangent-ball bound on a compact embedded surface.

At the origin $\mathcal T$ has a diagonal linearization in circular angular modes. For $m\ge2$, write $\varphi_m$ for the north-regular homogeneous vertical wave, continued from the circular polar graph to height $z$. The Dirichlet linearization on the disk is rotationally invariant, and $\varphi_m$ cannot vanish at $r=d$ since the homogeneous Dirichlet problem there has trivial kernel. The multiplier is therefore $\varphi_m(z=0)/\varphi_m(r=d)$. In circular meridian notation for the corresponding radial coefficient $f_m$,
$$
 \varphi_m=-\big(\rho f_{m,z}+(m^2-1)\rho_z f_m\big)/m^2 .
$$
This is unchanged for the vertical component by the dual-affine transformation. Its equatorial zero is precisely $f_{m,z}(0)=0$, selecting the even meridian kernel. These identities follow from the three homogeneous circular strain equations in [the finite angular construction](R935-three-mixed-fourth-order-bendings-near-the-certified-octic-double-resonance.md). In particular the two primary indices $3,13$ vanish, and H120 supplies its stated finite complementary gaps.

For the prescribed polynomial boundary data H120's equatorial reflection parity and the jet agreement give $\mathcal T(v(t))=O(t^7)$. The finite H120 result contains neither an inverse estimate on all complementary angular modes nor a vanishing seventh projected coefficient. The theorem above constructs genuine nonlinear fixed-metric hemispheres and identifies the equation for doubling them. An actual nontrivial closed root curve, a uniform macroscopic material displacement and the required fixed-load global refinement are unproved.

The affine graph-Hessian multiplier used at the H120 poles is $\|L_h^{-1}\|^2=\sigma+|q|$. The original octic has $\sigma=21/25$, so its quoted upper bound $1+|q|$ applies. No new scientific numerical calculation enters the continuation or closing argument.
