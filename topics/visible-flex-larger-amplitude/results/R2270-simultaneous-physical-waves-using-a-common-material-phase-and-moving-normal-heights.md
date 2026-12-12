# R2270. Simultaneous physical waves using a common material phase and moving normal heights

**Theorem.** Let $P_t$ be immersions of a closed oriented material surface on a compact time interval containing zero, continuous in spatial $C^2$. Use finitely many material charts, smooth phases $\phi_i$ with $\ell_i=d\phi_i\ne0$, and smooth time-independent amplitudes $a_i$ compactly supported in the charts. On neighborhoods of the supports assume spatial smoothness with continuous derivatives through order five. Write $B_t$ for the moving second form. Choose $v_i$ spanning $\ker\ell_i$ locally. Require
$$
 B_t(v_i,v_i)\ne0
$$
at all times on each support. Put $r_{it}=B_0(v_i,v_i)/B_t(v_i,v_i)$. Use a continuous choice of unit normal. These are ratios of **second forms on the identical material vector**, without dividing by the moving squared length.

There exist physical movies $Y_t$ with
$$
 \begin{aligned}
 G(Y_t)-G(Y_0)&=G(P_t)-G(P_0)+
 \epsilon\sum_i a_i^2(r_{it}^2-1)\,\ell_i^{\otimes2}
       +O(\epsilon^{5/4}),\\
 \|Y-P\|_{C^2}&=O(\epsilon^{1/4}),\quad
 \|Y-P\|_{C^1}=O(\epsilon^{1/2}),\quad
 \|Y-P\|_{C^0}=O(\epsilon^{3/4}).
 \end{aligned}
$$
These orders use a single small parameter, uniformly including $t=0$. An additional $\epsilon V_t$ with $V$ continuous in spatial $C^2$ adds $\epsilon(J_{P_t}V_t-J_{P_0}V_0)$ to the leading difference. The waves may overlap arbitrarily. This applies in positive as well as negative curvature. A single weight $a_i^2$ serves all times. **The initial position changes**. This is a design result before freezing a new input, not a refinement on a previously fixed metric.

### Noncharacteristic combinations

Use a fixed smooth material norm. Choose constants $\lambda_i>0$ successively increasing and put $\psi_i=\lambda_i\phi_i$, $k_i=d\psi_i$. In addition to the original phases require all $k_i\pm k_j$ to be noncharacteristic on the overlap of their supports for all times, meaning nonzero with nonzero second form on their kernel. This is possible: after division by the larger constant these two directions approach the new $d\phi_i$ up to sign uniformly. The latter has a strict margin on its compact spacetime support. The doubles $2k_i$ also qualify. Constants may be large but are fixed independently of $\epsilon$.

In a chart with noncharacteristic $k$ every symmetric tensor $M$ has the unique representation
$$
 M=-2b B_t+k\otimes z+z\otimes k .
$$
Indeed on a nonzero $v\in\ker k$ take $b=-M(v,v)/(2B_t(v,v))$. The remainder vanishes on $v,v$, so it determines $z$ uniquely. This inverse is smooth on the indicated data. If $M(v,v)=0$ only the tangential term is needed.

### Leading and quadratic cells

Use formal angles $\theta_i$, evaluated finally at $\psi_i/h$. Write $d_f$ for differentiating these angles with $d_f\theta_i=k_i$, keeping slow data fixed. Let
$$
 W_t=\sqrt2\sum_i \frac{a_i r_{it}}{\lambda_i}\sin\theta_i,\qquad
 Q_t=\sum_i a_i^2r_{it}^2\,\ell_i^{\otimes2}.
$$
Throughout use the chosen normal $n_t$.

The tensor $2(W_tB_t-W_0B_0)$ has vanishing transverse entry for each of its own sine modes by the choice of $r_{it}$. Integrate the corresponding $z$ terms mode by mode in the angle, with zero mean, obtaining a periodic covector $Z_t$ with $Z_0=0$ and
$$
 d_f Z_t+(d_f Z_t)^T-2W_tB_t=-2W_0B_0 .
$$
Thus the entire order-linear oscillating tensor is common to every section.

The constant Fourier coefficient of $d_fW_t\otimes d_fW_t$ is $Q_t$. All other terms have phases $2\theta_i$ or $\theta_i\pm\theta_j$. For each such term in $Q_t-d_fW_t\otimes d_fW_t$ use the full inverse above, multiplying $b$ by its trigonometric factor and $z$ by the zero-mean primitive of that factor in the combined angle. Summing yields a scalar $U_t$ and a covector $T_t$ with
$$
 d_f T_t+(d_f T_t)^T-2U_tB_t+d_fW_t\otimes d_fW_t=Q_t.
$$
All identities are pointwise and remain valid after the angles are evaluated. No independence of phase averages on the material surface is used. Each product term is supported on its own overlap. The inverses there are taken on slightly larger open neighborhoods, so all coefficients extend by zero.

### Finite-scale position

To see the orders explicitly, use $c=\epsilon^{1/4}$ and $h=\epsilon^{1/4}$, so $c^2h^2=\epsilon$. With sharp taken in the actual moving Gram, set
$$
 Y_t=P_t+h^2(c W_t+c^2 U_t)n_t+
 h^3dP_t\big((c Z_t+c^2 T_t)^\sharp\big).
$$
Differentiating gives the first-order normal derivative $h(c\,d_fW_t+c^2 d_fU_t)n_t$. To order $h^2$ the remaining tangent terms give the symmetrized fast derivative of the covector and the normal height times $-2B_t$ in the Gram, as in R2238. The slow derivative of the height is normal. Consequently the total metric is
$$
 G(P_t)-2ch^2 W_0 B_0 + c^2 h^2 Q_t + O(c^3h^2+c h^3).
$$
At this scaling the **slow tangential derivative $c h^3$ is of the same size as the target**, so the leading cell alone would not suffice. We remove it as follows.

For $D_t=dP_t(Z_t^\sharp)$ and the ordinary ambient slow derivative holding the angles fixed, form
$$
 M_t=-2\operatorname{sym}\langle dP_t,d_s D_t\rangle .
$$
It contains only the original single modes. Invert each with its noncharacteristic $k_i$ as above, giving $U'_t,T'_t$ with $d_f T'_t+(d_f T'_t)^T-2U'_tB_t=M_t$. Add to the position
$$
 c h^3 U'_t n_t+c h^4dP_t((T'_t)^\sharp).
$$
This cancels the entire $c h^3$ term. Indeed the other slow linear term from the height is normal and its term from differentiating the normal was already included in $-2W_tB_t$. The remaining metric terms are bounded by a constant times $c^3h^2+c^2h^3+ch^4$: these cover higher products of fast normal derivatives, slow derivative cross terms, and the next linear slow derivatives. The derivatives of all coefficients needed here are uniformly bounded for the fixed finite list. At $c=h=\epsilon^{1/4}$ each of these errors is $O(\epsilon^{5/4})$. Subtract the equation at zero to cancel the common oscillation exactly. Two spatial derivatives cost at most $O(c)$, one costs $O(ch)$, and the value costs $O(ch^2)$. This proves the theorem.

For a single phase the leading tensor is directed by the inverse square of the transverse second form. For a collection the denominators of the mixed modes and all slow derivatives affect the finite-scale constants. A pointwise fit of the indicated sum without those constants is a diagnostic only. A zero of a transverse second form at even one time can invalidate a proposed shared wave.
