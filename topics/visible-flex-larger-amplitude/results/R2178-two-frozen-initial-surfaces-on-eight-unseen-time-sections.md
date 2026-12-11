# R2178. Test two frozen initial shapes on eight unseen times

**Separate fixed-reference tests.** Keep the actual initial designs of [R2166](R2166-joint-initial-designs-with-the-full-rim-product.md) sections 2 and 4. For each separately let $P_t$ be the R2151 fine movie and $S$ the archived initial displacement of R2166 with the six-jet corrected basis. Prescribe
$$
 F_t=P_t+S+Bz_t,\qquad z_0=0,\qquad g=(P_0+S)^*e .
$$
Here $B$ is the complete R2162 radial spline space with the marked waist constraint, rebuilt at each resolution. The same static $S$ is added to every predictor. Discard **all** old positive-time fitted positions. Whiten with the new fixed metric from the first step onward. The seven damped updates recompute both the linear and pure quadratic increments. For each step halve the step size up to seven times until the current weighted residual norm ratio is at most 1.001, otherwise skip the step. Full schedules and weights are in the program.

Both designs include the four calibration times A, B, C and D of [R2170](R2170-an-unconstrained-waist-marker-on-the-same-four-physical-sections.md). None of the other eight times tested here entered either design. For the two moving resolutions $(118,79,44)$ and $(180,120,64)$ use the same shifted audit construction as R2166. The table gives held physical peak relative error in ppb. A row is an independent solve at the indicated time.

|Time|2 coarse|2 fine|4 coarse|4 fine|
|---|---:|---:|---:|---:|
|A|.138124|.084829|.169986|.110701|
|C|.142669|.105224|.179580|.107784|
|.047|1.169561|1.131811|.726466|.669994|
|.106|11.889930|11.883955|.813379|.751337|
|.247|34.036641|34.005407|.587543|.477833|
|.3164|31.102358|31.543808|.814408|.729399|
|.421|15.744179|15.634879|.322541|.274971|
|B|.312857|.282670|.297240|.286904|
|.644|6.389159|6.365268|1.033645|.950285|
|.791|2.899749|2.871919|.482891|.440677|
|.926|3.169659|3.049195|.428286|.434686|
|D|1.035153|.487291|.456813|.483525|

The four-time design gives a particularly small result on A while leaving a measured error over 34 ppb at .247 even on the finer space. For the second design the maximum over these twelve times drops below .951 ppb. Both worst times were unseen. The results support including intermediate clocks in the joint initial-shape equations. They do not give a time interpolant or convergence to .01 ppb on either reference.

[relock.py](../scripts/r2178/relock.py) prints the source. Run under the R2162 environment with SECTION 0 through 11. Blocks of three sections follow the table columns in order, using times (A,.047,.3164,.791), (B,.106,.421,.926), (C,.247,.644,D). [Run 48891341634](https://github.com/Rogerhu12/math-research-public/actions/runs/48891341634) returned these output ZIPs with SHA-256.

```
Switch 0 16578610748 c3ba1b877eb0f236584b5e88bc8874af87f4d104b53a125a92ad920963cc280c
Switch 1 16578580694 0bfb88214851b52121b444f637160639be6beb8cec8c2cb13f347832c2175ddd
Switch 2 16578890615 995781fa47c433e8abd7bad86d4e744605544a36ea20301af97ebf648610cb95
Switch 3 16578876109 febab356bd0469cbbf3c35b138a750dcfe7429f2b184a4dde2f3f952209d2b5e
Switch 4 16579311080 19e9cd5e95b4080ecd555187e581de4eb46d9e9c1d2760fdccd7b064944dbf5e
Switch 5 16578550675 f5186c8305645fd44e7c5c1b265a1e80aed84e209e89520fcb3ddf36211f00c3
Switch 6 16578025555 58e6762f7f93d9e0ca05c52951ae41121e4739855bed03d0084c2419155f30ac
Switch 7 16578476202 72f471b5dedca3e24fc93624ad8b301dba37261200377e465c8d0612299d98e8
Switch 8 16579620288 73bbba14d640dc350092c8c071c66c2bc22d6a48f8cc6447815b82694c8c0c98
Switch 9 16579486060 706596922e753e4cae6772b49afa02db966a9911607eb34f541a8f1f7c5876ae
Switch 10 16578556756 8771f2e40a84d3f0d1611931e878213d79e9211f8ffe0365b18f357f513e3f24
Switch 11 16579131024 a5f38c278fafdde94af537fa90dc77160d081c59a96fd9e2634c4ef5cb18ca14
```
