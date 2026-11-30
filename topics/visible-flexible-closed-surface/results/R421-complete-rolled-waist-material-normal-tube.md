# R421　Continuous normal tube and material displacement of the complete rolled R395 waist

For the six-chart rolled shoulder with archive SHA-256 `8f1922a2cd9526e599822677a83f1127a10264f355a454e85ec058b9da371e42` and the default physical parameters $.48,1.44,-1,0,0$, the following bounds hold on the complete continuous domain:
$$
D<3.689813,\qquad \inf_h\operatorname{reach}(X_h)\ge .370,\qquad
\delta_{\mathrm{mat}}>.20822596,\qquad \delta_E>0.
$$
Thus $\operatorname{reach}/D>.1002760$ and $\delta_{\mathrm{mat}}/D>.0564326$. The same conclusions hold for the two fitted material maps of the companion note: each is a diffeomorphism, and both preserve the three material equatorial witnesses. Target, material phase, and radius are those of R395. The whole-field Gram observations are $.038443$ on the unmarked parent and $.017814$ on the two-map field. These last two numbers are sampled.

## Complete physical field

On the true interval $[51/50,267/250]$ use the rolled 108-mode upper shoulder with vertical sign reversed, translated to the original upper flat height. The 95 interior radial knots and all spatial Fourier coefficients are literal binary numbers. Normalize the two outside knots to the exact rational endpoints as in the independent shoulder proof. In the upper transition annuli extend the signed displacement from the old flat reference using each edge's exact Cartesian position and first two radial derivatives, ending with all three zero at $.48$ and $1.44$. The radius in the continuation is the unperturbed meridian radius; the small 13b cap term is still in the underlying position. Conjugate the upper curve by phase in material and ambient azimuth and reflect it across $z=0$ for the lower half. Add the four original stationary vertical material marks. Traces and all derivatives through order two at every seam belong to this single position.

## The two transition regions and all unchanged parts

Set $u$ equal to spherical arclength of the original tangent circle divided by $k$. Cover an entire $2\pi$ in its increasing conjugate coordinate $\xi$; there is no sector repetition assumption on the stored finite Fourier field. The directed edge calculation works in the instantaneous orthonormal cylindrical frame at $u$. It integrates the small differences $1-w/k$ and $(51/50)(T-e_\theta)w/k$ in $\xi$. For $G=\gamma-(51/50)e_r$ one has $G_y(0)=0$, $G_x(0)=-\tfrac23\int_0^{2\pi/3}G'_x$ and $G_z(0)=-\tfrac12\int_0^\pi G'_z$ by the exact symmetries of the analytic initial curve. Outward prefix sums plus the full possible prefix of each current cell enclose the primitive everywhere. Differentiating the analytic frame in $\xi$ gives the $u$ derivatives using $k/w$ and its derivative. The finite correction at the right edge is evaluated in world Cartesian Fourier components with the exact stored coefficients and integer angular weights. Its derivatives are then expressed in the same local frame. This encloses the nine pairs of orders $0\le i,j\le2$ of each physical transition edge.

Clamp the three Hermite basis functions on their true radial interval and compose with the exact old meridian. Compute the complete position jet before both fundamental forms. On the marked flat parts bound the vertical bump in the original plane. For $f(q)=q^p(1-q)^6$, $13/12\le p\le 4/3$, the code bounds $\|D^2f\|$ with $|f'|+2q|f''|$, using $q(1-q)^5\le5^5/6^6$ and $q^2(1-q)^4\le16/729$, and includes the radial and angular coordinate second derivatives. The wider exponent $5/3$ in the numerical bound is conservative. This covers every relative position of the static marks and rotating field.

For the outward normal $n$, cylindrical radius $\rho$ and toroidal direction $W=(x(1-R/\rho),y(1-R/\rho),z)$ with $R=.8625$, the consumer requires both signed Sylvester tests with $K=100/37$, together with $\rho>.37$, $W\cdot n>.37$ and $R(xn_y-yn_x)^2/(\rho-.37)^3<2$. For each row the interval is accepted only when all angular cells meet all four conditions. The radius-256 initial partition includes all exact physical joins. Each failed radial row is bisected, and its entire angular circle is doubled.

| Level | Radial rows | Angular cells per row | Unresolved radial rows |
|---:|---:|---:|---:|
|0|690|384|211|
|1|422|768|252|
|2|504|1536|134|
|3|268|3072|20|
|4|40|6144|13|
|5|26|12288|0|

There are 2,130,048 accepted spatial cells across these levels. On the last level the smallest signed Sylvester margin is $.02839340819$. A curve of fixed $\xi$ under the physical phase traverses the full normal estimate except for the independently enclosed stationary markings. No time sample is used.

The central rolled shoulder has its own complete calculation for precisely `8f1922a2`: $|\kappa_i|<.775525$, $|X_r-e_r|<.101522$ and $|X_u-r e_\theta|<.028051$. Its complete horizontal shift from $r e_r$ is below $.048949$ by the zero mean and angular Lipschitz bound of the analytic entry trace together with the radial derivative bound. Its variation in height from the old flat upper height is below $.010197$. Indeed $|\gamma_z|\le(51/50)(2/3)(1/64)(1.002)/2$ from the centered primitive on alternating half-waves. Integrating $|X_{r,z}|<.101522$ over the additional $.048$ gives the stated height bound. The true horizontal Jacobian differs from the identity in the Euclidean operator norm by less than $.106$ (the two column errors above in the polar orthonormal frame). Hence $|n_{xy}|<.119$, $n_z> .992$ after the upper registration, and $.97105<\rho<1.11695$. These inequalities imply both $W\cdot n>.37$ and the required offset estimate directly.

## Global normal injectivity, material movement, and noncongruence

The initial norm proof encloses each original root and every Hermite correction. On the upper changed region and its straight-line homotopy to the old 13b position it gives $z>.82054$ and $\rho>.47877$. The latter and the original unchanged regions keep both toroidal polar angles well defined. Their base map has the original degree one. At all normal offsets of length $|s|\le .37$ the curvature bound gives an immersion. The formula
$$
\frac d{ds}\big[W(X+sn)\cdot n\big]
=1-R\frac{(xn_y-yn_x)^2}{|X_{xy}+s n_{xy}|^3}
$$
and the bounds above preserve strict transversality. Each offset is a degree-one local diffeomorphism to the toroidal angle pair and therefore a single-valued graph. The normal speed is one, so these graphs are strictly ordered along their common rays. This proves the full closed-family normal-tube bound. The three original equatorial material points are unchanged, including both endpoints. Their R395/R417 calculation gives $.20822596832688353$ as a lower bound before division by the new diameter.

The four different exponents of the vertical marks distinguish their centers from each other intrinsically in the embedded images by regularity of the second derivatives; all intervening pieces have locally Lipschitz second derivatives away from those centers. At upper and lower $r=1.01,u=0$ the horizontal angular derivative equals $1.01 e_\theta$ at both endpoint phases. There $e_u=T$, $A=A_u=0$ in the rolled edge formulas. The horizontal radial derivative has positive radial component above $.91750$, so the vertical bumps retain their normal component and their intrinsic Hölder orders. The same argument applies to the other marked longitudes. The two aligned marks have opposite strictly signed heights at both phases and their mutual vertical chord changes by more than $.01936362$. The proof uses the first positive $\sin(3\xi)$ half-wave in $\gamma_z$, then subtracts the possible linear-edge contribution and retains its exact Hermite coefficient. Every rigid motion including reflection must preserve this labeled chord. The endpoint images are therefore noncongruent; compactness of translations relevant for bounded Hausdorff distance together with compactness of $O(3)$ gives $\delta_E>0$.

Generate the 108-mode archive as in the complete rolled-shoulder producer note. Run the diameter and all six normal-bounds levels; temporary receipts remain local.

```sh
S=topics/visible-flexible-closed-surface/scripts
F=/tmp/rolled-fields/rolled-m108.npz
OPENBLAS_NUM_THREADS=1 python "$S/3f95_strong_waist_rolled_diameter.py" "$F" --radial 1024
OPENBLAS_NUM_THREADS=1 python "$S/3f95_strong_waist_rolled_transition_tube.py" "$F" --radial 256 --angles 384 --out /tmp/rolled-tube0.json
for level in 1 2 3 4 5; do
  OPENBLAS_NUM_THREADS=1 python "$S/3f95_strong_waist_rolled_transition_tube.py" "$F" --radial 256 --angles "$((384 << level))" --previous "/tmp/rolled-tube$((level-1)).json" --out "/tmp/rolled-tube${level}.json"
done
```
