# R2662. Whole-sphere control through the second interior peak

**Continuous control of the other original high peak.** Use exactly the R2642 motion of the fixed R2530 B initial sphere, on interval 13 from the dyadic $.622$ to the stored $2/3$. This includes the new $31/48$ time of the denser R2606 experiment, but uses the R2642 displacement throughout. The relative spectral Gram error on this whole time interval, including every tangent direction on the closed sphere, is less than **.122 ppm**. In particular the two high peaks identified between the R2586 clocks have now both passed a full one-ppm test, with R2654 covering interval 8. The other intervals and the finer refinement condition are distinct tests.

Use R2642 part 5, degree 16, and the identical physical corrections at the two original endpoints. R2618 gives $d_9=17$ and therefore $N=2(17+16)=66$. Use all 67 real cosine nodes in R2654, with final interpolation term $(-1)^j\cos(16i\pi/66)$. The radial union again consists of 965 shoulder spans and 634 disk spans. The R2654 checked arithmetic thresholds apply with unchanged spatial degrees. The largest unextended frame error at a test node is below .02234, and the transformed correction norm is below .00176. The bounds for the extended frame error are below .04225 and .08908 in chart order. The resulting entire spatial metric bounds at the test times are below $.062204$ and $.026820$ ppm. In particular the R2618 time extension in ppm costs less than
$$
 \sqrt2(.062204+.01371)+.01371<.122 .
$$
No interpolation of measured peak values is used.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/94bfe3b77a8f84f0ebdfed57407951936ded1e53/.github/workflows/larger-6b811939-exact-cosine-rows-in-the-full-continuous-slab-test.yml) · [Public run 48963154782](https://github.com/Rogerhu12/math-research-public/actions/runs/48963154782). Parts 2 and 3, with the row convention of R2654 including the SHA-256 values of the detailed certificates.

```
2 13 965 0 [964.0, 351.0, 3.1974814722941507, 3.2, 1.7892066321357292, 0.0006929722873910498, 4.666424739549786, 2.5091270219076134e-08, 0.013409320006384506, 0.0005750393483247319, 1151982.0, 0.0422399880201112, 6.220342615347947e-08] 9d634d4b2b1291899598d2f3075924238173dced6b75778c6a6bde4a0a49c21d
3 13 634 0 [633.0, 223.0, 1.182530673469289, 1.1839549258101194, 7.190586993714548, 0.012325930311403518, 1.5580572307022098, 6.446656956387985e-10, 0.022335311171498853, 0.001759605937384064, 1911044.0, 0.08907178500082026, 2.6819089025807673e-08] 45deea2cd0b58e72e00f306dc90f631514d14ec2cde97a72ae8ae9713ef9f68e
```
