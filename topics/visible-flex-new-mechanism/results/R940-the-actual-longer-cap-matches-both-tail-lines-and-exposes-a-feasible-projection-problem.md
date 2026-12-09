# R940 — The actual longer cap matches both numerical tail lines and exposes a feasible projection problem

The new [compact physical installation](R940-a-new-compact-physical-filter-permits-a-genuinely-longer-active-cap-platform.md) permits an actual regular cap with active interval[.435593333333...,.882406666667...] and cut1.285. Run **48377886867 / J148567503908** constructed this new cap with25 genuine profile coefficients. The original rising ramp is retained and the falling ramp is translated outward by.30. No previous short-cap kernel or continuous geometry certificate is inherited.

## Actual input and accepted profiles

The working physical limits were nu in[.45,.9999], meridian curvature2.488 and whole height2.778. Height was independently evaluated by4128 physical Gauss points and by adaptive quadrature split at every actual normal-slope critical point. The modal residual compares the complete vertical and horizontal-radial field components after shooting from both ends to the interior. Its three directional derivative checks agreed with centered differences to relative error below6.40e−10.

Three new cosine-valley seeds, of depths.20,.27,.33, were actually constructed and evaluated. Their heights were2.186270791,2.040466648 and1.948187880. The first optimizer proposal exceeded the height budget and only its half step was accepted. The other two proposals were physically feasible and accepted at full step. The depth.27 successor supplied the more accurate pair of true boundary residuals, and the retained continuation refined that actual profile.

Two subsequent whole shooting steps at2048 and4096 panels and one constrained true-ODE correction were accepted. The final coefficients are:

    [-12.324775525214946, 11.945005169968333, 8.420827414145776,
      .7931797451332967, -11.117584976997813, 2.280776662091636,
      2.67212583990955, 2.3122103018544364, -.11289433129473989,
      1.835408775837173, 1.7128969139629928, 1.5853560130112174,
      1.6624227646745295, .3196676618339387, -.7041670380515856,
      .373927874375432, -.14489300107050865, .3978654426284796,
     -.36812907747190315, .3863686535434506, -.40619546080950775,
      .44389097972835867, .08269401034313635, .09662244131195452,
      .09580571948798411]

The source still uses the original .005 control scale, now over the longer interval. These numbers therefore specify one actual new physical profile.

## Independent result and complete cap-field price

| Quantity | Actual numerical result |
| --- | ---: |
| Interior world-field matching residual, j=2 |4.01346e−14 |
| Interior world-field matching residual, j=3 |1.29675e−13 |
| Matching Jacobian singular values |.830017167375, .0148489566137 |
| Cap height plus directed whole-tail charge.003034 |2.73661075599425 |
| Independent sampled meridian curvature |2.48800091949585 |
| Maximum normal slope |.999337149557029 |
| Minimum normal slope in the platform |.783869984940333 |
| Independent sampled parallel curvature |2.28683881555784 |

These residuals use the old192-grid numerical targets4.2322500241698116 and10.56024963720697. The new directed tail computation48377610098 supplies centers4.232250024186470496985 and10.560249637998554701765; their differences must be included in any true root. No interval root is claimed.

| Full cap quantity | j=2 | j=3 |
| --- | ---: | ---: |
| Cut height / maximum full vector field |−.564458572545 |−.233089073474 |
| Radius of sampled maximum full field |.625401731771 |.464228221029 |
| Whole-cap maximum relative to cut height |about1.772 |about4.291 |
| Maximum sampled meridian-arclength first derivative / full field maximum |2.07283390165 |3.91957493670 |
| Maximum sampled angular first derivative / full field maximum |2.46025205791 |5.77425631257 |

The larger interior response is actual but is still far below the finite-amplitude amplification needed by the thin physical tail. The native output includes both complete radial fields and all final geometry samples.

## What the two localization proposals do and do not show

The two following SLSQP localization proposals were retained in full. They reached their iteration limits. Their actual heights were2.778043942112 and2.778051842236, respectively, only4.40e−5 and5.19e−5 above the working height bound. Their actual maximum slopes were below.9999. Neither whole proposal was accepted. None of the25 straight backtracking fractions for each proposal improved the actual objective with its matching penalty, so the retained final profile is the matched one above.

This failure concerns the tested straight segments. It does not show that a nearby physically feasible kernel profile fails to exist. An interpolation between two matched profiles generally leaves the kernel manifold. The next continuation must project both the true matching equation and the true height constraint before evaluating an interior-amplitude improvement.

A single nonradial disk with one radial metric is sufficient for the already registered common-phase construction with a fixed nonaxisymmetric complementary cap. Independent relative phases of two Fourier modes are not required. The next actual continuation can consequently retain the j=2 equation and release the unnecessary j=3 equality. That change is not an assertion that a large-amplitude nonlinear solution follows from the resulting single kernel.

## Reproduction

- Run/job: **48377886867 /148567503908**.
- Trigger: **a36f2e2ddbb0f8832afa2310c3b1472ac937cd11**.
- Source r940_build_and_match_a_genuinely_longer_regular_cap_platform_and_price_its_interior_fields.py, blob **1e6984829d6a46d05e09bdd67040c9e498bb1935**.
- Configuration20261209-genuinely-longer-cap-platform-with-the-actual-compact-morse-filter.json, blob **ff925d6d8c85955c827015dd3791e0d957e6b83d**.
- Artifact **16324271248**,1235462 bytes, SHA256 **5ddd7eb0be82e1fd0a5b78e86ee8b2b7dc5900073ea421c133f35bd972f35acf**.
- Report SHA256 **185a932ce7f235354f005d18d802df8b1c577b99e4c3ecb5935451ba1df57ac9**.
- Configuration SHA256 **15f6b2e0b87b0dab806f616569a0368288545334271474b8487c3db101d4f2f3**.
- Complete826-evaluation history SHA256 **e5c4325516cb14e1597b7984f54c3e71d185c0392b869e3195d6b02c73311b5e**.
- Full-cap field array SHA256 **17accb3c049bca3482b3edf155f89726df2872439a42008c3e672543c2584ab0**,954747 bytes.
- Scientific time925.055743162 seconds.

The exact source dependencies and README pins are in the native receipt. Generated arrays remain in that artifact. The new cap's continuous geometry, the true interval root, the actual finite nonlinear disk and the full common-metric closed family remain open.
