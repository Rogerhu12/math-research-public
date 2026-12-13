# Sharp count of rigid classes at fixed position rank even with the required reach

**Proved.** In a real $r$-dimensional linear space of $C^{1,1}$ vector positions on a connected closed surface, the number of classes inducing one positive Lipschitz metric, with the material points fixed, is at most
$$
\begin{array}{ll}
 2^{r}   & \text{for proper Euclidean motions},\\
 2^{r-1} & \text{for all Euclidean motions}
\end{array}
\qquad(r\ge1).
$$
Both are sharp for every $r$, even among smooth embedded spheres with diameter exactly 2 and reach at least .21. The upper bound allows arbitrary immersions. One application is a finite number of separated marked observations sufficient to require a further independent position field. In particular, a list of 17 distinct proper rigid classes of exactly isometric closed maps must have rank at least five in any independently registered proper placements. The examples show why this kind of count by itself says little about whether the intervening times can be supplied.

## Count

Use the polynomial system in the [finite position space theorem](./R940-a-finite-dimensional-position-space-contains-only-finitely-many-rigid-classes-at-one-metric.md). The proof of that theorem in fact proves **finiteness of the image of the second form on the entire complex solution set**. To see this directly, assume that complex image is infinite and start with an infinite-image polynomial coordinate there. The countable-field argument needs only infinitely many attained values. It gives unbounded complex solutions for that coordinate. The pointwise and global frame arguments use only the complex bilinear metric identities and compactness of the real domain. They give the same contradiction. Over a nonorientable domain apply the argument on the orientation cover.

The complex system consists of quadratics in $r$ variables with fixed constant terms. Every irreducible component has constant second form since its polynomial image is finite. The number of components is at most $2^r$, regardless of the number of equations. Here is the degree argument. Start with affine $r$-space and intersect in turn with each equation. An irreducible piece $Z$ already contained in the new zero set stays unchanged. Otherwise replace it by the irreducible components of its intersection, omitting the empty intersection. Each has dimension at most $\dim Z-1$ and the sum of their degrees is at most $2\deg Z$ by the affine Bézout inequality. Thus the sum of $2^{\dim Z}\deg Z$ over the list never increases, starting at $2^r$. Keeping repeated pieces in the list can only increase the final count compared with decomposing the union.

For the degree convention and inequality, see J. Heintz, *Definability and fast quantifier elimination in algebraically closed fields*, 1983, Theorem 1, and T. Krick, L. M. Pardo and M. Sombra, [*Sharp estimates for the arithmetic Nullstellensatz*](https://mate.dm.uba.ar/~krick/KrPaSo01.pdf#page=13), 2001, §1.2.1. The sum over components of every dimension is essential here.

Real positions with the same second form are equivalent under proper motions by the frame equation. The involution $X\mapsto-X$ preserves the space and changes the sign of the second form. It has no fixed proper rigid class. Indeed the second form cannot vanish identically since that would make the position weakly harmonic and hence constant. The two classes in each pair give one class upon allowing reflections. This proves both counts.

## Attainment at positive thickness

Begin with the unit sphere. In the top graph $z=\sqrt{1-\rho^2}$ over the horizontal plane, $\rho^2=x^2+y^2$, modify the part $\rho<b=.12$ as follows. Put $a=.04$ and take a smooth nondecreasing $\chi$ which is zero through $a$ and one from $b$ on, with $0\le\chi'\le25$. For instance convolve the continuous ramp going linearly from 0 to 1 on $[.05,.11]$ with a nonnegative smooth even kernel of mass one supported in $[-.005,.005]$. Take the height
$$
            h(\rho)=\sqrt{1-b^2}
              +\int_\rho^b \chi(t)t(1-t^2)^{-1/2}\,dt .
$$
This is constant on the inner disk and coincides with the sphere near $b$. The absolute radial and circumferential Hessian eigenvalues throughout the changed part are bounded by
$$
        (1-b^2)^{-3/2}+25 b (1-b^2)^{-1/2}<4.1.
$$
Select $r-1$ disjoint small disks in $\rho<a/2$ with disjoint closures there. In each take a nonzero smooth scalar bump $f_i$ of compact support with Hessian norm below 1 and sup norm below $.0001$. The positions are the modified sphere $X$ plus the signed vertical bumps,
$$
              X+\sum_{i=1}^{r-1}\epsilon_i f_i e_3,\qquad \epsilon_i=\pm1,
$$
together with their negatives. All maps use the original horizontal graph coordinates in the changed zone. The bumps vanish elsewhere. The $r$ displayed generating fields are independent by their supports and their values off the inner disk. In the bump disks the base graph is constant in height, so the only change of metric there is $df_i\otimes df_i$, independent of sign. All maps are smooth embeddings. The original spherical height exceeds the constant height on the bump region by at least $\int_{.02}^{.04}t\,dt=.0006$. Thus the new maps remain inside the unit ball with an unchanged equator as a set.

For the reach, consider a chord with length less than .42. If neither endpoint is in the changed top patch, use the unit sphere inequality. Otherwise, first take the unnegated maps. Both endpoints are on the top graph with $\rho<.54$, since the one in the patch has height above .99. The graph Hessian on that disk has norm below 4.1, by the displayed estimate, disjoint bump supports on the planar part, and the bound $(1-.54^2)^{-3/2}$ on the unmodified part. Taylor's formula therefore bounds the absolute normal projection of the chord by $4.1/2$ times its squared length. For lengths at least .42 the trivial bound by length suffices for the same rolling test of radius .21. Negation preserves the two inequalities. The two-sided chord test gives reach at least .21 by the nearest-foot squared-distance comparison.

Finally, any motion identifying two of the unnegated maps must fix the unchanged open spherical patch pointwise and is therefore the identity. For comparison with a negated map the transformation is necessarily central inversion. The signs on the disjoint bumps now distinguish all the claimed classes. These are isolated choices in this position space. They supply neither a path through the signs nor a positive uniform lower bound on the separation of the classes as $r$ grows.