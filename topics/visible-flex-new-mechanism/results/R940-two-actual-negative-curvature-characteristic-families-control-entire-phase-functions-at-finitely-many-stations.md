# Two families of genuine negative-curvature characteristics control complete phase functions at finitely many material stations

**Proved.** Use one analytic subinterval with $a d\ne0$ in an [installed U-sphere exterior transfer](R940-a-closed-thick-initial-U-sphere-carries-exact-moving-exterior-collars-on-all-four-sides-of-both-unchanged-disks.md). Take a receiving slice **inside** its pulse, not the subsequent Euclidean exit. On a regular subinterval of that slice, choose any finite list of distinct material labels $w_l$. For every fixed nonnegative integer $D$ and finite integer $k\ge1$, there is a bounded linear right inverse for the local first-variation problem with outputs
$$
 \partial_w^d(\alpha,\beta)(b,w_l,\lambda),
 \qquad 0\le d\le D,\quad .02\le\lambda\le1.
$$
Here $(\alpha,\beta)$ are tangential position components in the actual moving frame. The input is a **single phase-independent scalar variation of the metric** vanishing near both ends of a short negative-curvature strip. Give output order $d$ norm $C^{k+D-d}$ in phase; the input has $k+D$ continuous derivatives. Constants may depend strongly on the labels, order, transfer and strip length. Directions furnished by actual isometric families of the installed collars, with a changed common metric per direction, have dense image in these output spaces. The right inverse itself is for the local linear problem. This result concerns the complete continuum of phases but not a continuum of independently prescribed transverse labels.

## The receiving slice and its two separated speed ranges

In the [weighted construction](R940-an-exact-weighted-transfer-carries-the-whole-clipped-rim-to-a-flat-material-exit-with-nonparallel-rulings.md) write $s$ from the pulse entrance, $b=\delta/2$, $f(z)=z^3(1-z)^3$, $p=a^4d^4$, $r=1-\eta\delta^2p f(s/\delta)$ with fixed $\eta>0$. Since $f''(1/2)<0$, the Gauss curvature $K=\eta p f''/r$ is strictly negative on a neighborhood of the slice on each compact subarc with $a d\ne0$. The actual transverse entry $N$ is separated from zero there for small $\delta$. Indeed $N=a\nu_0+O(\delta^2)$, $M=O(\delta)$, with the same estimates for any fixed finite number of phase derivatives on the interior subarc. Here $\nu_0^{-1}=\sqrt{m^{-2}-h^2}$.

Write $\dot Y=\alpha e_1+\beta e_2+\gamma\mathcal N$, $U=(\alpha,\beta)^T$, $R=\dot r$. The three first-variation equations of $ds^2+r^2dw^2$ are
$$
 \gamma=(\beta_w+r_s\alpha-R)/(rN),\quad
 \alpha_s=L\gamma,\qquad
 \beta_s=-\alpha_w/r+(r_s/r)\beta+2M\gamma .
$$
Thus $U_s=A U_w+C U+vR$ with smooth lower-order coefficients and
$$
 A=\frac1r\begin{pmatrix}0&L/N\\-1&2M/N\end{pmatrix},
 \qquad v=-\frac1r\binom{L/N}{2M/N}.
$$
Its speeds and input determinant are
$$
 c_\pm=\frac{M\pm\sqrt{-K}}{rN},\qquad
 \det(v,Av)=-\frac{(L/N)^2}{r^3}\ne0 .
$$
The signs label branches, not their ordering. At $s=b$ their leading terms are $\pm\sqrt{-\eta p f''(1/2)}\,\sqrt{m^{-2}-h^2}/a$. Since $m^{-2}$ has derivative bounded away from zero on the whole compact phase interval, each branch is strictly monotone in phase, with derivative separated from zero. Their ranges are disjoint, one positive and one negative. These facts hold for a sufficiently small fixed positive $\delta$, also on slightly extended phase intervals by continuity. The nonzero determinant gives a nonvanishing input coefficient in **each** characteristic equation.

## A bounded inverse on one station

Fix $w_l=w_0$ and take a further small $\epsilon>0$, with $[b-\epsilon,b]$ strictly in the negative region under consideration. Use
$$
 t=(s-b)/\epsilon,\qquad x=(w-w_0)/\epsilon,\qquad
 R=\epsilon^{-1}F(t,x).
$$
Start with zero variation at $t=-1$. Use a smooth matrix of left eigenvectors $S$ of $A$ and put $Z=SU$. Then
$$
 \partial_t Z_i=c_i(t,x,\lambda)\partial_x Z_i+
     \epsilon\sum_j B_{ij}(t,x,\lambda) Z_j+v_i^*(t,x,\lambda)F(t,x),
 \qquad v^*=Sv.
$$
Here and below these coefficients are evaluated in the scaled variables. On a fixed bounded domain containing all backward domains of dependence they are uniformly smooth for fixed base transfer; the speeds and $v^*$ differ in every fixed finite norm from their values at $b,w_0$ by $O(\epsilon)$. Smooth eigenvectors exist explicitly, for example left rows proportional to $(1,-r c_i)$. The derivative terms of $S$ in the lower-order matrix carry the same factor $\epsilon$. The output jets of $Z$ in $x$ are invertible triangular combinations of the requested jets of $U$ in $w$, with diagonal factors $\epsilon^d S(b,w_0,\lambda)$.

Let $X_i(t;x_f,\lambda)$ solve $X'_i=-c_i(t,X_i,\lambda)$ backwards from $X_i(0)=x_f$. For $t$ in a fixed closed subinterval of $(-1,0)$ containing the temporal support below, the two maps
$$
 \lambda\longmapsto X_i(t;0,\lambda)=-t c_i^0(\lambda)+O(\epsilon)
$$
have disjoint ranges and smooth inverses $\Lambda_i(t,x)$ on the slightly extended intervals. Superscript zero denotes the value at the receiving station. Derivatives of the inverse charts are uniformly bounded through any required fixed order. This follows by smooth ODE dependence and the phase derivative bounds. The inverse labels are defined using the **actual** characteristics. Replacing their arguments by limiting straight lines would not by itself give small operator norm on the highest derivatives.

For $0\le h\le D$ choose smooth functions $a_h(t)$ supported inside that temporal interval with
$$
 \int a_h(t)(-t)^{-d}\,dt=\mathbf 1_{d=h},\qquad 0\le d\le D .
$$
They exist by inversion of the Gram matrix of the linearly independent powers against a nonnegative smooth bump positive on an open subinterval. On the two disjoint ray charts define one real input
$$
 F(t,x)=\sum_{h=0}^D a_h(t)\,f_{ih}(c_i^0(\Lambda_i(t,x))).
$$
There is no phase argument of $F$. Each $f_{ih}$ is a one-dimensional function on the corresponding speed interval. Extend it boundedly in $C^{k+D}$ to the slightly larger interval and taper to zero outside, preserving its entire jet on the original interval. Endpoint Taylor polynomials with smooth outer cutoffs give such an extension. Set the input to zero elsewhere.

First discard the coupling term. The output is the integral of $v_i^*F$ on the $i$-th characteristic. At $x_f=0$ the speed argument in the definition of $F$ equals $c_i^0(\lambda)$ **exactly**. Its first derivative in $x_f$ is $(-t)^{-1}+O(\epsilon)$, and its higher derivatives in $x_f$ are $O(\epsilon)$, because the limiting composition is $c_i^0(\lambda)+x_f/(-t)$. These estimates hold with any fixed finite number of phase derivatives on the input support. Therefore
$$
 \partial_{x_f}^d Z_i(0,0,\lambda)
   =v_i^{*0}(\lambda) f_{id}^{(d)}(c_i^0(\lambda))
     +O(\epsilon)\max_{i,h}\|f_{ih}\|_{C^{k+D}}
$$
in $C^{k+D-d}$ for each $d$. This uses the moment equations and the ordinary chain rule at the exact input arguments, not continuity of translation in an operator norm.

The coupled terms change this estimate by $O(\epsilon)$ in the same operator norms. Indeed integrate the diagonal transport equations on their respective characteristics. On the norm consisting of the supremum over time of the $C^{k+D}$ norms in $x,\lambda$ the integral of $BZ$ composed with the smooth flows is bounded by a constant times that norm of $Z$. This follows by differentiating the integral with its smooth characteristic arguments; on the bounded domain of dependence all flow derivatives of the required orders are bounded. Multiply by $\epsilon$ and absorb. The uncoupled term already has bounded norm of this order by the construction of $F$.

The leading diagonal operator has an explicit bounded right inverse: compose each requested output divided by $v_i^{*0}$ with the inverse speed map, then take $d$ primitives with fixed integration constants. The loss of $d$ derivatives in the output norm is exactly recovered. Compose this inverse with the true response. The result on the output space is $I+O(\epsilon)$, invertible by the convergent geometric series for sufficiently small fixed $\epsilon$. The construction, including the input rescaling, now gives a bounded right inverse. If station separation is small, further reduce $\epsilon$ so all their backward cones and supported inputs are disjoint. Their right inverses add without cross-effects.

## Which of these directions are furnished by actual common metrics?

The last construction allowed smooth or finitely differentiable scalar inputs with compact lateral support. It did not assume that such data could be shot through an elliptic region. To obtain density by genuine two-sided collar deformations, keep the input supported in the short longitudinal interval but use on it
$$
 R=p(w)(s-b+\epsilon)^3(b-s)^3 Q(s,w)
$$
for polynomial $Q$. Approximate the constructed input divided by the indicated fixed factors on its support, extending this quotient by zero where the original input vanishes in a neighborhood of the edges. Tensor polynomial approximation in $C^{k+D}$ on the closed piece suffices, with the norm on the short interval taken from inside. The actual right-inverse inputs have this regularity jointly in $s,w$ by construction. The local hyperbolic evolution estimates above give convergence of all the requested output norms. The perturbation is set to zero in the preceding and following longitudinal pieces.

For each of these polynomial directions the metric $r+\theta R$ in the pulse uses the same weight at all transverse breaks, with analytic removable quotient in the regular Gauss–Codazzi equations. At the two new time interfaces its first two jets match. For sufficiently small $|\theta|$ the perturbed analytic solution continues through the remainder of the original short pulse, with the flat outlet and the full initial sphere treated as in the installation proof. To justify the interval here, choose the base pulse width using the analytic majorant with a strict margin on slightly larger complex transverse domains and with the forcing bounded by more than its unperturbed bound. On each subinterval the weighted forcing perturbation and the necessary first transverse derivatives have finite suprema on these domains for each polynomial. Shrink $|\theta|$ to keep the same bounds. The majorant recursion in scaled longitudinal time applies also to piecewise analytic right sides with these uniform bounds: successive time integrals are split at the two fixed joins, and the scalar positive majorant is unchanged. Equivalently use successive analytic short-time continuations with shrinking transverse neighborhoods. No uniform lower bound on $|\theta|$ over all polynomial approximations is asserted. Uniqueness on the local negative region identifies their derivatives with the response computed above.

Finally, at $b$ the perturbation of $r$ and its first two jets vanish. The normal position component is obtained with top term $\beta_w/(rN)$. The remaining two normal frame rotations have top terms $\beta_{ww}/(r^2N)$ and $(-\alpha_{ww}+2(M/N)\beta_{ww})/(r^2N)$, in addition to the in-plane rotation with top term $\alpha_w/r$ after fixing the position. Further transverse derivatives of $N,M$ have the same nonsingular triangular leading pair up to the additional unit-frame factors. Thus increasing the order by three also gives density for full phase functions of finitely many true position, frame and curvature jets. This is a local first-variation result on a negative-curvature section. It neither contradicts the [flat-base scalar constraint](R940-the-full-phase-outlet-response-is-one-scalar-ray-transform-with-an-exact-finite-quadratic-defect.md) nor asserts an inverse for the entire complementary annulus.
