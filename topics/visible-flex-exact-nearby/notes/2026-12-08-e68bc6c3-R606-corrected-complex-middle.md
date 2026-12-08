# Provenance audit and an independent complex first-gradient enclosure

The earlier audit statement in commit 658de113 that the inputs 1.514 and .515 had only real-angle support is **withdrawn**. Tracing the original complete Fourier certificate resolves the missing dependency: those old inputs have a genuine complex enclosure on a wider domain. The original R603/R605 complex middle estimates and their previous numerical consumers therefore retain their validity. The new 1.520/.531 calculation is an independent, slightly larger valid price, not a repair of an invalid field or of the original R592 arrays.

The original [N64 receipt](2026-12-06-e68bc6c3-R487-low-schur-balanced-n64-receipt.json), key `type.type.strip`, has tag .045 and bounds `absVtW=1.5097268074643144`, `absVaW=.5109116148988367`. Its [actual producer](2026-12-06-e68bc6c3-R487-low-schur-balanced-c4-strip.mjs) prices the complete Fourier rows with weights exp(.045 j), rather than just their real evaluations. The [signed N64-to-N96 and actual-metric transfer](2026-12-06-e68bc6c3-R487-low-schur-paired-transfer.md) covers the whole annulus; physical X=3 theta width .017 embeds in this Mobius strip. Even its earlier, larger difference prices give actual-background bounds below 1.510108 and .511568 after the metric factor. R595 section 2, equations (7)--(10), separately prices the physical P46 and explicit control terms on theta width .005, giving 1.512 and .513. The R596 common-anchor inclusion preserves that box on the negative band; its high Cauchy lift is zero there and near both turns. Consequently 1.514/.515 suffice for the former middle consumers at X=.0027.

The next section gives a separate enclosure from the real frame, vertical differential identities and the complete complex cofactor tube. It remains useful without replacing the stronger original provenance. The metadata string calling the new artifact a 'correction' records the provisional audit interpretation; it does not change any numerical input or price. This paragraph supplies its corrected interpretation.

## An independently paid complex enclosure

Put \(P=v_\tau/w,\ A=v_\theta/w\). The [actual frame comparison](2026-12-08-e68bc6c3-R590-interior-graph-impulse.md) and its R596 common-anchor inclusion give real bounds
\[
 |P|<1.515,\quad |A|<.515,\quad |C|<7.526,\quad
 w<1.726,\quad |u|<.401 .
\]
The [complete material jet prices](2026-12-08-e68bc6c3-R590-complete-material-jet-prices.mjs) give \(|\gamma|<4.292012\,10^{-12}, |\gamma'|<8.572\,10^{-10}\). At the actual metric the original Möbius part of \(M\) differs from its old value by less than \(5.1\,10^{-10}\), using
\( \widehat M_b=e^{-2\gamma}(M_b-\gamma' a_b/w_b^2)\).
Its real norm is below 1.141000001; the remaining physical degree-46 part is below .000025001. The high Cauchy lift vanishes on the whole negative band.

The original Möbius degree is at most 98 for the required linear derivatives; the remaining part uses its own physical degree 46. The existing inverse-Möbius bound and Bernstein inequality therefore give \(|M|<2.569\) at \(|\Im X|\le.0027\). This does not pretend that the physical P46 correction is a finite Möbius polynomial. The already proved positive half-plane for \(-C\) on \(X=.07158\) gives
\[
 |C|\le7.526\,\frac{.07158+.0027}{.07158-.0027}<8.116018 .
\]

For the two gradients use the exact vertical identities
\[
 P_\theta=wM+uA,\qquad A_\theta=w(C+1)-uP .
\]
Start with the separately safe coarse complex bounds \(3.42,1.17\), then integrate on vertical physical-\(\theta\) distance at most .0009. This gives
\[
 |A|<.515+.0009[1.726(8.116018+1)+.401(3.42)]
 <.530396,
\]
\[
 |P|<1.515+.0009[1.726(2.569)+.401(.530396)]
 <1.519183 .
\]
The independent consumer uses the strictly larger **1.520 and .531**. The already stored physical complex quantities \(Q,1/Q,W,C,H,c\) retain their independent R592 validity.

[Independent consumer](r508_physical_material_integral/r606_corrected_complex_middle.py) checks the complete original algorithm's SHA256, replaces only these two physical input bounds, and consumes the same 2949 curvature-indexed rows. It writes a new artifact with its new inputs and provenance. This is a new price for the larger independent enclosure, not a new observation of the original scalar field.

## Independent domain of the narrow trial

The [actual narrow-trial first-jet calculation](2026-12-08-e68bc6c3-R606-complex-narrow-feet.md) already used 3.42 and 1.17. Its full partial physical displacement satisfies \(d_\theta<3.174918\,10^{-11}\) whenever the trajectory stays in the declared reference strip \(R=.00067\). This closes that domain independently of the middle displacement integral.

Indeed the wider base chart \(R_b=.0024\) has \(|G_{N,\theta}|<6.894548(5.224934)\). Before a first exit, the exact partial first-jet identity bounds the displacement by \(d_\theta\). A straight comparison segment stays in the wider base chart by the same first-exit argument applied to that segment. Hence throughout the trajectory
\[
 |\Im Z|<.00059+6.894548(5.224934)(3.174918\,10^{-11})
 <.000590001144<.00067 .
\]
This contradiction prevents exit. No old \(D=5\,10^{-7}\) hypothesis is needed for that calculation or for its exact endpoint-label cancellation. Its small residual still excludes the unknown low increment, moving metric and final control.


## Completed independent consumption

Run48050992396/job147424351394, artifact16163492127, consumed all 2949 original middle rows with 1.520/.531. The complete original two-root prices are unchanged. Including them, valid upward-rounded whole coefficients are
\[
 A<(141.044364,\ 9960.969280,\ .878730475)
\]
and
\[
 A_{ij}<
 \begin{pmatrix}
 1054.817190&50802.138594&4.144952\\
 50802.138594&647733675.460&12613.399609\\
 4.144952&12613.399609&222.318431
 \end{pmatrix}.
\]
All scalar/eta/xi directions and their mixed entries remain. The existing common-domain response formulas apply with these larger coefficients. The original smaller coefficients also remain admitted by the full Fourier provenance above. The new row JSON has SHA256 a0b5ce602b8a52a4114329f7dc5c905b341a3d7c236a235a1b214b2f9e8aaf88; the archive SHA256 is246d4315d951c9cf1d364fa1e2bb7fa57c2c37e59bc4823a5571af4cdebcbf6c.
