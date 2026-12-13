# R3320. A whole-sphere Cartesian test at the free terminal position

Keep $P=Q_6F+C$ and the initial metric of R3116. We seek an actual change in the marked endpoint that admits a full signed comparison to $P$. Use the three Cartesian components of R3144, including the five polar columns. Let $U$ denote the single selected field. In time use $P$ up through knot 391 and interpolate the additional displacement from zero to $U$ on the last clock interval. One may also use any of the earlier corrections vanishing at the first end of this interval and satisfying their own geometry tests there. This is a separate choice from using the R3288 height and label fields on that last interval.

## Generation and tube test

For any initial orthonormal frame write $T=dP$ and $D=dU$ at the terminal point, with $D$ in nanounits. The price matrix in ppb is
$$
 R(U)=10^9(T^TT-I)+T^TD+D^TT+10^{-9}D^TD.
$$
At a new linearization use $T+10^{-9}D$ in the linear term, keeping the quadratic remainder for a line search. Train at two shifted samples per R3140 level-two span with phase $.467$, in addition to the boundaries, supplement and contacts. In particular include the R3316 coordinates $.014378905152811506,.023134275446070218$ and $.8884035735707169,.8899652022075586$ on the two axes. Use the R3288 iteration with penalties $.05,.005,.0005$ on successive Jacobians and the actual Cartesian derivatives in the quadratic term. The penalty on each component uses $10^{-5}$ times the squared value and $10^{-7}$ times the squared gradient. Check the linearizations on an independent signed variation of the current vector. Rank geometrically rescaled candidates using $R(U)$ itself. Include the largest trial steps $1,7/8,3/4,1/2,1/4,1/8$ and zero on the segment from the previous vector to the attenuated proposal. The final comparison of retained nonzero candidates uses both R3204 grids and a third grid $(519,247,.691)$.

Verify the selected binary coefficients independently. The tensor bound is the R3140 difference bound, using the three Cartesian components together. Use the polar limits for $U_q/r$ and both nonradial Hessian entries and include the cutoff derivatives on the polar rows. In the notation of R3220 use the layer of time index 2 and allow each R3228 cap on its original full slab. Take the minimum with the R2253 cap before the R3192 transfer to $P$. The old disk bound is unchanged. On every native root let $p,d,h$ be the resulting upper bounds on position, differential and covariant Hessian of the new field in nanounits, in the $F$ metric. With $m=.99999999$, $B=d/10^9$ and $C=h/10^9$, require
$$
 \frac{k+(C+6.4B/(m-B))/m^2}{(1-B/m)^2}+10^{-9}<3.02429,\qquad
 p<100,\qquad 1.00001d<7400.
$$
Here $k$ is the local old bound on $P$. This is R3220 with a tighter size constraint. The coarse price $2.035+2.001l+l^2/10^9$ for $l=1.00001d$ is below $20000$ ppb. During generation one may search for the largest admissible dyadic multiple through denominator $2^{24}$ and rescale downwards. Only the passing test of the final binary file itself is used in the proof.

The inequalities persist under multiplying $U$ by any number in $[0,1]$. The R3220 tube argument therefore proves reach $>.330655>D_0/10$ throughout the last interval. The final displacement in the original material labels changes by less than $10^{-7}$. The two endpoint witnesses from R3116 give $\delta_{\rm mat}>.6636543>.2D_0$ and $\delta_{\rm E}>.0653543$ by the triangle inequality.

## Two-sided comparisons in the original metric

Repeat R3236 at the single time $1$. Use slab 2 of the native shoulder and disk representations with the last time weight vector, retaining the separately stored initial surface columns. The entire R3196 polar construction still applies. For the base and corrected endpoints use the same chart cuts and signed material directions. On each of the 800 shoulder and 497 disk strips go through all 72 angular spans. Check membership in a native strip from its closed endpoints before using its formula. Compute the old and new coframes, with the unscaled additional fields read from the screened file.

The R3236 modal reconstruction now has only two changing coordinates. Use reproduced degrees $2d,28$, with $2d+5$ and 37 nodes. In the R3148 signed comparison subtract $.57$ times the initial Gram perturbation after whitening. The stopping threshold corresponds to $.572$ ppb. Keep actual upper estimates at every stop including those that exceed this threshold. The arithmetic and approximation bounds continue to use R3196. There is no temporal interpolation loss at the terminal node.

For a lower bound let $V$ be the computed whitened difference of the Grams in ppb, and $G_0$ the whitened initial Gram minus identity. Write $e,e_0$ for the respective operator error bounds in their own units, including conversion and all arithmetic up through node evaluation. The program uses the larger signed reconstruction input error for $e$. The true relative norm at the node is at least
$$
            \frac{\|V\|_{\rm op}-e}{1+\|G_0\|_{\rm op}+e_0}.
$$
Indeed one can use an extremal unit direction for the computed matrix. The denominator is bounded above by the triangle inequality, and a negative lower estimate needs no comparison. Take the largest such bound after the extra $10^{-6}$ ppb subtraction for evaluating the scalar expression. The stored node indices specify the actual Lobatto coordinates, independently of the printed decimal approximations.


## Full terminal price and a missed disk contact

The [program](https://github.com/Rogerhu12/math-research-public/commit/29578a617925e618e9191c807e67e023a644086e) ran in [job 151133653064](https://github.com/Rogerhu12/math-research-public/actions/runs/49130948045/job/151133653064). The selected field comes from the first linearization. The admissible fraction before the additional binary rounding backoff was $.06823807954788208$. For the selected vector the geometry test gives curvature below $3.024266$, size below 100 and converted differential below $641$ in nanounits. The R3204 shifted, partition and third-grid tests for $P+U$ were below $.655420,.714560,.724238$ ppb, respectively.

Here are outward roundings of the rigorous results at the terminal time in ppb. The lower column bounds the absolute price from below. The upper columns are separate bounds for the two signs on the full chart.

Position | Chart | Lower | Contraction upper | Expansion upper
---|---|---:|---:|---:
$P$ | Shoulder | .62978021 | .571981 | .633513
$P+U$ | Shoulder | .61341883 | .571966 | .616914
$P$ | Disk | .74525380 | .750231 | .741778
$P+U$ | Disk | .74230506 | .731868 | .752355

In particular the shoulder has a strict drop of its actual maximum. The **disk** determines the true terminal price of both positions. The old lower contact is on disk strip 231, radial node 12 in degree-36 reconstruction, sector 29 of the 72 longitude spans and angular node 13. Its approximate physical radius and angle are $.52043017064,.63898011158$. At the full new step the disk lower contact is on strip 253, radial node 36 in degree-32 reconstruction, sector 34 and angular node 20, near $.59197746291,.75456744770$. All indices start at zero. The first lower contact forces contraction since it exceeds the global expansion bound. The second forces expansion by the corresponding contraction bound. The new disk lower estimate exceeds even the largest of the three new finite estimates. The upper and lower intervals for the two absolute prices overlap.

## Two certified choices that strictly improve the terminal supremum

Write $M(Y)$ for the true terminal relative Gram price of the surface $Y$ over all labels and directions. For an initial unit direction the differential square cost obeys
$$
 j=10^9|dU|^2 <641^2/10^9<.000411.
$$
The signed contraction at step $r$ is at most the convex combination of the two contraction upper bounds plus $r(1-r)j$. Expansion needs no extra term. In particular $r=19/64$ gives
$$
 \begin{aligned}
 M(P+rU)&\le\max\{(1-r).750231+r\,.731868+r(1-r).000411,\\
 &\hspace{72pt}(1-r).741778+r\,.752355\}<.74494
 <M(P).
 \end{aligned}
$$
This choice involves no similarity.

A stronger change uses the full Cartesian field. Let $q=-.0102/10^9$, and let $u$ be zero up to knot 391 and rise linearly to one on the last interval. For $0\le s\le1$ use the entire position
$$
 Z_s=\sqrt{1+suq}\,(P+suU).
$$
At $s=1$ the two signed terminal upper bounds become
$$
 (1+q).731868-10^9 q,\qquad (1+q).752355+10^9 q.
$$
Both are below $.74216$. For every terminal label and direction the signed expansion at $Z_s$ differs from the linear interpolation of the values at $P,Z_1$ by
$$
 s(1-s)\{q(e_0-e_1)-(1+sq)j\},
$$
where $e_0,e_1$ are the expansion errors in ppb at the **unscaled** endpoints. Both have magnitude below one, so the absolute difference is at most $.000412s(1-s)$. Consequently the actual maxima satisfy
$$
                M(P)-M(Z_s)>.00268s
                 \qquad(0<s\le1).
$$

Reach at every time is at least $\sqrt{1+q}\min(.3308,1/3.02429)>.330655$. Scaling a final map by $\lambda=\sqrt{1+sq}$ gives either displacement at least $\lambda$ times the unscaled displacement minus $(1-\lambda)\|X\|_\infty$, by scaling both sets or both marked positions before comparing to the unchanged initial surface and optimizing over rigid motions. R2194 gives $\|X\|_\infty<1.654$. Thus $\delta_{\rm mat}>.6636542$ and $\delta_{\rm E}>.0653542$ throughout these choices. The terminal mesh at prescribed labels is obtained directly by adding the R3140 Cartesian vector and applying the displayed factor.

These strict improvements concern the terminal supremum. The last interval has the tube test throughout but has not been priced to this precision at interior times. All choices here still miss $.01$ ppb at the terminal time. For example, at the second disk contact the scaled full step retains an expansion above $.732$ ppb.

[Artifact 16684130041](https://github.com/Rogerhu12/math-research-public/actions/runs/49130948045/artifacts/16684130041) gives the following SHA-256 values.

* `terminal-vector.npz` — `d8a1a31c1d14738348afab4ac47f76a039eb8d8495e25091ec7f9ba7d78a86fd`
* `terminal-fit.json` — `3d6bf6c10563f10ab3e14bf92fea06df5399007d4eaf457759720f1bedc5e74c`
* `terminal-direct-0-complete.json` — `cbd70ac1d62aa400848b6584e12f20d8e35b855498a6acd66d30925f86e6e81f`
* `terminal-direct-1-complete.json` — `8cc15a410727056141224999f0c021aaff15a9e43246c115787b5c2a4c0a3619`
