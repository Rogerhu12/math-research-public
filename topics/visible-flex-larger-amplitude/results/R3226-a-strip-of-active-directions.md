# R3226. A strip of active directions and descent without a supporting point

**Proved.** For the uniform relative descent of R3186 keep its compactness and geometry assumptions on the frames and its intrinsic resultant test. The following conditions suffice on the normalized error tensors.

* They are precompact in spatial $C^0$.
* For each limiting pair at zero error, the two eigenlines have local $C^1$ representatives near the set $K$ where the relative eigenvalues are simultaneously $+1,-1$.
* Every such $K$ has empty interior.

There is **no common support point assumption** here. There is no restriction on individual arcs in $K$, on its area, or on the regularity of limiting eigenlines away from $K$. In the third condition it suffices to exclude open patches where both $\operatorname{tr}_g S=0$ and $\det(g^{-1}S)=-1$.

## Local statement for an actual frame

Let $X$ be a $C^2$ immersion of a closed surface. Consider closed positive and negative marks of directions as in R3186, or the actual extremal directions of a nonzero relative Gram error. Near the simultaneous set $K$ require that the marks of the respective signs follow two $C^1$ line fields orthogonal on the physical surface. This is automatic for simple extremal eigenlines of the actual error with $C^1$ data. Failure of strict first-order descent implies at least one of the following.

1. $K$ contains an open patch.
2. There is an open physical patch foliated by straight segments tangent to one simple active line.

In fact these alternatives occur locally in arbitrarily small neighborhoods of the support of the common divergence, in the sense proved below. No regularity of the signed stress measures is assumed.

As in R2902, separate the first variations on the compact set of marks from strict simultaneous negativity. This gives positive measures of the two signs, not both zero, with equal ambient vector divergences $D$. Absorb the strictly positive squared speeds into the measures so their stresses use physical unit directions. Each divergence acts on a test field by minus the integral of the directional derivative paired with the corresponding unit velocity. Hence $D$ is supported on $K$ by equality. It is nonzero since testing with $X$ gives minus the total mass of either sign.

Work in an arbitrary simultaneous flow box about a point of $\operatorname{supp}D$, with coordinates $(s,r)$ and physical unit directions $u=a\partial_s$, $v=b\partial_r$, $a,b>0$ continuous. Such local $C^1$ coordinates follow by using a first integral of each transverse $C^1$ field. Use the same letters for the physical vectors. Write $m,n$ for the respective positive scalar measures transported to these coordinates, $A=\langle D_u u,v\rangle$, $B=\langle D_v v,u\rangle$ with ambient differentiation, and $L,N$ for the two normal curvatures. Testing against the moving frame gives
$$
 \partial_s(am)=B n,\qquad \partial_r(bn)=A m,\qquad Lm=Nn. \tag{1}
$$
The three components of the common divergence in this frame are $Bn,Am,Lm$. All evaluations use $C^1$ test fields, justified by approximation. In particular these components are measures.

## A nonzero transverse force supplies a whole strip

Suppose $A m$ is nonzero in the box. Shrink about a point of its support where $A\ne0$, reversing $v$ and its coordinate if necessary, so $A\ge c>0$. Choose a nonnegative smooth cutoff $\phi(r)$ supported in a compact inner radial interval with $\int \phi\,dm>0$. Then
$$
 \lambda(ds)=\int\phi(r)a(s,r)\,m(ds,dr)
$$
is a nonzero positive measure whose distributional derivative in $s$ is a locally finite measure by the first equation of (1). It is therefore a BV density locally. Indeed a primitive of its derivative measure is locally BV, and the difference is constant as a distribution. On some open subinterval $J$ its density is bounded below almost everywhere by a strictly positive constant. To see this use a positive continuity point of a BV representative with one-sided limits.

For each nonnegative smooth $\psi$ supported in $J$, the measure $\int\psi(s)b\,dn$ in the $r$ variable has nonnegative derivative $\int\psi(s)A\,dm$. It is a nonnegative nondecreasing density, with rise across the support interval of $\phi$ at least $c'\int_J\psi\,ds$ by the lower bound for $\lambda$ and boundedness of $\phi a$. Thus on a smaller open strip above that interval
$$
 n\ge c''\,ds\,dr.
$$
This follows first for product tests, then for measures on the strip. The same proof with the roles exchanged applies to $Bn\ne0$.

Every point of this strip is marked for the second sign. If it is not entirely in $K$, choose a smaller nonempty open box disjoint from $K$. There $D=0$ and $n$ has full support. Consequently $B=N=0$ pointwise by continuity. Thus $D_v v=0$ and the second alternative holds. If the strip is entirely in $K$, the first alternative holds instead.

## Pure normal force

It remains to consider $Am=Bn=0$ on the box. Then $am=ds\,d\mu(r)$, $bn=d\nu(s)\,dr$ by (1). Nonzero $D$ requires $Lm=Nn\ne0$. In a smaller rectangle of nonzero common variation we can bound both $|L|,|N|$ away from zero, since the variation measure ignores the zeros of either factor. Here $m,n$ have the same nonempty relative support. One support is a product with the full horizontal interval, and the other a product with the full vertical interval. Equality forces both to be the full rectangle. This proves the first alternative and completes the local statement. In particular the argument does not differentiate a singular/absolutely continuous splitting.

## Application to refinement

For an isometric limiting frame the second alternative is excluded by R3186. Indeed a straight patch meets an analytic chart in a nonempty open set. Shrinking there, the unit straight segments are geodesics with positive transverse Jacobi length equal to the norm of a vector affine in arclength. The R3186 calculation forces both binary forms to vanish on the tangent at each point and hence the resultant to vanish on that open set. Analyticity gives a contradiction. So empty interior of $K$ gives strict descent at each limiting pair.

For the finite cover, near-mark inequalities, interpolation in movie time and uniform quadratic estimate in R3186, the variation on each marked unit vector depends continuously on the frame in $C^1$ and the mark condition is closed for uniform convergence of tensors. Thus the stated $C^0$ compactness suffices. No derivatives of the approximating tensors enter that step. The spatial $C^2$ compactness for preserving the geometry remains in force. This gives the same correction of size at most $\tau E$ and decrease at least $c\tau E$ for sufficiently small positive $E$ and $\tau$. The threshold and preservation of the limiting hypotheses during iteration still require proof for a concrete movie.
