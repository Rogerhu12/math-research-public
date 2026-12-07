# Four common Cauchy sectors give a nonradial metric outside a genuinely twisted disk

Consider the nonreal two-harmonic disk with \(P_0=4\), \(\kappa=0.1+0.04i\), and phases \(0\le t\le\pi/4\). On its incoming circular boundary its physical second form in the geodesic orthonormal frame has coefficients
\[
 n_t=-\Re(bw e^{2i(u+t)}),\qquad
 m_t=\Im(b e^{2i(u+t)}),\qquad
 k_t=\Re((b/w)e^{2i(u+t)}).
\]
These are the actual coefficients of the same immersion evaluated on its shifted registered boundary, before any common spatial rigid motion. In particular \(K<0\) and each circular boundary has four transverse zeros of \(k_t\). A whole-circle continuation by distinct analytic radial data is constrained by the registered transverse-zero jet argument. Here the extension changes the intrinsic metric as a function of both material coordinates.

Write \(A=\arg(b/w)\) at the boundary and \(T=\pi/4\). The four material sectors centered at \(u=-A/2-T/2+j\pi/2\) with half-width \(\pi/16\) satisfy \(|k_t|\ge |b/w|\sin(\pi/8)\) simultaneously at every time. Select a smooth function \(\chi\) supported strictly inside this common safe set. Use arclength \(s\ge0\) from the old circle. In Fermi coordinates define the same metric for every time by
\[
 g=ds^2+P(s,u)^2du^2,\qquad P_{ss}=-K(s,u)P .
\]
Use the two old boundary data \(P(0,u),P_s(0,u)\) and a nonradial prescription \(K=K_{\mathrm{old}}+s\chi(u)\), or a smooth bounded profile with this first derivative. The centers of the angular windows may move smoothly with the native \(b/w\) as \(s\) increases. A sufficiently short positive collar has \(P>0,K<0\).

With \(n=(K+m^2)/k\), the true equations on the enlarged safe sectors are
\[
 m_s=P^{-1}n_u-2(P_s/P)m,\qquad
 k_s=P^{-1}m_u+(P_s/P)(n-k).
\]
Their two characteristic speeds, up to the choice of transport sign, are \((m\pm\sqrt{-K})/(Pk)\), distinct and bounded on the common sectors for small \(s\). Classical strictly hyperbolic local existence, uniqueness and finite propagation for smooth Cauchy data give a common positive width for this compact time family. In the angular buffers outside the domain of influence the data and solution equal the native disk extension. Use that native solution on the remaining angles, including every zero of \(k_t\). This assembles a single periodic second form solving the complete equations. Differentiating Gauss at the seam gives the nonzero change \((n_t)_s-(n_t^{\rm old})_s=K_s^{\rm new-old}/k_t\) on the active sectors.

For every phase integrate \(X_s=T,\ T_s=nN,\ E_s=mN,\ N_s=-nT-mE\) at fixed registered \(u\), starting with the true periodic position and orthonormal frame. The angular frame identities hold initially and propagate by the Gauss and Codazzi equations. In particular the complete traces are
\[
 X_s=T,\quad X_u=P E,\quad X_{ss}=nN,\quad
 X_{su}=P_sE+PmN,\quad
 X_{uu}=P_uE-PP_sT+P^2kN.
\]
Periodicity follows directly from periodic data and the same normal transport at \(u=0,2\pi\). This proves a true positive-width, common-metric, whole-circle extension. Assigning a particular width requires estimates on that width. A numerical cutoff at the edge of an angular buffer does not by itself prove absence of a front there.

For quantitative continuation let \(a=\sqrt{-K},p=(m+a)/k,q=(m-a)/k\), and \(D_p=\partial_s-(q/P)\partial_u,\;D_q=\partial_s-(p/P)\partial_u\). Then
\[
\begin{split}
D_p p=f&=(p-q)[(\log a)_s-(p/P)(\log a)_u]/2-(P_s/P)q(1+p^2),\\
D_q q=g_1&=-(p-q)[(\log a)_s-(q/P)(\log a)_u]/2-(P_s/P)p(1+q^2).
\end{split}
\]
On a compact region with bounded \(p,q\) and \(|p-q|\) bounded below, the first derivative equations have linear growth. For \(U=(p-q)p_u,\ V=(p-q)q_u\), direct differentiation gives
\[
 D_p U=\big[(f-g_1)/(p-q)+f_p-qP_u/P^2\big]U+f_qV+(p-q)f_u,
\]
where \(f_u\) is the explicit partial derivative holding \(p,q\) fixed. Interchange the two transport operators to obtain
\[
 D_q V=g_{1,p}U+\big[(f-g_1)/(p-q)+g_{1,q}-pP_u/P^2\big]V+(p-q)g_{1,u}.
\]
The cancellation of \(p_uq_u\) allows a characteristic Gronwall bound independent of a presumed gradient estimate. Bounds on the invariant values and their separation still have to be proved.

## An unmarked consequence conditional on a closed extension

Suppose a connected compact closed completion carries this same intrinsic metric and extends the actual disk family. Near the pole \(K=-1+(1-\Re\kappa)P^2+O(P^4)\). On a native open annulus with \(K_s\ne0\), an infinitesimal intrinsic isometry preserving the curvature must be \(c\,\partial_u\) for a constant \(c\), by the two metric equations involving \(du\). Locally its flow extends as the same angular shift along the radial unit geodesics to the original boundary and into the common Fermi collar. Geodesic uniqueness is needed only within these specified smooth pieces and their regular seam. The nonconstant \(K(s,u)\) in the collar forces \(c=0\). The identity component of the compact Lie group of intrinsic isometries therefore fixes the donor. Compactness of the group and finiteness of its component group imply that all its elements have only finitely many different restrictions to the donor. This argument also works for a globally \(C^1\) Riemannian metric by the low-regularity Myers–Steenrod theorem. On the smooth native patch an isometry fixing the open annulus fixes the connected donor by continuation.

If the unmarked closed image at time \(t\) is congruent to its initial image, that congruence induces a global intrinsic isometry. Two different times with the same restriction to the donor would then give registered donor embeddings differing only by an ambient rigid motion. Their signed mean curvatures could differ only by a single overall sign. On a circle where \(H_2\ne0\), the true invariants are \(2\Re(H_2e^{2i(u+t)})\); an overall sign requires the time difference to be a multiple of \(\pi/2\). No two different times in \([0,\pi/4]\) have that difference. At most finitely many times can yield a congruent complete image. Any open interval where the strict marked displacement threshold holds contains a time where the unmarked distance is also positive. This uses the same time and no additional marking bump. It presupposes a closed exact-metric extension; the local collar alone does not supply one.

