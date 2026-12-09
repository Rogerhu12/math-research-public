# The two signed material inverse reactions of the turning pressures

At the actual R607 lock let B be the R608 material Jacobian on all meridional H¹ coefficients in orders 0 through 354 with its two true natural caps, the original two parameter columns, and both original constraint rows. The real pairing and parameter scalings are those of R608/R611. For the two recorded R623 fields write r_F,r_R for their encoded turning-pressure loads defined below. For w=(w_F,w_R) put r_w=w_F r_F+w_R r_R. The following are bounds for the *signed* quantity <r_w,B^{-1}r_w>/|w|².

| w | Lower | Upper | Lower after the local reference correction | Upper after the local reference correction |
|---|---:|---:|---:|---:|
| (33/64,1) | .00004644540698 | .00008788078360 | .00004644541554 | .00008788079216 |
| (1,-5/8) | .00042054434965 | .01090106606204 | .00042054437965 | .01090106609207 |

Both bounds use the signs of *both* true-ring pressure centers and the transfer between their two separated elements. The positive lower bound on the second ray contributes with a minus sign when the material response is subtracted in the Schur form. The numbers price the indicated encoded components of the load. Smooth volume forcing, the actual pressure and location error, complementary radial loads, nonzero gauge and parameter loads, positive Poisson errors, and the separate physical control and phase border still matter in the actual R623 response.

## Four passive columns on a full meridian

Each source is first specified as a functional on the material P6 coordinates, extended by zero on the derivative-orthogonal radial complement in the R606 decomposition. On an original element use the endpoint linear functions and integrated Legendre functions (P_k-P_{k-2})/(2k-1), 2<=k<=6. The shooting pressure uses e_0=1 and e_j=sqrt(2)cos(3j theta). Testing by cos(3j theta) multiplies its coefficient by 1 at j=0 and by 1/sqrt(2) otherwise. Source `r623_ordered_turn_material_reactions.py::write_source` encloses the latter between adjacent binary rationals squared on either side of 1/2. It evaluates the seven basis functions as exact fractions at the south inner representative 4.67141821484573 and the north inner representative 6.23092033107630, using the declared binary64 inputs. The entire two physical brackets lie strictly in original elements 1216 and 3159 respectively. Their endpoint evaluation is not identified with either outer cut.

The two original continuous-turn artifacts e5f68a866442b081f29af9bfefe2548fc904ca0d1988079b104aeb3b761f4221 and 646b90d740e7c9e0cfdf3b58aec72effe4c71e3b3dade4d0b43d7452d1fd8ce9 already orient south and north in their `ports`. The first two columns contain both pressures of the forward and reverse fields. The third and fourth additionally contain the corresponding signed `weakMomentChange` of the measured local reference correction, whose arithmetic budget is stored in `weakMomentArithmetic`. Each center is the rounded midpoint of the exact row interval. This theorem takes that representable center as datum; all additional row radii remain available in `signed-turn-row-errors.npz`, SHA-256 40ca2de0127ba3864cc4741b531a56dfe693d3ef02b383c91d85935758619c74. The four complete 4119×7×355 weak arrays encoded as one file have SHA-256 5ffa391520c183dbae181be8acd9e03ddddf4582a0723bfd56c91e9d6b503ae3. Their zero outer-cut loads and zero independent border loads have SHA-256 2b59fd24df5dc992fa7dff8f1bd9f9c296db65169e2ae39405e07a2bac61a6ee and 9b1b4ed2dee079a20e6d9d111a8828bb27a90cc048c95dd701dfa52f501ec797. The actual operator retains its natural caps and its four physical coordinates throughout.

Only four charged material segments require new condensation. Use the literal original plus and minus tables, scale 6, all 24 signed mother coefficient banks, the two complete sets of 24 border banks, the original radial penalties and the physical midpoint. The lower side also uses the eight complete witness/interior packets, trace and matched radial data. Within each of the following half-open ranges, the code condenses the left flank, the single charged original element, and the right flank as distinct reusable blocks.

| Ordered scalar problem | South | North |
|---|---|---|
| Lower | [1211,1298) | [3094,3179) |
| Upper | [1196,1281) | [3082,3168) |

The other physical segments use the unchanged stored signed blocks. The three previous *passive source* columns are deleted from those local matrices and four zero columns are appended; every physical coordinate, lower exceptional column, charged endpoint, arithmetic allowance, and interior inertia is retained. In particular a zero passive column has no exterior interpolation term in such a segment. The original interface at node 2032 uses the two true replacement pieces. Run 48250174124 saved the original 104 ZIPs together with their signed NPZ member hashes, including those four interface pieces; its upper and lower ZIP SHA-256 are 78be800954add562458962f961199fb15139ca9774ae280d3999c254a9684d04 and 3e4beff68058051bad2e65ba88b13fd73eafdd9e8fdaba82db0baf07273cdd82. The join checks every consumed old ZIP and member, both new sources' digests, consecutive coverage of all 4119 original elements, and the literal mesh 83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff.

The original backward elimination with both radial ends and the physical four-coordinate border gives signed terminal matrices L of size 16 and H of size 8. The lower scalar block has 50588 negative directions and field charge <1.023584e-12. The upper block has 50585 and field charge <6.065548e-12. These are two full meridional comparisons, including all original continuum comparison costs. The full terminal arithmetic budgets are stored per coordinate, including each of the new passive columns.

## Ordered augmented Schur bound

Use the self-adjoint dilation of the possibly nonsymmetric B in the original R611 pairing. Take the lower scalar comparison with positive sign and subtract the upper scalar comparison after reversing its gauges and its four passive coordinates. The combined terminal order is the two physical parameters, the two constraints, the two genuine exceptional witnesses, four lower passive copies and four upper passive copies. For each contribution subtract its stored port arithmetic from the diagonal irrespective of its orientation. On the four physical positions subtract twice the original charges `physical_budgets()`, including the true north column. On the two witness positions subtract (6/35) times their signed Gram submatrix and (1e-10+1e-16)I. For the true exceptional comparison the row-sum charges are e11+e13 and e33+e13, where

    e11 = (5.73401e-7+1.648946e-8)/35
    e13 = (5.60167e-7+1.601156e-8)/35+1e-16
    e33 = (5.47765e-7+1.557460e-8)/35 .

These are simultaneous lower-form charges. In exact rationals take the symmetric part and eliminate the four physical coordinates, then the two witness coordinates, retaining all eight passive copies together. The first block has one negative direction, the second has none and determinant >1.05945090460630e-13. The full active inertia count is 8773825+50588-50585+1-2=8773827 as required by the original ordered inverse implication. The retained reserve is 4.79154174e-10. Indeed the available active room is the lesser of 1.3e-9-3e-10-fieldChargeLower and 1.003e-7-9e-8-fieldChargeUpper, less 3e-11. After removing the reserve, the R611 continuous shift is .49(room-reserve)-2.253431e-10-4e-15 >1.46657988379335e-11. This verifies the shift rather than transporting a fixed-center finite inverse to new loads.

Write U for minus the resulting exact eight-coordinate Schur matrix. By the signed bordered comparison, U is an upper quadratic form for the passive inverse in the two scalar sectors. For a load v in the four physical passive columns its signed self-reaction therefore lies between -U[(0,v)] and U[(v,0)]. In particular the enclosures in the first table are obtained by applying each form *after* combining the two directions and dividing by |w|². Polarization for an arbitrary ordinary entry i,j takes x=a e_i, y=a^{-1}e_j for each dyadic a=2^k, -8<=k<=8. Its upper bound is U[(x+y,x-y)]/4; using -y and reversing the sign gives the lower bound. The factor 1/4 reflects the two-sided dilation and physical pairing. Taking the strongest bounds from this finite set gives, on the two uncorrected columns, the entrywise enclosing matrix of ordered pairs

    [ [.00038470186651,.00873895429389]    [-.00491808501695,.00037946580554] ]
    [ [-.00491808501695,.00037946580554]    [.00009197130043,.00233282051805] ] .

Here the row is the testing functional and the column supplies the forced inverse. The interval equality for the displayed off-diagonal pair does not impose self-adjointness on B. All sixteen ordered entries involving both corrected columns, the complete correlated quadratic form U in exact rational text, its two source terminal identities and both retained charges are stored in the final JSON. Entrywise interval arithmetic discards part of the positive-ray cancellation.

## Reproduction

Run 48253021863, source ac49d74b6e5010e63b0a02f36d6347fe9291ac12, workflow 7fff89fa1efc71d757ff53964754360e4d3d21a2, uses the immutable original data and the two presaved source residuals. The final artifact 16259793483, ZIP 6b888e4cdb35fd0846e68a7a287fe186e541a06e7fb7cda14891ad1f3e2516b4, contains `encoded-two-turn-ordered-reactions.json`, SHA-256 22aeed09d0d489fcf2ff55dd4347383a4e39bd557e6d35f7f58160489008b028. The upper/lower signed terminal artifacts are 16260896869 (ZIP 96ba2f57a2c8982d7b16b14dbf238bca0aa3793d76fa926ce3321039b04b7b5b) and 16260852145 (ZIP cbb63b1f0801511c3410807b418685c68a41b0eea47e9c5d7f54eca520bc046a).

All seven completed jobs pulled main and checked both rule blobs b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12 against their expected contents. Their actual UTC pull times on 2026-12-09 were

| Job | Time | HEAD |
|---|---|---|
| 148127827740 | 07:33:45.357660027 | 7fff89fa1efc71d757ff53964754360e4d3d21a2 |
| 148127828098 | 07:33:46.686545521 | 7fff89fa1efc71d757ff53964754360e4d3d21a2 |
| 148127828373 | 07:33:44.892423369 | 7fff89fa1efc71d757ff53964754360e4d3d21a2 |
| 148127828424 | 07:33:52.684391817 | 7fff89fa1efc71d757ff53964754360e4d3d21a2 |
| 148134416976 | 07:47:42.471826701 | 020cfcebdc0e850c00f75556e216b2df135c7bb8 |
| 148134417028 | 07:47:40.557341178 | 020cfcebdc0e850c00f75556e216b2df135c7bb8 |
| 148135231431 | 07:49:23.271970837 | a7e8def7cd52d628084fa8ffc27551e24333fc4a |
