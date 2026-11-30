# Positive transverse arclength densities on the cooriented finite inlay

The target is the full fixed R407 metric obtained from the original 48 phases. The spatial tangent in this experiment comes from the separate four-degree amplitude polynomial with curvature-slope floor $.008$ (source 379f07df). All original inlay sheets, the static shell and the grip registration have the R407 material labels. This finite input is distinct from the three R408 descendants and the R412 field.

## Two spatial curves at each longitudinal coordinate and phase

Write $z$ for the original across-wing coordinate, $y$ for the material coordinate and $T=P^0_z/|P^0_z|$ for the entire **spatial** unit tangent of the new polynomial position. At every longitudinal coordinate and time, choose a positive speed $f(z)$ on each side of the gripper center. Its four moments are its mass and the three components of $\int f T$. Give each wing the original target mass $\int\sqrt{g_{yy}}\,dy$ and its two prescribed spatial endpoints from $P^0$. The latter include the common center between the two wings. Define $z(x,y,t)$ by matching the primitive of $f$ to the primitive of $\sqrt{g_{yy}}$, with the constants of integration set by the left rim. Integrating $fT$ up to this true inverse point gives a new position. Its transverse derivative is exactly $\sqrt{g_{yy}}T$. On the central open grip interval both tangents are constant in the transverse variable, the unperturbed speeds equal the target speed, and each density correction vanishes. The moment equations at the center therefore keep the local original gripper plane and its pose. This statement about the exact construction requires solvability with positive density on the phase and longitudinal range being used.

For the polynomial taper amplitude $a$ and $p=a_x$, the four moment rows are equivalently $1,T_1/(ap),T_3/a,(T_2-1)/a^2$ where the quotients are interpreted through the explicit polynomial formulas. Writing the second component as $T_2$ and the other components as $apb_1,ab_3$ gives the stable last row $-(p^2b_1^2+b_3^2)/(1+T_2)$. The last column of the moment projection is not an unscaled subtraction of two numbers near one. A window $\chi$ supported away from both rims and the central gripping stripe multiplies the four correction rows. If the $4\times4$ weighted Gram matrix of these rows is invertible then a unique projected density restores all four moments. Other directions in the complementary function space vary the actual curve while leaving its transverse tangent directions as a set unchanged.

For $A=\int^y\sqrt{g_{yy}}, F=\int^z f$ and $I=\int^z fT$, write $q=A_x-F_x$ and $L=\sqrt{g_{yy}}$. All derivatives of $F,I$ in the right hand sides are at fixed $z$. Apart from the left rim position $(x,-4w,0)$, the longitudinal and transverse second derivatives are

$$
P_{xx}=I_{xx}+T(A_{xx}-F_{xx})+2T_xq+T_zq^2/f,\qquad
P_{xy}=T L_x+L(T_x+T_z q/f),\qquad
P_{yy}=T L_y+(L^2/f)T_z.
$$

A perturbation $f+\epsilon h$ with zero four moments has $\delta P=\int hT-T\int h$. The two terms can differ for the spatial, nonconstant $T$. This distinguishes the operation from resampling the same curve.

## Actual nonzero position test

Run 46465986011, job 142014664294, source a3fb3206d026ed22d53bb6920d1ac32945412e2c, evaluated the two physical wings at four longitudinal stations including $x=.252$, 29 transverse stations, and phases $0,.7,1.7,\pi$. Reproduction uses the Python entry `scripts/3f95_short_cooriented_tangent_density.py` with the recorded finite source. It uses the true 63 amplitude coefficient columns, integrates the parent and the perturbed density independently, and evaluates the full parent polynomial anew at the inverted coordinates. The fourth- and sixth-order runs use the same finite target and piecewise analytic input.

Across the four phases at order six, an explicit raw density perturbation of amplitude $.0003$, followed by the eight moment constraints, changed physical positions by phase maxima between $2.1321\,10^{-9}$ and $9.8731\,10^{-9}$. The measured center and two rim displacements were at most $2.64\,10^{-16}$. The eight moment residuals were at most $1.39\,10^{-17}$, minimum sampled density exceeded $.999847$, largest normalized matrix condition number was below 179, and the transverse metric error was at most $1.34\,10^{-15}$. Six independently differenced derivatives of the varied physical position at $(x,y,t)=(.252,.009594,.7)$ had maximum absolute discrepancies $7.86\,10^{-9}$. The maximum fourth-to-sixth-order difference among second transverse derivatives was $3.057\,10^{-6}$; finite angular and longitudinal probes do not provide a continuous geometric certificate.

At the final phase the sample spectral errors were $6.135076916482377\,10^{-6}$ before and $6.135078045319747\,10^{-6}$ after the scalar perturbation. This perturbation verifies nonzero physical motion on the constrained space. It does not give a metric-refinement result. Complete interval solvability of the moment equations, the geometric properties of the perturbed field, and a full-domain error comparison are outstanding.

## Dense curvature check on the earlier constant-turn input

This is a different input, with slope floor $.0025$, a prescribed central tilt and 420 longitudinal/turn coefficients. Real run 46464853095, job 142010628617, independently restored the a946f2d5fd25dce537fdfb7578b91630df12a8b380fadc616451176d33f80939 coefficients from run 46462726598. At 25 longitudinal stations, 234 angular coordinates chosen to resolve each of the seven narrow turns, and 25 phases, the original sample maximum absolute curvature was 8.940079. The quarter, half, three-quarter and full coefficient scales gave 10.101673, 11.307470, 12.542164 and 13.792518. All four violate the design's sampled curvature limit. The positive scales gave respective sampled Gram maxima $5.70444,5.35090,5.01604,5.04930$ in units of $10^{-6}$ versus the parent $6.05968$ in the same units. Their maximum curvatures lay at $(x,y)=(.111,.014528175)$, at phases close to $2.97666$ or $\pi$. These actual values rule out using the earlier sparse geometric observations to certify this candidate.

## Two actual optimized densities

Run 46467152561, job 142018847815, used `3f95_short_cooriented_density_positions.py` at d7f86f3406f7e476ad2d9b688c79d3a3c95fc535. Three radial functions, six smooth material modes and five phase coefficients on each wing supply 180 physical coordinates. Every mode is projected against the moving four-moment matrix, including its longitudinal derivative. A simultaneous nonconstant test direction gave a true metric-Jacobian signal $5.21904\,10^{-6}$ and centered error $1.111\,10^{-10}$. Both signs of the whitened Gram eigenvalues entered the linear position step. Two separate fitting meshes selected the new coefficients. A third mesh re-integrated the actual positions independently.

| Coefficients | First fit, ppm | Second fit, ppm | Independent, ppm | Largest sampled curvature over the three grids |
|---|---:|---:|---:|---:|
| Zero density controls | 6.135112011 | 6.133792542 | 6.072535598 | 9.01215004 |
| baf74ea9, quarter step | 6.134479815 | 6.133151211 | 6.072045206 | 9.01327394 |
| 578d31eb, subsequent eighth step | 6.134166213 | 6.132833195 | 6.071803402 | 9.03042026 |

The job printed the complete 180 little-endian binary64 controls for both SHA-256 identities, baf74ea922ad79cd640a2a012610f554a0209c1f5135401b4fab92f8ab24778a and 578d31eb96560dc9475e174a713a4b8e3ea583e364b4fcd343c40a11b986370e. The final sampled density was above $.97717$, the complete set of wing moments closed within $1.39\,10^{-17}$, and the largest transverse metric error was below $1.34\,10^{-15}$. The actual endpoint poses on each mesh gave the far-bottom support scalar $.05618759078$ using the R407 corrected point $y=.70960$. A uniform solve of the moments, full phase curvature and whole-domain spectral estimates remain open for these finite fields. The small absolute decrease on the third mesh motivates changing the spatial tangent directions as well.
