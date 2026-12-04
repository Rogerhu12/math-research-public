# The full nonround polar disk admits a complete centered-support filling with the larger marked shoulder

At $\alpha=.72$, every $H\in[1.43,1.50]$ and every cross-rim pair of true angular directions satisfy the spherical Lipschitz bound $|Y_L-Y_R|<.995\operatorname{dist}_{S^2}(\omega_L,\omega_R)$, where $Y=\arcsin(.339/|X|)$. This extends [the complete radial filling theorem](../results/R938-the-larger-marked-shoulder-and-a-true-nonround-polar-disk-admit-a-complete-star-shaped-sphere-with-strict-centered-support-and-diameter-budget.md) to the full disk of physical polar radius $.94(.72)=.6768$. In particular there is a closed embedded $C^2$ sphere retaining the true larger waist, both full shoulders and both full positive disks, with $X\cdot N>.339$ everywhere, $D<3.39$ and its retained material displacement greater than $1.1534$. Any smaller cut of these disks is included. The curvature bound and a common rotational reference metric attaining the required error on the free annuli remain open. The previously computed finite height graphs have their own shape and metric defects.

## The directed cross-rim comparison

At the upper shoulder rim the horizontal convex footprint contains the centered disk $B_b$, $b=.4137$, and the segment with endpoints $\pm A e_x$, $A=1.567$. Indeed its support functions increase away from the waist, the waist support is everywhere greater than $b$, and its long half-axis exceeds $b+1.1534>A$. Two vertical mirrors allow both angular labels to lie in the same closed quadrant for the smallest possible spherical distance. Put $g=b/A$. At physical longitude $0\le\phi\le\arccos g$, the radius of $\operatorname{conv}(B_b,\pm A e_x)$ is
$$
 R_{\min}(\phi)=\frac{b}{g\cos\phi+\sqrt{1-g^2}\sin\phi}.
$$
Beyond the point of tangency the disk itself gives $b$. The function decreases to $b$. Thus an entire longitude cell has a certified lower radial bound $R_0$ obtained from its upper endpoint, or from $b$ if it meets the tangency longitude. The upper shoulder height lies in $[.30(.983),.30]$.

Let $(x,y,z)$ be a true polar rim point from its analytic latitude-longitude formula, and let $\ell=\sqrt{x^2+y^2+z^2}$. Its elevation strictly exceeds the maximum allowed shoulder elevation. The dot product with any true shoulder ray is consequently bounded above by
$$
 d_*=\frac{(x\cos\phi+y\sin\phi)R_0+.30z}{\ell\sqrt{R_0^2+.30^2}} .
$$
The shoulder $Y$ lies between $.20$ and $Y^+=\arcsin[r/\sqrt{R_0^2+(.30\cdot.983)^2}]$, and $Y_R=\arcsin(r/\ell)$. At both ends $v$ of this interval the interval calculation established
$$
 \cos((v-Y_R)/.995)-d_*>10^{-7},\qquad |(v-Y_R)/.995|<\pi .
$$
The largest absolute difference on the whole interval occurs at an endpoint. These strict inequalities prove the claimed Lipschitz estimate for the entire physical pair, without a discrete-angle assumption.

For $E(\eta\mid h^2)$ in the cap formula, the positive quadrant has $\eta\ge0$. Write $I=\eta/2-\sin(2\eta)/4$. The exact enclosed interval is
$$
 \eta-\frac{h^2 I}{1+\sqrt{1-h^2}}\le E(\eta\mid h^2)\le\eta-\frac{h^2 I}{2}.
$$
This follows by rationalizing $1-\sqrt{1-h^2\sin^2 t}$. All constants in the comparison are rational or are enclosed by 144-bit Arb arithmetic. The two angle fractions of $\pi/2$ and the full height interval were subdivided adaptively. All 811 leaves closed in 1558 visited boxes, maximum depth 7; zero boxes remain. The smallest reported outward cosine-gap lower endpoint rounded down to five significant figures is greater than $3.0303\,10^{-5}$. The machine decision used the smaller exact rational margin above. The two same-rim gauge estimates, extension while preserving exact collars, radial degree and diameter bounds then follow from the cited theorem.

Run [47386483410](https://github.com/Rogerhu12/math-research-public/actions/runs/47386483410), job `145228053752`, completed at `859aedc302f2421f970c5c3f897d2ef81b8cc0c0`. The operator, configuration and workflow blobs are `88b7605f24516cf1fe673469cf8da8fde43a125d`, `8a30473145bc63e35864cb64506d998c75a33f3a` and `d073da4ba535661c770623da0c62168e5d41dd62`. The inner time was 67949935 ns and the outer time was 134160010 ns. The 692-byte summary has SHA-256 `4ef948e13c96e80003e53761f48bdb0a6d79319a9cd59edff8b2a89f76a5bad8`. Artifact `15868311127` has 943 bytes and SHA-256 `b4b458e86e1329a81cc96e49fb360bb010dfeace8f598635d8f6122a9beedd1b`.
