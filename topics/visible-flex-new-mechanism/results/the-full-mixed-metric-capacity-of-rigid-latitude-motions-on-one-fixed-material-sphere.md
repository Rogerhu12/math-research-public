# Exact angular length and all rigid motions of the individual latitude curves

**已证明（条件判据）。**

Let $X(s,u)$ be a regular band of a closed material sphere. The angular period is $2\pi$ and $\left|X_u\right|>0$. Prescribe the fixed positive metric $a(s)^2ds^2+p(s)^2d\theta^2$. The open band below is separated from the poles. Assume $C^3$ input or sufficient mixed derivatives for the displayed charts to be $C^2$. The [normal-velocity criterion](R938-the-normal-velocity-and-curvature-of-all-latitudes-determine-a-common-rotational-metric.md) describes an existing surface with prescribed latitude images. The following finite-dimensional test allows each of those actual space curves to change its physical position by its own rigid motion. It also allows its size to change by a prescribed scalar before computing the test.

## Fixing the angular row

Set $h=|X_u|$, $\bar h=(2\pi)^{-1}\int h\,du$, $\lambda=p/\bar h$ and
$$
 q(s,u)=\bar h^{-1}\int_0^u h(s,v)\,dv,\qquad
 Y(s,q(s,u))=C(s)+\lambda(s)(X(s,u)-C(s)).
$$
Here $C$ is any smooth center depending only on $s$; a different center changes each ring by a translation. Since $q_u=h/\bar h$, this is one full-period degree-one angular diffeomorphism and $|Y_\theta|=p$. For an alternative which fixes the entire initial image one can choose the new target $p=\bar h$ once, before any comparison. Changing the target on each mesh would describe a different problem. Physical scaling and angular relabelling have separate effects. On an already registered collar with $h=p$ identically, the construction is pointwise the identity. If only a material sector is protected, global circumference scaling generally moves it. The scale, new longitude and pose have to be fixed there; the rest of its intersecting circles then retains its actual original metric unless one separately changes their shapes.

For evaluation put $v=Y_s$ at fixed normalized angle, $e=Y_\theta/p$. The true first derivative of the circumference uses $h_s=(X_u/h)\cdot X_{su}$. Differentiating the displayed integral and using $u_s=-q_s/q_u$ gives both $v$ and $e$ from the same initial position.

## A whole-circle test at every radius

Let $\widehat X(s,\alpha)=Q(s)Y(s,\alpha+\beta(s))+c(s)$, with $Q\in SO(3)$ and $c$ a translation. In body coordinates write $Q'=Q[\omega]_\times$, $c'=Qb$, with $[\omega]_\times y=\omega\times y$, and $d=\beta'$. Set $\xi=(b,\omega)$ and $L_y\xi=b+\omega\times y$. For normalized angular average and all angles $\theta$, define
$$
 W_\xi=v+L_Y\xi,\quad S_\xi=|(I-ee^\top)W_\xi|^2,\quad
 w=e\cdot v+[\,e^\top,(Y\times e)^\top\,]\xi+p\,d.
$$
The two tangent vectors are $Q(W_\xi+pd\,e)$ and $pQe$. Thus the metric has components $S_\xi+w^2,pw,p^2$. Its relative error in the fixed orthonormal material frame is exactly
$$
 \frac{|A|+\sqrt{A^2+4(w/a)^2}}2,\qquad A=(S_\xi+w^2)/a^2-1.
$$

Consequently the entire positive band realizes the prescribed metric in this class if and only if there are velocities with the regularity required for the desired position, satisfying at every $s$
$$
 (e\cdot v)^\circ+[\,e^\top,(Y\times e)^\top\,]^\circ\xi=0,\qquad
 S_\xi(\theta)=a^2\quad\text{for every }\theta .
$$
The circle superscript subtracts the normalized angular average componentwise. Take $d=-\langle e\cdot W_\xi\rangle/p$. The direction $d$ is unique once the six physical velocities have been chosen. At each radius the first equality is a six-unknown linear system in a function space. Let $P$ be orthogonal projection in angular $L^2(du/2\pi)$, using the normalized angle, onto the span of the six centered coefficient functions. Then
$$
 m(s)=\|(I-P)(e\cdot v)^\circ\|_{2}/a(s)
$$
is a lower bound on the full relative Gram error of **every** rigid-ring placement and angular origin, even with unbounded velocities. Indeed the off-diagonal entry of a symmetric matrix is bounded by its operator norm and constants account for the angular origin. A zero projection residual identifies the affine solution set $\xi_*+\ker P_A$, where $\ker P_A$ denotes the kernel of the map from the six coefficients to the six-function linear combination. The remaining all-angle constraints there are the displayed quadratic equations $S_\xi=a^2$. At positive tolerance $\varepsilon<1$, a necessary scalar bound is $(1-\varepsilon)a^2\le S_\xi\le(1+\varepsilon)a^2$; minimize the squared norm of the combination of the first tangent and any multiple of the second for the lower bound, and use the pure radial tangent for the upper bound. A positive normalized finite set of angular weights also gives a valid obstruction on those observations when applied to exact data. For approximate integral, position and derivative inputs it is a finite diagnostic until their errors are enclosed. In particular, dropping small nonzero singular values in a numerical projection can raise its residual. Such a reported truncated residual requires its own rank or velocity bound before asserting an obstruction to arbitrarily large exact motions.

Pointwise solvability alone does not supply a single smooth choice of velocities across rank changes. A $C^1$ choice integrates from one fixed pose by the three ODEs above, giving one $C^2$ physical band, with its whole angular metric and period as claimed. Conversely one differentiable family of registered poses gives these velocities. If both endpoints have prescribed poses and origins, the ordered product and translation integral and $\int d$ must equal that complete registration. If the terminal polar cap is free to move as one body, velocities which vanish on an open polar collar give one constant terminal pose and one constant angular shift. A constant material angular shift must still extend in the actual polar chart. Keeping scale one, longitude unchanged and all velocities zero on the swept material patch keeps it fixed, with its spatial two-jet. These conditions do not imply the other latitude shapes are free to cross each other. Positive support, curvature and the normal tube or another valid global embedding criterion must be evaluated on the resulting complete position.

The same formulas apply to a frozen numerical longitude $\vartheta=q(s,u)$ of positive derivative and scale $\lambda$ whose angular speed is $p_*=|Y_\vartheta|$, possibly nonconstant. In this case the constant column for the angular origin in the linear test becomes $p_*(s,\vartheta)$. The three true metric entries become $S_\xi+w^2,\ p_*w,\ p_*^2$ with $w=e\cdot W_\xi+p_*d$. The relative error matrix is
$$
 \begin{pmatrix}(S_\xi+w^2)/a^2-1 & p_*w/(ap)\\ p_*w/(ap)&p_*^2/p^2-1\end{pmatrix}.
$$
Consequently error at most $\varepsilon$ requires $|p_*^2/p^2-1|\le\varepsilon$ at every angle. Its unrestricted mixed-row lower bound is the $L^2$ distance of $(p_*/ap)e\cdot v$ to the span of the seven functions $(p_*/ap)[e^\top,(Y\times e)^\top,p_*]$. No centering with a constant last column is used when $p_*$ varies. For a bounded velocity box $|\xi_j|\le B_j$, including $d$ as the seventh component, any normalized $L^2$ witness $z$ instead gives the lower bound $|\langle z,f\rangle|-\sum_j B_j |\langle z,A_j\rangle|$ with these weighted right-hand side and columns. This latter inequality does not require knowing their rank. In particular the exact angular-row reduction cannot be transferred to an interpolated circumference or longitude by replacing its measured $p_*$ with $p$.
