# The curvature measure in the two actual material coordinates

This calculation starts from the two retained Cartesian secants of the C42 broad shoulder. Its fixed metric is the 96-panel material `5c34bc481cb0e49d647619d1a2c44b82974a53a7c1f94f913509ceef1daa0f04`. It tests a joint change of the immersion and its material coordinates at nonzero parameter values. The true physical updates add a periodic Cartesian spline to the preceding surface. Both registration coordinates preserve the hard pieces and their two-jets. The earlier C42 terminal coefficients and the independent D40 two-coordinate search have distinct identities.

Write $(y,p)$ for a raw label and $(S,P)$ for its image in the central height and azimuth coordinates of the fixed metric. In that region the metric is $a(S)^2 dS^2+D(S)^2dP^2$. Let $z=(S-Z_0)/\Delta z$, $v=f'(z)$ for the actual quintic transition $f$, and $d=R_1-0.825$. Then $D=0.825+df(z)$ and $a^2=1+(1.2v/\Delta z)^2$. Its signed curvature-area coefficient is
$$
 b(S)=-\frac{d}{dS}\left(\frac{D_S}{a}\right)
     =-\frac{d f''(z)}{(\Delta z)^2a^3}.
$$
On the complete circular turn the calculation uses $-\partial_y(D_y/m)$ from the same stored meridian and its first two derivatives. The flat return has zero curvature. All terms are expressed against the positive orientation $dy\wedge dp$.

For a regular immersion $X$ let $A=|X_y\times X_p|$, let $n$ be its oriented unit normal, and write $(L,M,N)=n\cdot(X_{yy},X_{yp},X_{pp})$. On central raw labels an isometry must satisfy
$$
 \frac{LN-M^2}{A}=b(S)(S_yP_p-S_pP_y).
$$
The solver tests this equality against compact radial windows and periodic sines and cosines on both grids. A nonconstant radial window times the constant angular mode still tests a subregion. Each other weight resolves a genuine angular variation. The quadrature weights and tests are fixed in the raw chart. The final independent check uses its own labels. These finite observations supply a direction for fitting the metric. A small relative Gram error alone gives no quantitative bound on the curvature-density residual.

For a Cartesian step $Z$, the exact variation of a coefficient of the second fundamental form is $\delta II_{ij}=n\cdot(Z_{ij}-\Gamma^k_{ij}Z_k)$, with the current immersion's Christoffel symbols. Also $\delta\log A=h^{ij}X_i\cdot Z_j$. Differentiating $(LN-M^2)/A$ therefore needs only Cartesian derivatives through order two. The target derivative contains both $b'(S)\delta S\det J$ and $b(S)\delta(\det J)$ for $J=\partial(S,P)/\partial(y,p)$. The latter contains both coordinate variations. A check at nonzero spatial and material coefficients compares complete differences for a joint direction and a pure material direction. The positive two-coordinate registration is checked over its full control domain before the finite state is evaluated.

For the three Gram entries, write $B$ for the physical tangent matrix in the original orthonormal frame, $T$ for the finite target coframe at the relocated label, $W=T^{-1}B$ and $G=WW^T$. At each new center the linear model uses
$$
 \delta W=T^{-1}(\delta B-\delta T W),\qquad
 \delta G=\delta W W^T + W\delta W^T .
$$
This includes the derivatives of both target speeds with respect to the displaced height. The solver also updates the physical curvature, signed ball partners and diameter on its raw phase clouds. The ordered-ball search reports very close distinct labels and uses a bounded denominator when selecting rows. The final geometric assessment uses the original signed squared clearances.

The selected finite coefficients are replayed on the complete material mesh, the retained physical partners and the independent holdout. The two marked stationary disks, the whole-image displacement and all hard-interface data enter this replay. An internal fit can improve without producing an accepted surface. The public summary reports both outcomes along with the finite directional checks. A continuous same-metric family still requires all geometric and tolerance conditions over the whole surface and phase interval.
