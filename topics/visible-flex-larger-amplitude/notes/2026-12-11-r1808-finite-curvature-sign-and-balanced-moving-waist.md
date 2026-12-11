# Physical sources for the finite curvature balance and its moving-waist tests

All calculations used the ordinary native Actions path in the repository. The original jobs finished on their prescribed inputs. The first three runs have exactly one physical mother (the first R1736 word). The fourth run has four different physical mothers. The raw archives stay on Actions. The source packages in scripts/r1808 each map a filename to UTF-8 Python text. Restore the listed earlier dependencies under the filenames in the actual workflow and run the named entry once for the specified word or section. Incoming and outgoing original archives remain distinct.

The directed ODE source is scripts/r1600/directed_geometry.py at a1c4f270894a104e87c19379f30bddcac8bb375f, blob 599883ee447ad5cc1875674d2ee712b32bc98396. The R1736 selected-endpoint-certificate.json (955068b2feaae8c500e1cb375d900f0c0fdadb8d) supplies actual_endpoints.py and the four frozen words. The first source package expands to directed_balance.py. The second imports the first as directed_mean_balance.py and expands to finite_signed_h.py. The third also imports the second and expands to centered_signed_h.py. Python 3.12, python-flint 0.8.0, NumPy 2.2.6, SciPy 1.15.3 and one BLAS thread were used. The matrix parts for the first three runs were respectively d0–d4,b0–b4,t0; 0–7; 1–5.

The first run bounded the two complete first/second **variation integrands** by interval Fourier inverses, meridian steps $1/256$ and adaptive refinements. Its five $b$ portions returned strict full enclosures whose sum with the polar bound straddles zero. The second run integrated the finite raw curvature density, using verified complex disks and 13-node rational quadrature. All its portions passed their arithmetic checks, but the direct finite subtraction on parts 1–5 was too wide. Only those parts were replaced by the third run's exact three-point algebra, using the second run's already verified radii and supremum bounds. The final finite tail estimate in the proof uses the raw curvature density itself. The second variation of the polar-cap integral has boundary terms if one instead uses the closed-surface normal variation formula there.

The fourth entry balanced_belt_film.py restores complete_cartesian.py from R1804 (848f4ec22feb3db3944ab8fbe21e843a63f01bd8), boost_and_global_shape.py from R1796 (9855527151b7135a10e5c3fcee406ba74f234c05) and the earlier physical packages through R1788. It reads the original complete-cartesian and physical-h-balance artifacts for the same word. The earlier R1804 workflows list the exact frozen elimination, angular nullspace and Schur input archives. This run fixes $b=.004$ and takes $d$ from the finest native finite root of each original physical mother. It develops the signed, nongeodesic Gauss–Codazzi waist in both radial directions, uses an explicit quintic two-jet join, preserves both physical endpoint positions, and fits one full space-time Cartesian position against the three entries of the new fixed initial Gram. Spectral Cauchy grids 96/128 have step below .00048; the halfwidths are .055/.085/.055/.085. The final assessment uses 19 independently placed phases, including both endpoints. The geometry is sampled. These are not validated positive-width Cauchy enclosures.

| Word | New $d$ | Traced interior phases | Start max Gram | Final max Gram | Final peak curvature | Sample material ratio | Accepted/original steps |
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0.0000029430145053315812|31|0.625706|0.536819|10.94558|0.2017301|2/6|
|1|0.000002947173777304083|31|0.692953|0.589815|11.16921|0.2016019|2/6|
|2|0.0000029413196968325622|37|0.528198|0.481183|8.60337|0.2017326|3/7|
|3|0.0000029427101753447843|37|0.544262|0.362221|8.27048|0.2016595|3/7|

The maximum occurs on the free first metric entry, at absolute meridian .47235, .55824, .56488, .56488 respectively. Both physical endpoints pass the small Gram comparison. The prescribed shoulders fail the all-time metric and curvature requirements.

## Native run 48725266452

Trigger 0f8ffc8781eed0380fd366a7de9aa99c40f9a5b4. Original workflow blob 6a7fe40f916f5791401607f264f050f91d5ad930. All jobs completed successfully.

| Part | Job | Archive | ZIP bytes | SHA-256 |
|---|---:|---:|---:|---|
| b0 | 149781128799 | 16492447208 | 356 | e168111e0e69f455c14be632144a491d2a7bea51abefc160890dfa43643872d3 |
| b1 | 149781128797 | 16492471211 | 360 | 08e034cf6dd168af0fb81e0ad150fe41d6e833e84434cc36ef31f5d9a8c3c1a6 |
| b2 | 149781128528 | 16491493982 | 357 | 9884f77a9010f582a920dd76154373228e9929f9ef78d5f5622da88993dee8f4 |
| b3 | 149781128716 | 16492582752 | 359 | 4974410101e8dd7e75e8293f85fb5be5e8840d4fcfc128f250451f96e2976c90 |
| b4 | 149781128842 | 16492059344 | 362 | a5c1d94c4f445b30f8aeb81ef29c448a3d505098b0aa9a0bd505aaab0f0b0217 |
| d0 | 149781128668 | 16491328587 | 358 | c3d600909bc49bf2d61e54069b5fe97409560e958785091a84c382336fa34480 |
| d1 | 149781128790 | 16491989369 | 359 | 492abb19dee7dc9ba35888dbaffe7d9c2ad3d54e626136dff267ea0ab202d547 |
| d2 | 149781128636 | 16491532761 | 360 | 8383e342285830932a70a5a2027c730e6647eab9b232b560d993690df4b55bc4 |
| d3 | 149781128655 | 16491852345 | 359 | 907107b64683b7266f0ac33aa9a7e880da8bdce3e6dd14c9ab8c0f1d72f6c1f8 |
| d4 | 149781128385 | 16492460968 | 371 | 9bd86fb73613c59b010de708ba7fc27164fa44d5c4950ab5e2807c60660e9e57 |
| t0 | 149781128877 | 16491433318 | 358 | f5a4950401a6e391d7d9275cc613eb7a8c5a1728b373340d82d04282ced4271f |

## Native run 48726491875

Trigger 2532defcb0d26ca44907f2ab60bc4feaa12faaf2. Original workflow blob dc9e52119304f4c52984dee0d78ffa8264ad2c7d. All jobs completed successfully.

| Part | Job | Archive | ZIP bytes | SHA-256 |
|---|---:|---:|---:|---|
| 0 | 149785138632 | 16493510180 | 443 | 93ce46bd40fe3a578247e9b81133fda13b8bcf099104f5f0efc61b8dacb1902c |
| 1 | 149785138276 | 16492113297 | 439 | 08a057ac6c479abf7d14b8a57cd06ce920e4b92f0e2ab5cda114d2f45346fe33 |
| 2 | 149785138577 | 16492776764 | 439 | 7af65989f189502942d1031205cb8c047a90de96ea34d15b0c0bc82e4dc4b690 |
| 3 | 149785138693 | 16492608478 | 438 | da7d96fb0852ffab5dcbc317da39c1e838615293e471d9216445176990cca81e |
| 4 | 149785138687 | 16492692843 | 440 | 34076fc0725ee61413a36d60ba454c7411cca49fc18b5f2ab2be06493f23798c |
| 5 | 149785138620 | 16492901220 | 441 | 97390a01570425288ab66f4d39569ee465850d1c5798c6e301dacf71d9287fdd |
| 6 | 149785138698 | 16492358008 | 438 | c690bc8e9d6d8c04bc8b55e7f05231291d6714fc28394ad6c7eec9b68b602359 |
| 7 | 149785138654 | 16492678013 | 441 | 0eb4cb3f035df6f01827fdfad0cae4b3dbbab1ee0a3ea115df41c50c4a24d096 |

## Native run 48727112970

Trigger f13e0ba7cb6fdc4da7367deb61a2bdea024b85fb. Original workflow blob 24752287257d4d4577a8a7860caa0adcfb0aad43. All jobs completed successfully.

| Part | Job | Archive | ZIP bytes | SHA-256 |
|---|---:|---:|---:|---|
| 1 | 149787192930 | 16492847738 | 416 | b7e2ac9ce7071b3226edd6c87e1b12801c26637835dfacb698dd034647db609d |
| 2 | 149787192840 | 16492559966 | 417 | e9be2c64ed7922debe910ed6222bb3f5036fbd800f8250c2f787d543eb664508 |
| 3 | 149787192726 | 16492907369 | 412 | a8e4f9fd3698e011d630d164d75aa014f647e6e734afbcfa358eca3be1b3649c |
| 4 | 149787192461 | 16492213814 | 414 | a5cd71d4431ca69304f5c6f9db9501288b94772b751ef24463a7c94ee90b9997 |
| 5 | 149787193182 | 16491574807 | 413 | 6bc3b432e23f94a2f95a26d8ffaada51196105820e2369984fa91797a4f29666 |

## Native run 48725436078

Trigger 200c61d845fc0b757e9ac3254df5d0d2aa3d4cff. Original workflow blob 14b5bab51b622f56518e3de3244a25e9fbeabf7d. All jobs completed successfully.

| Part | Job | Archive | ZIP bytes | SHA-256 |
|---|---:|---:|---:|---|
| 0 | 149781688505 | 16490919513 | 292417 | 331000b59f56ef8038bd12da05e1cca4d1ea4a9d68403e498d1958eebc1427b1 |
| 1 | 149781688485 | 16492685824 | 292495 | 733649100b063eb2f081d3a9c5bd6b28f810dc168de2c9679e434638daa0974a |
| 2 | 149781688218 | 16491942602 | 539633 | daec122d38810b99d13f0bf65d80e4397edd3df606c03edea65f8aa3053ff7b1 |
| 3 | 149781688567 | 16492112323 | 538212 | 99fe7a572f7ec90ff0acfa8128e6a407cba08e9d5003affda3721dbf4377cf22 |
