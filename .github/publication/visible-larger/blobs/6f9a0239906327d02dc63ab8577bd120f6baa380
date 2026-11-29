# R1023. Cardinal smoothing of the actual cap tangent creates a mandatory metric deficit, and a fixed finer cap repairs the marked test

R1019 changes the complete two cap disks and the ruled bridges on the original R945 material sphere. An unexecuted Run126 assembly used a uniform centered cubic cardinal spline with spacing \(h=1/512\) for the cap itself. The initial disk is exactly the Euclidean plane. Its true physical material coordinates are \((X,Z)\). A shoulder word or the terminal mesh cannot alter its interior. We compute a strict obstruction for the mathematical finite spline built from exact physical samples, then bound all three Gram entries at a real marked point of the new fixed \(h=1/1536\) spline. The final input measures both of its Cartesian two-jets at each phase. Stored ODE samples, exact-sample splines, and evaluated IEEE quantities have distinct error accounts below.

## One finite position and its six derivatives

Write \(s\) for the true cap foot and \(z=Z-2\). The physical directrix and ruling obey \(p'=T,\ E=D+\eta T,\ E'=\eta'T\). Indeed the parallel-frame equations give \(D'=-\eta T'\) for the bent portions, including their actual signed reflections. The identity continues on the flat pieces and bridges. Let \(C\) use the ordinary centered cardinal cubic weights on the samples at \(jh\). The exact-real represented cap is
\[
 X=s+z\eta_h(s),\quad
 A=Cp,\ E_h=CE,\ \eta_h=C\eta,\quad F=A+zE_h+2e_z .
\]
Affine translations, the fixed axial orthogonal reflection and height are understood. These formulas follow from the actual implementation by linear precision, since its seven stored columns are \(p-se_x,\ E-e_z-\eta e_x,\eta\). They give a single \(C^2\) surface where \(d=1+z\eta_h'>0\). Both first columns are \(V=(A'+zE_h')/d,\ W=E_h-\eta_h V\). For clarity all second columns are obtained from the same position. Set \(Q=A''+zE_h''-z\eta_h''V\) and \(B=E_h'-\eta_h'V\). Then
\[
  F_{XX}=Q/d^2,\qquad F_{XZ}=B/d-\eta_h F_{XX},\qquad
  F_{ZZ}=-2\eta_h B/d+\eta_h^2 F_{XX}.
\]
These are full vector derivatives. Orders are \(F,F_X,F_Z,F_{XX},F_{XZ},F_{ZZ}\). The finite cap of the initial phase is exactly affine in these material coordinates; it has \(V=e_x,W=e_z\) and three vanishing second vectors even though \(\eta\) varies.

## The variance identity on the actual physical parameter

Take a material foot \(s=(i+v)h,0\le v<1\). Differentiating the cubic cardinal weights distributes unit total mass on the three consecutive physical cells starting at \((i-1)h, ih,(i+1)h\), with respective masses
\[
 (1-v)^2/2,\quad 1/2+v-v^2,\quad v^2/2 .
\]
On each cell integrate uniformly. For the resulting random coordinate \(\xi\), the mean is \(s\) and variance is exactly \(h^2/3\). Expanding the three cell centers gives their variance \(h^2/4\); each cell has its own variance \(h^2/12\). In particular at a knot this law is uniform on \([s-h,s+h]\). Value evaluation \(C\), a different law on four coefficient nodes, also reproduces the mean \(s\) with variance \(h^2/3\); at a knot its weights are \(1/6,4/6,1/6\) on the two neighbors and center.

Put \(a=1+z\eta'\). Thus \(d=\mathbb E a\) and \(V=\mathbb E(aT)/\mathbb E a\). For the probability with weights \(a/\mathbb E a\), denoted by a subscript \(a\),
\[
   1-|V|^2=\mathbb E_a|T-V|^2.
\]
This exact equality depends on the physical unit tangent and applies to exact mathematical cap samples. It identifies a real longitudinal loss even on a perfectly developed analytical cap.

## A strictly excessive deficit for the unpublished 512-cell discretization

At terminal phase \(\tau=1\) use the right inner lobe and \(s=1,\ Z=0\). The actual material point is \(X=1-2\eta_h(1)\). Both resolutions have a knot there. The samples being averaged lie in the regular rising part with local lobe abscissa near \(1-.5=.5\). On these cells \(r'=(1-\nu/A)\cos\delta/1.04\), \(A=1.25,\nu=2^{-18},\ \cos\delta=1/\sqrt{1.04}\). The R1019 cap foot derivative is positive here. Since \(|\eta|<.201\), \(|X|<1.402\); the original flat disk includes \(Z=0\) at every such abscissa. For example at longitudinal magnitude 2 the upper material guide already has \(X>1.99\) and positive height \(3.05-d_L>1.91\), and the reflected lower guide is below \(-1.91\). Monotonicity on these arm charts encloses this actual marked point.

Fix the unit vector \(u\) equal to the real spherical normal at the middle of the averaging cells after the appropriate reflection and choose its sign once. On each support interval,
\[
       (u\cdot T)' > .92,\qquad |T'|<.95 .
\]
Indeed \(T'=-r'(T\cdot n_r)n\) at this phase. In the unperturbed meridian \(|T\cdot n_r|=\cos\delta>.9805\). The R940 actual parallel tangent error is below \(1.2\epsilon\) with \(\epsilon=2^{-16}\). The perturbation of \(n_r\) has norm less than \(2\epsilon\) by differentiating \(\delta\pm\epsilon[v(1-v)]^3,\ v=r/A\), and the perturbed \(n\) on the support makes an angle below .005 with its center value. These constants give the stated strict interval, including the fixed reflection in the second half. For \(z=-2\) the bound \(|\eta'|<8\epsilon\) gives \(.9995<a/\mathbb E a<1.0005\). Variance is the minimum over centers of a mean square. It follows from the two-copy formula for variance and the strict slope bound that
\[
  1-|F_X|^2 \ \ge\ {\rm Var}_a(u\cdot T)
     \ >\ .92^2\,{\rm Var}_a(\xi)
     \ >\ .92^2(.9995)\,h^2/3 .
\]
For \(h=1/512\) this is above \(1.075\,10^{-6}\); the operator norm of the full relative Gram is at least this single Rayleigh quotient. This is an intrinsic obstruction in the finite cap selected by the earlier unexecuted assembly. It does not use any independent shoulder representation or post-fit sampling grid.

## Marked full Gram bound with 1536 cells per unit

The input fixes \(h=1/1536\) for every phase, every physical solver and both spaces used to evaluate it. The same variance identity gives \(1-|V|^2<.95^2(1.0005)h^2/3<1.28\,10^{-7}\), using two copies and \(|T'|<.95\). At terminal phase the lower bound above is over \(1.19\,10^{-7}\). The following bounds also include the mixed and transverse entries and apply at \(s=1,Z=0\) throughout \(0\le\tau\le1\).

On the small constant-speed rising interval \(|T''|<2.03\). In the variable \(r\) the parallel-transport equation is \(T_r=-(T\cdot n_r)n\). Here \(T_r\cdot n_r=0\); hence \(|T_{rr}|\le |n_{rr}|+|n_r|^2\). Direct differentiation of \(n=-\cos(\tau r)e_y-\sin(\tau r)V(\beta)\) uses \(|\beta'|<3\epsilon,\ |\beta''|<10\epsilon\), \(0\le\tau\le1\), giving \(|n_r|<1.001,\ |n_{rr}|<1.001\). Multiplication by \((r')^2<1\) suffices. At \(\tau=0\) the physical tangent is constant.

Write \(T_0=T(1),D_0=D(1),\eta_0=\eta(1)\). The centered uniform law has \(\mathbb E|\xi-1|=h/2\), and \(|a-1|<16\epsilon\). Taylor's formula for \(T\) therefore gives
\[
 |V-T_0| \le .95\,{16\epsilon\over1-16\epsilon}\,{h\over2}
       + {2.03\over2}(1.0005)\,{h^2\over3}
       <2.21\,10^{-7}.
\]
For the cardinal value at this knot, its mean absolute distance from 1 is \(h/3\). Since \(|E'|=|\eta'|<8\epsilon\), both \(|E_h-E(1)|\) and \(|\eta_h-\eta_0|\) are at most \(8\epsilon h/3\). Thus
\[
 |W-D_0|\le 16\epsilon h/3+.201\,|V-T_0|<9.81\,10^{-8}.
\]
The original \(T_0,D_0\) are orthonormal and \(|V|\le1\). We obtain \(|V\cdot W|<3.20\,10^{-7}\), \(\bigl||W|^2-1\bigr|<1.97\,10^{-7}\). The largest absolute row sum bounds the normalized full \(2\times2\) Gram error by \(5.2\,10^{-7}\) at this mark, against the unchanged true initial disk. Both axial cap signs have identical metric here by the exact orthogonal reflection. The \(s\)-labeled point moves in material \(X\) by its actual \(\eta_h\); comparison at each phase uses the same \(X,Z\) in the initial plane. An additional fixed material point \(X=1.4,\ Z=0\) is recorded separately with its actual inverse foot.

## Actual coefficient ledger

The new physical code measures the two real material points in its own \(F\). At every original paid phase it retains the actual Gram, relative operator norm, area, two principal curvatures, three normal second-form entries, full Cartesian six-jet and its whole 18-double identity. Its nonzero-phase records also bind the complete actual coefficient array and actual inverse residual; zero phase is read directly from the original Cartesian plane. Both native/doubled measurements use exactly the same physical cap spacing. The program represents a mathematical uniform \(j/1536\) knot lattice. It evaluates \(1536s\) for basis selection, and the floating sampling coordinates are obtained as \(j/1536\). Numerical ODE solution, coefficient storage, inverse residuals, evaluation operations and roundoff are outside the exact-sample inequalities. For example, if the stored 512-field physical \(F_X\) differs from the exact-sample column at this mark by \(<3.5\,10^{-8}\), its squared norm differs by at most \(7.000001\,10^{-8}\), still leaving the strict old obstruction. The old unpublished input had no actual such run. The analogous inference for 1536 requires a real finite-coefficient error bound or actual measurement at the stated addresses. This theorem neither bounds every cap Gram entry on the entire disk nor gives a full finite normal tube or a solution on the interpolating shoulders. The unchanged full 13-chart original audits, all ordered normal contacts and the original four full continuation budgets remain required.

Sources. The two earlier exact cap placements and their real initial material disks are R945 Git 9ac8a92d281f809d67d2c71c694a4fcf2c096716 and R1019 Git aedd4d43695db80b5d57c6d0c889887af141be8c. The unpublished 512-step finite cap source was 7385 B, Git c3e7d539001c26083577dc1d394baa55b4e60d81, with complete unlaunched delivery 16537 B, Git e51dad3c53f0a32fc79197dcfcf94cf42a698e47; none of the numerical inequalities in this note are claimed as an observed Run126 outcome.
