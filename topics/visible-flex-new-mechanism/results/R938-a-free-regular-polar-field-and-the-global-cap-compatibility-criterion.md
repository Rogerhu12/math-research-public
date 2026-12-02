# A free regular polar field with exact spherical Gauss and a global cap compatibility criterion

For a rotational source closed by a unit spherical patch with real latitude $r=d$ and a planar marked oval times a true vertical waist collar, the entire deformed polar patch can be left unknown. On the actual stereographic material disk
$$
 \zeta=\tan(r/2)e^{iu},\quad \lambda=2/(1+|\zeta|^2),\quad g=\lambda^2|d\zeta|^2,
$$
choose a smooth complex function $q$ and put
$$
 H=\sqrt{1+|q|^2/\lambda^4},\qquad
 b=\lambda^2 H|d\zeta|^2+\operatorname{Re}(q\,d\zeta^2).
$$
Here $b$ denotes the signed second form and the positive branch continues the round reference with $b=g$. The two eigenvalues relative to $g$ are $H\pm|q|/\lambda^2$, with product exactly one, for every trial field. Its two real Codazzi equations are the one complex equation
$$
 q_{\bar\zeta}=\lambda^2 H_\zeta .
$$
Indeed if $q=a+ic$, the Cartesian coefficients are $\lambda^2H+a,-c,\lambda^2H-a$. Substitution in Codazzi for the conformal metric gives the displayed equation (equivalently the usual Hopf coefficient is $q/2$ in this convention). Thus there is no prescribed screw symmetry and no positive-curvature Cauchy evolution on this disk.

In the outer annulus let $e=X_u/p$ and $T=X_t$ point inward along meridians from the waist. At $r=d$ the radial unit direction of the disk is $-T$, and $e$ is its angular unit direction. Write $Z=q e^{2iu}/\lambda^2$ evaluated there. The true end functions are
$$
 l=H-\operatorname{Re}Z,\qquad m=\operatorname{Im}Z,\qquad n=H+\operatorname{Re}Z .
$$
The annulus now extends through the genuine inner cone and its smoothed transition all the way to this latitude. Resolve its two Fourier Codazzi moments to these $l,m$ and impose this last $n$ by the [endpoint lift](R938-exact-Fourier-matching-of-both-cap-shape-traces-and-scalar-Gauss-reconstruction.md). A nonsolenoidal trial on the disk may have nonzero mean $m$. Compatibility requires that mean to vanish; it follows for an exact disk solution by the second Codazzi identity and boundedness at its center. Real coefficients of even monomials $\zeta^i\bar\zeta^j$ enforce the compatible meridian-reflection symmetry and zero mean $m$ without discarding the real second harmonic of the [Poisson waist clock](R938-a-Poisson-oval-clock-and-the-regular-pole-transfer-of-its-first-mode.md).

If the annular scalar Gauss equation and the polar complex Codazzi equation both hold, and all three traces agree with those of the stated waist, there is a full regular isometric immersion of the capped waist with the specified marked boundary, unique up to its initial rigid placement. To see this, on the annulus integrate the metric and shape frame from the actual oval as in the two-moment proof. On the simply connected stereographic disk the Gauss and Codazzi equations give a flat orthonormal-frame connection; integrating its frame and the two tangent columns gives a regular immersion of its metric, including the center. Put its position and frame at one marked boundary point equal to those from the annulus. Along the seam the linear angular frame ODE depends only on the common metric and the matching $l,m$. The two frames then agree around the whole circle by uniqueness, and the angular position equation gives equality of positions at every label. Equality of $n$ supplies the remaining second Cartesian jet. Thus with the polar immersion released, matching both shape forms on the seam enforces its entire rigid boundary placement. Reflection across the waist closes the lower half smoothly when the prescribed straight cylinder is present. This gives an immersion; global embeddedness and the all-time normal tube still have to be established.

At finite residual one can transport position and frame from the marked waist to the material pole along every meridian and independently compare the resulting positions, together with the frames expressed as $e_x=-\sin u\,e-\cos u\,T$ and $e_y=\cos u\,e-\sin u\,T$ at that pole. These give independent endpoint discrepancies before taking any average. The true full Gram still comes from differentiating the reconstructed positions.

The nonlinear polar field already changes at second order for a constant first mode. For a real or complex constant $c$, substituting $q=sc+s^2 q_2+O(s^3)$ gives
$$
 (q_2)_{\bar\zeta}=|c|^2\,\bar\zeta(1+|\zeta|^2)/2,\qquad
 q_2=|c|^2(\bar\zeta^2/4+\zeta\bar\zeta^3/6)+h_2(\zeta)
$$
with a holomorphic $h_2$. In particular a constant trial $q$ alone does not generally solve the nonlinear polar Codazzi equation. Its first-order constant is the genuinely regular $k=2$ shape tensor at the sphere center. This gives a direct nonlinear continuation variable for that first mode and leaves both the annular Gauss residual and the finite cone-to-pole reconstruction test available.
