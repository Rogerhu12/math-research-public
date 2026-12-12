# A complete rolling sphere with both endpoint displacements preserves area and integrated mean curvature on every full section

Take the original, unmodified \(B_8\) convex Hu meridian \(\beta(v)=(x,z)\) of unit speed. Its two straight segments have length .064. The intervening half-turns have the same curvature as a function of arclength. The tangent changes sign after half the full perimeter, so \(\beta\) is centrally symmetric about an axis with horizontal coordinate \(b=-w/2\), where \(w=-\min x\). The maximum curvature is \(25/7\). The long initial capsule uses the same .8 central bend, .008 taper, two .94 straight extensions, and rounded and flat terminal disks as in the [whole-sphere rolling proof](R940-both-ends-of-the-warped-Hu-annulus-admit-a-closed-initial-sphere-with-the-required-diameter-relative-reach.md). That proof's diameter computation covers every point of the original meridian before allowing the extra .000062 radial change. Thus this initial sphere also has \(D_0<2.641370409\).

Write \(\kappa_0(s)\) for the signed angle derivative of the initial centerline, including the taper, and \(c=1-.48t\). Use a planar moving frame with \(T'=c\kappa_0 n\), \(n'=-c\kappa_0T\). Define the whole material tube by
\[
 C_c'(s)=aT,\quad a=1+(c-1)\kappa_0 b,\qquad
 X_c(s,v)=C_c(s)+x(v)n(s)+z(v)e_z.
\]
Fix \(C_c(0)=0\) and the common starting frame. On both straight legs and end disks the new placement is rigid. In particular every terminal section is a literal isometric copy of its initial section. The map of the full normal strip has positive longitudinal derivative \(a-c\kappa_0 x\) for \(x\le R=.270259\), since \(a\ge1\), \(c\kappa_0\le k\), and \(kR<1\). The frame's angular range stays in the same open half-turn as initially. Its planar parallel curves remain graphs, strictly ordered by normal coordinate. The original convex sectional radius is at least .28, exceeding the largest inward rounding offset by .0094. The two true normal layers at both caps stay in their straight end half-spaces. The proof of injectivity for the whole bent and capped normal tube therefore applies at every time and gives \(\operatorname{reach}\ge R>D_0/10\).

Let \(dl\) be true section arclength and \(\alpha\) its tangent angle. With the outward planar normal \((n_x,n_z)=(z',-x')\), the area and mean-curvature densities of each infinitesimal complete longitudinal slice are
\[
 dA=(a-c\kappa_0 x)\,dl\,ds,\qquad
 2H\,dA=[\kappa_\beta(a-c\kappa_0 x)-c\kappa_0n_x]\,dl\,ds.
\]
The last term integrates to zero on the closed curve. Central symmetry gives \(\int x\,dl=b\int dl\) and \(\int x\,d\alpha=2\pi b\), including the straight pieces. Substitution of \(a\) makes both full-section integrals independent of \(c\). All remaining surface pieces are rigid, so the total area and integrated mean curvature are exactly constant throughout this physical motion.

In bend coordinates put \(Z=\kappa_0w\) and \(z_0=-\kappa_0 x\in[0,Z]\). The longitudinal material length changes from \(1+z_0\) to \(1+cz_0+(1-c)Z/2\). This function is monotone in \(c\) for each fixed material point. The transverse length is constant and the cross term vanishes. Use as a static metric the componentwise arithmetic mean of the **two actual endpoint first forms**. With \(c_*=.52\) and \(\bar Z=k w\), the endpoint longitudinal ratio belongs to
\[
 \left[1-\frac{(1-c_*)\bar Z}{2(1+\bar Z)},\ 1+\frac{(1-c_*)\bar Z}{2}\right].
\]
For a ratio \(l\), the relative spectral error of either endpoint to its arithmetic mean is \(|l^2-1|/(l^2+1)\). Monotonicity puts the whole path in that same window, including the unchanged caps. The directed full-meridian calculation gives **\(E<.348546\)**.

Choose opposite caps with meridian point \(x=0\), outer section normal in the positive \(x\) direction, and rounded angle .987 radians. The half-chord in the earlier full-cap formula receives the extra term \(-(1-c)b\sin(c\phi)/c\), the integral of the actual longitudinal speed increase at the two curved portions. The initial half-chord is below .730418838 and the terminal half-chord exceeds 1.526146536. Consequently **\(\delta_{\rm mat}>.30125562D_0\)** for both rigid signs and **\(\delta_E>.07778588D_0\)**. All bounds refer to this same complete movie and fixed reference tensor.

The [source](../scripts/r940_bend_the_complete_Hu_sphere_about_the_neutral_line_of_its_centrally_symmetric_meridian_and_keep_both_integrals.js) prints the directed certificate. Its `--world t` option reconstructs the six actual jets of both caps and the full tube at the selected time and prices the sampled ordinary contacts. The one-ppm target remains open.
