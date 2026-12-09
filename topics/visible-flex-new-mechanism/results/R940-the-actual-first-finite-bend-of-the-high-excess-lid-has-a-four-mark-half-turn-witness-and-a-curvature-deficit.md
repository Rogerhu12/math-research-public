# Finite bending of the outward annulus and a four-mark material witness

The fixed radial input is the [short, high-excess annulus](R940-a-short-high-q-two-mode-core-has-a-complete-outward-reference-with-meridian-excess-above-one-point-seven.md). Its height is 2.22270344546 and the meridian from radius .02 to radius 1 has length 2.7086299348. The calculations below give a separate non-axisymmetric surface and test its actual first and second spatial derivatives.

## World and material movie

Write the undeformed upper surface as $(x,h,z)=(r\cos\theta,h(r),r\sin\theta)$. For $a>0$, $d>0$, set $v=ad h$ and use the world coordinates
$$
 X=((1-\cos v)/a+x\cos v,\ \sin v/a-x\sin v,\ z).
$$
At the two planar ports this map is a Euclidean rigid motion. Add independent Cartesian position increments supported between the ports, using cubic radial splines and Fourier modes through six. Each increment has zero value and two zero derivatives at the ends of its support. All six position jets used for metric and shape are derivatives of these same functions.

On the lid the material movie is $R_{-\phi}X(r,\theta+\phi)$, where $R$ rotates about the vertical axis. The lower round shell has its fixed material registration. At the common circular outer collar these two definitions agree. The reference metric on the annulus is $(1+h'^2)dr^2+r^2d\theta^2$. Thus the largest relative spectral error over this particular movie equals the supremum over one static annulus. A permanent lower asymmetry is still required to separate the unmarked images up to rigid motion. The [outward-lid construction](R940-an-outward-annular-lid-can-keep-the-complete-rolling-ball-tube-and-its-half-turn-has-an-explicit-material-witness.md) specifies the separate geometry and image-motion interface.

## Result for the fixed first pose

The initial search retained 54 finite bends. The selected $a=.65,d=.94$ has inner-center horizontal offset 1.21365571 and height 1.50378359. Thirty-two accepted position changes reduced the relative Gram maximum from .672317 to .35008903 on the independent 32072-point check. The sampled world diameter bound was 3.38397791. At the run's original proposed radius .29013227, the extremal absolute focal ratio was 1.23691133 and the normal-ball penetration was .01234715. The first proposed diameter budget 2.89553 is smaller than an actual chord of roughly 3.236 from the fixed end to the opposite shell anchor. Reducing the free annular coefficients alone cannot meet that budget.

For a phase, let $X_i,Y_i$ denote the corresponding marked world positions. For any positive weights summing to one, weighted orthogonal Procrustes gives
$$
 L(w)^2=\sum_iw_i(|X_i-\bar X|^2+|Y_i-\bar Y|^2)
 -2\left\|\sum_iw_i(X_i-\bar X)(Y_i-\bar Y)^T\right\|_* .
$$
For every rotation or reflection and translation, the maximum over these marks is at least $L(w)$. Conversely, evaluating the maximizing mark displacement for the weighted best rigid fit gives an upper bound for the finite set's minimax. These lower and upper calculations concern actual paired material points. The upper bound depends on the sampled set.

| Phase | Weighted lower | One rigid fit, largest sampled mark |
| --- | ---: | ---: |
| $5\pi/12$ | .5658829324 | .5658831049 |
| $\pi/2$ | .6553618094 | .6553618502 |
| $2\pi/3$ | .7941366809 | .7957634258 |
| $5\pi/6$ | .8733191179 | .8733191259 |
| $\pi$ | .8970227455 | .8970227466 |

The last lower bound uses four positive marks. Its ratio to the diameter diagnostic 3.38398492 is .265078825. The remaining motion and tube deficits concern this particular world. The numerical probe includes the positive-diameter inner disk through its edge. For fixed rigid alignment, the displacement norm on that planar rigid disk is convex, so its maximum occurs on its edge. These numerical prices have no directed discretization or roundoff enclosure.

The successor retains the actual 32-step coefficients and these four explicit marks. It releases the inner pose, recomputes $D$ for every actual new candidate, and measures focal and two-foot errors at the candidate's own $.1002D$. The weighted-mark response uses the actual two endpoints and their minimizing orthogonal fit.

## Reproduction

- Fixed first pose and all 32 steps: source and configuration at `64095246c5e185f8ea9da02a4bfb1416f3213a3b`, run `48305279206`, job `148307954020`, artifact `16284354007`, archive SHA256 `4e1fd806e9f03cf45187560ce8131f4343e5d68ad1545636729b6cdbead1bb1a`. World member SHA256 `061aac9d24252aeb6fcfddca885226bb19e0faf8644945e5d239e9b10a5ce670`.
- Independent all-material sampling and weight optimization: `803678d677e1ebb588658a95ff2d84f733d3181b`, run `48306492744`, job `148312129015`, artifact `16284214907`, archive SHA256 `0eadaff00db93f20736a443265a63167c61db3fa436604b703855433f8858277`. The marked coordinates, phase, rigid positions and positive weights have member SHA256 `8f57283720e512496ccc62153fc7489d7be019725b3567761e0fd3aac8cf8982`.
- Free-pose continuation from the paired returns above: source and parameters at `c809858e4237632c40622d256ba9cd0650e2d76c`.

## The 77th world with its own diameter

Run `48306929354`, job `148313646287`, restored the 32-step configuration and the four positive marked weights. Using the old proposed normal radius had understated the geometry error: at the actual sampled diameter 3.38397791 the same data give $.1002D= .33907459$, focal ratio 1.44556552 and normal-ball deficit .08039595. Each new trial used the candidate's actual sampled diameter envelope and the same four registered pairs, with free bend, vertical scale and two inner-port translations plus all radial/angular soft position coefficients.

Forty-five accepted physical steps give the 77th world. Its independent 54720-point check gives $D=3.17808228$, $.1002D=.31844384$, marked half-turn displacement at least .95984741 numerically, ratio .30202095, maximum relative Gram error .43655170, peak absolute focal ratio 1.08194405 and normal-ball deficit .01354758. Thus the finite motion price improves beyond .30 on the same world whose geometry and fixed metric are reported. The world is presently outside both the tube and prescribed-metric requirements. Archive `16287741755` is 10733 bytes, SHA256 `7b2afd6bba04614c1d963a0eb076d1d5aedb96e7581b5ce3ca4f0b0139b77f29`. The actual new world member has SHA256 `c72fd583b4018f48d507b4319e0a4d99e345f57a0d8b55956294a99513a39713`.

Hu's Appendix A, Proposition A.1 also distinguishes this finite angular chart from a frozen exact solution. With angular target $r^2d\theta^2$, a height with finite Fourier square which is radial on an open outer collar must be radial throughout the annulus. The 6-mode Cartesian world is an initial discretization. Increasing the world spectrum or changing the true material inverse chart is essential for exact refinement. A forward comparison chart $Q$ measures $G$ against $Q^*g$, and defines the actual clock by $Q^{-1}\circ R_\phi\circ Q$ on the disk. A nontrivial smooth angular re-registration generally already gives infinitely many angular harmonics to the height in the target coordinates. It does not by itself supply an exact solution. [Hu, Appendix A](https://hexagonmath.org/pdf/2611.00534v1).

The [two-clock assembly](R940-two-reflected-outward-lids-cancel-the-height-term-in-a-four-mark-macroscopic-witness.md) also priced this same lid with a reflected second disk. The independent runs did not move its coefficients.
