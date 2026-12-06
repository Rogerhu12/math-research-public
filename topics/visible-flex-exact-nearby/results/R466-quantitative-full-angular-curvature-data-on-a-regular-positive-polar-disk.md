# R466. Quantitative boundary response for full angular curvature on a regular positive polar disk

For every $W>0$ and $0<x_c\le1/2$, the rotational metric specified below has an embedded $C^2$ positive polar filling with a prescribed entire nonconstant angular curvature of normalized Wiener size at most $.017$. Its rim mean and its entire mixed curvature are determined within the stated ball. The bounds (8) below give both quantities directly in terms of the data. In particular the two explicit rational inputs in the last section give genuine nonround embedded caps with a regular pole.

[R371](R371-global-full-curvature-charts-on-positive-rotational-disks.md) already gives existence for every smooth finite projected angular curvature on short positive disks. Here the new conclusions are an explicit radius, a uniform all-frequency error for the mixed output, a quadratic bound for the rim mean, and embeddedness on this particular family. The mixed-curvature prescription of [R399](R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md) and [R407](R407-complete-frozen-negative-mixed-curvature-attained-by-a-genuine-positive-cap.md) uses a different independent row.

## Metric and data

Use the inward conformal coordinate $\tau$ and $g=w^2(d\tau^2+d\theta^2)$, with $u=w_\tau/w$ and $k=-u_\tau=w^2K$. Put $U=313/500$, $k_R=1/25$, $\alpha=2(1-U^2)-k_R$, $\beta=k_R-(1-U^2)$, and
$$
 x=w/W,\quad b_1=\alpha+\beta x^2,\quad b_2=\alpha+2\beta x^2,\quad
 s=\sqrt{1-x^2b_1},\quad u=-s,\quad k=x^2b_2.
 \tag{1}
$$
Thus $x_\tau=-xs$. The intrinsic meridian distance from the pole is $W\int_0^x s(v)^{-1}\,dv$ and $w$ is a smooth odd function of this distance with unit first derivative. Use $U_1=F_\tau/w$, $V=F_\theta/w$, $N=U_1\times V$, and write $(S,P,Q)$ for $w$ times the radial, mixed and angular orthonormal second-form entries. For the rotational solution set $q_0=\sqrt{1-u^2}=x\sqrt{b_1}$, $Q=q_0$, $P=0$, $S_0=k/q_0$. Let $q_c=q_0(x_c)$, $p=\sqrt{k}/q_0$ and $p_c=p(x_c)$.

For the $D_4$ reflections $Q$ is even and $P$ odd, of period $\pi/2$. The independent boundary datum is
$$
 b(\theta)=(Q-\langle Q\rangle)/q_c=\sum_{j\ge1} b_j\cos(4j\theta),
 \qquad A=\sum_{j\ge1}(1+j/16)^2 |b_j| .
 \tag{2}
$$
Define the optical coordinate by $d\xi=p\,d\tau$, with $\xi=0$ at the opening and $\xi\to\infty$ at the pole. The three auxiliary functions and fields are
$$
 \rho=\frac{w\sqrt{k}}{q_0^2}=\frac{W\sqrt{b_2}}{b_1},\quad
 l=\frac{q_c^2}{q_0^2},\quad a=\rho_\xi/\rho,\quad
 X=\frac{q_0(Q-q_0)}{q_c^2},\quad Z=\frac{wP}{\rho q_c^2}.
$$
Since $b_1^2+\beta>0$ on this interval (its minimum is at $x=1/2$), $s^2-p^2=-x^2(b_1^2+\beta)/b_1\le0$. Both $s,p$ are positive and bounded away from zero. From $(\log x)_\xi=-s/p$ we obtain $x\ge x_c e^{-\xi}$ and $l\le e^{2\xi}$. Also $s/p=1+O(x^2)$ and $x$ decays at least exponentially since $s/p$ has a positive lower bound. Hence $xe^\xi$ has a finite positive limit. Direct differentiation gives
$$
 0\le a=\frac{2\beta^2x^4}{b_1b_2}\frac{s}{p}
 \le d_c:=\frac{2\beta^2x_c^4}{b_1(x_c)b_2(x_c)}
 \le d_{1/2}<.043725<.05,\qquad |up|\le 1 .
 \tag{3}
$$
Here $\beta<0$, so the numerator in the rational upper envelope increases and both positive denominator factors decrease on the full interval.

## Full nonlinear solution and boundary estimates

The Codazzi and Gauss equations are $Q_\tau=P_\theta+uS$, $P_\tau=S_\theta-uP$, and $QS-P^2=k$. Using $(q_0)_\tau=uk/q_0$ gives exactly
$$
 X_\xi=Z_\theta+up\,D,\qquad
 Z_\xi=-X_\theta-aZ+\partial_\theta D,\qquad
 D=\frac{l(X^2+Z^2)}{1+lX}.
 \tag{4}
$$
Indeed $Q=q_0(1+lX)$, $P=pq_0lZ$, and $S=p^2q_0(1+l^2Z^2)/(1+lX)$. Equation (2) prescribes precisely the nonconstant part of $X(0)$.

Use $\gamma=5/2$, $\sigma_j=(1+|j|/16)^2$, and the complete norm
$$
 \|f\|=\sum_{j\in\mathbb Z}\sigma_j
       \sup_{\xi\ge0}e^{\gamma\xi}|\widehat f_j(\xi)|,\qquad
 R=\|X\|+\|Z\|,
 \tag{5}
$$
with continuous Fourier coefficients at frequencies $4j$. Cosine coefficients in (2) contribute exactly $A$ under the complex-coefficient convention. For the linear system $X_\xi=Z_\theta+f$, $Z_\xi=-X_\theta+g+h_\theta$, take $X,f,h$ even, $Z,g$ odd. Thus $\widehat g_0=0$ and $\widehat Z_0=0$ exactly. The mean $\widehat X_0(\xi)=-\int_\xi^\infty\widehat f_0(t)\,dt$ has bound $\|f_0\|/\gamma$. For $j\ne0$ the coordinates $L_\pm=X_j\pm i\,\operatorname{sgn}(j)Z_j$ have homogeneous exponents $\pm m$, $m=4|j|$. Integrate the growing mode from infinity and the decaying mode from its value $2\widehat b_j-L_+(0)$ at the opening. For $f_j$ or $g_j$ the combined bound of these integrals is $2/(m+\gamma)+1/(m-\gamma)<1$. For $h_j$ multiply this bound by $m$, giving a constant $<4$ since $m^2+m\gamma-4\gamma^2>0$ for $m\ge4$. The homogeneous contribution is $2A$. Consequently
$$
 R_{\rm out}\le 2A+\|f\|+\|g\|+4\|h\|.
 \tag{6}
$$
In particular angular differentiation of $h$ costs no additional boundary regularity.

The weight $\sigma$ is submultiplicative. Since $\gamma>2$, $lX$ has unweighted-in-$\xi$ Wiener norm bounded by $R$, and $l(X^2+Z^2)$ has norm (5) at most $R^2$. The geometric series gives $\|D\|\le R^2/(1-R)$. On a ball of radius $R<1$, the Lipschitz constant of $D$ for the sum norm is at most $R(2-R)/(1-R)^2$, by the difference-of-products and resolvent identities. Using (3) and (6) gives the ball bound and contraction constant
$$
 2A+d_c R+5R^2/(1-R),\qquad
 d_c+5R(2-R)/(1-R)^2 .
 \tag{7}
$$
At $A\le.017$, $R=.05$ these are strictly below $.05$ and $.591$ respectively. Contraction in (5) produces a unique solution in the ball. On any smaller invariant ball $R$ the difference from the homogeneous solution is bounded by $E_c=d_cR+5R^2/(1-R)$. Its homogeneous rim has $Z(0)=-\sum b_j\sin(4j\theta)$ and zero $X$ mean. The exact boundary estimates are
$$
 \left\|\frac{P(0)}{p_cq_c}+\sum b_j\sin(4j\theta)\right\|_{\sigma}
 \le E_c,\qquad
 \left|\frac{\langle Q(0)\rangle}{q_c}-1\right|
 \le \frac{R^2}{\gamma(1-R)} .
 \tag{8}
$$
The second estimate uses only the mean of $upD$. The Wiener norm in the first estimate is the frequency sum at the opening. Hence it also bounds the uniform angular error. The fixed-point estimate gives Lipschitz dependence of the complete pair in (5) with constant $2/(1-.591)$ for a change of the normalized input in (2).

## Polar extension, period and embedding

The two powers in $\sigma_j$ give continuous angular derivatives through order two by uniform convergence. Equation (4) then gives the radial derivatives required for classical Gauss and Codazzi on the punctured disk. The perturbations of $S,P,Q$ are $O(x^{\gamma-1})$ and those of their physical orthonormal entries are $O(x^{\gamma-2})$. In particular the shape at the pole tends to $(\sqrt\alpha/W)I$. Also $Q>0$ and $QS-P^2=k>0$ give positivity throughout.

Integrate the compatible frame and position systems on the universal cover. Rotational holonomies around the parallel circles are conjugate. Their angular matrix tends uniformly to the rotation generator with magnitude one about the normal at the pole, since $u\to-1$, $P,Q\to0$. Consequently full rotational holonomy is exactly the identity. Its translation length is independent of the circle by conjugation and at most $2\pi w$, hence vanishes. Coefficient periodicity also makes the quarter rotational holonomies conjugate. Their principal rotation angle tends to $\pi/2$ at the pole and so equals $\pi/2$ on every parallel. The whole affine quarter symmetry fixes the polar point. Positions have a unique limit there by the vanishing circumference and finite meridian length. In a smooth material Cartesian chart, $dF$ is bounded by the metric and its ordinary derivative on the punctured chart is bounded by the Gauss formula. Curves joining points near the pole can be taken inside the punctured chart with length at most a fixed multiple of their Euclidean distance. Thus $dF$, and hence $N$, extend continuously. The Gauss formula and the umbilic limit now give continuous second derivatives across the pole (integrate on line segments and pass to a limit), so $F$ is $C^2$ and immersive there.

Choose the vertical vector with $N$ downward at the pole. In the cap, $s>.85$, $q_0<.52$, $p>.9$ by (1), and $|lX|,|lZ|\le.05$. Thus $\sqrt{S^2+P^2}<1.12 S_0$ since $|S/S_0|\le(1+.05^2)/(1-.05)$ and $|P/S_0|\le.05/.9$. Along any meridian the normal tilt is at most $1.12\int S_0\,d\tau=1.12\arcsin(q_c)<.62$, using the rotational meridian. It follows that $-N_z>.81$ and horizontal projection is a local diffeomorphism everywhere. For a parallel the projected tangent has positive turning numerator $(V\times V_\theta)_z=Q(U_1)_z+uN_z>.85\cdot.81-1.05\cdot.52>0$. Its winding is one near the regular pole, hence one at every radius by continuity. In detail the linear isometry at the pole maps small material circles to first order to horizontal circles; the positive turning fixes the sign. A regular plane circle with positive turning and total turn $2\pi$ is a simple strictly convex curve (each oriented tangent direction occurs once and gives a supporting line). The boundary projection thus has degree one on the enclosed region and zero outside. All local projection degrees have the same sign, so the full projection is a graph over that region. This proves embeddedness.

## Eliminating the mean on a physical lower seam

Suppose a candidate is developed from a regular upper pole to a lower joining circle with the same $u$, the same entire $P$ and the same nonconstant $Q$ as an actual lower disk. Suppose the lower disk's material quarter-turn is a spatial rotation of angle $\pi/2$ about $+z$, with $(U_1)_z\ge d>0$ along the circle. Write $Q_{\rm upper}=Q_{\rm lower}+c$ and suppose $|c|<d/\pi$. Then $c=0$.

To see this, fix the initial frame. For the interpolation $Q_t=Q_{\rm lower}+t$, the angular frame has body angular velocity $(Q_t,-P,u)$. Its spatial quarter-rotation $G_t$ has principal angle $\eta_t$ and oriented axis $z_t$ near $z$. Duhamel's formula gives $\|G_t-G_0\|_2\le L|t|$ and $\|U_{1,t}-U_{1,0}\|_\infty\le L|t|$, $L=\pi/2$. Since $L|t|<1/2$, the principal angle remains strictly between zero and $\pi$ (the identity and every half-turn are at operator distance at least $\sqrt2$ from this quarter-turn, by the rotation-angle triangle inequality). The axis sign is continuous. The equation $(I-G_0)z_t=(G_t-G_0)z_t$ implies $|(z_t)_\perp|\le L|t|/\sqrt 2$ and hence $|z_t-z|\le L|t|$. Differentiation of the principal angle projects the spatial angular velocity onto $z_t$, giving
$$
 \eta'_t=\int_0^L U_{1,t}(\theta)\cdot z_t\,d\theta
 \ge L(d-2L|t|)>0 .
$$
At both true ends the principal angle is $\pi/2$, forcing $c=0$. This uses the same principle of positive holonomy variation as [R452](R452-a-positive-holonomy-weight-controls-the-complete-frozen-mean.md) in the present orientation. Once $c=0$, a common positive-$Q$ seam with matching metric jets has full second form fixed by Gauss and full spatial match by [R462](R462-the-positive-central-band-between-two-independent-polar-caps.md). The disk theorem gives the regular upper endpoint. The existence of an intervening metric for which the entire lower $P$ agrees remains open.

## Two explicit nonround inputs

Use denominator $10^{12}$ for the cosine coefficients $b_j$ in (2). The following are complete polynomials, with every omitted coefficient zero. They are independent boundary inputs. The displayed bounds come from (7) and (8) using exact rational arithmetic.

| $x_c$ | successive signed numerators | $A$ (upper bound) | invariant $R$ | normalized mixed error | normalized mean error |
|---|---|---:|---:|---:|---:|
| $1/2$ | $-2723633387,-1328275,-1002,-1$ | $.003076410$ | $.00666821$ | $<.000515385$ | $<.000017906$ |
| $1/4$ | $-543504116,-14681,-1$ | $.000613584$ | $.00123731$ | $<.000010139$ | $<.000000614$ |

The integers were selected by rounding the normalized trace from a 72-angle, 64-central-cell floating positive-band calculation with the single-harmonic lower height $-.0007125\cos4\theta$ and the previously selected radial controls. The physical opening inputs above are exact definitions. Identifying the complete true middle-band Cauchy data with either of these caps requires a separate residual and matching proof. The rational verifier only reads the frozen coefficients, independently of the numerical selection.

[Exact inputs](../notes/2026-12-06-e68bc6c3-positive-pole-wiener-opening-traces.json) · [Rational verifier](../notes/2026-12-06-e68bc6c3-positive-pole-wiener-opening-verify.py) · [Selection source](../notes/2026-12-06-e68bc6c3-positive-pole-wiener-opening-select.py)
