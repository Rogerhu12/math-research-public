# A full initial tube certificate for the signed inverse materials

[The certifying program](../scripts/r938_rigorous_normal_tube_on_the_actual_inverse_materials.py) accepts a fixed measured inverse material and, optionally, the frozen controls from the [signed continuation](../scripts/r938_signed_first_preserving_fifth_on_three_returned_inverse_materials.py). Its output `passed=true` proves, for the exact input numbers reported there, the stated initial diameter upper bound \(D_*\), principal-curvature upper bound \(B_*\), and \(\operatorname{reach}(F_0)\ge1/B_*\). When its two rational margin tests also pass, this proves the initial tube exceeds \(0.1D\) and the earlier planar terminal-waist displacement bound exceeds \(0.3D\) **if that marked terminal waist can be reached**. This conditional verification procedure gives no assertion of a pass for a computation that has not been performed.

## Two real columns suffice for the height and the full tube

In the [inverse construction](R938-a-functional-inverse-construction-of-closed-inputs-with-an-exact-waist-mode.md) take the true canonical equation \(Y''=qY\), \(Y(0)=1,\ Y'(0)=0\). The second column \(U''=qU,\ U(0)=0,\ U'(0)=1\) has Wronskian \(YU'-Y'U=1\). Consequently \((U/Y)'=1/Y^2\); once \(Y>0\) is certified, the actual upper meridian is
\[
 p=1/Y,\qquad z=h+\chi U/Y .
\]
Here \(d=\chi^2=Y_e^2-Y_e'^2>0\) on entering the constant \(q=1\) tail. Positivity of \(Y_e\) and \(d\) gives two positive exponential coefficients on the tail. The true pole height is \(z_e+(1-Y'_e/Y_e)/\chi\). On the round latitude portion \(p^2+z^2\) is affine in the cosine of its polar angle; its maximum is attained at the seam or the pole irrespective of the sign of the sphere-centre height. On the core the two squared principal curvatures are exactly
\[
 k_{\rm circ}^2=\frac{dY^2}{d+Y'^2},\qquad
 k_{\rm mer}^2=\frac{d q^2Y^6}{(d+Y'^2)^3}.
\]
Thus bounds covering every canonical core interval, the pole, and the cylinder give \(D\le D_*\), since the reflected full surface is centrally symmetric. The signed normal injection theorem in the linked construction gives the bound \(1/B_*\) for the true reach, including normals from different latitudes and opposite caps.

## An exact first-preserving physical change

With \(w\) the archived inverse shape and \(A=\exp(-2\int w)>0\), take any \(C^2\) function \(f\) compactly supported in the core and set \(\widetilde A=A\exp(f)\). The modified potential is
\[
 \widetilde q =q-w f'+(f''+f'^2)/4,\qquad
 \widetilde A''=4\widetilde q\,\widetilde A .
\]
The true waist and regular polar first traces are preserved. When changing an input with a potentially nodal first field \(a\), use \(f=a^2\phi\) for compactly supported sufficiently smooth \(\phi\). The quotient formula extends through all its nodes: \(4(\widetilde q-q)=(6a'^2+8qa^2)\phi+6aa'\phi'+a^2\phi''+a^2(2a'\phi+a\phi')^2\). These differential identities do not supply geometry at a different parameter; each altered \(Y,U,d\) is propagated independently.

The program uses a quintic smoothstep for each original piece of \(w\) and signed bumps \(64x^3(1-x)^3\) or \(64(2x-1)x^3(1-x)^3\), set to zero outside their respective supports. They are \(C^2\) across their endpoints. Consequently \(\widetilde q\) is continuous and polynomial on a fixed finite partition. Stored numerical row and control values are read as exact binary64 rationals. The original mathematical cylinder half-width is the exact decimal \(.1175\); each explicitly shortened case uses the exact decimal \(.005\). The smooth regular sphere and positive moment formulas in the linked inverse result therefore apply to each certified positive material.

## Why the interval flow encloses every point

The interval endpoints are signed integers in units of \(2^{-112}\). Integer division and integer square roots round both interval endpoints outward; fractions defining input widths and breakpoints are exact. Each physical partition piece is split before polynomial composition, so one closed cell never uses a polynomial from the wrong side of a junction. On a cell of width \(h\), in relative coordinate \(r\in[0,1]\) the two first-order equations are \(Y_r=hV,\ V_r=hq(r)Y\). For either unit input column write the Taylor coefficients \(Y_i,V_i\). Then
\[
 Y_{i+1}=\frac{h V_i}{i+1},\qquad
 V_{i+1}=\frac h{i+1}\sum_{j=0}^i q_jY_{i-j}.
\]
Carry both through \(N=12\). The differential residual of these exact degree-\(N\) truncations vanishes through degree \(N-1\). A uniform upper bound \(\rho\) for its remaining infinity norm is the larger of \(|hV_N|\) and the sum of the absolute values of the remaining coefficients of \(hq(r)\sum_{i=0}^N Y_i r^i\). If \(L=h\max(1,\sup|q|)<1/2\), Grönwall bounds the local solution error for every \(r\in[0,1]\) by \(\rho e^{L}\le \rho/(1-L)\). All nodes and coefficient bounds are enclosed by the described integer arithmetic; larger cells are split. Multiplying the two enclosed real column matrices by the incoming interval state encloses both the next endpoint and the whole-cell range. The enclosure of \(\chi\) is computed at the actual end of the core before testing the geometric expressions on stored whole-cell ranges.

A proposed \(D_*\) is obtained from the archived sample estimate only to nominate a test. The actual checks are interval inequalities for the whole squared radius and both whole squared curvatures, along with the signed \(Y>0\), \(d>0\), belt and polar tests. A whole-cell overlap triggers a local split and a fresh flow enclosure. Failure of any check to separate the bounds records a failed certificate. A successful return has no unvisited unresolved cell. The final diameter and tube conclusions follow only from the interval checks. The finite isometric motion, all-time reach, and marked and image displacements of such a motion are separate conditions.

## Shortening the true straight belt

Consider two identical caps attached by a planar circular cylinder of physical half-width \(h_0>0\). For a chosen \(0<h\le h_0\), translate each upper cap downward by \(\delta=h_0-h\), reflect it to the opposite side, and insert the new cylinder of half-width \(h\). This is a different fixed initial metric on the closed material. Its cap metric, all cap curvature columns, and its meridional shape integrals \(I_3,I_5\) for the symmetric planar-waist germ stay unchanged. Indeed each planar waist curve times a vertical interval gives the identical angular second form and zero mixed form at either cap attachment for every width. The nonplanar/torsional boundary problem has explicit width-dependent mixed transfer and is outside this assertion. Shortening changes the normalization \(D\) and can also change distances between the caps of a moving embedding.

If \(p\le P\) on the old upper cap and \(p^2+z^2\le R^2\) everywhere there, the translated cap obeys the rigorous envelope
\[
 p^2+(z-\delta)^2 \le \min\big\{P^2+(z-\delta)^2,\ R^2-2\delta z+\delta^2\big\},
 \qquad h_0\le z\le z_{\rm pole}.
\]
The first polynomial is nondecreasing on this interval and the second nonincreasing. When \(R\ge P\) their crossing is \(z_c=\sqrt{R^2-P^2}\). Clamping \(z_c\) to the interval gives the maximum of the displayed minimum. When \(R<P\) the second polynomial is always smaller and the maximum is its value at \(h_0\). In particular \(z_c\) need not bound the height of the surface. A valid geometric cylinder bound \(P\) can be obtained from a true lower bound on core \(Y\) and the sphere radius \(1/\chi\). For the archived numerical rows the program uses the sampled \(R,P\) only to nominate a diameter threshold. It then checks the complete translated core, belt and spherical tail by the same independent all-point interval test.

For the initial normal tube, on every new nonpole meridian the signed parallel at offset \(b\) is \((p+b\sigma,z-bp_t)\), oriented from the bottom to the top. For \(|b|<1/B_*\) its radius is positive and its height derivative is \(\sigma(1+b\kappa_{\rm mer})>0\), including along the new cylinder. At fixed height its radius has derivative \(1/\sigma>0\) with respect to \(b\). The offsets available at that height form one interval, because the two pole heights are affine in \(b\). Therefore the whole signed normal map stays injective through the new cylinder and across opposing caps; the two pole offsets are covered by the strictly ordered axis endpoints. This supplies a full initial reach bound on the shortened surface. It imposes no claim on the later separation of the caps.
