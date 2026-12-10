# Full polar GC solves and Cartesian development on four frozen physical meridians

Astra-larger-6b811939-20261207. These are original native floating trials for static radial receivers, not certificates. In particular a successful solution on the doubled polar disk, shifted on the material by an intrinsic angular phase, would by itself keep exactly the same unmarked image. A real symmetry-breaking attachment as in R1383 would need its own exact region of local ambient action. The present smooth angular profiles do not supply such a region.

## Physical input and whole equations

Take the metric of the surface of revolution $(r(x)\cos q,r(x)\sin q,Hx)$, $0\le x\le1$ from mirror equator to pole, with $v=1-x^2$, $U=1+ax^2+bx^4+dx^6$, $r=\sqrt v U$. This only sets the metric: its realization is free. Write $s$ for arclength from the pole, $B=r/|ds/dx|$, $c=r_s$, $\chi=H/(r|ds/dx|)$, $\lambda=K/\chi^2$. For orthonormal second-form entries $(L,M,N)=\chi(l,m,n)$ (positive on the round sphere in our sign), $r\chi_s/\chi=c(\lambda-1)$ and the exact equations are
$$
 l=(\lambda+m^2)/n,\qquad
 B n_x=-m_q-c(l-\lambda n),\qquad
 B m_x=-l_q+c(1+\lambda)m .
$$
Thus even cosine $n$ and even-frequency sine $m$ can be solved directly, with $m(0,q)=0$ at the full equator as in R1387. At the pole use the actual directional tensor limit $n=\sqrt{1+\sigma^2}+\sigma\cos(2q)$, $m=\sigma\sin(2q)$. This limit is necessary and does not certify all the pole regularity of a finite polynomial. At the equator prescribe the cosine-two coefficient $W$ of $n$. A scalar two-line ODE first shoots for a regular linear mother, varying $a$; Newton continues the nonlinear fields, the pole parameter and $a$. All other Gram/curvature rows are physical equations; one equatorial derivative per higher sine mode is omitted in the tau discretization, never in the off-node audit. The independent angular grid differentiates the full rational expression for $l$.

## Exact record of the native budgets

Run 48515724132, trigger 7708e39e798a055c00117d34067a2057d0f88e42, workflow larger-6b811939-static-polar-gc.yml, [source](../scripts/polar-free/meridian_gc.py), blob ca3dbbf6f9ae8b6e96d0fabcec93e1495a773f89, SHA256 c095f4c30e96b69710bb1216dc7b8ec49481f0f4ed796317228e59dd9490361b. Six CAP_WORD inputs 0..5. Each used its own 56 initial scan abscissae, with roots by sign brackets, then $(N,J)=(22,5),(36,9),(50,14)$ in Chebyshev degree and positive even-frequency count. Exactly the source's 24-entry continuation list with a maximum 22 Newton steps per point, 12 halvings tested, stopping that resolution at the first unsuccessful point. Every word completed. All six had one detected mother. Failed rows are diagnostics of the final iterate, not solutions. Even a tiny collocation residual can coexist with a large held error.

|word|H,b,d|mother a|last W accepted at (50,14)|off-node GC there|first failed W there|
|---|---|---:|---:|---:|---:|
|1|1.38,-0.8,0.22|1.8167818094201715|0.62|0.4109419500437907|0.68|
|0|1.15,0.0,0.0|1.5645348841801168|0.62|1.1834450914282286|0.68|
|5|1.46,-3.0,2.3|2.2456111384299042|0.74|4.7039648810613315|0.8|
|2|1.48,-1.6,0.65|2.0193554534268134|0.68|1.2824752158841766|0.74|
|3|1.54,-2.6,1.3|2.24240723421431|0.56|0.12164661466776222|0.62|
|4|1.36,-2.0,1.25|2.0695549704095013|0.68|1.5590996358000604|0.74|

Run 48518182592, trigger 43647fb69df148f781fd744ad98f27d89be93b1f, workflow larger-6b811939-fixed-polar-cartesian.yml, [source](../scripts/polar-free/fixed_cartesian.py), blob 1a62395559175acfd7b98bf1bc1200b0d7317bcf, SHA256 dcb89ff769e45e6a40b5c6b3dcb6b1995777742599ca999b87deffeef41a7073. FIXED_WORD 0..3 load the actual saved word 5 states at W=.10,.20,.32,.44, respectively. Original archive 16390010312 is read under the name frozen.zip with source and archive hashes checked. These are four **different** metrics. For each one the actual binary64 value of $a$ is frozen thereafter. Higher resolutions solve for $W$, keeping $a$ fixed; at most 14 steps per refinement with ten step lengths and $|W-W_0|<.03$. No original fit repeated. Both runs use the workflow Python 3.12, numpy 2.2.6 and scipy 1.15.3.

Meridional frame development uses the solved second forms from the pole in $u=\arccos x$. Three normalized Gram entries come from positions alone (Chebyshev in $u$, FFT in $q$, perpendicular meridian at the pole). The equatorial diagnostics are maximum absolute deviation of the final height from its mean and maximum horizontal component of the terminal meridian unit vector. The diameter diagnostic assumes mirror doubling and central symmetry, twice the largest sampled distance to the center, before correcting the tiny equator mismatch. The ratio is only the sampled equatorial quarter-shift radial gap divided by that diagnostic. No claim of certified diameter, global tube or exact seam follows.

|word|frozen a|N,J|held GC|Gram ss,sq,qq|equator Z,E|sampled C,D|gap/D|
|---|---:|---|---:|---|---|---|---:|
|0|2.2456705052518457|50,14|6.2823e-12|1.2959e-12,3.2781e-13,3.5860e-13|1.332e-15,1.293e-14|2.036316,3.212608|0.02078037|
|0|2.2456705052518457|62,22|9.5006e-13|3.6877e-12,6.5744e-13,3.5638e-13|1.554e-15,7.244e-15|2.035763,3.212506|0.02078103|
|0|2.2456705052518457|74,30|9.7375e-13|8.6713e-12,1.1320e-12,6.7080e-13|1.554e-15,8.226e-15|2.035642,3.212557|0.02078070|
|0|2.2456705052518457|86,38|1.6103e-12|6.1795e-12,1.7740e-12,7.3230e-13|1.332e-15,7.886e-15|2.036307,3.212607|0.02078038|
|1|2.2458505439673315|50,14|5.2616e-8|1.2959e-12,5.1495e-11,5.6852e-12|1.547e-12,2.126e-10|2.076658,3.219294|0.04164961|
|1|2.2458505439673315|62,22|3.8934e-12|4.9336e-12,7.5492e-13,4.7562e-13|1.332e-15,1.143e-14|2.076643,3.219427|0.04164788|
|1|2.2458505439673315|74,30|1.6367e-12|8.6713e-12,1.3236e-12,6.2572e-13|1.332e-15,8.802e-15|2.075866,3.219446|0.04164764|
|1|2.2458505439673315|86,38|1.6795e-12|8.7712e-12,1.8049e-12,8.0957e-13|1.776e-15,9.222e-15|2.076604,3.219390|0.04164837|
|2|2.246234783972549|50,14|5.1977e-5|1.3434e-12,6.1581e-8,1.1818e-8|1.918e-9,2.179e-7|2.158435,3.226125|0.06710235|
|2|2.246234783972549|62,22|1.1197e-7|4.9336e-12,5.8338e-11,8.6124e-12|1.217e-12,2.405e-10|2.158464,3.226087|0.06710314|
|2|2.246234783972549|74,30|2.2297e-10|8.6713e-12,1.4382e-12,4.9794e-13|2.665e-15,2.924e-13|2.158473,3.226125|0.06710234|
|2|2.246234783972549|86,38|2.1592e-12|6.1795e-12,1.7101e-12,7.0022e-13|2.442e-15,1.969e-14|2.158477,3.226135|0.06710213|
|3|2.246822231051377|50,14|4.6752e-3|1.7149e-12,6.6488e-6,1.8270e-6|2.111e-7,2.063e-5|2.356442,3.231243|0.09341488|
|3|2.246822231051377|62,22|1.1690e-4|4.9257e-12,7.4926e-8,1.7813e-8|1.590e-9,2.652e-7|2.356634,3.231316|0.09341106|
|3|2.246822231051377|74,30|2.6447e-6|8.6713e-12,9.4716e-10,2.0067e-10|1.524e-11,3.769e-9|2.356646,3.231243|0.09341318|
|3|2.246822231051377|86,38|5.7003e-8|6.1795e-12,1.4341e-11,3.0664e-12|1.770e-13,5.694e-11|2.356650,3.231282|0.09341204|

The .32 seed thus has small measured metric and shape errors on a fixed input with a nonround equator. The .44 seed still has a much larger off-grid shape residual than position error. A plain intrinsic shift preserves the whole unmarked image. Neither this readout nor a switch between the four metrics is an answer to the movie problem.

## Original artifacts and native read receipts

All three README differences were empty at the listed heads. Per-file entries give name, bytes, SHA-256.

### 48515724132

- Word 1, job 149045158417. Read 2026-12-10T09:33:24Z@7708e39e798a055c00117d34067a2057d0f88e42. ZIP 16387809160, 324374 B, sha256:c0f3ce40a4bda98ee5a7536e7e2af4d691646212a57cd78160f563537e9daef2. record.json 18913 e0d3f66380aafa2b162b918da1d95a123757e081b16ca57e23f37eced75944db; states.npz 319062 4ad8e505534bf61a979f47b044fb4a8d6587cdeb0e3c385fb1417bd96edba3d6.
- Word 0, job 149045158584. Read 2026-12-10T09:33:26Z@7708e39e798a055c00117d34067a2057d0f88e42. ZIP 16387884030, 321599 B, sha256:1f01316a7342cf420a7264ca15bebd652400bdd593d4bbf3477c1bef8d684de0. record.json 18911 d861b8270693365e6861aad6c0f2dfc63f997f9f00753383549d5a92003fe009; states.npz 316228 1967ec3ab59bbe7eb54e8f119025161fef34c4c9de4c81c35d7dfb5d228f229f.
- Word 5, job 149045158668. Read 2026-12-10T09:33:25Z@7708e39e798a055c00117d34067a2057d0f88e42. ZIP 16390010312, 349628 B, sha256:5138986c1c1de3a6d0c5161ac15c460f5c46419d9ffb0335611487251f4246e5. record.json 19999 11e2e85d5557dfb069dcc16997ea07c1b5379821a45d09f099ce0dca293f48ab; states.npz 344246 902bcc23184fd979c651098c524707e79c84ed6dfee9f6814e44fb4854768853.
- Word 2, job 149045158690. Read 2026-12-10T09:33:24Z@7708e39e798a055c00117d34067a2057d0f88e42. ZIP 16389475783, 330763 B, sha256:f94ada1168138223c11e7e90a30b67ea8b54f25e3f3310232eecde1c50d229dd. record.json 19620 402ad6fad906a91184d6378aeddb77e5b1221d7fbe58359f8acf2b435b38dc86; states.npz 325407 934b33a59ae076cdd4790dfa55afeeda7e5f51f1039ca8a26e6106666045d455.
- Word 3, job 149045158724. Read 2026-12-10T09:33:24Z@7708e39e798a055c00117d34067a2057d0f88e42. ZIP 16387044591, 298824 B, sha256:4241d44593e67c56627c0fa891e9d49ded0d6ec70c8b42dea8be9babd5d3de46. record.json 16808 4ed03dcec90a18c2c1b8af418b2a01e7271d9d7b6163442f1c4aa0c5efbeebfc; states.npz 293726 49341d705c4813083ba1b2eb963f285bb1ffde3ed74f4dcf662ad9cbcb703924.
- Word 4, job 149045158872. Read 2026-12-10T09:33:24Z@7708e39e798a055c00117d34067a2057d0f88e42. ZIP 16388188032, 323630 B, sha256:79b2050df367e9cc86309b2aef0f56faf4951f56e8884a13f681d47634ba7e47. record.json 17866 be61c0ad82b823e670bf50562b5976ff2e1f8a96c6c8aa9c1db42297593fb679; states.npz 318449 25d6f550297c0f0bfa89c4be4af66b6ad72d1e850da7d58353ff9d6d49899606.

### 48518182592

- Word 0, job 149053651389. Read 2026-12-10T09:47:30Z@60ad84deb13c9477560dd8fe5c2c5ddef63d6552. ZIP 16390398089, 2236953 B, sha256:508f5ee6286584381f545921b805477c89ac3f3c48afc0eeb69d87506e9ae9b7. metric.json 2722 90caff2f31d3c940acfe172858058c2c1c09f112b21d0a828370d3d0149244a6; fixed.npz 1620507 5667c5f05f2cabb9570cd53ee193e8ce2685b6fbf130edc9b1ff7a333acb2835.
- Word 2, job 149053651875. Read 2026-12-10T09:47:29Z@60ad84deb13c9477560dd8fe5c2c5ddef63d6552. ZIP 16391413022, 2332560 B, sha256:ce873028b4407179cd0a43d237bda7c60dfd767437202b218bbdaad7d7fad97c. metric.json 2717 2947992e6606a6f2d27ddb8f96e0de15d6eacec69950cc2d0f060a2d7917fcfb; fixed.npz 1698662 39934d9bbff46325cfa229198e40244442a6894aa24d37dcf845c326025201e6.
- Word 1, job 149053651951. Read 2026-12-10T09:47:29Z@60ad84deb13c9477560dd8fe5c2c5ddef63d6552. ZIP 16391202915, 2297152 B, sha256:556ec366a17b2c6a73c387ea52e2bc6c20196968048ab95df919530378ecf6d1. metric.json 2721 2936293a2481950a857819c427dfd359a7349ccc3575000e183151e762d74724; fixed.npz 1668109 85afc1e326660e57ceb31ac05a253339510f36ac04115074af829551cae7f2de.
- Word 3, job 149053652195. Read 2026-12-10T09:47:29Z@60ad84deb13c9477560dd8fe5c2c5ddef63d6552. ZIP 16388813408, 2331675 B, sha256:a27f05373738a9f5e0cdc90900f9b4ec800b250b0832dc8a0ab57272e13249ba. metric.json 2712 6279538c77ed9a93a82a5c55d30ddaa6e7e0cac360adb9af9600b3bcfee2cf18; fixed.npz 1700809 c646b15a534db7391a596cc57d7c33b0ad5d0174030037a52b25839b65458203.
