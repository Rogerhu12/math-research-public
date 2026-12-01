# A nested full-surface correction preserves the four-point difference

The 405 accepted coefficients from the seven-step complete paired-initial calculation were embedded unchanged into 819 coefficients. The meridian modes now extend through 3 and the angular modes through 6, in every world coordinate at three independent time slots. The two endpoint signed four-point vectors are held by six linear constraints on directions. The remaining coordinates of the equator and both physical exterior wings remain free. Each new trial uses its own complete initial first form.

The full metric Rayleigh gradients include the moving-denominator term. For each curvature branch the physical derivatives include variations of the normal and of the first form. The directions use weighted projections of both signs, followed by a nonlinear two-grid check of metric, curvature, area, initial radial support and four-point motion. Spatial and temporal samples were changed before this stage. The independent grid uses 17 interior radial nodes per chart, 35 shifted angles plus the four exact material angles, and 9 phases. See the script for the additional chart endpoints and the two optimization grids.

| Stage | First fit peak | Second fit peak | Third-grid peak | Third-grid max curvature |
|---|---:|---:|---:|---:|
| Original coefficients on the new grids | 0.7035844810891994 | 0.696433741820752 | 0.6893753113927903 | 4.959587109142053 |
| Accepted 1 | 0.6710335927826532 | 0.6689803787399282 | 0.6665817186208873 | 4.922778091854699 |
| Accepted 2 | 0.6525302750796802 | 0.6519790493911024 | 0.664343760917421 | 4.773508107623867 |
| Accepted 3 | 0.6442785158390802 | 0.6420480791937042 | 0.6396452608803554 | 4.682044509586867 |
| Accepted 4 | 0.6310634715610814 | 0.6314523714752442 | 0.6426898624278161 | 4.586721137072805 |
| Accepted 5 | 0.6201736814476451 | 0.6212082595580997 | 0.637924813023464 | 4.4605360221690376 |
| Accepted 6 | 0.6050176479243519 | 0.6074168555478199 | 0.6069463908184103 | 4.441680845691681 |
| Accepted 7 | 0.603118853632195 | 0.6002419547102666 | 0.602575456322203 | 4.400817438042598 |
| Accepted 8 | 0.5880827871219707 | 0.5889745421336079 | 0.5963621707512485 | 4.312073676455239 |
| Accepted 9 | 0.5840125778576821 | 0.5804273621325788 | 0.5889227214149071 | 4.250020628951385 |
| Accepted 10 | 0.5829748779601931 | 0.5765990712535727 | 0.5825798179480466 | 4.193010911521733 |

The final independent four-point witness is 0.18914104241091648, its sampled initial radius is 1.8908996995428973, and its minimum area scale 0.08036918181801296. The shape remains outside the desired curvature range. These are finite observations of the complete closed field. A uniform geometry result and a final frozen metric remain pending.

The parent world-coefficient SHA256 is `ddb044974b727042f4df57ed873a1e4fa164944d84de846820633022db193950` and the new coefficient SHA256 is `0b28278b3dc60b753624ab62fa30e6b4f2de5c14f975687339e16381c943fec1`. At source aa9c32b042c3ead79262d9518ff547b7f3c13229 run the following in the topic directory. A ten-step limit is required to recover this specific final field.

```sh
node -e "const p=require('./scripts/3f95_strong_waist_paired_wing_refinement.cjs').run({steps:10});console.log(require('node:crypto').createHash('sha256').update(Buffer.from(p.c.buffer)).digest('hex'),p.history.map(s=>s.independent))"
```
