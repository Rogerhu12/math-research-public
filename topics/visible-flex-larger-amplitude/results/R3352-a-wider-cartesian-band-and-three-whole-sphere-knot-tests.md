# R3352. A wider Cartesian band and three whole-sphere knot tests

Keep the exact R3236 arrays at knots 13 through 26, with zero at 9, 32 and outside. [Run 49136079978](https://github.com/Rogerhu12/math-research-public/actions/runs/49136079978) adds eight R3320 fields. At each knot take one 84-iteration spectral proximal step from zero with regularization $.05$. All eight full vectors pass R3220 with the R3216 caps on $[0,1/16]$, curvature below $3.022827$, size below $19.14$ and converted differential below $2941$ in nanounits. This gives reach $>.330655>D_0/10$ for arbitrary attenuations in $[0,1]$ and affine interpolation between consecutive vectors. The initial metric and both terminal witnesses persist.

Take the larger R3144 control price across grids $(567,264,.331)$ and the level-two partition with three shifts at phase $.271$. Minimize the maximum, breaking ties by least sum on each side, using factors $0,1/4,1/2,3/4,7/8,1$. This selects $(1/2,7/8,7/8)$ at knots 10–12 and $(7/8,7/8,7/8,3/4,1/2)$ at 27–31. The corresponding prices below $.876234,1.101353$ ppb on intervals 9–12 and 26–31 concern only two finite grids with rounded products. For the actual motion retain the exact scaled arrays from both archives, including knots 13 and 26.

## Three knot replacements

[Run 49137933015](https://github.com/Rogerhu12/math-research-public/actions/runs/49137933015) applies R3348 at knots 12 and 27 with the selected $7/8$ choices on 800 shoulder and 497 disk strips and 72 angular spans. The old R3344 motion agrees with $P$ at both knots. At 27 its shoulder witness uses strip 442, radial node 10, sector 46 and angular node 13 in the R3320 convention. The **actual whole-motion error of R3344 therefore exceeds $1.36595682$**.

Knot | Old lower | New lower | New shoulder upper | New disk upper
---:|---:|---:|---:|---:
12 | .98014180 | .75775233 | 1.100972 | .576352
27 | 1.36595682 | 1.08707810 | 1.101000 | .700180

At knot 19 use [a separate refinement](https://github.com/Rogerhu12/math-research-public/actions/runs/49136707964). Quarter the first eight meridian spans of R3144. Insert the new knots into the R3236 field and double the angular resolution from 72 to 144 on the first 40 free meridian control rows of each component. Subsequent rows use the subdivision matrix from 72 spans. Take the better of the initial vector and two proximal fits on three grids. The resulting second fit is saved as a binary vector $V$ in the full space, so any insertion rounding is included in the R3320 verification. The R3216 geometry test with the R3220 bounds gives curvature below $3.022838$, size below $21.18$ and differential below $3545$ in nanounits.

Run the R3348 chart test with 144 spans and absolute angular derivative sum below $552$. The 824 shoulder strips give contraction and expansion below $1.096238350,1.119025983$ respectively. The 497 disk strips give $.844815,.731520$. A lower contact on shoulder strip 161, radial node 9, sector 24 and angular node 17 exceeds $1.11035095$, necessarily in expansion. The three test grids had found at most $1.107811$. With $D=10^9$, scaling $P+V$ by $\sqrt{1+q}$ for $q=-.011394/D$ gives an upper bound of $1.107633$ ppb. This improves the original $P$ price $>1.49281027626$ at that knot.

## Simultaneous activation

Let $A$ be the balanced R3344 motion. On each incident interval let $d$ be the normalized time distance to the chosen knot. Use the corresponding field $V$ with $q=0$ at 12 and 27 and the refined field and scale at 19. Put $b=(1-d)^{2^{28}}$ and use
$$
                   \sqrt{1+bq}\,[(1-b)A+b(P+V)] .
$$
There are no R3344 scale changes here. Before the similarity this stays in the same rootwise convex geometry test, preserving reach $>.330655$ after scaling.

Write $T=1.380489365626$ ppb. As in R3348 the price of $\sqrt{1+q}(P+V)$ is at most $1.107633+520000d$ by Markov's inequality, since $288\cdot1.509+144\cdot1.00001\cdot3545<520000$. The interpolation allowance per $b(1-b)$ is below $.049$ by
$$
 (1+|q|)(3430+3545)^2/D+|q|\,(520000+4)<.049.
$$
The actual price is therefore at most $T+b(520000d-.22)$. With $x=2^{28}d$ the excess is bounded by $e^{-x}\max(0,.002x-.22)<10^{-20}$. Thus $E<1.380489366$ on the whole motion. The three supports are disjoint and the R3348 endpoint choice still fits. This localized profile differs from the affine band above.

[Artifact 16686510683](https://github.com/Rogerhu12/math-research-public/actions/runs/49136079978/artifacts/16686510683) contains `wings-393.npz` with SHA-256 `adf598a71b3d4639aecd5c5c51ae9148cd47443e4cedc313ba6dd670f873ca0a` and `wings-393.json` with SHA-256 `badb0c1b841d1ded7f96ef697b70fd54b6fc6cd3cc474e813dde9709aeec0d64`.

[Artifact 16686741427](https://github.com/Rogerhu12/math-research-public/actions/runs/49137933015/artifacts/16686741427) has SHA-256 values `3b9bbe3f0be795aa52881598cd130555d367a6f3124a19d6a48b3f52b4b2c388` and `844654f3f72a5142661062c8a1151f17b0efac8493ea6bd589f61b223d6f5f4b` for the complete shoulder and disk files respectively.

[Artifact 16686098143](https://github.com/Rogerhu12/math-research-public/actions/runs/49136707964/artifacts/16686098143), `central-vector.npz` SHA-256 `16fb1e0cf3dd728a83155923fd55e6c2386e9d5a41389d4dcb57c9a0f58c35c6`.
