# A finite Cartesian curvature bound that allows tangential acceleration

The 52-operation two-field shell on the fixed `800b` material gives a concrete reason to control the complete step. On its two working grids a common finite displacement at fraction $0.46$ would have reduced the relative Gram maxima below $0.58$, but its two curvature factors exceeded $25$ and $9$. This result gives convex constraints on the same Cartesian coefficients as the Gram constraints. It uses the curvature-cone argument from [R938](R938-finite-curvature-and-two-sided-normal-ball-tests-for-registered-Cartesian-steps.md) with a bound on the change of the actual tangent plane. The curvature test below is an inequality on a finite displaced surface at the given material point.

## The old tangent frame and the actual displaced normal

At a regular point of a $C^2$ reference immersion choose positively oriented old orthonormal material directions $v_1,v_2$. Write $e_i=dX_0(v_i)$, $n_0=e_1\times e_2$. Extend the $v_i$ with constant coefficients in any smooth chart to evaluate derivatives at that point. For the true finite Cartesian candidate $Y$, set
$$
T_i=dY(v_i),\quad E_{ij}=T_i\cdot e_j,\quad z_i=T_i\cdot n_0,\qquad
H_{ij}=\partial_{v_i}\partial_{v_j}Y-\sum_k\Gamma^k_{ij}T_k .
$$
Here $\Gamma^k_{ij}$ are the old tangential coefficients in these coordinates, held fixed. All entries are affine for a Cartesian displacement affine in its coefficients. The true new second form equals $n\cdot H_{ij}$, since $n$ is perpendicular to both new tangents. At zero displacement $H_{ij}$ is the old second form times $n_0$.

Fix $r>0$, $t\ge0$. Require $\operatorname{Sym} E\succeq rI$ and $|z|\le rt$. Then $\sigma_{\min}(E)\ge r$ and $\det E>0$ (apply the same positive symmetric-part bound along the segment from $rI$ to $E$). In the old frame the new oriented normal is
$$
n=\frac{(-E^{-1}z,1)}{\sqrt{1+|E^{-1}z|^2}} .
$$
Its tangential projection has length at most $q=t/\sqrt{1+t^2}$. In the same frame $I_Y=EE^T+zz^T\succeq G_*= E+E^T-I$, by expanding $(E-I)(E-I)^T+zz^T$. This affine lower bound retains the first-order change of length in each direction.

## A finite collection of matrix inequalities

Write $A_{ij}=n_0\cdot H_{ij}$, $B_{ij}=e_1\cdot H_{ij}$, $C_{ij}=e_2\cdot H_{ij}$. Take $N\ge3$ equally spaced unit vectors $a_j$ on the circle and set $s=q/\cos(\pi/N)$. For both signs require
$$
 \pm A+s(a_{j1}B+a_{j2}C)\preceq K G_*\qquad (j=0,\ldots,N-1).
$$
These are affine two-by-two matrix inequalities. The regular circumscribed polygon with vertices $a_j/\cos(\pi/N)$ contains the unit disk. Evaluating on $v$ and taking the maximum over vertices gives
$$
 |v^T A v|+q\sqrt{(v^T B v)^2+(v^T C v)^2}\le K v^T G_* v .
$$
The normal formula bounds $|n\cdot H(v,v)|$ by its left-hand side. As $G_*\preceq I_Y$, the absolute normal curvature in every material direction is at most $K$. At the old surface $B=C=0$, $E=I$, $z=0$, and the largest required $K$ is exactly the old largest absolute principal curvature. This conclusion applies to all tangent directions at each included point. A finite list of points leaves spatial coverage between them open.

The two-plane angle hypothesis allows finite acceleration along the original tangent plane without charging it as normal curvature in full. If the target tolerance for a proposed step is smaller than the current curvature, zero coefficients can violate this prescribed target. Actual trial scores, residuals of the conic model, and any complete spatial coverage must then be reported separately. A frozen $K$ based on a sampled starting diameter is a proposal radius. The rolling-ball fraction required by the problem is re-evaluated using the actual phase-zero diameter of the new candidate.

## Simultaneous control of the three Gram entries

In a fixed target-orthonormal frame write the candidate tangent matrix as $T$ with two rows and the old thin polar factor as $U$, so $UU^T=I$. The already established upper singular-value and lower polar bounds $\|T\|_{\rm op}\le\sqrt{1+\eta}$ and $\operatorname{Sym}(TU^T)\succeq\sqrt{1-\eta}I$ imply $(1-\eta)I\preceq TT^T\preceq(1+\eta)I$ at the point. The current program combines their supporting cuts with the curvature bounds, the signs of both rolling-ball witnesses and the two rigid-registration components on two meshes. The angle polygon encloses all directions in the old tangent plane. Material nodes, time values, finite phase partners and a separate held-out grid retain their own scopes. Every selected trial is a single spatial surface on both hemispheres with the same material metric and with independently evaluated six derivatives and cap joins.
