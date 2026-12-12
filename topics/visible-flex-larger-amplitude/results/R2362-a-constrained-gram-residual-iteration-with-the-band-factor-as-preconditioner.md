# R2362. Test the unregularized linearized metric with a full band preconditioner

**Six physical checks.** The residual iteration here minimizes weighted linearized Gram error without including the band damping in its objective. The factorization is used as a preconditioner. For the first two times in each group freeze the actual R2230 section 0 initial sphere as in R2266. For $5/256$ use R2151 itself with its original reference. Each comparison between resolutions uses the same respective metric. These are separate section tests.

Let $B$ be the weighted physical derivative and $S$ the constrained inverse of its damped normal matrix using all eight block diagonals and the single waist constraint. For the current remaining right side $q$, take $v=-SB^Tq$, subtract projections onto previous vectors in the inner product of their images under $B$, and normalize by $\|Bv\|$. Then subtract the signed projection of $q$ on $Bv$ and accumulate its coefficient on $v$ in the position correction. Check the residual against direct reapplication. Stop on a projection smaller than $10^{-4}$ times the starting residual norm or on the prescribed limit. Use curvature-independent search steps with exact quadratic defect reprojection. After eight Frobenius steps increase the weighting exponents to $2.4,2.9,3.5,4.3,5.1$.

|Moving counts|Time|Peak after 3|After 8|After 13|Final RMS|Max dimension|Final curvature|
|---|---:|---:|---:|---:|---:|---:|---:|
|155,107,56|0.31640625|1.632411|1.632101|0.738471|0.256794|3|2.877129|
|155,107,56|0.703125|0.662306|0.662306|0.432411|0.251091|2|2.877130|
|155,107,56|0.01953125|0.634103|0.634101|0.374077|0.183674|2|2.998050|
|219,148,69|0.31640625|1.133257|1.081805|0.578382|0.195951|3|2.877130|
|219,148,69|0.703125|0.667228|0.667228|0.432444|0.243094|2|2.877127|
|219,148,69|0.01953125|0.670527|0.670540|0.369299|0.175218|2|2.998111|

Metric columns are ppb on independent seven-probe grids with shift .177. The dimension refers to the primary linear solves. The cap reaches 26 but at this stopping criterion no primary step used more than three directions. The second resolution still leaves $.432444$ ppb at $.703125$ on the R2230 input. Hence merely dropping damping from this sampled objective gives no observed approach to $.01$ ppb at the tested dimensions. There is no lower bound here for longer iterations or different spaces.

[rebuild.py](../scripts/r2362/rebuild.py) prints the program from the tracked inline source at `346af8a0dec3c00f3aa2fec763bc73301969db0d` with explicit line edits. Fetch this commit when using a shallow checkout. Use the R2162 environment and SECTION 0 to 5. [Run 48925002563](https://github.com/Rogerhu12/math-research-public/actions/runs/48925002563), ZIP identifiers and SHA-256:

~~~text
Krylov3 0 16597016423 f7bb85cab504eff3afb98b31fdfeb14ccbf5f458627aef069c56bf19b7045064
Krylov3 1 16597260665 68c078b5c19a3d5fc5c618bdf49b7ee543a7433fecffb8dbd94ccb94effc5a8a
Krylov3 2 16596612594 01533b2a41e2677ba14d488f9c6ea196166c2d1ccf515f983abe60aac314ef8b
Krylov3 3 16597392324 9417d0322dc36a0b83f918d97066577763183d252b3c57bb1e91f2236042496f
Krylov3 4 16597006257 631965865f0c920ff010aecf65b655e9b73fd459fd2e6f39f5d5eb965687a02d
Krylov3 5 16596748659 4b31465fd2e9565595974d3f87a7ce02450b8e39279596b9f393d5c567fd70bc
~~~
