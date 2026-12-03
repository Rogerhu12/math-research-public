# The registered position from a normal chart has an exact two-dimensional metric error formula

**Proved for the stated actual position and registered chart, including all listed finite representation defects and closing derivatives. The full surface problem remains open.**

Work on one annulus before the pole. Its material metric is $ds^2+p^2du^2$ with $s=s(x)$, $J_s=s_x>0$, $p=p(x)>0$. The normal chart has $u=\alpha+A(x,\alpha)$, $j=1+A_\alpha>0$, $|Y|<1$, $r=(1-Y^2)^{1/2}$, and $\phi=vA-P$. All fields are single-valued in the angular variable with the prescribed degree. Write $e_r,e_\alpha,e_z$ for the cylindrical unit vectors, and
$$
 N=r e_r+Y e_z,\quad b=-Y e_r+r e_z,\quad
 e=\cos\phi\,e_\alpha+\sin\phi\, b,\quad f=-\sin\phi\,e_\alpha+\cos\phi\,b .
$$
Here $x$ is an integration parameter. In this note a subscript $x$ on a chart function always holds $\alpha$ fixed. The prescribed coefficient of $f$ in the integration is $\lambda>0$; in the [branchwise clock](transporting-the-full-normal-density-on-distinct-meridian-branches-and-releasing-one-common-clock.md) it is $\lambda=pd$. Allow the actual single position $Q(x,\alpha)$ to satisfy
$$
 Q_x=\lambda f+pA_x e+W.
$$
The error $W$ is zero for the exactly integrated trial; it covers an independently specified position interpolation when its true derivative is available. Do not transfer a bound for $W=0$ to a separate quintic space curve without controlling this term.

## The spatial integral and both true first derivatives

Define
$$
 R=Q_\alpha-pje,\quad Z=R/(pj),\quad
 L=r\cos\phi+(Y_\alpha/r)\sin\phi,\quad M=-r\sin\phi+(Y_\alpha/r)\cos\phi,
$$
and
$$
 B=Y-v-P_\alpha,\quad C=v_xA-P_x,\quad D=Y_x-v_xj,\quad
 G=L A_x-j^2v_x\sin\phi/r .
$$
Then the following is an equality of spatial vectors:
$$
 R_x=W_\alpha-\big[j(p_x+\lambda v)+\lambda B\big]e
        +p(A_xB-jC)f
        -p\big[G+(\lambda/p)M-jD\sin\phi/r\big]N.                     \tag{1}
$$
Indeed $e_\alpha$ differentiated as a cylindrical basis vector gives $-e_r=-rN+Yb$. Differentiating the **moving tangent vectors** gives
$\partial_\alpha e=(\phi_\alpha+Y) f-LN$,
$\partial_\alpha f=-(\phi_\alpha+Y)e-MN$, and
$\partial_x e=\phi_x f-(Y_x/r)\sin\phi\,N$.
Here $\phi_\alpha+Y=vj+B,\ \phi_x=v A_x+C$ and $(A_x)_\alpha=j_x$. Substitution in $\partial_\alpha Q_x-\partial_x(pje)$ proves (1). Use the actual derivative $1+A_\alpha$ in this formula if a discretely reported density differs from it. Continuous second derivatives suffice; piecewise differentiability with absolutely continuous first derivatives and the corresponding initial value gives the same integral formula.

For ideal angular marginal identities $B=C=D=0$, exact $\lambda=pd$, $p_x=-\lambda v$, and $W=0$, it reduces to $R_x=-p(G+dM)N=-pdT N$. The vector primitive can be small even if its signed integrand has a large pointwise peak. If a frozen scalar interpolation produces an error in $p_x+\lambda v$, its *tangential* contribution in (1) accumulates too. The initial term is $Q_\alpha(0)-p(0)j(0)e(0)$ and cannot be dropped for a mismatched finite waist.

Let $X(s,u)=Q(x,\alpha(x,u))$, $\chi=\lambda/J_s$, and $\xi=pA_x/J_s$. Directly differentiating $u=\alpha+A$ and $s(x)$ gives
$$
 X_u/p=e+Z,\qquad X_s=\chi f-\xi Z+W/J_s.                              \tag{2}
$$
Thus the independent radial clock error $J_s-\lambda$ affects the true reference-unit tangent even when $R=0$. With $W=0$, $w=(-\xi,1)^T$, $h=(\chi f\cdot Z,e\cdot Z)^T+|Z|^2w/2$, the normalized $2$-by-$2$ Gram defect is exactly
$$
 \begin{pmatrix}\chi^2-1&0\\0&0\end{pmatrix}+hw^T+wh^T .                \tag{3}
$$
For $\chi=1$ its operator norm equals $|h\cdot w|+|h|\,|w|$ by the two eigenvalues $h\cdot w\pm |h|\,|w|$. For general $\chi$ use both eigenvalues of (3) itself. For $W\ne0$ compute the Gram matrix from both columns in (2). These tests evaluate the metric of the *same position*, without introducing a second differentiated angular reconstruction. For an ideal chart the weaker sufficient bound $2c+c^2$, $c=\sqrt{1+\xi^2}|Z|$, follows from the norm of the rank-one tangent correction.

In particular, a nonzero $R$ need not violate the metric pointwise. When $\chi=1,W=0$, put $g_1=(f+\xi e)/\sqrt{1+\xi^2}$ and $g_2=(-\xi f+e)/\sqrt{1+\xi^2}$. The corrected two tangents in this orthonormal material basis are $g_1$ and $g_2+\sqrt{1+\xi^2}Z$. Their Gram matrix is the identity exactly when $g_1\cdot Z=0$ and $2g_2\cdot Z+\sqrt{1+\xi^2}|Z|^2=0$. Equivalently $g_2+\sqrt{1+\xi^2}Z$ can be any unit vector in $\operatorname{span}(g_2,N)$ at that point. These pointwise freedoms do not supply a new integrable surface by themselves. The spatial initial value problem (1) couples all those choices.

## Whole intervals, branch joins, and the actual closed position

If the fields agree through a join, continue (1) with its whole accumulated vector value. If numerical source approximations make the longitude lifts differ across a join, set $\beta(\alpha)=u_-^{-1}(u_+(\alpha))$ to compare the same original material label. A position glued in these labels satisfies $Q^+(\alpha)=Q^-(\beta(\alpha))$. At continuous $p$ its necessary right initial vector is
$$
 R^+(\alpha)=R^-(\beta)\beta'+p j_+\,[e^-(\beta)-e^+(\alpha)] .
$$
This only matches position and its angular derivative. Check radial derivatives and second jets separately. Using unchanged $\alpha$ across a mismatched numerical join does not in general preserve the material position. For a genuinely fixed finite spline in original labels one can instead use its true $W,W_\alpha$ piece by piece in (1) and check its own knot regularity.

Finally take a fixed physical-width Hermite correction on the complete annulus,
$$
 \widetilde X(s,u)=X(s,u)+\sum_{e,i} b_{e,i}(s)D_{e,i}(u),\qquad
 D_{e,i}=\partial_s^i X^{\rm retained}_e-\partial_s^i X(s_e,\cdot),\quad i=0,1,2.
$$
The scalar profiles use the true physical $s$ and satisfy the usual Kronecker endpoint derivative jets of orders $0,1,2$. Their supports at opposite ends can be disjoint and fixed once. To (2) add **both** actual correction columns
$$
 C_s=\sum b_{e,i}'D_{e,i},\qquad C_u/p=p^{-1}\sum b_{e,i}D'_{e,i}.
$$
Compute the two diagonal squares and the cross term after adding these two vectors. If the correction jets are evaluated from a separate known Fourier or spline position, use those actual angular derivatives. Otherwise $D'_{e,2}$ involves the angular derivative of the end radial acceleration; the uncorrected $C^0$ bound on $R$ alone does not control it. A sufficient regularity for this particular construction of a $C^2$ position is that each retained and raw terminal radial trace of orders $0,1,2$ is twice continuously differentiable in $u$, in addition to $C^2$ on each closed material piece. The resulting trace match makes a single $C^2$ position including both collars. It does not prove global injectivity, a normal-ball bound, or equality of the common metric.

For a smooth finite-parameter minimization, the derivative of (1) at fixed $x,\alpha$ is obtained by differentiating its single spatial integral including the initial term; no material PDE is re-solved. For example $\delta Z=(\delta R-Z\,\delta(pj))/(pj)$. Differentiate the actual two corrected columns to get every Rayleigh directional derivative used to fit the fixed-metric error. If the clock itself varies as a material-design variable, re-evaluate all three phases against the same new $p,s$ and freeze that choice before calling a later run a refinement. For certification one still needs full-cell enclosures of the integral, angular sources, both correction columns and the complete caps.
