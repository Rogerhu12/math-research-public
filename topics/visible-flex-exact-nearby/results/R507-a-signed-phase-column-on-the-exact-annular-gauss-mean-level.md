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
