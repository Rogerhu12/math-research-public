# R948. The actual R946 cap forces a nonclosing meridian through the entire mixed-curvature torus

For every phase of R946 with \(m=\tan\chi\ge7\), the prescribed annular cap on its actual flat material coordinates does not extend to any exact spatial \(C^2\) isometric immersion of the full fixed material torus. This conclusion uses no reach assumption, no planar-fiber ansatz for the competing immersion, no time regularity and no prior choice of any other part of the surface. It is compatible with R946's full closed comparison and its explicitly unpaid longitudinal Gram entry. A bound for a fixed positive metric tolerance is not proved here.

## The real comparison on a cut-open meridian

Choose one open upper-arm piece of constant signed angular curvature \(k=1/(8\cdot3.30)>0\) in the original frame of R946. Such a piece has material length \(3.30(1.30)-.01=4.28\) between its angular easing intervals. The original material coordinates are the actual centerline arclength \(s\) and the profile arclength \(u\bmod P\), with \(P=2(.48)+2(1.06\pi+.001)<7.624\). Take the seam \(u=0\) in the interior of the prescribed true annular cap, with increasing \(u\) in its original positive-\(r\) direction. Unwrap just this material circle on \([0,P]\). The original unit profile tangent has a continuous angle lift \(\beta\) in the original \(U_0,N_0\) plane. Use the two small true bumps on each of the top and opposite traversals, and the two genuine clockwise turns through \(\pi\), without resetting its original position. Thus \(r_0'=\cos\beta,\ q_0'=\sin\beta\); \(\beta\) makes one full turn. On this constant-\(k\) angular strip,
\[
 g=H(u)^2ds^2+du^2,\quad H=1+kr_0,\quad
             K=k\sin\beta\,\beta'/H .
\]
In particular \(H\ge1-1.302/(8\cdot3.30)>.950\). All the horizontal lines below are the actual material profile loci, even when they have nonzero geodesic curvature.

Use the actual axial cap frame of R946. Its derivatives on this arm are \(T'=-k(U+mN)\), \(U'=kT,\ N'=mkT\); its directrix is the given \(\gamma_t' =T\). It is also unique from the prescribed annular cap: its values \(F=\gamma_t+uU\) on an open cap subannulus fix the true spatial placement and tangent plane. Let \(A=\sqrt{1+m^2}\), \(\chi=\arctan m\) and define on the **whole cut-open** physical meridian
\[
 \varphi=\chi-\arccos(\cos\beta/A),\quad
 r'=\cos\varphi,\quad q'=\sin\varphi,\quad r(0)=q(0)=0 .
\]
The real branch is fixed by \(\varphi=0\) on the initial annular-cap interval. It is regular throughout the full lift since \(m\ge7\). Taking the linear combination of these two actual derivatives gives \(r+m q=r_0\), while the orthogonal coordinate satisfies
\[
                    (-mr+q)'=-\sqrt{m^2+\sin^2\beta}=:-b(u)<0 .
\]
As an open-strip comparison, \(X_*=\gamma_t+rU+qN\) is a genuine exact isometry for the entire length \(P\). Its material columns are \(HT\) and \(\cos\varphi U+\sin\varphi N\). Choose its normal \(-\sin\varphi U+\cos\varphi N\). Its true second form is
\[
 II_{ss}=-kHb,\qquad II_{su}=0,\qquad
 II_{uu}=-\sin\beta\,\beta'/b,\qquad b=\sqrt{m^2+\sin^2\beta}.
\]
In particular its nonasymptotic angular coefficient never vanishes, including where the Gaussian curvature changes sign or vanishes on a whole flat interval. On the initially prescribed cap \(X_*\) agrees to all the required material jets. The nonclosing inequality for this reference *by itself* would only be the planar-section obstruction of R946. We show that every competing \(C^2\) immersion must agree with it through the entire meridian on an open interval of true angular labels.

## A simple curvature zero in the curved-boundary comparison

We use the curved-boundary height argument R944 and record the modification required for a simple zero. On each advancing analytic material piece suppose \(K=\pm\rho^\nu k_1\), \(\rho=u-c\ge0,\ k_1>0\) smooth, with integer \(\nu\ge1\) and \(II_{ss}\ne0\) in the known comparison. Equal spatial \(C^2\) Cauchy jets are given along an angular interval. Only a local one-sided assertion is required at each crossing. For all orders the R944 osculating flat metric is \(du^2+[H(c)+H'(c)\rho]^2ds^2\). Its polar development and actual oblique geodesic coordinates give \(g=dv^2+\mathcal H^2dw^2\), with \(\mathcal H-1=O(\rho^{\nu+2})\), \(\nabla\mathcal H=O(\rho^{\nu+1})\), \(\nabla^2\mathcal H=O(\rho^\nu)\). Indeed the flat and actual connections coincide along the seam, and the transverse Jacobi factor has value 1 and zero geodesic derivative there. This works whether or not \(H'(c)=0\).

Take three independent fixed height directions close to the common normal. For each the actual height \(z\) has \(z_{vv}\ne0\). The partial Legendre variables \(w,p=z_v,\ Z=z-pv\) convert its Darboux equation to one with \(C^1\) principal coefficients depending only on its first jet and the known metric. The common seam is the known smooth graph \(w=g(p)\), since \(d(z_v)/ds\ne0\) there. With actual difference \(V=Z-Z_*\), flatten the common graph, write \(t>0\) on the advancing side, and normalize the coefficient of \(V_{tt}\) to one. The calculation of R944 gives
\[
 V_{tt}+2B V_{tx}+C V_{xx}=l_1V_t+l_2V_x,\qquad
 \begin{split}
 & B=O(t^\nu),\quad |\nabla B|=O(t^{\nu-1}),\\
 & |C|\asymp t^\nu,\quad \operatorname{sgn}C=\operatorname{sgn}K,\quad
       tC_t/C=\nu+o(1),\quad |\nabla C|=O(t^{\nu-1}),\\
 &l_1=O(1),\qquad l_2=O(t^{\nu-1}) .
 \end{split}                                                        \tag{1}
\]
To see that these estimates include \(\nu=1\), in the Legendre chart before flattening the drift is \(c_1=(\mathcal H_v/\mathcal H)Z_w=O(\rho^{\nu+1})\); the angular quadratic coefficient is \(c_1^2\pm\rho(-Z_p,w)^\nu a\), \(a>0\) of class \(C^1\). The competitor's \(\rho\) has positive normal derivative and vanishes identically along \(t=0\), whence \(\rho\asymp t,\ t\rho_t/\rho=1+o(1)\). Differentiating the angular quadratic term with respect to the evaluated material point costs at most \(O(t^{\nu-1})\) when subtracting the two equations. Terms obtained from derivatives of \(\mathcal H_v,\mathcal H_w\) have the stronger order \(O(t^\nu)\). This uses no differentiated second derivative of the unknown position. In particular for a simple zero the induced tangential first-order coefficient can actually be \(O(1)\).

For the negative side put \(D=\partial_t+B\partial_x,\ h=(B^2-C)^{1/2},\ U=DV,\ W=hV_x\). The symmetric first-order equations have speeds \(B\pm h\); the term \((Dh)/h\) multiplying \(W\) is \((\nu/2+o(1))/t\). For \(\nu=1\), \(|h_x|\le C_2t^{-1/2}\) and \(|B_t+BB_x+l_2|/h\le C_2t^{-1/2}\). These are integrable errors. For \(\nu\ge2\) they are bounded or better. Integrating \(U^2+W^2\) on an interval whose ends move inward faster than the two true speeds gives, after shrinking and for any fixed \(0<\delta<1\),
\[
 E'(t)\le[(\nu+\delta)/t+C_3(1+t^{-1/2})]E(t).
\]
The spatial boundary flux is nonpositive, and every spatial derivative of a principal speed is already included above. The common initial jets and \(C^2\) regularity give \(V_x=O(t)\). Equation (1) gives \(|V_{tt}|\le C_4|V_t|+C_4t^\nu\) and hence \(V_t=O(t^{\nu+1})\). Thus \(E(\eta)=O(\eta^{\nu+2})\), sufficient to let the lower limit decrease to zero in Gronwall. The energy calculation only differentiates \(U,W\) at \(t>0\).

For the elliptic side use the symmetric divergence-form matrix \(D_0=\left(\begin{smallmatrix}1&B\\B&C\end{smallmatrix}\right)\) and the weight \(\phi=t-Mt^2+\eta x^2\), \(0<\eta<1\). We explain why the simple zero has no unresolved off-diagonal sign. For fixed \(M\) first restrict to small \(t,|x|\), put \(L_0=D_0\nabla\phi,\ Q=\nabla\phi\cdot L_0\). The R944 exact integration by parts for \(v=e^{-\lambda\phi}f\) gives the principal lower terms
\[
 2\lambda\int [(\operatorname{div}L_0)D_0+(L_0\cdot\nabla)D_0
     -D_0(DL_0)^T-(DL_0)D_0]_{ij}v_i v_j
       -2\lambda^3\int\operatorname{div}(QL_0)v^2 .
\]
All weak coefficients here are \(C^1\). For \(\nu=1\), \(C_t\) is bounded below by a positive constant on a smaller half-rectangle. At the central base point \(D_0=\operatorname{diag}(1,0),\,L_0=(1,0)\); \(B=C=0,\ B_x=C_x=0\) there, and \(\phi_x=0\). Substitution gives the gradient matrix diagonal entries \(2M,\ C_t\), and its mixed entry is bounded by \(2|B_t|+1\), independently of \(M\) (in fact the \(B_t\) terms cancel at that point). Also \(-\operatorname{div}(QL_0)=6M\) there. Choose \(M>1+4(2\sup |B_t|+1)^2/\inf C_t\), then use continuity to shrink the rectangle: the gradient matrix uniformly controls \(|v_t|^2+|v_x|^2\), and the zero-order term controls \(\lambda^3|v|^2\). This is the \(\nu=1\) version of the R944 control \(\lambda(|v_t|^2+t^{\nu-1}|v_x|^2)+\lambda^3|v|^2\) for \(\nu\ge2\). The bounded \(\lambda\operatorname{div}L_0\) error and the first-order terms of (1) are absorbed for large \(\lambda\); their angular coefficient after passage to divergence form is \(O(t^{\nu-1})\). Apply the inequality to a cutoff of \(V\) with equal zero value and gradient on the base. No base term survives. Arrange all other cutoff errors where \(\phi>\delta_0>0\); on a smaller neighborhood where \(\phi<\delta_0/2\), sending \(\lambda\to\infty\) gives equality. For higher orders this is exactly the calculation in R944, with \(\nu\) substituted in its derivative bounds; its mixed term squared divided by \(t^{\nu-1}\) tends to zero. Inverting the true heights for the three directions gives equality of the spatial immersions. This proves local one-sided Cauchy continuation for every order used below.

## All material flat and curved pieces, and the remaining width

At each small top bump \(|\beta|\le10^{-4}\) before a possible addition of an integer multiple of \(\pi\). Its endpoint departure is cubically nonzero and the angular derivative is quadratically nonzero there, so \(\sin\beta\,\beta'\) departs to exact order five. At its middle, the positive maximum of \(|\beta|\) is nonzero and the critical point is quadratic, giving a simple sign change. The same statements hold for the two reflected bumps of the opposite traversal. At entry to or departure from a large clockwise semicircle the angle changes by a nonzero fourth-order leading term, since the softened angular rate is a nonzero cubic to first order in the end distance; the product \(\sin\beta\,\beta'\) consequently departs to order seven. On each large open semicircle the sine has fixed strict sign, and its angular rate has fixed strict sign. The switch from an easing to constant rate inside a turn does not change type or lose strict curvature. The given metric is sufficiently smooth there for the strict hyperbolic comparison and the positive interior continuation R848. Alternatively one may pass each such finite coefficient join with the nondegenerate one-sided energy or elliptic comparison. These are all curvature zeroes and open flat intervals of the true profile, since \(k\ne0\) on the chosen angular sector.

Across an open straight profile interval, \(r_0'=1\) or \(-1\), \(H=1+k r_0\) is affine, the material develops to a plane polar annular sector, and each line \(s=\mathrm{constant}\) is a straight radial line in that plane. The reference has \(II_{ss}=-kHm\ne0,\ II_{su}=II_{uu}=0\). Equal incoming boundary two-jets determine the entire band with no angular loss. To prove this without assuming it is already equal inside, extend the flat metric and its reference a short way backwards with the same constant \(r_0',r',q'\), gluing onto the competitor along a smaller open angular interval. This produces a \(C^2\) isometric immersion of one actual planar region, since all jets and the metric match at the seam. At a nonflat point in the added region the unique material line of constant gradient is the radial line. The complete straight-ruling theorem of De Lellis–Pakzad for a flat isometry, with the precise statement used in R884, gives constant gradient through its entire connected segment in the flat region. At fixed interior \(s\) this segment reaches the far \(u\) edge before either angular side. It carries the reference gradient and its common initial value across. Varying \(s\) proves equality of the positions and hence of their jets inside. Continuity gives the outgoing jets. The argument also applies directly to the initially given cap strip. No requirement on the competing profile plane was imposed.

In a strictly positive component, one-sided equality from (1) starts an open set and R848 then continues it on the connected component of the chosen constant-\(k\) angular interval. At its far edge take the \(C^2\) limit. On a negative piece the material characteristic speed of the comparison is exactly
\[
 |ds/du|=\frac{\sqrt{|\sin\beta\,\beta'|}}{\sqrt{kH}\sqrt{m^2+\sin^2\beta}} .
\]
It follows directly from the displayed physical \(II\) quadratic form. This formula is used for a protected interval only after an initial one-sided band of equality has been proved. On any compact strictly negative portion its inward fronts are chosen faster than this speed. The true competitor's characteristic speeds are continuous near points of equality, so the local symmetric-hyperbolic domain-of-dependence argument of R944 applies to the **actual** cone at any first failure. Compact truncation and continuity advance the protected closed subarc to the far end. At each degeneracy start from a compact interval slightly wider than the next one to allow the initial local neighborhoods; all the individual strict losses below leave room for this finite choice.

In the positive-\(k\) sector **one** of the large semicircles has \(K<0\) and the other \(K>0\): on the clockwise right turn \(\sin\beta<0,\beta'<0\); on the opposite turn \(\sin\beta>0,\beta'<0\). For the negative semicircle, Cauchy–Schwarz in true material arclength, with \(\int|\sin\beta\,\beta'|du=2\), gives the numerator length bound \(\sqrt{2(1.06\pi+.001)}<2.583\). For each of the four small bumps, including both signs to overestimate, \(\int|\sin\beta\,\beta'|du=2[1-\cos(10^{-4})]\le10^{-8}\) and its length is \(.10\). The combined numerator contribution is at most \(4\sqrt{.10\cdot10^{-8}}<.000127\). The sum of all true one-sided *negative* angular losses around the entire meridian is therefore bounded by
\[
       \frac{2.583+.000127}{7\sqrt{.950/(8\cdot3.30)}}<1.949 .
\]
Start with angular half-width \(2.10\) inside the genuine \(4.28\)-long constant-rate arc, centered at its midpoint. The strict inward speed margin \(.005\) over the full \(P\) costs less than \(.039\). Allow another total \(.025\) per side for taking compact initial/final subarcs across the finitely many joins. The overall half-width remains \(> .087\). No replenishment of the angle budget by the positive components is needed, though their interior open-set rigidity allows it. The propagation therefore forces agreement of the competing map with \(X_*\) all the way up to \(P\) at the original central angular mark. This estimate covers every phase with \(m\ge7\), in particular the terminal \(m=\sqrt{63}\).

At that fixed material \(s\), the physical points labeled \(u=0\) and \(u=P\) are identical in the torus. In the forced comparison the measurable displacement in its fixed orthonormal section plane has component along \((-mU+N)/A\) equal to
\[
                -A^{-1}\int_0^P \sqrt{m^2+\sin^2\beta}\,du
                          \le -mP/\sqrt{1+m^2}<0 .
\]
The named cap frame is fixed by the original annular cap at this \(s\); there is no free rigid translation between the two occurrences of the same point. The incompatible material period proves the claim. In particular merely letting the outer meridians leave all center-curve normal planes cannot complete this *prescribed* R946 cap. A different cap motion chosen jointly with the material period or a different initial metric changes the Cauchy problem. The comparison-field reach and held-image estimates of R946 involve that actual closed comparison and are not contradicted by the exact obstruction. The present argument compares Cauchy propagation for the exact given Gauss curvature; it does not bound the effects of only a \(C^0\) relative Gram error.
