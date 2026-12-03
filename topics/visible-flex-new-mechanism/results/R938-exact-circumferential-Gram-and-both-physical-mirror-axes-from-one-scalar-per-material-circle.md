# Exact circumferential Gram and both physical mirror axes from one scalar per material circle

Consider the northern part of a rotational material $dt^2+p(t)^2du^2$ on a compact interval $I=[a,b]$ away from the polar point, with $p>0$. Put $Q=\pi/2$. The upper waist, a previously recovered outer annulus, or a single polar disk can supply the ends of this interval. All end data are physical positions in the same absolute coordinates. The parameter $t$ is intrinsic meridional arclength. A positive material clock $dt=\omega(x)\,dx$ can instead be used throughout by applying $\partial_t=\omega^{-1}\partial_x$.

## Fixed mirror data and a necessary test

The axes at $u=0,Q$ have positions $A_0=(a_H,0,z_H)$ and $A_1=(0,a_L,z_L)$. Their unit meridional tangents $T_j=A'_j$ lie in their mirror planes. Their positive circumferential tangents are $e_0=(0,1,0)$ and $e_1=(-1,0,0)$. Write $N_j=T_j\times e_j$. A proposed circumferential second form $\ell_j$ fixes the curvature vector of the unit-speed latitude at each endpoint,
$$
 k_j=-\frac{p'}p T_j+\ell_jN_j .
$$
For an exact material realization the geodesic curvature term follows from $\nabla_e e=-(p'/p)T$. On both mirrors the mixed second form vanishes. In particular $T'_j=n_jN_j$ and $\ell_j n_j=-p''/p$ are genuine axis compatibility conditions on the design.

Let $d=A_1-A_0$, $D_c=|d|$ and $h=d/D_c$. Require uniform positive lower bounds for $p,D_c,e_0\cdot h,e_1\cdot h$ and $Qp-D_c$ on $I$. The last inequality is necessary because each quarter latitude has length $Qp$ and distinct endpoint tangents. The stronger following test applies to a proposed reach at least $r$. The physical latitude has curvature norm at most $K_u=\sqrt{(p'/p)^2+r^{-2}}$. Let $w$ be any unit vector, $\alpha=\angle(e_0,w)$, $\beta=\angle(e_1,w)$ and $L=Qp$. The endpoint tangents must lie within spherical distance $K_uL$. At latitude arclength $s$ the angle of its tangent to $w$ is at least $\max(0,\alpha-K_us,\beta-K_u(L-s))$. Hence
$$
 w\cdot d\ \le\
 \begin{cases}
 L-(\alpha+\beta-\sin\alpha-\sin\beta)/K_u,&\alpha+\beta\le K_uL,\\
 [\sin\alpha+\sin\beta-2\sin((\alpha+\beta-K_uL)/2)]/K_u,&\alpha+\beta>K_uL .
 \end{cases}
$$
Here $|\alpha-\beta|\le K_uL$ follows from the endpoint-distance test. This is a test on the two *simultaneous* physical axes at every $t$.

## A short reference with the prescribed two-jets

Use the chord coordinate $q=(C-A_0)\cdot h/D_c$, $0\le q\le1$, and seek the physical curve as $C=A_0+qd+Z$, $Z\cdot d=0$. In particular $|C_q|\ge D_c$. A latitude representable in this chart has strictly increasing chord projection. Set $c_j=e_j\cdot h$ and prescribe
$$
 Z(j)=0,\qquad Z_q(j)=U_j=D_c e_j/c_j-d,\qquad
 Z_{qq}(j)=V_j=\frac{D_c^2}{c_j^2}\left(k_j-e_j\frac{k_j\cdot h}{c_j}\right),\quad j=0,1 .
$$
Indeed $dq/ds=c_j/D_c$ at each endpoint. Differentiating $C_q=D_c e/(e\cdot h)$ gives the second formula. Both displayed jets of $Z$ are perpendicular to $d$.

Choose once a nonincreasing smooth cutoff $\chi$ on $[0,\infty)$ equal to one near zero and zero on $[1,\infty)$. For $0<\eta<1/2$ set
$$
 Z_0=\sum_{j=0}^1\chi(|q-j|/\eta)\left[(q-j)U_j+(q-j)^2V_j/2\right].
$$
The two supports are disjoint. By direct differentiation and integration by parts on each end, $\int|(Z_0)_q|\,dq\le\sum_j(2\eta|U_j|+\eta^2|V_j|)$. Choose one positive width such that this sum is less than $\inf_I(Qp-D_c)$ uniformly, with strict margin. The length of $A_0+qd+Z_0$ is then at most $D_c+\int|(Z_0)_q|<Qp$. This auxiliary curve only supplies a short comparison for the scalar solve. Its curvature is not a bound on the output. The chosen width is fixed during all later refinements.

## A unique positive root and its regularity

Take any trial $Z_1(t,q)\perp d(t)$ with the same three endpoint traces. Put $\Delta=Z_1-Z_0$ and require $\Delta_q(t,\cdot)\not\equiv0$ at every $t$. For $\lambda\in\mathbb R$ define
$$
 C(t,q;\lambda)=A_0+qd+Z_0+\lambda\Delta,\quad
 a(t,q;\lambda)=|C_q|,\qquad L(t,\lambda)=\int_0^1 a(t,q;\lambda)\,dq.
$$
Writing $V=(Z_0)_q+\lambda\Delta_q$, differentiation gives
$$
 L_{\lambda\lambda}=\int_0^1\frac{D_c^2|\Delta_q|^2+|V\times\Delta_q|^2}{(D_c^2+|V|^2)^{3/2}}\,dq>0 .
$$
Moreover $L(t,\lambda)\ge\lambda\int|\Delta_q|-\int|(Z_0)_q|$ for $\lambda\ge0$. Continuity and compactness give a positive minimum of $\int|\Delta_q|$ and a finite common upper bracket for $L=Qp$. Since $L(t,0)<Qp$, there is precisely one positive root, and at that root
$$
 \lambda L_\lambda\ge L(t,\lambda)-L(t,0)=Qp-L(t,0)>0.
$$
The common bracket and uniform length gap thus give a uniform positive lower bound for $L_\lambda$. These bounds are directly checkable on a concrete finite trial.

Assume the indicated functions and mixed derivatives are continuous, with $p$ and $C(\cdot,\cdot;\lambda)$ possessing at least two $t$ derivatives, two $q$ derivatives and mixed derivatives up to $(2,1)$. For example $C^{2,2}$ data in $(t,q)$ suffice, including this regularity in the quantities used to build $U_j,V_j$. The implicit function theorem gives a $C^2$ scalar, with partial derivatives of $L$ taken at fixed $\lambda$:
$$
 \lambda'=(Qp'-L_t)/L_\lambda,\qquad
 \lambda''=(Qp''-L_{tt}-2L_{t\lambda}\lambda'-L_{\lambda\lambda}(\lambda')^2)/L_\lambda .
$$
The same proof carries three continuous $t$ derivatives if the data have them. In particular a tabulated set of independent roots without differentiable reconstruction is not enough to define this physical map.

The nonvanishing trial condition can be realized even with end two-jets prescribed in $t$. Suppose the two true end collars are chord graphs with the stated traces and positive chord derivatives, and their $t$ two-jets are read at fixed $q$. Interpolate the $t$ jets of $\Delta$ at $a,b$ by quintic Hermite polynomials in $t$, pointwise in $q$, then apply the orthogonal projection to $d(t)^\perp$. The jets at $a,b$ are preserved because the full collar field already lies in these moving planes. All three angular endpoint traces of this interpolant vanish. Its Cartesian components in $q$, for all $t$, belong to the span of the finite collection of input end-jet functions. Choose a nonzero smooth scalar bump of $q$ supported in $(0,1)$ orthogonal in $L^2$ to this finite span. Add its product with a fixed smooth unit vector field in $d(t)^\perp$ and a scalar positive inside $I$ vanishing to order three at both ends. An orthogonal unit field exists along an interval by parallel transport. For all interior $t$ the added component makes $\Delta(t,\cdot)\not\equiv0$. At either end the true length exceeds $L(t,0)$, so the true $\Delta$ is already nonzero there. Since $\Delta$ vanishes at the angular endpoints, nonzero $\Delta$ also means nonzero $\Delta_q$. This gives an initial chart for admissible two-axis data; it does not solve the other metric equations.

## The physical material map and its remaining two equations

Evaluate $C$ and $a$ at the true root and write $\tau=C_q/a$. Let $s(t,q)=\int_0^q a(t,y)\,dy$ and $u=s/p$. Then $q\mapsto u$ is an orientation-preserving diffeomorphism $[0,1]\to[0,Q]$. Define $Y(t,u)=C(t,q(t,u))$. The inverse is $C^2$ under the preceding hypotheses. At corresponding $(t,q)$ put $v=p'u-s_t$, $B=C_t\cdot\tau+v$, and $C^\perp_t=C_t-(C_t\cdot\tau)\tau$. Exact physical derivatives and Gram coefficients are
$$
 Y_u=p\tau,\qquad Y_t=C_t+v\tau,\qquad
 |Y_u|^2=p^2,\quad Y_t\cdot Y_u/p=B,\quad |Y_t|^2-1=|C^\perp_t|^2-1+B^2 .
$$
Thus one solves the strong scalar fields $B=0$ and $|C^\perp_t|^2=1$. The second is a rank condition as well: $|Y_t\times Y_u|/p=|C^\perp_t|$. All three relative Gram entries, their suprema, the signed orientation and the full second form can be evaluated in $q$ without a numerical inverse. For instance $q_t=v/a$, $q_u=p/a$, and at fixed $u$
$$
 q_{tt}=(p''u-s_{tt}-2a_tq_t-a_q q_t^2)/a,\quad
 q_{tu}=(p'-(a_t+a_q q_t)q_u)/a,\quad q_{uu}=-a_q q_u^2/a.
$$
The ordinary chain rule applied to $C$ gives all second position derivatives. For external label displacement away from the waist one must use the corresponding *material* quarter shift in $u$ and the inverse $q(t,u)$.

There is also a local form of the cross equation. Put $k=(I-\tau\tau^T)C_{qq}/a^2$ and $V=C_t^\perp$. Differentiating $B$ in $q$, the terms $\tau\cdot C_{tq}$ and $a_t$ cancel:
$
 B_q=a(C_t\cdot k+p'/p),\qquad B(t,0)=0 .
$
Thus $H=pV\cdot k+p'=0$ and $J=|V|^2-1=0$ are equivalent to exact isometry. Uniform directed bounds $|H|\le h,\ |J|\le j$ give $|B|\le Qh$, $||Y_t|^2-1|\le j+Q^2h^2$. In the orthonormal material basis the Gram defect has the exact spectral norm
$
 \tfrac12\big(|J+B^2|+\sqrt{(J+B^2)^2+4B^2}\big),\qquad
 \det\big((dY)^TdY\big)_{\rm relative}=1+J .
$
To test a *part* of a latitude, the local-to-cross bound requires the entire path from its registered axis to the test interval.

When $\kappa=|k|>|p'/p|$, write $J_\tau v=\tau\times v$. The two possible exact transverse velocities are
$
 V=\frac{-(p'/p)k+\ell J_\tau k}{\kappa^2},\qquad
 \ell=\pm\sqrt{\kappa^2-(p'/p)^2}.
$
Indeed the material normal is $V\times\tau$, so $k=-(p'/p)V-\ell J_\tau V$. The full chord-coordinate velocity is $C_t=V+c\tau$, where differentiating $Z\cdot d=0$ fixes $c=(A'_0\cdot d+q d'\cdot d-Z\cdot d'-V\cdot d)/(\tau\cdot d)$. Such motion preserves the prescribed length: the first variation of length gives $L'=[C_t\cdot\tau]_0^1-\int V\cdot k\,ds=(p'/p)L$, since both boundary terms vanish. This converts the residual into a physical velocity mismatch. The signed square root degenerates at $\ell=0$; the original $H,J$ remain defined there. Advancing this curve in $t$ is not automatically a stable initial-value solver. In fact for fixed $p'/p$ the principal derivative of $V$ with respect to curvature variation in the normal plane is $\delta V=-(J_\tau V)(V\cdot\delta k)/(k\cdot J_\tau V)$. Its square is zero. The global boundary-value formulation can retain both original scalar equations.

For a variation of the trial at fixed material, comparison and axes, write $D=\delta Z_1$. At fixed $q$ its actual position response is
$$
 \delta C=\lambda\left[D-\Delta\frac{\int_0^1\tau\cdot D_q\,dq}{L_\lambda}\right],\qquad
 \delta\tau=(I-\tau\tau^T)\delta C_q/a,\quad
 \delta s=\int_0^q\tau\cdot\delta C_q .
$$
Consequently $\delta B=\delta C_t\cdot\tau+C_t\cdot\delta\tau+(p'/p)\delta s-\partial_t\delta s$ and $\delta |C_t^\perp|^2=2C_t^\perp\cdot\delta C_t-2(C_t\cdot\tau)(C_t\cdot\delta\tau)$. The row removed by the scalar solve is the positive scaling of $\Delta$ independently on each latitude. This kernel must be handled in a finite Newton solve.

At both axes $Y,Y_u,Y_{uu}$ are exactly $A_j,pe_j,-pp'T_j+p^2\ell_jN_j$; $Y_{tu}=p'e_j$ and $Y_{tt}=T'_j$. These jets give a $C^2$ reflected four-quarter circle: position and pure even derivatives are in the mirror plane, the single angular derivative and its $t$ derivative are normal to it. At a true end collar with proper material speed $p$ and prescribed radial two-jet the trial has $\lambda=1$ and $\lambda'=\lambda''=0$ at the join, because the true collar length and its first two derivatives equal those of $Qp$. The inverse arclength reparametrization therefore recovers the actual collar material jets, including its angular labels. The pole itself and any end region failing the strict chord assumptions are retained in their own regular charts. One regular absolute disk is shared by the four reflected quarters when its prescribed data have those reflections.

Every smooth exact solution whose latitudes are strict chord graphs is represented, by taking its true $Z$ as $Z_1$. For the clipped two-axis class the parametrization enforces one whole Gram coefficient, all axis traces and both physical ends before the two remaining scalar equations are solved. Neither the rank along a latitude nor that latitude's embeddedness certifies separation of different latitudes, a whole closed embedding, its normal tube, or a fixed-metric macroscopic family. All such conclusions require the actual resulting positions.

## Whole Gram from the two actual scalar fields

Put $V=|C_t^\perp|$ and $a=V^2-1+B^2$. In the prescribed orthonormal material coordinates the exact relative metric defect is

$$
E=\begin{pmatrix}a&B\\ B&0\end{pmatrix},\qquad
\|E\|_{\mathrm{op}}=\frac{|a|+\sqrt{a^2+4B^2}}{2},\qquad
\det(I+E)=V^2.
$$

Thus genuine uniform enclosures $|B|\le\beta$, $|V^2-1|\le\alpha$ imply

$$
\|E\|_{\mathrm{op}}\le\frac{\alpha+\beta^2+\sqrt{(\alpha+\beta^2)^2+4\beta^2}}2
$$

on the full material domain. Both the material inverse and the field root are part of the same continuous definition above. Independent sampled scalar roots, finite quadrature values or a separate fit on a refined grid do not by themselves prove these uniform enclosures. The positive implicit derivative provides a way to validate the actual root and its physical derivatives on each interval without changing that definition.


## The two different null relations in a global solve

The exact end conditions give $B(t,0)=B(t,1)=0$. Integrating $B_q=aH/p$ over a full quarter therefore gives
$$
 \int_0^1 a(t,q)H(t,q)\,dq=0 .
$$
Thus the local curvature-velocity equation has an integral dependence for each latitude. Independently, multiplying the trial difference $\Delta$ by any positive smooth function of $t$ changes the positive root by the reciprocal factor and leaves the actual $C$ unchanged. This is a parameter gauge. A finite global solver must account for both dependencies; they do not supply additional freely adjustable physical data. The discrete quadrature implementation checks its own weighted identities, while a continuum certificate must enclose the continuous integrals and the common implicit root.
