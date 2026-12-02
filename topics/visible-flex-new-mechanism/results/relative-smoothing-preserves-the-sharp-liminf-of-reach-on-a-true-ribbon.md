# Relative smoothing of a positive-reach closed surface with a prescribed genuine ribbon

Let \(M\subset\mathbb R^3\) be a compact connected embedded \(C^{1,1}\) surface without boundary, of reach at least \(R>0\). Let \(K\) be a compact subset of a relatively open part where \(M\) is \(C^k\), \(2\le k\le\infty\). There exist compact connected \(C^k\) embedded surfaces \(M_\varepsilon\), equal to \(M\) on an ambient neighborhood of \(K\), such that
\[
 d_H(M_\varepsilon,M)\longrightarrow0,\quad
 \operatorname{diam}(M_\varepsilon)\longrightarrow\operatorname{diam}(M),\quad
 \liminf_{\varepsilon\downarrow0}\operatorname{reach}(M_\varepsilon)\ge R.
\]
For every sufficiently small \(\varepsilon\) the new surface is a single graph over \(M\) along the old normal lines. In particular its topology is exactly that of \(M\). This result is conditional only on the geometric surface and its smooth part. Smoothing an arbitrary surface need not preserve a global intrinsic Killing field.

Choose the exterior orientation and let \(d\) be the globally signed distance to \(M\), positive outside. Set \(U_b=\{|d|<b\}\). On \(U_b\), \(0<b<R\), the projection \(\pi\) is single-valued and
\[
 \nabla d(x)=n(\pi(x)),\qquad \operatorname{Lip}_{U_b}(\nabla d)\le (R-b)^{-1}.
\]
Here is a direct bound for its constant. The tangent open balls, of radius \(s<R\) and centers \(p\pm s n(p)\), lie in opposite components of the complement. A positive-side ball at \(p\) is disjoint from the negative-side ball at \(q\), and conversely. Square and add the two center-distance inequalities to obtain \(|n(p)-n(q)|^2\le |p-q|^2/s^2\); send \(s\uparrow R\). The chords also satisfy \(|(q-p)\cdot n(p)|\le |q-p|^2/(2R)\). Writing \(x=p+u n(p), y=q+v n(q)\) with \(|u|,|v|\le b\), this gives \((x-y)\cdot(p-q)\ge(1-b/R)|p-q|^2\). The two estimates prove the gradient bound. The differentiability and normal-line assertions follow from the nearest-point properties of positive reach, or directly from uniqueness of the minimizing projection and the local orientation. The signed distance is \(C^k\) on a sufficiently small ambient neighborhood of \(K\): the normal parametrization of a \(C^k\) patch has a local \(C^{k-1}\) inverse for a sufficiently short normal depth and \(\nabla d=n\circ\pi\). For \(k=2\) continuity and compactness of the local Weingarten map suffice. See Federer, *Curvature measures*, §§4.8 and 4.18, [DOI](https://doi.org/10.1090/S0002-9947-1959-0110078-1).

Fix \(0\le\chi\le1\) smooth, equal to one on a neighborhood of \(K\) and supported where this local signed distance is \(C^k\). Let \(d_\varepsilon=d*\eta_\varepsilon\) for a nonnegative smooth unit mollifier supported in the \(\varepsilon\)-ball, and put
\[
                    f_\varepsilon=\chi d+(1-\chi)d_\varepsilon .
\]
This is globally \(C^k\); \(d\) is globally 1-Lipschitz, so \(|f_\varepsilon-d|\le\varepsilon\) everywhere. On every fixed strictly smaller tube \(\nabla f_\varepsilon\to\nabla d\) uniformly. For every fixed \(0<b<R/2\), on \(U_b\) and for \(\varepsilon<b\),
\[
          \|D^2 f_\varepsilon\|_{\rm op}\le (R-2b)^{-1}+o_\varepsilon(1).
\]
Indeed the two principal terms \(\chi D^2d+(1-\chi)D^2d_\varepsilon\) have this common bound by convexity of the operator norm and the \(U_{2b}\) gradient estimate. The terms involving \(D\chi,D^2\chi\) tend uniformly to zero from \(C^1\) convergence. Where the unsmoothed function could fail to be twice differentiable \(\chi\) vanishes on a neighborhood.

The zero set \(M_\varepsilon\) is contained in \(U_{2\varepsilon}\). On every segment \(p+t n(p)\), \(|t|\le b\), the normal derivative of \(f_\varepsilon\) tends to one uniformly. At \(t=\pm2\varepsilon\) the two signs are strict. Each such segment has exactly one zero, depending continuously on \(p\); every zero is so obtained. The nonvanishing gradient and the implicit function theorem give a \(C^k\) embedded surface. Its nearest-point map to \(M\) is a homeomorphism and the Hausdorff and diameter assertions follow. On the region with \(\chi=1\) the zero sets agree exactly.

To check reach, fix \(0<r<R\). If a sequence \(\varepsilon_j\downarrow0\) failed the tangent-chord characterization of \(\operatorname{reach}\ge r\), some distinct \(x_j,y_j\in M_{\varepsilon_j}\) would satisfy
\[
 |(y_j-x_j)\cdot n_{\varepsilon_j}(x_j)|>|y_j-x_j|^2/(2r).
\]
Pass to convergent subsequences with \(x_j\to p,\ y_j\to q\) in \(M\). If \(p\ne q\), convergence of the normals contradicts the old inequality with \(R>r\). If \(p=q\), choose \(b\) so \(R-2b>r\). For large \(j\) the entire segment \([x_j,y_j]\) lies in \(U_b\) and \(|\nabla f_{\varepsilon_j}(x_j)|\to1\). Taylor's bound at its two zero endpoints gives
\[
 |(y_j-x_j)\cdot n_{\varepsilon_j}(x_j)|
 \le\frac{\sup_{[x_j,y_j]}\|D^2 f_{\varepsilon_j}\|}
            {2|\nabla f_{\varepsilon_j}(x_j)|}\,|y_j-x_j|^2.
\]
The coefficient is eventually strictly below \(1/(2r)\). This proves the reach claim for every \(r<R\).

For a genuine ribbon contained in an open \(C^k\) part of a closed skin, take \(K\) to be a narrower closed ribbon containing the actual labelled witness and the trajectory of any designated helical patch. A positive reach-to-diameter surplus and a material-to-diameter surplus survive this smoothing whenever the witness motion itself is supplied on the preserved ribbon. The theorem supplies neither the continuous skin reach hypothesis nor a same-metric realization on the part that was smoothed. In particular a finite skin merely lying near a genuine ribbon needs a separate exact inclusion or a controlled graft first.
