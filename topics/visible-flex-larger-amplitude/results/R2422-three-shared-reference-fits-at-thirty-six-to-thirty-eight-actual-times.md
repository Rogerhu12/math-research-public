# R2422. Three shared reference fits at thirty-six to thirty-eight actual times

Start with the R2246 Tile 3 physical embedding and add a shared normal-tile adjustment at zero. Add simultaneously independent moving XYZ fields with the waist constraint. This experiment uses a wider set of times than R2354. Each of the three rows defines its own new first form by the actual adjusted initial position. Compare every other position of that row only to that form. The rows are **separate designs**.

|Shared counts|Moving counts|Knot grading|Positive times|Peak ppb|Where in time|At .703125|At .776|Maximum RMS ppb|Maximum absolute principal curvature|
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
|21,14,12|126,84,49|.71|38|.658076|.05903937|.595476|.427979|.150619|3.019940|
|18,12,13|126,84,50|.605|36|.554595|.70336832|.554425|.335187|.089451|3.018897|
|25,17,11|125,85,49|.829|37|.691168|.06282669|.643216|.478447|.146333|3.015081|

Each time list contains $(1-\cos(\pi i/n))/2$ for $i=1,\ldots,n$ and six additional exact inputs $.015225383132953851,.31640625,.703125,.622,.776,.51953125$. Use $n=32,30,31$ in order. The second row places a cosine time very close to $45/64$. Both times retain a broad-scale discrepancy. The maximum of each other row has moved into the early motion. Initial position shifts from R2151 measure 81.082, 69.385, 73.290 microunits respectively. For the second row the largest measured shift across all phases is 76.432 microunits.

**Procedure.** Use the inherited cubic time predictor, two individual damped position steps and the complete eight-block Schur solve with the shared shape columns of R2354. All three cases returned ten joint updates. The pointwise weighting exponent progresses through $2,2,2,2,2,2.1,2.3,2.55,2.9,3.45$. Each time also receives a weight according to the ratio of its mean squared residual to the ensemble mean, with a .12 additive floor on the ratio and clipped factors. Include the linear curvature rows and test the actual nonlinear cost including successive reprojections through at most six orders per trial step. Train with four radial probes per cell at .5 shift and audit with seven at .173 shift with $4L+9$ interior angles plus axes. The table reports independent spatial samples at the stated times. It provides neither a continuum bound nor a new level of a frozen-reference sequence.

[Source reconstruction](../scripts/r2422/rebuild.py) prints the program by exact line edits of the inline program at commit `ee1c919d78fcd853b316e0a4645d128f58fb9a76`. Fetch that commit if necessary. Run in its environment with SECTION 0, 1 and 2. The starting state and digest are specified by inputs[0] in the program. Regenerate it as R2246 section 3 if needed. Inner NPZ SHA-256 in order and [public run](https://github.com/Rogerhu12/math-research-public/actions/runs/48924816473) ZIP IDs and SHA-256 follow.

~~~text
25529e2544266999392b809beaf2328301e40b225bbc19694a7e3083ce7fc739
9ba6c5cdfa1e6d6daed21d67146c5d1f81e55fe255ef2f6c3767553fe9bbcf32
3bc2ef59245dc96f54075fe28376d5d0aa5b256e9e37c7ffdd472cf319aa500b
Harvest 0 16601190409 e51d1837c835294e84dd480f25b79a770baf64f01d439160a559514c47f2637a
Harvest 1 16600091326 387f5d3c1193df707db5854193a3424863223cde59b165dccdcba4a5d7d28547
Harvest 2 16600148487 2147852b0b836160dfeafdaf3b8f03a9e49f6a631442b1368f73fa439bb50ca0
~~~
