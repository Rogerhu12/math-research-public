# One common analytic metric determined by the five physical disks

**Proved.** On a common annulus all five adjusted disks can be continued from their original waist two-jets so that their **full** first forms coincide, with the following property. At every successive radial order and every angle the new position coefficients minimize the sum of squares of their changes from the five actual disks, subject to the metric equations and the previous orders already chosen. The minimizers are unique, analytic in angle and give **convergent** power series. The same metric then supports the entire continuous thick motion of the [waist construction](./R940-the-sign-changing-waist-has-a-uniform-exact-annulus-for-the-prescribed-central-disk-metric.md). In particular one may vary the middle disk at every higher order without solving a separate consistency problem for its metric.

The minimization is sequential. It neither minimizes the distance between the maps on a band of positive width nor asserts the continuation can reach a pole. There is no need to assume smallness of any high derivative of the given disks for this local result.

## Data and the common metric equations

Use the upper first spans of the two adjusted quintic disks, their two quarter-turn conjugates, and the adjusted symmetric middle disk, as specified in the linked construction. Call them $Y_i$. Use coordinates $(s,r)=(C\phi,Lv)$ and unit tangent $T_i$, outward normal $n_i$ in the horizontal plane. At zero the data are
$$
 Y_i=O_i,\qquad Y_{i,r}=e_z,\qquad
 Y_{i,s}=T_i,\qquad Y_{i,ss}=-k_i n_i,\qquad
 Y_{i,rr}=-K_* n_i/k_i,\qquad k_i=q_i/C>0 .
$$
In particular $K_*$ may have zeros and both signs. Only the analytic one-sided germs are used. We give the proof for any finite number $m$ of these data and weights $\omega_i>0$, using equal weights for the actual five.

Write $B_i(X)$ for the matrix whose rows are $X_{i,r}^T,X_{i,s}^T,-X_{i,ss}^T$. Put
$$
 A_i=B_i(Y)|_{r=0}^{-1}=[e_z,\ T_i,\ n_i/k_i].
$$
Impose three **functions** of $(s,r)$ as the condition on the remaining freedom,
$$
 \sum_i\omega_i A_i^T(X_i-Y_i)=0. \tag{1}
$$
The matrices $A_i$ depend on $s$ only. Seek the initial positions and velocities above, and a common three-vector $b$ with
$$
 B_i(X)X_{i,rr}= b-(0,0,|X_{i,rs}|^2)^T . \tag{2}
$$
These equations express the three equalities among disks of $X_r\cdot X_{rr}$, $X_s\cdot X_{rr}$, and $|X_{rs}|^2-X_{ss}\cdot X_{rr}$. To see that they suffice, differentiate the first metric coefficient $|X_r|^2$ in $r$. Its derivative agrees, hence so does the coefficient. The derivative of $X_r\cdot X_s$ in $r$ is the second common quantity plus $\partial_s |X_r|^2/2$. Finally
$$
 \tfrac12\partial_{rr}|X_s|^2=|X_{rs}|^2-X_{ss}\cdot X_{rr}
      +\partial_s(X_s\cdot X_{rr}).
$$
All initial values agree and $\partial_r|X_s|^2=0$ initially. Thus the three coefficients agree everywhere. Conversely equality of the first forms implies exactly these common quantities.

## Closing the evolution without a prescribed metric

Twice differentiate (1) in $r$, and set $h_i=(0,0,|X_{i,rs}|^2)^T$. The only shared solve needed at each step is
$$
 \left(\sum_i\omega_i A_i^T B_i(X)^{-1}\right)b
   =\sum_i\omega_i A_i^T(Y_{i,rr}+B_i(X)^{-1}h_i).
 \tag{3}
$$
At zero the left matrix is $S=\sum_i\omega_i A_i^T A_i$, positive definite. The initial accelerations in the data solve the equations with $b=(0,0,-K_*)^T$. Thus the accelerations are exactly retained. The equation for (1) and its initial value and derivative imply (1) itself. In particular the construction has no divisor involving the waist Gaussian curvature.

For continuation at a later section a sufficient test for the common matrix, in addition to invertibility of each $B_i$, is
$$
 \left\|S^{-1/2}\sum_i\omega_i A_i^T(B_i^{-1}-A_i)S^{-1/2}\right\|_2<1.
$$
Indeed factoring out $S^{1/2}$ leaves an invertible perturbation of the identity. This test alone gives no bound on blowup of derivatives.

Set $P_i=X_{i,s}$ and $Q_i=X_{i,r}$. Use $P_{i,r}=Q_{i,s}$, equations (2) and (3) for $Q_{i,r}$, then integrate $Q_i$ with the given initial value. All right sides are analytic functions of $s,r,P,Q,P_s,Q_s$ near the data. This is a first-order analytic Cauchy problem with $d=6m$ scalar unknowns. For completeness the [scalar majorant argument](./R940-the-sign-changing-waist-has-a-uniform-exact-annulus-for-the-prescribed-central-disk-metric.md#convergent-recursion-at-fixed-inputs) applies with $6$ replaced by $d$. After subtracting the initial functions use the bound $D/(1-B(x+r+\sum(z_j+p_j)))$ for the absolute coefficients at each base point, with $p=z_x$ and $B,D\ge1$ uniform by compactness. Take $\lambda=16dBD$, and on $|y|\le1/(8B)$ solve
$$
 W'=P,\quad W(0)=0,\qquad P=\frac{D/\lambda}{1-B(y+dW+dP)} .
$$
For $|W|,|P|\le1/(8dB)$ the denominator has modulus at least $5/8$. The right side maps the $P$ disk inside itself and its derivative in either argument $W,P$ is at most $.16$. Solving first for $P$ by iteration then integrating for $W$ gives contractions preserving nonnegative coefficients. Now $W(x+\lambda r)$ dominates each component by induction on radial order. This proves local convergence and uniqueness, hence periodicity and a common positive width. On any smaller closed band the series and its first two derivatives converge geometrically. All inputs in this argument are fixed independently of truncation.

## Why this is the least change at every order

Take the coefficients of $r^j$, without factorials in the monomials. Given the coefficients of all the maps below order $j\ge 3$, equate the coefficients of order $j-2$ of the three quantities in (2). The only dependence on the new vector $X_{i,j}$ is $j(j-1)A_i^{-1}X_{i,j}$. In particular $X_{rs}$ and the rows of $B_i$ at the requisite orders use only older data. Thus all solutions before imposing (1) have the form
$$
 X_{i,j}=D_i+A_i a
$$
for the same arbitrary three-vector function $a(s)$. One may fix a particular solution by taking the new middle coefficient zero. For fixed $s$ the weighted squared change from the original coefficients $Y_{i,j}$ is a strictly convex quadratic in $a$. Its unique minimizer is
$$
 a=S^{-1}\sum_i\omega_i A_i^T(Y_{i,j}-D_i).
$$
These normal equations are exactly coefficient $j$ of (1). For any other choice $a+\eta$ the excess cost is $\eta^T S\eta$. This also proves that a change of common radial scale does not change the maps obtained. For the variable $u=v/.008$, columns $e_z,T_i,n_i/q_i$ give the same space of changes. In these orthogonal frames the first two components are weighted arithmetic means. The last is the sum of the weighted normal discrepancies divided individually by $q_i$, divided by $\sum_i\omega_i/q_i^2$. These formulas determine the coefficient functions and their angular derivatives, including at directions where $K_*=0$.

## Motion and a return to the original outer maps

With equal weights the conjugacy permuting the five inputs preserves the three metric equations and the objective. Uniqueness gives the same conjugacy of the solutions. Take the metric of the resulting middle map and extend each moving waist with that fixed metric by the prescribed-metric Cauchy problem. Its two-jet hypotheses have just been checked. Uniqueness identifies the solutions at all five positions. This works with the piecewise linear turn clock or with the [analytic clock](./R940-an-analytic-clock-through-the-five-turns-with-two-uniform-curvature-bounds-and-exact-jet-interpolation.md). The positive waist tube margins and convergence to the same waist curves give the stated thick annulus conclusions of the corresponding construction, after one common restriction of the width. Reflect as there to obtain the $C^2$ seam.

For the five maps there is a useful way to return to the original outer caps. Let $0<w<1/2$ in the normalized first span. Keep the continued map up to $w$. On $[w,1]$ add to $Y_i$ the quintic with zero terminal two-jet and initial data equal to the value and first two derivatives of $X_i-Y_i$ at $w$. Explicitly put $t=(u-w)/(1-w)$ and add
$$
 (1-10t^3+15t^4-6t^5)d_0+
 (t-6t^3+8t^4-3t^5)d_1+
 t^2(1-t)^3 d_2 ,
 \quad d_j=\frac{(1-w)^j}{j!}\partial_u^j(X_i-Y_i)(w).
$$
Since the waist two-jets agree, $d_j=O(w^{3-j})$ also after up to two angular derivatives. The correction converges to zero in $C^2$ on the entire return interval, with rate $O(w)$, and the same bound holds in the inner part. Each strict inequality stable under $C^2$ perturbations on those closed maps is retained at sufficiently small positive width. Any strict full metric inequalities relative to the original middle map can similarly be retained relative to the corrected middle map, by compactness and uniform positive definiteness in regular coordinates. This does not give the same tolerance on the missing intermediate caps.