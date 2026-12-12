# R2470. A compact physical rim correction on both sides of the actual seam

**Compact physical correction.** A uses R2438 section 1. B uses R2426 section 2. Retain all three layers in each predictor with their actual radial gradings and all cubic time nodes, including the original initialization of that row. Fix the induced metric of the resulting initial position separately for each case. Fit a new independent position at each indicated positive time. All sections keep the actual R2151 baseline at the evaluation time.

Use the R2162 joint two-patch quintic space on the last fraction $w$ of both radial intervals, with the physical two-jet identification at the common rim. For a chart of length $R$ the knots before the supported interval are $jR(1-w)/4$ for $0\le j<4$. Add the $n+1$ knots
$$
 R(1-w+w(s+.39\sin(\pi s)/\pi)),\qquad s=0,1/n,\ldots,1.
$$
Suppress the first and last nine radial coefficient rows of the joint space. The first possible nonzero degree-five clamped basis on either side begins at knot index four. Hence the new position is identically zero exterior to the chosen support and matches there through order two. The dummy scalar constraint lies on a zero column. Run ten reweighted R2366 steps with all prices outside this band set to zero. Use five probes per cell offset .5. Each pair below reports the **whole supported band** peak on the two audit grids at seven probes per cell, offsets .317 and .894, with the angular order increased from $3L+5$ to $4L+9$ and both axes retained. Errors are physical relative spectral ppb.

Section|.51953125|.622|.776|1
---:|---:|---:|---:|---:
0|0.043218/0.044029|0.054339/0.057864|0.067919/0.072492|0.089278/0.095698
1|0.022809/0.022951|0.034680/0.034661|0.041510/0.041813|0.022944/0.023151
2|0.021507/0.021403|0.039578/0.039652|0.047637/0.047569|0.035872/0.034427
3|0.044773/0.045350|0.054934/0.055792|0.070380/0.071736|0.091879/0.097234
4|0.015083/0.015254|0.017051/0.017009|0.024502/0.024081|0.031365/0.031390
5|0.059899/0.059216|0.019701/0.019260|0.029464/0.027674|0.036702/0.036806

Sections 0–2 are A and 3–5 are B. Within each triple the $(w,n,L)$ are $(.04,28,34),(.04,70,56),(.115,116,76)$. At time 1 before section 1 the two values are .338674 and .337217. The new shoulder-side maxima are below .00873. Both new disk maxima move to normalized radius between .9603 and .9605, close to the outer support cut. In section 4 both disk peaks likewise move to this range, from original band errors .278489 and .278455. The shoulder maxima now fall below .00751 there. In section 5 the two disk contacts move to .8856–.8858. Including a longer transition by itself does not guarantee a lower peak.

All sampled absolute principal curvatures are below 3.01984. Outside the band there are only four large cells on each side. The exterior data there are sparse lower witnesses for the whole-sphere maximum, already above .209 at the end of section 1 on the second grid. These are independent finite probes, with no estimate for other times.

Use the [program and inputs](https://github.com/Rogerhu12/math-research-public/blob/249b8d2ababb6ec944f28abbb48fbca79381a3d1/.github/workflows/larger-6b811939-free-coupled-shoulder.yml) and [run 48938889707](https://github.com/Rogerhu12/math-research-public/actions/runs/48938889707) and regenerate layers as in R2438 and R2426. In order, section, coupled-state.npz SHA-256, artifact ID, ZIP SHA-256

~~~text
0 1b942a3abcb250eee2df97ca675c49189ee08b3c3ae062e0cce9ed283c757dab 16603000090 ff47fdd5ce3766771e41a904b0b453949bbf697cae839f114930d02e9abaaab9
1 3a8c8043dd4e1f8934585ca982215dbdad430fbaf947a9686cbbb9c9b17eb472 16602512206 047d90d9ce5a8676723df753b8c43eb47f223660aab13a379c9bf8ab7b45c127
2 aae182b4cf7c94ee09a9e8787f9214e4520e56df3652d44b861b0af17e384201 16602806729 7f0048677d243dd83b409fb3c4515f0af87614fa26a8f5c104f6e6416455f3f2
3 f441915539383bae651f352b113b616323e13398530209fb3dc6d976b5632c14 16602371793 0b71143e1170043bb2e70a278d2f5c405ccfdbac4bbbd263037e3103d29399cc
4 83ac66c96a32d368b4c5ba419026ce8911a755e73f3d0ab7419a1c61d9a3f3c4 16602218653 6cb662665d522a2e13628114caa78baed29248c46cf5aca607567c720dbaed62
5 ec7096988196e5433334daa838413df5dbbffd15279f09a81f1716d66c298e54 16602383094 192c95f66cdbd1b47e523ed3a5be5723c5138560f384c955aff493245b17a1a6
~~~
