# Complete elliptic-waist Cartesian designs and eleven minimax updates

These calculations use material labels throughout. The open-band checks use independent angular derivatives of the Cartesian position. The complete closed-position checks use both fundamental forms of the position. Their curvature and diameter observations are samples. No result here certifies the requested whole-sphere isometry or thickness.

## Ellipse and its exact open collar

The fixed ellipse has semiaxes 1.11260912664531 and .59420442193033, with arclength radius .8732046304548479. Its curvature ranges from .4800103958 to 3.1511629335. In the arclength material parametrization its two pairs of opposite axis marks give an absolute quarter-shift lower bound .51840470471498. This is a different curve from the 49-mode waist in R1402. Its sufficient diameter ceiling for the same four marks is 2.5920235235749.

The periodic sine-Gordon construction starts at this full curve, has c=.18 and the fixed metric ds²+r0²cosh²(.18s)dq². The parameter s is the true normal-geodesic meridian distance. The second-form convention is the outward one. The independent Gram check differentiates the developed position and meridian tangent in the material angle. All three principal-curvature components are computed against the normal of that actual position. The end of the strip is s=.65.

| SG angular cells, quarter Fermi-angle cells, radial steps | Maximum Gram | Maximum actual curvature |
|---|---:|---:|
| 4096, 96, 130 | 5.1626481e-11 | 3.15116293346 |
| 8192, 192, 260 | 8.3887571e-12 | 3.15116293347 |

At s=.325 the finer calculation finds n between −3.1342516932 and −.4852397168, and max|m|=.0209277315. At s=.65 it finds n between −3.0842365701 and −.5008164098 and max|m|=.0406394765. Testing the pointwise second-form bound C=3.85 gives min_q [C|n|−Cm²/(C−|n|)]=1.9281431779 there. The long ring also fails the opposing interior-ball diameter check at the mark-based diameter ceiling. The sampled quantity 2+2 max |10X/D_max−N| is 10.29890605 on that ring. The first closed calculation therefore retains the shorter .12 collar.

The sources below are committed together in `computations/reverse_6b811939/ellipse_lp11/`. Run every command in that directory. These original source words are

| File | Git blob |
|---|---|
| d2_sg_lightcone.js | 864494f26aafd380ef98d6faf0d648e88aedb7e8 |
| ellipse_closed_xyz.js | cd41876feeb79e858e6ded1a6828164465317d45 |
| d2_sg_closed.js | 94034fa42472f65611f544943618a1139fa1fcb5 |

These are standalone Node modules. Run

```sh
node d2_sg_lightcone.js ellipse '{"nu":4096,"Q":96,"native":8192,"vmax":0.24,"depth":0.65,"steps":130,"keep":true,"auditStride":2}' /tmp/ellipse-open-coarse.json
node d2_sg_lightcone.js ellipse '{"nu":8192,"Q":192,"native":8192,"vmax":0.24,"depth":0.65,"steps":260,"keep":true,"auditStride":2}' /tmp/ellipse-open-fine.json
node d2_sg_closed.js '{"N":115,"Q":30,"rad":10,"J":5,"steps":32,"height":1.10,"amp":0.85,"speed":1.72,"keep":0.12,"blend":0.63,"curv":0.4,"diameter":4,"auditN":430,"auditQ":100}' /tmp/ellipse-base.json
```

On the whole sphere the same open waist strip is followed by a full Cartesian transition and a planar polar disk. The cutoff carries its first two derivatives through the position blend. Clamped quintic radial controls leave the open waist strip and polar core intact. The meridian metric during design is the specified quarter-angle trapezoidal mean of the squared coordinate tangent lengths. It equals the analytic SG metric within the protected waist. The independent learned-word audit retains the design angular rule when sampling the metric at new radial coordinates. At higher SG resolution the geometrical solver approximates the analytic SG germ again. The exposed numerical 2-jets there come from that analytic germ's equations, with separate independent Gram audits of its angular position derivatives.

The cold nonlinear least-squares solve completed all 32 updates. Independent 430 by 100-quarter-angle sampling gives maximum Gram .1008310281155711, maximum curvature 4.014992007205912, diameter 2.5911588723916115, curvature times diameter 10.403482162053002, four-mark ratio .20006673856956447, and minimum material area ratio .9765874997. The Gram peak lies at parameter .116279, beyond the protected SG collar. The two principal-curvature constraints and the size requirement both matter.

A second numerical design optimizes the actual two Gram eigenvalues, the two signed generalized shape eigenvalues, and the centered radius with a common set of Cartesian controls. Its full cold extensions are d2_sg_export.js (2b171e0631b49e363b100bebacbb049e879f4240), d2_sg_minimax.py (ee82e031a7cd813fe7d07cbf453caedecb605f80), and d2_sg_verify.js (5323f72e949c9f5aaa86c76d6f250183492eaf1c). The Python solver uses NumPy and SciPy. An operational run with 32 requested updates stopped when its native process exited with code 137, after persisting eleven updates. The eleventh word at the new design resolution had Gram .03369847491, curvature 3.813395449, and diameter 2.568496419. An independent cold replay of all eleven updates reproduced the same 252 controls. The fixed-Q44 metric and the resulting whole position at 490 by 104 quarter-angle samples give Gram .034004918047550944, area-weighted RMS .022103007918733982, curvature 3.860856170589801, diameter 2.568499784262399, curvature times diameter 9.916608241228056, and four-mark ratio .2018317104370913. The Gram peak occurs at radial parameter .90408163. The original persisted runtime word was identified by Git blob 34573b789eb701679616b270f7eeb493d3b6d876. No numerical output word is added to this directory. The commands below regenerate all 252 controls from the stated cold start. The actual eleven-step runtime was recovered and compared byte for byte with the independent V8 run: its exact 6,517-byte JSON word with no final newline has SHA-256 `3dad480e098d060eb50a6740ec527405fdf147a8d85a1fa4ef52d8235d2b48d8`. The 5,567-byte `JSON.stringify(x)` of its 252 controls has SHA-256 `dfa1d16883ef1f4bad63e0b3bd8308ae9eda0443040890b014621b49b9913237`. The new angular rule of 44 is a change of metric during design.

```sh
cfg='{"N":195,"Q":44,"rad":10,"J":5,"height":1.10,"amp":0.85,"speed":1.72,"keep":0.12,"blend":0.63,"auditN":490,"auditQ":104}'
node d2_sg_export.js "$cfg" /tmp/ellipse-grid
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python d2_sg_minimax.py /tmp/ellipse-grid /tmp/ellipse-base.json /tmp/ellipse-lp11.json 11 .34 8 .002
node d2_sg_verify.js "$cfg" /tmp/ellipse-lp11.json
```


## One normal-offset diagnostic on the same eleventh word

The additional `d2_sg_inner_support.js` source keeps the same Cartesian position and samples a single positive diagonal matrix A across the entire reflected surface. On 248 radial by 72 quarter-angle stations, at tau=.258, A=diag(.5554375903,2.0852725620,.3592898477) has sampled min <A(X−tau N),N> = .3011774822 and minimum normalized support .5190418293. This is the finite test used by the existing normal-flow criterion (R723 and R1361); it is not a new reach proof. The measured C*tau is about .9961, so both continuous curvature and support enclosures remain necessary.

```sh
node d2_sg_inner_support.js '{"N":195,"Q":44,"rad":10,"J":5,"height":1.10,"amp":0.85,"speed":1.72,"keep":0.12,"blend":0.63,"auditN":248,"auditQ":72,"tau":0.258}' /tmp/ellipse-lp11.json
```

## Complete source receipt

All seven source files are self-contained apart from Node built-ins and Python NumPy/SciPy. The following SHA-256 values hash the exact UTF-8 source words; they are distinct from historical numerical-output receipts.

| Source | Bytes | SHA-256 |
| --- | ---: | --- |
| d2_sg_lightcone.js | 7789 | d52adca6f882114ed3cc713b51ac6489c6eae68c6100e8a6d593ce4c3e6a3864 |
| ellipse_closed_xyz.js | 10025 | 1782280c6a2ab70f004398d701a56d6df76df0ff16c4efb288e706a947132ee9 |
| d2_sg_closed.js | 2964 | d4f9b0773ff826a5a4640e60890045faf0076ca62642d8165609105e1dcedcd3 |
| d2_sg_export.js | 593 | 276e6c3ab93de0fa9ce701ae2ed718005ae0637565ea492856a925f7066caa42 |
| d2_sg_minimax.py | 6004 | cc7d81fb0e312f095da8b8a0e934275f275655693cebf6c2987918d30aef1ca9 |
| d2_sg_verify.js | 365 | 00d786af8d722535954b6a6a2a3863295e01c31497543d31e163f768ccbd181c |
| d2_sg_inner_support.js | 1944 | 277931228f04b11d121767f760989180657e25957d0518aea53a391e1564b074 |
