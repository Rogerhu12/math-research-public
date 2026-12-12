# R2458. A finite physical jet test of the two cell potentials with both parities

Use the two R2410 potentials on the **entire** finite defect at a fixed slow label. Include both sine and cosine modes for every nonzero frequency up to the square cutoff $m=0,2,4,6$, with one of each sign pair. In the program the array named odd now contains both parities and the separate even placeholder is zero. Use both periods of R2346, the pointwise mixed completion of R2406, and the two R2410 grids. This is a trial of actual jets of the position near a label, with no slow interpolation of the solved potentials between labels.

**How to realize the new jet.** Fix the Fourier-interpolated solutions $w,Z_1,Z_2$ on the inverse phase torus. At the chosen slow point freeze the coefficients of the torus change $T$, including its two amplitudes and mixed curvature. In a neighborhood use inverse phases
$$
 \chi=T^{-1}((u,v)/h)
$$
with the actual slowly varying characteristic phase functions and arbitrary constant fast offsets. Add the position
$$
 -10^{-9}\big(w(\chi)N+h Z_1(\chi)X+h Z_2(\chi)Y\big)
$$
where $N,X,Y$ use the slowly varying normal and dual frame of the compressed carrier, as interpolated in the original construction. The original wave in this sum continues to use its full slow data. For the new term compute $R=D\chi=(DT)^{-1}D(u,v)/h$ and
$$
 \chi_{ij}=(DT)^{-1}\big((u,v)_{ij}/h-D^2T[R_i,R_j]\big).
$$
Combine the Fourier derivatives and all frame terms by the product rule. Use the complete quadratic metric increment and recompute principal curvatures from the new first and second derivatives. Thus the final column pairs below price the nonlinear positions, including the change of normal. Each offset defines a local jet. The table takes maxima over the $123^2$ inverse labels after training the potentials at $41^2$ and uses the full unit correction at degree six.

Take R2399's two annuli, compression and smooth wave limiter. At unit strength, the labels for each annulus are the largest raw R2151 error on its core, the largest on its transition with taper above .15 and a fixed interior probe (zero-based radial index 52 and angular index 26). Entries are **ppb against the full original initial metric / maximum absolute curvature**. The objective of the cell fit itself was against the tapered target. The physical test adds the remaining target difference back.

Time|Wide core|Wide transition|Wide interior|Narrow core|Narrow transition|Narrow interior
---:|---:|---:|---:|---:|---:|---:
0.0078125|0.030041/2.5459|2.071853/1.2354|0.020105/3.5491|0.025228/1.8854|5.625594/1.8227|0.032475/3.5175
0.0625|0.007929/2.3182|0.005991/2.3228|0.003773/3.9669|0.008314/2.3007|0.006313/2.3015|0.004392/3.7886
0.1875|0.029631/1.4083|0.032609/1.4039|0.005361/3.3977|0.026938/1.4528|1.656452/1.3139|0.007761/3.3395
0.375|0.033661/1.2928|1.124671/1.2110|0.003378/2.7472|0.007737/2.3311|1.381449/2.0710|0.006951/2.7005
0.51953125|0.005419/2.4481|0.004397/2.4432|0.010460/2.2119|0.012866/1.4890|0.004537/1.4831|0.009445/2.1523
0.8125|0.011358/2.2297|0.262960/3.0825|0.002217/2.2448|0.007434/2.9618|0.847720/3.1129|0.012530/2.2259
1.0|0.062251/3.6141|0.080526/3.6418|0.029715/2.6636|0.248404/3.6786|1.260858/3.6943|0.041404/2.6747

At $t=1/16$ all six metric tests now fall below .01 ppb. The two interior curvatures exceed 3.7. At .51953125 the wide interior gives .010460 ppb even though both original maxima are reduced below .00542 ppb. The joint curvature and metric target still needs work even at these isolated probes. The reported offsets need no extension across probes for this calculation. For a whole annulus the slow variation and derivatives of the recovered fields have to be paid as well.

Use the [source](https://github.com/Rogerhu12/math-research-public/blob/6deb6f0b23913adb86145492153c594f53e0e230/.github/workflows/larger-6b811939-finite-cell-reconstruction.yml) at [run 48938119437](https://github.com/Rogerhu12/math-research-public/actions/runs/48938119437). The same run also includes the $75^2$ smaller phase grid and strengths .4 and .12. Section, time and SHA-256 of the corresponding finite-wave JSON

~~~text
0 0.0078125 0189fcbd6c37f9814dac5bc375c9b09837356d98f4342c326e1676dce5541454
1 0.0625 2fd9baaf797fe5649d56d74a2269e16f4497caed22ce85cc5ef679b212b0fe17
2 0.1875 a39761a20ee36be0902dc8c4af3abdca8949c90807b406416b3ace5e5db32ef3
3 0.375 a8aa23c049653cb6452b24b08befa6f4ffd888ac70a8e0d1b9f5e5a82c28b3f4
4 0.51953125 30113c756b018bf8c455a2b7348e1f64648ced39f65d3c9f3f74f36e0d7a78bf
5 0.8125 79377ba908ca8abb40e50d948f4e46f897ae7544c9c6f5250febb2eac30dacb5
6 1.0 1e34178d7119dc0117bfca3b372f8652cac236b38c0a3889891a6cfcab44d0b0
~~~
