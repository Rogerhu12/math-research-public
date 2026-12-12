# A thick negative-curvature helicoidal patch has no continuous active principal line

Fix \(R>0\). There is a \(C^{1,1}\) embedded open patch with both signed normal-chord inequalities at radius \(R\), all of whose smaller open patches exhibit the following behavior. At almost every point one signed principal curvature is \(+1/R\) or \(-1/R\), the other has absolute value below \(3/(8R)\), and
\[
             -3/8<R^2K<-1/8.
\]
Each sign occupies positive area in every open set. The active principal line has no continuous representative on any open subset. This addresses the geometric regularity hypothesis in the [active-line pressure obstruction](R940-no-lipschitz-active-principal-line-even-with-measurable-sign-switching.md). The constructed patch has no prescribed intrinsic metric or variational pressure. A separate Codazzi argument below rules out regular two-branch representations of such a pressure candidate with a fixed regular metric.

### A realized second fundamental form

Use the physical helicoidal immersion
\[
 X(s,v)=(\rho(s)\cos v,\rho(s)\sin v,z(s)+hv),\qquad
 \rho'=\cos\alpha,\quad z'=\sin\alpha,\quad h=\rho(0)=R,\quad z(0)=\alpha(0)=0.
\]
Set \(F=h\sin\alpha,\ G=\rho^2+h^2,\ w^2=G-F^2\). The material first form is \(ds^2+2F\,ds\,dv+G\,dv^2\). In the cylindrical unit frame take the normal
\[
 N=(-\rho\sin\alpha,-h\cos\alpha,\rho\cos\alpha)/w .
\]
With the sign convention \(S=dN\), the coordinate coefficients of the second form are
\[
 b_{ss}=-\rho\alpha'/w,\qquad b_{sv}=h\cos^2\alpha/w,\qquad
 b_{vv}=-\rho^2\sin\alpha/w .
\]
In the orthonormal frame \(e_2=X_v/\sqrt G,\ e_1=\sqrt G(X_s-FX_v/G)/w\) the entries are
\[
 q=b_{vv}/G,\qquad m=(b_{sv}-Fb_{vv}/G)/w,\qquad
 a=\frac{G}{w^2}\left(b_{ss}-2Fb_{sv}/G+F^2b_{vv}/G^2\right).
\]
Here \(q,m\) depend smoothly only on the current \(\rho,\alpha\); the coefficient of \(\alpha'\) in \(a\) is \(-\rho G/w^3\).

Let \(\sigma(s)\in\{-1,1\}\) be measurable with both values attained on sets of positive measure in every nonempty interval. One construction enumerates a countable interval basis, inserting two disjoint positive-measure nowhere-dense compact sets in each interval away from the finitely many already chosen, and assigning opposite signs to the two unions. Put \(c=1/R\) and prescribe
\[
                   a=\sigma c-\frac{m^2}{\sigma c-q}.
\]
This gives a first-order ODE for \((\rho,\alpha,z)\). Its right-hand side is measurable in \(s\), bounded, and uniformly locally Lipschitz in the state near the initial data, since \(\rho G/w^3\ne0\) and \(q=0\) there. Local integral iteration yields a Lipschitz \(\alpha\) and \(C^{1,1}\) functions \(\rho,z\). The parametrization has full rank and is an embedded graph on a small rectangle.

The orthonormal shape matrix has eigenvalues \(\sigma c,\ \nu=q-m^2/(\sigma c-q)\). At the initial state \(q=0,\ m=c/2\) and \(\sigma\nu/c=-1/4\) for either choice. Shrink the rectangle once for both branches to get the stated strict interval for \(R^2K\). Its unit active lines are parallel to \((\sigma c-q,m)\). The two candidate lines depend continuously on \((s,v)\) and are separated in projective angle on the whole rectangle. Each color has positive measure in any smaller coordinate box. A continuous representative agreeing almost everywhere would then agree everywhere with both distinct candidate lines.

### Signed reach on the patch

For completeness, any \(C^{1,1}\) surface graph satisfying the two-sided shape bound \(|S|\le 1/R\) almost everywhere obeys on a sufficiently small interior patch
\[
           2R\,|N(p)\cdot(X(q)-X(p))|\le |X(q)-X(p)|^2
                  \qquad\text{for every pair }p,q .
\]
To see this, convolve the graph function on a larger coordinate disk. On a compact subdisk its tangent planes, metric, and normals change by \(O(\delta)\) over the convolution radius \(\delta\). Its Hessian is uniformly bounded. Taking the signed second-form inequalities before averaging, and evaluating on the same fixed material vector, gives the smooth graph bounds \(|S_\delta|\le 1/R+C\delta=:1/R_\delta\). Choose the inner disk small enough that two of its points are joined by a shortest geodesic staying inside the larger subdisk with length \(L<\pi R_\delta/2\). This follows by comparing a coordinate chord with the length needed to reach the enclosing boundary, using common metric bounds. The unit tangent on the smooth geodesic turns through angle at most \(|u-v|/R_\delta\) between arclengths \(u,v\). Integrating its component along the initial normal bounds the signed height by \(R_\delta(1-\cos(L/R_\delta))\). Integrating the scalar product of two tangents over the arclength square gives a squared chord of at least \(2R_\delta^2(1-\cos(L/R_\delta))\). The proposition follows by \(C^1\) convergence for each pair.

In particular, for every normal offset \(p+sN(p)\), \(|s|<R\), and distinct foot \(q\), its squared distance to \(q\) exceeds \(s^2\) by at least \((1-|s|/R)|q-p|^2\). This proves injectivity of the full open normal bundle over the patch. Reach of a closed completion, including interactions with its exterior, is a separate condition.

### On a fixed regular metric, two regular candidate fields leave an open pure phase

Let \(g\) be a \(C^2\) metric on a disk with \(-c^2<K<0\). Suppose a \(C^{1,1}\) isometric immersion has second form \(b\) agreeing almost everywhere with one of two \(C^1\) candidate fields \(b_+,b_-\). On each phase require the indicated extreme signed eigenvalue \(\pm c\) and determinant \(K\) in \(g\)-orthonormal frames. Every nonempty open subset contains a smaller open subset on which one phase holds almost everywhere.

Otherwise restrict to an open set where both phases have positive measure in every subdisk. The determinant and signed-eigenvalue identities then hold for both full fields throughout by continuity, with traces \(\pm d\), \(d=c+K/c>0\). Write \(b=b_-+\chi D,\ D=b_+-b_-\). Distributional Codazzi holds for the actual immersion. It follows either by commuting mixed distribution derivatives of the immersion and expanding against the Lipschitz normal, or by smooth local convolution and passage in distributions using strong local \(W^{2,p}\) convergence for finite \(p\). The derivative of \(\chi\) in Codazzi is multiplied, in coordinates, by the matrix with columns \(D_{2j},-D_{1j}\); all other terms are locally bounded. Where \(D\) is invertible, these two equations put \(\chi\) in \(W^{1,\infty}_{\rm loc}\), which makes this indicator constant on a small connected neighborhood. Thus \(\det D=0\) everywhere. Its nonzero trace gives rank one.

Choose a local \(C^1\) orthonormal frame with \(e_2\) in \(\ker D\). In this frame the two candidates share their second column. Their equal determinants and nonzero trace difference force the common \(22\) entry to vanish. Consequently
\[
 b=\begin{pmatrix}\sigma d&m\\m&0\end{pmatrix},\qquad
 m^2=-K,\qquad d=c-m^2/c,\qquad \sigma=2\chi-1.
\]
Write \(\nabla_{e_i}e_1=\omega_i e_2\). The two Codazzi equations become
\[
 e_2 m=2\omega_1m-\omega_2\sigma d,\qquad
 e_2(\sigma d)=e_1m+\omega_1\sigma d+2\omega_2m .
\]
All coefficients outside \(\sigma\) are continuous. Both signs occur densely in measure, so the first identity gives \(\omega_2=0,\ e_2m=2\omega_1 m\). The second puts \(e_2\sigma\) in \(L^\infty_{\rm loc}\). In a \(C^1\) flow box for \(e_2\), apply the one-dimensional weak derivative along almost every flow line. A Lipschitz representative of a binary function is constant there. Hence \(e_2\sigma=0\) distributionally. Comparing signs again gives \(e_1m=0,\ e_2d=\omega_1d\). Differentiating \(d=c-m^2/c\) now yields \(\omega_1(d+4m^2/c)=0\). The frame is parallel in both directions, which contradicts \(K<0\).

In the explicit helicoid the two regular alternatives in the shape formula generally have different determinants at the same material point. The selected curvature is only measurable. On a regular fixed negative-curvature metric, the last argument shows why varying the normal curvature sign in two regular candidate fields cannot supply a dense mixture. It leaves open mixtures without such regular fields, as well as matching to the macroscopic marks, common metric and global tube of a closed moving sphere.
