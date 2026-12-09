# A closed C² reconstruction of the actual R618 response with both full polar caps

Take the explicit R607 field and add the actual continuous R618 response, including its prescribed scalar pulse and its physical parameter changes. On each cap take the genuine R484 Dirichlet solution at the new height and metric. A zero-height correction \(L\) in just material elements 0 and 4118 matches the resulting annular field to both entire polar solutions through the second radial derivative. The closed scalar is \(C^2\), including both poles. All 4,119 annular elements retain the R628 real eight-slot bound **\(<.000999135335\)**. The correction has \(\|L\|_{H^1}<2.319465\,10^{-14}\), and the complete raw Gauss functional changes by less than \(3.276450\,10^{-14}\). [Actual material direction](../results/R628-the-complete-material-domain-of-the-actual-phase-bordered-response.md).

| Quantity | South | North |
|---|---:|---:|
| Real slope discrepancy | \(5.919157\,10^{-13}\) | \(2.966051\,10^{-12}\) |
| Real radial acceleration discrepancy | \(8.778410\,10^{-10}\) | \(5.284007\,10^{-9}\) |
| Acceleration discrepancy in the \(1.003^j\) norm | \(2.543511\,10^{-9}\) | \(1.536826\,10^{-8}\) |
| Slope discrepancy in the \(1.01^j\) norm | \(3.468905\,10^{-12}\) | \(1.534624\,10^{-11}\) |
| Width of the correcting interval | \(2^{-13}\) | \(2^{-12}\) |
| Largest real slot in the affected complete element | .000988235587 | .000963516348 |
| \(H^1\) cost of the lift | \(3.174495\,10^{-15}\) | \(2.297638\,10^{-14}\) |
| Upper bound for the weak Jacobi operator along the lift | 5.718298 | 1.187142 |

Both cut heights, both original affine gauges and all metric and scalar parameters are preserved by \(L\). Its support avoids the two root germs and the whole negative band, so it preserves the *current* feet and rotation exactly. The possible rotation change caused by the preceding R618 increment and the distinction between the raw and type-fixed first differentials remain separate. The nonlinear Gauss remainder relative to the original raw tangent, now including \(L\), is below \(1.566414\,10^{-11}\). A vanishing Gauss residual still requires additional control. [Directional nonlinear budget](2026-12-09-e68bc6c3-R628-directional-polar-response.md).

## The full slope discrepancy

Use cap-outward time, \(P=P_{0:354}\), \(Q=1-P\), \(s=w\rho|d_A|\). At R607 the original full cap and the annulus agree. Put \(p\) for the annular slope increment, \(p_1\) for the full first variation of the cap slope, including the true northern homothety. Then \(p=Pp\) and the original natural row gives \(P[M(p-p_1)]=0\) for \(M=-CW^{-3/2}\). Its scalar normalization satisfies \(\|M/M_0-1\|_{1.01}<\epsilon=.003041408\). This is the complete multiplier before taking the finite projection. The height increment has no angular orders above 354. The R484 differentiated oscillatory relation therefore gives
\[
 \|Q\partial_\theta p_1\|_{1.01}/s\le
       B=.0431 U_{1.01}+.00027m+.024533|\gamma|,
\]
where \(m=|\langle h\rangle|/d_A^2\). The last term follows from the full northern scale derivative by setting the scalar input to zero. At weight \(u=1\) or \(1.003\) write \(r=u/1.01\) and \(d_1=3/[2.7(1-r)]\). Positive order in \(Q\) starts at physical frequency 1065. The projected equation and its angular derivative give
\[
 \|p-p_1\|_u/s\le z={r^{355}B\over1065(1-\epsilon)},\qquad
 \|\partial_\theta(p-p_1)\|_u/s\le z_\theta=
       {r^{355}B+d_1\epsilon z\over1-\epsilon}.
\]
The factor \(d_1\) bounds \(\sup_{j\ge1}3j r^j\). It prices the derivative of \(M/M_0\) in the commutator. The first formula also holds with \(r=1\) at weight \(1.01\). Add the actual cap slope Taylor remainder from the two separate shape and mean calculations. In units \(s\) its real bounds are \(8\,10^{-10},2.3\,10^{-8}\) and its \(1.01\) bounds are \(3.8\,10^{-9},1.14\,10^{-7}\). The same chosen actual direction enters every term. [Natural projected pressure and the full exterior derivative](2026-12-08-e68bc6c3-R618-material-cut-pressure-and-hessian.md).

## Recovery of the true acceleration

Let \(p_{\rm cap},q_{\rm cap}\) denote the new physical first and second radial derivatives. The cap equation is \(X=(M_{\rm sh}^2+KW)/C\), \(q_{\rm cap}=u_e p_{\rm cap}+w_{\rm new}^2(1+X)\), where \(u_e\) is the cut clock slope and \(M_{\rm sh}\) the mixed shape entry. Subscripts 1 denote full first variations. At the cut the shape, height and intrinsic metric agree and \(F=0\) at the old field. Consequently comparison of the actual linear annular equation with the linear cap equation leaves only the slope error, its angular derivative, the unknown acceleration difference and the frozen \(\delta\kappa\) column. After dividing the projected radial row by \(M_0w^2\), its multiplier on the derivative difference is \(P(M/M_0)P\). In terms of the norms \(j_M,j_X,j_0\) of \(JM_{\rm sh},JX,J\) divided by \(|M_0|\), a bound on the full linear acceleration difference, divided by \(w^2\), is
\[
 {r^{355}\|q_1/w^2\|_{1.01}+
 (\rho/w)2.12\{(1+\epsilon+j_X+2K_+j_0w_{\max} .085)z+2j_Mz_\theta\}
 +u^{354}\sqrt{709}\,4.0001(2.12)^2|\delta\kappa|/(\rho/w)_{\min}
 \over 1-\epsilon}.
\]
Here \(q_1\) is the first variation of the genuine cap acceleration. The first term retains its exterior Fourier tail. The second follows by differentiating the \(C,M_{\rm sh},W\) expressions in the slope variable with the same height and metric. The last term bounds the entire projected frozen source, in the original parameter units. The two true polar clocks have constant scale on these germs. The bounds \(K_+\) are .999001 and 2.511. In particular the northern cut uses the verified original curvature enclosure.

For clarity the cap calculation of \(q_1\) and the actual higher remainder uses the following exact rules. Expand \(C=(v_{\theta\theta}+u_ep)/w^2-1\), \(M_{\rm sh}=(p_\theta-u_ev_\theta)/w^2\), \(W=2v-(p^2+v_\theta^2)/w^2\), \(K_{\rm new}=e^{-2\gamma}K\). Obtain
\[
 X_1={2M_{\rm sh}M_1+K W_1+W K_1-X C_1\over C},\qquad
 q_1/w^2=u_e p_1/w^2+X_1+2\gamma(1+X).
\]
Write \(Z_R=\Delta Z-Z_1\). Subtract \(C_{\rm new}(X+X_1)\) from \(M_{\rm new}^2+K_{\rm new}W_{\rm new}\). The remaining terms are
\[
 2M_{\rm sh}M_R+(\Delta M)^2+K W_R+W K_R+
 \Delta K\,\Delta W-X C_R-\Delta C\,X_1 .
\]
At both weights the complete inverse costs at most \(\|C^{-1}\|/(1-\|C^{-1}\|\|\Delta C\|)\), with denominator bigger than .99. For \(\partial_\theta p_R\) use \(d_1\|p_R\|_{1.01}\). The near and far limits of the original projected equation, the true cap acceleration, and this full higher remainder give the entries of the first table. All coefficient products here are computed in the indicated Wiener algebra by nonnegative rational arithmetic.

## A lift supported in two physical elements

Use inward distance \(t\) and the two actual signed differences \(b,a\) in slope and acceleration, with the inward sign on \(b\). With \(x=t/\delta\), put
\[
 L=\delta b A(x)+\delta^2 a B(x),\qquad
 A=x(1-x)^3(1+3x),\qquad B=x^2(1-x)^3/2 .
\]
The lift has zero height at the physical cut, assigns its exact first and second derivatives, and vanishes through order two at the other end. Equality of the angular and mixed derivatives follows by differentiating the common boundary functions. The original R478/R484 caps are regular at the poles. For the first and second angular derivatives of \(b\) use costs 113 and 52000 from \(1.01^j\) to the real axis. For \(a\) use 375 and 570000 from \(1.003^j\). Intersect each polynomial derivative's global bound with the convex hull of its Bernstein coefficients after exact rational restriction to each touched cell. The physical metric satisfies \(w(t)\ge w_{\min}(1-2\delta)\). Integrate the two polynomials using the original exact \(L^2\) derivative and value bounds. [Radial polynomial and disjoint lift estimates](../results/R620-a-closed-c2-reconstruction-of-the-complete-five-reference-responses.md).

The calculation tested \(\delta=2^{-k},\,7\le k\le17\), separately on each side, and minimized the verified weak change among the widths preserving the real .001 gate throughout every touched cell. For example at \(k=14\) the southern peak bound was .001045207, and at \(k=13\) the northern bound was .001468939. The selected widths affect only cells 0 and 4118. Along either lift the free annular normal variation and the moving upper endpoint of the true polar primitive cancel exactly at fixed height. The remaining gradient operator costs \(J(\max(|X|,|C|)+|M_{\rm sh}|)\); the value costs \(w^2(2|K|J+3|F|W^{-5/2})\). Apply the larger cellwise coefficient to the actual lift \(H^1\) norms and sum the two disjoint squared costs. The material Hessian slots in radial, mixed and angular order remain below .000998078362, .000999135335 and .000969870949 over the full annulus.

The [rational cut calculation and physical cell reader](r508_physical_material_integral/r628_full_cauchy_response.py) used the R628 real-jet member with SHA256 `1fc79fa774a8a02f9089dff4163fb3554d90ca4c07e95ae16b59415ba3a4325c` and the geometry member `fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec`. Run 48253150768, job 148128254547, produced artifact 16259403301, ZIP SHA256 `908466aa9b96a5ae6a2424150f171c9625bcef5bb8558d922c33051f8beed9bc`. Its actual pull at 2026-12-09 07:34:38.722113595 UTC read the unchanged root and topic instructions at `a68f402735410d7e8e4e714d1bd0d47c03f5f0f1`. The output contains every attempted width, the physical lift table and the complete post-lift maxima. [Execution](https://github.com/Rogerhu12/math-research-public/actions/runs/48253150768).
