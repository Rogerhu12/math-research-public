# The two selected radial columns in the full continuous material equation

Keep the specific closed \(g_*,v_*=v_A+h\) of R628, the actual controls of R632, and write \(\psi=a\chi+e\phi\), \(v_\circ=v_*+\psi\). Here \(A=1.38\,10^{-6}\) and \(B=.99\,10^{-6}\) are the upper bounds on \(|a|\) and \(|e|\). The reference \(g_A,v_A\) is the original R607 rotation lock. On the annulus use normalized angle \(d\theta/(2\pi)\), material \(d\tau\), free traces at both cuts and the continuous unweighted material \(H^1\) norm. Let \(M_g(v)=w^2F_g(v)\), \(N_g(v)=J_g(v)M_g(v)\), \(J=W^{-3/2}\). The area and rotation have precisely the two original R632 values. The following identity gives the **remaining full Gauss equation** at that same field, including every angular order:
\[
 M_{g_*}(v_\circ)=M_{g_*}(v_*)+a\,DM_{g_A}(v_A)[\chi]+e\,DM_{g_A}(v_A)[\phi]+\mathcal E .
 \tag{1}
\]
The last term has norm \(<7.161\,10^{-11}\). Its restriction to tests of angular mean zero at each material time has norm \(<7.376\,10^{-12}\). The two first-order columns in (1) retain their full signed values. Their coefficients can have size \(10^{-6}\); neither one is included in the quoted price for \(\mathcal E\). The cuts, their original Cauchy germs, the regular disks and the two gauges are unchanged by both controls. [R632](../results/R632-simultaneous-rotation-and-area-on-the-closed-material-response.md) · [Original physical response and polar continuation](../results/R628-the-complete-material-domain-of-the-actual-phase-bordered-response.md)

## Every angular mode of the changed raw operator

For \(g=w^2(d\tau^2+d\theta^2)\) put \(u=w'/w,\ k=-u'=Kw^2\). The two diagonal entries of \(\nabla_g^2\psi\) in the orthonormal radial/angular frame are \((\psi''-u\psi')/w^2\) and \(u\psi'/w^2\). Put
\[
  \mathcal Q_g(\psi)=\left({u\psi'^2\over2w^2}\right)'
                         +\tfrac32K\psi'^2,\quad
  \mathcal L_{\psi,n}z=\left({u\psi'\over w^2}z'\right)'
       -n^2{\psi''-u\psi'\over w^2}z+3K\psi'z'.
\]
Indeed \(\mathcal Q_g=w^2\det_g\nabla^2\psi+K\psi'^2\) follows from \(u'=-Kw^2\). The divergence of \(\operatorname{cof}\nabla^2\psi\) is \(-K\nabla\psi\); applying this distributional identity gives \(\mathcal L_\psi=DM_g(v+\psi)-DM_g(v)\), diagonally on each physical harmonic \(n=3j\), independently of \(v\). In particular
\[
 \{M_g(v+\psi)-M_g(v)\}_n
 =\mathcal L_{\psi,n}v_n+\mathbf1_{n=0}(-\psi''-2k\psi+\mathcal Q_g(\psi)).
 \tag{2}
\]
These formulas remain true through every \(C^2\) piece join. They permit arbitrary continuous radial tests and both angular phases. On the entire negative band \(\psi=a\), hence every nonmean unweighted residual and the whole fixed-metric raw scalar Jacobi operator retain their original values at \(v_*,g_*\). The radial row acquires exactly \(-2ka\). On both positive wings the coefficient change is supported on the four derivative intervals. This is a change of the full wing problem, even though the endpoints are unchanged. The original type-fixed characteristic return and the off-shell principal symbol of the raw equation keep the distinction in R626.

## Error in passing the two signed columns to the earlier field and metric

R632's four closed intervals have derivative-support union length \(3.40\), total profile-support length \(5.30\), \(G=\|\nabla_{g_*}\psi\|_\infty<6.153\,10^{-6}\), and \(H=\|\nabla^2_{g_*}\psi\|_\infty<19.32A+59.64B\). The actual annular \(\|h\|_{H^1}<7.481\,10^{-9}\) includes the held pulse and two lifts. Both lifts vanish on the controls. Define
\[
 \mathcal E=\mathcal Q_{g_*}(\psi)+\mathcal L_\psi h+
          (DM_{g_*}(v_A)-DM_{g_A}(v_A))[\psi].
\]
For a unit test, the divergence term of \(\mathcal Q\) costs \(.505G^2\sqrt{3.40}\) since \(|u|<1.01\). The other term is positive on the derivative support, where \(K>0\). Its cost is \(<1.00001(1.587A^2+.557AB+25.7B^2)\) by R632 (7). Indeed the angular average of the unit test has time supremum \(\le\sqrt{\coth L}<1.00001\) on the full material interval of length \(L>11\); the evaluation functional of the interval \(H^1\) with free ends has squared norm \(\cosh t\,\cosh(L-t)/\sinh L\). The bilinear cross with \(h\) costs at most
\[
 (H+3(10.001)(2.4)G)(7.481\,10^{-9})<3.956\,10^{-12}
\]
by the divergence form of \(\mathcal L\).

For the metric comparison use \(\gamma=\log(w_*/w_A)\), \(z=2.447\,10^{-12}, b=9.2\,10^{-11}\), and the R632 derivative and curvature bounds. In the two identified orthonormal frames, on the derivative support one has \(w_A>.19\) (the 96 closed R539 rows there have \(w_b^{-1}\le5.05217\) before the \(10^{-6}\) enlargement). The cofactor change of \(\nabla^2v_A-I\) costs at most
\[
 C_g=(e^{2z}-1)14.75+3e^{2z}(b/.19)1.69 .
\]
In two dimensions the cofactor is linear and preserves the symmetric operator norm. The conformal Hessian law supplies the three first-derivative terms above. On the annulus the curvature change is bounded by
\[
 K_g=e^{2z}(2502(1.85154\,10^{-12})+1.349704\,10^{-8}/1.58^2)
                 +(e^{2z}-1)10.001 .
\]
There is no \(1/w\) loss on the plateau in the last scalar term: \(-2(k_*-k_A)\psi=2\gamma''\psi\), and one weak integration by parts suffices. Using \(\nabla_{\rm mat}=(\partial_\tau,\partial_\theta)\), the exact other slots of the column are \(-\operatorname{cof}(\nabla^2v_A-I)\nabla_{\rm mat}\psi\) on \(\nabla_{\rm mat}q\) and \(3K\nabla_{\rm mat}v_A\cdot\nabla_{\rm mat}\psi\) on \(q\). The resulting metric change costs
\[
 C_g(2.4)G\sqrt{3.40}
 +3 K_g (2.4)^2(1.691)G\sqrt{3.40}
 +2b\{(A+B)\sqrt{5.30}+2.4G\sqrt{3.40}\}<3.420\,10^{-12}.
\]
Adding the unrounded four prices gives (1). For tests of angular mean zero the complete radial \(\mathcal Q\) term vanishes. Both disk contributions to (1) vanish identically, since both profiles and their derivatives vanish on a neighborhood of each cut.

## Original normalized signed rows, including the true weight

Write \(J_A,J_*,J_\circ\) at the three actual fields. For the two original radial columns with zero metric direction the entire raw minus type-fixed first variation is zero: the angular slot has \(\psi_\theta=0\), and both metric slots have \(\gamma=0\). The variations vanish at both cuts, so their endpoint loads and affine gauge rows vanish, and their type-fixed phase rows are respectively \(\ell_A(1)\) and zero since \((\chi,\phi)=(1,0)\) on the whole propagation interval. In the original cycle units \(-.484447<\ell_A(1)<-.4665974\) by the [full R623 physical phase observation](2026-12-09-e68bc6c3-R623-original-probe-actions-and-two-measured-positive-energies.md). A later use of the augmented inverse has to carry this phase coordinate too. Thus if \(A_{\rm typ}\) denotes the original R618 normalized body Jacobian, the physical combination satisfies the exact equality
\[
 J_A DM_{g_A}(v_A)[\psi]=A_{\rm typ}\psi+N_A\,c_\psi,\qquad
 c_\psi={3(\psi-\nabla_{g_A}v_A\cdot\nabla_{g_A}\psi)\over W_A}.       \tag{3}
\]
The last term retains the off-shell differentiated density and the original raw residual. The scalar coefficient of the frozen multiplier has zero derivative in both directions. Equation (3) evaluates the two signed columns by applying the original operator to the two explicit functions, with arbitrary continuous radial tests and the actual angular bank and its certified tails. A response to those columns is a separate solve. A radial input has many output harmonics because the reference coefficients depend on angle. [Signed normalization and exact raw/type difference](2026-12-09-e68bc6c3-R628-actual-raw-to-type-linear-response.md)

For any full material test \(q\), testing the new normalized density against \(J_AJ_\circ^{-1}q\) gives exactly
\[
   N_\circ[(J_A/J_\circ)q]=N_*[(J_A/J_*)q]+(A_{\rm typ}\psi)[q]
                             +N_A[c_\psi q]+\mathcal E[J_A q].          \tag{4}
\]
In particular a finite input list of old tests on the right has the indicated exact new test list, including all their angular orders. If the original \(N_*\) tests themselves are to be preserved, use \(q_{\rm new}=J_*q/J_\circ\) in the left side of the normalized form of (1) and test its two columns and remainder against \(J_*q\). This change is the identity at the original cuts. No angular projection is silently moved through a multiplier.

Here are coarse uniform conversions for these formulas. R608 has \(W_A>.612,\ \|\nabla^2v_A-I\|<13.75,\ |\nabla v_A|<1.69\); thus \(|\nabla_{\rm mat}W_A|\le2(2.4)(13.75)(1.69)\) and multiplication by \(J_A\) on material \(H^1\) costs \(<574\). On the transitions \(|\nabla_{g_A}\psi|\le1.00001G,\ |\nabla_{g_A}^2\psi|\le1.00001 H+4\,10^{-14}\) by the same conformal Hessian law. Product differentiation as in (3) yields \(\|c_\psi\|_\infty+\|\nabla_{\rm mat}c_\psi\|_\infty<.0144\). The R631 true residual measurement gives \(\|N_Ac_\psi\|_{H^1{}'}<1.757\,10^{-17}\). Accordingly (4) has a directly normalized full remainder \(<4.12\,10^{-8}\) after its true two first-order columns, or one can use \(\mathcal E\) in the sharper unweighted norm of (1).

For \(R=J_*/J_\circ=(W_\circ/W_*)^{3/2}\), one has \(\|R-1\|_{H^1\to H^1}<.0151\) as a multiplication operator. Indeed \(W_*>.60\) by \(W_A>.612\), R628's \(\|h\|_\infty<.001,\ |\nabla h|<.00001220\) and the log-radius bound. Use \(|\nabla v_*|<1.70,\ \|\nabla^2 v_*-I\|<13.8\). Then for \(\delta=W_\circ-W_*\),
\[
 |\delta|\le x=2(A+B)+2(1.70)G+G^2,\quad
 |\nabla_{\rm mat}\delta|\le y=2.4[2G+2(14.8G+(1.70+G)H)] .
\]
The material gradient of \(W_*\) costs \(t=2(2.4)(13.8)(1.70)\). With \(d=x/.60\), the sum of the multiplier supremum and gradient costs for \(R-1\) is bounded by \(\frac32\sqrt{1+d}[d+y/.60+tx/.60^2]<.0151\). The [directed integer verifier](2026-12-09-e68bc6c3-R632-the-two-signed-columns-in-the-continuous-material-equation.mjs) checks the two raw prices, normalized remainder, small residual column and the multiplication bound without a new PDE solve. The reciprocal acts on the same space by the convergent inverse series. Since the forcing of R632 is confined to the two receiving collars it is unchanged by this last weight change. For a norm price at other \(a,e\) in a forced or variable-field neighborhood substitute their actual bounds into the expressions above. None of the signed linear columns, the full normalized original source, or the change of the positive-wing response has been priced as a small nonlinear remainder.