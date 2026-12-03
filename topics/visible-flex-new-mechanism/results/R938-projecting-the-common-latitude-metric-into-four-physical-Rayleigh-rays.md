# Eliminating the two entries of the common metric at one material latitude

Fix a physical radial label. Include every observed material angle from every layout containing that label, or any compact collection of material angles with continuous data. Fix a positive diagonal reference matrix and whiten all matrices by the same diagonal congruence. In these coordinates let $U_i$ be the upper Gram matrix at label $i$ and $L_i$ its lower matrix. For an affine Cartesian step with tangent matrices $J_i$ and $D_i$, one may take
$$
 U_i=(J_i+D_i)(J_i+D_i)^T,\qquad
 L_i=J_iJ_i^T+J_iD_i^T+D_iJ_i^T .
$$
Then $L_i\preceq U_i$. A positive definite true Gram admits a common diagonal comparison with error at most $0\le e<1$ whenever there is a diagonal $H$ such that
$$
 U_i\preceq(1+e)H,\qquad (1-e)H\preceq L_i\quad\hbox{for all }i.
$$
For a fixed position one can instead set $U_i=L_i$ equal to its true Gram. The same condition is then necessary and sufficient. With positive definite $U_i$, the first inequality ensures $H\succ0$.

## One scalar convex minimization

Let $P=\operatorname{diag}(1,0)$ and write $H=aI+bP$. Put
$$
 A(b)=\max_i\lambda_{\max}\big(U_i-(1+e)bP\big),\qquad
 B(b)=\min_i\lambda_{\min}\big(L_i-(1-e)bP\big).
$$
At fixed $b$, the upper and lower largest violations are $A-(1+e)a$ and $(1-e)a-B$. Their maximum is minimized at $a=(A+B)/2$. The least possible joint violation in the chosen whitening is therefore
$$
 s_* = \min_{b\in\mathbb R}\Phi(b),\qquad
 \Phi(b)=\tfrac12\big((1-e) A(b)-(1+e)B(b)\big).
 \tag{1}
$$
$A$ is convex and $B$ concave. The two coordinate Rayleigh vectors show coercivity. For $b\to+\infty$, use the second coordinate in $A$ and the first in $B$, which gives a lower bound $(1-e^2)b/2+O(1)$. Interchanging the coordinates gives $-(1-e^2)b/2+O(1)$ for $b\to-\infty$. A minimizer exists. The target holds exactly when $s_*\le0$.

Pick any upper and lower unit extremal Rayleigh vectors $v_+,v_-$ at the indicated sites for a particular $b$. Write $q_\pm=(v_\pm)_1^2$. Their affine function of $b$ supports $\Phi$ from below, with slope
$$
 m=\frac{1-e^2}{2}(q_--q_+).
 \tag{2}
$$
Multiplicity and ties cause no problem. Each chosen vector gives one valid slope. The left and right slopes of the convex function bound all the chosen slopes, and zero belongs to this interval at each minimizer. One may expand a bracket and bisect using (2). The trial value $\Phi(b)$ always gives a primal upper bound. Its clock in the original material coordinates is the original diagonal whitening undone.

## A cut in the physical coefficients alone

At a trial geometry take two bracket points with slopes $m_l\le0\le m_r$. This requires exact extremal slopes only for locating the bracket. The lower bound below remains valid for any two pairs of rays satisfying the sign test. When $m_r>m_l$, give the left pair weight $m_r/(m_r-m_l)$ and the right pair weight $-m_l/(m_r-m_l)$. A single pair is enough at zero slope. In each pair use coefficient $(1-e)/2$ for its $v_+^TU_i v_+$ and coefficient $-(1+e)/2$ for its $v_-^TL_j v_-$. Their sum with the two pair weights is $Q$. The contribution of $a$ cancels within each pair. Equation (2) and the weights cancel the contribution of $b$ across the two pairs. At **every** geometry with these fixed rays and weights,
$$
 Q\le s_* .
 \tag{3}
$$
In fact each pair supplies a lower affine function in $b$ at that geometry, of the same slope as before, and the weighted sum is constant in $b$. This proves (3) after taking the infimum. It proves a necessary geometry cut $Q\le0$ for the specified target.

For the affine Cartesian step, $Q$ is convex in the position coefficients. Its tangent plane at any proposal is another valid lower bound. The upper contribution of a ray has derivative $2\langle v_+^T(J+D),v_+^T\delta D\rangle$ and the lower contribution before its negative weight has derivative $2\langle v_-^TJ,v_-^T\delta D\rangle$. The result contains no free metric columns. If the two supports are picked at exact extrema with opposite slopes at points $b_l,b_r$, the difference between the better of the two primal upper bounds and $Q$ is at most $(1-e^2)(b_r-b_l)/2$. Indeed the two supporting lines meet between the two abscissae by the supporting-line inequalities at the opposite ends. Their common value at the intersection is $Q$, and each line has slope at most $(1-e^2)/2$ in absolute value. With a pair of coincident opposite-sign active supports this procedure is exact at the trial point.

All the matrices used in (1) share one material radius. Different radii may use different minimizing diagonal metrics. A working slack with $s_*>0$ is in the fixed whitening's additive squared-length units. A proportional improvement claim requires a separate scale bound or a fresh fixed-target feasibility test. A finite list of physical stations tests only those stations. Applying this result to every $t$ and choosing a single regular metric on the whole closed carrier require the corresponding continuous material enclosures and joint regularity.
