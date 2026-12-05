# Saved physical six-jets already contain a curvature peak outside the registered .716 budget

This is a read of retained physical data, with zero new physical-field evaluations or coordinate solves. It uses the 45 source fields preserved before the initialization failure of run 47513026085: the 17-time and 19-time complete material layouts and the nine dense polar-transition fields, together 295,478 points. All belong to physical spindle version 47509175263, before the subsequent spatial updates.

For each saved six-jet \(X,X_s,X_u,X_{ss},X_{su},X_{uu}\), form the actual unit normal from \(X_s\times X_u\), the second form \(B_{ij}=\langle N,X_{ij}\rangle\), and the generalized curvature matrix \(L^{-1}BL^{-T}\), where \(I=LL^T\) is the saved actual first form. Changing the normal's orientation only changes both signs; the absolute principal curvature is unaffected.

| Retained layout | Time | Largest observed absolute curvature | Signed meridian | Longitude | Reciprocal curvature |
| --- | ---: | ---: | ---: | ---: | ---: |
| Complete working | 1 | 1.4078585349298833 | -6.162056758850331 | 1.0009750225586223 | .7102986381013088 |
| Complete independent | 1 | 1.375371400570104 | -6.1785364364798605 | 1.0427261303450257 | .7270763370428459 |
| Dense polar bands | 1 | 1.406738455345191 | -6.163209595751213 | .9838564208140045 | .7108641952598190 |

The first and third peaks exceed \(1/.716\). The corresponding polar-distance coordinates are .7631446237758786 and .7619917868749964. The working maximum occurs at physical position \((3.847348439489553,-2.466747168001435,-1.1526063672673525)\).

These observations show that the earlier finite six-layout curvature checks did not capture the actual transition maximum of their own physical input. They must not be treated as a continuous .716 curvature certificate. This audit uses floating-point retained jets, not a new directed enclosure. It also does not prove the absence of a different acceptable physical deformation.

A pure material diffeomorphism preserves these physical curvatures. The [all-observed material optimization](2026-12-05-47513241497-all-observed-material-times-improve-jointly-but-a-third-complete-layout-still-exceeds-the-native-error.md) therefore cannot repair this physical defect. The actual spatial repair branch receives these two locations as additional checks; its more recent input is a different physical body.

Public run [47514564477](https://github.com/Rogerhu12/math-research-public/actions/runs/47514564477), job 145657110725, attempt 1, trigger `23582842592f9524a3b4ed76e60fd3171409abd9`. The read takes 567,617,705 ns. Artifact 15929674193, 161,790 bytes, SHA-256 `51e86bfa240c0ad5bd845ca69ae9955057632db95e0d7a687be873f506e516c1`, contains the receipt and each field's twelve largest-curvature six-jets with source-file hashes. The source artifact is 15928634942, SHA-256 `04c9f7925b19794925764b69e2f15098c034b599a0c69333d916f50987d98667`.

The initial workflow publication had an invalid YAML scalar containing the unquoted colon in the pip argument. It produced no scientific job. The corrected block-style shell command is workflow blob `d1fbe5a553371aa8201f24f1d5291fab7843e975`; only the successful run above is counted.
