# Sampled forbidden regions from pairs of marks

This is a diagnostic for [R1741](../results/R1741-a-forbidden-segment-from-an-inner-gap-to-the-exterior-of-the-three-arms.md). It is separate from the analytic certificate there.

The complete [source](../scripts/r1741-two-label-regions.cpp) includes the marked label list, two spatial meshes and the clock grids. The [native run 48700063301, job 149697108743](https://github.com/Rogerhu12/math-research-public/actions/runs/48700063301/job/149697108743) used the Ubuntu runner with the source named `four.cpp`, compiled by `g++ -std=c++17 -O3 -o four four.cpp` and run by `./four | tee four.txt`. The native output stream had SHA-256 `928523b90884890ede70abb7a29b4ae3c602cef5e7b162a87fa66d5723bc9f32`.

## What was measured

Use the flat-core formula with $R=.286$ and $111$ labels per arm, including lower circles, slant edges, approaches and the small upper disks. Use $33$ phases when estimating lower bounds on each intrinsic pair distance. For a chord longer than $\pi R$ a projection along a unit vector $u$ gives a lower bound equal to the projected separation plus the two endpoint losses
$$
 R(\arcsin|u\cdot N|-|u\cdot N|).
$$
Indeed at either end the initial deviation from the desired direction is at least $\arcsin|u\cdot N|$, and the two associated maximal-turn intervals are disjoint. The code tries six directions iteratively, retaining the best tested lower value. 

For each spatial sample the upper distance routine tries the geodesic shot towards the tangential projection, as in R1741. It selects a shorter angle than the minimum-chord shot when advantageous. In radius units let $z$ be the absolute normal component, $h$ the tangential length and $s=\sqrt{(1+z)^2+h^2}$. For a shot of length $\theta$ the squared remainder is bounded by
$$
 c^2=s^2+1-2s\cos(\arctan(h/(1+z))-\theta).
$$
An interior minimum of $\theta+2\arcsin(c/2)$ satisfies $c^2=(s^2-1)/2$ by differentiation. The algorithm uses this angle when available or zero, then adds the selected padding to the remainder chord before computing the bound. When two such upper costs undercut the pair estimate, mark the spatial sample as forbidden. Look for face-connected components meeting the two classes of known tangent balls. Only the first family of runs has padding exceeding half a mesh step. There is sampling error in the short curvature ramp and no interval control in this experiment.

## Results and limits

| Clock count | Mesh | Padding | Phase | Forbidden samples | Outside sampled tangent balls after padding | Components hitting inner balls | Components hitting exterior balls |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 17 | .035 | .017505 | 0 | 15691 | 4067 | 3 | 0 |
| 17 | .035 | .017505 | .39 | 17913 | 3691 | 1 | 0 |
| 17 | .035 | .017505 | .78 | 13046 | 81 | 2 | 0 |
| 9 | .03 | .003 | 0 | 30327 | 8182 | 1 | 0 |
| 9 | .03 | .003 | .39 | 33226 | 6870 | 1 | 0 |
| 9 | .03 | .003 | .78 | 24291 | 229 | 2 | 0 |

No sampled component met both classes in any of these $26$ grids. At time zero the largest component on the first grid already reached second coordinate $-1.43$ and height $.875$ in its bounding box. The direct four-centre argument uses an **exterior witness from diameter**, which the sampled test never included. The absence of a two-colour sample therefore does not indicate that the gaps can close. No part of the analytic contradiction depends on voxel connectivity.
