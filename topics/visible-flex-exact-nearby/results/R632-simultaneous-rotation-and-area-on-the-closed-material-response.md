# R632. Simultaneous area and rotation constraints on the closed meridional response

Keep the **actual metric** \(g_*\) of the R628 phase-bordered step, including its meridian parameter and compact control. Let \(v_*\) include the held scalar, both genuine nonlinear Dirichlet caps, and the two Cauchy lifts that match the scalar through order two. On this same sphere there exist two explicit compact radial profiles \(\chi,\phi\) and constants
\[
 |a_*|<1.38\,10^{-6},\qquad |e_*|<.99\,10^{-6}
\]
such that \(v_\circ=v_*+a_*\chi+e_*\phi\) has the prescribed type-fixed rotation and
\[
     \frac1{2\pi}\int_{S^2}\{\det_{g_*}(\nabla^2v_\circ-g_*)-K_*
                    (2v_\circ-|\nabla v_\circ|^2)\}\,dA_*=0.          \tag{1}
\]
Both complete polar solutions, including their full Cauchy germs, and both original affine gauges are preserved. Relative to the R494 refit the whole-annulus height, gradient, covariant Hessian and log-radius costs are \(<2.68\,10^{-6}, .00002128, .01249,5.6\,10^{-12}\). The conclusion also holds throughout the fixed-metric neighborhood below with its own four prices. [R628 actual material field](R628-the-complete-material-domain-of-the-actual-phase-bordered-response.md) · [Cauchy lifts](../notes/2026-12-09-e68bc6c3-R628-closed-cauchy-response.md) · [Complete polar disks](../notes/2026-12-09-e68bc6c3-R628-complete-polar-disk-response.md)

## Two scalar controls on this one surface

Use \(T=\tau-4.631767316312726\) with the exact original binary64 material origin. A rise on \([l,r]\) is \(p((T-l)/(r-l))\), continued by 0 and 1, where \(p(x)=10x^3-15x^4+6x^5\). A fall is one minus a rise.

| Profile | Rise in \(T\) | Fall in \(T\) |
| --- | --- | --- |
| \(\chi\) | \([-2.20,-.03]\) | \([2.15,3.10]\) |
| \(\phi\) | \([1.75,1.94]\) | \([2.06,2.70]\) |

Each profile is the product of its rise and fall. Each is \(C^2\), with derivatives zero through order two at its compact support endpoints, and is identically zero near both original cuts. On the entire negative band and open neighborhoods of its turning circles, \((\chi,\phi)=(1,0)\): the actual turns have \(T\) near .03965 and 1.59915. Consequently the two true branches of the type-fixed characteristic map at \(v_*+a\chi+e\phi\) are exactly those at \(v_*+a\); no physical launch, moving radial endpoint or northern readout changes between these two returns. The scalar gauges are the outer-cut mean and the nonconstant amplitude observation. Both traces at the first are zero; both profiles are radial at the second. The raw equation still has all its nonconstant rows and the usual off-shell distinction between its principal operator and the type-fixed characteristics. [Rotation and physical normalization](R626-the-constant-field-and-the-even-phase-of-the-type-fixed-characteristics.md)

Use the [24-orbit estimate](../notes/2026-12-09-e68bc6c3-R626-orbit-average-on-the-actual-locked-response.md) with its same invariant measure, two moving feet and full variable-metric correction. Its linear scalar cost uses the full \(H^1\) norm of the actual angular field **including** the held profile. The two outer Cauchy lifts vanish on the negative band. The measured sharper norm \(<7.480287\,10^{-9}\) for the identical direction gives
\[
 E_{24}<2(1.222896)(1.01011)[1.08378(12.90)\sqrt{53}(7.480287\,10^{-9})+
                         3.056446\,10^{-8}]<1.95646\,10^{-6}.
\]
Division by 1.4184 gives the stated \(|a_*|\). In the fixed-metric neighborhood the same finite-shift lower price 1.4183 works. The actual lock here follows from the lifted rotation comparison and its invariant measure, including both metric legs. [Sharper energy measurement, run 48265650833](https://github.com/Rogerhu12/math-research-public/actions/runs/48265650833)

## The unshifted mean on the closed sphere

Write \(\langle H\rangle_g=(2\pi)^{-1}\int H\,dA_g\) and \(G(v,g)\) for the left side of (1). The closed two-dimensional Bochner identity gives
\[
          G(v,g)=\langle 1-2Kv+\tfrac32K|\nabla v|^2\rangle_g .       \tag{2}
\]
All interfaces use a common \(C^2\) scalar, so the integration has no seam contribution. Approximation in \(C^2\) also proves (2) at the piecewise smoother knots. At the original \(v_A,g_A\) one has \(|G|<1.952\,10^{-12}\) by the exact raw test \(W_A^{3/2}\), including the original polar primitives. [R631 closed test](R631-an-exact-area-mean-at-the-prescribed-rotation-on-the-same-metric.md)

First vary the metric alone, \(g_*=e^{2\gamma}g_A\). The conformal curvature law gives the exact change of (2), integrated in the original normalized area,
\[
 (e^{2\gamma}-1)+\tfrac32 K_A|\nabla v_A|^2(e^{-2\gamma}-1)
       +\Delta\gamma\,\bigl(2v_A-\tfrac32e^{-2\gamma}|\nabla v_A|^2\bigr).     \tag{3}
\]
The north homothety is constant on its entire disk and the south one is zero. Thus only the annulus enters the integration by parts on the last term; \(\gamma'=0\) at both cuts. From R628's original parameter bounds,
\[
 |\gamma|<2.447\,10^{-12},\qquad
 |\gamma'|\le24.2(1.85154\,10^{-12})+(7/2048)(1.349704\,10^{-8})<9.2\,10^{-11}.
\]
Both metrics have normalized annular total absolute curvature \(\int |u'|d\tau<6.06\): the logarithmic slope \(u=w'/w\) has modulus \(<1.01\) and is monotone on each of the three true curvature bands. Each polar disk has normalized curvature mass \(1-u_{\rm cut}<.0003\) by its regular inward-from-pole arclength coordinate. The northern constant homothety preserves \(K\,dA\). The total normalized area is \(<70\) by the annular length \(<12\), \(w<2.4\), and disk lengths .01834 and .00975. The bounds \(|\nabla v_A|<1.69\), \(\|\nabla^2v_A\|_{\rm op}<14.75\) on the annulus follow from R631; on the disks \(|\nabla v_A|\le3.17\,\ell\) with \(\ell\) the arclength from the pole. Set \(z=2.447\,10^{-12}\), \(b=9.2\,10^{-11}\), \(V=1.691\), \(m=6.061\). The absolute change in (3) is at most
\[
 (e^{2z}-1)(70+\tfrac32m V^2)+12b
 \{2.4(2V+3e^{2z}V\,14.75)+3bV^2e^{2z}\}<2.077\,10^{-7}.             \tag{4}
\]
In particular the area and gradient scale on the northern disk have been paid.

Next put \(h=v_*-v_A\) and keep \(g_*\) fixed. The full annular material \(H^1\) norm is \(<1.080157\,10^{-8}=E\), even with the older \(1.080154\,10^{-8}\) energy and the two lifts \(<2.319465\,10^{-14}\). In the middle R608 gives \(w_b^2|K_b|<14.64\); the 96 original closed rows have \(|K_b|<4.954\), and both exterior wings have \(|K_b|<10,\ w_b<.209\). R608's \(g_A\) curvature change is \(<10^{-7}\). The additional \(g_*\) change uses the same conformal law with the R628 bounds \(|g_\eta''|/w^2<2502,\ |d_1''|\le1,\ w>1.58\) on the compact pulse. Thus on the whole annulus \(w_*^2|K_*|<14.65,\ |K_*|<10.001\). Formula (2) and Cauchy–Schwarz in \(d\tau\,d\theta/(2\pi)\) give
\[
 E[2\sqrt{14.65m}+3V\sqrt{10.001m}]+\tfrac32(10.001)E^2<6.302\,10^{-7}.       \tag{5}
\]
For example the material norm of \(K_*(v_{A,\tau},v_{A,\theta})\) is bounded using \(|\nabla_{g_*}v_A|\le V\) and \(\int K_*^2w_*^2\,d\tau\le10.001m\). Both terms in the square bracket use the unnormalized-in-time material norm.

On the two disks the R628 scalar changes are bounded by \(1.975745\,10^{-8},3.010116\,10^{-8}\). Either component of the first derivative changes by at most \(1.077176\,10^{-6},3.082979\,10^{-6}\) in the common frame with the homothety allowances of that calculation. The two normalized curvature masses therefore give \(\langle |K_*h|\rangle_{\rm disks}<1.496\,10^{-11}\) and \(\langle |K_*||\nabla h|\rangle_{\rm disks}<1.766\,10^{-9}\), including the factor \(\sqrt2\) and the frame scale. The corresponding (2) change is \(<8.990\,10^{-9}\), including its quadratic term \(<3\,10^{-14}\). Combining these costs gives
\[
                         |G(v_*,g_*)|<8.6\,10^{-7}<10^{-6}.            \tag{6}
\]
[Original annular coefficients](../notes/2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md) · [Original 96 radial windows](../notes/2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json) · [Full polar and metric budgets](../notes/2026-12-09-e68bc6c3-R628-complete-polar-disk-response.md)

## Directed prices for the two columns

Put \(\bar p=\langle (v_*)_\tau\rangle_\theta\), with \(\langle1\rangle_\theta=1\), and \(k=-u'=Kw^2\). On a compact radial variation \(f\), (2) yields exactly
\[
 D_fG=\int(-2k f+3K\bar p f')\,d\tau=\int(-2u+3K\bar p)f'\,d\tau .
\]
Consequently only the four transitions enter the first derivatives. The second-order change is exactly \(\tfrac32\int K(a\chi'+e\phi')^2d\tau\). The directed enclosures are
\[
\begin{split}
 -4.632<D_\chi G<-4.432,\qquad 7.533<D_\phi G<8.174,\\
 |Q_{\chi\chi}|<1.587,\quad |Q_{\chi\phi}|<.557,\quad |Q_{\phi\phi}|<25.7 ,
\end{split}                                                        \tag{7}
\]
where \(Q_{\chi\phi}\) already includes the cross factor 2.

The [Q128 verifier](../notes/2026-12-09-e68bc6c3-R632-simultaneous-closed-constraints.mjs) reads the pinned R626 decoder and verifies its ten immutable scientific inputs. In the 848-node signed physical scalar it retains the constant harmonic of the true quintic Hermite pieces, differentiates the Bernstein controls, and bisects five times. The actual angular mean of \((v_*)_\tau\) differs by \(<.000113w_*\) from this signed reference. This is the R494 whole-annulus vector transfer used in the finite phase price, and the two new lifts have disjoint supports from all four transitions. No estimate of the angular mean is obtained by dropping nonconstant modes of a nonlinear observable: the row above is linear in the actual field. Each closed cell uses every R539 window intersecting it after padding by \(2\,10^{-12}\). The \(w\) upper and reciprocal upper give a two-sided radius interval enlarged by \(10^{-6}\), covering the R618 radius transfer and the R628 change. The directed \(u,u'\) use the original signed metric, including the full \(|\eta|<.000004063\) column and its falling gate from \(2\) to \(2.125\). All curvature-clock arguments are padded by \(2\,10^{-12}\) for the fixed \(T\)-origin. The old conformal pulse, clock repair and later compact pulse are disjoint from the four transitions; an additional symmetric \(3\,10^{-7}\) on each jet is retained. Every integration length uses the intersection with the true decimal endpoints. The 5,703 touched closed cells also give
\[
 \sup\frac{(1.97|\chi'|+1.50|\phi'|)}{w_*}<8.783,\qquad
 \|\nabla^2\chi\|_{\rm op}<19.32,\quad \|\nabla^2\phi\|_{\rm op}<59.64.        \tag{8}
\]
The metric Hessian entries for a radial function are \((f''-uf')/w_*^2,\ uf'/w_*^2\). All the signs, including the negative \(\chi\)-derivative and both sides' radius normalization, enter (7). [Reference scalar transfer](R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md) · [Exact physical clock integral](../notes/2026-12-09-e68bc6c3-R626-a-finite-phase-reset-inside-the-height-margin.md)

For \(a=a_*\), the affine term \(D_\phi e\) dominates \(|G_*|+4.632|a|+1.587a^2+.557|ae|+25.7e^2\) at both \(e=\pm.99\,10^{-6}\). Throughout this interval the slope is at least \(7.533-.557|a|-51.4|e|>7.531\). This proves (1), with uniqueness in the stated interval. Formula (8) bounds the extra gradient by \(6.153\,10^{-6}\); multiply by \(e^{5.6\,10^{-12}}\) to use the R494 comparison frame. For the closed lifts the real Hessian row sum remains \(<.002\); the R628 threefold gradient rectangle with \(r_0=.0018/(.0018+1.01(.002))\) gives \(E\sqrt{(22/7)/(3(.002)(.00187)r_0)}+.001(.002+.00187)<.000012198144\) including both lifts in \(E\). Their extra height is \(<10^{-10}\): use \(\delta\le2^{-7}\), the two original cut discrepancies and \(L=\delta b A+\delta^2a B\), \(|A|\le4,\ |B|\le1/2\). Combining (8) with R628's \(3.04\,10^{-7},.00001511,.0124,5.6\,10^{-12}\) proves the four stated margins. The physical clock and scalar remain the original ones near both poles.

## A continuous selection and the remaining equation

Fix \(g_*\). In the symmetric threefold, closed \(C^2\) class use the angular-analytic/real-flow neighborhood of the 24-orbit proof on the negative band, with the five real slots \(v,v_\tau/w,v_\theta/w,M,C\) changing by at most \(d_0=10^{-9}\) from the unshifted step. Also impose
\[
 \|\delta v\|_\infty,\ \|\nabla_{g_*}\delta v\|_\infty\le10^{-8}
 \quad\hbox{on the whole sphere},\qquad
 \|\nabla^2_{g_*}\delta v\|_{\rm op}\le .01\quad\hbox{on the annulus}.
\]
These inequalities allow arbitrary angular orders in the original flow domain. If the input already satisfies the regular polar equations and the two specified gauges, both are preserved. For every such input the finite-shift comparison gives \(|a|\le14d_0+(E_{24}+174d_0)/1.4183<1.53\,10^{-6}\). The base gradient is \(<1.70\) on the closed sphere by R631, R628 and the two polar estimates. Formula (2) bounds the extra mean by \(m[2\,10^{-8}+3(1.70)10^{-8}+\tfrac32\,10^{-16}]<4.4\,10^{-7}\). Each derivative in (7) changes by \(<1.5\,10^{-6}\), since \(\int|f'|d\tau=2,\ w<2.4,\ |K|<10.001\). Thus \(|G|<1.44\,10^{-6}\), \(|D_\chi|<4.633,\ D_\phi>7.532\). The same quadratic and derivative checks give a unique \(|e|<1.14\,10^{-6}\), preserving phase. Here the complete four R494 prices are \(<3.00\,10^{-6}, .00002195, .02251,5.6\,10^{-12}\).

Both scalar choices are continuous in this domain. The angular ODE returns and their lifts vary continuously in the flow topology. Their irrational translation number is continuous, and R626's strict comparison gives a unique \(a\) inside a common compact bracket. Every limit of selectors therefore selects the same \(a\). Continuity for \(e\) follows directly from the quadratic formula with the strictly positive derivative, or the identical compact-bracket argument. This gives a continuous map into the joint constraint set which fixes any input that already obeys the two constraints. On a corrected field write \(P_gF=F-\int F\,dA_g/\int1\,dA_g\). Equation (1) makes \(P_gF=F\) identically. Consequently solving the mean-zero-output Gauss equation after this selection gives every raw Gauss equation, the prescribed rotation and the original cap equations together. The selected field changes the other positive-wing Gauss rows. They retain their actual derivative and nonlinear costs in any subsequent solution argument; the previous field's full residual bound supplies no bound for them by itself. Producing that zero with the required geometry and matching two open grips remains open.

There is an exact residual formula on the fixed metric. Set \(w=v+a\chi\) for the chosen input, and let \(e=e(w)\) be the unique zero of its mean equation above. Write \(B_e=DF_w[\phi]+e(\det\nabla^2\phi+K_*|\nabla\phi|^2)=DF_{w+e\phi/2}[\phi]\). Then
\[
 F(w+e\phi)=F(w)-B_e\,\frac{\langle F(w)\rangle_{g_*}}{\langle B_e\rangle_{g_*}},
 \qquad \langle B_e\rangle_{g_*}>7.531 .
\]
This follows by expanding the quadratic raw equation pointwise and then taking its **closed** mean. For that choice of \(w,e\) the displayed operation is an oblique projection on residuals; its column depends on \(w\) and \(e(w)\).

For inputs with the actual cap equations, put \(M(w)=w_*^2F(w)\) on the material annulus, with the unweighted material \(H^1\) test norm of R631 (free cut traces). Then \(\langle F(w)\rangle_{g_*}=M(w)[1]\) and \(\|1\|_{H^1}<\sqrt{12}\). The two meridian transitions of \(\phi\) give \(\|\phi'\|_2^2=(10/7)(1/.19+1/.64)\), from \(\int_0^1p'(x)^2dx=10/7\), and \(\|\phi\|_2\le\sqrt{.95}\). For \(b=w+e\phi/2\) the same bounds give \(\|\nabla^2 b-g_*\|_{\rm op}<13.8,\ |\nabla b|<1.70\). The divergence of its cofactor is \(-K_*\nabla b\) by Ricci commutation (valid distributionally at a \(C^2\) seam). Thus the physical divergence term in \(DF_b[\phi]\) has material gradient-test norm \(\le13.8\|\phi'\|_2\). Its value-test norm is at most \(3(10.001)(2.4)(1.70)\|\phi'\|_2+2(14.65)\sqrt{.95}\), using \(DF_b[\phi]=\operatorname{div}(\operatorname{cof}(\nabla^2 b-g_*)\nabla\phi)+3K_*\nabla b\cdot\nabla\phi-2K_*\phi\). The compact support eliminates boundary terms. The root-sum-square is \(<414\), giving the explicit same-metric estimate
\[
 \|M(w+e\phi)\|_{H^1{}'}\le(1+414\sqrt{12}/7.531)\|M(w)\|_{H^1{}'}
              <192\,\|M(w)\|_{H^1{}'}
\]
whenever the right norm is nonzero, with equality at zero. The input in this estimate is the already phase-selected field. The weak density here is the unweighted \(w_*^2F\); the \(W^{-3/2}\) factor in other meridian residual budgets has its own test-space conversion.

### The two receiving collars with nonzero forcing

Choose the [R473 two Gauss receiving collars](../notes/2026-12-06-e68bc6c3-R473-two-open-grips-by-exterior-body-forcing.md) immediately outside the original artificial cuts, away from the four transitions and the supports of \(\chi,\phi\). Both scalar controls vanish identically on a neighborhood of each receiving collar, its sewing circle and its inner donor. On those regions the scalar, metric, all available jets and the two regular cap solutions are exactly those of the input. The phase selection is still the same real rotation comparison at fixed \(g_*\).

Write the forcing in the raw \(F\) equation on the collars. If a prescribed nonvanishing local normalization is used there, first express its force in these raw units at the input. This conversion is identical throughout both controls because the field and metric are constant **as functions of the two control parameters** on these regions. For a force \(f\) extended by zero off the receiving collars, replace the target mean by \(\langle f\rangle_{g_*}\). The full-neighborhood endpoint slack proved in (7) and the quadratic check is
\[
 7.532(1.14\,10^{-6})-4.633(1.53\,10^{-6})-1.44\,10^{-6}
 -1.587(1.53\,10^{-6})^2-.557(1.53\,10^{-6})(1.14\,10^{-6})
 -25.7(1.14\,10^{-6})^2>5.79519\,10^{-8}.
\]
Thus **every** \(|\langle f\rangle_{g_*}|\le5\,10^{-8}\) retains the same two brackets, derivative, four annular geometry margins and both polar germs. In particular \(\|f\|_\infty\le7\,10^{-10}\) suffices since \(\langle1\rangle_{g_*}<70\). The selected \(e\) now obeys \(\langle F(w+e\phi)-f\rangle_{g_*}=0\). The same secant formula and bound 192 apply to \(F(w)-f\), with the forced \(e\) in its column. The selectors are continuous jointly with the raw force in the weaker topology whenever its closed mean is continuous.

A projected forced solution on this selected slice satisfies the complete forced equation; there is no separate scalar compatibility condition for the defect accepted from either donor. The [fixed-strip donor construction](../notes/2026-12-08-e68bc6c3-R473-fixed-angular-strip-grip-forcing.md) permits the receiving forces to be made arbitrarily small on its common strip by shrinking the two Hu radii, subject to the regular forced solution and its donor bounds. This calculation pays the rotation and area constraints in that reduction. Producing solutions of the projected forced equation on the required source ball, or a nonzero finite matching degree with uniform donor geometry, remains necessary for the simultaneous grips.
