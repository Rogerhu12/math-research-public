# R940. Large support changes on the same fixed marked material

Keep the waist, auxiliary metric, shallow disks, small concave waist deformation and complete material charts of the first R940 construction. On the shoulder of the **base** body, replace $h_0(P,\theta)$ by
$$
 H(P,\theta)=h_0(P,\theta)+\sum_{i=3}^{n-1}\sum_{k}
              B_i^n(P)\,[a_{ik}\cos k\theta+b_{ik}\sin k\theta].
$$
Here $B_i^n$ are the standard Bernstein polynomials, the zero sine term is omitted, and $P^6+u^6=1$ as before. These controls leave the top value and its first two $P$-jets fixed and leave the waist section itself fixed. Joining the waist to the shoulder uses $P-1=O(u^6)$, so the true waist jets remain fixed as well.

The following three **linear** inequalities in the coefficients are sufficient everywhere on the compact $(P,\theta)$-cylinder:
$$
 H+H_{\theta\theta}>0,\qquad H_P>0,\qquad
 H_P-\tfrac15 P(1-P^6)H_{PP}>0 .
$$
The first gives a strictly convex planar curve at every base height. The other two give nested sections and convexity of the whole body by the concavity-in-height calculation of R940. The boundary is still regular in the original two charts, including the terminal disk: the altered terms are $O(P^3)$ and the top height still contacts the plane to order six. The complete outward $.36$ parallel therefore has true rolling radius $.36$. Its horizontal footprint and its height bounds have not changed. Neither has its waist support. All estimates in R940 for the axial fold, the localized negative-curvature waist, the static marked disks and the opposite-phase support apply to this *new* reference body. Thus every member satisfying the three strict inequalities gives an all-phase shell with reach at least $.335$, diameter below $3.31$ and the same stated lower bounds for held motion and grip size. The bounds require no small-displacement comparison of neighboring shoulder shapes.

At fixed material labels the actual point before the bend is
$$
 Y=((H+.36n_r)e+H_\theta t,\; z+.36n_z),\quad
 (n_r,n_z)=(.615P^5,H_Pu^5)/\ell,\qquad
 \ell^2=(.615P^5)^2+(H_Pu^5)^2 .
$$
The lift $\theta$ at these labels is fixed because all permitted controls vanish on the original waist. For any control direction,
$$
 \delta n_r=-n_rn_z u^5\delta H_P/\ell,\qquad
 \delta n_z=n_r^2 u^5\delta H_P/\ell.
$$
This supplies genuine Cartesian position and tangent variations, including the change of the parallel normal. The fixed numerical target continues to use the original $h_g$, with its independent waist clock. The three tests above preserve geometric admissibility; the actual three Gram components must still be fitted on the same material.

For a finite certificate, each of the three left sides is a trigonometric polynomial in angle whose coefficients are polynomials in $P$. On any closed radial subinterval convert to Bernstein coefficients or restrict the original coefficients by de Casteljau. Bound the range of every radial Bernstein coefficient as a trigonometric polynomial over each angular subinterval. Strict positivity of all resulting lower bounds proves the three inequalities by the positive Bernstein basis. Coefficient interpolation between any two certified supports preserves those same three inequalities by linearity, even when different finite subdivisions certified their endpoints.
