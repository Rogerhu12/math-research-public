# Vertical height and both rigid collars on the same pre-bent annulus

**Status: proved as an equivalence for sufficiently smooth heights with positive vertical normal.** The existence of a nonconstant height path meeting both rigid collars is open.

Use the fixed smooth annulus of the relative screw construction, including any fixed initial pre-bend. The proofs below also apply to any smooth oriented annulus $A$ immersed by $F_0$, invariant under rotation through $2\pi/q$ about the vertical axis ($q\ge2$), whose upward normal has positive vertical component. It suffices for the horizontal projection to be a local diffeomorphism. Distinct sheets of its image may overlap. Write $x,y,f$ for the three global coordinate functions of $F_0$. The globally defined fields dual to $dx,dy$ commute and will be used for all derivatives. Put $G=1+|\nabla f|^2$, $H=D^2f$, $D=\det H$ and $Lu=\operatorname{cof}(H):D^2u$. Let $A_-,A_+$ denote open collars of the left and right boundary components, with each collar containing a generator of the annulus. Assume the collars respect the cyclic action.

## Exact finite height equation

For a smooth invariant height change $p$, require $p=0$ on $A_-$ and $p=c$ on $A_+$, where $c$ is any spatial constant. In the component of the initial projection require
$$
1-\nabla f\cdot\nabla p > \sqrt G\,|\nabla p|.
\tag{1}
$$
The fixed material metric $g=dx^2+dy^2+df^2$ is realized by a global immersion with height $f+p$, equal to $F_0$ on $A_-$ and an axial rotation followed by vertical translation by $c$ on $A_+$, precisely when
$$
(1-\nabla f\cdot\nabla p)Lp+G\det D^2p+D|\nabla p|^2=0 .
\tag{2}
$$
The angle on the right emerges from horizontal development. A prescribed angle would be a further condition.

Here is the standard height argument and the specialized cancellation. A height $h$ of an isometric immersion satisfies the Darboux equation
$$
\det(\nabla_g^2 h)=K_g\det(g)\,(1-|\nabla_g h|_g^2).
\tag{3}
$$
When the last factor is positive, (3) is equivalent to the flatness of $k=g-dh^2$. For a proof of the local equivalence see Marcus A. Khuri, *On the local solvability of Darboux's equation*, Discrete and Continuous Dynamical Systems, Supplement (2009), 451–456, Appendix. [Author PDF](https://www.math.stonybrook.edu/~khuri/Khuri_AIMS_Darboux.pdf)

Here $\Gamma^k_{ij}=f_k f_{ij}/G$ and $K_g\det(g)=D/G$. At $h=f+p$,
$$
\nabla_g^2h=\frac{1-\nabla f\cdot\nabla p}{G}H+D^2p,\qquad
1-|\nabla_gh|_g^2=\frac{(1-\nabla f\cdot\nabla p)^2}{G}-|\nabla p|^2.
$$
The determinant terms proportional to $(1-\nabla f\cdot\nabla p)^2D$ cancel in (3), leaving (2). Condition (1) selects the initial component of the positivity condition.

On $A_-$, $k=dx^2+dy^2$. The flat Levi-Civita connection of $k$ has trivial linear holonomy around the generator because the single-valued coframe $dx,dy$ is parallel there. It therefore admits a global oriented parallel orthonormal coframe agreeing with $dx,dy$ on the left. Both parallel forms are closed. Their periods vanish because their restrictions to that generator equal the exact forms $dx,dy$. Integrating both, with their constants matched on the left, gives a global horizontal developing map $U$. Then $(U,h)^*g_{\mathbb R^3}=k+dh^2=g$. Conversely any such isometric immersion has a flat horizontal metric while its projection is regular, so (2) follows. On the connected right collar both $U$ and $(x,y)$ develop $dx^2+dy^2$, hence differ by a single orientation-preserving planar rigid motion. The normalized developing map is cyclically equivariant by uniqueness on the left. Its rigid motion on the right therefore commutes with a nonidentity rotation about the projected origin; its translation vector must vanish. This gives the claimed axial pose. The proof holds even if $A_+$ projects with self-overlaps.

For any smooth time family of heights in (1), parallel transport on fixed paths and integration vary smoothly. For strong $C^2$ continuity with minima in (1) bounded away from zero, a height family continuous into $C^2$ also gives continuous $C^1$ horizontal metrics, continuous connection coefficients and a continuous $C^2$ developed immersion, provided flatness and development are justified for each slice (for example each slice is smooth). The two congruent copies related by a fixed screw about the same axis can use these developments and their screw transforms. They agree with the prescribed rigid poses on the two rounded connecting strips. This proves full-metric compatibility on the closed material torus. Injectivity and quantitative reach over any claimed time interval still require verification for the resulting immersions.

## Second-order equation with no missing period tests

If $p(t)=t a+t^2w/2+o(t^2)$ in $C^2$, (2) requires
$$
La=0,\qquad
Lw=-2\{G\det D^2a+D|\nabla a|^2\}.
\tag{4}
$$
Both $a$ and $w$ vanish on the stationary collar and are spatial constants on the moving one. Equation (4) gives the full second condition when the first field is known and equivariant, under the freedom to select the axial angular acceleration. For a direct proof let $V$ be that field, $Z=(P,Q,w)$ the unknown second field and $E_{ij}=-V_i\cdot V_j$, where $V_i=\partial_i V$. Then
$$
\operatorname{sym}\nabla[(P,Q)+w\nabla f]=E+wH.
\tag{5}
$$
The compatibility operator $\operatorname{inc} S=\partial_{yy}S_{11}+\partial_{xx}S_{22}-2\partial_{xy}S_{12}$ satisfies $\operatorname{inc}(wH)=Lw$ and $\operatorname{inc} E=2\sum_{\ell=1}^3\det D^2V^\ell$. Thus
$$
Lw=-2\sum_{\ell=1}^3\det D^2V^\ell .
\tag{6}
$$
The sum in (6) equals the braces in (4). Indeed at any point write the rotational vector of the known first field in Cartesian components $V_x=\Omega\times(1,0,f_x)$, $V_y=\Omega\times(0,1,f_y)$. With $a=V^3$ this gives $\Omega=(a_y,-a_x,\zeta)$ and
$$
V^1_x=-f_xa_x,\quad V^1_y=-\zeta-f_ya_x,\quad
V^2_x=\zeta-f_xa_y,\quad V^2_y=-f_ya_y.
$$
Commutation of mixed derivatives gives $\zeta_x=f_xa_{xy}-f_ya_{xx}$, $\zeta_y=f_xa_{yy}-f_ya_{xy}$. Hence
$$
D^2 V^1=-a_x H-f_xD^2a,\qquad
D^2 V^2=-a_y H-f_yD^2a .
$$
Expanding the two determinants, the mixed term is $(\nabla a\cdot\nabla f)La=0$, proving the assertion.

For global sufficiency in (5), take $S=E+wH$. From $\operatorname{inc}S=0$ the form with components $(S_{12,x}-S_{11,y}, S_{22,x}-S_{12,y})$ is closed. It vanishes on the stationary collar, so its sole period vanishes. Integrate it to $\zeta_2$ with value zero there. The forms $S_{11}\,dx+(S_{12}-\zeta_2)\,dy$ and $(S_{12}+\zeta_2)\,dx+S_{22}\,dy$ are then closed and likewise have zero periods. Their primitives recover the left-normalized $(P,Q)+w\nabla f$. Average over the cyclic group if needed. On the right, for the screw first field $V=(-y,x,k)$, $E=-I$ and $w=b$ is constant. Equation (5) there gives $(P,Q)=-(x,y)+A+\lambda(-y,x)$. Equivariance kills $A$. Subtracting $\lambda V$ from the full second field absorbs the rotation term and changes $b$ by $-k\lambda$. This is exactly the full admissible receiver acceleration. The same result allows a general axial first angular speed by inserting its square in $E$. No positivity or interval-of-existence assertion for (4) or (2) follows from this reduction.

## A finite necessary displacement budget

Continue to use the flat material metric $dx^2+dy^2$ on the actual annulus, with its positive area element. The following criterion also applies when the intermediate horizontal projection folds, because the signed planar area integral still depends only on the boundary. Use Dirichlet energy $\mathcal E(v)=\int_A|\nabla v|^2$, with no factor $1/2$. For vector maps sum the component energies. Let $h_0$ be the harmonic extension of the original boundary values $f$, $\chi$ the harmonic extension of zero on the left and one on the right, and $B$ the complex harmonic extension of zero on the left and $z=x+iy$ on the right. All are uniquely determined on the compact annulus by the material flat metric. Define
$$
C=\mathcal E(\chi)>0,\qquad I=\int_A\nabla h_0\cdot\nabla\chi,\qquad
S=\mathcal E(f-h_0),\qquad J=4\int_A|\partial_{\bar z} B|^2 .
$$
Any isometric immersion fixing the left boundary and rotating the right one through an axial angle $\theta$ with vertical translation $c$ must have
$$
4J\sin^2(\theta/2)+Cc^2+2Ic\ \le S . \tag{7}
$$
Indeed, the squared derivative trace of any exact isometry is the same as for the initial map, so its total energy is $\mathcal E(z)+\mathcal E(f)$. The horizontal and vertical energies are at least the energies of the harmonic extensions of their own boundary values. The latter extensions are $U=z+(e^{i\theta}-1)B$ and $h_0+c\chi$. For every complex map $U$, $\mathcal E(U)=2\int_A\det DU+4\int_A|\partial_{\bar z}U|^2$. Stokes' theorem makes the signed determinant integral depend only on the two boundary curves; rotating either planar boundary about the origin preserves its signed area. Thus the horizontal harmonic extension costs exactly $\mathcal E(z)+J|e^{i\theta}-1|^2$. The vertical energy is $\mathcal E(h_0)+2Ic+Cc^2$, and orthogonality of the zero-boundary remainder gives $\mathcal E(f)-\mathcal E(h_0)=S$. This proves (7).

In fact $J>0$. If it vanished, $B$ would be holomorphic with continuous zero boundary trace on a smooth arc of the left boundary. Extend it by zero across a small arc in a local plane chart; integration by parts against test functions gives distributional $\partial_{\bar z}=0$ since the boundary trace vanishes. Holomorphic uniqueness then forces $B=0$ everywhere, contrary to its nonconstant trace on the right. Optimizing its left side over all real $c$ gives $4J\sin^2(\theta/2)\le S+I^2/C$, including when the vertical receiver pose is not prescribed. Formula (7) holds for any pair of boundary sections within the rigid open collars. Its finite slack and admissible angles depend on this same input; satisfying it would not solve (2).
