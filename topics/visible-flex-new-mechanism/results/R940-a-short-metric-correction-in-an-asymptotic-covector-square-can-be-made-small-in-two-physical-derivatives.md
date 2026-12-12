# A single short-metric correction along an asymptotic covector with vanishing two-derivative cost

**Proved as a single local correction.** Let \(X\) be a smooth immersion on a regular relatively compact patch with \(K<0\). A small positive prescribed metric component in the square of a real asymptotic phase can be added to the *actual physical immersion*, with smaller-order uniform metric residual and a physical \(C^2\) perturbation tending to zero. This construction leaves the curvature expenditure small on a fixed phase and fixed smooth envelope. It does not, by itself, iterate at successively smaller scales to an exact closed isometry.

## The physical formula

Take a real phase \(\phi\) with \(d\phi\ne0\) whose level curves follow one asymptotic family, so \(b(v,v)=0\) for \(v\in\ker d\phi\), where \(b=dN\cdot dX\) and \(g=dX\cdot dX\). Such phases exist in a local flow box for either smooth line family. The map from a one-form \(W^\flat\) to \(d\phi\otimes W^\flat+W^\flat\otimes d\phi\) has image exactly the symmetric forms vanishing on \(\ker d\phi\) squared. Choose \(W\) so this form equals \(2b\), and put \(U=\nabla_g\phi\). For \(A=\delta A_0\), with \(A_0\) a fixed smooth compactly supported envelope, set
\[
 Y=X+\frac A\lambda\sin(\lambda\phi)\,N
     +\frac A{\lambda^2}\cos(\lambda\phi)\,dX(W)
     -\frac{A^2}{8\lambda}\sin(2\lambda\phi)\,dX(U).
\]
The leading change of the metric from the first two terms in the linearization is
\(\lambda^{-1}A\sin(\lambda\phi)[2b-d\phi\otimes W^\flat-W^\flat\otimes d\phi]=0\).
The squared leading normal derivative is \(A^2\cos^2(\lambda\phi)d\phi^2\). The doubled-frequency tangential term has linearized metric
\(-A^2\cos(2\lambda\phi)d\phi^2/2\) up to \(O(\delta^2/\lambda)\). The other linear remainder is \(O(\delta/\lambda^2)\), by differentiating \(A_0dX(W)\). In the quadratic metric terms the leading \(O(\delta)\) normal derivative is orthogonal to the leading tangential derivatives of sizes \(O(\delta/\lambda)\) and \(O(\delta^2)\); the normal part of the remaining derivative is \(O(\delta/\lambda+\delta^2/\lambda)\). The squared tangential corrections cost \(O(\delta^4+\delta^2/\lambda^2)\). Together these give, uniformly for \(0<\delta\le1,\lambda\ge1\),
\[
 \|Y^*e-g-\tfrac12 A^2d\phi^2\|_{C^0}
 \le C(\delta/\lambda^2+\delta^2/\lambda+\delta^4),\qquad
 \|Y-X\|_{C^2}\le C(\delta\lambda+\delta^2\lambda+\delta).
\]
The constants depend on the fixed chart, immersion, envelope and phase. Choosing \(\lambda=\delta^{-3/4}\) gives \(O(\delta^{5/2})\) metric residual for a component of size \(O(\delta^2)\), with \(O(\delta^{1/4})\) physical two-jet change. Compact support gives a globally smooth change by extension by zero. On a previously closed thick surface with strict geometric margins the open geometric conditions persist as \(\delta\) tends to zero. Finite chosen amplitudes require their actual checks.

## Which positive tensors can use the two directions

At a hyperbolic point use a \(g\)-orthonormal principal frame with \(k_1>0>k_2\). Up to scale the two covectors annihilating the asymptotic lines are
\(\xi_\pm=(\sqrt{k_1},\ \pm\sqrt{-k_2})\). Nonnegative linear combinations of their two squares are exactly
\[
                   D\succeq0,\qquad \operatorname{cof}(b):D=0 .
\]
Indeed the linear relation fixes \(D_{11}/k_1=D_{22}/(-k_2)\); semidefiniteness bounds the remaining off-diagonal component by the allowed difference of the nonnegative coefficients. The relation is invariant under coordinate change. For several poses and a free common target \(H\), each perturbation \(D_i=H-G_i\), after any separately accounted smooth tangential changes, can be tested on its own actual \(b_i\). This is a condition on actual areas of the surface and poses; the existence of a saddle somewhere does not supply it.

At a ray \(v\) shared by the asymptotic lines of two poses, the wave in a phase annihilating \(v\) has zero leading effect on the missing metric entry evaluated on \((v,v)\). Choose the *other* asymptotic family at each pose to change that entry. If the other phase direction is separated from all simultaneous characteristic covectors, its carrier and doubled frequencies lie in the elliptic part of the [joint symbol](./R940-simultaneous-asymptotic-directions-locate-the-loss-of-ellipticity-for-a-common-spherical-metric.md). A possible joint correction can use that separation only where it holds, and must still handle lower frequencies and transport through overlaps.

## The elementary iteration does not close

If the previous residual has carrier scale \(\lambda_{j-1}\), differentiating a new envelope at this scale costs a factor \(\lambda_{j-1}\); the displayed first linear residual can therefore cost \(\delta_j\lambda_{j-1}/\lambda_j^2\), even before phase derivatives or overlap losses are counted. With the power choices \(\delta_{j+1}=\delta_j^q,\ \lambda_j=\delta_j^{-\gamma}\), \(q>1\), a bound of this generic size by \(O(\delta_{j+1}^2)\) would require \(1+2\gamma-\gamma/q\ge2q\), or \(\gamma\ge q\). Vanishing physical curvature expenditure requires \(\gamma<1\). Thus feeding the entire new residual back into the same unrestricted envelope estimate does not prove convergence. Frequency-separated linear transport, extra cancellations or suitable controlled envelopes would be additional mathematical input. This one step proves no complete all-time fixed-metric refinement.

## The leading resonant component has an explicit characteristic derivative

In the same flow box choose a unit tangent \(v\) to the leaves and \(e=Jv\) so \(d\phi=h e^\flat\), \(h>0\). Put \(m=b(v,e)=\pm\sqrt{-K}\), \(n=b(e,e)\), \(k_g=\langle\nabla_v v,e\rangle\). The tangential field used above is
\[
                   W=(2m v+n e)/h .
\]
At the carrier frequency the order-\(\delta/\lambda^2\) linear metric remainder is the cosine times \({\cal L}_{A W}g/\lambda^2\). Only its \((v,v)\) entry lies outside the range of the two leading tangential columns. Half of that entry, omitting the common oscillatory factor, equals
\[
 v(2m A/h)-k_g n A/h
 =\frac{2m}{h\sqrt{|m|}}\,v(\sqrt{|m|}A).
\]
Indeed \(d(d\phi)=0\) gives \(v(\log h)=-\operatorname{div}v\), and Codazzi in the moving \((v,e)\) frame gives \(k_g n=v(m)+2m\operatorname{div}v\). When \(\sqrt{|m|}A\) is constant on each leaf, the whole carrier remainder is in the tangential symbol range. Add \(\lambda^{-3}\sin(\lambda\phi)dX(Z)\), with \(d\phi\otimes Z^\flat+Z^\flat\otimes d\phi=-{\cal L}_{A W}g\), to remove this order. With all input derivatives fixed this improves that linear term to \(O(\delta/\lambda^3)\); the other quadratic remainders and the doubled-frequency perturbation must still be accounted separately. An envelope abruptly or smoothly cut across a leaf need not satisfy this transport. Its actual derivative above measures that cost.

For a separate, scalar transport problem, an explicit finite-length right inverse is available on a compact invariant set of smooth oriented unit asymptotic leaves. Let \(\Phi_u\) be the unit flow. If the whole image has diameter \(D\), every complete segment of length \(L>D\) has
\[
 \int_{-L}^0 k_g(\Phi_u p)^2\,du
 \ge \frac{\pi^2}{L}(1-D^2/L^2).
\]
Along this spatial unit curve the acceleration norm is \(|k_g|\). Apply the interval mean-zero Wirtinger inequality to its three-component unit tangent: its mean has norm at most \(D/L\). Choose \(c\) strictly between zero and the lower bound and a smooth cutoff \(\chi\) with \(\chi(0)=1\), zero for arguments at least \(c\). Define \(I_u(p)=\int_u^0 k_g(\Phi_\tau p)^2d\tau\) and
\[
 h_0(p)=\int_{-L}^0 f(\Phi_up)\chi(I_u(p))du,\qquad
 b_0(p)=k_g(p)\int_{-L}^0 f(\Phi_up)\chi'(I_u(p))du.
\]
Differentiating with respect to the moving upper endpoint shows \(v(h_0)-k_g b_0=f\) exactly. Thus \(V=h_0v+b_0e\) satisfies \(({\cal L}_Vg)(v,v)=2f\). Finite flow time gives smooth estimates when the leaf field is smooth on a neighborhood of the entire flow segment. Patches with shorter characteristics require their genuine boundary values. This acts on one scalar row, with the other metric components free. In the full spherical system those other rows and their derivatives must be solved simultaneously.


## Two simultaneous phases and a slow normal displacement

On one relatively compact double asymptotic coordinate patch \((x,y)\), write \(b=B(dx\otimes dy+dy\otimes dx)\). Shrink the patch so \(|B|\ge b_*>0\). Let \(A_1=\delta a_1,\ A_2=\delta a_2,\ d=\delta^2 d_0\), with fixed smooth compactly supported profiles. The actual perturbed immersion realizes
\[
 G+\tfrac12 A_1^2 dx^2+\tfrac12 A_2^2dy^2+d(dx\otimes dy+dy\otimes dx)
\]
with a uniform smaller-order error and a physical two-derivative change tending to zero. Thus the mixed entry is independently free. An intended target needs nonnegative diagonal increments on the two asymptotic tangent directions, with smooth signed square roots at the chosen scale. Positive semidefiniteness of the whole increment is unnecessary.

Add the two displacements of the single-phase formula to the same \(X\), using \(\phi=x,y\) respectively. Their leading normal derivatives are \(A_1\cos(\lambda x)N\,dx\) and \(A_2\cos(\lambda y)N\,dy\). Their quadratic mixed contribution therefore has coefficient \(A_1 A_2\cos(\lambda x)\cos(\lambda y)\). Add the following *physical* normal displacement to that sum:
\[
 wN,\qquad w=\frac{d-A_1 A_2\cos(\lambda x)\cos(\lambda y)}{2B}.
\]
Its linear metric contribution against \(X\) is exactly \(2wb\), including when \(dw\) is large relative to \(w\). It supplies \(d\) and cancels the leading mixed coefficient. Each diagonal correction retains its previous bound. To bound all cross terms left in the metric, write each wave differential as its leading \(O(\delta)\) normal carrier plus a normal part \(O(\delta/\lambda)\) and a tangential part \(O(\delta/\lambda+\delta^2)\). Here and below \(0<\delta\le1,\ \lambda\ge1\), and constants depend on the fixed profiles and chart. The two waves' remaining cross terms cost \(O(\delta^2/\lambda+\delta^4)\) by normal/tangent orthogonality. The differential of \(wN\) has norm \(O(\delta^2\lambda)\); its quadratic cross terms with the waves cost \(O(\delta^3\lambda)\) and its square \(O(\delta^4\lambda^2)\). Consequently the actual uniform metric error is bounded by
\[
 C\big[\delta/\lambda^2+\delta^2/\lambda+\delta^4+
       \delta^3\lambda+\delta^4\lambda^2\big].
\]
The extra normal displacement costs \(O(\delta^2\lambda^2)\) in \(C^2\). With \(\lambda=\delta^{-2/3}\) the total metric error is \(O(\delta^{7/3})\) and the total physical \(C^2\) displacement is \(O(\delta^{1/3})\). The formulas give an actual smooth perturbation after extension by zero. They also give continuity in time on a fixed compact family of such patches when the maps, selected charts and profiles vary continuously in the required smooth norms and the same lower bound for \(|B|\) holds.

For finitely many uniformly saddle poses close to a fixed comparison tensor, a smooth positive enlargement of that comparison on the patch can put both asymptotic diagonal increments strictly above zero at every pose. In the interior strict region the square roots then vary smoothly. Compact cutoff construction must also preserve the stated smooth square roots on its boundary. A finite numerical cone calculation restricted to the two bare wave squares omits the slow normal component and can overestimate the true one-step defect. Neither calculation by itself supplies a transition at \(K=0\), a numerical error constant for a particular fixed surface, or a convergent iteration on that surface.


## Covering a whole saddle region from frozen two-jets

There is a uniform one-step construction on a compact region with \(K\le-k_*<0\). It does not require integration of the asymptotic leaves. Assume the input immersion and target perturbation are smooth with fixed bounds. Write the requested increment as \(\delta^2 D\). At each point assume the two asymptotic diagonal entries of \(D\) admit locally smooth signed square amplitudes in normalized asymptotic frames. The mixed coefficient is free. For an externally supported change, multiply \(D\) by the square of a fixed smooth cutoff compactly contained in the saddle domain. Then a smooth change of the actual immersion, supported in that domain, gives uniform metric error \(O(\delta^{11/5})\) and physical \(C^2\) change \(O(\delta^{1/5})\). The constants depend on the saddle gap, smooth input bounds and the fixed support. The estimates are uniform on compact smooth families with these bounds. This is one mesh and one finite set of actual perturbations for each \(\delta\).

**Cover and carrier choices.** In fixed smooth coordinate charts take a mesh of diameter \(h=\lambda^{-1/2}\) and a square partition \(\sum_p\chi_p^2=1\) on the desired support. This follows from bounded-overlap translates of fixed bumps, divided by the square root of their squared sum. With finitely many background charts the overlap graph has bounded degree independent of \(h\), and \(|\nabla^j\chi_p|\le C_jh^{-j}\). Color the graph with a fixed finite number of colors. At each center choose the two unit covectors \(\xi_{p,\pm}\) annihilating its two asymptotic lines. Extend them as coordinate-linear phase differentials in its chart. On the support their lengths in \(g\) are \(1+O(h)\), and their deviations from the respective local asymptotic directions are \(O(h)\). Assign the same positive frequency multiplier to both phases in each patch, but multipliers for different colors differ by factors of at least four. All multipliers are independent of \(h,\delta\). The common time parameter may vary the coefficients and phase covectors at each center continuously; local choices can be continued over a time interval with the same saddle gap. A square partition in time with distinct multipliers for overlapping patches provides an alternative on a finite set of temporal charts. Spatial derivative bounds are the ones used here.

**Single patch.** Use the two physical waves with \(A_{p,j}=\delta\chi_p a_{p,j}\), where the center coefficients are chosen so their diagonal increments and a constant normal displacement \(\delta^2\chi_p^2 d_p\) make \(\delta^2\chi_p^2 D(p)\) to leading order. Fold the fixed exterior cutoff into the amplitudes and the slow normal amount, with its square in the target. The slow displacement contributes \(2\delta^2\chi_p^2d_p b\). The shape tensor and the requested \(D\) differ from their frozen values by \(O(h)\) in these coordinates, so this assembly costs \(O(\delta^2h)\) in the metric. Within each single-frequency formula choose \(W\) smooth with bounded derivatives matching \(\mathrm{sym}(d\phi,W^\flat)=2b\) at the patch center, where \(\mathrm{sym}(\xi,\eta)=\xi\otimes\eta+\eta\otimes\xi\). Away from the center the defect is \(O(h)\). The scale-dependent first linear remainder is therefore
\[
 O\big(\delta h/\lambda+\delta/(\lambda^2h)\big).
\]
The first derivative of a physical wave is its leading normal carrier plus a normal remainder \(O(\delta/(\lambda h))\) and a tangential part \(O(\delta/\lambda+\delta^2)\), since \(\lambda h\ge1\). Its diagonal quadratic remainder is \(O(\delta^2/(\lambda h)+\delta^4)\). Each phase's doubled frequency is treated by its original tangential correction with the true local \(\nabla\phi\).

**Overlaps.** For two simultaneously active carriers the leading mixed tensor is a scalar \(O(\delta^2)\) times \(\cos(\lambda c_i\phi_i)\cos(\lambda c_j\phi_j)\,\mathrm{sym}(\xi_i,\xi_j)\). If the covectors approximate different asymptotic families, their symmetric product differs by \(O(h)\) from a bounded scalar multiple of \(b\). This follows at the patch center from the off-diagonal form of the second fundamental form in the two corresponding null directions and transfers to the overlap by smoothness and the uniform saddle gap. A smooth scalar multiple can also be taken by projection onto \(b\). A normal displacement of size \(O(\delta^2)\) cancels this product to \(O(\delta^2h)\). This includes the two different families within a single patch. If the two covectors approximate the same unoriented family, they come from different colors. Write the cosine product as the two sum and difference carriers. For each \(k=c_i\xi_i\pm c_j\xi_j\) the frequency coloring gives \(|k|_g\ge c>0\). For a local unit \(v\in\ker k\), both \(\xi_i(v),\xi_j(v)=O(h)\), and therefore the \((v,v)\) component of the mixed tensor without its oscillation is \(O(\delta^2h^2)\). The other two entries are exactly in the range of \(Z\mapsto\mathrm{sym}(k,Z^\flat)\). Project off the \((v,v)\) entry, solve this two-column equation, and add the corresponding \(\lambda^{-1}\) tangential sine wave. Its remaining linear derivative costs \(O(\delta^2/(\lambda h))\). The construction uses no sign choice for \(v\otimes v\). For small \(h\), the two cases are separated because the two true directions have a fixed positive angular separation.

Only boundedly many corrections are active at each point, including pairwise products. The added normal derivatives have size \(O(\delta^2\lambda)\), their cross terms with the leading \(O(\delta)\) carriers have size \(O(\delta^3\lambda)\), and their squares cost \(O(\delta^4\lambda^2)\). The added tangential derivatives are \(O(\delta^2)\) with normal part \(O(\delta^2/\lambda)\). The remaining terms are bounded by
\[
 C\left( \delta h/\lambda+\delta/(\lambda^2h)
       +\delta^2h+\delta^2/(\lambda h)+\delta^3\lambda+\delta^4\lambda^2 \right).
\]
The total physical \(C^2\) cost is at most \(C(\delta\lambda+\delta^2\lambda^2)\), since \(\lambda h\ge1\) absorbs derivatives of the cutoffs. Taking \(\lambda=\delta^{-4/5}\) gives the exponents asserted above. Each term extends smoothly beyond its patch by its compact cutoff. The mesh need not be held fixed as the accuracy varies. Reusing the estimate on successively rougher immersions requires bounds for how the constants change, including the derivatives of the new asymptotic lines. This result does not provide that iteration or an extension through a parabolic point.


## Curvature after the correction on a fixed finite set of true flow boxes

If true smooth asymptotic charts are available on a finite cover of the whole compact saddle region, the shrinking mesh above can be replaced by a fixed square partition of unity. The derivatives of its cutoffs now have fixed bounds. Give overlapping charts distinct sufficiently separated frequency multipliers, using global upper and lower bounds for the finitely many nonzero phase lengths on their compact supports. At a common point two covectors from the same asymptotic family are *exactly* collinear. Both cosine-product tensors are then precisely in the tangential symbol range for the corresponding nonzero sum or difference covector. For covectors from the two distinct families their symmetric product is *exactly* proportional pointwise to \(b\), so a smooth normal scalar cancels it without a freezing error. Local choices of which family agrees can be made on components of an overlap; the uniform angle gap separates them wherever the product is supported. Compute each patch's coefficient fields from the actual \(D\) throughout that patch, multiplying wave amplitudes by \(\chi_p\) and slow normal terms by \(\chi_p^2\). Then the sum of the leading increments is literally \(\delta^2 D\) on the support.

All residuals are finite sums of smooth bounded coefficient functions times trigonometric carriers whose phases are sums and differences of the fixed phases. For every fixed nonnegative \(j\), differentiating these expressions \(j\) times thus gives
\[
 \|G_Y-G-\delta^2D\|_{C^j}
 \le C_j\lambda^j(\delta/\lambda^2+\delta^2/\lambda+\delta^4+
                         \delta^3\lambda+\delta^4\lambda^2).
\]
With \(\lambda=\delta^{-2/3}\) the errors for \(j=0,1,2,3\) are respectively \(O(\delta^{7/3}), O(\delta^{5/3}), O(\delta), O(\delta^{1/3})\). The actual \(Y\) therefore satisfies \(K_Y-K_X=O(\delta)\) in \(C^0\) and \(O(\delta^{1/3})\) in \(C^1\), since in fixed coordinates intrinsic curvature is a smooth expression in the metric and its first two derivatives on uniformly positive metrics. On a uniform saddle region the same bounds hold for \(\sqrt{-K_Y}-\sqrt{-K_X}\).

The mixed normal correction is essential to the curvature estimate. In one double chart the two leading diagonal changes in the second form are \(+\lambda A_i\sin(\lambda\phi_i)d\phi_i^2\). Their product in the determinant is \(+\lambda^2 A_1A_2\sin(\lambda x)\sin(\lambda y)\). The mixed normal correction contributes the opposite quantity via \(-2B\,\Delta b_{xy}\). This observation locates the cancellation; the metric derivative bounds above also control all of its lower-order remainders. They allow individual derivatives of the components of \(b_Y\) and of the two asymptotic line fields to be much larger. For a sequence of changing immersions the constants \(C_j\) depend on the successive true chart and amplitude derivatives. Their uniformity and a global convergent refinement do not follow from the one-step curvature estimate.


For the changing phase coordinates the two *transverse* direction derivatives have a direct bound. With \(v,e,m,n\) as above take the other unit null direction \(w=(nv-2me)/\sqrt{n^2+4m^2}\). Since \(\nabla_vv=k_g e,\ \nabla_e v=(\operatorname{div}v)e\), the same Codazzi identity gives
\[
 \nabla_w v=\frac{v(m)}{\sqrt{n^2+4m^2}}\,e,\qquad
 |\nabla_wv|=\frac{|\sin\angle(v,w)|}{4}\,|v(\log(-K))| .
\]
Switching the two families gives the other transverse bound. In particular their Lie bracket is controlled by \(\nabla\log(-K)\) even if other first derivatives of the shape operator become large. For commuting coordinate fields \(a v,b_0 w\), the equations for \(w(\log a)\) and \(v(\log b_0)\) are respectively the \(v\)-coefficient and the negative \(w\)-coefficient of \([v,w]\) in that basis. The preceding \(C^1\) curvature estimate thus controls these opposite-family scale derivatives when the angle gap is uniform. Bounds along each direction itself, and the higher derivatives needed on changing charts, still require additional input.


## A sharp finite wavelength bound for unequal curvature margins

Fix one unit covector \(\xi\) at a strictly feasible physical point, with the radius requirement \(r>0\). The exact interval of coefficients \(z\) for the frozen rank-one change \(b+z\,\xi\otimes\xi\) is \([-a,b_+]\), where
\[
 a^{-1}=\xi^\top(g/r+b)^{-1}\xi,\qquad
 b_+^{-1}=\xi^\top(g/r-b)^{-1}\xi .
\]
This follows by taking the rank-one Schur complement in both focal inequalities. Let a scalar carrier normal slope \(u\) of period \(T\) have mean zero. Up to reversing the sign of \(u\), the leading curvature condition is \(-a\le u'\le b_+\). Its possible mean metric increment satisfies the sharp inequality
\[
       \frac1T\int_0^T u^2\,ds
       \ \le\ \frac1{12}\left(\frac{T a b_+}{a+b_+}\right)^2 .
\]
Indeed write \(H=T/(1/a+1/b_+)\) and \(h=\max u-\min u\). Each regular intermediate value is crossed at least once in each direction, giving the occupation measure on the range of \(u\) a lower bound \((1/a+1/b_+)\,dv/T\). This can equally be proved by integrating along a passage from the minimum to the maximum and a return passage. Thus \(h\le H\). About the midpoint of the range, the forced uniform part contributes \(h^3/(12H)\) to the second moment and the remaining mass contributes at most \((1-h/H)h^2/4\). The variance is at most their sum \(h^2/4-h^3/(6H)\), maximized at \(h=H\). A triangular slope with the two constant allowed derivative values reaches that variance; smoothing it periodically preserves the pointwise slope inequalities and approaches the supremum.

A smooth periodic waveform \(f\) with mean zero can be used in the single-phase formula. With \(F'=f\) and \(J'=(f')^2-\langle(f')^2\rangle\) periodic, choose the normal displacement \(Af(\lambda\phi)/\lambda\) and the two tangential fields \(-AF(\lambda\phi)dX(W)/\lambda^2\) and \(-A^2 J(\lambda\phi)dX(\nabla_g\phi)/(2\lambda)\). Their leading metric is \(A^2\langle(f')^2\rangle d\phi^2\). The preceding bound quantifies the tradeoff for its leading curvature and metric terms only. Variable frames, second derivatives of envelopes, intersecting carriers, and the actual global normal tube have their own costs. In particular it cannot certify a finite corrugation using just two pointwise curvature margins.


## Removing a prescribed defect on the whole regular parabolic interface

Let \(\Gamma\) be a smooth embedded closed material curve, possibly the full regular component \(K_X=0\) of a smooth pose. Write \(s\) for its old arc length, \(T=X_s\), \(U=dX(\nu)\) for the unit tangent vector to the surface in the chosen material conormal direction \(\nu\), and \(C=T_s\) for its world curvature vector. On a fixed material collar any sufficiently small smooth target tensor increment \(D\) can be realized exactly *on the curve* in all three entries by a compactly supported change of the actual immersion of size \(O(\|D\|_{C^j})\) in \(C^j\) for each fixed \(j\ge1\), with constants depending on the reference collar. The curve's image is allowed to move. This applies in particular where its direction is asymptotic or its normal curvature vanishes.

For the linear statement choose \(V|_\Gamma=hT-cC\) with
\[
 c=\frac{\int_\Gamma D_{ss}\,ds}{2\int_\Gamma |C|^2\,ds},
 \qquad h'=D_{ss}/2-c|C|^2 .
\]
The denominator is positive, even uniformly at bounded length since \(\int|C|^2ds\ge 4\pi^2/L\) by Fenchel and Cauchy--Schwarz. The periodic \(h\) exists and \(2T\cdot V_s=D_{ss}\). Assign
\[
 \partial_\nu V=(D_{s\nu}-U\cdot V_s)T +\tfrac12D_{\nu\nu}U .
\]
These values and conormal derivatives extend from the curve by a fixed cutoff in collar coordinates. This proves exact matching at first order, including where both the scalar geodesic and normal curvatures vanish at an individual point.

For literal nonlinear matching first change the closed image curve to \(\gamma-cC\). Its length derivative at zero is \(\int|C|^2ds\), so a unique small \(c\) makes its total length equal to \(\int\sqrt{(G+D)_{ss}}\,ds\). Choose a fixed marked origin on the curve and rematch exact cumulative arc lengths, giving a curve \(Y_0(s)\) of the desired speed \(a=\sqrt{(G+D)_{ss}}\). Set \(\widetilde T=(Y_0)_s/a\) and let \(\widetilde U\) be the normalized projection of \(U\) onto \(\widetilde T^\perp\). Give the new curve the physical conormal derivative
\[
 Y_\nu= (G+D)_{s\nu}\widetilde T/a+
        \sqrt{(G+D)_{\nu\nu}-(G+D)_{s\nu}^2/a^2}\,\widetilde U .
\]
The square root is positive. The difference of these two jets from \((X,X_\nu)\) extends by an affine function of the transverse material coordinate near zero, times a smooth cutoff supported in the fixed collar. Smallness preserves immersion; strict global geometric margins persist for a sufficiently small \(C^2\) change. The scalar implicit function, arc-length map, and projection have bounded smooth derivatives on a sufficiently small data neighborhood. If the target and reference vary smoothly in time and the collars have uniform bounds, the construction is continuous in time. The same argument applies simultaneously on finitely many disjoint such components. It does not address a birth, intersection or degeneration of the selected curves.

For \(D=\delta^2 D_0\) with smooth bounded data, the remaining tensor \(G+D-G_Y\) is zero on the entire selected curve and \(O(\delta^2 d)\) at material distance \(d\) in its fixed collar. This follows from the \(C^1\) bound for the remaining tensor. Thus discarding a strip of width \(h\) near a regular parabolic component in a later wave construction need leave only \(O(\delta^2h)\) from this step. If \(|dK_X|\) is uniformly bounded below on the old parabolic set, a uniformly \(C^3\)-small change of order \(\delta^2\) places any new zeros in that collar within \(O(\delta^2)\) of the old zero set. The remaining metric defect at those zeros is then \(O(\delta^4)\). One still needs to control the saddle and elliptic solves with their actual degenerating constants, possible other components, and the whole time family. [The earlier common marked curve and its fixed annulus](R940-one-fixed-material-annulus-through-all-the-macro-marks-can-be-made-common-to-arbitrary-precision-at-every-physical-time.md) gives related material arc-length matching on an already supplied moving curve.


## Reordering the clocks cannot fix the first two generic derivative estimates

The elementary iteration obstruction above also applies without any power-law assumption. Suppose one budgets a term bounded only by a fixed constant times
\(\delta_j\lambda_{j-1}^{p}/\lambda_j^{p+1}\), and requires that expression to be at most a fixed multiple of the next allowed error \(\delta_{j+1}^2\). Let \(\delta_j\downarrow0\) and \(a_j=\delta_j\lambda_j\to0\) as required for vanishing curvature expenditure per step. Rearrangement and multiplication give, for a fixed \(C>0\),
\[
  \delta_{n+1}^2\lambda_n^p
     \ \ge\ \frac{\delta_1^2\lambda_0^p}{C^n\prod_{j=1}^n a_j}.
\]
Its right side diverges since \(Ca_j\to0\). For \(1\le p\le2\) the left side is at most \(\delta_n^{2-p}a_n^p\to0\). This includes the generic first old-envelope derivative estimate and also the estimate obtained by removing one linear order but paying for two full derivatives of the old data. It is a test of the stated upper-bound budget. Non-generic transported amplitudes or cancellation of the actual remainder can avoid having to pay that expression.

If the corresponding term could instead be reduced to order \(p\ge3\), the power choices \(\delta_{j+1}=\delta_j^q,\lambda_j=\delta_j^{-\gamma}\) with \(1<q,\gamma<1\) would require \(1+(p+1-p/q)\gamma\ge2q\). Strict slack is possible only for \(q<p/2\). If one also budgets the simultaneous carrier interaction \(\delta_j^3\lambda_j\), the additional inequality \(3-\gamma\ge2q\) leaves room only if \(p>4\) and \(q<3p/(2p+4)\) for strict slack. These inequalities concern just the two displayed terms; other quadratic envelope derivatives, overlaps, and all-time geometry have not been paid by this calculation.
