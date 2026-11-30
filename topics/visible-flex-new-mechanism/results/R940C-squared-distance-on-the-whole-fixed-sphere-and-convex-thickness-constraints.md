# Squared distance on a closed fixed material with a convex sufficient thickness bound

Let $(M,g)$ be an oriented material sphere with a fixed metric. Initially assume $g$ is $C^3$ and $w$ is $C^3$. Define
$$
R=\sqrt{2w},\qquad b^2=2w-|\nabla_gw|^2,\qquad
B=\nabla^2_g w-g,\qquad h=B/b,\qquad
e=\det_g B-K_g b^2 .
$$
Throughout $b>0$ is the positive square root. The sign convention is $II_{ij}=N\cdot D_iD_j X$, so for an outward round sphere $II$ is negative definite. Where curvature of an auxiliary metric is used classically one may take smooth inputs. Patchwise qualifications and the actual marked grip are described below.

### 1. Exact reconstruction and the defect before compatibility

The squared-distance equation and its reconstruction on a simply connected disk are proved in [R352, The scalar boundary-value problem](../../visible-flexible-closed-surface/results/R352-complete-Smyth-disk-and-exact-free-receiving-boundaries.md). Keep the error term in its same diagonal-frame calculation. In any coordinate frame one obtains
$$
\nabla_i b=-h_{ij}w^j,\qquad
K_g-\det_g h=-e/b^2,\qquad
b(\nabla_i h_{jk}-\nabla_j h_{ik})
 =(K_g-\det_g h)(g_{ik}w_j-g_{jk}w_i).                 \tag{1}
$$
Indeed in an orthonormal frame diagonalizing $h$, the commutator on $dw$ has entries $(K_g w_2,-K_g w_1)$. The corresponding product term has entries $(\det_g h\,w_2,-\det_g h\,w_1)$. Taking the difference proves (1) without differentiating $e$.

If $e=0$, use the Gauss--Weingarten connection on the oriented rank-three metric bundle $TM\oplus\mathbb R$. Equations (1) express precisely its vanishing curvature. Parallel transport from a single anchor gives a global oriented trivialization because $M$ is simply connected. The target-valued tangent one-form is closed by torsion-freeness and the symmetry of $h$. Its path integral gives $X$ unique up to a rigid motion once the anchor is chosen. This argument uses local tangent frames and the global rank-three connection; it does not require a global tangent frame on the sphere. The identity from R352,
$$
 d\{dX(\nabla_gw)+bN\}=dX,
$$
fixes the translation so $X-c=dX(\nabla_gw)+bN$ for any specified physical center $c$. In particular $|X-c|=R$ and $(X-c)\cdot N=b$ everywhere.

There is a useful independent reconstruction. Set
$$
 q=(g-dR\otimes dR)/R^2.
$$
This is positive definite since $|\nabla_gR|^2=1-b^2/R^2$. Regard the graph of the function $R$ as a surface in the metric cone $d\zeta^2+\zeta^2 q$. It has induced metric $g$. The Hessian of $\zeta^2/2$ in the cone is its metric. Restriction to the graph shows its second fundamental form, oriented towards increasing $\zeta$, is $h$. Radial two-planes in the cone have zero sectional curvature; the angular plane has curvature $(K_q-1)/R^2$. These identities follow from $\overline\nabla_U\partial_\zeta=U/\zeta$ and $\overline\nabla_U V=\nabla^q_U V-\zeta q(U,V)\partial_\zeta$ for angular lifts. The oriented projection of a graph unit tangent area element onto the angular plane has magnitude $b/R$. Thus the Gauss equation gives
$$
 K_q=1-R^4 e/b^4.                                      \tag{2}
$$
For a smooth exact root the compact simply connected metric $(M,q)$ has constant curvature one; its developing local isometry is a covering of the round sphere and hence a global isometry $P:M\to S^2$. The map $X=c+RP$ is an embedded radial graph with induced metric $g$. Conversely, central projection of any positively supported realization gives that same $q$. This also follows directly from differentiating $X=c+RP$.

### 2. A convex domain for the exact scalar equation

Fix $r>0$. The following constraints on $w$ and its original material derivatives are convex:
$$
 |\nabla_gw|^2+r^2<2w,\qquad
 |\nabla_gw|^2+r^2\big(\nabla^2_gw[v,v]-1\big)^2<2w
 \quad\hbox{for every } |v|_g=1 .                       \tag{3}
$$
The left sides are squared norms of affine maps of the jet, plus a constant in the first inequality. They can be imposed by second-order cones. The first gives $b>r$. The second, in every tangent direction, gives $r\|h\|_{\mathrm{op},g}<1$. On an exact root these are the actual support and principal-curvature bounds. Apply the previously established common-star-center argument: every offset $X+sN$, $|s|\le r$, remains a regular immersion with radial support of one sign. Its radial projection is a covering of degree one. On a fixed ray the radial coordinate increases strictly with $s$, so the signed layers are disjoint and the normal tube is injective. Consequently $\operatorname{reach}X(M)\ge r$. Compact strict margins in (3) suffice for this closed interval.

Use $r\ge0.1D_0$ for the actual whole initial diameter. A fully scalar stronger choice is any $D_*$ satisfying $w\le D_*^2/8$, which implies $D_0\le2\max R\le D_*$. This last linear bound on $w$ is optional. A candidate may instead obtain a sharper diameter from its reconstructed positions.

The scalar equation on any affine space of actual potentials is exactly quadratic. In an orthonormal frame, for a variation $z$ and $B_z=\nabla^2_gz$, the linear term is
$$
 De[z]=\operatorname{cof}(B):B_z-2K_g(z-\nabla_gw\cdot\nabla_gz).
$$
The quadratic term along $w+\lambda z$ is $\lambda^2(\det_g B_z+K_g|\nabla_g z|^2)$. Thus the squared scalar error on a fixed finite rule is quartic along a line; along that same line (3) is an intersection of convex quadratic inequalities. These facts do not assert existence or convergence for mixed-sign $K_g$.

### 3. Matching the marked grip and transporting the family

On a smooth open part of the prescribed fixed grip impose the actual function $w_H=|X_H-c|^2/2$ and choose its known oriented position frame. If its support is positive, the reconstructed form agrees there with the prescribed form. Uniqueness of the frame integration and the translation above give equality of the full physical maps on the connected overlap. For a marked $C^2$ disk one can instead solve on the complement of a smaller open disk, including an annulus of smooth prescribed data in the overlap. The complement is itself a disk. Glue the two equal maps in that overlap and retain the original $C^2$ marks verbatim. Piecewise smooth free patches must have a single two-jet at each seam; the rank-three connection then glues by its actual coordinate transitions. A piecewise-flat connection argument requires matching tangential connection traces. In particular the noncharacteristic two-trace shortcut is available only under the specific hypotheses of [R356](../../visible-flexible-closed-surface/results/R356-squared-distance-traces-and-complete-two-jet-seam-matching.md). The same prescribed open planar collar is used here in the R940C normalization.

For R940C the moving part at yaw $\beta$ is $Q_{-\beta}X(t,p+\beta)$. Its metric is invariant under the complete circle action. On the prescribed planar overlap the two rotations cancel pointwise. The full phase family is continuous in $C^2$ and the static marked disk stays fixed. Choose the phase center $c_\beta=Q_{-\beta}c$. The support and curvature bounds on the moving part then follow from (3) for every phase. On every static grip point check additionally
$$
 X_H\cdot N_H-c_z(N_H)_z-|c_{xy}|\,|(N_H)_{xy}|>r
$$
and the actual grip-curvature bound. These suffice for the common-star-center theorem separately at each phase. The given marks may establish a strictly positive rigid-motion-quotiented separation once the shape actually changes. The required macroscopic Hausdorff displacement still requires an independent physical witness or verified bound.

On the planar upper band there are admissible nonrotational scalar data already before the curved shoulder. In Cartesian plane coordinates $(x,y)$ of the registered disk at height $Z_H$, set $w=|(x,y,Z_H)-c|^2/2+f(x)$ with $f=0$ on the grip interval. Then $B=f''\,dx^2$, $\det_g B=0=K_g$, and
$$
 b^2=(Z_H-c_z)^2+2f-2(x-c_x)f'-(f')^2 .
$$
Within the positive-support region the sole nonzero principal curvature is $f''/b$. Smooth flat-at-the-grip profiles may be supported independently in the two outer side bands. They are genuine boundary data with both traces for the curved continuation. Their precise size and sign must suit that continuation. The planar calculation does not solve the adjoining mixed-curvature disk.

### 4. A meridian reconstruction error estimate

On a smooth radial chart $g=ds^2+D(s)^2dp^2$, anchor an orthonormal triad along the starting ring with the prescribed angular connection. Integrate the trial Gauss--Weingarten connection in $s$ exactly, including its trial $h$ from $w$. For the angular derivative of this actual transported frame the discrepancy from the prescribed angular connection has norm bounded by the integral of the connection curvature. Indeed differentiating the radial transport equation gives a commutator with the skew radial connection plus the curvature matrix. Conjugating by its orthogonal transport integrates the latter without exponential growth. In the operator norm of the skew matrix, (1) bounds the discrepancy by
$$
 J(s,p)=\int_{s_0}^{s} D(\sigma)\frac{|e|}{b^2}
                  \sqrt{1+|\nabla_gw|^2/b^2}\,d\sigma
$$
for increasing $s$. For reverse integration use the absolute path integral. The three entries of the curvature two-form in an orthonormal basis are the Gauss error and the two Codazzi errors. Their Euclidean norm gives the displayed integrand.

Construct the actual position by applying the transported triad to the components of $(\nabla_gw,b)$ and adding $c$. The radial derivative equals the transported unit meridian exactly. By (1)'s first identity the angular derivative differs from the nominal transported $D e_2$ by at most $\sqrt{2w}\,J$. If $\epsilon=\sqrt{2w}\,J/D$, the relative operator-norm Gram error on that chart is at most $2\epsilon+\epsilon^2$. The estimate applies with true continuous $e,b$ and exact transport from a compatible ring. It does not grant a seam, circle closure at a polar point, second derivatives, or a normal-tube certificate for an approximate realization; those must be addressed on its actual recovered positions. In particular a physical donor's normal support computed using its induced metric $h_{\mathrm{actual}}$ and the scalar $b$ computed using the proposed $g$ agree automatically only at an exact isometry. Finite tests record both.

