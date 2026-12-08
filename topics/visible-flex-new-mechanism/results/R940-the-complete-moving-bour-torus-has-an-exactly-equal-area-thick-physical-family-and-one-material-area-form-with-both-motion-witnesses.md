# An equal-area motion of the entire thick torus

Write $F_t$ for the [certified eight-step physical and material family](R940-the-eight-physically-altered-torus-fields-have-one-certifiably-thick-closed-family-on-the-exact-union-of-all-knots.md) and $A(t)$ for its actual surface area. Define a different physical motion
$$
 s(t)=\sqrt{A(0)/A(t)},\qquad Y_t=s(t)F_t .
$$
The integral defining $s(t)$ specifies a single family at all real times. The following hold on this family:
$$
 A(Y_t)=A(0),\qquad D_0\le2.66478,\qquad
 \operatorname{reach}(Y_t)>0.26647915,\qquad
 \delta_{\rm mat}>0.30839615D_0,\qquad \delta_E>0.06978903 .
$$
The last quantity is an absolute world length. The second signed material witness exceeds $0.44969938D_0$.

## Area and the exact scale between time knots

Inside each of the 68 original time intervals, use the same raw material coordinates on both endpoint surfaces. Write $X_a=(1-a)X_0+aX_1$, $\Delta X=X_1-X_0$ and $N_a=X_{a,u}\times X_{a,v}$. The identity
$$
 N_a=(1-a)N_0+aN_1-a(1-a)\,\Delta X_u\times\Delta X_v
$$
holds throughout each of the 7,216 common spatial patches. The notation $0,1$ in this identity means the two neighboring time knots. Let $C$ bound the whole integral of $|\Delta X_u\times\Delta X_v|$ and $L$ bound the whole integral of $|N_1-N_0|$. The integral of $|N_a|$ is at most the larger endpoint area plus $C/4$. Comparing $(1-a)N_0+aN_1$ to the nearer endpoint gives the lower bound given by the smaller endpoint area minus $L/2+C/4$. Both error estimates use the entire material domain. For each spatial patch their integrands were bounded by the control ranges of its actual derivative nets, using the patch's two local unit coordinates and their induced integration measure.

The selected endpoint integrals at times $0$ and $47/64$ were restored from the [earlier directed area computation](R940-one-fixed-positive-material-metric-has-a-uniform-error-on-the-complete-thick-torus-and-two-actual-areas-force-a-registration-independent-lower-bound.md). Every other knot area was enclosed by tensor four-point Gauss integration with directed eighth-derivative remainders. Combining all 68 intervals gives
$$
 0.99902958390606<s(t)<1.01005170762401,\qquad
 0.99973233516459<s(1)<0.99973237092106 .
$$
The exact area function is continuous because the original family is continuous in $C^2$ and its first derivatives remain regular.

## Curvature, separation and marked motion

The continuous scale lower bound requires the original family to have reach at least $0.266736845727945$ as a sufficient budget. The stronger rational radius $266738/10^6$ was tested on the raw physical family. Both signed focal pencils passed on 499,959 terminal boxes, with no outstanding box. The nonlocal check at this stronger radius visited 39,083,454 hierarchy nodes and 18,148,186 fine cells. It used 589,262 blocks with certified intrinsic length below $\pi r$, alongside the chord separation and tangential stationarity tests. All 68 time intervals closed with zero outstanding material pairs. The short-path and stationary two-foot deductions are the ones in the original complete geometry proof. Scaling by $s(t)$ multiplies reach by that same factor. Since $s(0)=1$ exactly, the initial diameter is unchanged.

Every terminal position has norm below 2.290475 by the terminal Bernstein controls. The reverse triangle inequality deducts at most $|1-s(1)|\,2.290475$ from either old signed material bound. The resulting bounds exceed 0.82180791793 and 1.19834991793. The original directed terminal chord, scaled by $s(1)$, exceeds the initial diameter cap by more than twice 0.06978903, which proves the image-separation claim.

[Run 48064042881](https://github.com/Rogerhu12/math-research-public/actions/runs/48064042881), job 147469272420, trigger 842d0bab71239e2e98d77796748b7b8d7bab1881, [source](../scripts/r940_balance_the_exact_continuous_area_of_the_proved_moving_torus_and_verify_the_stronger_tube_needed_by_its_true_scaled_images.py) 2716ec0e75bf6078b803748343a51e0c70e81f7c. Artifact 16170345303, 19,963 bytes, SHA256 **17ff21baa05a103df07c942a3ebc0e3bad57683f2c22e74c91f668776fb379ce**.

## One fixed material area form, with the signed witnesses retained

Let $\rho_t(x,y)\,dx\,dy$ be the induced area form of $Y_t$ in its original registered torus coordinates of period one. Fix any finite set of distinct material points, including every label used in both certified motion witnesses. There is a family $\phi_t$ of orientation-preserving diffeomorphisms, continuous in $C^2$ and starting at the identity, that fixes all those points and satisfies
$$
 \phi_t^*(\rho_t\,dx\,dy)=\rho_0\,dx\,dy .
$$
Indeed, set $h=\rho_0-\rho_t$, $b(x)=\int_0^1h(x,y)\,dy$, and
$$
 \alpha=\left(\int_0^x b(v)\,dv\right)dy
       -\left(\int_0^y(h(x,v)-b(x))\,dv\right)dx .
$$
Its coefficients are periodic because the total area has been matched exactly and the second integrand has zero $y$-mean. Also $d\alpha=h\,dx\wedge dy$. In disjoint coordinate disks around the fixed points add an exact form $df$, using at each point a cutoff times the linear function with differential $-\alpha(p)$. The corrected form $\alpha'$ has the same exterior derivative and vanishes at every fixed point.

For the auxiliary parameter $0\le a\le1$, put $\omega_a=[(1-a)\rho_0+a\rho_t]dx\wedge dy$ and solve $\iota_{V_a}\omega_a=\alpha'$. This is a positive denominator on a compact domain. Its complete flow fixes the marked points. The derivative of the pulled-back form is zero because $\partial_a\omega_a+d\alpha'=0$. The construction uses spatially $C^3$ densities and depends continuously on the physical time in the required spatial norms. Taking the time-one auxiliary flow gives $\phi_t$. Both signed material lower bounds survive since their exact finite witnesses retain their worlds, and the full tube and image distances depend only on the unchanged images.

All three Gram entries may additionally be fixed at any preselected finite set. After this area registration, the metric matrices $G_t$ and $G_0$ at each such point have equal determinants. Their unique positive symmetric solution of $L^TG_t L=G_0$ has determinant one and is continuous in $t$. In a fixed local coordinate for the initial area form, its conjugate has a real traceless logarithm. Every traceless real $2\times2$ matrix is the Hamiltonian linearization of a quadratic function for a constant area form. Cut this Hamiltonian off in the disjoint point disks without changing its quadratic jet. The resulting time-one diffeomorphism preserves the initial area, fixes each point and has the prescribed differential there. Precompose $Y_t\circ\phi_t$ by that diffeomorphism. At $t=0$ the desired linear maps and both flows are the identity. This gives a single area-preserving material registration for each chosen finite test set. No uniform strain bound follows by varying that finite set.

The physical scalar dilation alone preserves every two-dimensional Dirichlet energy and the marked harmonic period matrix. It removes the old total-area obstruction. It leaves the conformal-class test to the new world-shape solver. In the original unchanged material coordinates the earlier initial-to-terminal squared-speed ratio actually grows above $2.207096789248/(0.99973237092106)^2>2.20827863$. The separate area-form and pointwise registrations change the material coordinates. A complete common tensor at one ppm has not been obtained.

## Finite world affinities and two global area coordinates

Run 48064722436, job 147471617503, used $P=I+\sum_{j=1}^5c_j D_j$ with a symmetric trace-free basis. The independently normalized world map is $x\mapsto \sqrt{A_0/A(P,t)}\,x\,\operatorname{chol}(P)$ in row coordinates. The physical area and both marked harmonic moduli are differentiated through the actual displacement. A directional centered check gave error $3.76\,10^{-11}$. The two modulus rows had smallest singular value at least .08386219 over the seventeen tested phases. Both work-grid period equations were solved to $3.33\,10^{-15}$. Linear interpolation of the five coefficients was then checked on 65 phases using an independent $89\times101$ harmonic grid. The two observed ranges were .00020832 and .00015517. Against the fixed registered tensor the largest ordinary relative error was .38235605. The measured two signed motion bounds were .31032497 and .45181566 times the initial upper diameter, and the last chord exceeded 2.783517. The radius-normalized curvature was 1.00683739 and the ordered normal-ball ratio was 1.00691354. These two violations prevent a thickness assertion for this affine motion. The coefficients are in artifact 16168807439, SHA-256 `ec394210853f449fb6d5374e43247a99a391b6a69a58fabd63671142f8160789`.

For the pure isotropic, strictly thick physical motion, the triangular area coordinates can also be evaluated explicitly. In the first order let $b(x)=\int_0^1\rho(x,y)\,dy$, put $u=A^{-1}\int_0^x b$ and $v=b(x)^{-1}\int_0^y\rho(x,z)\,dz$. Their determinant is $\rho/A$ and both lifts have the prescribed integer periods. Interchanging the two coordinates gives a different area registration. Run 48066045407, job 147476223346, evaluated both on seventeen phases and 1,591 material sites, refining the primitive grid from $81\times89$ to $127\times137$. The respective numerical determinant errors were .00038351 and .00035812. The first full-tensor upper and dual lower estimates were .63425786 and .63423546. The second order gave .97916997 for its upper estimate. The fitted competing signed material witnesses were .38633592/.45055895 and .37967870/.49859792 times the initial diameter upper bound, respectively. These numbers concern the particular two explicit area maps. Further determinant-one material changes can still alter both shear components. Artifact 16168794449, SHA-256 `6d0c6548dd3d116b4401a4a4201b8182c522e4cbd26779ce64638c530e327d1c`, retains both calculations.

## Composition of four determinant-one shears

Run 48066455678, job 147477624936, applied four alternately directed Hamiltonian shears to the first triangular area map. Seven time knots and four angular frequencies give 216 free coefficients with the initial map fixed. The exact shear composition is a degree-one area-preserving diffeomorphism. Two independent directional derivative checks gave errors $5.33\,10^{-7}$ and $3.36\,10^{-8}$. The registered full-metric estimate on the independent 33-phase grid decreased from .63423594 to .32020388 and .29572355. Both stages used 70 iterations. Their respective signed Procrustes lower bounds on material motion were .28034205/.51458042 and .21449545/.52287541 times the upper initial diameter. Those finite witnesses did not justify accepting either endpoint. A lower bound below the threshold leaves the actual motion undecided. The stored artifact 16168619742 has SHA-256 `1c51db88819adf8f9e00c6e9ff1291a3b134f3d11eb85df40a492f9ff45819a1`.

## Endpoint motion constraints in the area chart

Run 48067851558 stopped before optimizing because the single maximizing rotation used for its signed Procrustes derivative failed its centered-difference check. The corrected source uses the logarithm of the sum of the exponentials of all four quaternion eigenvalues. This smooth upper bound on the best rigid correlation yields a conservative lower bound on weighted material motion. In 48068326594, job 147484142521, its two centered-difference errors were $3.82\,10^{-10}$ and $9.36\,10^{-10}$. Both signs were subject to explicit physical endpoint inequalities. The second constrained solve selected new material sites and weights from a larger independent grid.

Starting from .37015056 times the last stored shear control, two stages of 75 iterations reduced the 33-phase metric estimate from .55171786 to .32646974 and .27434872. Both stages met the true signed constraints. On 65 phases and $47\times53$ independently placed sites, the fitted common relative error lay between .27540661 and .27540682. Both independently selected signed motion witnesses passed, at .31363246 and .50755555 times the initial upper diameter. The determinant error in the numerical area chart was .000121323. The image family and its geometric reach are the same isotropically scaled physical surfaces. A directed claim for all material labels, the continuous registered error and the new two endpoint witnesses requires bounds for the inverse material map and metric. Artifact 16171577438 has SHA-256 `6f7c53f8b77ae2a8830a949e2e7ca296a645b475b51a824efe66fc45b9e52678`.

## Physical offsets with area and two period controls

On a separate physical branch, use the actual parallel surface $X+hN$ before the global affine and exact area normalization. If $T$ are the covariant world derivatives, $G=TT^T$ and $B=X_{ij}\cdot N$, its first derivatives are $(I-hBG^{-1})T$ and its second form is $B-hBG^{-1}B$. Both marked harmonic moduli and the normalized curvature and chord inequalities therefore admit direct first derivatives in the five affine parameters and the independent parallel offset. The area and both modulus derivatives passed physical directional checks to $1.46\,10^{-10}$ and $1.35\,10^{-9}$.

Run 48067442237, job 147481050873, solved the two modulus equations at all 69 physical time knots, with ranges $1.53\,10^{-11}$ and $6.12\,10^{-12}$. The smallest tested singular value was .124632. Independent spatial quadrature, the knots, and their 68 midpoints gave modulus ranges .000059141 and .000024317. The largest ordinary metric error was .39448736 against the retained target, the focal ratio reached 1.00183792, and the signed normal-ball ratio reached 1.00069593. The two signed material lower bounds were .30993748 and .45569319 times the initial upper diameter. The offset ranged from $-.000479080$ to $.001374260$. These physical controls improved the earlier affine geometry but still violated two finite geometric constraints. Artifact 16172205896 has SHA-256 `8d37c4ad4f8a425d55fa6938bd4087177cf589cb61c863b1461e84559c76e916`.

### Geometry margins with both marked periods imposed

The six-parameter physical program was then continued over 137 knots. At a given knot the optimizer used genuine physical curvature and both signed normal-ball ratios while retaining the two period equations. It took 12 accepted margin-improvement steps. The two resulting working period spreads were $8.722\,10^{-13}$ and $4.930\,10^{-14}$. At the 273 independent times they were $1.835\,10^{-5}$ and $1.454\,10^{-5}$. Independent maxima for the curvature and normal-ball ratios were 1.001342294 and 1.001024689, respectively. Both occurred at the endpoint. The two available signed motion bounds at the endpoint were .30999132 and .45577937 times the initial diameter bound for the six-parameter material chart. The largest ordinary metric error in that chart was .39537602. Thus this physical continuation still exceeds the chosen thickness budget. The complete independently certified equal-area reference and its new positive material chart retain their own estimates.

The run was 48071473711, job 147495145089, artifact 16174290652, SHA-256 `8a19481f9f72837b3559718d6fb76bf58bcc5e8418b7514738de356a1372060c`. The physical fields and all station values are in the artifact.
