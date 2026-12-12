# R2906. Thin double contact requires a zero-mean-curvature set of positive length

**Fixed reference theorem.** In R2902 with $g=F_0^*e$, absence of a strictly descending variation requires some $t>0$ with one of the following properties on $F_t$.

* Both signs attain the whole peak simultaneously on an open patch.
* The set of double contacts at which **both extremal directions have zero normal curvature** has positive one-dimensional Hausdorff measure. These points in particular have zero mean curvature.

Thus, for example, any number of isolated double contacts and even whole arcs away from the zero-mean-curvature locus cannot alone prevent first-order descent.

**Proof.** Take the nonzero ambient equilibrium $S=S^+-S^-$ of R2902. The distribution $\operatorname{div} S^+=\operatorname{div} S^-$ is supported on the closed double contact set. It is nonzero since testing a divergence-free positive stress with dilation kills its trace, and a negative stress alone cannot equilibrate either.

Near any double contact the two eigenvalues of the relative form are distinct. Their images give local $C^1$ orthonormal tangent directions $u,v$, with
$$
 S^+=u^{\otimes2}m,\qquad S^-=v^{\otimes2}n
$$
for nonnegative measures. Testing with $\phi u,\phi v$ gives
$$
 \left|\int u(\phi)\,dm\right|+\left|\int v(\phi)\,dn\right|
 \le C\int|\phi|\,d(m+n)
$$
on smaller patches, since differentiated frame terms are bounded. Such $C^1$ tests extend locally and are admitted by smoothing. Thus the common divergence is a measure dominated locally by $C'(m+n)$. Normal tests give
$$
 \mathrm{II}(u,u)m=\mathrm{II}(v,v)n .
$$

Use local $C^1$ coordinates $(s,r)$ straightening the two foliations simultaneously, obtained by taking first integrals of the opposite line fields in flow boxes. Then $u=a\partial_s,v=b\partial_r$ with positive continuous speeds after orientation. Hence $\partial_s(am)$ and $\partial_r(bn)$ are measures dominated by $C(m+n)$ in these coordinates.

If both normal curvatures are nonzero, shrink the box. The measures vanish or are mutually comparable. In the latter case their common support fills any open coordinate rectangle there which it meets. Indeed $|\partial_s(am)|\le C_1 am$. Weight by any nonnegative smooth cutoff in $r$ and project to $s$. The one-dimensional measure has distributional derivative bounded by a constant times itself. It has a locally BV density (integrate its derivative and add a constant), then an absolutely continuous representative which is identically zero or strictly positive by the differential inequality. Shrinking the transverse cutoffs shows that the support contains each horizontal segment through it. The same argument vertically with $bn$ fills the rectangle. This yields the first alternative.

If there is no such patch, wherever one normal curvature is nonzero the other must vanish on the support there. The normal identity then kills the corresponding nonzero-curvature stress in that neighborhood. The common divergence therefore vanishes there as well. It remains concentrated on the second set in the statement. Neither $m$ nor $n$ charges a set of zero length. In fact after a transverse cutoff the projected measure above still has locally BV density even without comparability, since its derivative is a locally finite measure. A null-length set projects to a null set on the respective axis, using smaller bi-Lipschitz charts. The nonzero common divergence now proves the second alternative.

This test concerns the unchanged full metric. A quantitative bound on available decrease over many steps still needs control of the sizes of the variations.
