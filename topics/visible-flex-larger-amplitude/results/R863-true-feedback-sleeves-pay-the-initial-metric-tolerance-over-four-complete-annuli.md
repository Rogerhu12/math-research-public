# R863. Two complete feedback sleeves meet the true initial metric tolerance on the wider closed torus

There is a true positive-width two-dimensional sleeve on **each side of each lip**, at every material angle of the wide moving packet, on which the transverse and mixed metric rows are exact and the full true-initial metric operator error is below \(7\,10^{-7}\). This uses the actual skew rim tangent from R861. The same construction leaves all central density words available, the three physical endpoint moments globally solvable, the complete transverse curvature reservation intact, and the closed-image displacement above the required fraction. The residual central metric, full principal curvatures and whole-surface reach remain separate conditions.

## 1. The four actual sleeves

Use the R834 upper core and its vertical translate by \(-H e_z\), \(H=.47\); the physical upper-to-lower lip length is \(L=.90\), the full spherical speed reservation has radius \(r=.17\), and the central trace has fixed yaw \(\theta\in[.02,.12]\). At upper or lower source radius \(a\in\{2,1\}\), \(e=+1,-1\) respectively, use the actual world frame \(U=e u,\ E=(a\lambda t+dN)/S,\ B=u\times E,\ S^2=(a\lambda)^2+d^2\) of R861. Here \(\lambda=|u_\psi|>.825\), \(d=10^{-7}\), and the true primitive is \(P_\psi=h u+dN,\ |h|<1.01\,10^{-6}\). All vectors depend on the physical phase and material angle but not on distance across the sleeve.

Let \(\omega=.025,\ b_s=.001\). On \(0\le v\le1\) let a smooth angle \(\gamma(v)\) increase from 0 to \(\omega\), then decrease to 0, with quadratic start, zero endpoint derivatives and sufficiently many vanishing derivatives at the turning point. Write \(H_6(z)=\int_0^z[t(1-t)]^6dt/\int_0^1[t(1-t)]^6dt\). Use \(\gamma=\omega[1-(1-2v)^8(1+16v)]\) on the first half and \(\gamma=\omega H_6(2-2v)\) on the second. At the middle the derivative vanishes to order at least six, and the return to angle zero is flat through order six. Set
\[
 dl=(r|\gamma'|+b_s)\,dv,\quad L_s=2r\omega+b_s=.0095,\quad
 f(l)=\int_0^l\cos\gamma\,dl,\quad j(l)=\int_0^l\sin\gamma\,dl .
\]
The absolute angle is evaluated at the inverse of this common physical clock. In particular
\[
 0\le f\le .0095,\qquad
 0\le j\le 2r(1-\cos\omega)+b_s\sin\omega<.000132.                \tag{1}
\]
The outgoing sleeve from either actual rim \(A\) is exactly \(A+fU+jE\); at the lower rim use inward length \(m=L-l\). Both ends have tangent \(U\) when traversed inward from the core, and transverse second derivative zero at the join. Their physical curvatures obey \(|F_{ll}|\le1/r\), since the angular speed is \(|\gamma'|/(r|\gamma'|+b_s)\). These assertions refer to actual Cartesian points for every material label.

## 2. Uniform three-row control relative to the actual initial surface

Use the orthonormal basis \((u,E,B)\), and write \(F\) for the sleeve above. With the signed spherical geodesic curvature \(\kappa\) of the donor, the frame derivatives are
\[
 U_\psi={e a\lambda^2\over S}E-{e d\lambda\over S}B,\qquad
 E_\psi=-{a\lambda^2\over S}u+\lambda\kappa B.
\]
Consequently \(F_\psi=Du+CE+KB\), where
\[
 D=h-{a\lambda^2\over S}j,\qquad C=S+{e a\lambda^2\over S}f,\qquad
 K=\lambda\kappa j-{e d\lambda\over S}f .                         \tag{2}
\]
Here \(D,C\) and the real \(f,j,\gamma\) are common to all phases at each physical \(l\). Since \(F_l=e\cos\gamma\,u+\sin\gamma\,E\), its squared length is one and its mixed product with \(F_\psi\) is **exactly** \(eD\cos\gamma+C\sin\gamma\) in every phase. The only changed component is the angular one, by \(K_\alpha^2-K_0^2\).

For the true initial positive Gram \(g_0\) the exact norm of this purely angular tensor is
\[
 {|K_\alpha^2-K_0^2|\over W_0},\qquad
 W_0=(C\cos\gamma-eD\sin\gamma)^2+K_0^2 .                          \tag{3}
\]
Indeed \(W_0=\det g_0=(g_0)_{\psi\psi}-(g_0)_{l\psi}^2\), and \((g_0^{-1})^{\psi\psi}=1/W_0\). For both lips \(C/S\ge 1-f/a\ge .9905\), \(|D|/S\le |h|/.825+j/a<.000134\), and \(\cos(.025)>.999687,\ \sin(.025)<.025\). Thus \(\sqrt{W_0}\ge C\cos\gamma-|D|\sin\gamma>.9901S>.99S\). The actual R854 donor estimate \(|\kappa|<5.99\) yields
\[
 {|K|\over S}\le {5.99\,j\over a}+{d f\over a^2\lambda}
 <5.99(.000132)+1.2\,10^{-9}<.000792 .
\]
The difference between two nonnegative squares does not exceed their larger value. Equations (2)–(3) give a strict complete sleeve bound \((.000792/.99)^2=6.4\,10^{-7}<7\,10^{-7}\). The downward copy uses \(m=L-l\); the sign change of its mixed row is common to every phase. The original true core pieces remain exactly isometric and match the true initial metric at their complete seams. This bound requires no controlled angular or temporal derivatives of a central density word.

## 3. The central segment still closes all actual world endpoints

Write \(Q=f(L_s)U+j(L_s)E\). The two endpoints of the central segment are exactly \(A+Q\) and \(A-H e_z+Q\) at every angular label and phase. The opposite sleeves' contributions to the upper-to-lower total vector cancel exactly. They consume \(2L_s=.019\) of the actual longitudinal budget. The central length is \(L_c=.881\) with the **same** target vector \(-H e_z\) and the same three spherical R855 trace arcs in the \((e u,-w,e_\phi)\) frame. Parametrize each of those three arcs by \(H_6\) on its original parameter interval. This preserves its spherical length and vector primitive and stops all angular derivatives through order six at the internal joins. Reserve \(r|T_s|\) throughout this segment before choosing any remaining density. The residual vector is the R855 vector \(d'\); its normal-to-polar-plane component vanishes and \(d'_y>.0094\). Its residual mass is \(M_c=.881-r(\pi+2\theta)>.3059\). The other R855 tetrahedral margin loses exactly .019 from its former lower bound .048, leaving a strict .029. The same four fixed directions and positive neighborhoods give a strictly positive covariance and a unique full exponential moment solve for every positive base weight. No reservation is scaled. The source may refine the same definite integrals, moments and physical arclength inverse without refitting the final word.

World tangent at the beginning of the central segment is \(U\), at its end \(-U\), and its transverse curvature vanishes at both ends. The two deterministic curves have these same tangents and zero transverse curvature there when read in the same upper-to-lower clock. Differentiating the complete seam identities with respect to \(\psi\) gives the angular position and both angular jets, as well as the mixed jet. Hence both true incident cores and all four new joins assemble into one closed \(C^2\) Cartesian torus map, with exact unit arclength and \(|F_{ll}|\le1/.17\) throughout both lips for **every** allowed fit. Dependence on phase is continuous in \(C^2\); at the original fixed marker longitudes \(\beta\) is \(C^3\), which suffices for \(E\) to be \(C^2\). Finite quadrature errors of a computational representation are separate from this continuous construction.

## 4. Whole-image macro bounds and the normal-tube test

For each fixed \(\psi,\alpha\), compare the actual image with an auxiliary point set as follows. Keep both original cores. Throughout both lips remove only their piecewise displacement \(j(l)E\) or \(j(L_s)E\) and retain their genuine outward ruling extensions \(f(l)U\) or \(f(L_s)U\). The resulting continuous reference consists of the two original cores with their four extensions and two central R855 connectors starting at the extended radii
\[
 a^*=a+e f(L_s),\qquad .9905<a^*<2.0095 .
\]
Here the displayed endpoint bounds may be taken non-strict; in fact \(f(L_s)<L_s\). The true image at any phase differs from this reference pointwise by at most .000132. It uses the same \(P\) and material labels.

The central lips at radius \(a^*\) retain \(0\le Y\le Hp\) and \(|V|\le\tan(.12)\min(Y,Hp-Y)\). Their horizontal relative source component is at least \(a^*p-\sqrt{L_c^2-H^2}/2>.43\), giving \(|V|/x<.067<.15\), and their latitude does not exceed the source latitude. The straight ruling extensions satisfy the same envelope directly. Thus R849 gives old upper crest to the entire final **reference** set distance \(>.9587\), including the actual upper core. On the true whole final image the bound is \(>.9587-.000132>.9585\).

For the full reference outer radius the sharp R855 norm argument still uses
\[
 a^*+L_c/2-r(\pi-2)/2
 \le 2+L_s+(.90-2L_s)/2-r(\pi-2)/2<2.353 .
\]
The reference inner radius is smaller and remains positive by its endpoint ellipsoid. The extended straight cores have radius about \(O=(b-H/2)e_z\) at most \(2.0095+.235+\pi m_P<2.246\). Every point therefore has reference norm less than \(\sqrt{2.353^2+.235^2}+\pi m_P\), and adding .000132 still yields a true diameter \(D_0<4.74\). The true uncompensated Hausdorff displacement divided by \(D_0\) exceeds \(.9585/4.74>.2022\), and the fixed open upper core grip has diameter at least one, giving a ratio \(>1/4.74>.2109\). These statements are uniform in the central words.

The outer reference connector has radius about \(O\) greater than 1.867 by projection on its own \(u\), while the inner has radius below 1.150 by the R854 single-turn and cone estimates; the respective extended pieces obey the same bounds (on the outer extension project onto \(u\), and on the inner use \(s\le1\) in the true centered norm). The gap to the radius-1.5 central curve remains larger than .1422 even after adding .000132. Thus the R857 degree argument extends: remove the two small displacements \(jE\) first by the same shell and axis clearance, then apply the R854/R857 homotopy to the radial extensions and connectors. The original cores are unchanged and continue to pass the R857 core scalar for \(\Lambda=1200\). On the assembled physical torus a uniform full principal-curvature bound \(<1/.1422\) and a single ambient flow with positive signed scalar at all points and all \(|d|\le .1422\) would imply the requested whole reach. Finite signed-offset probes can be compared against this criterion; full positivity has not been proved.

## 5. Which geometric rim marker changes

At a longitude where the donor is smooth, use the core tangent axes \(U,E\) and normal \(B\). The actual core mixed normal curvature on this frame is
\[
 {\rm II}(U,E)=B\cdot U_\psi/S=-e\lambda d/S^2\ne0,\qquad {\rm II}(U,U)=0 .
\]
The graph of the smooth continued ruled core over its tangent plane vanishes on the entire \(U\) axis. At points \(XU+YE\) it has normal coordinate \({\rm II}(U,E)XY+O(X^2|Y|+Y^2)\). The actual sleeve lies in that very tangent plane along each individual outgoing curve, with \(X=l+O(l^5)\), \(Y=c l^3+O(l^4)\), \(c>0\) common to all phases. The difference from the smooth core continuation has a nonzero fourth normal coefficient. If the immersed joined image had a \(C^4\) graph there, its Taylor jet through order four would be fixed by the open core, which contradicts this curve. Hence the real rim is geometrically non-\(C^4\) at such longitudes. The normal cubic jump of the original R855 rim is absent here. For the chosen clocks and smooth fitted words, these four original rim curves are in fact intrinsic features of the unparametrized embedded image. Let \(\Sigma\) denote the closed set of image points having no neighborhood which is a \(C^4\) embedded surface. Away from the true rims and the finite set of director-profile branch longitudes, the entire image is \(C^4\): on each smooth angular portion the inverse moment and arclength are smooth, the spherical speeds and all transverse derivatives through order at least five match at the central stops and the pulse-to-central joins, and both actual sleeve displacements there are the same smooth angular function \(Q\). For the local graph use the immersion hypothesis. The donor has only finitely many exceptional longitudes per phase: outside the two fixed bump boundaries and the convolution overlap endpoints the defining angular branches are smooth. Even including all their endpoints merely enlarges this finite set.

Every true rim lies in \(\Sigma\), since its smooth-longitude points just proved geometrically non-\(C^4\) are dense in it. As a regular space curve the whole rim is \(C^3\): \(u\) is \(C^3\) on the actual donor, \(N\) is \(C^2\), and \(P_\psi=h u+dN\). On the material torus the preimage of \(\Sigma\) is contained in the union of these four complete angular circles and the finitely many exceptional transverse circles of fixed \(\psi\). Under an embedding the two circle systems intersect transversely at every meeting, since the true rim tangents are \(U\) and \(h u+SE\). A regular \(C^1\) circle contained in this finite grid must follow one whole grid circle: it follows one edge away from vertices and at a transversal crossing cannot switch tangent branch. This remains true if only parts of the exceptional transverse circles actually belong to \(\Sigma\). No entire exceptional transverse circle is a regular \(C^3\) space curve. At every true rim it consists on one side of the exact straight ruling, and on the other of a unit-speed pulse curve with normal-to-that-line cubic displacement \(c\,l^3 E+O(l^4)\), \(c>0\). The common physical arclength makes this nonzero change of third derivative invariant under smooth regular reparametrization. Hence the **only** regular \(C^3\) simple closed curves contained in \(\Sigma\) are the four actual original rims.

A congruence of the full two endpoint images, allowing reflections, would therefore map the same four original unshifted rims to each other. The R840/R851 four-rim distinction applies to exactly these space curves, including the possible exchanges between vertical translates and its length identification of the inner and outer pairs. It excludes such a congruence. For the compact embedded endpoint images the corresponding shape distance after all Euclidean motions is strictly positive by compactness of rotations/reflections and boundedness of translations in any aligning sequence. This argument requires genuine embeddings of the two fitted endpoint maps, or a separate identification proof for a nonembedded object. The full frozen Cartesian image, central Gram, signed offsets and actual whole-surface curvature and normal chords still require measurement on the same field.
