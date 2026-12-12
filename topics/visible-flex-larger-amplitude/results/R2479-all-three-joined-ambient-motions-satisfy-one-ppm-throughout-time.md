# R2479. All three joined ambient motions satisfy one ppm throughout the original time interval

For the three R2439 real position fields on the original R2151 closed sphere, the relative Gram error on the **entire** material sphere and fixed time interval is bounded by the last column below. All three fields preserve the same initial surface and fulfill the already established displacement and tube budgets. The original unmodified sphere has the sharper continuous R2259 bound of 7.400849 ppb.

| World cells per positive axis | Positive cells intersecting the chord ball | $\|DY\|$ | $\|DY+DY^\top\|$ | Continuous metric bound, ppb |
|---:|---:|---:|---:|---:|
|6|111|95.399371|164.683463|172.084322|
|12|714|205.940942|347.472287|354.873181|
|24|5121|495.941957|959.032242|966.433344|

Here $Y$ and its tabulated first derivatives use units of $10^{-9}$. On the finest independent grid the actual R2439 peak is 2.26758721 ppb. The derivative hull bound above also covers points between all tests and is intentionally more conservative.

**Joining independent runs.** For each of the 148 distinct readout clocks take the actual linearly interpolated coefficient vector of the slab that contains it. At a shared boundary take the left slab. Interpolate these prescribed vectors in time. Each global coefficient therefore lies in the convex hull of the original training vectors. The finest repeated coefficient vectors differ at the three boundaries by maxima .07811086, .00289836 and .01003874 in the table's units. The joining rule is needed. Every sampled global maximum occurred inside the first slab. The readout files also supply a binary64 approximation of the joined controls, with an explicit rounding reserve in the bound. Every path starts at coefficient zero.

**Integer enclosure.** Round each original vector in units $S^{-1}=2^{-32}$ and fold its control array across the three world mirrors with its original vector signs. On a cell, a coordinate derivative is a convex combination of $3\times4\times4$ active derivative controls, with the 3 on the derivative axis. For $c$ positive-axis cells and neighboring rounded integer controls with difference $\Delta$, the derivative numerator on denominator $126S$ is $30c(6/d)\Delta$, where $d\in\{1,2,3\}$ is the integer span of its clamped-knot denominator. Expand each endpoint by $180c$ for both rounding errors. The program forms interval entries of both $D=DY$ and $D+D^\top$ and uses maximum absolute row and column sums. All bound numerators are exact int64. Include every positive octant cell whose minimum squared radius is at most $1.805447^2$, by an integer comparison. R2371 puts the whole real body and its chords in that ball. Reflection preserves the norm. The listed derivative bounds persist under convex combinations across time.

Write $e=7.400849\,10^{-9}$. If $L,A$ bound the physical (dimensionless) derivative and symmetric derivative, the actual induced metric relative error is at most $e+(1+e)(A+L^2)$, by the finite Cartesian Gram formula. The code uses exact rational arithmetic for this last step, allows a small reserve for a stored held-time coefficient approximation, and rounds the final bound upwards to six decimals in ppb. R2439's two-point reach and displacement proof applies to this same path. These certificates settle the initial one-ppm test for the fitted fields. Achieving .01 ppb on a fixed physical design still requires further refinement and a stronger true-residual enclosure.

[Fixed code and exact input hashes](https://github.com/Rogerhu12/math-research-public/blob/627fbc16fd0c4a7f090bcd218ec7b454b64c5c52/.github/workflows/larger-6b811939-integer-world-derivative-enclosures-of-the-joined-ambient-motion.yml) · [Public run 48943533294 with the joined coefficient packets and full per-knot reports](https://github.com/Rogerhu12/math-research-public/actions/runs/48943533294). SHA-256 values of the generated NPZ and JSON follow.

| Level | NPZ | JSON |
|---:|---|---|
|0|`ed8f437f4795f7943c25d204028e2f9ba4459c9496b0d46352e0a953801fafe4`|`5a4d5a40de6aedd2b8646b5802f7038aa317208b4959ef96b95f7d35e666f567`|
|1|`cf6bb45615245877a7e230ec1a9aa442624dd9526c31af766ec36f59c7b44eac`|`79e836c25c14d3a2f029e6f97716c6ad537a6b9475c01af7f7da3100df2cbdf5`|
|2|`4de381c5e7345f67f6e321aa1353ae5efee80b37c982956ed61e93fe754457ba`|`4c65ef2a8bee0bdcc9a70ae46b540bc5310cc8817d13d8172f054502c2c9d022`|
