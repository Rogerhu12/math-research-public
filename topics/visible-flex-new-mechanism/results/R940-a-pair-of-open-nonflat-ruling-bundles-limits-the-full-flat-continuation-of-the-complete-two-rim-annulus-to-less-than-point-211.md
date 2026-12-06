# Two nonflat bundles of material rulings bound the total flat width of the true two-rim return

Give the annulus its actual flat material coordinates \((s,\ell)\) with metric \(ds^2+d\ell^2\). Let its phase be \(\lambda=1\), its current outer rim \(s=W=.15\), and use the normal from the explicit return. The positive straight transition in the spatial curve has zero second form, whereas neighboring hard and helical subarcs have a nonzero second form with different kernels. An isometric flat continuation cannot independently steer these two kernels.

Here is the local continuation fact at \(C^2\) regularity. Write \(k=\mathrm{II}_{\ell\ell}\), and on any small open disk with \(k\ne0\) set \(u=-\mathrm{II}_{s\ell}/k\). These are continuous. The Gauss equation gives \(\mathrm{II}_{ss}=u^2k\). In flat Cartesian material coordinates the tangential parts of \(F_{ij}\) vanish. Equality of the mixed distributional derivatives of \(F\) followed by contraction with the \(C^1\) unit normal now gives the distributional identities
\[
 k_s+(uk)_\ell=0,\qquad (uk)_s+(u^2k)_\ell=0.
\]
The continuous closed forms \(dv=k(d\ell-u\,ds)\) and \(dm=uk(d\ell-u\,ds)\) have local \(C^1\) primitives. Since \(v_\ell=k\ne0\), \((s,v)\) are \(C^1\) coordinates. The identity \(dm=u\,dv\) gives \(m=M(v)\) and \(u=M'(v)\). At fixed \(v\), \(\ell_s=u\). Thus each such line is straight in material coordinates.

In particular, when the starting open interval has constant \(u=u_0\) and \(k\) is bounded away from zero on a smaller closed subinterval, its parallel bundle continues through any further wholly flat material band as long as its lines remain in the domain. To see the continuation, integrate \(\ell_s=u_0\) for the open interval of labels \(v\). The inverse function \(v(s,\ell)=v(s_0,\ell-u_0(s-s_0))\) then has the same nonzero derivative \(k\) along each line. At a supposed first interior terminal cross-section continuity restores the same data, bounded away from zero on any smaller compact interval. The local primitive construction extends those lines across that section. Equivalently one can iterate compact local patches on any closed prospective central line, retaining the original slightly wider interval. This argument needs no third material derivative. At every propagated point the vector \(\partial_s+u_0\partial_\ell\) belongs to the kernel of a nonzero second form.

Measure \(\ell\) on the upper hard strip from \(y=0\). A neighborhood of the true hard point \(y=.84\) gives \(u=0\) and \(k>0\), since the original cutoff has not begun and \(q'(y)>0\). On the new helical subarc at its positive parameter \(v=.01\), a neighborhood gives \(u=-U\), \(U>0\), and \(k<0\). These are material statements about the actual complete 2-jets. At \(s=0\) their \(\ell\)-coordinates are respectively \(w(.84)\) and \(w(y_*)+d_0+L(.01)\), where
\[
 w'(y)=\sqrt{1-P^2q(y)^2},\quad \theta(v)=\alpha(1-\cos(\pi v))/2,\quad
 L(v)=\sqrt{1+U^2}\,\theta(v)/.985+.03v .
\]
Their two lines intersect at
\[
 s_*=\frac{w(y_*)-w(.84)+d_0+L(.01)}{U}.
\]
This lies beyond the present rim by the all-phase positive-domain certificate. Bounding \(w(y_*)-w(.84)<.9974-.84\) gives the finite ceiling tested by the directed witness kernel. At an interior intersection, the same nonzero symmetric form would have the two linearly independent kernel vectors \(\partial_s\) and \(\partial_s-U\partial_\ell\). This excludes a full continuation to the intersection as an isometric strip with the same Cartesian flat metric. Cutting the domain before these two particular lines meet, or fitting genuinely nonflat material, changes the extension problem.

The opposite signs also have a consequence for a prospective radially symmetric end-cap metric. By continuity, on every sufficiently close material circle the normal quadratic form still has a positive and a negative value at two distinct points. An everywhere strictly positive \(K\) on that circle would force the second form to be definite with a single common sign, since the circle is connected. Thus if \(K\) depends only on \(s\), it must satisfy \(K(s)\le0\) throughout some initial interval beyond this seam. Further inside an attached disk the geodesic boundary condition instead gives \(\int K\,dA=2\pi\), so a purely negatively curved cap also fails. The conclusion concerns the actual material rim and does not impose a curvature sign on an unrelated interior cap.

Run 47685221901, job 146195106662, bounds the collision ceiling above by .360566893 in original \(s\)-coordinates and the remaining possible flat width beyond the existing rim by .210566893. It verifies \(U>.99644010\), \(d_0<.200515\), and \(L(.01)<.001368819\) using 128-bit Arb on the actual analytic phase. Artifact 16002911547 (9215 bytes, SHA-256 5ea9e7e5ecd08c6ebef645cb28f605fe4f9dd73d00ee430266ad0badd41ed13d) includes the witnessed enclosure.
