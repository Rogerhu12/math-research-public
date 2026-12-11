# Extending both raised hard rims by the support function of a convex body

**Status.** The construction and the test for the specified class of center surfaces are proved. The tests below concern the actual inward parallel of the radius-two folded receiver and the stationary four-turn belt. The tested distance has units of length and the added constant has units of inverse length. Exact common material metric on the free shoulder is an additional condition.

## A one-sided sufficient curvature test

As in R1967 use outward $S=dN$, $\tau=.986$, $r=.985$. For a fixed origin $O$ and $C=O+\omega/w(\omega)$, let $\sigma$ be the round metric, $v=\nabla w$ and $W=(w^2+|v|^2)^{1/2}$. Direct differentiation gives
$$
N={w\omega+v\over W},\qquad
I_C={1\over w^2}\left(\sigma+{dw^2\over w^2}\right),\qquad
II_C={\nabla^2 w+w\sigma\over wW}.
$$
Here $dw^2=dw\otimes dw$. R1927 used the corresponding two-sided formula on a physical long-crossing sphere. On the present inward parallel one only needs $II_C\ge-\beta I_C$ with $\beta<1/(\tau+r)$. Indeed $W/w\ge1$, so it suffices that
$$
\nabla^2 w+(w+\beta)\sigma\ge0.
$$
This is exactly convexity of the degree-one homogeneous extension of $s=w+\beta$. Thus $s$ is a support function. The criterion puts no upper curvature restriction on a smooth center. For $P=C+\tau N$ the physical metric is $I_C+2\tau II_C+\tau^2III_C$; this supplies actual positions and the first derivatives for a material clock or a direct metric test.

## Prescribed convex-dual points

Give the genuine center collars their actual positions and normals. For each label require $H_i=N_i\cdot(C_i-O)>0$ and set
$$
\omega_i={C_i-O\over |C_i-O|},\quad w_i=1/|C_i-O|,\quad
Z_i=N_i/H_i+\beta\omega_i .
$$
The value and all tangential first derivatives of $s$ prescribe precisely the support point $s_i\omega_i+\nabla s_i=Z_i$. Consequently one must have $Z_i\cdot\omega_j\le w_j+\beta$ for every ordered pair of collar labels. In world coordinates this is
$$
 N_i\cdot(C_j-C_i)
 \le \beta H_i\bigl(|C_j-O|-\omega_i\cdot(C_j-O)\bigr).                 \tag{1}
$$
A zero or negative left side already passes. Same-component pairs pass throughout the convex belt center, and on the disk because its actual upper center profile is concave in its true horizontal coordinate. Both directions between components still matter.

Conversely, assume (1) on slightly enlarged compact collars that are radial sheets about $O$, with the indicated actual orientations. Let $|O|<M<3.934$ and $|C_i|<M$. Let $w_M(\omega)>0$ be the reciprocal of the distance from $O$ to the sphere $|C|=M$ along $\omega$. Its degree-one extension is the Minkowski functional of the convex ball $\{|O+X|\le M\}$ and is the support of its polar body. Form the convex hull having as generators the compact set of all $Z_i$ and the Minkowski sum of this polar body with the closed ball of radius $\beta$. Its support is
$$
s(\omega)=\max\left(w_M(\omega)+\beta,\;\max_i Z_i\cdot\omega\right).
$$
Then $w=s-\beta\ge w_M$, so the resulting radial center lies in the desired ball. On every protected direction $\omega_j$ equality $s(\omega_j)=w_j+\beta$ follows from (1) and the strict physical radius slack. This equality holds over the full open enlarged hard patches and therefore gives exactly their true smooth local fields, including both positional jets. Distinct purported sheets at one direction cannot survive (1) with two different radial heights.

There is a simple relative smoothing argument. Average the support function under rotations by a nonnegative smooth approximate identity. The smoothed function is still a support function, and converges uniformly everywhere and in $C^2$ on closed subpatches of the open smooth collars. Glue the original $s$ back with a smooth cutoff supported inside those collars and identically one on the required hard pieces. The possible negative part of $\nabla^2s+s\sigma$ is arbitrarily small, because all cutoff-derivative terms are supported where $C^2$ convergence holds. Fixing first $M<3.934$ and $\beta<1/(\tau+r)$ absorbs both errors. The radial center remains smooth of the available hard regularity and still agrees exactly there. Those hard data may instead be integrated only on the upper annulus, then continued by the original belt and by the signed quarter-turn copy on the lower annulus; agreement on genuine open collars, coverage of the intended annular directions, and orientation must hold for this operation.

For a translated origin, positive support relative to the original common origin needs its own verification. A check available before smoothing is $1+O\cdot(z-\beta\omega)>0$ with a uniform margin for every active support point $z$ (including their convex combinations). At a smooth direction it gives $C\cdot N=[1+O\cdot(z-\beta\omega)]/|z-\beta\omega|$. A sufficient stronger bound is positivity for every $z$ in the dual hull and every direction. It persists under the above relative smoothing with strict margin. Only after the assembled center has this common positive support and the stated curvature bound does the outward parallel give a single embedded closed physical surface of reach $\ge r$ by R1967. Satisfying (1) on a finite lattice does not certify this conclusion. A failure of (1) is an obstruction only to this support-function representation for the specified origin, parameter and hard data.

## Both original hard-pair audits

Both numerical words use the same $4.30$-high folded-disk input, $\tau=.986$, the true narrow turn transitions and the signed belt widths through $1.043$. For each tested origin the denominator on the right of (1) is computed from the actual source normal and the two world positions. Only the two cross-piece orders need to be enumerated. The support test remained stricter than needed at the five tested origin heights, including an independently optimized vertical translation chosen using a coarser point set in each word.

| Word | Actual belt centers | Disk centers | Required $\beta$ at $O=0$ | Best tested height of $O$ | Required $\beta$ there |
|---|---:|---:|---:|---:|---:|
| wide | 1188 | 869 | .97954434 | $-1.0494061$ | .64871156 |
| refined | 3451 | 2295 | .97954434 | $-1.0368279$ | .64858698 |

At the favored refined translation the limiting displayed order goes from the upper high panel at belt width $1.043$, material angle $0$, to the disk point $(x,v)=(0,-2)$. Its numerator is $1.69079651$, its denominator $2.60689245$. The reverse-order maximum on that same sample is $.12766062$. Thus (1) fails at the sampled points for the desired $\beta<1/1.971$ even though the real underlying unshifted hard unit balls were compatible. These floating-point witnesses cover the stated sample and origins; they give no assertion for all choices of origin or all admissible one-sided-curvature centers.

Run 48781650777, jobs 149971346364 and 149971346818, completed both original words. Its workflow `.github/workflows/larger-6b811939-folded-disk-polar-support-envelope.yml` at the run head contains the full `POLAR_SPHERE` producer and the exact upstream restorers. The respective `polar-envelope.json` files are 5853 and 5923 bytes, with SHA-256 `9a854dca3797ef45ebd01d0bd823faec9e028f708f0c3a8c43ecd59de238bb1d` and `6c55426e09838e6f0e90bd10c6cf699961f1c2a8d9301e63c819eb3f1f06768e`.
