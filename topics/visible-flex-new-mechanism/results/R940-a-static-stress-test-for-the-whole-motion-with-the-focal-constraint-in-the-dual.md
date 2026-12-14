# A static stress test for the whole motion with the focal constraint in the dual

**Proved.** Use the [unscaled 142-piece motion](./R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md), its original middle metric $g$ and the [independent static correction criterion](./R940-independent-static-corrections-give-a-whole-motion-by-averaging-signed-distances-in-material-labels.md). The following supremum is the exact cost of a convex sufficient test at a single time. It includes the two-sided focal restriction. It uses no linear right inverse estimate. A second, simpler supremum gives a necessary test even without the convex restriction on the focal data.

Set
$$
 a=.0001,\quad q=.00036,\quad \eta=.35\cdot10^{-6},
 \quad R=.2986653,\quad r=.0003601,\quad \Gamma=(1-\eta)/R .
$$
Freeze any one time, write $X=X_t$, $A=dX$, and $E=X^*e-g$. Use $g$ for norms and tensor pairings, and $d\mu$ its area measure. The star on a **norm** denotes nuclear norm, dual to operator norm. Use the Levi-Civita connection of $X^*e$ on material entries and the ordinary derivative on world entries for $\nabla^X$. Put
$$
 C_X=\nabla^X dX,\qquad \Pi=I-nn^\top
$$
where $n$ is a unit normal of $X$. Thus $\Pi C_X=0$. For each material point define a centrally symmetric convex body of spatial-vector-valued symmetric forms by
$$
 {\cal K}=\{C:\ |n\cdot C(v,v)|+r|\Pi C(v,v)|\le\Gamma
                     \quad (|v|_g=1)\},\qquad
 h(Q)=\max_{C\in{\cal K}}\langle Q,C\rangle .
$$

Take $C^1$ test fields $T,P,Q$ of the following types. The field $T$ is a symmetric two-tensor, $P$ a spatial-vector-valued one-form and $Q$ a spatial-vector-valued symmetric two-tensor. The operators $d^*$ and $(\nabla^X)^*$ are the integral adjoints with the above pairings and measure, with the covariant derivative on one-forms symmetrized before pairing with $Q$. Work in orthonormal frames in products such as $AT$. Let
$$
 \begin{aligned}
 S_t=\sup_{\int\|T\|_*d\mu\le1,\ P,Q}\int\Big(
 &\langle T,E+\tfrac12q^2g\rangle+\langle Q,C_X\rangle-h(Q)\\
 &-a|d^*P|-q\|2AT-P+(\nabla^X)^*Q\|_*
 \Big)d\mu .                                                        \tag{1}
 \end{aligned}
$$
If at **each time** $S_t<.2852\cdot10^{-6}$, there is a motion with all conclusions (2) of the independent static criterion, in particular full relative Gram error below $.948$ ppm at this same fixed $g$, with the required simultaneous geometric bounds. This result gives a test to perform. Its hypothesis has not been verified, and it does not give refinement to zero by itself.

## Meaning and proof of the cost formula

For a correction $H$, write $Z=dH$, $B=\nabla^X dH$. Then $S_t$ equals the infimum over smooth $H$ satisfying
$$
 |H|\le a,\qquad\|Z\|\le q,\qquad C_X+B\in{\cal K}                       \tag{2}
$$
of
$$
 \left\|E+\tfrac12 q^2g+A^\top Z+Z^\top A\right\|_{L^\infty({\rm op})}.
                                                                          \tag{3}
$$
The infimum is unchanged by imposing the three mirror actions, or by making the inequalities in (2) all strict.

First, $\mathcal K$ is compact since positive $r$ controls $|C(v,v)|$, and polarization controls the whole form. The seed is strictly feasible for (2), using the old tube and spectral estimates:
$$
 |C_X(v,v)|\le\frac{1+.000106}{.298773}<3.34738<3.34822<\Gamma,\qquad
 |v|_g=1 .
$$
The pointwise support in (1) is finite dimensional. It is $\Gamma$ times the least sum of nonnegative coefficients in a representation of $Q$ by at most ten terms from
$$
 (\sigma n+r w)\otimes v^\flat\otimes v^\flat,\qquad
 \sigma=\pm1,\quad w\perp n,\quad |w|=1,\quad |v|_g=1 .
$$
Indeed the polar of the convex hull of these terms is $\mathcal K/\Gamma$. Taking the polar again gives the support formula, and in dimension nine an affine dependence eliminates terms until at most ten remain.

Temporarily allow independent fields $H,Z,B$ in $L^\infty$ with the pointwise bounds (2) almost everywhere. Their set is convex and weak-star compact. Boundedness follows from compactness of the sphere and the bound on $C_X$. Closedness follows, for example, by testing supporting scalar inequalities against nonnegative integrable weights in local frames. For any such triple consider the supremum over the test fields of the integral of
$$
 \begin{aligned}
 &\langle T,E+\tfrac12 q^2g\rangle+
 \langle 2AT-P+(\nabla^X)^*Q,Z\rangle\\
 &\hspace{18mm}+\langle d^*P,H\rangle-\langle Q,B\rangle .
 \end{aligned}                                                      \tag{4}
$$
Unrestricted multiples of $P,Q$ force $Z=dH$ and $B=\nabla^X dH$ in distributions for this supremum to be finite. It is sufficient to take symmetric $Q$ because the Hessian of a scalar with a torsion-free connection is symmetric. These identities put $H$ in $W^{2,\infty}$ locally, and hence globally. At such a triple the supremum equals (3), by the duality of operator and nuclear norms and density of $C^1$ tests in $L^1$.

Interchange the infimum of triples and supremum of tests. Here is a direct justification. For a number strictly below the infimum of suprema, the open sets where one test exceeds this number cover the weak-star compact set. Select finitely many tests. Their simultaneous values form a compact convex set in Euclidean space disjoint from the closed orthant where every value is at most the chosen number. Strict separation gives nonnegative weights of sum one whose weighted value is larger throughout. The weighted test is allowed and gives the reverse minimax inequality. The ordinary forward inequality is immediate.

The infimum of (4) can now be taken pointwise. The first two bounds in (2) give the two negative norms of (1). The last gives $\langle Q,C_X\rangle-h(Q)$. The pointwise extrema can be approached by measurable choices, for instance from a countable dense set in local orthonormal material and adapted normal frames with a measurable partition into patches. This proves (1) for the weak derivative class.

To pass to smooth corrections, multiply any feasible $H$ by $1-\delta$ for $0<\delta<1$. This moves all three bounds uniformly into their interiors by strict feasibility at zero. The cost changes by $O(\delta)$. A $W^{2,\infty}$ map has a $C^{1,1}$ representative. Mollify its coordinate expressions on slightly larger patches and add the results using a smooth partition of unity. The first jets converge uniformly. For the second derivatives, the terms from derivatives of the partition tend uniformly to zero after subtracting the identical zeroth and first jets in each partition sum. Each mollified covariant Hessian is an average of nearby covariant Hessians up to a uniformly vanishing error, since the connection coefficients are continuous. The continuous coefficients $g,n,C_X$, boundedness of the Hessians, convexity and the uniform interior margins preserve (2) strictly for sufficiently small smoothing. The same argument gives convergence in (3) for this fixed scaled map. Letting $\delta$ tend to zero proves the asserted infimum. Averaging the map with its transforms by the finite mirror group preserves the constraints and cannot increase (3).

## Cost sufficient for an actual static immersion

Take a smooth equivariant correction strictly inside (2) with cost below the stated threshold. The true Gram defect for $Y=X+H$ differs from the tensor in (3) by $Z^\top Z-\tfrac12q^2g$, of operator norm at most $q^2/2=.0648\cdot10^{-6}$. Thus the full error is strictly below $\eta$, and $Y$ is immersed. As in the [signed-distance proof](./R940-independent-static-corrections-give-a-whole-motion-by-averaging-signed-distances-in-material-labels.md), its compatible normal $n_Y$ satisfies $|n_Y-n|<r$. The second fundamental form in a $g$-unit direction is
$$
 n_Y\cdot(C_X+B)(v,v).
$$
Subtracting the reference connection here only subtracts a derivative of $Y$ tangent to $Y$. The absolute value is at most the defining expression for $\mathcal K$, hence at most $\Gamma\le |dYv|^2/R$. This proves the static focal test. Applying the independent static criterion proves the whole-motion assertion.

## Necessary test with no assumption on the Hessian of the correction

If an arbitrary static correction $Y=X+H$ has $|H|\le a$, $\|dH\|\le q$ and relative Gram error at most $\eta$, then
$$
 \int \langle T,E\rangle\,d\mu
 \le\int\left(
       \eta\|T\|_*+q^2\,{\rm tr}(T_-)
        +a|d^*P|+q\|2AT-P\|_*
          \right)d\mu .                                               \tag{5}
$$
Here $T_-$ is the positive semidefinite negative part. This follows by integrating the strain identity, using the $P$ integration by parts in (4), and $\langle T,Z^\top Z\rangle\ge-q^2\,{\rm tr}(T_-)$. One may use integrable $T$ and integrable $P$ whose distributional adjoint is integrable. With $d^*P=0$ the displacement assumption drops out. In particular (5) can prescribe how much first derivative motion is needed to reach a given Gram tolerance at a fixed pose, regardless of the tube.

For computations on the material rectangle in $(v,\phi)$ one may integrate (5) in coordinate area with the corresponding density conversion. More explicitly choose a matrix $D$ taking material orthonormal components to coordinate components. Thus $A=[X_v,X_\phi]D$. A divergence-free test in this notation is
$$
 P_{\rm coord}=[w_\phi,-w_v]D^{-T}
$$
for a continuous piecewise bilinear spatial potential $w$, because
$$
 \int \langle P_{\rm coord},[H_v,H_\phi]D\rangle\,dv\,d\phi
 =\int (w_\phi\cdot H_v-w_v\cdot H_\phi)\,dv\,d\phi=0
$$
when the boundary terms vanish. For the octant of the three-mirror sphere one can set the horizontal components of $w$ to zero on the waist, $w_x,w_z$ to zero on $\phi=0$ and $w_y,w_z$ to zero on $\phi=\pi/2$. The displacement on these mirror edges is in the corresponding coordinate plane. At $v=1$ the displacement is a constant vertical vector, and $w_z$ has equal values at the two ends. Internal terms cancel by continuity of the tangential traces. This proves the rectangle version directly, including at the polar edge. The numerical [rotated-gradient test](../scripts/r940_rotated_gradient_stresses_for_the_original_middle_and_independent_static_corrections.py) uses these boundary data and ordinary quadratures. Equation (5) concerns actual integrals.
