# R871. An exact angularly localized bending outside the entire hard Enneper disk

## 1. The material, two characteristics and a prescribed smooth input

Take $T=3/4$. On the Cartesian material plane $(p,y)$ use the actual Enneper metric and immersion
$$
 \omega=\log(1+p^2+y^2),\qquad g=e^{2\omega}(dp^2+dy^2),\qquad
 F_E=(\zeta-\bar\zeta^3/3,\ \Re\zeta^2),\quad\zeta=p+iy .
$$
Choose the normal for which $b_{pp}=2,\ b_{py}=0,\ b_{yy}=-2$. We construct different smooth embedded disks with this *same* metric on one full disk of radius $T+h$, all equal to $F_E$ on the closed disk of radius $T$ and on a positive open collar outside it. The change reaches two distinct arcs on the larger boundary. In R870 (3) choose $T+h$ inside the part where $D=D_E$. Its actual material coordinate there is obtained from $\rho+\rho^3/3=T+T^3/3+\int_0^t m$. Every amplitude in the construction uses this same change of coordinate.

Write $L=b_{yy}$, $M=b_{py}$, $N=b_{pp}$. Since $K\det g=-4$, choosing $N=(M^2-4)/L$ imposes Gauss at every point with $L\ne0$. Substitution of the conformal Christoffel symbols in the two Codazzi equations gives
$$
 L_p=M_y+\omega_p(L+N),\qquad M_p=N_y-\omega_y(L+N).
$$
Introduce $P=(M-2)/L$ and $Q=(M+2)/L$. The exact equations and reconstruction are
$$
\begin{aligned}
 P_p-QP_y&=-(P\omega_p+\omega_y)(1+PQ),\\
 Q_p-PQ_y&=-(Q\omega_p+\omega_y)(1+PQ),\\
 L&=4/(Q-P),\qquad M=(P+Q)L/2,\qquad N=LPQ .                         \tag{1}
\end{aligned}
$$
For example the row derivative of $(M+2)/L$ is $(-Q,1)/L$ and is a left eigenvector of the Codazzi principal matrix for eigenvalue $P$. The Enneper state is $P=1,Q=-1$. The characteristic carrying $Q$ travels with $dy/dp=-P$.

Set
$$
 c=T/\sqrt2,\quad 0<a\le 1/48,\quad h=a^2/4,\quad \delta=h/4,\quad
 p_0=c-a,\quad p_1=c+a,\quad y_0=2c-p_0 .
$$
If the material's exact collar is shorter, choose a smaller positive $a$. Define $b(v)=\exp(1-1/(1-v^2))$ for $|v|<1$ and zero elsewhere. This smooth nonnegative bump satisfies $b(0)=1$, $\|b\|_\infty=1$, $\|b'\|_\infty<3$ by maximizing $s^2e^{1-s}$ for $s\ge1$. On $p=p_0$ prescribe
$$
 P=1,\qquad Q=-1+\epsilon\,b(2(y-y_0-\delta)/\delta),
 \qquad 0<|\epsilon|\le\delta/256 .                                    \tag{2}
$$
These data lie entirely outside the larger disk. The equations are genuinely nonlinear in the two fields even though each propagation speed depends only on the other one.

## 2. Existence on the physical strip with an explicit speed bound

System (1) has diagonal real principal part, separated characteristic speeds near the Enneper state and smooth bounded coefficients on the required strip. Local existence and continuation in one spatial dimension follow, for instance, from M. E. Taylor, *Pseudodifferential Operators and Nonlinear PDE*, Chapter 5, Theorem 5.2.D and its energy proof (5.2.46). One may take auxiliary periodic $y$ on a large circle, smoothly extending the two coefficient functions outside $|y|<3$, then restrict to the actual disk and its domain of dependence. All estimates below can instead be taken on the real line with the displayed $\omega$, whose first two derivatives are bounded globally. An auxiliary extension can use translates well outside the dependence region. [Author's text, Chapter 5](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/NLIN.pdf)

Here are quantitative estimates ensuring that the prescribed interval is reached. Let $w=\max(\|P-1\|_\infty,\|Q+1\|_\infty)$ at a slice, $d=\max(\|P_y\|_\infty,\|Q_y\|_\infty)$. While $w\le1/4$, $|1+PQ|\le(2+1/4)w$, $|\omega_p|,|\omega_y|\le1$, and each right side is bounded by $6w$. Along the two real characteristics this gives
$$
 w(p)\le |\epsilon|e^{6(p-p_0)},\qquad
 |Q(p,y(p))-Q(p_0,y(p_0))|,\ |P(p,\tilde y(p))-1|
 \le |\epsilon|(e^{6(p-p_0)}-1).                                        \tag{3}
$$
In the second estimate follow the proper characteristic for each field. These estimates close $w<2|\epsilon|$. Differentiation of each equation once in $y$, including differentiation of its speed, gives the scalar upper inequality
$$
 d(p)\le d(p_0)+\int_{p_0}^p(d^2+7d+11w)\,ds .
$$
Indeed $|\omega_{ij}|\le2$, $|(1+PQ)_y|\le(5/2)d$, and $|1+PQ|\le9w/4$. The drift differentiation adds at most $d^2$. Initially $d(p_0)<6|\epsilon|/\delta\le 6/256$. While $d\le1$ the displayed right side gives $d\le e^{8(2a)}(6/256+22|\epsilon|(2a))<1/2$. Thus the $C^1$ quantities stay bounded up to $p_1$. Higher derivatives satisfy differentiated transport estimates with bounded first derivative coefficients and lower-order sources. Each fixed order remains finite on the same interval by induction. We obtain a smooth solution, $Q-P$ stays away from zero, and (1) gives a smooth physical second form. Smooth dependence of the resulting family on the scalar amplitude on smaller closed amplitude intervals also follows by differentiating the characteristic system and using the same finite-time derivative estimates.

The support of the difference from the Enneper state satisfies throughout this strip
$$
 y\ge y_0+\delta/2-(1+2|\epsilon|)(p-p_0),\qquad p+y>2c+\delta/4 .       \tag{4}
$$
For a point below the first line, trace both characteristics backwards inside the region below that line. Their speeds have absolute value at most $1+2|\epsilon|$. The past intersection sees zero initial difference. Bounding both source terms there by six times the local supremum of the difference and integrating gives zero by Grönwall. The strict second bound uses $4a|\epsilon|<\delta/4$. This finite-speed estimate supplies a real open margin around the *whole* disk of radius $T$ because $p+y\le\sqrt2 T$ there. The same margin holds on $|\zeta|<T+\delta/(4\sqrt2)$.

## 3. The perturbation enters the annulus and exits with nonzero data

Follow the $Q$ characteristic issuing from $y_0+\delta$ in (2). For $p\in[p_0,p_1]$ its location satisfies
$$
 y=2c-p+\delta+e(p),\qquad |e(p)|\le4a|\epsilon|<\delta/16 .
$$
On this curve $Q+1=\epsilon+e_Q$, $P=1+e_P$, with $|e_Q|,|e_P|\le|\epsilon|(e^{12a}-1)$ by (3). Since $e^{1/4}-1<0.285$, the identity $1+PQ=(Q+1)-(P-1)+(P-1)(Q+1)$ gives
$$
 \mathop{\rm sign}(1+PQ)=\mathop{\rm sign}\epsilon,\qquad
 |1+PQ|>0.42|\epsilon| .                                                 \tag{5}
$$
Consequently $H=L(1+PQ)/(2e^{2\omega})$ has a strict signed response everywhere on this characteristic. This proves a change in the true second form directly for each allowed nonzero amplitude.

For clarity the two crossings of the circle of radius $T+h$ are transversal. Write $v=p-c$ and $k=\delta+e(p)$, so that
$$
 p^2+y^2=T^2+2v^2+2(c-v)k+k^2,\quad
 (15/16)\delta<k<(17/16)\delta .
$$
Throughout $|v|\le a$, $1/2<c-v<0.56$. At $|v|=a/4$ the excess over $T^2$ is less than $0.21a^2$; at $|v|=a/2$ it exceeds $a^2/2$. The true radius squared has excess $2Th+h^2\in[0.375a^2,0.376a^2]$. The same strict inequalities apply respectively for $|v|\le a/4$ and $a/2\le|v|\le a$. In the intermediate intervals, the derivative of half the squared radius is $p-yP=2v-k-y(P-1)$, with the sign of $v$ and absolute value $>0.4a$. Each crossing is therefore unique on its corresponding side. At $v=0$ the perturbed point is strictly inside the larger disk and outside the whole hard disk. At each crossing (5) gives real, nonzero mean curvature on that outer material circle. Smooth angular traces give a nonempty open arc around each point with the same sign. Away from the support cone, an open arc of each of these affected latitudes still has $H=0$. Hence the exact $H$ on each such latitude is angularly nonanalytic.

Extend the second form to the entire larger disk by the Enneper values for $p\le p_0$ and $p\ge p_1$. To check the two cuts, the line $p+y=2c$ at $v=\pm a$ has squared radius $T^2+2a^2>(T+h)^2$, with positive $y$. The entire section of the larger disk is below this line, as are neighboring sections. Equation (4) gives equality with the old second form on full open overlaps at both seams. On the rest of the disk the actual solution of (1) is used at every $y$. The resulting smooth form satisfies Gauss and both Codazzi equations on the simply connected disk, including its center.

## 4. A world immersion, a real boundary output, and the remaining boundary problem

Integrate the Gauss–Weingarten equations for $g,b$ on the entire disk, fixing at the origin the two Enneper tangent vectors, its normal and the true position. The connection on the orthonormalized frame is skew and has zero curvature by (1) and Gauss. Integration is independent of path on this simply connected domain. The two resulting physical tangent vectors have equal cross partials by the torsion-free Christoffel identities and symmetry of $b$; integrating gives the desired immersion $F_\epsilon$. On the unchanged connected disk $|\zeta|\le T+\delta/(4\sqrt2)$ the same initial frame and position give exactly $F_E$ with all its jets. On the larger disk $H$ changes by (5). Thus this is a genuine material bending with a fixed inner open patch. Its second form and world immersion exist for the entire angular circle, including the two sector boundaries.

For fixed $a$, $\|b-b_E\|_\infty=O(|\epsilon|)$ by (1) and (3), hence the normalized frame, first and second spatial derivatives of $F_\epsilon-F_E$ are $O(|\epsilon|)$ on this compact disk by integrating the first-order equations along straight radii. The Enneper horizontal projection has global difference lower bound $(1-(T+h)^2)|\zeta_1-\zeta_2|$ by its cubic formula on the convex disk. Restricting the nonzero amplitude further if necessary makes the horizontal projection of $F_\epsilon$ injective, with positive minimal singular value. This proves embeddedness for a whole nonzero interval. The interior surface-normal inequalities also persist at any strictly smaller radius than the original Enneper bound in R853: the $C^1$ estimate controls the normalized normals and the global chord lower bound; the $C^2$ estimate controls the quadratic tangent remainder by Taylor's formula along the material chord. No boundary conormal of a disk is included in that last surface-normal assertion.

For implementation one can run (1) from the single explicit bump (2), recover $(N,M,L)$ and develop the world frame along radial material paths. On $|\zeta|=T+h$, with prescribed material derivatives of $\zeta$, the full boundary position and first derivatives are read from this same development. All three second derivatives there follow from $F_{ij}=\Gamma_{ij}^kF_k+b_{ij}n$ and the chain rule. The two exterior crossing values (5) require a nonplanar continuation at those marks. An end condition $H=0$ on this cut is inconsistent with the computed output for every allowed nonzero $\epsilon$.

There are four independent locations of this type in the full annulus. For rotation by $\pi/2$ in the material plane the Enneper second form pulls back to its negative; negating the entire pulled-back form restores the base orientation convention. Repeat for its powers. The four support caps obey rotated versions of (4). They are pairwise disjoint in the larger disk: two adjacent cap inequalities imply one Cartesian coordinate exceeds $\sqrt2T>T+h$, and opposite ones cannot hold together. The four forms can thus be used on their separate open supports with the same Enneper form between. The combined second form is smooth and satisfies all equations pointwise. Four independently chosen real amplitudes yield independent, signed, genuine second-form outputs since each cap contains its own curve (5). Their spatial positions come from a *single* frame integration on the disk.

The prescribed outer flat marked rim of the eventual shell lies further out. To use this input one must extend its full boundary forms across the change in $D$ in R870 (3), release the appropriate exterior incoming characteristic data, and realize the complete outer flat form, one outer position and one full rigid frame. At curvature sign changes, (1) with constant determinant ceases to be the equation. The four real amplitudes and the available bump functions are controls with physically distinct outputs; this calculation supplies no global inverse for that outer boundary problem. The verified family here has a boundary. It has not established the required coupling to the fixed marked cap, a closed-shell normal tube or a prescribed fraction of full-image Hausdorff displacement.
