# R3030. Transport both changed spheres by a single normal projection per label

There is a direct spatial $C^2$ formula for the last correction in R3026. It also transfers the joint R3010 positions. In that case the whole-movie bound on the R2958 metric improves to **180.2 ppb** with both designated positive poses fixed. In the R3026 case one can take **113.05 ppb**, retaining its strict chain. These are upper bounds on two different fixed inputs.

**Data for the construction.** As in R3026 let $A_s=X+sW$ be the straight segment from the B initial map to the chosen new initial map, $g_s=A_s^*e$. Here $W$ is the **total** initial change. Throughout this segment the images have reach $>.3307$. Indeed R2830 and R3010 control their absolute curvatures, while the position and differential allowances of R2798 and R2958 respectively hold under multiplication by $s$, giving the same embedding and focal reduction. From R2798, R2818, R2958 and R3010, in both cases
$$
 |W|\le d,\quad d=10^{-9}\cdot
 \begin{cases}16&\text{R2698},\\27&\text{R2958},\end{cases}
 \qquad \|dW\|_{g_s}<2.6\cdot10^{-6}.
$$
Differentiating tangent orthogonality gives the latter number also as a bound on $|\partial_s n_s|$ at fixed label, using consistently oriented unit normals.

**One normal for each label.** Write $\rho_s$ for signed distance to the image of $A_s$. Within distance $2\cdot10^{-6}$ it is $C^2$ with Hessian norm below $3.024$. Indeed normal coordinates have tangential differential $I-uS$ at normal offset $u$ with shape operator $S$. They are injective there by reach and have a $C^1$ inverse. The gradient is the footpoint normal, giving the Hessian bound $1/(.3307-2\cdot10^{-6})$. These formulas also give joint continuity in $s$ of the spatial derivatives through order two.

At $x=A_1(p)$ put $\epsilon=10^{-6}$ and set
$$
 B(x)=\frac3{4\pi\epsilon}\int_{\mathbb S^2}\rho_1(x+\epsilon u)\,u\,dS(u),
 \qquad N(x)=B(x)/|B(x)|.
$$
This is $C^2$ by the displayed formula. By the divergence theorem $B$ is also the **volume average of the gradient** on the ball. Thus $\|DB\|<3.024$. Every averaged unit vector differs from $n_1(p)$ by less than $3.024\cdot10^{-6}$, so $B\cdot n_1>1-5\cdot10^{-12}$. It follows that
$$
 |N-n_1|<3.026\cdot10^{-6},\qquad \|DN\|<3.025.
$$
The one-sided bound on $B\cdot n_1$ here serves to bound normalization loss, using also $|B-n_1|<3.024\cdot10^{-6}$.

For $0\le s\le1$ solve the single scalar equation
$$
 \rho_s(x-\nu N(x))=0,\quad |\nu|\le 2(1-s)d,\qquad
 A_s(\psi_s(p))=x-\nu N(x).
$$
Over this search interval $\nabla\rho_s$ differs from $N$ by less than $6\cdot10^{-6}$. Indeed pass from $N$ to $n_1(p)$ to $n_s(p)$ and then move at most $3d$ in space, costing at most $3.024(3d)$ in the last step. Consequently the derivative in $\nu$ is at most $-(1-18\cdot10^{-12})$. Since $|\rho_s(x)|\le(1-s)d$, the root exists uniquely with
$|\nu|\le (1-s)d/(1-18\cdot10^{-12})$.
The implicit function theorem and the local inverse charts of the embedding give continuous dependence into spatial $C^2$, including $\psi_1=\mathrm{id}$.

**Metric of the projection.** For a unit tangent $v$ at $x$ put $w=v-\nu DN\,v$. The actual output differential is $w$ projected along $N$ onto the new tangent plane. Its squared length lies between
$$
 (1-3.025|\nu|)^2-(3.026\cdot10^{-6})^2
 \quad\text{and}\quad
 (1+3.025|\nu|)^2/(1-18\cdot10^{-12})^2.
$$
For the lower bound use $w\cdot N=v\cdot N$. For the upper bound a vector tangent to the new surface retains at least the cosine of the normal angle in its orthogonal projection onto $N^\perp$. This proves nonsingularity. A local diffeomorphism of a compact connected sphere onto itself is a covering with one sheet by simple connectivity. The relative spectral price of $\psi_s^*g_s$ against $g_1$ is therefore below
$$
 2(3.025)10^9 d(1-s)+.04
$$
in ppb.

**Complete motions.** Use $M(t,\psi_{s(t)}(p))$ with the corresponding untransported path and disjoint weights of R3026 or R3010. All images and the maps at $s=1$ are unchanged. For R3026 combine the last estimate with $16.201$ ppb by multiplication of the relative factors. For R3010, the difference-of-squares identity of R3026 bounds the price of $M$ against $g_s$, in ppb, by
$$
 \frac{16.2(1-s)+.12s+200s(1-s)}{1-4.001\cdot10^{-7}}.
$$
Here $|dW|_g^2\le1/(15\cdot10^{10})$ and the other squared changes are at most $1/5000000$ by R3010. The lower bound for $g_s/g$ follows from the segment identity. Including the product term, the full price is less than
$$
 179.55(1-s)+.12s+200s(1-s)+.041<180.2.
$$
The endpoint displacement comparisons, reaches and all prescribed accurate spheres are retained as in the respective statements. These formulas replace a choice of smooth approximation and time integration by a specified surface integral and a monotone scalar root. Numerical evaluation still needs quadrature and footpoint solves. Outside the accurate clocks and arcs, joint refinement to the target is open.
