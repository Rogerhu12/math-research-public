# R530. The complete physical cap graphs in the locked Frobenius variables

**已证明。** At the R516/R511 physical lock and for the R517 annular row, both complete R520 cap responses define the actual R518 boundary lines
$$
 (c_{e,1},c_{e,2})=(u,u+E_eu),\qquad
 (1+|D_x|)^{1/2}E_e(1+|D_x|)^{1/2}\ \hbox{compact on }L^2.
$$
This holds for the natural responses, the R519 raw responses, and the R521 genuinely gripped **designed** responses. In the last case the inner cap metric is selected with its input as in R521. It is not the derivative of an arbitrarily prescribed fixed planted metric. The two caps and the middle use the same actual constant displacement, metric controls, turning circles and R516 labels.

The cap statements use the physical threefold, reflection-even scalar sector of R519–R521. The Fourier propagation still retains both signs and the zero frequency; restriction to the invariant real sector does not delete any intermediate response.

Consequently the complete boundary return has the R518 Fredholm normal form with these physical caps, rather than only with its model boundary lines. Every intermediate angular mode and every finite complementary trace is retained. The proof gives compactness in the required two-halfweight norm, not a numerical Fourier cutoff, a finite Schur inverse or a nonlinear solution.

[Complete cap estimates](R520-complete-raw-and-gripped-cap-reflections-at-the-physical-lock.md) · [True radial comparison](R525-the-whole-radial-impedance-to-airy-comparison.md) · [Whole negative band](R518-the-complete-negative-band-return-at-angular-order-minus-one.md)

## 1. The full cap form before changing angle

Fix one cap. Use its actual curvature angle \(\phi\), of period \(2\pi/3\), the positive boundary density \(a_0\), and the unitary multiplication
\(\mathcal L u=\sqrt{a_0}u\) from \(L^2(a_0\,d\phi)\) to ordinary \(L^2\).
Let
$$
 L_0=-a_0^{-1}\partial_\phi(a_0\partial_\phi),\quad
 H=\mathcal L L_0\mathcal L^{-1}=-\partial_\phi^2+V_0,\quad
 C=(1-\partial_\phi^2)^{1/2}.
$$
Here \(V_0\) is smooth and bounded and \(H\ge0\). Let \(N\) be one plus the index in the full actual Sturm basis, including the constant channel. A finite alteration of its first entries has no effect on compactness. The \(N\)-Sobolev and \(C\)-Sobolev scales are equivalent under \(\mathcal L\): this follows first at even integer orders from the one-dimensional elliptic equation, then by interpolation and duality. All finite Sturm eigenfunctions are smooth.

Write \(k(t)=\kappa_1t+\kappa_2t^2+O(t^3)\), with \(t\) increasing into the positive cap. Put
$$
 \beta=(\kappa_1/q_0^2)^{1/3},\qquad
 \sigma=C_1+\frac{\kappa_2}{5\kappa_1},\qquad
 C_1=\frac3{10}A_1+\frac15D_1.
$$
The complete response in these boundary variables is exactly
$$
 \Lambda_{\rm cap}=D_0+M_{C_1}+K_\Delta+T^{1/2}GT^{1/2}. \tag{1}
$$
The true radial operator is \(D_0=D_0(L_0/q_0^2)\). The positive \(T\) agrees with \(D_0\) above Sturm index 4096 and equals 65536 below that index. It has order \(2/3\); in particular \(T^{1/2}\) has order \(1/3\) in this scale. These assertions also follow directly from the R525 comparison at high index and the finite positive definitions at low index.

R520 supplies the complete, possibly nonsymmetric factorization
$$
 G=R^{1/2}(K_0+K_1)R^{1/2}+G_a,
 \quad R_j=O(j^{-4/3}),\quad K_0,K_1\ \hbox{bounded},
 \quad G_a=G_a^*,\quad
 \|G_aP_J\|\le .64J^{-4/3}. \tag{2}
$$
The norms of \(K_1\) include the raw response and, when used, the genuine grip perturbation. This is an identity for the full response; it is not an inversion of its high compression.

Equation (2) implies
$$
 N^{1/2}GN^{1/2}\quad\hbox{is compact}. \tag{3}
$$
For the first summand, \(N^{1/2}R^{1/2}\) is a compact diagonal operator with entries \(O(j^{-1/6})\). For the angular summand take dyadic Sturm projections \(Q_k\). Self-adjointness and the complete column estimate give
$$
 \|Q_kG_aQ_\ell\|\le C\,2^{-4\max(k,\ell)/3}.
$$
After the two halfweights the norm is at most
\(C2^{(k+\ell)/2-4\max(k,\ell)/3}\).
Its double sum is finite: for \(k\ge\ell\), summing first over \(\ell\le k\) gives \(O(2^{-k/3})\). Thus the weighted series converges in norm from finite-rank operators. The finitely many initial dyadic blocks satisfy the same conclusion by the full row and column estimates. This also verifies that no regularity of a finite complementary row or column has been silently discarded.

We use (3) directly. A further Cayley transform, and its additional full-resolvent term, are unnecessary for the physical Dirichlet-to-Neumann graph.

## 2. The radial and exact-moment corrections in the required spaces

By R525 the diagonal operator
$$
 R_{\rm rad}=D_0-r_A\beta L_0^{1/3}
                         -\frac{\kappa_2}{5\kappa_1}I
$$
satisfies
$$
 N^{1/2}T^{-1/2}R_{\rm rad}T^{-1/2}N^{1/2}
 \quad\hbox{compact}. \tag{4}
$$
Indeed its whole high tail tends to zero with the certified \(O(J^{-1/3})\) price, and its low complement is finite dimensional. This is the actual common radial curvature, with the full far collar included.

The retained first-moment operator is
$$
 K_\Delta=\frac12\{\Delta(L_0/q_0^2),M_{A_1-D_1}\},\qquad
 \Delta(\nu^2)=I_f(\nu^2)-3/10. \tag{5}
$$
The true radial moment satisfies \(\Delta(\nu^2)=O(\nu^{-2/3})\).
One way to see the estimate without replacing the radial curve is the variational comparison with the coefficient \(a(t)=1+zt\), \(z=0,1\): its Langer transformation gives
\(D_z=r_A\kappa_1^{1/3}\nu^{2/3}+3z/10+\kappa_2/(5\kappa_1)+O(\nu^{-2/3})\).
Testing the difference by the actual \(z=0\) minimizer bounds its first variation by \(I_f\), with second variation bounded by
\(\int t^2|Y'|^2\le\int Y^2=O(\nu^{-2/3})\).
This is also the exact-moment argument of the linked R508 trace proof. Smoothness and positivity of the actual \(k\) and \(1+zt\) suffice for this asymptotic estimate; R525 supplies the separate effective whole-tail price for \(z=0\).

Multiplication by the smooth \(A_1-D_1\) is bounded on every Sobolev order needed here. Therefore
$$
 C^{1/6}\mathcal L K_\Delta\mathcal L^{-1}C^{1/6}
 \quad\hbox{is compact}. \tag{6}
$$
For example, in the Sturm scale commute the diagonal \(\Delta\) through \(N^{1/6}\), and conjugate the multiplier by \(N^{1/6}\). The remaining diagonal factor is \(N^{1/3}\Delta=O(N^{-1/3})\). The other half of the anticommutator is treated in the same way. This proves two-sided compactness, not merely a singular-value estimate.

Equations (3) and (4), together with Sobolev scale equivalence, imply the same property for the corresponding raw remainders:
$$
 C^{1/6}\mathcal L
       [R_{\rm rad}+T^{1/2}GT^{1/2}]
       \mathcal L^{-1}C^{1/6}\quad\hbox{compact}. \tag{7}
$$
For the second term factor through (3); the outside factor
\(C^{1/6}\mathcal L T^{1/2}N^{-1/2}\)
and its adjoint are bounded. The first term has the identical factorization through (4).

[Actual moment and common trace](../notes/2026-12-07-e68bc6c3-R508-the-airy-trace-at-the-complete-polar-boundaries.md) · [Moment operator](../notes/2026-12-06-e68bc6c3-R508-effective-first-multiplier-bounds-in-the-complete-positive-caps.md)

## 3. Exact cancellation of the physical order-zero terms

Let \(s=-t\) increase into the negative band at this face. In the curvature-angle optical coordinates put
\(x_c=(3s_e/2)^{2/3}\), where \(s_e\) is inward optical time, and
\(Z=\sqrt{\mathcal A}\,u\). The R508 common-trace calculation gives
$$
 x_c=\beta s+O(s^2),\quad
 \mathcal A(0,\phi)=a_0(\phi)\beta,\quad
 \frac12\partial_s\log\mathcal A(0,\phi)=-\sigma(\phi). \tag{8}
$$
Both signs in (8) come from reversal of the same physical material time. The full two-sided turning chart independently identifies the common displacement and conormal with \(Z,Z_{x_c}\). No independent, unmatched shift is allowed on one side.

The actual cap condition is \(u_s(0)=\Lambda_{\rm cap}u(0)\). Consequently (8) gives the exact boundary graph
$$
 Z_{x_c}(0)=B_c Z(0),\qquad
 B_c=\beta^{-1}\mathcal L(\Lambda_{\rm cap}-M_\sigma)
                                      \mathcal L^{-1}. \tag{9}
$$
Substituting (1) shows that the two terms \(C_1\) and \(\kappa_2/(5\kappa_1)\) cancel pointwise. In particular,
$$
 B_c=r_AH^{1/3}+\mathcal E_c,\qquad
 C^{1/6}\mathcal E_c C^{1/6}\quad\hbox{compact}. \tag{10}
$$
The common two-dimensional potential is not identified with the scalar radial Langer potential. Only the exact face relation (8) and the already complete cap form are used.

[One true chart through each face](../notes/2026-12-07-e68bc6c3-amplitude-two-sided-turning-chart.md)

For completeness the replacement \(H^{1/3}\to|D_\phi|^{2/3}\) has more smoothing than required in (10). Put \(A=1+H\), \(B=1-\partial_\phi^2\). The fractional-power resolvent identity is
$$
 A^{1/3}-B^{1/3}
 =\frac{\sin(\pi/3)}{\pi}
   \int_0^\infty t^{1/3}(A+t)^{-1}V_0(B+t)^{-1}\,dt. \tag{11}
$$
On any of the fixed Sobolev orders used here, each resolvent gains one half derivative with norm at most a constant times \((1+t)^{-3/4}\). This follows spectrally in its own positive elliptic scale and by scale equivalence. Multiplication by \(V_0\) is bounded there. Thus (11) gains one derivative: its norm integral is bounded by
\(C\int_0^\infty t^{1/3}(1+t)^{-3/2}dt<\infty\).
The differences between \(H^{1/3}\) and \((1+H)^{1/3}\), and between \(|D_\phi|^{2/3}\) and \((1-\partial_\phi^2)^{1/3}\), gain \(4/3\) derivatives, with the zero eigenvalues handled as finite smooth terms. It follows that
$$
 B_c=r_A|D_\phi|^{2/3}+\widetilde{\mathcal E}_c,\qquad
 C^{1/6}\widetilde{\mathcal E}_cC^{1/6}\quad\hbox{compact}. \tag{12}
$$

## 4. The actual locked angular label and the exact reference ratio

Let \(x=H_e(\phi)\) be the R516 locked label at this face, \(\Phi=H_e^{-1}\), and \(f=\Phi'>0\). Use
$$
 T_a u=f^a\,u\circ\Phi,\qquad a=1/6,\quad b=5/6.
$$
The actual optical field is
$$
 Y=(3/2)^{1/6}s_e^{1/6}Z.
$$
Thus, if \(Z=Z_0+x_cZ_1+\cdots\), its slow and fast physical coefficients in the curvature angle are
\((3/2)^{1/6}Z_0\) and \((3/2)^{5/6}Z_1\).
They transform by \(T_a,T_b\), without a mixing term. Its complete physical fast/slow graph in the locked label is therefore
$$
 R_{\rm phys}=T_b (3/2)^{2/3}B_c T_a^{-1}. \tag{13}
$$
Here \(r_c=(3/2)^{2/3}r_A\).

The actual inverse labels are smooth, with derivative bounded away from zero. Weighted pullbacks and their inverses are bounded on the Sobolev spaces of orders \(\pm1/6\) needed below. They therefore preserve the compact sandwich in (12).

The remaining principal comparison is exactly the conformal impedance calculation. On a circle of period \(2\pi/3\) one may first use its normalized angle \(3\phi\); the factor \(3^{2/3}\) restores physical frequency. With \(p=2/3\) its conformal multiplier is
$$
 P_p(j)=\frac{\Gamma(|j|+5/6)}{\Gamma(|j|+1/6)}.
$$
The difference \(T_bP_pT_a^{-1}-P_p\) has its cancelled, locally integrable kernel
$$
 \frac{\pi}{\Gamma(-p)\cos(\pi p/2)}
 \left[
 \left(\frac{\sqrt{f(x)f(y)}}
 {2|\sin((\Phi(x)-\Phi(y))/2)|}\right)^{1+p}
 -(2|\sin((x-y)/2)|)^{-1-p}
 \right]
$$
in normalized coordinates. The formula is understood with normalized circle measure. The diagonal cancellation is quadratic, so its first derivative has the integrable bound \(C|x-y|^{-p}\). Schur's estimate gives the complete bounds for one derivative on either side. Interpolation implies that its \(C^{1/2}\)-sandwich is bounded, including the finite constant rows. The \(C^{1/6}\)-sandwich is therefore compact, by factoring an extra \(C^{-1/3}\) on both sides. The gamma ratio differs from \(|j|^{2/3}\) by \(O(|j|^{-4/3})\). Consequently (13) satisfies
$$
 C_x^{1/6}\bigl(R_{\rm phys}-r_c|D_x|^{2/3}\bigr)C_x^{1/6}
 \quad\hbox{compact},\quad C_x=(1-\partial_x^2)^{1/2}. \tag{14}
$$
This pays the whole change of principal angle, rather than transporting only the singular values of an old response.

Let \(\omega=\pi/S>0\), \(\mu=|n|/\omega\), \(n=3j\), and use the exact cosecant reference
$$
 R_*(n)=\omega^{2/3}r_c
          \frac{\Gamma(\mu+5/6)}{\Gamma(\mu+1/6)}. \tag{15}
$$
This is positive also at \(n=0\). Its relative error from \(r_c|n|^{2/3}\) is \(O(|n|^{-2})\) at high frequency. Hence (14) holds with \(R_*\) in place of \(r_c|D_x|^{2/3}\).

[Full conformal kernel](../notes/2026-12-07-e68bc6c3-R515-angular-conformal-impedance-change.md) · [Exact cosecant basis](../notes/2026-12-07-e68bc6c3-R515-complete-optical-cosecant-reference.md)

## 5. Wronskian-one coefficients and the complete closed return

In the Wronskian-one basis \(E_n\) of R518/R523, the physical slow and fast coefficients of the two pure basis columns are respectively
$$
 \sqrt{3/2}\,R_*^{-1/2},\qquad
 \sqrt{3/2}\,R_*^{1/2}. \tag{16}
$$
To check the constants, write the reference solutions as
\((f_a,r_*f_b)/\sqrt{(2/3)\omega r_*}\);
their physical endpoint coefficients are \(\omega^a,\omega^b r_*\) times this common factor. Since \(R_*=\omega^{2/3}r_*\), (16) follows.

The exact actual graph is thus
$$
 c_{e,2}=R_*^{-1/2}R_{\rm phys}R_*^{-1/2}c_{e,1}
        =(I+E_e)c_{e,1},\qquad
 E_e=R_*^{-1/2}(R_{\rm phys}-R_*)R_*^{-1/2}. \tag{17}
$$
The outside operators \(C_x^{1/2}R_*^{-1/2}C_x^{-1/6}\) are bounded diagonal operators. Equations (14)–(17) prove the asserted two-halfweight compactness for each genuine physical endpoint. Low reference definitions in (16), including the finite constant channel, are harmless smooth changes of basis; none is deleted.

Insert both actual graphs into the full R518 propagator. Its zero-order reference connection is diagonal bounded, its full perturbation has a bounded two-halfweight sandwich, and every product of an endpoint error with a propagation perturbation contains an intermediate full \(C_x^{-1}\). These are compact contributions in the required weighted norm. The northern test uses the adjoint of its actual graph in the boundary Wronskian; symmetry of the raw cap map is unnecessary. This gives, after the same bounded row and trace changes,
$$
 I+\operatorname{diag}_{j\ge1}e^{2\pi i(j\alpha+b/j)}
       +D^{-1/2}KD^{-1/2},\qquad D_j=1+j,\quad K\ \hbox{compact}.
$$
With the finite rows and graph domain of R518, the actual closed boundary return is Fredholm of index zero. R515 gives its separated high diagonal. A finite kernel may remain, and the proof gives no size for the exceptional part. The physical adjoint reconstruction and finite metric controls of R526/R527 can now use these actual boundary graphs; their own hypotheses and the distinction between qualitative surjectivity and a usable nonlinear radius remain in force.

The cap-index cutoffs in R520/R525 stay cap-index cutoffs. This result does not turn their smooth finite complementary spaces into a finite Fourier band. A quantitative completion must still control their full finite rows, the middle remainder, the actual phase constraint, and a strong nonlinear zero before certifying the required single fixed-metric family and its geometric thresholds.
