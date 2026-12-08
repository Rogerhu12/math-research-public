**Proved.**

# A variable normalized second form integrates an entire marked closed sphere

Let $(M,g)$ be a connected compact smooth oriented sphere and let $F_0:M\to\mathbb R^3$ be a smooth embedding with signed second form $B$. In this result all prescribed tensors and scalar fields are smooth, including at a parabolic point and at an umbilic. Write $\det_g$ and $\operatorname{cof}_g$ in an orthonormal tangent frame. For any symmetric tensor $A$ and covector $w$, set $(w\wedge A)_{ij,\ell}=w_i A_{j\ell}-w_j A_{i\ell}$.

Suppose $L$ is a global symmetric Codazzi tensor, $\operatorname{cof}_g B:L=0$, and there are smooth real functions $f,k$ on the entire sphere satisfying

$$
\det_g L=k\det_g B,\qquad 2\,df\wedge L=-dk\wedge B,\qquad 2k\,df\wedge B=dk\wedge L.
$$

For any interval about zero on which $D=(1+tf)^2+kt^2>0$ everywhere, put

$$ B_t=((1+tf)B+tL)/\sqrt D. $$

Then $(g,B_t)$ is realized by a smooth time-dependent family of global immersions $F_t$, with $F_{t=0}=F_0$ and $\dot B_0=L$. A possibly shorter interval consists of embeddings. This prescription uses a fixed metric. It changes the marked immersion to first order whenever $L$ does not vanish identically. To deduce motion of unmarked images one must additionally quotient by the intrinsic isometry group of $g$. On a metric with discrete isometry group a continuous nonconstant marked branch cannot consist solely of copies of the initial image. There is no quantitative lower bound on amplitude from short-time existence.

Indeed for $a=1+tf$, bilinearity of the two-dimensional determinant, the linearized Gauss equation, and $\det_gL=k\det_g B$ give $\det_g(aB+tL)=D\det_g B$, including at parabolic points. Set $C_t=\nabla_i(B_t)_{j\ell}-\nabla_j(B_t)_{i\ell}$. Since $B,L$ are Codazzi, multiplying $C_t$ by $2D^{3/2}$ gives

$$ -a t^2(dk\wedge B+2df\wedge L)+t^3(2k\,df\wedge B-dk\wedge L). $$

Both coefficients vanish. Gauss and Codazzi integrate by the usual flat moving-frame connection on $TM\oplus\mathbb R$ and its closed position one-form on the simply connected sphere. Fixing one frame and one point makes the solution smooth in $t$ by parameter dependence of parallel transport. On a nonsimply connected surface trivial rotational **and** translational holonomy for all chosen times must be imposed separately. Compactness and $C^1$ stability of embeddings give the short embedded interval. A strict initial lower bound for reach persists with any specified smaller bound under a sufficiently small $C^2$ perturbation, as seen on the compactified two-point normal-ball criterion. Neither this qualitative interval nor its construction supplies either requested macroscopic witness.

A practical early compatibility check uses an existing fixed-metric jet
$B(t)=B+tL+t^2L_2+t^3L_3+O(t^4)$. In the displayed time normalization the necessary conditions are

$$ L_2=-fL-kB/2,\qquad L_3=(f^2-k/2)L+fkB. $$

If one reparametrizes time preserving the initial speed, the second coefficient only acquires a spatially constant multiple of $L$. Thus any component of $L_2$ transverse to $\operatorname{span}\{B,L\}$ already rules out extending **that chosen jet** through this ansatz. A given first-order bending may have a different admissible second-order jet. With rank-one $B$ and kernel $v$, the two determinant equations give $L(v,\cdot)=0$; division by $\det_g B$ would lose precisely this test. Where $B$ and $L$ are invertible, one may recover $dk$ and then $df$ from the first one-form equation and check closedness and matching across singular loci. The theorem needs a globally smooth pair, not a quotient reconstructed only on regular cells.

No new development solve is needed to apply the jet check. If the saved world field is $F_0+tU+t^2V$ with first form stationary through second order, covariant Hessians below use the initial metric. The first normal variation $n_1$ is tangent and is defined by $\langle n_1,dF_0\rangle=-\langle n,dU\rangle$. Thus

$ L_{ij}=n\cdot\nabla^2_{ij}U,\qquad (L_2)_{ij}=n\cdot\nabla^2_{ij}V+n_1\cdot\nabla^2_{ij}U-\tfrac12|n_1|^2 B_{ij}. $

These formulas follow by expanding $N_t\cdot\nabla^2 F_t$ and $|N_t|^2=1$; they apply to Taylor coefficients, with the factor $1/2$ already contained in $V$.

Its local relation to deformations preserving a conjugate net can be seen without any global extension assumption. Where $B$ is nonsingular and $B^{-1}L$ has distinct real eigenvalues $\pm a$, its two eigenline fields give local coordinates $x,y$. Both forms are diagonal in these common conjugate coordinates and $k=-a^2$. The equations become $f_x=-a_x,\ f_y=a_y$. Thus $f+a=V(y)$ and $f-a=U(x)$. The diagonal multipliers for $B_t$ are exactly $\sqrt{(1+tV(y))/(1+tU(x))}$ and its inverse on the interval containing zero. This is the classical separated local form; the tensor formulation keeps the extension through parabolic and umbilic points explicit. A closed-sphere application must supply the actual global Codazzi field and scalar primitives, the whole embedded time interval, its reach, and its two displacement witnesses at the same phase. No such full-size numerical or exact realization is asserted here.

The local classical setting of deformations preserving a conjugate net goes back to K. M. Peterson, *Matematicheskii Sbornik* 1 (1866), 391–438. [Primary paper](https://www.mathnet.ru/eng/sm3271)


## The actual spatial four-jet on its complete unit spherical disk

The [certified R938 closed four-jet](R938-a-certified-nonrigid-fourth-order-spatial-jet-on-one-thick-closed-material.md), blob `e17e2de7fd3ca70a6131b3301b969bdaac1ff66c`, has a genuine unit round disk at its pole. There the first tensor $L$ has eigenvalues $\pm c(1+\rho^2)^2$ for nonzero constant $c$ and stereographic radius $\rho$. Its zero/nonzero assertion is exact: the regular disk match gives $F+2A=0$ at the rim, and $A=0$ would set both homogeneous ODE coordinates to zero there, contrary to initial $(1,0)$ and linear-ODE uniqueness on the compact annulus.

On this disk $B$ is the metric up to choice of global normal sign. The linear Gauss equation makes $L$ trace free. The Codazzi equations for a trace-free tensor are the Cauchy–Riemann equations for its quadratic differential $q(z)\,dz^2$. The round conformal factor and the displayed eigenvalues give $|q(z)|$ constant and nonzero. Hence $q$ is constant. Rotate the Cartesian stereographic axes to its eigendirections. The separated equations above require $a_{xy}=0$, whereas $a=c(1+x^2+y^2)^2$ gives $a_{xy}=8cxy$. A single interior point with $xy\ne0$ contradicts the necessary equation. This excludes the normalized family for the certified R938 **first** bending, regardless of which admissible higher coefficients one tries. The proof uses the smooth open spherical disk only; the initial sphere in the four-jet theorem need only have the regularity stated there. Other ways of extending the R938 four-jet remain open.

There is a positive prescription for replacing this incompatible polar first field. On any nonflat round disk with $q\ne0$ choose a natural complex coordinate $w=x+iy$ with $q\,dz^2=dw^2$. Up to positive normalization the metric is $C a^{-1}(dx^2+dy^2)$. Separability gives $a=U(x)+V(y)$ with $a>0$. Constant Gauss curvature $K$ imposes
$$ (U+V)(U''+V'')-(U'^2+V'^2)=2CK(U+V). $$
If $U'$ and $V'$ are both nonzero on a rectangle, mixed differentiation gives $U'''=\lambda U'$ and $V'''=-\lambda V'$ with a constant $\lambda$. Write $U''=\lambda U+D$ and $V''=-\lambda V+E$. Integrating once and substituting reduces the left side to $(E-D)(U-V)$ plus a constant. Differentiation in $x$ and $y$ then gives $E-D=2CK$ and $D-E=2CK$, a contradiction. Thus on any connected such coordinate rectangle at least one summand is constant. For $K=1$ a concrete admissible choice is the off-axis spherical Mercator coordinate $w=\log M(z)$, with $M$ the stereographic expression of a spatial rotation and its zero and pole outside the closed cap. Then the round metric is $\operatorname{sech}^2x\,(dx^2+dy^2)$, so $a=C\cosh^2x$ obeys the exact separated equations. In particular the polar point itself need not be a singular coordinate. This compatible polar tensor belongs to the previously available off-axis spherical cap geometries. Closing its *same tensor data* across a thick complete annulus remains the new global requirement; an arbitrary least-squares annular correction does not provide it.
