# Two moving tangent columns have a first-order accurate finite common-metric test

**已证明（同一候选的有限切向充分检验）；尚未构成完整等距闭族。**

At a regular material site let $U_0,V_0$ have two columns and full column rank. Their row counts may differ. Let $U,V$ be proposed new derivative matrices and $0<a\le b$. The physical target is
$$
 a\,|Vz|\le |Uz|\le b\,|Vz|\qquad(z\in\mathbb R^2).
$$
When a metric or immersion is required, assume $V$ still has full column rank. For $z\ne0$ define $e_U(z)=U_0z/|U_0z|$ and $e_V(z)=V_0z/|V_0z|$. Impose
$$
 |Uz|\le b\,e_V(z)\cdot Vz,\qquad
 a\,|Vz|\le e_U(z)\cdot Uz. \tag{1}
$$
Each is a second-order cone in the entries of the two proposed matrices for a fixed ray. Their intersection guarantees the physical target by Cauchy–Schwarz. At the old pair both scalar inequalities agree with the corresponding physical inequalities, on **every** ray. If the old pair violates a target then the values of the violations still agree there.

The physical upper margin exceeds its inner margin by $b(|Vz|-e_V\cdot Vz)$. The physical lower margin exceeds its inner margin by $|Uz|-e_U\cdot Uz$. For a unit ray and any matrix $M$ equal to $U$ or $V$, put $d=\|M-M_0\|_{\mathrm{op}}$ and $m=\sigma_{\min}(M_0)$. When $d<m$,
$$
 0\le |Mz|-e_M\cdot Mz
 =\frac{|(I-e_M e_M^T)(M-M_0)z|^2}{|Mz|+e_M\cdot Mz}
 \le \frac{d^2}{2(m-d)}. \tag{2}
$$
The denominator is at least $2(m-d)$ because both terms are at least $m-d$. Thus the discrepancy is uniformly quadratic in the actual matrix increments, even if the active generalized eigenvalues coincide or both ends of the target interval are active. This is first-order agreement of the scalar margins and of their worst violations. At a degenerate feasible point it does not, on its own, establish equality of the tangent cones to the two feasible sets. Replacing the unit vectors $e_M(z)$ by one pinned frame across all rays would lose the directionwise identity used in (2).

## A full angular test on a single candidate

Write $D_M=M^TM$, $D_{M_0}=M_0^TM_0$, $S_M=(M_0^TM+M^TM_0)/2$ and $Q_A(z)=z^TAz$. The whole of (1) is equivalent to $S_U,S_V\succeq0$ and nonnegativity on $\mathbb R^2$ of the two binary quartics
$$
 b^2Q_{S_V}^2-Q_{D_U}Q_{D_{V_0}},\qquad
 Q_{S_U}^2-a^2Q_{D_V}Q_{D_{U_0}}. \tag{3}
$$
Indeed the matrix signs supply the signs before squaring. Multiplying the upper inequality by $|V_0z|$ and the lower one by $|U_0z|$ then gives precisely (3). Homogeneity reduces each quartic to the sign of its univariate polynomial at $(1,t)$ and the value at $(0,1)$. Exact root isolation or outward bounds may be used for fixed coefficients. A violating direction gives an ordinary cone (1) in the next working problem. Testing all tangent directions at one material site still leaves the sites between measurements to control.

## An integrable material angle and the physical ordered comparison

For an actual position $X(t,u)$, one periodic degree-one angle $\Theta$ with $\Theta_u>0$, and positive profiles $\lambda(t),p(t)$, take
$$
 U=[X_t\ X_u],\qquad V=\begin{pmatrix}\lambda&0\\p\Theta_t&p\Theta_u\end{pmatrix},
 \qquad a=\sqrt{1-\varepsilon},\quad b=\sqrt{1+\varepsilon}.
$$
These are tangent matrices at the same original label. Their physical target is exactly the relative Loewner comparison with $\lambda^2dt^2+p^2d\Theta^2$. One shared pair of profiles at each physical $t$ is required for every angle, layout and family member being compared. If $p$ is fixed and $X,\Theta,\lambda$ depend affinely on the chosen controls, the whole collection (1) is convex in those controls. Choosing $\Theta$ fixed and varying $p$ works as well. If both $p$ and $\Theta$ vary, or if moving collars multiply the Cartesian controls, the reported finite tests must use the actual products. A Jacobian of those products gives only a local working model.

For an ordered physical comparison at two angles of the same latitude, put
$$
 B_i=\begin{pmatrix}1&0\\ (\Theta_i)_t&(\Theta_i)_u\end{pmatrix},\qquad W_i=[(X_i)_t\ (X_i)_u] B_i^{-1}.
$$
Use the upper test of (1) with $U=W_j$, $V=W_i$ and $b=\sqrt{1+\delta}$. Reversing the sites tests the other ordering. Equation (2) applies to the actual registered tangent columns. The common-metric and ordered tests measure different quantities and can both be retained. For a rigid angular phase family the complete ordered comparison uses every allowed pair of labels at each fixed latitude. For two independently prescribed maps or a fixed phase difference, the paired labels must correspond to that comparison. Positive degree, the physical two-jets at the collars and poles, curvature, and the normal tube remain separate requirements. The quartics do not establish those properties.

This finite test complements the [single material angle with two exact spectral cones](R938-two-second-order-cones-select-one-integrable-angular-clock-on-fixed-physical-latitudes.md). It allows both tangent matrices to change from the measured state and uses no inverse of the new material clock for the common-metric test.
