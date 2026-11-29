# R150. A signed all-frequency compatibility functional of the original two-sided regular problem, and nonlinear elimination of one mean obstruction

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** On the original selected trial, the derivative of the cosine of the complete physical quarter rotation gives a single joint identity from the actual waist through both whole bulk intervals to the true regular outer chart. It uses every angular frequency, including the moving and material means, and does not linearize around an assumed global solution. Its signed selected-volume error is at most
$$
  1.01\,10^{-5}\|h\|_{L^2_rL^2_\phi}+4.9\,10^{-8}|\kappa|.
$$
The endpoint comparison to the *actual* regular long-segment graph costs less than $3.4\,10^{-25}\|h(R)\|_2$ besides its two prescribed physical rows. At the waist one reads the ordinary moving mean of this same $h$, with nonmean contamination $<2\,10^{-22}\|h(0)\|_2$. Full physical source and jump pairings enter the identity.

There is also an exact nonlinear reformulation on the original raw $10^{-4}$ neighbourhood. Allow one scalar multiple of a normalized ordinary mean source near the waist, leaving the true planar waist and the whole regular outer graph prescribed. Its signed compatibility coefficient has magnitude $>1.35$. Every solution of these relaxed equations has that scalar **exactly zero**. This removes one scalar consistency obstruction in a projected two-sided construction. The remaining functional boundary match, regular evolution and phase are still equations.

## Circle functional and the exact off-shell identity

Write $L=\pi/2$, use normalized measure on the moving circle, $e_2=(0,1)$, $m=\Pi v$ and $\xi=\beta/\gamma$. For any admissible reflected raw $Q=(u,v)$, put
$$
 A=(a/m,-au/m,\xi v/m),\quad E'=E\widehat A,\quad E(0)=I,\quad
 H_r(Q,\nu)=\tfrac12[\operatorname{tr}E(L)-1].
 \tag{1}
$$
The hat is the cross-product matrix. Here $r$ labels the instantaneous metric coefficients. This scalar is $\cos$ of the quarter holonomy angle. Changing the frame origin, or using the true material angle $\Theta_\phi=v/m$, leaves it invariant. At fixed material angle the vector generating (1) is $(a C,-a B,\xi)$, with $C=(1/v)\circ\Theta^{-1}$, $B=(u/v)\circ\Theta^{-1}$.

Use the radial skew vector $D=(ad/m,-a(\gamma Kv+du/m),\xi dv/m-\beta u)$ with $d=-\beta I(u^2+Kv^2)$. The complete [moving curvature identity](R133-supplement-moving-frame-with-complete-residual-and-mean.md), in the cross-product convention of [SIGNEDWAIST](R150-nonlinear-signed-root-to-waist-physical-mean-with-full-negative-source.md), reads
$$
  A_r-D_\phi+D\times A=D_Q A[f],\qquad f=Q_r-F_\nu(Q).
$$
This holds even off shell. In particular the source mean is included in $D_Q A[f]$. Ordinary differentiation of the right fundamental matrix in (1) gives
$$
              \frac{d}{dr}H_r(Q(r),\nu)=D_QH_r(Q,\nu)[f].                \tag{2}
$$
Indeed $D_\phi-D\times A$ alone changes the angular endpoint matrix by the commutator of $E(L)$ with the common value $D(0)=D(L)$, of trace zero. The other term is precisely the first variation in (1), with its positive sign. This avoids any choice or differentiation of rotation axis along a non-flat trial.

Set $Q_b=Q_0+\delta_* Z$, $\nu_*=\nu_0+\delta_*$, $f_b=(Q_b)_r-F_{\nu_*}(Q_b)$. For the original linear equation
$$
 h_r=D_QF_{\nu_*}(Q_b)h+\kappa\,\partial_\nu F_{\nu_*}(Q_b)+g
$$
write $T(r)=D_QH_r(Q_b,\nu_*)[h]+\kappa\,\partial_\nu H_r(Q_b,\nu_*)$. Differentiate (2) along $Q_b+\epsilon h,\nu_*+\epsilon\kappa$. On each smooth piece this gives the **signed** identity
$$
 T(R)-T(0)=\int_0^R
  \left[D_QH[g]+D_Q^2H[h,f_b]+\kappa\,\partial_\nu D_QH[f_b]\right]dr
                    +\sum_jD_QH_{r_j}(Q_b)[h_j^+-h_j^-].                \tag{3}
$$
The selected repaired field is continuous so there is a single functional on both sides of every interface. The independent physical jumps have no radial volume weight. The compact metric variation in $T$ vanishes at both endpoints. A moving/material trace and a volume source are never interchanged. By the bounds below this formula extends to the real graph realization of piecewise solutions with the stated endpoint traces, integrable sources and summable jumps. One can first use smooth approximation, or differentiate the finite-dimensional angular ODE distributionally by testing the linear equation against its smooth adjoint weight. In the latter proof the endpoint functional is a continuous pairing with a smooth angular function on each radial piece. The $A_bh_\phi$ term is integrated by parts on the periodic circle, so raw $L^2$ solutions with distributional radial derivative and the original weak traces give the same identity. Finitely many physical interfaces are sufficient here.

## Actual joint operator and off-shell constants

Uniformly on the whole selected interval, $|m|>\mu=1.0679$ and $v<0$. For the first bound use the raw mean gap $1.068$ in [SM.1,29](R144-supplement-mean-exact-compact-centres-on-the-selected-metric.md) and $3.861\,10^{-18}+19\,10^{-10}$ for the entire known repair and direction. The selected full angular derivative is bounded by $6.000001$ by [D.3--6](R133-supplement-exact-selected-parameter-core-differences-and-finite193-transfer.md) on $[0,.9]$ and [NPG.1](R149-supplement-nonlinear-neighbourhood-physical-inverse-and-received-columns.md) on the entire positive interval. Hence the odd $u$ satisfies $\|u\|_\infty<2.3562$. On the negative part [HM](R150-nonlinear-turning-root-curvature-mean-from-quarter-holonomy.md) gives $a\le1.107$, $0\le\xi<.298$ for this fixed metric. On the full positive part $\xi_r=-a^2\gamma K\le0$, and the original rotational gap gives $|\xi|<1$ there, including its true collar, by [WH.1--3](R144-supplement-complete-passive-world-height-Hessian-with-independent-ports.md). Since $\partial_s a=\xi$ and $ds=a\gamma\,dr$, the actual [C.15,18](R133-supplement-complete-C0-state-and-nu-geometry-response.md) bound on $\int L_{\rm speed}$ majorizes $\int a\gamma\,dr$ by $1.950540$ on the positive part, whose intrinsic coefficients are unchanged by the compact parameter. Consequently on the whole core
$$
       a<1.107+.298(1.950540)<1.6883,\qquad |\xi|\le1.                 \tag{4}
$$

Write $\langle |A|\rangle$ for its normalized angular $L^1$ norm. The exact sign of $v/m$ gives $\langle |v/m|\rangle=1$. Hence
$$
 \langle |A|\rangle\le a\sqrt{1+\|u\|_\infty^2}/\mu+1,\quad
 \|D_Q A[h]\|_{L^1}\le C\|h\|_2,\quad
 C=\big[1.6883+1.6883\sqrt{1+2.3562^2}/\mu+1\big]/\mu<6.307 .
$$
In the last bound the numerator derivative is a diagonal map of norm $\max(a,|\xi|)$ and the remaining term is $-A\Pi h_2/m$. The exact Hessian is
$$
 D_Q^2 A[h,k]=-(\Pi h_2/m)D_Q A[k]-(\Pi k_2/m)D_Q A[h].
$$
For the angular ODE the first derivative of half the trace with respect to the coefficient is bounded by the unnormalized $L^1$ norm of its skew vector variation. For example the trace of a rotation times $\widehat x$, divided by two, is bounded by $|x|$ by Rodrigues' formula. Its second derivative with respect to two coefficient variations is bounded by the product of their unnormalized $L^1$ norms. Insert the two skew matrices in chronological order into the orthogonal propagators. The two ordered domains partition the full rectangle. The absolute half-trace of each product is bounded by $|x||y|$, by Frobenius Cauchy--Schwarz and $\|\widehat x\|_{\rm F}=\sqrt2|x|$. Thus
$$
  \|D_QH\|_{2\to\mathbb R}<9.91,\qquad
  \|D_Q^2H\|_{2,2\to\mathbb R}\le(LC)^2+2LC/\mu<117 .                \tag{5}
$$
For the metric derivative only $\partial_\nu\xi=-\xi\chi/2$ occurs in (1). On its true support $[1/20,9/50]$, $|\partial_\nu\xi|\le.149$. The $L^1$ costs of $\partial_\nu A$ and $\partial_\nu D_Q A[h]$ are at most $.149$ and $2(.149)\|h\|_2/\mu$ by the same sign identity. Consequently $\|\partial_\nu D_QH\|<L^2C(.149)+2L(.149)/\mu<2.76$ there and it is zero off that support.

The original complete $f_b$ has negative-window $L^2_rL^\infty_\phi<4.85\,10^{-8}$ by [the negative Cauchy theorem (2)](R150-nonlinear-exact-full-negative-Codazzi-family-from-the-waist.md). Its whole positive $L^2_rL^2_\phi<7.044651\,10^{-8}$ is the separately proved [NA.2 fifth row](R141-supplement-actual-complete-positive-Newton-source.md). Both are the physical Euclidean pair including the full mean. Applying Cauchy--Schwarz on disjoint radial windows shows
$$
 \left|\int(D_Q^2H[h,f_b]+\kappa\,\partial_\nu D_QH[f_b])\,dr\right|
 \le1.01\,10^{-5}\|h\|_{L^2_rL^2_\phi}
                              +4.9\,10^{-8}|\kappa|.                    \tag{6}
$$
Indeed the two constants before rounding are bounded by $117\sqrt{4.85^2+7.044651^2}\,10^{-8}$ and $2.76\sqrt{.13}(4.85\,10^{-8})$. The ordinary source term remains signed in (3) and if necessary costs $9.91\int\|g\|_2$. For a Newton column $g=-f_b+g_1$, add the *undifferentiated* difference $H_R(Q_b)-H_0(Q_b)$ to (3). Formula (2) then cancels $\int D_QH[-f_b]$ exactly, leaving only $g_1$ and (6). In particular the norm of $f_b$ is not charged a second time without its factor $h$ in this residual.

## The original waist and the genuine regular endpoint

At the waist $\xi=0$. The original selected $u_b(0)$ has sup $<1.3\,10^{-24}$, and $|m_b(0)+a_0|<2\,10^{-9}$ by the full waist input of the negative Cauchy theorem. At zero odd field the angle cosine is $\cos(-La_0/m_b)$ and the first variation in any odd field is zero, since its skew axis is perpendicular to the unvaried rotation axis. Consequently
$$
 T(0)=k_0\Pi h_2(0)+e_0,\quad
 k_0=-La_0\,\sin(-La_0/m_b(0))/m_b(0)^2,\quad
 |k_0|>1.4,\quad |e_0|\le2\,10^{-22}\|h(0)\|_2 .                     \tag{7}
$$
Use (5) along the line scaling only this waist odd component to zero, which obeys the same bounds. This includes the true independent moving mean with its sign.

At $R=25/8$ work in the original material $\theta$. Write $U_b=(B_b,C_b)$ and let $U_c$ be the true regular long-segment curvature at the same $\mathcal Z=P_{\perp,\theta} C_b$ and the same selected $f_B$. Specifically its nonmean $C$ is $\mathcal Z$, its mean is $C_{\rm ref}+c_0(\mathcal Z,f_B)$ and $J_\theta B_c=d(\mathcal Z,f_B)-Q_\theta\mathcal Z$. The Hilbert sign map $J_\theta$ is an $L^2$ isometry in these reflection subspaces. The material quarter functional $H_R^{\rm mat}(U_c)$ is identically zero on this true graph. Indeed [M.10--21 and M.26--28](R133-supplement-actual-positive-cap-and-periodic-long-tail-matching.md) construct these curvatures from the actual Dirichlet solution with its real holonomy root and periodic immersion. Even before matching to any inner core, its repeated fourfold coefficients have quarter rotation of order dividing four. The graph depends continuously on its inputs through the origin, whose actual rotational reference acts by a quarter turn. Its rotation angle therefore stays $\pi/2$ throughout this connected graph domain. The zero-width and Sobolev tangent realization at the selected height follows by the [FHC.1](R149-supplement-selected-far-height-feedback-through-the-true-physical-cut.md) extension and density for its bounded derivatives. No independent mean is deleted from the original linear boundary solve.

In the Newton sign convention [OA.2](R141-supplement-actual-selected-physical-outer-residual-values.md),
$U_b-U_c=(-J_\theta^{-1}r_B,-r_C)$. The [actual strong OHR row](R149-supplement-strong-physical-outer-residuals-and-complete-independent-right-hand-sides.md) gives norm $<10^{-14}$ for the first component, OA gives $2.048247\,10^{-19}$ for the second. If the selected nonanalytic height is evaluated by FHC.1 from zero height, its two additional costs are $.000134\||D|^2 f_B\|_{H^{1/6}}$ and $.00001675\||D|^2 f_B\|_{H^{1/6}}$ with the actual much smaller than $2^{-60}$ norm by its $H^{2963}$ receipt. Thus in either formulation $\|U_b-U_c\|_2<1.01\,10^{-14}$.

At this endpoint $a_R< (1/800000)/.1428$. For the details M.10--15 give $w_R<1/800000$, $a_R=w_R/\chi$, $C_{\rm ref}=-\chi/\sqrt{1+w_R^2}$ and $|c_0|<2.05\,10^{-13}$ on the stated domain. FHC's selected-height correction is smaller than $10^{-19}$. The actual $|m_b(R)|<7.000001$, OA's $|r_C|$ and this $c_0$ bound give $\chi\ge |C_{\rm ref}|>1/7.000001-2.06\,10^{-13}>.1428$. Therefore $La_R<1.38\,10^{-5}$. Since the material connection is linear in $U$, its first and second holonomy derivatives have norms at most $La_R$ and $(La_R)^2$.

Let $\dot U_b=D_Q(B,C)_b[h(R)]$ in material angle. Its pair $L^2_\theta$ norm is less than $.174\|h(R)\|_{L^2_\phi}$. Indeed OHR gives $|m_b|>5.84$, $\|u_b\|_{A^0}<2\,10^{-12}$, $\|(v_b)_\perp\|_{A^0}<10^{-11}$ there, and frequency support through 384 in $\phi$. The direct ratio derivative has operator norm $<.172$ using $|v|>5.84-10^{-11}$. The inverse-angle contribution uses
$$
 \|D\Theta[h]\|_2\le\frac{\|P_\perp h_2\|_2}{4|m_b|}
       +\frac{10^{-11}|\Pi h_2|}{4|m_b|^2}<.043\|h\|_2.
$$
The two old ratios' moving-angle joint slope costs $<4\,10^{-10}$ by the 384 frequency bound on $u_b,(v_b)_\perp$ and direct differentiation. Both the reciprocal $\Theta_\phi$ for transport and the square-root Jacobian for the norm are $<1.00000000001$.

Take the complete linearized exterior residual in its direct sign,
$$
 g_B=J_\theta\dot B_b+Q_\theta\dot{\mathcal Z}-Dd[\dot{\mathcal Z},\dot f_B],
 \qquad g_C=\Pi_\theta\dot C_b-Dc_0[\dot{\mathcal Z},\dot f_B],
 \qquad\dot{\mathcal Z}=P_{\perp,\theta}\dot C_b .
$$
The selected height $\dot f_B$ is its actual returning value when that equation is imposed. Write $\mathcal A_R(g_B,g_C)=D H_R^{\rm mat}(U_c)[J_\theta^{-1}g_B,g_C]$, viewing the second input as a constant physical function. Since the tangent to the regular graph annihilates $D H_R^{\rm mat}(U_c)$, the *complete* endpoint row is
$$
 T(R)=\mathcal A_R(g_B,g_C)+e_R,\qquad
 |\mathcal A_R|\le1.38\,10^{-5}\sqrt{\|g_B\|_2^2+|g_C|^2},\qquad
 |e_R|\le3.4\,10^{-25}\|h(R)\|_2 .                                    \tag{8}
$$
The error uses only $(La_R)^2\|U_b-U_c\|_2\|\dot U_b\|_2$ with the preceding actual numbers. In particular both endpoint physical rows and the same selected height enter before cancellation. When a boundary right-side convention uses the negatives of $g_B,g_C$ their signs in (8) change together.

Combining (3),(6)--(8), the full signed waist row is $k_0\Pi h_2(0)=\mathcal A_R(g_B,g_C)-\int D_QH[g]-\sum D_QH[\Delta h]$ with errors bounded by (6) and $|e_R|+|e_0|$. The mismatch on a genuinely homogeneous regular column with arbitrary root interface data is thus charged to its *actual full solution* and its real interface jumps. There is no free setting of the root mean or cancellation of two unmatched traces. At an exact joined member the off-shell volume term vanishes and the exact regular endpoint tangent has $T(R)=0$.

## A normalized supported correction and exact nonlinear equivalence

Choose any fixed smooth $\psi\ge0$ supported in $[0,10^{-7}]$ with $\int\psi\,dr=1$. This support is disjoint from the original metric bump. Throughout this window **every** fourfold field in the raw component-sup $10^{-4}$ ball about $Q_b$ satisfies
$$
                    D_QH_r(Q,\nu)[e_2]<-1.35 .                         \tag{9}
$$
The numerical lower is independent of whether this field already solves an equation. Here is a direct certificate. On that first window the original bounds are $|\beta|<2$, $|K|<1.061$, $\gamma<7$, $\|Q_b\|_{A^0}<7.000001$, $\|\partial_\phi Q_b\|_{A^0}<6.000001$. The complete drift has sup $\le(\pi/8)2(1.061)(7.000001)^2$. Hence each raw velocity $|F_i(Q_b)|$ is $<1300$ by adding this drift times $6.000001$, the independent mean principal bound $7.000001(7)(1.061)(6.000001)$ and the cubic reaction $2[1+1.061(7.000001)^2](7.000001)$. Its actual residual adds at most $\sqrt{10^{-7}}(4.85\,10^{-8})$ to the raw integrated sup. As $|a'|<2(1.107)$ and $|\xi'|<1.107^2(7)(1.061)$, it follows for the stated ball that
$$
 \|u\|_\infty<.000231,\quad |m+a(r)|<.000231,\quad
 |\xi|<10^{-6},\quad 1.068<a(r)<1.107 .
$$
To evaluate the derivative compare first to the same state and metric coefficients $a,\xi=0$, then to the zero-odd profile with the same nonmean $v$ and mean exactly $-a(r)$. Along these short segments $|m|>1.0677$, $\langle |v/m|\rangle=1$ and $\|u\|_\infty<.000231$. The last sign holds since the selected global $v<-.0899$ and all changes here are $<.001$. Repeating (5) with these local bounds and $a<1.107$ gives $\|D_Q^2H\|<19$, and the mixed $\xi$-derivative of $D_QH$ is $<12$ by the formula after (5) with $|\partial\xi|=1$. Thus the difference is less than $19\sqrt2(.000231)+12\,10^{-6}<.0063$. At the comparison point the exact derivative in the $e_2$ direction is $-L/a(r)<-1.418$. This proves (9) with margin. No waist-frame gauge or material reparametrization affects this test.

Consider a piecewise smooth reflected profile in this raw neighbourhood satisfying the same metric, the actual physical planar waist with $m(0)=-a_0$, and the complete physical regular outer graph, with all its required height data. Relax the full ordinary body equation by allowing one additional scalar $\tau$ in the form
$$
                   Q_r=F_\nu(Q)+\tau\psi(r)e_2 .
$$
Both endpoint values of (1) are exactly zero. Equation (2) gives
$0=\tau\int\psi D_QH[e_2]$, so (9) forces $\tau=0$. More generally an additional volume error $g$ and the true jump and endpoint holonomy errors give
$$
 1.35|\tau|\le
 |H_R-H_0-\sum_j(H_{r_j}(Q^+)-H_{r_j}(Q^-))
                          -\int D_QH[g]\,dr| .
$$
For a fixed original solution one can also replace enforcement of the waist mean by enforcement of the complete odd waist trace together with the true regular endpoint, exact equations, and the nearby waist range. Indeed (2) then gives $\cos(-La_0/m(0))=0$, whose unique near-reference possibility is $m(0)=-a_0$. Conversely on any such periodic exact branch the all-frequency [WAISTCOER](R150-nonlinear-genuine-waist-mean-and-all-frequency-odd-trace-coercivity.md) shows that the exact mean equality also forces the *whole* odd waist trace to vanish. The latter scalar has quadratic contact at the planar waist, so this equivalence supplies no linear inverse for the remaining odd functional matching. The supported scalar elimination does not eliminate the metric parameter, phase, high root graph, fourth Robin mode, or world position. It projects out precisely the one compatibility supplied by the complete angular holonomy.
