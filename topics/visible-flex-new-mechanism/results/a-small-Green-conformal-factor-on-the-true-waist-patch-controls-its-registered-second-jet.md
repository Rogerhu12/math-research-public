# The local Green conformal factor controls the registered second jet on the true swept waist patch

Use the [four-axis and transported-patch criterion](four-axial-witnesses-and-one-transported-waist-patch-suffice-for-the-marked-radius-sphere.md). Fix a connected open portion $U$ of the genuine cylindrical waist. It contains the mirror intersection $(t,u)=(0,\pi/2)$, the whole swept marking set, and some extra room on all sides. On $U$ suppose exactly that $g=dt^2+du^2$, $X_D=(\gamma(u),t)$ and $R=|X_D|$. Its angular map $\omega_D=X_D/R$ is a local diffeomorphism, since the horizontal oval has positive support. For $h=(g-dR\otimes dR)/R^2$ we have $h=\omega_D^*\sigma$, where $\sigma$ is the unit spherical metric. In particular $h$ is fixed and smooth on this genuine piece. Let a global mirror-registered positive conformal diffeomorphism $\omega$ satisfy $\omega^*\sigma=e^{2q}h$. Use the usual north and axial orientation. The same conventions are used for $\omega_D$.

For any fixed smaller compact swept set inside $U$ there is a direction adjustment equal to $\omega_D$ near this set and equal to $\omega$ outside $U$. Its $C^2$ distance from $\omega$ is at most $C_U\epsilon$ if
\[
 \sup_U |q|\le\epsilon,\qquad 0\le\epsilon\le\epsilon_U .
\]
A compact connected set of fixed paths from the mirror intersection to the support of the cutoff must fit inside $U$. This is automatic after choosing a slightly smaller connected collar around a compact swept rectangle and the mirror intersection. No global first derivative bound on $q$ or small curvature residual on the rest of the sphere enters this estimate. This argument applies to a genuine conformal diffeomorphism. Independent discrete conjugate and Green arrays require their own conjugacy and approximation control.

On the true collar the conformal curvature formula gives
\[
 \Delta_hq=1-e^{2q}.
\]
On a fixed compact enlargement of the path set, choose spherical charts about each point that contain the same centered stereographic disk of radius $a>0$. The charts come from $\omega_D$ and can always be decreased to be injective. In such a disk the Euclidean Laplacian has right-hand side bounded by $8 e^2\epsilon$ for $\epsilon\le1$. The harmonic extension of the boundary values has Euclidean gradient at its center at most $2\epsilon/a$, by the disk Poisson formula. For the zero-boundary potential the gradient of the disk Green kernel at its center has magnitude at most $1/(2\pi |y|)$. Integration bounds this second gradient by $8ae^2\epsilon$. The spherical metric has scale 2 there, giving
\[
 |dq|_h\le (a^{-1}+4ae^2)\epsilon
\]
through the whole compact enlargement. The same estimate follows by approximation for classical interior solutions with continuous boundary values.

Both angular maps send the base label to the positive horizontal mirror axis. Reflection in the waist and in the vertical meridian makes the two coordinate tangent lines at this point invariant. The north-side choice and the degree-one registration fix both signs. Thus there is no remaining donor rotation to choose here: the base differentials differ only by the factor $e^q$. In particular $v=\omega-\omega_D$ vanishes at the base point and $|dv|_h\le C\epsilon$ there. The sphere Gauss formulas for the two maps give, on the same paths,
\[
 \nabla_h^2 v =
 d\omega\big(dq\otimes{\rm Id}+{\rm Id}\otimes dq
                -h\otimes\nabla_hq\big)
 -h\otimes(e^{2q}\omega-\omega_D).
\]
The first displayed tensor on the right means the bilinear map
$(Y,Z)\mapsto dq(Y)Z+dq(Z)Y-h(Y,Z)\nabla_hq$.
Since $|d\omega|_{\rm op}=e^q$, the Hessian is bounded by $C_U\epsilon+C|v|$. Integrating $v$ and $dv$ in a parallel frame along paths of uniformly bounded length gives $\|v\|_{C^2}\le C_U\epsilon$ on the cutoff support. Constants depend on this fixed physical collar, including its angular and radial clearance. They need not be small when the available waist strip is narrow.

Choose a fixed smooth cutoff equal to one near the swept patch and form the unit normalization of $\omega-\chi v$. The denominator stays bounded below and the new map is within $C_U\epsilon$ in two derivatives. It is a local diffeomorphism on the changed region by the lower singular-value bound for $d\omega$ there, and elsewhere by the original hypothesis. Its homotopy to the original direction map gives degree one and hence a global diffeomorphism. Mirror-related copies of the adjustment can be taken together with an invariant cutoff, so the four axes and central symmetry are retained. The implied change in the physical position $R\omega$ and its first two derivatives is $O_U(\epsilon)$ because $R$ is the fixed genuine radius on the cutoff support. The same transported marks can be used on that exact patch in every subsequent refinement.

In particular, suppose on one fixed material sphere a sequence of such raw maps has $\|q\|_{\infty,M}\to0$, a uniform strict signed origin-support and principal-curvature margin sufficient for the global normal tube, and the required strict diameter bound. Outside the cutoff its metric is exactly $dR^2+e^{2q}(g-dR^2)$, whose relative error against $g$ is at most $e^{2\|q\|_\infty}-1$. The adjustment adds $O_U(\epsilon)$ on its support. The local curvature and support margins persist there, since the true-patch first form is uniformly positive definite and its derivatives through order two are bounded. The remaining part of the image is unchanged as a set of points with normals and shape operators. The [signed support and curvature criterion](effective-uniformization-of-the-squared-radius-metric-restores-a-closed-thick-material-sphere.md) therefore still gives the prescribed global tube. These statements reduce the separate patch-gluing requirement on this route to the single local conformal error. Constructing the required sequence, or certifying the error of a computed finite Green map, remains a separate whole-sphere problem.
