# Further physical contact updates and short-chord measurements

All updates act on the same 11718 physical coefficients and the complete fixed b11c four-mark metric on the closed six-chart surface. From fb822bd2 four accepted steps of the previous exchange solver reach b84c2011. The subsequent process was killed after those four checkpoints. A lower-memory solver adds the prior independent 39/83/21 grid to all six existing full grids and both installed off-endpoint neighborhoods. Five actual updates reach 4fde7f4f. Its sixth attempted update produced no accepted field. Spatial base jets are stored as mapped scratch arrays and the smoothed gradient row is formed individually. The largest resident set in this five-step continuation was 307532 KiB.

| Solver | Accepted full control SHA-256 | Step factor | Full guard Gram | Full guard curvature |
|---|---|---:|---:|---:|
| Original | 0c111c05a8874c66f29f52409ba075742b936d5e057bb9ca1961631df9b2dca7 | .05 | .222772 | 2.719353 |
| Original | ab2c9e5d571b1daf2ab537bc587beb3a45fde02150d201562075695feb495c1e | .025 | .222327 | 2.718554 |
| Original | 6ad19122f1dc60f128ce4c028f63c69f8c01cd33d7c694b628358cfb7a066d02 | .0125 | .222105 | 2.718162 |
| Original | b84c20112967234e73494044e730325a627398432b537b5252e5ffeae6c04b37 | .025 | .221661 | 2.717580 |
| Streamed | 1e2386b3a0f17eceaae630650d8704c2f53e6e09fe7dcf823f0e5b8a8f035d5d | .025 | .221469 | 2.719564 |
| Streamed | 877d2d098eecde368249d1ea8102640b8722c55d469f2a844c47ce4f0605ff39 | .05 | .220585 | 2.718445 |
| Streamed | 0c02f84ba4cb896c1684b32ede5f08f50cc9f4be1ffb3e43d02fd68322775b1b | .025 | .220144 | 2.717492 |
| Streamed | 5ef5cda2173a17aed4f4ea54d75545bff92be2832bcae532fd06b407a0739f3c | .025 | .219704 | 2.716623 |
| Streamed | 4fde7f4fd3c4d2380dde1504d3db561da12215d31aa10752fa2a3a706cc894df | .0125 | .219485 | 2.716189 |

The different guard lists account for the rise at the start of the streamed run. The table displays rounded finite observations. A new independent 43/89/23 grid, shift .197, measures 598920 points on 4fde7f4f. Its full Gram peak is .2185556293969407. Its curvature peak is 2.71829305064827 at zero-based phase index 17, upper outer chart 0, meridian .14411627906976746, azimuth 1.0728715405978446. The smallest observed first-form determinant is .012268180927434277. These are finite observations.

At the former directed off-endpoint witness on this actual field, the largest absolute principal curvature lies in [2.703907488451,2.703910139811]. Its independently reevaluated initial world chord lies in [3.669187747726,3.669187774073]. Its whole initial diameter is at most 3.684582707357. The four fixed labels give material displacement at least .195805168956 and normalized displacement at least .053141748878. Initial width in the selected direction is at most 2.458414369263 and terminal minimum width at least 2.599178825329, giving image separation at least .070382228033. Whole-time reach and a sub-ppm metric bound remain open.

**Numerical short-path search.** The b84c2011 input was observed at 5 cosine-spaced phases with a 64×64 global meridian-arclength and azimuth grid. Search each eighth source and consider all grid targets with world chord at most .737. There were 639604 such ordered pairs across the slices. Construct a periodic material graph with all coprime integer directions up to order three and assign the integral speed of a straight parameter edge by Simpson quadrature of the actual world first derivatives. Dijkstra finds a specific graph path between the chosen nodes. The largest path lengths found among short chords for the five slices were .889943828, .895543898, .928852538, .982182444 and 1.025778206, respectively, below the comparison cutoff π/2.71 = 1.159259281767. The probe does not validate quadrature error, enclose intermediate material pairs, or prove the trial curvature ceiling.

An independent two-sided tangent-ball search on fb822bd2, using 344964 material samples on 17 phases and test radius .370, observed a smallest ratio |Y−X|²/(2|N·(Y−X)|) of .368070301093. This pair lies on terminal chart 3 at meridian .3440833333. Its chord is .126106795094. Among the detected chords of length above .3 the smallest observed ratio is .368622279866. The search uses actual normals for both signs and nearest-neighbor queries to the potential ball centers. It is a finite obstruction search.

With a regenerated fb822/latest.npz, the following commands reproduce the new physical control chain and the two geometric probes. The independent observer is called analogously to the preceding note with parameters [43,89,23], .197. The preceding directed size, width and curvature commands apply with the new full field identity and the unchanged level.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python scripts/2f975-closure-bearing-exchange.py /tmp/rims/parents.json /tmp/fb822/latest.npz /tmp/b84c --steps 4
python scripts/2f975-closure-bearing-exchange-stream.py /tmp/rims/parents.json /tmp/b84c/latest.npz /tmp/4fde --steps 5
python scripts/2f975-closure-bearing-ball-pairs.py /tmp/rims/parents.json /tmp/fb822/latest.npz --grid 36 89 17 --radius .370
python scripts/2f975-closure-bearing-short-path-probe.py /tmp/rims/parents.json /tmp/b84c/latest.npz --grid 64 64 5 --stride 8
~~~

The streamed solver source SHA-256 is eaf8950f5b227827223c414e00a96c4e400422a521e3055af3e01d2ad0d2f020.
