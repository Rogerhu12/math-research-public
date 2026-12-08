# A closed physical sphere with two mixed caps and the registered circular seat

Use the world disk after the [second polar Jacobi step](R940-the-complete-pole-geodesics-and-four-directed-oblique-paths-test-the-mixed-cap-beyond-its-four-exact-axis-lengths.md). Keep the entire original generalized cylindrical waist
$$
 X(s,y)=\Gamma(s)+y e_y,\quad |y|\le1.08 ,
$$
including its $6.20$-long circular arc of radius $300$. Reflect the upper completed map in $y=0$ to form the lower half. This construction specifies one $C^2$ map of a closed material sphere. The spatial shape and metric of the connector belong to the new map. The incoming Cauchy solver's previously reported angular and mixed derivative discrepancies are not used as interface equalities.

Write $R=P/(2\pi)$, $u=s/R$, and $w=.45$. Let the upper collar parameter $v$ increase from the top of the physical cylindrical waist at $v=0$ to the actual polar cap at $v=w$. Its two endpoint triples are
$$
 (X,X_v,X_{vv})_{v=0}=(\Gamma(Ru)+1.08 e_y,e_y,0),\qquad
 (X,X_v,X_{vv})_{v=w}=(F_b,-F_\ell,F_{\ell\ell}).
$$
The three cap quantities are obtained by differentiating the same complete cap polynomial at its actual boundary. Take the quintic Hermite polynomial in $v/w$ on these triples. All angular derivatives of these functions are taken in the same angular chart. Consequently both pure and mixed world derivatives through order two match at both joins. Reflection in the horizontal equatorial plane matches all jets within the positive-width common cylinder. The regular pole two-jets are inherited from the Cartesian disk. The new target on the joining annulus is $dv^2+R^2J(v)^2du^2$. On $0\le v\le.43$ its value is the degree-44 shoulder polynomial defined by $a_0=1,\ a_i=(9/625)a_{i-1}/[(4i)(4i-1)]$, $J(v)=\sum_{i=0}^{11}a_iv^{4i}$. The final $.02$ matches $J,J',J''$ to the complete mixed cap by a quintic. At the upper boundary $RJ=L(1-7c/15)$, $RJ'=c-1$ and $J''=0$, where $L,c$ are the incoming profile constants. This gives a single $C^2$ radial target on the complete material sphere.

The first complete mesh had 190594 vertices and 381184 triangular faces. Its six raw interface errors were at most $1.24\times10^{-12}$. On 4096 angular stations the straight quintic connector had Gram eigenvalues in $[.996413,1.007564]$ but reached absolute curvature $17.39389$. The principal excess was angular, near $v=.269$, $u=4.702$. Its occurrence away from both boundary curves allowed a physical change preserving the full cap and waist.

## Mode-dependent extension with identical boundary jets

Subtract the exact cylinder at $v=w$ from the upper endpoint position, velocity and acceleration to obtain three physical functions $D_i(u)$, $i=0,1,2$. Let $H_i(v)$ be the quintic Hermite functions which vanish through order two at zero and have matching unit $i$th derivative at $v=w$. For the finite Fourier interpolant $\widehat D_{in}$ of each sampled function add the physical correction
$$
 \sum_{i,n} H_i(v)
 \left[e^{-d_n}(1+d_n+d_n^2/2)-1\right]\widehat D_{in}e^{inu},\qquad
 d_n=.75\,(|n|-6)_+(w-v)/R.
$$
Use the real Fourier convention for the terminal Nyquist mode. Each correction has two zero jets at both boundary circles. This identity holds for the literal physical map even though the finite Fourier interpolant of the original waist is only used in the correction. The waist itself is still defined by $\Gamma$.

| Region of the same completed physical sphere | Sampled Gram range | Sampled maximum absolute principal curvature | Twice maximum position radius |
|---|---:|---:|---:|
| Product waist | 1 within $5\times10^{-16}$ | 1.043092 | 8.553691 |
| Changed joining ring | .9980787 to 1.0034512 | 1.043098 | 8.824137 |
| Each mixed polar cap | .7427018 to 1.2751447 | 1.369105 | 9.435947 |

The changed ring was checked on 540 meridional stations and 4096 angles. The previous peak $17.39389$ is absent on this bank. Its sampled sharpest point now has $v=.21375$, $u=2.90229$ and angular and radial normal curvatures approximately $1.0430974$ and $-.0011281$. On this ring $N\cdot A(X-.955N)>.1428497$ for $A=\operatorname{diag}(.06731396848,.17568920714,2.75699682438)$. The saved cap already has a strictly positive sampled support for the same matrix. The main remaining focal excess is in the polar disk, which reaches $1.369105$ against the trial limit $1/.955$. The complete fixed metric, continuous rank, global normal tube and simultaneous visible motion still require proof.

Complete-source commit **13a51121ff4e5439d83b22b8ac9772e97b7d3c48**, blob **4cb26cd7bea7f347a131fbaec7e3eef371b4e4a9**, trigger **c81f0c9defd3bb207f57eb8e995bcd3cdbe1bd73**, run **48135266305**, job **147721934412**, artifact **16200792504** (1863080 bytes, SHA256 **7a1518a9a771f93f83acdcf3f1083a8a86f10bc4898f5bf6b7f376c2fcc0dcdf**). Screened-ring commit **14b0e3f316b0e91cccc0ef3f12cee7bbcfcf4341**, blob **4f9a9756ec5f40559e6e0d6fc94550abd1929630**, trigger **9e5bd1324e7dd938414d5fd7736e047dab1d5fdc**, run **48135868259**, job **147724057636**, artifact **16201337234** (288072 bytes, SHA256 **e6cb9a531a97a43372b8c62b51cf5db9c8c890c514c438f356f70a7a769a0efe**).


## The full exponential at the fixed equator

The cap, screened joining annulus, and exact product waist have identical position and two boundary jets at their two joins. Measuring a geodesic only to the cap rim misses the subsequent angular separation of geodesics reaching the equator. For a longitudinal coordinate $t$ increasing toward the equator and longitude $u$, put $E=|F_u|^2$, $B=F_u\cdot F_t$, $C=|F_t|^2$ and $p=\langle T,F_u\rangle$, where $T$ has intrinsic unit length. On an outward geodesic,

$$
 \dot t=\sqrt{(E-p^2)/(EC-B^2)},\qquad \dot u=(p-B\dot t)/E,\qquad
 \dot p=\tfrac12(\partial_uG)_{ij}\dot q^i\dot q^j .
$$

On the true waist these simplify to $\dot t=\sqrt{1-(p/R)^2}$, $\dot u=p/R^2$ and $\dot p=0$. The physical Jacobi radius solves $\ddot j+K_Fj=0$. The independent endpoint identities are $L'(\omega)=p\beta'(\omega)$ and $j_{\rm eq}=\sqrt{R^2-p^2}\,\beta'(\omega)$ for an oriented polar ray whose equatorial exit longitude is $\beta$.

| Same physical sphere, through the complete equator | 96 angles | 192 angles |
|---|---:|---:|
| Minimum and maximum length, target 7.13849650 | 6.977735 to 7.195224 | 6.976816 to 7.195224 |
| Equatorial longitude error after removing one constant phase | .157042 | .157440 |
| Maximum tangential component $|p|/R$ | .206517 | .206517 |
| Minimum and maximum $j_{\rm eq}$ | 1.899584 to 5.928780 | 1.877729 to 5.928780 |
| Maximum $|2\log(j_{\rm eq}/R)|$ | 1.359073 | 1.359073 |
| Maximum endpoint first-variation discrepancy | .009522 | .003683 |
| Maximum endpoint Jacobi flux discrepancy | .147424 | .034948 |

All 192 traced rays reach the equator and have positive sampled Jacobi radius. The continuous annulus formula was independently evaluated against all six original world jets at five joining levels with maximum discrepancy $3.71\,10^{-10}$. These numerical comparisons do not certify the continuum between rays. The cap-only radial peak was .508361 for the same world. The full equatorial transverse error is larger, and it directly enters the next physical shape solve. Source **c9326172a2371ec1bb689df2eac8c25c92a81128**, blob **8cc337ed577d7b321205e0596b2e063d6062296f**, trigger **7af7e3aaf47853d2fdde70a9285f6d41cb12da8e**, run **48136641262**, job **147726829027**, artifact **16201228434** (1455737 bytes, SHA256 **34fc93a97faf0dceaa61ca30b8ff0c19c8a02d0350fadabc6dcedd785caf0ac3**).

For a variation clamped to two jets at the cap rim write the geodesic variation at fixed arclength as $aT+bS$, with $S$ rotated positively from $T$ in the oriented material surface. Outside the cap $a$ is constant and $b$ solves the homogeneous Jacobi equation. Its exact transfer through both remaining regions only requires the already computed $j$ and an integral. With subscript 0 at the cap exit,

$$
 H=j_0 b'_0-j'_0 b_0,\qquad
 b(\ell)=j(\ell)\left(b_0/j_0+H\int_{\ell_0}^{\ell}j^{-2}\,d\ell\right).
$$

Put $s=p/R$, $c=\sqrt{1-s^2}$. At the true flat equator the exit derivatives are $\delta L=-a+sb/c$, $\delta\beta=b/(Rc)$ and $\delta s=cb'$. In the product coordinates the longitude field is parallel, so changing the arclength of exit contributes no first-order change to $s$. Differentiating the independent endpoint flux gives $\delta\log j_{\rm eq}=\partial_\omega(\delta\beta)/\beta'-s\,\delta s/c^2$. On common interior arclength levels in the unchanged annulus or cylinder the logarithmic derivative instead is $(b_\omega+a j')/j$. The first new physical solve testing all these responses has source blob **1f81d8626330adf203c9482a046544fb43b2f34f**, trigger **c70daf171f8408c7b64420f006cc7b84071e49d5**, run **48138050833**.


## A change to the entire physical sphere using the full equatorial response

At the recovered parent all six angular and radial sensitivities were checked by two independently re-traced complete physical exponentials. The observed versus predicted derivative RMS values were 8.117155 versus 8.117339 for the equatorial log Jacobi radius, .372858 versus .372889 for the exit longitude, .330840 versus .330911 for obliquity, and .022165 versus .022166 for normalized exit length. Comparing the derivative point by point gave RMS differences .119587, .000379, .000385 and .0000174, respectively. Thus the coarsest derivative agreement is in the angular derivative contributing to endpoint $j$.

The accepted physical step changed the pole cap while preserving both seams, the exact circular seat and the reflected cap. All 192 new physical geodesics traversed both interfaces. These are reevaluated finite results on the new world.

| Measured quantity | Parent | Accepted world |
|---|---:|---:|
| Complete equatorial objective | .784100 | .701565 |
| Equatorial transverse log peak | 1.359073 | 1.262579 |
| Intrinsic cap transverse log peak | .508361 | .461820 |
| Equatorial phase peak | .157440 | .132673 |
| Equatorial obliquity peak | .206517 | .192226 |
| Maximum sampled cap principal curvature magnitude | 1.369104 | 1.314643 |
| Twice maximal Euclidean position radius | 9.435947 | 9.455072 |

The endpoint lengths range from 7.011989 to 7.213652 against target 7.138496. On the original cap parameterization the Gram range widened to [.735097,1.406629]. In the physical polar coordinate system the large interior and endpoint errors remain. Neither representation gives the requested common metric. The cap still exceeds the focal budget $1/.955$. The full source and signed checks are in run **48138050833**, job **147731789829**, artifact **16201304532** (2904102 bytes, SHA256 **f24e8d8ae5ec9fec8ca746d72fc6d75b3b6e2ec8c7d3a5fba7c24993be5bda77**), including the actual complete cap coefficients, cap rays and the continued annular and equatorial states.


The full physical bank on this changed cap subsequently gave $N\cdot A(X-.955N)=-.1009392679$ near polar radius .276565 and angle 5.829127 for the previous *fixed* diagonal matrix. The cap curvature maximum 1.31464262 occurs near polar radius .716538 and angle 1.299282. All trial shapes in the next finite cone were screened before another ray solve, and zero additional physical steps were accepted. This negative value withdraws transfer of the previous diagonal certificate to the changed cap; it does not exclude a different matrix or prove a new tube radius. Source **7a9a993c7e452441f408ca43b227ce98eb64b24f**, trigger **9da3f967020566b4e7d57a3e5ff66d779f76f6e4**, run **48140461858**, job **147740344606**, artifact **16202713963** (581 bytes, SHA256 **f31146123067af9fb185d966c48a7536e9dd2816f52682611706990c17885208**).


## A registered polar chart that preserves the whole material seat

Assume the true polar exponential provides a regular chart up to the equator. Write $\omega$ for its launch parameter, $\theta_0(\omega)$ for the actual orthonormal tangent angle at the pole, $L_e$, $\beta$ for its exit length and longitude, $i=p/R$, and $c=\sqrt{1-i^2}>0$. In the true flat product collar a point a distance $y$ from the equator on the same ray has
$$
 \ell=L_e-y/c,\qquad u=\beta-yi/(Rc).
$$
Let $x\in[0,L_*]$ denote target meridian length, $y=L_*-x$ and $\varphi$ the mean of $\beta-\theta_0$. Choose smooth cutoffs $\chi_L,\chi_u$ vanishing on an open polar neighborhood and equal to one throughout the closed product waist with two matching jets at entry. Define
$$
 \begin{split}
 \ell&=x+\chi_L(x)(L_e-y/c-x),\\
 b&=\theta_0+\varphi+\chi_u(x)(\beta-\theta_0-\varphi-yi/(Rc)).
 \end{split}
$$
The registered material longitude is $\alpha=b(x,\omega)$. If $\ell_x>0$ at fixed $\omega$ and $b_\omega>0$ at fixed $x$, inversion of the degree-one circle map gives the new chart. The determinant of $(x,\alpha)\mapsto(\ell,\omega)$ is $\ell_x/b_\omega$. In the collar the two displayed equalities reproduce its literal world position at the material label $(y,\alpha)$. This allows smooth mirror doubling of the chart through the equator when the polar flow and the matching functions have the required regularity. A finite ray or vertex check does not certify those regularity and injectivity assumptions.

Let $j$ denote the transverse Jacobi radius for the actual launch label, so a nonorthonormal launch parameter contributes the factor $\theta_0'$. At fixed $x,\omega$, the four quantities
$$
 P=\ell_x-\ell_\omega b_x/b_\omega,\quad
 U=\ell_\omega/(Jb_\omega),\quad V=-j b_x/b_\omega,\quad Q=j/(Jb_\omega)
$$
give the full relative Gram matrix with entries $P^2+V^2,\ PU+VQ,\ U^2+Q^2$ for the fixed target $dx^2+J(x)^2d\alpha^2$. Thus meridian–longitude shear is included. Near the pole the actual Cartesian metric was $69.81189524I$ to rounding on the present input.

On the unchanged third physical cap and its matching annulus, all 108 tested pairs of quintic cutoff locations passed the sampled rank tests. The best fixed-target pair began at $x=4.013754$ for length and $x=3.596544$ for longitude. Using 1031 base meridian levels with additional joining levels and 192 actual rays gave $\min\ell_x>.88398$, $\min b_\omega>.62995$, full Gram eigenvalues in $[.6915624,1.4622256]$ and maximum absolute log eigenvalue $.37995961$ (area-weighted RMS $.172387$). The independently integrated Jacobi radius still leaves numerical log error $.016832$ on the exactly flat collar. This residual measures tracing and angular differentiation error on the bank. The complete open-seat registration is an analytical identity of the exact flow. The free arithmetic mean of the three angular tensor entries was also evaluated; it did not improve the fixed-target maximum on this bank.

A new linear-program search evaluated 3,796,992 upper-hemisphere stations on the same world, including both boundary circles, the entire joining annulus and the altered cap. Reflection in the equator gives the lower hemisphere. It gives $N\cdot[A(X-.955N)+b]>.1378284$ on those stations, with diagonal entries $(.18124354,.22895886,2.58979760)$, a fitted $xz$ entry of absolute value below $8\,10^{-12}$ and $|b|<6\,10^{-9}$. This repairs the old fixed-matrix support loss without changing the physical cap. The sampled focal excess remains $1.314643-1/.955$.

Source **ab9d77f7357c567614f99f858a15ab63c8fdcc56**, blob **7ecdf15f900ed5b56101cd335333727798f5b7fd**, trigger **dc0da48b806ae7f5fab640d343cb6e3499b86586**, run **48142275795**, job **147746864577**, artifact **16208460307** (43012 bytes, SHA256 **825ce9b1eb3480220acdd2f061bd63c33791184de72d944ae400ebc2711174b5**).


## Four physical steps against the registered metric and the full-cap focal error

The physical shape solve used 525 Cartesian coefficients and all three registered Gram components. Each accepted candidate reduced the peak and RMS log eigenvalue on the 192-ray bank and reduced the actual maximum principal-curvature magnitude on the full cap bank. The fixed target, both material cutoff locations, the entire joining annulus and the open cylindrical seat were preserved. The four accepted peak log errors were $.358019485$, $.342932545$, $.327161117$ and $.320302416$, starting at $.379959600$. The final RMS was $.151192050$, with relative eigenvalues $[.73675394,1.37754430]$. The sampled curvature magnitudes successively reached $1.28613514$, $1.25706160$, $1.23645815$ and $1.19672001$, starting at $1.314643$. Twice the largest sampled distance to the origin was $9.52643347$. The sampled positive-flow support was $.13798695$ on the final cap. The remaining focal excess is positive even at this stage.

A random signed physical displacement gave observed RMS derivatives $(.1219885,.2392993,.7294823)$ for the three registered tensor components, with corresponding RMS discrepancy $(.0005102,.0031411,.0153239)$. The independent 320-ray, 1152 radial-step, 384 joining-step evaluation gave peak $.320907513$, RMS $.151195180$, relative eigenvalues $[.73685582,1.37837809]$ and minimum registration derivatives $.9046813$ and $.5041079$. Its computed flat-waist log error was $.01102818$. In the original unregistered physical coordinates, the sampled terminal eigenvalues were $[.40784384,2.03450519]$. Only the registered numbers above are estimates against the fixed seated target.

Source **6e0c15f52cbbd07f157fa92340ea858549546d60**, blob **0f150243b0c0da473affcc6264faaf1c72ad9f49**, derivative blob **6019b94cf1191df74684950e8c018371a31ba763**, trigger **0cb9b866a1c51075fe3b5e835bad78b85f394ad4**, run **48143765544**, job **147752087230**, outer science time **666.803034674 s**, artifact **16206329133** (2905843 bytes, SHA256 **f7c2947e8aff0eac2cc20c7ebe4a57cf9e6672c711ce912986ba790913dc2d7f**). The complete final world coefficients and traced rays are the parent for the [relative area registration](R940-the-actual-polar-Jacobi-area-and-the-literal-product-seat-have-a-complete-relative-area-registration.md) and two independent material functions.

## Three coupled physical and material steps after the first registration

Starting from exactly artifact 16206329133, four coordinate updates with two independent smooth full-soft-disk functions reduced the same fixed-target log peak $.3203024$ to $.2213194$. They changed no world positions. Three following genuinely coupled world steps produced $.2090896$, $.2046016$ and $.1942325$; their world-coefficient displacement norms were $.042973$, $.078042$ and $.073003$. The independently refined 320-ray check gave peak $.194197673$, RMS $.111268583$, spectrum $[.82610588,1.21433630]$, and minimum length and longitude derivatives $.9270893$, $.4012363$. Its numerical flat-waist error was $.0104491$. The last world sample had curvature magnitude $1.13177657$, twice maximum distance to the origin $9.48916235$, and fixed positive-flow support $.13867114$. Its three world steps started at curvature $1.19672001$. Continuous focal admissibility and the common tensor remain open. A pure material signed differential comparison on all three components had RMS discrepancy $1.26\,10^{-10}$.

The physical area measured from the initial world and separately from its polar Jacobi functions was $103.394280189$ and $103.392701888$. The target half-area was $101.858328469$. A direct cumulative mass transfer on the computed rays confirmed its determinant identity to $7\,10^{-16}$, but the reconstructed waist log error was $.129899$ on that ray approximation. The independent original-material parameterization and boundary traces provide a direct check of this discrepancy. Source **efd832529d74630c4f4f18dbfe450fe2507e2b9e**, blob **19b46b97cbac00f4325f6df91c09958d14d794dd**, trigger **99baeb952f934cd6e232fa6b03fb0481409c901e**, run **48146624702**, job **147762240429**, artifact **16209827962** (15544993 bytes, SHA256 **79d5f3e4a45cae33d65b407d8dd7f5bd84b492c513e3203df791aafc667f570f**).


The [finite-angular collar obstruction](R940-the-finite-angular-joining-annulus-of-the-polar-cap-cannot-extend-the-literal-waist-circle-action.md) rules out a seated exact radial metric with this physical annulus fixed, for every choice of the distant caps. The retained fields can supply initial data for a physically changed joining region.
