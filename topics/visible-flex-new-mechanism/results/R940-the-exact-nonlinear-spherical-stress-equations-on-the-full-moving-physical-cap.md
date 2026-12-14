# Exact nonlinear spherical stress equations on the complete moving cap

The [prepared 142-link sphere](./R940-two-certified-star-centers-and-one-isometric-waist-on-the-complete-macroscopic-142-link-motion.md) gives two strictly positive star centers, an exactly isometric waist cylinder and two simultaneous displacement witnesses on its rim. Use the true angular projection of one complete cap about its certified center and attach the complementary round angular disk as in the [cap completion](./R940-the-true-negative-support-and-a-round-cap-completion-of-the-142-link-radius-equation.md). The following equations test a fixed positive comparison on the whole physical disk. They avoid differentiating the new radial field twice. The independent angular unknown contributes an explicit quadratic term.

Write \(\sigma\) for the unit round metric and \(n\) for its inclusion in \(\mathbb R^3\). On the physical disk the given position in this chart is \(X=C+rn\). All tensors below are pulled to this chart, separately at each time. Let \(G=dX^\top dX,\ b=(X-C)\cdot N>0,\ \mathrm{II}=-N\cdot D^2X,\ u=\log r,\ A=g/r^2,\ E=(g-G)/r^2\). Here \(g\) is a single tensor on the marked material disk. On the attached disk extend \(E\) by zero. The positive open waist strip permits matching this extension smoothly when \(g\) and \(G\) coincide there. Integrals use normalized round area on the entire sphere. Terms involving radial changes have support in the physical disk.

## Signed equations and angular remainder

For a real, orthonormal spherical harmonic \(Y\) with \(-\Delta Y=\lambda Y\), \(\lambda=\ell(\ell+1),\ \ell\ne1\), set
\[
  Z_Y=\frac{\nabla^2Y+(\lambda-1)Y\sigma}{2(\lambda-2)} .
\]
The Ricci commutator gives \(\operatorname{div} Z_Y=0\), and \(\operatorname{tr}Z_Y=Y/2\). For \(\ell=0\) this is \(Y\sigma/4\). Use \(\langle S,T\rangle=\int S:T\). Change the physical radial length to \(r e^\phi\) while keeping the material label, where \(\phi\) is smooth and supported away from the waist. The metric required of the angular directions is
\[
  h_\phi=e^{-2\phi}A-(du+d\phi)^{\otimes2}.
\]
On the complementary angular disk set \(h_\phi=\sigma\). Then at arbitrary finite amplitude
\[
 \begin{split}
 \langle Z_Y,h_\phi-\sigma\rangle
 ={}&\langle Z_Y,E\rangle
       -2\int\phi\,Z_Y:(\mathrm{II}/b+E)\\
   &+\int(e^{-2\phi}-1+2\phi)Z_Y:A
       -\int Z_Y:(d\phi)^{\otimes2}. \tag{1}
 \end{split}
\]
Indeed \(G/r^2=\sigma+du^{\otimes2}\) and the physical radial graph gives \(\nabla^2u=\sigma+du^{\otimes2}-\mathrm{II}/b\). Expand \(h_\phi\) and integrate the mixed product once by parts. Only a zero boundary value of \(\phi\) is needed for the integration. Compact support leaves the position and both material jets on the actual seam unchanged.

For any spherical angular diffeomorphism \(F=n+W\), put \(\xi=W-(n\cdot W)n\). The unit constraint gives the finite tensor identity
\[
 F^*\sigma-\sigma=\mathcal L_\xi\sigma+(dW)^\top dW-|W|^2\sigma. \tag{2}
\]
It follows by differentiating in the ambient space and using \(2n\cdot W=-|W|^2\). If the reconstructed embedding is \(C+r e^\phi F\), exact agreement with \(g\) on the material disk, together with \(F=\mathrm{id}\) on the planted disk, requires that (1) equal
\[
   \int Z_Y:\big((dW)^\top dW-|W|^2\sigma\big) . \tag{3}
\]
For an actual Gram estimate \(-e g\le G_{\rm new}-g\le e g\), the absolute difference between (1) and (3) is at most \(e\int_P\|A_\phi^{1/2} Z_Y A_\phi^{1/2}\|_*\), where \(A_\phi=e^{-2\phi}A\), the star denotes the nuclear norm and the contractions use \(\sigma\). This follows directly from \(G_{\rm new}-g=r^2e^{2\phi}(F^*\sigma-h_\phi)\). These estimates retain signed cancellation across the whole disk.

There is a direct full-tensor check for an angular correction computed in tangent coordinates. For a tangent vector field \(v\) choose \(F=(n+v)/\sqrt{1+|v|^2}\). With \(M=I+\nabla v\),
\[
 F^*\sigma
 =\frac{M^\top M+v^\flat\otimes v^\flat}{1+|v|^2}
  -\frac{((\nabla v)^\top v)^{\otimes2}}{(1+|v|^2)^2}.
\]
This is differentiation and orthogonal projection onto \(F^\perp\). Using it in \(d(r e^\phi)^{\otimes2}+r^2e^{2\phi}F^*\sigma\) prices the metric of a real physical position. Small \(C^1\) angular fields give diffeomorphisms by local invertibility and degree one. The actual principal curvatures and the tube still require their own estimates.

## Linear recovery and the omitted degrees

In the infinitesimal decomposition \(E=2w\sigma+\mathcal L_\xi\sigma\), the equations \(\langle Z_Y,E\rangle=\int wY\) recover every coefficient of \(w\) except the degree-one gauge, fixed by round centering. For completeness the trace-free Hessians of degree \(\ell\ge2\), and their symmetric quarter rotations, span the trace-free part. Project onto the gradient and rotated-gradient vector harmonics using integration by parts. The orthogonal residual has vanishing divergence and trace, hence in a stereographic conformal chart it is a holomorphic quadratic differential. Its regularity at the other stereographic pole forces it to vanish. By the integrated Bochner identity, \(\|\operatorname{Hess}^{\circ}Y\|_2^2=\lambda(\lambda-2)/2\). Consequently for \(L\ge1\)
\[
 \|(w-\operatorname{tr}E/4)_{\ell>L}\|_2
 \le \sqrt{\frac{\lambda_{L+1}}{8(\lambda_{L+1}-2)}}\,\|(E^\circ)_{\ell>L}\|_2 .
\]
Expanding the numerator of \(Z_Y\) as \(\operatorname{Hess}^{\circ}Y+(\lambda/2-1)Y\sigma\) gives the estimate term by term. A finite moment norm omits both this tail and the physical angular terms in (3).

## A uniform converse when the angular conformal equation is solved

Suppose a positive \(h_\phi\) has the normalized isothermal development \(F\) on the completed sphere. Write \(A_F=F^*\sigma,\ h_\phi=(1+a)A_F\), \(J_F=dA_F/dA_\sigma\), and normalize by \(\int F\,dA_{h_\phi}=0\). For this paragraph \(F\) can move on the planted cap. Include its actual contribution there in (3), as required by (2). Set \(m_Y\) equal to (1) minus (3), so \(m_Y=\int Z_Y:a A_F\). If
\[
  c=\tfrac{\sqrt5}{2}\|A_F-\sigma\|_{L^\infty(\mathrm{HS})}
          +\sqrt3\,\|n-J_F F\|_\infty<1,
\qquad
  \|a\|_2\le \frac{2}{1-c}\big(\sum_{\ell\ne1,m}|m_Y|^2\big)^{1/2}. \tag{4}
\]
Here the displayed bound on \(c\) is the hypothesis, and the bound on \(a\) is the conclusion. A rotation of \(F\) can first align its frame. Indeed, the \(Z_Y\)'s are orthogonal by Bochner. Their squared norms are \(1/8\) in degree zero and \((\lambda-1)/(4(\lambda-2))\le5/16\) otherwise. Hence the map of a tensor to its moments has operator norm at most \(\sqrt5/4\) on \(L^2\). Since \(\int F J_F=0\), centering gives \(\int FJ_Fa=0\). In normalized area \(\|P_1a\|_2=\sqrt3|\int n a|\). Applying these two bounds and the triangle inequality proves (4). If \(a\) has known global Lipschitz constant \(L\), then for every \(0<s\le\pi\)
\[
 \|a\|_\infty\le Ls+\|a\|_2/\sin(s/2).
\]
This follows by integrating over a round ball of radius \(s\) centered at a point of maximal absolute value. Alternatively, at exact zero right side (4) forces \(F^*\sigma=h_\phi\) without any Lipschitz estimate. For an exact cap match the angular isometry on the open auxiliary round disk is a single rotation, removable globally. At finite tolerance one must pay the physical seam repair from the cap-completion result and test curvature. No frequency-dependent response constant occurs in (4); the full sum and the hypotheses on the angular map are still required.

## Actual polar response on the macroscopic sphere

One can arrange that **every prescribed finite set of these scalar equations has a surjective physical radial differential at all times**, on the same complete macroscopic input. This quantifier concerns each fixed finite degree and gives no uniform inverse as the degree increases.

Use the pole shared by the two vertical mirrors. Its tangent plane is horizontal (the fixed top material pole has both coordinate reflection directions in its tangent plane), its outward unit normal is vertical and its star support equals its distance \(d_t\) to the corresponding star center. In particular \(d_t>.3098>.29871\). Replace a small cap around it by the sphere centered at \(C\) of radius \(d_t\), with support cutoff inside a slightly larger cap. The two surfaces share their position and first jet there. In regular horizontal coordinates their graph difference is \(O(s^2)\), its gradient \(O(s)\) for polar distance \(s\), uniformly on the time interval. The logarithmic cutoff from the waist preparation makes the new Hessian a convex combination of the two old Hessians plus \(O(1/\Lambda)+o(1)\). The auxiliary sphere has absolute curvature \(1/d_t\), strictly below the reciprocal of the required tube. The compact near-chord/far-chord argument from the waist proof restores any sufficiently small strict reduction in reach. The reported macro inequalities have positive room for this operation. The two mirrors and waist stay fixed, and the regular-value argument at the marked waist permits the changed initial surface. Parametrize a smaller common cap by the same true angular coordinates using the old star chart and a local equivariant extension to the old material disk. Such a family can be obtained by isotopy extension on nested disks, choosing the pole chart first and shrinking the common angular radius on the compact time interval. At the initial time use the same registration before fixing its metric.

Now take the single common comparison to be the *actual prepared initial metric*. On this inner angular cap \(g=d_0^2\sigma,\ b=d_t,\ \mathrm{II}=d_t\sigma\). Therefore \(\mathrm{II}/b+E=(d_0/d_t)^2\sigma\). For independent real harmonics \(Y_i\), \(\ell_i\ne1\), let \(\chi\ge0\) be smooth, supported inside this fixed chart and positive on a small open set. Take the true controls \(\phi=\chi\sum c_iY_i\). The differential in (1) at \(c=0\) is
\[
   -(d_0/d_t)^2\big[\int \chi Y_iY_j\big]_{ij}.
\]
The matrix is positive definite before the common negative factor, by analyticity and independence on the sphere. Compactness of the time interval gives a uniform local parameter inverse for this *fixed finite list*, continuously in time, for right sides near the initial row values at each time. The same construction respects the material mirrors for the independent invariant harmonics by an invariant cutoff. Reflection supplies the other physical half. The operation can preserve the stated strict diameter and displacement bounds and a tube larger than one tenth of the new initial diameter by using the original strict margins before both cutoffs. The input, the open controlling chart and the static comparison are fixed before choosing the list.

This supplies freely adjustable signed loads on a whole actual moving disk. Small errors in a finite number of (1) do not control positive definiteness of \(h_\phi\), its full curvature error, the angular quadratic remainders, or the tube of the final physical map. The remaining task is the full-disk estimate for one fixed input.
