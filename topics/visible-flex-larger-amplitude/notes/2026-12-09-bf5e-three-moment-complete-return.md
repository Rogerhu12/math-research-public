# BF5E three actual waist moments: complete original return

This changes physical input; it is not a precision refinement of BF5E, the old199e gap direction, or sister R9036. No new valid shoulder, cap, closed surface or common-g movie resulted.

## Exact proposed change and original budget

For the actual convex waist, with material coordinate xi and fixed length density J, set phi=xi-sum_k (NJ)_k sin(2k xi)/(2k), with the constant coefficient chosen so integral NJ=-2pi. The actual normal-angle support coefficient is
c_m=4/[pi(1-m²)] integral_0^(pi/2) J cos(m phi) dxi, m=2,4,6.
This requires J>0,-NJ>0 and a monotone quarter-turn. The proposed target (.30,-.04,3/350) has normal-angle radius rho=.4+.6 F_3(2theta-pi)>=.4 and perimeter2pi; those are planar target facts only.

Pure complete sources db47701b5535e31120865e80c755690b40ae3fe8, then SVD/reuse correction c408ab9c2d1cd53db1f8dc06b6c1223de2939a91. Frozen original code ada3ae3181ad6d49a66c7fdd1e6c43969816d715; workflow .github/workflows/larger-6b811939-bf5e-three-moments.yml. Three fractions .10,.35,.75 each requested both full original nonlinear shoulder and full cap. Shoulder:K48, nominal290 Lobatto6 cells,1024 rays,sub6, independent analytic terminal jets. Cap:1024-node224-mode Cauchy step.000035 to.2566; all626 quintic cells,96 modes,512 collocation angles; both real Dirichlet changes extended throughout the cap before two slopes1/0 x1 step; then24 Newton steps and original8 full-Newton steps if needed. These later budgets were not reached, because each input already violated its initial real-branch guard.

All42 original common cap/shoulder row groups are retained in the direction solve. The fresh actual BF5E128-column response replaces all97 original endpoint rows and supplies the three actual moment rows. The other spatial tangent is the identified earlier BF82 tangent and current BF5E rhs; this selects input only and does not certify nonlinear compatibility.

Input whole-file SHA256: original shoulder 6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac; cap47297f5f5c5a04616143ed35e617bf4c2ebf9f1998099cd7abe4f69381bf157a; paid model65b7481a0cfafd5f13fed87e3c89cb1059ac4ae4a2ef215ea611233b0e8748ab; current modeldaf717cd1ded9b3f35001861143f95941f8bc7243f4d790222794ab6adf49077. Native sources check these before use.

## All native attempts

Run48280488527/job148221426989 failed GitHub raw-source fetch403 before scientific work. Its actual main pull readfc640b1e9a2161f6c3554ef7c22c44b1fde3be78 at2026-12-09T10:22:54Z; all three README identities were unchanged.

Run48280980832/job148223160629 completed the full fresh response, then the normal-equation equality guard failed before any actual side. Actual pull read35b1d1977ddc3905e54ab7df8705866b951c3333 at10:25:48Z, unchanged rules. The complete response was retained as native artifact16272321802, ZIP65960B SHA256 ad0ec2f0b92cc5d9a9c0d60114bb8548014c1fee13cd097406ee92676cc7512d. It was reused without recomputation.

Run48281543059/job148225146095 used SVD without squaring the constraint condition number and passed the SAME5e-9 equality guard. Actual pull read6cad4dc19be555b751d387beec545a74d181513d at10:29:06Z, unchanged rules. Reused whole fresh.json SHA256284908c6dc8cb13a5b0cf13a10be7c013383b15d2e64e866da251abbeb3ecff8.

Actual initial moments [.15002194033612937,.0015496696095721465,-.00014172177982698915]; initial material gap .29977120078819336. Weighted moment singular values [.10163468353767441,6.023943724337702e-7,3.1153703533456195e-9], condition32623628.015374854. Independent centered derivative comparisons z2,z4,z6,p2 relative errors [7.306723021294673e-10,1.4801666149511672e-9,1.8413409978597002e-9,2.3532534457058823e-9].

Constraint residual4.147698851042492e-11, maximum dimensionless control386877708.7577395, physical norm586137.6955488753, weighted RMS34928918.016364984. The resulting enormous physical direction is unusable. Its predicted gap change .31914896693651135 is only a linear prediction and was never attained.

All six original side jobs naturally returned errors; none was cancelled or shortened:

|fraction|shoulder job|cap job|
|---|---:|---:|
|.10|148225639587|148225639658|
|.35|148225639780|148225639664|
|.75|148225639625|148225639601|

Every shoulder raises "cone lost positive branch" at initial Q>0,J>0; every cap raises "Initial Frenet discriminant" at initial Q>0. No nonlinear solution, valid boundary jets, or verified cap field exists for any fraction. All scheduled side attempts are thus complete failures, not completed Newton trajectories.

Native direction artifact16272591959, ZIP88404B SHA256 c28ffce96765f369439929c1318aecc39fa3439c85f28351f2de7ebd5069055e preserves the actual materialized new words and linear response. Cap identity-only artifacts16272836967/16272721735/16271303462 have ZIP hashes80c27e6dc26eadc9a617cc9fe4b5a9a8cca6cfa9220d53d1dfb9fb7fa71722ad /768c15bf9aa2d6649447309438f546bea1352b803c9f8f2d122ee4bd6344e949 /f5fd7e715f6c8c3af46b113d41b4e57d82210b23f8473172c9ceba1bf65d93b8. No shoulder output artifact was produced. Runtime arrays remain only in native artifacts.

This finite failed jump does not prove a geometric obstruction to other metrics or families. Further work must change real geometry/initial g and re-pay all joins, not promote this ill-conditioned tangent to a macro construction.
