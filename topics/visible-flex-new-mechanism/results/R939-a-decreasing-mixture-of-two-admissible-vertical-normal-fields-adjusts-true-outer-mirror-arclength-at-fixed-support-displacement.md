# Adjusting a physical mirror length at fixed displacement of its two support endpoints

Let $z=z_0+D x$, $D>0$, $0\le x\le1$, and let $h(z,\phi)$ be the horizontal support of a rolling center. Set $p=h_z$, $q=p/\sqrt{1+p^2}$, and $X=C+rN$ for a fixed $r>0$. Use a reflection angle $\phi$ where $h_\phi=h_{z\phi}=0$ along the whole center meridian. In that mirror $C=(h,z)$, $N=(1,-p)/\sqrt{1+p^2}$. Thus $X_z=(1-rq_z)(p,1)$. If $q_z<1/r$, the length between the two **center-height cuts** on the true outer mirror equals
$$
\mathcal L=D\int_0^1 (1-q^2)^{-1/2}\,dx-r[\arcsin q]_0^1.
$$
For endpoints on the original material circles, add the lengths of the fixed true donor pieces between their material labels and these cuts. Away from a reflection plane the missing azimuthal component generally contributes to the length. The signed formula there only gives a planar projection. [Physical rolling-center and outer height coordinates](../scripts/r939_read_the_actual_outer_rolling_surface_directly_at_degenerate_center_sections_and_register_every_regular_outer_bearing.py)

Suppose two continuously differentiable fields $l(x,\phi)\le u(x,\phi)$ lie in a compact subinterval of $(-1,1)$, agree to first order in $x$ at both ends, differ on an open interval at every angle, and have $l_z,u_z\le B<1/r$. Let $P(q)=q/\sqrt{1-q^2}$ and let the prescribed support displacement per unit height $d=(h_1-h_0)/D$ lie strictly between $\int P(l)$ and $\int P(u)$ at every angle. For any finite $a\ge0$ put
$$
q=l+(u-l)\Lambda(c-ax),\qquad \Lambda(y)=1/(1+e^{-y}).
$$
The displacement equation $\int P(q)\,dx=d$ has exactly one real solution $c$. Indeed the two limits as $c\to\mp\infty$ are the endpoint integrals, and differentiation with respect to $c$ gives the positive mass $M=\int (1-q^2)^{-3/2}(u-l)\Lambda'(c-ax)\,dx$. At finite $a$, the implicit function theorem preserves the smooth angular and temporal dependence of the original data wherever their displacement intervals are strict. The field $h=h_0+D\int_0^x P(q)\,dx$ hits the full prescribed right displacement. The endpoint values and derivatives of $q$ give the specified $h_z$ and $h_{zz}$ there. The derivative in $z$ of the logistic factor is nonpositive, so $q_z\le B$ everywhere, independently of $a$. For the common center tube construction one can take $B<1/(2r)$, subject also to full horizontal convexity of $h$ and the original polar caps.

Let $\mu$ be the probability measure with density $M^{-1}(1-q^2)^{-3/2}(u-l)\Lambda'$. Differentiating the displacement equation gives $dc/da=\int x\,d\mu$. Since $d(1-q^2)^{-1/2}/dq=qP'(q)$, the exact response on a physical mirror is
$$
\frac{d\mathcal L}{da}=-DM\,\operatorname{Cov}_{\mu}(q,x).
$$
The donor lengths and the endpoint angular correction have zero derivative. In particular the mirror length increases strictly on any interval where the covariance is negative. Even without a sign for the whole interval, every target strictly between the lengths evaluated at two finite concentrations has a finite solution by continuity. For two independent endpoint states with required matching mirror lengths, intersect any two such reached intervals and choose a common value in their intersection. Smooth selection in a changing state follows on a branch where the covariance stays away from zero. These are statements about the physical mirror and the integrated support. The transverse curvature, the positivity of $h+h_{\phi\phi}$, the full material metric and any additional hard correspondences require independent control.

The infinite-concentration comparison also has a direct expression. Let $x_*$ be the unique interior point for which $\int_0^{x_*}P(u)+\int_{x_*}^1P(l)=d$ when $u-l>0$ in the interior. If $a\to\infty$, then $c(a)/a\to x_*$. Any limit outside $[0,1]$ would yield one of the excluded endpoint integrals. For an interior subsequential limit the logistic factor converges pointwise off that point to the indicator of its lower interval. Dominated convergence and strict increase in the cutoff determine the limit uniquely. The same convergence gives the limiting integral of $(1-q^2)^{-1/2}$. It is a computable endpoint of this construction and can be approached at finite concentrations with $q_z\le B$. The discontinuous limiting field itself need not be used as a surface.

## Completing the two meridians with strictly convex horizontal sections

Let $f_0(z),f_1(z)>0$ be prescribed twice continuously differentiable center supports on the positive coordinate axes over a closed regular height interval. Assume that they are the true donor supports on open end intervals. Let each donor have strictly convex, $C^2$ horizontal support sections invariant under both coordinate reflections. Stop its physical height parameter $s_j(z)$ smoothly inside its available collar. On the end assigned to that donor take $s_j(z)=z$. For each donor section $K_j$ define $D_j=\mathrm{diag}(h_{K_j}(e_x),h_{K_j}(e_y))$ and $\widehat K_j=D_j^{-1}K_j$. Extra fixed smooth positively curved reflection-symmetric sections with both axial supports one may be included directly among the $\widehat K_j$. Choose nonnegative $C^2$ weights $w_j(z)$ summing to one, with the original donor's weight identically one on its own open end. Put
$$
 A=\mathrm{diag}(f_0,f_1),\qquad
 K(z)=\sum_j w_j(z)A(z)\widehat K_j(s_j(z)).
$$
Every axial support, its two height derivatives and the entire mirror curve agree with the prescribed $f_i$ throughout the interval. Each end is the original donor on an open collar, so the full physical jets there agree. To see these assertions take the support in either coordinate direction. Normalization sets it to one on every summand; the final diagonal map multiplies it by $f_i$. Reflection makes its angular derivative vanish there. On a donor collar $A=D_j$ and the two diagonal maps cancel at every direction and height.

At a direction $n=(\cos\phi,\sin\phi)$ denote $g_j=|(AD_j^{-1})^Tn|$ and $n_j=(AD_j^{-1})^T n/g_j$. The actual support of the $j$th summand before weighting is $H_j=g_jh_{K_j}(n_j)$. For a fixed $2\times2$ positive diagonal matrix $L$, differentiation of its normal-angle change gives $d\arg(L^Tn)/d\phi=\det L/|L^Tn|^2$. Under this change $H+H_{\phi\phi}=(\det L)^2(h+h_{\phi\phi})/|L^Tn|^3$, for example by differentiating the spatial point $L(h n_j+h' n_j^\perp)$ and taking its projection on $n^\perp$. Thus the complete section is strictly convex at every height and angle. In addition to positive sections, each scalar $w_j$ can be a convex combination of nonnegative B-spline controls on height, with the control weights summing to one for each basis function.

For moving the sections with the two mirror curves fixed, the support and its entire six-derivative list are affine in the weights and their first two height derivatives. Explicitly $h=\sum w_jH_j$ and $h_{zz}=\sum(w_j''H_j+2w_j'H_{j,z}+w_jH_{j,zz})$. At any fixed slope $s$, the sufficient constraint
$$
 h_{zz}\le B\{(1+s^2)^{3/2}+3s\sqrt{1+s^2}(h_z-s)\}
$$
is affine in the section weights. Convexity of $(1+p^2)^{3/2}$ implies $q_z\le B$. One may apply a different tangent bound at each height and angle. Positivity of horizontal curvature is already guaranteed by the geometric construction. To conclude a whole closed normal tube one must additionally verify the bound on $q_z$ throughout each bridge and the previously specified cap and seam conditions. To attach a new complete registered metric one must use the actual induced tensor after these physical section changes. The axial length identity alone imposes no such metric.

The two mirrors and the cap shapes in this extension are genuine physical constraints. Different interior angular support profiles and different material parametrizations remain free. In particular the signed curvature area density $-q_z\,dz\,d\phi$ and the material first forms generally change when the section weights move.
