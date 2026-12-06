# R507. A compact physical metric variation on the exact annular Gauss-mean level, with a signed optical phase derivative

Use the R487 scalar with SHA-256 **27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203** and clock **86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8**, the final field certified in R497. Let $G$ be the signed integral of the raw Gauss residual on its annulus, with material angular measure $d\theta/(2\pi)$. There is an explicit one-parameter family of metrics $g_\nu$ and scalar constants $C_F(\nu)$, $|\nu|\le 2\cdot10^{-5}$, for which
$$
 G(v_b+C_F(\nu),g_\nu)=0,\qquad |C_F(\nu)|<3.950\cdot10^{-12}.
$$
The positive optical foot of these same pairs, in the orientation of [R505](R505-a-uniform-one-foot-twist-and-robust-physical-phase-shooting.md), satisfies at **every** initial angle
$$
 \frac{d}{d\nu}f_{v_b+C_F(\nu),g_\nu}(\theta)>.0001700305
$$
in physical radians per unit parameter. The complete return attains an irrational rotation at a unique parameter whenever the endpoint feet bracket the target. For the odd-label comparison below, a true base defect $<8.6028\cdot10^{-9}$ suffices for this bracket. This threshold concerns the full continuum of input angles. It gives a test for the actual final field.

A second construction below moves the metric only inside the southern positive annulus. It puts the signed mean exactly at zero for **every** R505 phase parameter and leaves the complete central optical field fixed at each such parameter. At the test center it also preserves both polar traces and keeps the full residual below $4.113\cdot10^{-9}$.

## Support and both turning circles

Write $g=w^2(d\tau^2+d\theta^2)$, $u=(\log w)_\tau$, $k=Kw^2=-u_\tau$. Let $R$ be the true northern zero of $k_b$ in the [160-bit root enclosure](../notes/2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json). Set $h=1/3072$, $a=1/1024$, $x=(R-\tau)/h-a$ and
$$
 \psi(x)=\frac1{32}\exp\left(4-\frac1{x(1-x)}\right)\quad(0<x<1),\qquad
 \psi=0\quad(x\notin(0,1)).
$$
Define $d=h^2\psi(x)$, $\log(w_\nu/w_b)=\nu d$. Then $u_\nu=u_b+\nu d'$, $k_\nu=k_b-\nu d''$, with $d'=-h\psi'$, $d''=\psi''$. The control and all its jets vanish outside the shell, with an open gap $ha$ before the turning circle. It preserves the exact two cut metrics, both turning germs and both polar metrics. On this shell the true $w_\nu>1.589$. The existing [northern slope interval](../notes/2026-12-06-e68bc6c3-R487-low-schur-first-order-optical-return.md) gives $2.23h(a+x)\le-k_b\le2.317h(a+x)$. On every whole shell cell the checker verifies
$$
 2.23(a+x)-\frac{2\cdot10^{-5}}h|\psi''|>0.
$$
Thus precisely the original two roots persist. The logarithmic radius fee is $<6.630\cdot10^{-14}$, the slope fee $|\nu d'|/w_\nu<5.436\cdot10^{-10}$ and the curvature fee $|\nu d''|/w_\nu^2<8.041\cdot10^{-6}$. The distinction between this conformal numerator fee and $|K_\nu-K_b|$ costs at most $(e^{2|\nu d|}-1)|K_b|$. All three prices lie inside the pointwise tube of R501. In particular the estimates in R505 which use the pointwise jet bounds, the base action and the terminal $Q$ apply: root count and location, the only additional use there of the old two-control certificate, have just been proved for this specific new metric column.

## Exact affine elimination of the signed mean

For $B=\operatorname{Hess}_g v-g$, $W=2v-|\nabla v|_g^2$, write $F=\det_g B-KW$. The scalar constant $C$ changes $F$ by exactly $-2KC$. Since $\int k_\nu\,d\tau=u_{\rm south}-u_{\rm north}>1.9994$ on the annulus, the unique eliminating constant is
$$
 C_F(\nu)=\frac{G(v_b,g_\nu)}{2\int k_b\,d\tau},\qquad G(v,g)=\frac1{2\pi}\int F\,dA_g .
$$
The joint signed forcing computation of R506 (Actions run 47682212711, 11906 closed leaves) supplies $|C_F(0)|<1.225\cdot10^{-12}$.

Here is the price of changing the entire signed integral. Use $p=v_\tau/w$, $b=v_\theta/w$ for the *first* scalar derivatives. In dimension two $\det_g B=\det_g\operatorname{Hess} v-\Delta_gv+1$. The divergence of $(\Delta_gv)\nabla v-\operatorname{Hess}_g v(\nabla v,\cdot)^\sharp$ is $2\det_g\operatorname{Hess}v-K|\nabla v|^2$. Its boundary flux, and the flux of $\Delta_gv$, stay exactly fixed under this compact metric variation. Differentiating the resulting integral at the fixed scalar therefore gives
$$
 \partial_\nu G=\int\left\langle (2w^2-3k(p^2+b^2))d+
       (2v-\tfrac32(p^2+b^2))d''\right\rangle_\theta d\tau .
$$
These signs include the term $\delta k=-d''$. Both the first coefficient and the derivative in $\tau$ of the second coefficient have absolute value $<82$. Indeed $w<1.722$, $|k|<9.551$, $|p|<1.512$, $|b|<.513$, $p_\tau=w(1+B_{ss})$, $b_\tau=wB_{s\theta}$, $|B_{ss}|<8.153$, $|B_{s\theta}|<1.143$. One integration by parts, with both endpoint terms zero, yields
$$
 |C_F'|\le \frac{82}{3.998}\left(h^3\int_0^1\psi\,dx+
                     h^2\int_0^1|\psi'|\,dx\right)<1.363\cdot10^{-7}.
$$
The checker retains its unrounded value $1.36203640\cdot10^{-7}$ in the subsequent price. This uses the signed integral over the genuine $g_\nu$ area.

## Pointwise phase variation after that elimination

Use $Q=-w B_{\theta\theta}/\sqrt W$, $P=-w B_{s\theta}/\sqrt W$, $m=\sqrt{-k}$, $c=(-P+m)/Q$ and $J_t=\partial_\theta f_t$. Along any of these feet [R505](R505-a-uniform-one-foot-twist-and-robust-physical-phase-shooting.md) gives
$$
 A_0=(\log (QJ))'=uB_{ss}/B_{\theta\theta}+Fv_\tau/(B_{\theta\theta}W).
$$
All coefficients below use the same metric and eliminating constant. The speed obeys
$$
 (w^2-v_{\theta\theta}-uv_\tau)c=v_{\tau\theta}-uv_\theta+wm\sqrt W.
$$
Differentiate this identity at fixed material $(\tau,\theta)$, then integrate the first variation of the foot. Multiplying the local variation in speed by $Q$ gives the source under the integral
$$
 \frac1{Q(R)}\int_{t_-}^R e^{\int_t^R A_0}
 \left[
   \frac{d''}{2m}+
   d'\frac{c v_\tau-v_\theta}{w\sqrt W}
   +2d\left(\frac{mv}{W}-\frac{cw}{\sqrt W}\right)
   +C_F'\frac{m}{W}
 \right]dt.                                                    \tag{1}
$$
Indeed, differentiating $W$ gives $2C_F'+2d(2v-W)$, and $J_R/J_t=(Q(t)/Q(R))e^{\int_t^R A_0}$. Both endpoints stay fixed. The square-root derivative is supported a positive distance from either root.

For the shell $|A_0|<22$ from $|u|<1.001$, the preceding $B$ bounds, $-B_{\theta\theta}>.3879$, $|F|<.0023$ and $W>.63144$. The same bounds give $|c|<19.9$ (use the ratio $|B_{s\theta}/B_{\theta\theta}|+m\sqrt W/(w|B_{\theta\theta}|)$ there). The coefficients of $d'$ and $d$ in (1) have absolute value $<39$ and $<109$. In the first term the positive and negative lobes must be priced separately. Write $\epsilon=2\cdot10^{-5}/h$, $B_+=2.317(a+x)+\epsilon|\psi''|$, $B_-=2.23(a+x)-\epsilon|\psi''|$, $L=22h(1+a)$. The first integral in (1), before division by $Q(R)$, is bounded below by
$$
 \frac{\sqrt h}{2}\left[e^{-L}\int_0^1\frac{(\psi'')_+}{\sqrt{B_+}}\,dx-
                         e^L\int_0^1\frac{(\psi'')_-}{\sqrt{B_-}}\,dx \right]>.00019835925 .
$$
Here the signed parts are the nonnegative positive and negative parts. The middle terms cost $<2.609\cdot10^{-7}$. For the last term use the actual complete-band constant sensitivity $|\partial_C f|<11.224$, including division by $Q(R)$. Thus subtract $11.224|C_F'|$ **after** dividing the first and middle terms by the uniform upper bound $Q(R)<1.154693$. This proves the stated pointwise derivative.

The [directed checker](../notes/2026-12-06-e68bc6c3-amplitude-signed-mean-compensated-turn-metric.mjs) encloses the full shell on 8192 closed rational cells. In the outer $1/32$ caps it bounds every factor $x^{-j}e^{-1/x}$ by its value at $1/32$ for $0\le j\le4$, with the reflected bound at the other end. On the rest it encloses the derivatives of the exact exponential formula directly. The [short receipt](../notes/2026-12-06-e68bc6c3-amplitude-signed-mean-compensated-turn-metric-receipt.json) gives each sign integral, the derivative and the three metric fees.

## Joint shooting and the coupled equations

In normalized material angles $z=3\theta$ each endpoint foot differs pointwise in its prescribed direction from the compensated central foot by at least $1.02018\cdot10^{-8}$. For an odd lift $H$ with $.848\le H'\le1.17$ define $E=[H(f(z))+H(f(-z))]/2-\pi\alpha$. The use of the uncompensated center $C=0$ in the test adds at most $1.17\cdot3\cdot11.224\cdot1.225\cdot10^{-12}$ to the absolute even defect. Consequently $\|E_0\|_\infty<8.6028\cdot10^{-9}$ at that center implies opposite signs of the two complete endpoint defects. The monotonicity, irrational strict comparison and continuity in R505 then give a unique $\nu$ with the prescribed full-return rotation. Its scalar $C_F(\nu)$ obeys the signed mean equation at the very same point.

This is an elimination of the existing raw Gauss-mean row, with an independent radial control for the phase row. A complete Newton system must count that mean only once. At nonzero auxiliary Kazdan–Warner coefficient the raw Gauss mean acquires its actual border source; dividing by the same affine denominator while dropping this source would change the augmented system. One may instead project to the physical zero-border iteration or retain the entire bordered mean row until the border is eliminated at a complete root. The new control leaves the two cap metrics fixed; actual cap scalar means change by $C_F$. A uniform inverse of the full mixed operator, the complete annular and cap matching equations, and their reclosure with a fixed open grip still require separate proof.

## A second control supported entirely in the southern positive annulus

There is a triangular alternative in which the entire negative-band metric and both turning germs remain **exactly fixed**. Use the R487 southern join at local time $t=0$, $t=\tau-T_S$, and let $x=(t+2.5)/2.45$. Put
$$
 b(x)=e^{4-1/(x(1-x))}\ \ (0<x<1),\qquad b=0\ \text{elsewhere},\qquad
 d(t)=w_b(t)^2b(x),\qquad g_\nu=e^{2\nu d}g_b .
$$
This $d$ is compactly supported in $[-2.5,-.05]$, inside the southern spherical metric and a positive distance from its cut, the first turn, and both small polar disks. At any fixed scalar constant $C$, the negative-band scalar, metric, full two characteristic maps, and all their angular derivatives are identical to their values at $\nu=0$. In particular the entire function used in the R505 phase test is unchanged at this $C$. At the polar cuts the scalar Dirichlet data change only by $C$, within the R484 and R494 mean-shooting domain. The chosen constant $C=0$ preserves the full data of both actual Dirichlet caps.

For $|\nu|\le3.5\cdot10^{-7}$, **including the two endpoints**, the [continuous mean-column computation](../notes/2026-12-06-e68bc6c3-amplitude-positive-only-mean-column.mjs) gives
$$
 -.842174 <\partial_\nu G(v_b+C,g_\nu)<-.198888282,\qquad
 K_\nu>.9913054\quad\text{on the entire support.}
$$
The derivative is independent of $C$ because $\int d''\,dt=0$. For this full parameter range $|\gamma|<1.094\cdot10^{-7}$, $|\gamma'|/w_\nu<3.875\cdot10^{-7}$, $|\gamma''|/w_\nu^2<3.658\cdot10^{-6}$, with $\gamma=\nu d$. Write the local southern formula using $U_*=\sqrt{1-.998^2}$,
$$
 z=(1-U_*)e^{2t},\qquad
 u_b=\frac{1+U_*-z}{1+U_*+z},\qquad
 w_b^2=(1-u_b^2)/(.998)^2,\qquad k_b=(.998)^2w_b^2 .
$$
Both original R487 controls vanish here. Thus the calculation uses the exact metric on the indicated time interval. It differentiates $d=w_b^2 b$ twice using $u_b'=-k_b$ and $b(t)=b((t+2.5)/2.45)$, giving
$$
 d''=w_b^2[(4u_b^2-2k_b)b+4u_b b_t+b_{tt}].
$$
Use the exact first-variation integrand in the signed-mean section above, subtracting $4.42d''$ pointwise. Its integral is zero. No angular differentiation of measured boundary data enters. If $V_j(t)$ are the 129 real physical cosine coefficients of the R489 reference, Parseval gives exactly
$$
 \left\langle|\nabla\bar v|^2\right\rangle
 =\frac{(V_0')^2+
       \tfrac12\sum_{j=1}^{128}[(V_j')^2+(3jV_j)^2]}{w_b^2}.
$$
For passage to the final field use the R494/R503 bounds $.0000401$ in the scalar and $.0001301,.0000401$ in its radial and angular orthonormal jets, including the clock fees. With $|p|<1.512$, $|b_{\rm ang}|<.513$, the difference in the squared first derivative costs at most $3.024(.0001301)+1.026(.0000401)+(.0001301)^2+(.0000401)^2$. Divide the base gradient-square enclosure by $e^{2\nu d}$ at every integration point. For the signed integral the exact angular mean of the scalar is its zeroth coefficient.

The [same-field receipt](../notes/2026-12-06-e68bc6c3-amplitude-positive-only-mean-column-receipt.json) covers 1024 closed weight cells and 85 active intersections with the 848-node partition. On each common interval the observer evaluates the frozen quintic Bernstein polynomial (and its quartic first derivative) at a directed midpoint by de Casteljau. It adds the full interval half-width times the Bernstein derivative bound, then forms the complete sums of squares above. At the two profile ends it uses the exponential tail proof from the preceding shell, without the factor $1/32$. The intervals together cover $2.45$ units of physical time. The result belongs to run 47691314519.

Now fix **any** $|C|\le10^{-8}$. At $\nu=0$, $|G(v_b+C,g_b)|\le4(|C|+1.225\cdot10^{-12})$; here both outward polar slopes are at most one. The attainable mean excursion in either direction is greater than $6.96108\cdot10^{-8}$. Strict monotonicity and the intermediate value theorem give a unique $\nu(C)$ with $G(v_b+C,g_{\nu(C)})=0$. Implicit differentiation gives
$$
 |\nu(C)|\le\frac{4(|C|+1.225\cdot10^{-12})}{.198888282},\qquad
 |\nu'(C)|<20.112 .
$$
In particular $|\nu(C)|<2.012\cdot10^{-7}$ everywhere. The full costs for this smaller interval are $|\gamma|<6.286\cdot10^{-8}$, $|\gamma'|/w_b<2.227\cdot10^{-7}$, $|\gamma''|/w_b^2<2.102\cdot10^{-6}$. These are actual fees against the common R501/R503 neighborhood budget when another perturbation is composed with this one. The remaining normalized curvature allowance alone exceeds $7.898\cdot10^{-6}$ at the reference. In particular this whole signed-mean-zero family retains the **original R505** physical foot as a function of $C$ and its lower derivative $.2219977$. Either the R505 real bracket or any other genuine bracket for that same foot immediately gives both physical equations. No Airy or negative-band phase estimate needs transfer through a new negative metric for this alternative.

At the uncompensated phase-test center $C=0$ the unique $|\nu(0)|<2.464\cdot10^{-11}$ produces an unconditional improvement: the integrated annular Gauss residual vanishes exactly, both polar Dirichlet data and the entire central optical field stay fixed, and the whole-annulus residual still satisfies $|F_{\rm new}|<4.113\cdot10^{-9}$. For the last assertion take the base orthonormal frame, $q=\gamma''/w_b^2$, $D=e^{2\gamma}-1$. The conformal Hessian correction has diagonal components $T_{ss}=-\gamma'v_\tau/w_b^2-D$, $T_{\theta\theta}=\gamma'v_\tau/w_b^2-D$ and mixed component $T_{s\theta}=-\gamma'v_\theta/w_b^2$. Direct expansion gives the exact identity
$$
 e^{4\gamma}F_{\rm new}=F_b+\operatorname{cof}B:T+\det T+qW_b-2v_b(K_b-q)D .
$$
Use $|B_{ss}|+|B_{\theta\theta}|<15.677$, $|B_{s\theta}|<1.141$, $W_b<4.42428$, $2v_b<4.42428$, $|K_b|<2.477$ and the R497 bound $|F_b|<1.884828\cdot10^{-9}$. The [directed pricing source](../notes/2026-12-06-e68bc6c3-amplitude-positive-only-mean-gauge-prices.mjs) gives the complete upper bound $4.112307\cdot10^{-9}$ in the [short receipt](../notes/2026-12-06-e68bc6c3-amplitude-positive-only-mean-gauge-prices-receipt.json). For $C\ne0$ the metric fees and mean conclusion above still apply; this last residual bound refers specifically to $C=0$.

The positive-annulus source enters the other nonlinear Gauss rows and the southern elliptic response. Exact elimination of the raw mean does not supply those equations, a genuine full phase bracket, or a global inverse. The fixed-cut metrics and full positive Dirichlet data at $C=0$ likewise do not identify an annular derivative with its cap output.

## A larger certified physical parameter window

At a fixed scalar and for the same southern $d$, differentiating the preceding genuine first variation once more gives exactly
$$
 G''(\nu)=\int\big\langle 4w^2d^2+6k|\nabla v|^2d^2+6|\nabla v|^2d d''\big\rangle\,d\tau .
$$
Here $(|\nabla v|^2)'=-2d|\nabla v|^2$, $k'=-d''$, and the scalar constant cancels. The original continuous receipt gives $|d|<.312483$, $|d'|/w_b<1.1070$, $|d''|/w_b^2<10.450$, converting its original $w_\nu$ fees back to the base by the reported log-radius fee. The exact spherical support gives $w_b^2\le1/.998^2$, $k_b=.998^2w_b^2$. For $|\nu|\le9\cdot10^{-7}$ use $|\nabla v|^2\le(1.512^2+.513^2)e^{2|\nu d|}$ and integrate over the support length $2.45$. This gives $|G''|<127.483411$, so the original bound on $|\nu|\le3.5\cdot10^{-7}$ extends to $-\partial_\nu G>.198818166$ on the enlarged interval. Here $K_\nu>.995994$ on the full support. In particular the earlier true annular mean has a unique eliminating $\nu(c)$ for every $|c|\le4.465\cdot10^{-8}$, with $|\nu(c)|<8.984\cdot10^{-7}$.

The R505 pointwise phase monotonicity also holds there. At each current $c$, take the scalar $v_b+c$ as the allowed fixed scalar in its real jet neighborhood and apply its local constant-column calculation at scalar increment zero. The derivative direction is still the true constant function everywhere. Its fundamental two-foot order is unchanged by $\nu(c)$ since $d$ vanishes on an open neighborhood of the whole optical band. For an output lift with real derivative $\ge.848$, a full normalized even defect $<2.52166\cdot10^{-8}$ at $c=0$ now brackets the target by two points lying on this genuine zero-mean curve. For the phase equation alone the identical recentering proves a sufficient defect $<5.64762\cdot10^{-6}$ with $|c|<10^{-5}$, without any assertion about the signed mean at that larger radius.

For the simultaneous window one can use the original **fixed R503 anchor $c_{\rm ref}=0$**. The absolute scalar change and three metric prices from this anchor are below $4.466\cdot10^{-8},2.808\cdot10^{-7},9.945\cdot10^{-7},9.388\cdot10^{-6}$. The jointly normalized maximum leaves at least $6.1242\cdot10^{-7}$ for further changes in the original $10^{-5}$ tube. For a subsequent metric correction normalized in a newly scaled frame, convert it back to this frozen frame before charging this remaining budget. Both cut metric germs coincide exactly, the change in each weighted *nonconstant* Dirichlet trace is zero, and the changed mean is inside R494's already established $2.5\cdot10^{-5}$ genuine polar chart. Thus a complete B2 root inside the remaining combined bounds and genuine transmission/trace domain would still satisfy the original R503 criterion, with its original forcing. This accounting does not assert existence of a B2 root or price the full cap derivative equation. The [directed calculator](../notes/2026-12-06-e68bc6c3-amplitude-expanded-physical-mean-phase-window.mjs) and [receipt](../notes/2026-12-06-e68bc6c3-amplitude-expanded-physical-mean-phase-window-receipt.json) cover all displayed constants. The wider window concerns the same two physical scalar equations and counts the Gauss mean only once.

A sharper central measurement covers 8192 closed weight intervals on the same full scalar, with $\nu=0$ and the same 85 intersected parents. The [central observer](../notes/2026-12-06-e68bc6c3-amplitude-refined-central-mean-column.mjs) returned $-.557823407<G'(0)<-.474089798$ in the [native receipt](../notes/2026-12-06-e68bc6c3-amplitude-refined-central-mean-column-receipt.json). Consequently the just-proved $|G''|<127.483411$ gives $-G'(\nu)>.473974$ throughout $|\nu|\le9\cdot10^{-7}$. In particular every $|c|\le1.06\cdot10^{-7}$ can now be compensated in this same positive-only metric interval, keeping the entire optical return fixed at that $c$. At $|c|\le4.465\cdot10^{-8}$ the refined bound $|\nu|\le 4(|c|+1.225\cdot10^{-12})/.473974$ gives $|\nu|<3.769\cdot10^{-7}$ and $|\gamma''|/w_b^2<3.940\cdot10^{-6}$. The remaining frozen-anchor jet budget there exceeds $6.060\cdot10^{-6}$. The lower physical output slope $.848$ gives an actual two-scalar bracketing test $\|E\|_{\mathbb R}<5.9864\cdot10^{-8}$ on the larger constant interval. This stronger test still needs the complete *same-foot* even-error bound. The earlier narrower-window prices remain valid.

## Both positive ends on the full parameter rectangle

On $|c|\le10^{-7}$, $|\nu|\le9\cdot10^{-7}$, both regular polar caps retain the true shifted Dirichlet data. The complete R495 positive supersolutions and the two Robin lower bounds $-1.720I$ and $-1.399I$ hold throughout that rectangle, including the R511 graph. The original pointwise Riccati margin from its joint potential interval is $.005(w^2+|v_\tau|z)/(W_b(-B_{\theta\theta}))$. The new perturbation costs less than $.002625$ in these units. The two comparison collars of length $1/16$ are disjoint from the southern metric support. At fixed $c$, their coefficients are independent of $\nu$. [Proof and directed arithmetic](../notes/2026-12-06-e68bc6c3-amplitude-positive-cap-parameter-transfer.md).
