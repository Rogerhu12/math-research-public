# R2218. Three spatial levels on the same twice adjusted initial sphere

**Numerical refinement on one new metric.** Fix section 3 of [R2198](R2198-reprojecting-nonlinear-corrections-on-three-physical-predictors.md), including its input section 3 of R2186. Its initial position is the R2151 position plus both actual initial displacements after the six endpoint repairs. Its Gram matrix is the reference for every computation below. The two stored moving coefficient tables have different time lists. Interpolate each by its own not-a-knot cubic spline, including the initial field with the zero-node weight. Add the resulting corrections to the R2151 position. Use these positions only as predictors for three new independent spatial solves, keeping the initial map and the waist marker as functions of time fixed.

At each positive clock make seven weighted band solves with exponents $2,2,2,3,4,6,9$. With $D$ the signed damped inverse and $Q$ the quadratic whitened Gram term, test the nonlinear increment $hDr+h^2 DQ(Dr)$, halving $h$ when necessary. Each new mesh uses five radial probes per cell at midpoint offset and $3L+5$ interior angular probes. Check the reconstructed physical position and its first two derivatives at seven radial probes per cell and $4L+9$ interior angular probes with offset $.215$, including the boundary lines. The sixteen positive times in all three tests are
$$
 .015225383132953851,\ .051,\ .109375,\ .202,\ .247,\ .31640625,\ .421,\ .515625,\ 
 .622,\ .703125,\ .814,\ .8809,\ .926,\ .99475,\ .995,\ 1 .
$$

|Shoulder, disk, frequencies|Knot fraction|Peak ppb|At .247|At .995|At 1|Largest absolute curvature|
|---|---:|---:|---:|---:|---:|---:|
|170,118,59|.63|.399770|.135537|.257895|.255752|3.029734|
|233,161,76|.79|.395541|.056788|.171382|.171247|3.029765|
|310,205,80|.918|.382754|.030036|.134865|.077776|3.029772|

The three metric peaks all occur at $.703125$. The curvature peaks all occur at $1$ on the shoulder, near the waist and angular coordinate zero. At $.995$ the finest curvature reading is only $3.011439$ but this is a different time. The reported sequence retains the endpoint. Neither the $.01$ ppb target nor the R2194 sufficient curvature test is attained. The sixteen sections do not control the intervening times.

[resolve.py](../scripts/r2218/resolve.py) prints the solver for SECTION 0–11 in the R2162 environment. [Run 48901256270](https://github.com/Rogerhu12/math-research-public/actions/runs/48901256270), ZIP identifiers and SHA-256.

```
Warmer 0 16586367121 7cac6b9c6df2c474727d5ba66dd4799bd8d8278e487d26fed39082475bf56d19
Warmer 1 16586576719 586c4f95f6189ecdec71dfa3331f916787293eae97cdb253b9da232bfd51b26b
Warmer 2 16585932380 2c738d64de7a475aeba2ef4d2a12520e4cdffacbc80bc3ce5fceee543a56fec1
Warmer 3 16585479523 0d57ada341172d28867cbd95f61a6e6c2a1ef630e7b434c96a8e41aea8d24d0d
Warmer 4 16585613294 d7785a06a9dbf9d3c3c4027c9edd6481252037b9a9c3d072e68bc2cd8e697d85
Warmer 5 16585699150 dbc27c0701fecf578dad964b1456bbf7a607830ec11769ed63ab160e8da01a49
Warmer 6 16585404364 7bc62efd15e2a64228653522f06d50eb39dcb9a1943f038013b95ff80972d311
Warmer 7 16585793343 7f737d5cc640b07147145a5e1c5b61e4ab116e4fbe9bdeb7ea1ef50cf950d5a8
Warmer 8 16585389217 b927ad8441575d536ee51b0836eac7a37420d81f6b996411e22393ef1394becf
Warmer 9 16585299950 f4bc3642af54074489ccabd68b8053d8d21d3e8e3164baaf17cc7e00d843e69a
Warmer 10 16586259538 b8e77d39c4c6b42ef23f7e32be8d6d4d1aa1c149aa93acbf13406fdcd9dda333
Warmer 11 16587042914 a19cdf4df485a7a4fdfdb7f980dd9ba75853ad598c9ca62709611d6fac5e6e57
```
