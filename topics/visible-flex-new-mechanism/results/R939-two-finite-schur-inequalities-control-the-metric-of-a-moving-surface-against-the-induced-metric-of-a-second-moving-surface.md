# Finite metric bounds for two moving immersions

Let $P_0,P_i\in\mathbb R^{3\times2}$ be the two spatial tangent matrices at the same material point in the same material basis. Let $Y_j=P_j+D_j$ be the actual updated matrices. The reference metric after the update is $G_*=Y_0^TY_0$. Define $L_j=P_j^TP_j+P_j^TD_j+D_j^TP_j$ and fix $0<m\le1\le M$. The two inequalities
$$
\begin{pmatrix}M L_0&Y_i^T\\Y_i&I_3\end{pmatrix}\succeq0,\qquad
\begin{pmatrix}m^{-1} L_i&Y_0^T\\Y_0&I_3\end{pmatrix}\succeq0 \tag{1}
$$
ensure
$$
m G_*\preceq Y_i^TY_i\preceq M G_*.\tag{2}
$$
Both constraints are affine in any common coefficients in which the tangent increments $D_j$ are affine. They can be imposed while moving every physical immersion, including the one that defines $G_*$. If required, $L_0\succeq c P_0^TP_0$ for $c>0$ guarantees that the updated reference remains an immersion wherever the original reference was an immersion.

Indeed, $Y_j^TY_j=L_j+D_j^TD_j$. The first Schur complement in (1) gives (2) on its upper side with the additional margin $M D_0^TD_0$. The second gives (2) on its lower side with the additional margin $D_i^TD_i$. Each discarded margin vanishes to second order at the original immersion. All these matrix inequalities transform by congruence under changes of the common material basis.

## Separation by one spatial vector and one material direction

For a fixed material direction $v$, the upper Schur complement is equivalent to the family of linear cuts
$$
2a\cdot Y_i v-|a|^2\ \leq\ Mv^TL_0v,\qquad a\in\mathbb R^3.\tag{3}
$$
The maximum of the left side is achieved at $a=Y_i v$. At any proposed update take $v$ as a largest generalized eigenvector of $Y_i^TY_i-M L_0$ relative to a fixed positive material form. A positive eigenvalue produces a violated cut (3). Interchanging $0,i$ and replacing $M$ by $1/m$ gives the lower test. Cuts obtained at earlier updates remain valid. Both Schur residuals are re-evaluated on the proposed update. An unsuccessful sufficient test can discard a physically feasible update through the positive margins above.

## Applying the test to moving horizontal sections

For the physical map $(x_h,z)\mapsto ((I+A(z))x_h,z+d(z))$, express the entries of $A$ and $d$ in fixed radial splines. At fixed material coordinates, all three updated position components and their two material derivatives are affine functions of the spline coefficients. Thus (1) applies directly. Splines that vanish on both donor collars preserve their complete spatial jets. Positive lower bounds for the symmetric part of $I+A$ and for $1+d'$ ensure that each horizontal section remains invertible and the heights remain strictly ordered. The actual second form and the full normal tube have separate tests.

The same reference $G_*$ works for every $i$ on which (1) holds, including an entire time interval if the inequalities are enforced there. The choice $m=1-\varepsilon$ and $M=1+\varepsilon$ yields the relative metric error bound $\varepsilon$. A finite set of point and time tests covers only those points and times. A nonlinear update to a material reparametrization requires its actual new tangent columns for a finite test, or the map can be held fixed during the affine physical step. Once a metric is designated for arbitrary refinement, later updates must preserve it or supply a separate estimate with respect to that designated metric.
