# Three fixed material reflections determine the exact rigid-invariant displacement

**Proved.** Consider a nonempty compact material space $M$ with actions of the three independent coordinate sign changes, and two continuous spatial maps $X,Y:M\to\mathbb R^3$ equivariant for those actions. The three spatial reflections fix the same three mutually perpendicular planes in both realizations. Choose their intersection as origin. Define
\[
 \delta_{\rm mat}(X,Y)=\inf_{Q\in O(3),\, b\in\mathbb R^3}
       \sup_{p\in M}|Y(p)-QX(p)-b|.
\]
For every material point $p$ one has
\[
 \delta_{\rm mat}(X,Y)\ \ge\
 \left(\sum_{i=1}^3(|Y_i(p)|-|X_i(p)|)^2\right)^{1/2}.              \tag{1}
\]
If $X$ and $Y$ belong to one continuous family of embeddings, equivariant for the same material actions and the same fixed spatial mirrors throughout, then
\[
 \boxed{\quad\delta_{\rm mat}(X,Y)=\sup_{p\in M}|Y(p)-X(p)|.\quad}  \tag{2}
\]
The quotient in these formulas permits every orientation-reversing or preserving rigid alignment and every translation. Coordinates may also be expressed in separately specified, continuously moving rigid frames that make the three associated material reflections fixed. This uses rigid invariance of the quotient before applying (1) or (2).

Write $G$ for the eight diagonal sign matrices and $x=X(p)$, $y=Y(p)$. For any one $Q,b$, the mean of the errors squared over the marked orbit of $p$, counting any repeated stabilizer elements, is
\[
 \frac18\sum_{s\in G}|sy-Qsx-b|^2
 = |x|^2+|y|^2+|b|^2-2\sum_i Q_{ii}\,x_i y_i.
\]
Every $Q_{ii}$ has absolute value at most one. A diagonal orthogonal matrix with the signs of $x_i y_i$ realizes their simultaneous optimum, and $b=0$ realizes the translation optimum. The supremum over the orbit dominates its mean square root. This proves (1), including points on any of the mirrors, without any injectivity assumption.

Let $F_t$ be the family in (2). If $p$ is fixed by material reflection $s_i$, equivariance gives $(F_t)_i(p)=0$ for all $t$. If $p$ is not fixed, vanishing of $(F_t)_i(p)$ gives $F_t(p)=F_t(s_i p)$ and contradicts injectivity. Continuity therefore keeps its coordinate sign constant. Apply (1) pointwise and then take the supremum. The identity alignment with zero translation gives the opposite inequality. This proves (2).

For one measured pair of surfaces with unverified embedding, one may evaluate (1) on any finite or infinite set of original material points. If a material point attains the largest displacement and has unchanged coordinate signs, that individual eight-point orbit already makes (2) exact for this pair. The statement compares marked maps. A Hausdorff displacement of the unmarked images requires a separate test, such as a proved difference of their Euclidean diameters.

[Six finite deformations and their frozen common metric](../notes/2026-12-06-47585420016-six-finite-corrections-of-the-frozen-ellipsoid-capped-sphere-reach-one-ppm-at-two-amplitudes-and-lose-the-outer-ball-at-both.md) · [The two specific waist-chord bounds](R939-the-length-of-the-inward-parallel-waist-limits-the-two-marked-diameters-of-a-thick-reflection-symmetric-spindle-at-finite-metric-tolerance.md)
