# Macroscopic motion of either wing forces a displacement of the complete middle band

Use the [actual half-radius material](R938-the-half-radius-disk-a-wider-wall-and-both-interior-ball-budgets.md). The two open hard-shoulder gaps have material lengths $L_-=1.25$ and $L_+=1$. Their common central annulus has length $1.5$. The stationary equator gives $D_0>3.54$ for every completion. The two wings may be arbitrary spatial maps for this estimate. Assume only their uniform upper radial Gram bound $|X_s|^2\le1+10^{-6}$ at every phase. Write $c=\sqrt{1+10^{-6}}<1.000001$.

For a pair of phases $i,j$ let $C_i$ denote the **entire** central annulus image at phase $i$ and $H_i$ the prescribed hard disk with its Enneper continuation and the stationary body. Put
$$
 U_{ij}=\sup_{P\in C_i}\operatorname{dist}(P,H_j\cup C_j).
$$
Only the prescribed hard disk and middle need rotate with the given phase convention. No correspondences between points of the two unknown wing interiors are needed. For every pair of phases the full directed distance obeys
$$
 \sup_{P\in\Sigma_i}\operatorname{dist}(P,\Sigma_j)
 \le \max\{.432,\ U_{ij},\ (.432+1.25c+U_{ij})/2,\ (c+U_{ij})/2\}. \tag{1}
$$

Indeed any Enneper point of radius $r\le r_a<101/200$ can be compared with a point at radius $5r/8$ on the target hard disk. Use the same *physical leading* horizontal polar angle, changing the target material label by the relative phase. The linear horizontal terms then differ by $3r/8$ and the two cubic terms differ by at most $(1+(5/8)^3)r^3/3$. The sum is less than $.244$. The vertical difference is at most $(1+(5/8)^2)r^2<.355$. Their squared sum is less than $.432^2$. The target point lies inside the original half-radius disk. This works in either order at any two phases. A stationary point has zero comparison distance.

At any point of the left wing take its two same-angle radial arcs to the hard disk and the middle. At material length $t$ after the hard opening the two arc lengths are at most $ct,c(1.25-t)$. Distance to the whole target is bounded above by each of $.432+ct$ and $U_{ij}+c(1.25-t)$. Their minimum is bounded by their average. The right wing uses the two bounds $U_{ij}+ct$ and $c(1-t)$ from its middle and stationary ends. The middle itself and all hard points already satisfy (1). Taking the reverse order supplies the other directed estimate. The same upper bounds apply to a held-image distance that minimizes over further allowed registrations, by comparison with the specified common stationary frame.

Consequently any family attaining the normalized macroscopic gate must have
$$
 \max_{i,j} U_{ij}>.441 .
$$
Indeed if $U_{ij}\le.441$, the left bound is less than $(.432+1.25000125+.441)/2<1.062$ and the remaining bounds are smaller, whereas $.3D_0>1.062$. This conclusion also follows with suprema over phases. It requires a genuine spatial displacement of the middle even when a maximizing whole-surface source lies on a wing.

In particular, suppose there is a single compact set $A$ invariant under all the axial rotations such that $d_H(C_i,A)\le .2205$ at every phase. Then $U_{ij}\le 2(.2205)$ in both orders, and no choice of either complete wing subject to the same radial Gram bound can attain the macroscopic gate. This excludes all wing completions of the small centered full-width oval in the [explicit .007 comparison](R938-a-nonconical-closed-oval-on-the-entire-affine-band-with-reach-point405.md) and the sufficiently small centered spatial perturbations of that annulus. The test uses both directions of the Hausdorff comparison to $A$; a one-sided distance to an arbitrary large rotational set would not suffice. The displaced and tilted bands in the whole-shell search require their own estimates. The original macroscopic witness may still be situated on either shoulder.
