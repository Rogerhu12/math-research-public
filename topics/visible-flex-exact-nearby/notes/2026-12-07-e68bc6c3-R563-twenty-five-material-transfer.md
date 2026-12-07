# Twenty-five material angles on the nonlinear four-mode rotation lock

Use the reference type-fixed R497 annular derivative, its complete raw polar operators and its two physical columns as in R565. The comparison operator is the R556 derivative at its true four-mode radial zero with prescribed rotation, including its raw annular equation, both nonlinear slope primitives and its frozen exterior column. Fields and tests contain all material cosine indices \(0,\ldots,24\), with arbitrary meridians in \(H^1\). The two scalar variables are \(16\delta\eta,\delta\kappa\). Output gauges use the R565 normalization.

The norm of the difference of these complete bordered operators is less than **.000082500**. The body and its metric and frozen columns satisfy the [whole-cylinder transfer](2026-12-07-e68bc6c3-R562-whole-material-body-transfer.md). The natural cap derivative difference and the base raw-to-natural derivative comparison hold on the complete \(H^{1/2}\) cuts. The cutoff-dependent piece in the [primitive derivative](2026-12-07-e68bc6c3-R562-complete-projected-polar-gap.md) is the \(H z_\theta\phi_\theta\) term. Raising the last material frequency from 45 to 72 costs at most \(72/45\) on that piece, by the squared half-derivative trace estimate. The original two-cut bound, including its zero-order part, is \(6.692\,10^{-8}\). The field block therefore costs less than \(.00007230+(72/45-1)\,6.692\,10^{-8}=.000072340152\). The parameter-column bounds are .000039662042 and .0000001285465. Cauchy–Schwarz in the full product input gives the displayed estimate. In particular a reference inverse below 12121.21 suffices to transfer invertibility on this same product to R556. The rotation and second-phase functionals are separate rows.

More precise bounds hold on the field block when at least one trace is in material indices \(16,\ldots,24\) throughout the annulus. The gradient part costs at most \(.000017648+10^{-8}\), using the mixed and pure entries and the difference of the type-fixed and raw anchors. The complete local potential change has supremum .000167576. For a high material function \(\|u\|_{L^2}\le\|u\|_{H^1}/\sqrt{2305}\), once for each high argument. The two-cut expense is less than \(.000003387+(72/45-1)6.692\,10^{-8}\). Adding these estimates gives a mixed field bound .00002458 and a high/high bound .00002116. Both retain the true cut means and possible intermediate modes of the two polar Dirichlet maps.

On the zero-node radial complement of the R565 19,601-element clock the common coercivity is greater than .0919088 in derivative norm. Indeed the proof of the [common-grid estimate](2026-12-07-e68bc6c3-R562-common-grid-coercivity.mjs) gives the lower bound
\[
 .1004-2(.437)\sqrt{.1004}\,72q-16.4(72q)^2-39q^2,\qquad q=(1449\cdot3.14)^{-1}.
\]
The [25-mode signed-moment source](2026-12-07-e68bc6c3-R563-twenty-five-signed-material-moments.py) uses this bound in the full zero-node Schur price, Fourier coefficients through physical index 48, and a nodal field and border of dimension \(19602\cdot25+2=490052\).

For use in a nonuniform inertia comparison the symmetric body price also has a diagonal majorant in the physical material basis. Put \(g=.000017658,\lambda=.000024,I=.000044896,\omega_j=\sqrt{1+9j^2}\). Its absolute quadratic form is bounded by the sum of the individual material mode energies with weights
\[
 d_j=g+\frac{\lambda-g}{\omega_j^2}+\frac{1.000000001 I}{\omega_j}.
\]
Indeed the complete timewise supremum of the potential difference is at most \(\lambda+(d(t)-\lambda)_+\), with excess integral at most \(I\). After replacing the coefficient by this scalar in the absolute quadratic form, orthogonality gives the separate modes. A modal point evaluation costs \(\coth(T\omega_j)/\omega_j\) in squared energy, and the remaining constant term costs \(g+(\lambda-g)/\omega_j^2\). This prices the full symmetric change without dropping cross-frequency terms. In the self-adjoint dilation it applies to both rotated field copies. Cap and parameter perturbations are separate.


## Using the complete weak residual of the actual solution

On all twenty-five material modes the full bordered difference is **less than .000032292**. This improves the sufficient reference inverse threshold to 30967. The norm and the physical R556 solution are those specified above. The key input is the measured full weak forcing at this particular projected solution. [Complete remaining equations](2026-12-07-e68bc6c3-R567-whole-remaining-source.md) · [Directed computation](2026-12-07-e68bc6c3-R563-material-weak-potential.mjs)

Write \(N=w^2FJ,\ J=W^{-3/2}\), and \(V=2kJ+3N/W\). In the 577 closed radial pieces retain the raw and type-fixed angular principal coefficients as before. In the value coefficient compare \(2kJ\) individually. The gradient-form change is \(<.000017647\) and the geometric potential change is \(<.000011810\). Their joint \(H^1\) form cost is bounded by the larger number. Retain the anchor switch expense \(10^{-8}\).

For a field on these modes, pointwise evaluation has norm bounded by
\[
 C^2=1.000000001\left(1+2\sum_{j=1}^{24}(1+9j^2)^{-1/2}\right),
 \qquad C<1.864338 .
\]
Indeed the meridional point-evaluation squared norm at frequency \(j\) is at most \(\coth(T\omega_j)/\omega_j\), including the two free endpoints, and the normalized nonconstant cosine has supremum \(\sqrt 2\). The R567 real coefficients give \(W>.630\), \(w<1.724,\ |P|<1.52,\ |A|<.515\) and \(\|BJ\|_{\rm op}<3.64\), where \(B\) is the orthonormal covariant Hessian of \(v\) minus the identity. For the last inequality use the maximum absolute row sum of the anchor entries \(3.210,.421,2.061\) and the preceding true raw-entry changes. In material coordinates, differentiating \(W=2v-|\nabla_g v|^2\) gives
\[
 |\nabla_{\tau,\theta}(1/W)|\le 2w\|BJ\|\sqrt{P^2+A^2}/\sqrt W <25.377 .
\]
Hence \(\|uv/W\|_{H^1}\le C(2/.630+25.377)\|u\|_{H^1}\|v\|_{H^1}\); the unrounded bound is \(53.229751\). Apply the true full augmented residual of norm \(<3.725\,10^{-8}\) to this arbitrary angular product. Subtract its two boundary functionals, of combined norm \(<1.2\,10^{-12}\) by the R562 primitive bounds and \(\sqrt{\coth T}\) trace factor. Separate its frozen bulk column as multiplication using \(|\kappa|<2.135727\,10^{-9}\), \(|b|<12.1\). In the reference potential retain its signed residual with absolute cost \(3(1.724)^2(1.885\,10^{-9})/.630^{5/2}\). All residual-potential terms together cost \(<.000006125028\). Adding the original full primitive and cap changes, \(<.000003387+.6(6.692\,10^{-8})\), gives the field block \(<.000027209180\).

For the physical amplitude column leave its anchor residual in the group calculation and separate only the new term \(g(1-6v/W)N\). The jointly integrated remaining annular coefficients divided by 16 cost \(<.000007899\). Set \(a=6(2.213)/.630-1\), so \(|1-6v/W|\le a\) since \(W\le2v\). The bound for \(|\nabla (1-6v/W)|\) is \(b_1=6[1.724\sqrt{1.52^2+.515^2}/.630+2.213(25.377)]\). With \(|g|\le1.235,\ |g'|<22.87\), multiplication of an arbitrary \(H^1\) test costs at most \(1.235a+22.87a+1.235b_1<932.63\). Apply the actual residual and its two cut corrections as above. The frozen term now uses \(12.1|\kappa|\sqrt T(1.235a)\). The resulting annular residual allowance after division by 16 is \(<.000002309881\) with the unrounded coefficients. The north homothety and reference normalization add \(<.000007131+5\,10^{-8}\), hence the complete amplitude column costs \(<.000017389881\). The exterior-column change remains \(<.000000128547\). The Euclidean sum of the three complete operator prices gives the stated bound.
