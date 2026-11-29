# R827. A whole closed ring with the angular speed of the fixed material

Use the R743 material radius $\ell$ and the actual clockwise label $s\in\mathbb R/P\mathbb Z$. On either annulus work in the world coordinates of both circumferential halves. Write $S$ for the fixed source embedding, $a=|S_s|=\sqrt{(g_0)_{ss}}>0$ and $X$ for a supplied $C^2$ periodic R821 position. All R821 coordinates, including its twelve nonplanar rotation coordinates, remain free. This result adds one scalar $t$, gives a continuous material construction and identifies an explicit family at every physical phase. The radial and mixed metric equations and full shell qualification remain open.

## 1. Angular normalization with a compensated root

Let $c=c(\ell)$ be the product of two $C^2$ quintic smooth steps. It rises from zero at $.050069$ to one at $.052$, stays one through $.598$, and returns to zero at $.602$. Each end has vanishing first and second derivatives. Let $E_0(\ell,s)$ be the periodic angular velocity increment constructed in §3, with integral zero. It also vanishes on both prescribed bands. Put
$$
 p=X_s,\quad b=p+tE_0,\quad v=|b|,\quad T=b/v,\quad j=v+tc(a-v).
 \tag{1}
$$
Require $v,j>0$ at each material point. For $0\le t\le1$ positivity of $v$ implies positivity of $j$. Seek $A(\ell)$ so that
$$
 n=(T-A)/|T-A|,\qquad \int_0^P(jn-p)\,ds=0.
 \tag{2}
$$
The physical position is
$$
 Y(\ell,s)=X(\ell,s)+\int_0^s(jn-p)\,ds'.
 \tag{3}
$$
Its seam position and its complete angular derivative agree across the two halves when both are read in the same world coordinates. It is periodic, it preserves $X(\ell,0)$, and $|Y_s|=j$. At $t=1$, $c=1$ gives $|Y_s|^2=(g_0)_{ss}$ pointwise. On an interval with $c=E_0=0$, $A=0$ gives $Y=X$ throughout the whole ring. This last property preserves the exact subset of marked outer sleeves even when that subset contains only part of a ring.

Here is a quantitative certificate valid for the usual integral or any specified positive quadrature $Q$. In the latter case replace (2) by $Q(jn-p)=0$. For the normalized average $\langle f\rangle=Q(jf)/Q(j)$ define
$$
 C=\langle TT^T\rangle-\langle T\rangle\langle T\rangle^T,\quad
 \mu=\operatorname{tr}C-\lambda_{\max}(C),\quad
 m=\left|Q(jT-p)\right|/Q(j).
$$
If $\mu>0$ and $m<3\mu/8$, (2) has a unique regular root with
$$
 |A|\le (1-2m/\mu)^{-1/2}-1<1.
 \tag{4}
$$
Indeed the potential $\langle |T-A|\rangle + A\cdot Q(p)/Q(j)$ has gradient $-Q(jn-p)/Q(j)$. For unit $e$, on $|A|\le r<1$, its directional Hessian is bounded below by
$$
 \frac{\langle|e\times(T-A)|^2\rangle}{(1+r)^3}
 \ge\frac{\operatorname{tr}C-e^TCe}{(1+r)^3}
 \ge\frac{\mu}{(1+r)^3}.
$$
The omitted term in the middle bound is the square $|e\times(\langle T\rangle-A)|^2$. Integrating on each ray from zero gives outward derivative at least $-m+\frac{\mu}{2}(1-(1+r)^{-2})$. This is positive on every sphere strictly between (4) and one. Minimization in its closed ball gives an interior root and (4). Noncollinear support gives strict convexity: equality on a segment between two putative minima would put almost every $T$ on their common affine line. $\mu>0$ excludes that distribution. A continuous nonconstant tangent whose image contains an arc has $\mu>0$ for positive full-support mass. No sampled lower bound is transferred to the continuum. The case $m=0$ gives $A=0$ directly.

## 2. The same position, its derivatives and the old subspace

Write $f=jn$, including its dependence on $p=X_s$, $p_0=S_s$, the prescribed phase reference and $A$. The negative root derivative is $\int j(I-nn^T)/|T-A|\,ds$, positive definite on the certified branch. Integration on the whole period gives $A_\ell$ by ordinary implicit differentiation. Two radial derivatives require care because a $C^2$ parent need not have $X_{\ell\ell s}$. In a differentiated integral replace the term with this derivative by
$$
 [f_p X_{\ell\ell}]_0^s-\int_0^s \partial_s(f_p)X_{\ell\ell}\,du .
 \tag{5}
$$
Apply the same formula separately for the source $S$ and each $C^2$ reference position entering $E_0$. The remaining terms use first derivatives of their angular velocities, $A_\ell$, the ordinary smooth derivatives of the functions in (1), and the known step derivatives. Formula (5) follows for $C^2$ inputs by periodic smoothing on compact sets, integration by parts and uniform convergence of all derivatives through order two. For a full circumference the endpoint terms cancel. This proves that the period map has the required two radial derivatives and that the implicit root is $C^2$ in $\ell$ on each regular branch. In (3) the same argument includes the endpoint terms. Thus $Y,Y_\ell,Y_s,Y_{\ell\ell},Y_{\ell s},Y_{ss}$ come from the one position, including on both actual transition intervals. The same proof applies at piecewise smooth seams with common source and parent two-jets. The regularity argument in (5) uses the continuous angular integral. A finite positive quadrature has the root bound (4), while point evaluations of a general $C^2$ parent need not possess the mixed third derivative $X_{\ell\ell s}$. For the finite calculation in Section 4, the six observed jets are derivatives of its specified periodic tensor position.

At $t=0$ (2) has $A=0$, $Y=X$ for every old vector, so every old control column has exactly its original value. For the new column at zero, put $h=|p|$, $U=p/h$ and $\Pi=I-UU^T$. Then
$$
 \left(\int h\Pi\,ds\right)A_t
 =\int\{E_0+c(a-h)U\}\,ds,\qquad
 Y_{st}=E_0+c(a-h)U-h\Pi A_t.
 \tag{6}
$$
For general $t$ all terms $db=dp+E_0\,dt$, $dv=T\cdot db$, $dT=(I-TT^T)db/v$ and $dj=(1-tc)dv+c(a-v)dt$ are retained. The full change of each of the other two metric components is read from $Y_\ell=X_\ell+\partial_\ell\int_0^s(jn-p)$ and $Y_s=jn$. In particular $\partial_\ell c$, $\partial_\ell E_0$ and $\partial_\ell A$ are present. Angular normalization does not imply either $|Y_\ell|^2=(g_0)_{\ell\ell}$ or $Y_\ell\cdot Y_s=(g_0)_{\ell s}$.

## 3. A regular all-phase source example, including the short entrance transition

For the R775 zero-control reference $X^0_\lambda$ on $.045\le\ell\le.602$, the R743 thin material term $\psi$ is zero. Write $u$ for its signed inward normal coordinate, let $Q_\beta$ rotate through $\beta=.5074\lambda$ about the $x$ axis, and let $w$ be the R775 step on $[.052,.598]$. Its true angular velocity is
$$
 p^0=(1-w)(1+k_\lambda u)T_\lambda+w(1+k_0u)Q_\beta T_0,\qquad a=1+k_0u.
 \tag{7}
$$
The tangents here are the real three-dimensional vectors in the $YZ$ plane. The signed angle from $T_0$ to $T_\lambda$ on either main sheet is $1.0148\lambda D_i\in[0,1.0148\lambda]$; it is zero on each actual U. Thus the angle between the two summands in (7) is at most $.5074\lambda$. Both scalar weights before convex mixing exceed $1-.0440(10.23)>.549$. Projection onto the bisector gives $|p^0|>.549\cos(.5074/2)>.53$. The two physical halves have opposite velocities at $s,s+P/2$ and the same $a$ there. On the main sheets this follows from $v\mapsto-v$, the even angle and the sign reversal of the directed line curvature. On both U's the true turn parameter and signed curvature coincide and the tangents differ by sign.

Take an entrance cutoff $e$ rising on $[.045,.050]$, equal to one through $.052$, and falling to zero on $[.052,.053]$, again quintic with flat two-jets. Put
$$
 E_0=e(a-|p^0|)p^0/|p^0|
$$
on this interval, and zero elsewhere. It integrates to zero on every ring by the two-half sign. A compensated expression for $a^2-|p^0|^2$ is
$$
 (1-w)(k_0-k_\lambda)u\,[2+(k_0+k_\lambda)u]
 +w(1-w)|(1+k_\lambda u)T_\lambda-aQ_\beta T_0|^2 .
 \tag{8}
$$
On $[.045,.050069]$ the actual R743 meridian still has $u=0$ and $w=0$, so $E_0$ and its first two radial derivatives vanish on the entire forced region. These are genuine material distances. The first nonconstant meridian begins only after $.05+.138(.0005)$. On the rest of the rising $c$ transition, $e=1$, hence for $t=1$ the pre-corrected velocity on the explicit reference already has length $a$. On $[.052,.598]$ (1) imposes $j=a$ directly. For $\ell\ge.598$ the reference is the rigid R750 image of the actual source, hence it already has its correct angular speed.

One may also start with the R821 continuum field applied to this reference. Give the opposite central main-sheet rotation windows the same small rotation amplitude about the world $Z$ axis, vanishing with $\lambda$ and with the original R817 radial cutoff. Leave the U windows zero. The two R821 rotated velocities are opposite, so its closure root is identically zero and its speed is still $|p^0|$. This choice agrees with $p^0$ on the support of $E_0$. At nonzero amplitude a central planar tangent has positive $Y$ component and its rotation gains an $x$ component. Elsewhere the unchanged U tangents span the $YZ$ plane: the common map $(1-w)I+wQ_\beta$ on that plane is invertible, and every U sweeps a half-turn. Thus the ring is nonplanar at every radius with nonzero rotation. For the new child the two vectors $b$ are opposite and the weights $j$ equal. Its root in (2) is again $A=0$ at every $\lambda,t$ in $[0,1]$. On the entrance interval the pre-correction gives a positive scalar multiple of $p^0$, and elsewhere $b=p$. This proves regularity of these angular velocities throughout this explicit family. At $t=1$ the fixed angular metric holds on the whole actual range $.045\le\ell\le\mathrm{ANCHOR}$, including both sides of the long S. On $0\le\ell<.045$ (3) retains the supplied parent. For general old controls the exact angular conclusion is confined to $c=1$ and those other intervals on which the actual parent or pre-correction already has the source speed. No endpoint fit, mixed metric, normal tube or full-shell claim follows from this example.

## 4. Finite position and computation

A finite realization uses the original fixed-source $h_g$ at all native labels. It solves the compensated three-component period equation on the whole ring, archives the original angular integral and the new residual separately, and integrates a periodic tensor polynomial of $jn-p$ after removal of that polynomial's own mean. This produces a single $C^2$ position per radial/angular table. Its actual $Y_s$ includes the polynomial mean subtraction, so **all three Gram components, including the angular one, are measured**. Separate work and validation labels are read on each of two finite positions, with a direct six-jet comparison between those positions. The zero-amplitude old values and original columns are inherited only at identical material and source identities. At nonzero amplitude the changed Gram rows, all old and new derivatives, sign checks, complete spectra, physical shells, two normal signs, diameter and all actual hard bands require their own observations. A failed root is retained as a failure of that proposed finite chart. A regular chart or a finite residual does not certify continuous all-phase qualification.
