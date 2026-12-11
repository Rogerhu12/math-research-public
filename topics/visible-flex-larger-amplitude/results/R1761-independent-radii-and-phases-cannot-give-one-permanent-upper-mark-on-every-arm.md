# R1761. Independent radii and phases cannot give one permanent upper mark on every arm

**Proved with a finite cover.** Keep the three R1717 arms and the R1725 turn over $0\le t\le T=.78$, including the core and the given slant cuts. Allow the upper marks of [R1757](R1757-two-pairs-of-crossings-for-the-whole-three-arm-platform-family.md) to have different material radii and phases. Even one permanent upper mark per arm is impossible in any closure satisfying the reach and metric requirements. Two such marks must obey a strict ordering of their phases around the axis. This obstruction has no hypothesis about how the remainder of the surface is filled.

In the $p=1$ formulas let $A=2.001+\pi/3.45$ and $\rho=.1D_0$. On arm $j$ a permanent mark has the upper planar data
$$
 P_j(t)=\left(e^{2\pi i j/3}(A-B_j e^{i(\tau_j-t)}),Z_*\right),\qquad
 N_j=-e_z,
$$
where $0<B_j\le A$, $0\le\tau_j\le T$ and $B_j\cos(\tau_j-t)\ge A-1$ for the entire clock. We require these data only on the arms with the indicated marks. We use the actual whole-body radius $.254<\rho<.289856$ as in R1757. The exclusion of three marks also holds for sufficiently close true polar members with these limiting data.

## A restriction even for a single mark

For any one such mark it is necessary that
$$
 B>A-2.307\rho . \tag{1}
$$
To prove this, rotate to put that arm first. Suppose $B\le A-2.307\rho$, and write $x=A-B\cos\tau$, $y=B\sin\tau$ as in R1757. Then $x>.58$ and the same ranges for $x,y$ apply. In the two preliminary constraints of (6) there, replace $4/\sqrt3$ by $2.307$. The first constraint now follows from the hypothesis being contradicted. This makes no use of a second upper mark.

Apply the same lower arm costs and the same crossing tests as R1757. In constructing exterior endpoints $(u,-v,z_0)$, **remove the upper centre of the next arm completely**. Use just its known lower mark at $(1.761,-.296)$ in local material coordinates. If $c$ is the nominal inner centre there with radius $H$, use
$$
 v=\sqrt{(9H+.00003)^2-(c_x-u)^2-(c_z-z_0)^2}-c_y.
$$
Check that the resulting squared distance exceeds $(9H+.00002)^2$. This is the same physical distance allowance with one support only. The second known lower mark on the next arm, used in the empty-box test, and the preceding-arm label $Q$ are unchanged. All costs, admissibility rules, arithmetic safeguards, and the intermediate paths with independent exits are those of R1757.

The following table gives the entire new cover. The indices in the starting box loops have lengths $21,45,15$ with respective widths $.020,.020,.0024$ on $x,y,\rho$. Start at $.58,.30,.254$ with the same $10^{-6}$ overlap and $.289856$ upper clipping as before.

| Depth | Empty | Two pairs | Further subdivisions | No interior start | Intermediate path |
|---|---|---|---|---|---|
| 0 | 12498 | 1657 | 5 | 0 | 15 |
| 1 | 29 | 0 | 2 | 0 | 9 |
| 2 | 8 | 0 | 1 | 0 | 7 |
| 3 | 8 | 0 | 0 | 0 | 0 |

All $14175$ initial boxes are included. Each subsequent row has eight times as many boxes as the preceding subdivision count. This proves (1) independently of any upper data on the other two arms.

The [complete source in the workflow commit](https://github.com/Rogerhu12/math-research-public/blob/57563ac8ea510d85229aecac1c6a6b1d83ff2cd8/.github/workflows/larger-6b811939-spatial-four-fans-1661.yml) is the literal here document between the `ASTRA_LITERAL` markers. Relative to the [stored R1757 source](../scripts/r1757-intermediate-ray.cpp), the mathematical changes are precisely the coefficient $2.307$ in the first empty-box test, deletion of the second support in `outside`, the initial cover just given, and terminal depth three. The [native run 48707365202, job 149721824666](https://github.com/Rogerhu12/math-research-public/actions/runs/48707365202/job/149721824666) used the Ubuntu runner with `g++ -std=c++17 -O3 -o four four.cpp` and `./four | tee four.txt`. The SHA-256 digests including line endings were `923944f35883e7d410371967a0d9d3bbe0e680f476f382c08698c123e6be2fc2` for the source and `03ad123cd548033de84cd2a64f6c2fd11025e45eeb18ea79ce3ad07209e53058` for the output.

## A directed constraint for each pair

Take consecutive arms $i,j=i+1$ modulo three. We claim
$$
 \tau_j<\tau_i-.0004. \tag{2}
$$
Indeed, put $m=A-2.307\rho$, $k=\sqrt3/2$, $\delta=\tau_j-\tau_i$ and $t_*=(\tau_i+\tau_j)/2$. The separation at $t_*$ is $\sqrt3|A-c|$, where
$$
 \Re c=\frac{B_i+B_j}{\sqrt3}\sin(\pi/3+\delta/2),\qquad
 |\Im c|=\frac{|B_i-B_j|}{\sqrt3}\cos(\pi/3+\delta/2).
$$
This follows by subtracting the marks and dividing the complex difference by the difference of the two unit arm directions.

If $\delta\ge-.0004$, then
$$
 1-.000232\le \sin(\pi/3+\delta/2)/k\le1/k,\qquad
 0<\cos(\pi/3+\delta/2)<.501 .
$$
By (1) it suffices to test the four corners of $[m,A]^2$, since the norm of an affine difference is convex. When both radii are $A$, $|A-c|<.451$. When both are $m$, it is bounded by
$$
 \max(.451,\,2.307\rho+.000232m)<4\rho/\sqrt3 ,
$$
using $m<2.326$ and $\rho>.254$. At a mixed corner, $|\Re c-A|<.451$ since the shortfall is at most $2.307\rho/2+.000232 A$ and the excess is at most $(1/k-1)A$. Also $|\Im c|\le .501(2.307\rho)/\sqrt3<.194$. Hence the norm is below $.492<4\rho/\sqrt3$. These numerical inequalities have slack uniformly in the radius range.

The two marks at $t_*$ would therefore have equal inward normals and a tangent chord shorter than $4\rho$. Their intrinsic separation would be at most $2\pi\rho$ by R1757. At the two endpoint times their chords have lengths
$$
 \sqrt3|A-z|,\qquad \sqrt3|A e^{iT}-z|
$$
for the same complex $z=e^{it_*}c$. One is at least $\sqrt3 A\sin(T/2)>1.91$ by the triangle inequality, exceeding $2\pi\rho(1.0000011)$. This proves (2). Applying it successively around three occupied arms gives an impossibility.

The same reasoning rules out sequences of closures of true polar members tending to these data. Pass to limiting radii and phases using compactness. The single-mark exclusion by the finite cover persists at any limit with $B\le A-2.307\rho$ by strict geometric witnesses and the necessary preliminary inequalities. The pair test at $t_*$ has strict slack, so the perturbed-normal version of the four-radius threshold applies. Thus no such sequence is possible. The proof leaves the possibility of moving past the turn only on shorter time intervals, or changing the underlying arm geometry.
