# Fixed canonical material coordinates at a planar mouth force rigidity, including for thick refinement limits

Take the [true scalar disk of a planar rim of inradius \(a<2r\)](R940-a-planar-mouth-of-inradius-below-two-tube-radii-has-a-canonical-scalar-disk-and-a-sharp-height.md). Its material side is a disk irrespective of the genus of the original surface. The topological threshold is optimal: the circular torus with major radius \(2r\) and minor radius \(r\) has reach \(r\), and its top horizontal tangent circle is nonseparating with planar inradius exactly \(2r\). Its parallel layers for \(|\lambda|<r\) are the disjoint ring tori with minor radius \(r+\lambda\).

After rigidly aligning its plane and marked rim, suppose the **same plane coordinate \(x\)** in the signed-distance parametrization is the material label in every pose. Every connected exactly isometric family then has a single marked image on this disk. The same holds in the limit of a uniformly thick refinement with spectral error tending to zero and with a uniform strict inradius margin. Both the individual target metrics and the shape of the plane rim may vary from one refinement to the next. Free material diffeomorphisms of the disk are a remaining degree of freedom for constructions.

## Two scalar functions at a common fixed metric

Use \(c_f=2/(1+|\nabla f|^2)\), with all derivatives on the plane. For a true scalar function \(f\), the positive square root of its Gram matrix is \(I-A_f\), where \(A_f=c_f f D^2f\). Work first with any two \(C^{1,1}\) functions \(f,g\) that vanish on the whole rim and have common \(A_f=A_g=A\) almost everywhere, with \(I-A\) positive definite almost everywhere. On the open set \(fg\ne0\),
\[
 D^2g=\rho D^2f,\qquad \rho=\frac{c_f f}{c_g g}.
\]
This ratio is locally Lipschitz and nonzero. Commutation of distributional mixed derivatives of \(g\) and \(f\) gives
\[
 \operatorname{cof}(D^2 f)\nabla\rho=0.
\]
For example apply the curl to each row and integrate the divergence-free Hessian cofactor against a compactly supported test times \(\rho\). Lipschitz multipliers suffice since the Hessians are bounded. Direct differentiation and \(D^2g=\rho D^2f\) give the other identity
\[
       \nabla\log|\rho|=(I-A)
                \left(\frac{\nabla f}{f}-\frac{\nabla g}{g}\right).
\]
On \(E=\{\det A\ne0\}\) the first identity forces \(\nabla\rho=0\). The second forces \(\nabla(g/f)=0\) almost everywhere on \(E\). At density points of \(E\) differentiate the locally Lipschitz function \(\nabla g-(g/f)\nabla f\), which vanishes there almost everywhere. Its derivative vanishes almost everywhere on \(E\), giving \(D^2g=(g/f)D^2f\). Comparing the two Hessian identities and using \(\nabla g=(g/f)\nabla f\) yields \((g/f)^2=1\). In particular this part of the argument needs no open full-rank region.

Now take a connected separable family in the \(C^1\) topology with the same \(A\), containing \(f\). Use a countable dense list of poses to arrange one common full-measure subset of \(E\). On this subset every pose \(g\) takes values in \(\{f,-f\}\), by continuity and density. Connectedness of point evaluation forces \(g=f\) there for every pose.

For each fixed \(g\), put \(w=g-f\). Its Hessian has determinant zero almost everywhere. On \(E\) this follows by differentiating equality on a measurable set at its density points, twice. On \(\{\operatorname{rank}A=1\}\) the two Hessians are multiples of the same rank-one matrix. On \(\{A=0\}\) each Hessian is zero almost everywhere: at a nonzero scalar value divide by \(c_f f\), while on \(\{f=0\}\) the first derivative and then the Hessian vanish almost everywhere on that set. The same argument applies to \(g\).

The difference \(w\) vanishes on the boundary. If it were nonzero, one of \(w,-w\) would have a positive interior peak above all boundary values. Subtract any sufficiently small linear function. Its maximum is still interior, so the image of the Lipschitz gradient of \(w\) contains a disk of slopes. The area formula and \(\det D^2w=0\) almost everywhere give zero area for that image, a contradiction. Thus \(g=f\).

## Uniform version with changing targets and changing rims

Normalize the reach lower bound to 1 and suppose \(a\le a_*<2\), with aligned rims in a fixed bounded plane disk. Extend every scalar by zero off its own bounded plane disk. At the rim the value and gradient vanish. The scalar gradient and Hessian are bounded uniformly, by the signed-center estimate and the two focal inequalities in the scalar disk theorem. In detail \(|f|\le a_*/2\), \(|\nabla f|\le a_*/\sqrt{4-a_*^2}\), and every eigenvalue of \(c_fD^2f\) lies between \(-1/(1-f)\) and \(1/(1+f)\). Thus the eigenvalues of \(I-A_f\) lie in \([1/(1+|f|),1/(1-|f|)]\). The zero extension is uniformly \(C^{1,1}\). One can integrate the piecewise derivative bound along each plane segment, using the zero boundary gradient on the complement of its component intervals.

Suppose a sequence of such connected films had common-metric spectral errors tending to zero on their own canonical material coordinates but retained a fixed positive aligned disk displacement. Regard the zero-extended scalars as functions on one larger closed disk. Their compact connected sets of poses have a compact connected Hausdorff subsequential limit in \(C^1\) by the uniform bounds. Within each film the Gram matrices differ uniformly by \(o(1)\), since each is relatively \(o(1)\) from the same target and all true Grams are uniformly bounded. Outside the given rim all the extended Grams equal \(I\). The uniform two-sided spectral bounds give the same \(o(1)\) estimate for their positive matrix square roots. In particular the \(A_f\) of any two poses in a film differ uniformly in essential supremum by \(o(1)\).

Along any \(C^1\)-convergent subsequence of scalars their bounded Hessians converge weak-star to the Hessian of the limit. The coefficient \(c_f f\) converges uniformly. Consequently every pair of limit poses has the same \(A\) almost everywhere, and \(I-A\) retains a positive lower bound. The first part proves the limiting connected set is a singleton. The real position \(p=(x-c_f f\nabla f,c_f f)\) depends continuously on the scalar in \(C^1\), contradicting the proposed nonvanishing aligned displacement.

This is a compactness modulus for any fixed strict margin and bounded field of rims. Its proof gives no numerical threshold at one ppm. The [sharp two-endpoint construction](R940-a-planar-mouth-of-inradius-below-two-tube-radii-has-a-canonical-scalar-disk-and-a-sharp-height.md) also explains the connectedness hypothesis: \(f\) and \(-f\) always have identical canonical Gram matrices and need not be the same physical disk.
