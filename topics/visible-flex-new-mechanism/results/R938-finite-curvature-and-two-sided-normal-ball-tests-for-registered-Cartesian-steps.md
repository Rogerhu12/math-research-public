# Finite curvature bounds and exact line tests for the registered Cartesian bridge fields

Fix the R938 two-buffer material, the constant cone amplitude and its entire stationary completion. Consider the registered corrections on the two active bridges. At fixed material labels the Cartesian position, tangents and second derivatives of the corrected surface depend affinely on the vector $c$ of 432 spatial coefficients. The formulas below use that property at actual marks. They impose conditions on a finite correction; the original four closed-shell checks and the distinction between a material mesh and a continuous surface still apply.

## A finite convex curvature bound which is sharp at the starting coefficients

Fix an immersed material mark. Choose two principal tangent **coordinate vectors** $v_1,v_2$ for the initial second fundamental form, orthonormal with respect to its initial first fundamental form. Use them as constant vectors in a coordinate patch; no differentiable family of principal directions near the point is required. Put $B_i(c)=X_i(c)$ and $C_{ij}(c)=X_{ij}(c)$ for the first and second directional derivatives along these fixed vectors. At the initial shape $c_0$ the two Cartesian tangents form a matrix $Q=[B_1(c_0),B_2(c_0)]$ with orthonormal columns. Set
$$
 \Gamma_{ij}=Q^t C_{ij}(c_0),\qquad
 H_{ij}(c)=C_{ij}(c)-[B_1(c),B_2(c)]\Gamma_{ij}.
$$
The three vector expressions $H_{11},H_{12},H_{22}$ are affine and $n(c)\cdot H_{ij}(c)=II_{ij}(c)$ whenever the new normal exists. This also explains why one must subtract the **new** tangents with the frozen coefficients. Subtracting the old tangent vectors would introduce spurious normal terms.

Choose a constant $0<\rho\le1$. Impose
$$
 \operatorname{sym}\big(Q^t[B_1(c),B_2(c)]\big)\succeq \rho I.
$$
Then for all $|v|=1$, the dot product of $Qv$ with the new tangent in direction $v$ is at least $\rho$. In particular the mark is regular and its new first fundamental form is bounded below by $\rho^2 I$ in these coordinates.

Write $H_m=(H_{11}+H_{22})/2$, $H_d=(H_{11}-H_{22})/2$. For a unit vector at angle $\theta$ the Hessian remainder is $H_m+H_d\cos(2\theta)+H_{12}\sin(2\theta)$. Let $u_j$ run over the vertices of an even regular polygon circumscribed about the unit disk, with supporting lines at $(1,0)$ and $(-1,0)$. The maximum over the disk of the norm of this affine expression is at most the maximum over those finitely many vertices. Thus the simultaneous constraints
$$
 \|H_m+(u_j)_1 H_d+(u_j)_2 H_{12}\|\le K\rho^2
$$
bound the absolute values of both new principal curvatures by $K$. The matrix inequality and all these second-order-cone constraints are convex in $(c,K)$ for the chosen fixed $\rho$. A different stretch floor can be tried by solving another convex problem. Solving with a jointly variable product $K\rho^2$ does not follow from this claim.

At $c_0$ we have $H_{ii}=k_i n$ and $H_{12}=0$. Since the extreme first coordinates of the polygon are exactly $-1,1$, the upper norm equals $\max|k_i|$. Taking $\rho=1$ gives the true initial curvature. The square already suffices, with four norms $\|H_{11}\pm H_{12}\|,\ \|H_{22}\pm H_{12}\|$. More sides can reduce overestimation away from the initial shape. This result includes a repeated initial eigenvalue and makes no derivative of an eigenvector.

## Necessary and sufficient curvature tests along a measured line

For a candidate spatial correction $c=c_0+\alpha d$, work in the original material coordinates at the mark. Set $T_i=X_i(\alpha)$, $W=T_1\times T_2$, $I_{ij}=T_i\cdot T_j$, $L=W\cdot W=\det I$, and $B_{ij}=W\cdot X_{ij}(\alpha)$. The normal formed with $-W$ gives the same final test. For $L>0$ the principal curvatures are the two eigenvalues of the symmetric matrix
$$
 \mathcal S=I^{-1/2}BI^{-1/2}/\sqrt L.
$$
Consequently, for $K\ge0$,
$$
 \max_i |k_i|\le K\quad\Longleftrightarrow\quad
 M=K^2 L^2 I - B\,\operatorname{adj}(I) B\succeq0.
$$
Indeed $\mathcal S^2\preceq K^2I_2$ is equivalent by congruence to $BI^{-1}B\preceq K^2 L I$, and $I^{-1}=\operatorname{adj}(I)/L$. The three scalar polynomials $M_{11},M_{22},M_{11}M_{22}-M_{12}^2$ must be nonnegative. The entries of $I$ have degree at most two, $L$ at most four and $B$ at most three. The first two tests therefore have degree at most ten and the determinant at most twenty. Checking $L>0$ is essential, including when $K=0$.

## Both ordered normal-ball tests on the same spatial line

For a source at the marked point and a distinct target, set $d_x(\alpha)=X_{\rm target}(\alpha)-X_{\rm source}(\alpha)$. Positions may first be rotated by their actual, possibly different, rigid phase rotations. The displacement is still affine. Fix a radius $\tau>0$ and nonnegative threshold $C$. For $d_x\ne0$ and $L>0$ the two signed inequalities $2\tau(\pm n\cdot d_x)\le C|d_x|^2$ are together equivalent to
$$
 C^2(d_x\cdot d_x)^2 L-4\tau^2(W\cdot d_x)^2\ge0.
$$
This scalar polynomial has degree at most eight. The opposite ordering uses its own normal and its own $L$. The two original signs and both original endpoint labels remain available. At a genuinely distinct pair a zero chord separately violates embedding. A short chord on a shared material chart can be evaluated by the original cancellation-free segment identity. A ratio with an artificially floored denominator does not provide this test.

At frozen binary Cartesian marks and shape increments the polynomial coefficients may be computed in rational arithmetic. Bernstein coefficients on a given step interval can certify the sign of a whole interval; a mixed coefficient hull needs a subdivision or a pointwise decision. An unresolved sign check gives no bound on its unresolved step subinterval. An isolated candidate may still be tested by the original physical observers, with its finite scope recorded. The polynomials test the affine coordinates used to form them. If coordinate or trigonometric enclosures are pending, these tests alone certify neither the rounded floating reevaluation nor every point of the continuous physical surface. A new spatial proposal must still be evaluated on both original material models, both physical meshes, the whole opposite surface and the original closure and hard-end gates.
