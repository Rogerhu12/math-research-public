# R887. Whole-disk support and the single-fan obstruction on the center-first sphere

Fix the actual R885 sphere, its metric and its exact periodic middle. There is a whole-disk condition on either signed side that uses every shoulder, even when no other shoulder or cap pose has been prescribed. It rules out imposing the R885 scaled fan on even one small open bent rim patch at the terminal phase. The obstruction leaves open the independent free disks and free shoulders of computation 94.

## The true flat domain and all its boundary points

Use the original material Cartesian plane of the signed cap. Let \(\Omega_L\) denote the bounded Jordan domain inside \(P_L(s)=\Gamma_0(s)+d(L)j_0(s)\), where \(L=.40\pi/2+10^{-6}\), \(B=.75\), \(d'=\sin\alpha,\ p'=\cos\alpha\), and \(T=L+.006\). The physical surface corresponding to its closure includes the entire planar lip and the entire cap disk. In the initial field this whole domain sits at the single height \(\sigma[B+p(L)]\). On \(L<u<T\) its material coordinate is exactly \(P=\Gamma_0(s)+[d(L)+u-L]j_0(s)\). The signed normal section chart is injective there. Its inner boundary \(P_T\) joins the actual material inside \(P_T\) without a cut in this Cartesian metric. The metric on the resulting full disk is Euclidean, including across that artificial chart seam.

Consider an exact \(C^2\) realization \(F\) at a fixed phase \(t\), agreeing on the middle with \(\Gamma_t(s)+y e_y\). The actual curve from \((s,\sigma B)\) to \(P_L(s)\) in the original shoulder has length \(L\) for every material \(s\). Isometry gives
\[
 \big|F(P_L(s))-(\Gamma_t(s)+\sigma B e_y)\big|\le L .                     \tag{1}
\]
There is no missing mouth, including the two geometric ends. In particular \(B-L\le\sigma e_y\cdot F(P_L(s))\le B+L\) on the entire boundary. For every constant unit vector \(w\), writing \(H_{t,\sigma}=\operatorname{conv}\{\Gamma_t(s)+\sigma B e_y\}\), (1) gives \(w\cdot F(P_L(s))\le h_{H_{t,\sigma}}(w)+L\).

These support inequalities hold on the *whole disk*. In Cartesian material coordinates, differentiating \(F_i\cdot F_j=\delta_{ij}\) gives \(F_{ij}=II_{ij}n\). The Gauss equation gives \(\det II=0\). These assertions hold classically at \(C^2\), for example by the weak Gauss identity for an isometric immersion and continuity of the determinant. At each putative interior maximum of \(w\cdot F+\epsilon |F|^2\) choose a unit material \(\xi\) with \(II(\xi,\xi)=0\), including a planar point. Its second derivative there along \(\xi\) is \(2\epsilon\), contradicting a maximum. Compactness puts a maximum on the boundary. Sending \(\epsilon\) to zero gives the boundary bound for every \(w\); intersection of its supporting halfspaces yields
\[
       F(\overline{\Omega_L})\ \subset\
       \operatorname{conv}F(\partial\Omega_L)
       \ \subset\ H_{t,\sigma}+\overline{\mathbb B}_L .                 \tag{2}
\]
The first inclusion uses no global convexity of the *material* disk. In particular no affine open subset can permit a height overshoot, even when the form vanishes on its full interior.

## The precise directed-ruling restriction

At a point \(P\) where \(DF\) is not constant in any neighborhood, flat developability gives a material line through \(P\) on whose connected intersection with \(\Omega_L\) the whole gradient is constant. This is Theorem 1 and Proposition 2.1(a) of Camillo De Lellis and Mohammad Reza Pakzad, *The geometry of \(C^{1,\alpha}\) flat isometric immersions*, authors' preprint pp. 3 and 5. Corollaries 2.2 and 2.7 and Lemma 2.8 give the local-to-global and nonintersection statements. The theorem permits a general planar domain, and \(C^2\) gives local \(C^{1,\alpha}\) for every \(\alpha<1\). At a point with nonzero \(II\), differentiating constant gradient shows that this line must be the unique null line of \(II\). The conclusion continues up to the first boundary intersection in each direction; a later piece of a nonconvex domain on the same infinite line is immaterial. There is no assertion that a ruling must pass through every locally affine point. Formula (2) covers those points directly. [Authors' primary preprint, Theorem 1 and §2](https://www.math.ias.edu/delellis/sites/math.ias.edu.delellis/files/Holder-developable-arxiv.pdf)

Write the two material distances to the component endpoints as \(\ell_+,\ell_->0\), with unit directions \(v,-v\). Boundedness puts both endpoints on the real boundary and continuity gives the two physical positions \(F(P)\pm\ell_\pm DF(P)v\). In particular
\[
 \sigma e_y\cdot[F(P)\pm\ell_\pm DF(P)v]\le B+L .                      \tag{3}
\]
The full vector restrictions are stronger: if the endpoint has label \(s_\pm\), then the distance of precisely this point from \(\Gamma_t(s_\pm)+\sigma B e_y\) is at most \(L\), by (1). Both the endpoint and its length use the actual planar material disk; a bound on the reach of any new realization is unnecessary.

## A single scaled open sector already violates the full boundary

On a genuine long upper or lower side of R885 let \(m=a_0/a(t)\), \(a_0=.12\), and suppose the scaled fan is prescribed through a mouth on a material open set with \(\kappa_0(s_*)\ne0\). The exact fan has
\[
 F=\Gamma_t+m d(u)j_t+\sigma[B+p_m(u)]e_y,\quad
 p_m'(u)=\sqrt{1-m^2\sin^2\alpha(u)},\quad p_m(0)=0 .
\]
For \(t>0\) put \(b=\sqrt{1-m^2}>0\). On the lip its material inward derivative along \(j_0(s_*)\) is exactly \(m j_t+\sigma b e_y\). The angular column is \((1-\kappa_0 d)\Gamma'_t\). The lip radial derivative is independent of the radial label; its derivative along \(s\) is parallel to \(\Gamma'_t\). Thus the second form has \(II_{uu}=II_{su}=0\). Up to normal orientation, \(II_{ss}=b(1-\kappa_0 d)\kappa_t\ne0\). In particular the local continuation is not allowed to select a different slope on entering the disk.

The same conclusion holds if the fan is assumed on the curved side up to \(u=L\) only, with its complete two-jet there. Extend the candidate disk slightly outwards over that open interval by the straight formulas of this fan at negative depth relative to \(P_L\). Its material coordinates still have the Euclidean metric and the prescribed two-jets give a \(C^2\) joint at \(P_L\), although the actual exterior bent shoulder is not flat. Take a point just outside on this artificial collar. Its nonzero form forces the inward line \(j_0\), which passes through the specified real boundary point into \(\Omega_L\). The local-to-global constant-gradient segment theorem on the enlarged open domain continues it at least as far as the first subsequent *original* boundary hit. This argument imposes no assumption on an unknown part of the original disk.

There is adequate material length on the inward ray. More than \(.02609\) follows already from the signed section coordinates of R885 through depth .4261 and \(d(L)<.400003\). In fact in the *original* section the same chart remains embedded through .49. Indeed on the original longitudinal graphs the signed derivative factor satisfies \(1-\kappa_0 v\ge1-.49(.12/.49)>0\); each graph has strictly monotone horizontal coordinate and its depth levels are strictly ordered there. Even the two deepest inward graphs cannot intersect since \(2(.49)<2(.95)\cos(.12)\), as follows by projecting their vertical separation onto the graph normal cone (equivalently by the bound \(|h'|\le\tan(.12)\) for their common core graph). Each longitudinal arc meets the fixed end cut at its original abscissa. On the end chambers the angular derivative factor is at least \(1-.49/.55>0\); monotonic half-turn arcs bracket the genuine vertical side, and the inward parallels are strictly nested. The end corners never cross the longitudinal cut planes. Hence all depths \(d(L)<v\le.49\) on the one particular ray lie strictly inside the bounded side of \(P_L\). This is a property of the initial material, not a transferred normal-tube assertion about the unknown field. One may use only the weaker .02609 length in all that follows.

At the mouth \(\sigma e_y\cdot F(P_L)=B+p_m(L)\ge B+bL\). The forced ray has signed axial speed \(b\). Its other material intersection with \(\partial\Omega_L\) at length \(\ell\) therefore satisfies
\[
                   \ell\le\frac{L-p_m(L)}{b}
                           \le L(1/b-1) .                                \tag{4}
\]
At \(t=.9\), \(m=.12\) gives \(b>.9927\) and \(L(1/b-1)<.00463\). This contradicts even the shorter verified material length. The same contradiction holds at every phase satisfying \(L(1/\sqrt{1-m^2}-1)<.02609\), for instance whenever \(m\le.27\). It applies to either signed cap, either longitudinal branch and arbitrarily short angular portions containing a genuine nonzero-curvature mouth. No union of two reflected fans is required.

The conclusion concerns exact \(C^2\) extension of this one set of boundary two-jets. It does not provide a quantitative near-isometry rigidity theorem at tolerance \(10^{-6}\). The exact central field, the closed raw-guide radius in R885, and all directly proved partial isometries retain their stated scopes. Computation 94 keeps both cap fields and their boundary two-jets free. Its measured physical radii and full Gram errors belong to those new fields.
