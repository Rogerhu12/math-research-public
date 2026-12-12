# R2754. Seven continuous material spheres on the common initial perturbation

Hold $X'_0$ of R2698 fixed. The actual closed-sphere maximum relative to $g'=(X'_0)^*e$ is strictly below $.01$ ppb at all seven positive clocks here. Four have the stronger $.0066$ ppb margin used for the time test in R2618. No interval interpolation is assumed.

Time|Upper in ppb|Part of the position archive
---:|---:|---:
.972|$1/152$ (R2698)|0
.622|$1/160$|0
.51953125|$1/107$|1
.31640625|$1/104$|1
.015225383132953851|$1/100$|2
.697|$1/160$|3
.703125|$1/160$|3

**Physical verification.** Use the stored binary64 times. At each of the six additional times start with the R2530 higher position and add the $(1229,768,92)$ increment solved against this initial surface by the procedure of R2698. In particular the 27-pair initial perturbation is shared, including at the earliest clock. Equality of its stored coefficient vectors with the original row 1 of R2646 is checked before reconstructing the basis fields. For the indicated denominator $d$ expand both forms $g'\pm d\cdot10^9((X'_t)^*e-g')$ as in R2698. All multipliers fit the R2626 reserve for $d\le190$. The highest frequency remains 183 on individual derivatives. Including the 27-pair term before quantization preserves the checked mass limits. Each form has strictly positive margin on all 1,278 shoulder cells and all 834 disk cells through the polar limit. Testing both signs is essential for the absolute norm. These bounds concern the modified initial sphere only.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/964fd9ccd45e3c6e1f8832ae1383b2c0f1e70c58/.github/workflows/larger-6b811939-one-new-reference-for-thirteen-full-fine-spheres.yml) · [Public run 48963611880](https://github.com/Rogerhu12/math-research-public/actions/runs/48963611880) first four parts, with the R2698 input and the same column order for the hashes of coupled-state.npz and the containing archive.

```
0 7887e1471c6e317bd0178bea373e107528ca7814b08dd02bc583f265c47a0558 16613504148 8ef39b8158ed447c5124638b6dfa680895f9de74dec649cbcce30cbcbe07eb4f
1 b872160c1cda0ba5a82b08a3496798ad974a70c23fad0c6dc60cf1fa7c0d2e52 16613188217 2ad8aa18f8faf6df7752f104b3816054d1768346d8c1f2790767e014a859cdce
2 d04bd5ea83230ec9334dc870e912bd92f7ea75aee66f82711342bf351d59d652 16613334538 674ab47414c015a529a3e3d8f8b8d45560ada65601f8e8d6cfdca841677b1917
3 3bb829c24834d741e503357f05a5cbdd168a25b7c5afa07b02d665cd7c069e06 16614936208 fd325afe4400c18367925ed2b695250e322f2082258f9f219cf3bc8014a1ebf7
```

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/ce30ae8e53b01881769001d63c71e00b74242c8c/.github/workflows/larger-6b811939-whole-material-sphere-on-the-common-initial-perturbation-otherone.yml) · [Public run 48967782848](https://github.com/Rogerhu12/math-research-public/actions/runs/48967782848) parts 2 through 9 and [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/f87e2a19109a2efe80c1b9954dc7dc82324e36e5/.github/workflows/larger-6b811939-whole-material-sphere-on-the-common-initial-perturbation-othertwo.yml) · [Public run 48970261729](https://github.com/Rogerhu12/math-research-public/actions/runs/48970261729) parts 0 through 3, in table order after the R2698 row. The fields are part, side, count, remaining margin, unresolved count and indices, and SHA-256 of coupled-report.json.

```
2 0 1278 3.82048960866121e-05 0 [] 54ccb28cec789e40c1167e253f7c76e52273489af2c6cc224558e9352abcf903
3 1 834 0.004957857330916963 0 [] a04436a796ae86a709a46048500e4503e15e045fa10eefc9563a7e4ada58d0db
4 0 1278 7.298863667276836e-06 0 [] b09b003499f4713051141b51ba4d6f0e54a3fac6ba34059a0ac94e964a618925
5 1 834 0.016437259563380234 0 [] f8a327c70ec2feb8371135619a378ae7ca50b850f763d10448f6b600b07ead46
6 0 1278 0.00014326370806442336 0 [] fadb8d28dba65f8ae7e796001f1bfa3ca7107defc413d5ed2a4db0db944151c6
7 1 834 0.005314597262445784 0 [] 986fccea358c078cc721238a6099c7bf25a9a237b03daaf18065f706270b6061
8 0 1278 9.219187010901611e-07 0 [] 0355456fcf010b6b91ebab9ba4711d90065e5e8325518618b9c27da8aca2b0ef
9 1 834 0.5750889115442887 0 [] 1cc2f13d77c2fdcfb9bc3485cd3fcc4c9666223762ab821e987e14f4b12c1d6a
0 0 1278 0.0001840440203096869 0 [] 8a3d36725cf7f11d4465fcd966d102cf331e66a78e43925ca475506691c5389d
1 1 834 0.011546721401322783 0 [] 99c7431ad357004ac0427e20b7844ccbc52c2437c68377b1466b73046bdb2430
2 0 1278 0.00019891848140698916 0 [] 3efbc208e95b88c61178160242fcbe479997572ba48d1eea54126bc511625b10
3 1 834 0.024786814588857252 0 [] e90f54a4cd2b680f53308381c9bd806865f7f89807adc7a88f2e010c0894ceed
```
