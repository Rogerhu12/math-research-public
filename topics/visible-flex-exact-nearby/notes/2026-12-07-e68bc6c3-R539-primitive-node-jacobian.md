# The derivative of all the nonlinear radial node and cut matches

Use the original 19601 material cells and every $|x|\le10^{-6}$ in [R539](../results/R539-nonlinear-elimination-of-every-radial-cell-at-the-two-physical-locks.md). The scalar is its actual piecewise Dirichlet solution $v=v_x+y$ in the affine class $v_x+E_m$. Give each end its nonlinear R484 Dirichlet fill on its complete trace. The gauges are still the physical center and fixed material amplitude. Set the two reference auxiliary variables to zero. Vary the true R487 physical amplitude $\eta$ and use an external $\kappa$ column with the whole profile frozen at the smooth $v_x$ as in the R536 recentering. No derivative of the profile enters at $\kappa=0$. Use the material product norm of R512 including $(16\,\delta\eta,\delta\kappa)$. In the open annulus the weak row here is the actual raw density $w^2 F/W^{3/2}$.

For this construction the exact finite node-and-cut matching Jacobian is invertible, with inverse norm below **8432.06** for $m=3$ and **6949.94** for $m=7$. The norm of a nodal vector is the $H^1$ norm of its piecewise linear interpolant with the two scalar coordinates included. For the actual signed R539 mismatch, the full tangent field and scalar coordinates have norm below $3.800\,10^{-8}$ and $3.126\,10^{-8}$. These are linearized displacements at the nonlinearly solved interiors. The phase is held by the chosen base parameter, and is not imposed as an additional tangent equation.

## Choice of weak matching equations

Write $p=v_\tau,a=v_\theta,b=v_{\theta\theta}$, $X=B_{ss},M=B_{s\theta},C=B_{\theta\theta}$, $J=W^{-3/2}$, $D=-CJ$, $S=MJ$ and $P(v)$ for the cap slope in the material time direction. Give a node with left/right slopes $p^-,p^+$ the signed density $-\int_{p^-}^{p^+}D(s,v)\,ds$, holding the common trace, its angular derivatives and metric fixed in the integral. At either exterior cut take the same oriented expression with the cap slope in the exterior position. Together with the sum of the open-cell bodies this is the primitive of the highest slope derivative in $w^2 FJ$. At an internal node the slope difference belongs to $E_m$. Testing the projected match with the difference itself proves its vanishing, since $D>0$ on each short slope interval. At the polar cuts the projected equations are the two finite moment equations for this primitive. The full, unprojected condition is precisely the original physical slope match by the same positivity; the projected end rows generally differ from the R536 fixed-multiplier projected end rows. The change at the base is priced below.

In the cell interiors the derivative in the field is the R476 raw divergence form. Its gradient matrix has entries $D,S,-XJ$ and its potential, up to the overall convention for the weak sign, is $2kJ+3w^2FJ/W$. Differentiate the seam integral, integrate the interior divergence against a test $\phi$, and combine endpoints. On an internal seam the two extra bilinear terms are
$$
 -\frac{1}{w^2}\left(\int_{p^-}^{p^+}J\,ds\right)z_\theta\phi_\theta
 -3\left(\int_{p^-}^{p^+}C W^{-5/2}\,ds\right)z\phi .
$$
Indeed $D_b=-J/w^2$, $D_v=3CW^{-5/2}$. The derivative involving $z_{\theta\theta}$ is integrated once around the circle. Its remaining first-order contribution cancels the jump in $S$, including the angular derivatives of the variable integration limits. The identity is $-uaJ_p/w^2-aJ_v/w^2+(up/w^2-1)J_a=0$. At the exterior the same calculation leaves the true cap response with its own $D(P),S(P)$. For fixed finite $m$, all these seam forms are bounded on $H^1$. An unmatched seam also has the displayed tangential second-order form, which cannot simply be charged as a bounded all-angle $H^{1/2}\to H^{-1/2}$ perturbation.

## Directed comparison with the original entire-radial inverse

First go from R512 to $v_x$ via the [R536 recentered derivative](2026-12-07-e68bc6c3-R536-recentered-radial-inverses.md), using its original formula on $|x|\le10^{-6}$. Return to the raw row by retaining the full difference $\chi FJ/C$ in the angular principal entry and the pure-metric terms $\chi F/C$ in the amplitude row. Use $-C>.3878$; inside the support use length $.003438$ and $\|z_\theta(t)\|_2\le\sqrt{3m}\,1.000008\|z\|_{H^1}$; use the exterior $F$ budget on the rest. The resulting intermediate field and amplitude differences from R512 are recorded as field0 and eta0.

At the smooth base the genuine endpoint slope mismatch is below $4.5\,10^{-10}$ by R506 and the R536 cap trace changes. Both cuts have $w>.0097$, $|p|<.0012$, $|a|<.000003$, $W>4.40$ even on the whole short segment to $P$. These follow from the R494 true mean $>2.2118$, the R484 output $p_0=(w/u)[w+d_0\rho(1+a_0+\langle AD\rangle)]$, and $a=w\rho d_0T$ with $\|T\|<.003$, $w,\rho<.0184,|d_0|<2.14$. The mean-free slope is bounded by $\||D_\theta|v^\circ\|+w\rho|d_0|\, .00014/3$. Direct differentiation gives $w^2|D_p|<.112$, $w^2|D_a|<.00069$, $|D_v|<.57$, $w^2|D_b|<.11$. Compare the natural primitive to the old frozen multiplier before integrating its $z_{\theta\theta}$ term. The difference costs the slope gap times
$$
 \sup|D_p|(\sqrt{21}+5.846)+\sup|D_v|+
 \sqrt n\,\sup|D_a|+n^{3/2}\sup|D_b|,\qquad n=3m.
$$
R514 gives the incoming-to-complete $L^2$ cap response, and the product trace map contributes $1.000016$. This treats both caps at once.

Now deform $v_x$ to $v_x+t y$ with the same trace on every cell. R539 gives $R=\|y''/w^2\|_{C_\tau L^2_\theta}$, and the complete zero-node energy calculation of its original-grid supplement gives $Y=\|y'\|_2<3.547\,10^{-11},3.542\,10^{-11}$. Write $H=1/1449$, $c_m=\sqrt{2m+1}$, $s_0=H/3.14$. The row geometry permits $\max w^2/\min w^2\le1.0014$ in each cell. The lengths of the slope integrals for the incremental angular seams, divided by nodal $w^2$, are bounded by $c_m R(1.0014) h_i^\circ$ with the half trapezoidal weights at both ends. For any nodal test,
$$
 \left(\sum_i h_i^\circ\|z_\theta(t_i)\|_2^2\right)^{1/2}
 \le (1+nH)\|z\|_{H^1}.
$$
Apply on each incident cell the fundamental theorem of calculus and $\|z_{\tau\theta}\|_2\le n\|z_\tau\|_2$. Thus all incremental angular seams together cost at most $2c_mR(1.0014)(1+nH)^2$.

For the potential, estimate the bulk Gauss density $w^2FJ/W$ **together with its slope primitive** $\int CW^{-5/2}dp$ in the signed distribution. Differentiate along $v_x+t y$ and use the raw R476 divergence form with broken test $z\phi/W_t$. Because $y,y_\theta,y_{\theta\theta}$ are zero at all nodes, the derivative of each slope primitive contains only its endpoint derivatives, cancelling the two $D y'$ terms evaluated with their respective one-sided $W$. This argument includes the exterior cut with the cap trace held fixed. The residual bulk multiplier derivative is $-w^2 FJ\,\dot W z\phi/W^2$. Here $W>.6313$, $|\nabla W|<50$ by $(W_\tau,W_\theta)=-2(pX+aM,pM+aC)$, the raw principal matrix has norm $<22$, and the potential has modulus $<46$. With $e=c_m(1.000008)$,
$$
 \|\nabla(z\phi/W)\|_2\le e(2/.6313+50/.6313^2)\|z\|_{H^1}\|\phi\|_{H^1}.
$$
This uses the true material trace bound on either factor. Also $\|y\|_2\le s_0Y$ and $\|\nabla y\|_2\le\sqrt{1+n^2s_0^2}Y$. Adding the ordinary $2k\,\delta J$ cost and the multiplier derivative gives the two entries pot in the receipt. The interior principal change uses the pointwise R539 Hessian bounds. R506 gives $D<3.17$, $|S|<.777$ after the displayed small deformations, from the correlated real/strip upper bounds. In particular $\delta(FJ)$ uses $D\,|\delta X|$ for its leading acceleration term.

For the physical amplitude variation the raw bulk terms, after integrating its second derivative once, have coefficients $c_1W^{-1/2}$ against the differentiated test and $c_1[-J(pC-aM)]+g w^2[-2J(X+C+2Kv)+(FJ)(-2-3(2v-W)/W)]$ against the test, up to consistent global signs. At every inner surface the $c_1$ part of the derivative of the metric slope primitive cancels the endpoint of this bulk integration since $\partial_p W^{-1/2}=pJ/w^2$. The remaining integral has integrand
$$
 gJ[-2(C+1)-3C(2v-W)/W] .
$$
Its modulus after dividing by $|g|$ is below $49.1$ using $2J+2D+3D(2.56)/.6313$. In angular $L^2$ the slope-length estimate costs $R(1.0014) h_i^\circ w_i^2$ without $c_m$. Use the analogous trapezoidal trace bound $(1+H)$, $\|w^2\|_{L^2(d\tau)}<3.157$, $|g|<1.234$, and divide the full column by 16. The additional endpoint charge $4\,10^{-9}$ includes both old slope primitives and the change from $D(p)$ to $D(P)$ in the northern homothety. The center, angular anchor and frozen external column have no dependence on $y$ in this comparison.

The resulting block differences from the R512 operator are as follows.

| $m$ | field block | amplitude column | total product operator | full radial inverse |
|---:|---:|---:|---:|---:|
|3|$.000033612$|$.000088530$|$.000094696$|$8398.60$|
|7|$.000078393$|$.000160706$|$.000178807$|$6886.15$|

The separate external-column difference is below $10^{-7}$ in either case. Apply the ordinary bounded inverse perturbation estimate to the full R512 norms $4678.08,3086.18$. The [exact rational upper budget](2026-12-07-e68bc6c3-R539-primitive-node-jacobian-receipt.json) gives the unrounded inputs.

## Passage to the nonlinear condensed Jacobian

An arbitrary nodal load extends to all material tests by their original nodal linear interpolant, with norm factor $I_m\le1+\sqrt{1+n^2}H/3.14$. Solve this full bounded linear system. On tests zero at every node its solution satisfies precisely the linearization of the genuine interior projected normalized Gauss equation, including its parameter columns. The natural primitive contributes nothing there. The zero-trace Dirichlet isomorphism of R539 identifies the field on every interval with the derivative of its actual nonlinear interior solution map at the corresponding endpoint traces. Its nodes therefore solve the condensed derivative equation. Conversely an element in the kernel extends by the same interior derivative, and vanishes by the full isomorphism. Interpolating the output costs at most another $I_m$. The change of the base signed load from R539's exterior normalization to the primitive is below $3\,10^{-16}$ by the short slope segment, $|\partial_p D|<.112/.0097^2$, and the two cap trace estimates. This yields the stated tangent sizes. An enclosure for the change of this full node Jacobian under that particular displacement, together with the simultaneous rotation equation, is still needed to obtain a nonlinear global node zero.

[Directed coefficient and nodal calculation](2026-12-07-e68bc6c3-R539-primitive-node-jacobian.py)
