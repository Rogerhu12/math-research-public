# The complete physical Gram kernel and four marked Schur-complement position fits

The nine-field run uses the four original R1736 meridian words. The full-position optimization consumes the four different fitted endpoint pairs and their saved space-time controls from R1796. Both original computations finished every allotted case.

## Algebraic and physical rank

Run `48720174339`, trigger `4bd576c2d5151c9a5c2b6d01589fa1ad00d4df97`, workflow `123f28b9c4f6c4541e83de32e3d2bdfdbe42eb80`. Restore the previously registered R1600 `directed_geometry.py` (`599883ee447ad5cc1875674d2ee712b32bc98396`) and R1736 `actual_endpoints.py` (capsule `955068b2feaae8c500e1cb375d900f0c0fdadb8d`). New delta `e8be0dfe7c87c808929af9d570e5b799d7016c19` contains `nine_physical_fields.py`. Set WORD to 0/1/2/3, PART=waist. Python 3.12, python-flint 0.8.0, SymPy 1.14.0, NumPy 2.2.6, SciPy 1.15.3, single-thread BLAS/OMP. Nodes are the source's 14 integers divided by 1024, angles $q=2\pi(j+2/13)/19$ for $j=0,\dots,18$. The exact dyadic inverse-neighbor check in the original four words gives row sum bounds below $6.84,7.15,6.85,7.40$ times $10^{-6}$ respectively. The returned JSON records each actual minor and all original symbolic kernel matrices.

## Full-position optimization with the true material marks

Run `48719417593`, trigger `60f42443173740f545045c3f391fd4f6d0b3489f`, workflow `893320977f101e52bb46cea3496a7d57637fae7c`. The new source delta `5ed9dada084b8e4df46a684a4edfd04ef1339bf6` contains `marked_schur.py`. Restore R1796's entire producer closure including `9855527151b7135a10e5c3fcee406ba74f234c05`. For each WORD the workflow checks and consumes the corresponding saved `boost-and-global-shape.npz` and its original inputs from R1796. Each source and input ZIP identity is pinned in those original workflow versions. This fit begins at the previously accepted controls. It forms the full global normal equations, eliminates the space-time coefficients by their Cholesky factorization, and imposes two possible material-mark branches with a sampled true initial-radius constraint on the remaining physical variables. Newly violated radius inequalities are added within the reduced optimization. The full attempted world positions are independently tested on other space-time grids. The two even words update four entries of the previous matrix in its $yz$ block; the odd words allow all nine entries. The matrix delta, explicit parameters, every inner reduced solve, and complete candidate rejections are retained in the original artifact. The exact finite shape screen also compares the two signed mean curvatures on positive-Gauss samples as a diagnostic.

All 4/4/5/5 outer iterations returned. No step improved the score while passing the candidate conditions. The retained maximum normalized Gram errors in the 19 independent times per word were .009419, .010671, .013539 and .012499. The measured endpoint ratios are .200176, .200210, .200147, .200239; every sampled endpoint-pair check found zero oppositely oriented positive-curvature samples. These are finite physical evaluations and give no interval validation for the intervening movie.

| Word | Budget | Original job | Artifact | ZIP bytes | ZIP SHA-256 |
| ---: | --- | --- | --- | ---: | --- |
| 0 | nine | 149764375549 | 16490046369 | 1164 | `092e0386165c0d44567e012e8f404fce5bff694f7ffc2ec5ab5bba105942531e` |
| 0 | schur | 149761857388 | 16489272832 | 13443 | `d21b811f1cae5026c2f2a491ecefaf2ff13da1229babc695ea7ed71462367574` |
| 1 | nine | 149764375178 | 16489129012 | 1159 | `b0e16845d258fd345b6ab9dd11a9a4221f359dc30e09329febe958d0ea859614` |
| 1 | schur | 149761857441 | 16489926278 | 13801 | `5e8a8b1b9d0d297b17e9d1546ee8dead34311a808eec3a4248d8840e482076ab` |
| 2 | nine | 149764375420 | 16488893216 | 1165 | `65b0f9272c23020f2915c69f6c2ab571238ec1669bfb196c2cff492013ce2509` |
| 2 | schur | 149761857571 | 16489386756 | 23212 | `54a930164b41cfce152f8b2fb523aa7f0c0df1107f0d477fa03dfdcbaa7585d4` |
| 3 | nine | 149764375539 | 16489208851 | 1163 | `c9f650c43b8b4e009c8ec814494502fa00b01a3a4d81da7014b963efc99bb197` |
| 3 | schur | 149761857084 | 16490295722 | 23597 | `0ef0a4ef58b96b0f8f7c55463eee972f3f8b0d20ca2ee9543e998fd029ecce0f` |
