# Separate radial controls and harmonic coordinates in the complete physical waist–cap solve

The refined actual waist–cap calculation can use different spaces for the radius and its two harmonic coordinates. Keeping the same 301 radial controls and 16 physical waist controls, but using 1,617 coordinate functions, gives six accepted physical steps. The objective falls from 0.000375210031872 to 0.000197209798998, while the maximum actual metric error stays near 0.149. The final curvature peak is 1.281036934 and the required upper-cap sign still fails. This is a new complete discrete solve at phase 0.025, not a fixed-metric closed family.

## The retained input is unchanged before enrichment

The preceding [corrected actual calculation](R940-corrected-actual-hard-jets-and-fixed-radius-harmonic-enrichment-separate-two-whole-cap-obstacles.md) saved its eighth actual pair in artifact 16019374093. This study restores that pair, rather than the older radius used in the independent harmonic-only diagnostic. Both the radial and coordinate two-jets restore exactly in floating point. The radius base remains the same continuous baseline plus its exact hard-boundary increment. It is not replaced by an arbitrary array of nodal values.

The initial metric, all 139,699 material nodes, the original 2,048-point trigonometric raw waist functions, their fixed marked-chord targets, the 4,096-point actual waist, 720 Runge–Kutta steps, and the 12,288-point common hard interpolation are unchanged. The true six traces remain X, X_v, X_s, X_vv, X_sv, X_ss; their known mixed derivative remains part of the periodic exact lift. The stable initial orthonormal frame still has maximum Gram error 6.662e−16.

Let R denote the original 301 scalar radial functions. Let H contain those same functions and the 388 and 928 previously defined additional harmonic functions, for a total of 1,617. Both coordinates use H. Thus

    r = r_base + R c,
    Z = Z_base + H z(c,theta).

The waist supplies the actual hard two-jets through the full physical belt integration and its four-mark correction. Both bases have zero second trace at the hard boundary.

The first implementation reached the first new solve and stopped because the extracted method used an unqualified name for the dynamically installed physical objective. Run 47726789778 performed zero new optimization steps and zero new belt marches. Its failure and artifact are retained in computations/20261207-separated-harmonic-solver-initial-binding-failure.json. The repaired implementation calls the objective in its original focal module; this preserves the convex-branch extension installed by the constructor. No acceptance or derivative threshold was relaxed.

## The rectangular implicit derivative

Write u=dr in the fixed initial orthonormal frame and a=sqrt(1−|u|²). The coordinate conductivity is

    C(u) = a I + u u^T/a.

With D_H the two derivatives of H, the weak matrix is D_H^T C D_H, including the same diagonal regularizer. The unknown radial derivative has 301 columns, whereas the weak coordinate solve has 1,617 rows. For one coordinate z,

    delta(C dz) = S(u,dz) delta u + C delta(dz_base),

    S = (u·dz/a) I + (u dz^T − dz u^T)/a
        + u u^T (u·dz)/a³.

Consequently the radial right-hand side is −D_H^T S D_R. Replacing D_R by D_H here would give the wrong dimensions and the wrong physical derivative. The derivative of the active diagonal regularizer also acts through D_R. Waist columns add the exact derivatives of both hard scalar and coordinate lifts. All of these columns are included in the real position, tangent, normal, metric and second-fundamental-form Jacobian.

The complete Jacobian is compared with the independent reverse adjoint and with the actual physical objective. Across the six steps, the whole Jacobian/adjoint relative discrepancy is at most 4.232e−8; the separate radial discrepancy is at most 8.336e−8. The independent Runge–Kutta forward/reverse belt comparison is below 2e−9. The exact objective identity is accurate to less than 1e−15. The recorded arrays retain the unrounded values and all checks.

## Actual fields and all accepted steps

| Step | Actual metric peak | Actual curvature peak | Objective | Positive upper B peak |
| --- | ---: | ---: | ---: | ---: |
| restored enriched pair | 0.1490992282 | 1.3071626674 | 0.000375210032 | 0.2184487455 |
| 1 | 0.1493466058 | 1.3175718275 | 0.000303191549 | 0.1891129962 |
| 2 | 0.1494822642 | 1.3226174259 | 0.000258311232 | 0.1775705290 |
| 3 | 0.1494914197 | 1.3158402085 | 0.000227501033 | 0.1829379284 |
| 4 | 0.1491489133 | 1.3031848807 | 0.000209006016 | 0.1892392022 |
| 5 | 0.1488467489 | 1.2896618605 | 0.000199827183 | 0.1959423672 |
| 6 | 0.1485509785 | 1.2810369342 | 0.000197209799 | 0.2024579926 |

Every step takes its complete proposed step. There are no rejected line-search trials. The enriched representation itself reduces the preceding field's metric peak from 0.267912874 to 0.149099228; the six new radius/waist steps then mostly improve the integrated physical residual and the curvature violations. This distinction matters: the maximum metric error has barely changed.

The final maxima on the return, ordinary cap, tilted-cut part, and polar patch are respectively 0.037049871, 0.097920896, 0.148550979 and 0.010512018. Their curvature peaks are 1.173840427, 1.162462049, 1.281036934 and 0.195749289. All those quantities come from the same actual Cartesian map and its derivatives.

Throughout these new steps, the actual belt metric error is below 1.40e−11 and the true hard six-jet error is below 1.82e−10. The four marked chords are preserved to below 7.50e−14. The final belt curvature peak is 1.004026504. The old low-pass diagnostics remain present under an explicitly legacy name; they are not substituted for the true-point hard trace.

The initial new linearized removable fraction is 0.439204792, comprising 0.429143502 from the radius and 0.010061290 from the physical waist. Before the sixth step it is 0.026971605, with 0.015915941 from the radius and 0.011055663 from the waist. The numerical rank is 313 or 314 out of 317, using the documented threshold. These are properties of the current finite representation; they are not an obstruction to a continuous solution.

A finite 63,332-point ball test gives outer, inner and opposed signed deficits −5.370e−8, −0.014574415 and −0.014713323. Those samples do not certify a tube. The actual curvature and metric failures already prevent acceptance as a solution.

## Reproduction and next input

The successful run is 47727446115, job 146328867620, uniquely triggered by d26627433bcfe4f2fb40dc6941e8fda1fc08847f. Source commit 552c157ee2b12519efa56bbcb8205e60b139e7b4 has blob 9d4bc803e796293a2cc46095f1db111b191dba74. The workflow commit is beded03e51fbf78d008feb4b5f2d9921e9cf5ba1. Scientific time was 867.418743292 seconds, with nine physical cap evaluations, seven actual belt evaluations, and one retained belt replay to recover the Runge–Kutta stages used by the new derivative.

Artifact 16021181649 contains 448,865,260 bytes, SHA256 f147446c8f40c6c6897e86df5a445538d9dc44199f9d2f2bd2e48a003dee0f81. It includes the actual accepted waist and cap fields, both coordinate spaces, all coefficients, the final normal equations, independent derivative checks and progress records. The new checkpoint explicitly records that the radial and harmonic spaces differ and stores all added harmonic centers and scales. Feeding it to the older 301-function reconstruction would be incorrect.

The complete machine record is computations/20261207-separate-radial-and-harmonic-joint-newton-summary.json. The actual residual still concentrates in the tilted-cut region. Further work must change or resolve the remaining representation, or use the independently established new whole closed initial geometry; repeating the same six steps cannot establish the README's convergence requirement. The new rolling-crown input also requires its own fixed initial metric and does not inherit the strongcut cap's curvature-sign condition.
