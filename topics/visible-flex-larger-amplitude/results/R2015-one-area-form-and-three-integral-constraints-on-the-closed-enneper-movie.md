# R2015. One area form and three integral constraints on the closed Enneper movie

**Status.** Proved. On the actual geometry of [R2011](R2011-a-closed-separator-for-the-moving-enneper-crown-and-all-its-hard-balls.md), all frames can have the same pulled-back area form, enclosed volume and integrated signed mean curvature. The entire open hard disk and crown retain their common first form. The quantitative claims $D_0<4.7988$, $\delta_{\rm mat}\ge1.152$, real image change, and both $.4799$-balls from every hard point avoiding the entire body all hold together. The whole common first form and quantitative free-region reach are open. The explicit material shear below identifies a large error even when these scalar and integral tests hold exactly.

### Three shape controls

Begin with the unperturbed surface in R2011, temporarily setting the amplitude $\epsilon$ of the nonanalytic crown to zero. Cut off its rotation in an unmarked analytic annulus before any fixed marks; leave an untouched annulus outside the cutoff for placing the marks. The initial image is then the same at every phase. Make three fixed, arbitrarily small modifications in smooth free patches away from the hard collar and marks. In disjoint small tangent-plane graphs, leave the center and the tangent plane fixed and prescribe the second derivative there, using a quadratic graph increment times a cutoff which is one near the center. One can arrange the two principal curvatures at the respective centers to equal $k_j,k_j$ with three distinct $k_j$. Shrinking the supports makes the position and $C^1$ changes arbitrarily small, so compact embedding and the reserved hard-ball clearances persist even if the freely chosen second derivatives are finite and large. All patches used below may be taken on the stationary side of the material cutoff.

Use the outward unit normal and $H=(k_1+k_2)/2$ with the convention that the outward sphere has positive curvatures. Under a normal variation of speed $u$, the first derivatives of the volume, area, and $\int H\,dA$ on a closed surface are
$$
 \int u\,dA,\qquad 2\int Hu\,dA,\qquad \int Ku\,dA .
$$
The last identity follows from $\dot H=-(\Delta u+|S|^2u)/2$ and $\dot {dA}=2Hu\,dA$. For controls supported in the smooth patches the integrations by parts take place away from the isolated $C^2$ marks. Choose nonnegative smooth bump speeds $u_j$ of integral one concentrated at the three centers. Their three columns in the derivative matrix approach $(1,2k_j,k_j^2)$. The Vandermonde determinant is nonzero, so three fixed small supports give an invertible matrix.

Reintroduce the positive $\epsilon$ of R1995. At $\epsilon=0$ the three quantities already agree with the initial values throughout the interval of phases. The actual perturbed images converge uniformly in spatial $C^2$ to this base family. The implicit function theorem therefore gives unique small coefficients of the three normal displacements which restore all three initial values at every phase. The matrix at zero is the same throughout, and compactness in phase and local uniqueness give one continuous choice with initial coefficient zero. The construction is smooth in the parameters on the changing patches. Choose $\epsilon$ sufficiently small to keep all strict margins and leave an open neighborhood of the hard crown unchanged.

### Relative registration of the entire area form

Write $\mu_t$ for the pulled-back area forms after this correction. They agree with $\mu_0$ on the whole true common-metric crown and on neighborhoods of the marks, and their total integrals agree. Remove a slightly smaller closed disk in the true crown and disjoint small disks about the marks. The remaining surface has connected interior. The difference of the two forms has compact support there and integral zero, hence has a compactly supported primitive $\eta_t$, chosen smoothly in $t$. For example, use a fixed finite connected cover by coordinate balls, transfer their integrals along a spanning tree by fixed unit-integral overlaps, and take local compact primitives for the resulting zero-integral pieces. This gives a linear continuous choice for the entire family on one fixed compact support. The forms are smooth on that support.

For each phase use the Moser path $(1-s)\mu_0+s\mu_t$ and take the vector field whose contraction with it is $-\eta_t$. Its time-one flow pulls $\mu_t$ back to $\mu_0$ and fixes all the protected open patches pointwise. The scalar shape corrections and the registration change the free-region labels and shapes only. Image discrepancy, all hardware labels, their displacements and their rolling inequalities remain as in R2011.

### Size and location of the missing metric

In the base construction, perform the phase cutoff by $(r,q)\mapsto(r,q+\alpha\beta(r))$ on a genuine Enneper annulus $r_1\le r\le r_2$, with $\beta=1$ near the inner end and $\beta=0$ near the outer. At zero crown amplitude this already preserves the whole initial area form because the unperturbed radial density depends only on $r$. The Moser correction can and does tend to the identity in $C^1$ as $\epsilon\to0$. The three normalization coefficients tend to zero as well.

In the initial orthonormal meridian/circle frame the Gram difference on the cutoff annulus at zero amplitude is exactly
$$
 \begin{pmatrix} c^2&c\\c&0\end{pmatrix},\qquad c=\alpha r\beta'(r).
$$
Everywhere off that annulus the zero-amplitude difference vanishes. For the small positive amplitude family the displayed description has a uniform $o(1)$ additive tensor remainder in the fixed initial frames, and the protected hard crown is exactly isometric. The integral $\int_{r_1}^{r_2}|c|\,dr/r\ge|\alpha|$ implies $\max|c|\ge|\alpha|/\log(r_2/r_1)$. Thus simply compressing the cutoff onto a narrow collar increases the metric defect. Restoring area and the two additional integrals has not supplied the missing shear. This calculation calls for propagating the material motion through the complete complementary region or changing its physical geometry.
