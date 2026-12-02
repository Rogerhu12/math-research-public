# R476. Mirror symmetry excludes an essential closed asymptotic curve on a negative-curvature annulus

**Proved, with a restricted topological conclusion.** Let $A$ be a connected oriented annulus and $q$ a continuous symmetric bilinear form of signature $(1,1)$ on its tangent bundle. Let $i:A\to A$ be an orientation-reversing $C^1$ involution preserving $q$. Suppose the fixed set of $i$ contains a properly embedded arc joining the two boundary components. There is no regular simple closed $C^1$ curve in the interior of $A$ which is essential in $A$ and everywhere null for $q$.

The conclusion also holds if $i^*q$ is a positive continuous multiple of $q$. It does not assert rigidity of an immersion, necessity of a closed asymptotic curve for every flexible surface, or nonexistence of the requested closed flexible family.

## Globally distinguished null line bundles

Choose a continuous positive area form $\Omega$ on $A$ and define $J$ by
\[
 \Omega(Jv,w)=q(v,w).
\]
In an oriented local frame, symmetry of $q$ gives $\operatorname{tr}J=0$, and its negative determinant gives $\det J<0$. The two real eigenvalues are therefore $+\sqrt{-\det J}$ and $-\sqrt{-\det J}$. Their respective eigenline bundles $L_+$ and $L_-$ are continuous, distinct and globally labelled. A nonzero $v$ is $q$-null exactly when $Jv$ is parallel to $v$, so these are precisely the two null directions.

Write $i^*\Omega=-c\Omega$, where $c>0$. If $i^*q=\lambda q$ with $\lambda>0$, then the defining identity gives
\[
 J_{i(p)}D i_p=-\frac{\lambda(p)}{c(p)}D i_p J_p.
\]
Thus $D i$ exchanges $L_+$ and $L_-$.

## Orienting the lines using the proposed closed curve

Assume such a curve $\gamma$ exists. Its continuous nonzero tangent belongs everywhere to one of the two null bundles, since it cannot switch between distinct continuous lines. Relabel it $L_+$. A simple essential circle in an annulus represents a generator of its first homology. The oriented tangent of $\gamma$ trivializes $L_+$ along this generator. Hence the first Stiefel--Whitney class of $L_+$ vanishes on the only generator of $H_1(A;\mathbb Z/2)$, and $L_+$ is orientable on the whole annulus. Equivalently, transport an orientation around the generator: the tangent returns with its original orientation, which is the sole possible monodromy obstruction for a line bundle on an annulus.

Choose a continuous nowhere-zero section $v_+$ of $L_+$ whose restriction points in the chosen direction of $\gamma$. Push it forward by $i$ to obtain $v_-$ in $L_-$. Orient $i\gamma$ by this push-forward. Since $v_+$ and $v_-$ are everywhere transverse, $\Omega(v_+,v_-)$ is continuous, nonzero, and has constant sign on connected $A$.

## The intersection contradiction

Every essential simple circle in an annulus intersects any proper arc joining its boundary components. In particular $\gamma$ meets the stated fixed arc, at some point $p=i(p)$, and this same point belongs to $i\gamma$. Thus the two curves have at least one intersection.

At every intersection their tangent lines are $L_+$ and $L_-$ and hence transverse. The curves are compact and $C^1$, so transverse intersections are isolated and there are only finitely many. With the orientations just chosen, every local intersection number has the same sign as $\Omega(v_+,v_-)$, independent of the intersection point. Their algebraic intersection number is consequently a nonzero integer.

But the intersection form on an annulus is identically zero: all closed one-cycles are multiples of the core circle, and a parallel copy of that core is disjoint from it. Algebraic intersection of the two interior closed curves depends only on their homology classes, so it must be zero. This is the contradiction.

## Application to the actual search space

For a $C^2$ embedded oriented surface, the second fundamental form $q=\mathrm{II}$ is continuous. On a reflection-invariant annular region with strictly negative Gaussian curvature it has signature $(1,1)$. If a material meridian reflection corresponds to a fixed ambient mirror reflection of the entire surface, its outward normal is taken to the outward normal. The scalar second fundamental form is preserved even though both the ambient and material orientations are reversed. Assume in addition that the fixed material meridian contains a proper arc crossing this annulus from one boundary component to the other. This crossing condition is a separate geometric hypothesis, not a consequence of invariance alone. Under it the theorem excludes an essential closed asymptotic curve in that region.

In particular, restricting every position field to the usual $D_3$ mirror parity can remove this possible characteristic mechanism from every such invariant negative-curvature annulus crossed by a fixed meridian from boundary to boundary, before optimization begins. A search intended to allow that mechanism must admit physical fields breaking the mirror. Keeping the threefold rotation alone is compatible with two independent Fourier phases. A finite nonzero chiral seed and the full mixed Gram entry must be retained; subsequently shrinking the seed or deleting the mixed entry is not refinement of that input.

This is distinct from [R67](../results/R67-characteristic-periodic-jet-condition.md), which constrains periodic second-form data on an already prescribed characteristic curve, and [R70](../results/R70-signed-seed-self-link-and-separating-interface.md), which excludes a particular nonzero-framing curve as a separating seam. The present proof uses neither higher derivatives of $q$ nor an unproved uniqueness assertion for a merely continuous line field. Its scope is only the stated essential closed curves.

## Review

The independent [complete-draft review](../notes/2026-12-02-2f975-closure-mirror-annulus-review.md) checked the proof and identified a needed qualification in the application: reflection invariance alone does not imply a fixed boundary-to-boundary arc. That hypothesis is explicit above. The original frozen draft identity and review are retained; the corrected statement makes no global rigidity claim.
