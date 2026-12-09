# The frozen Γ20 rim has nonconstant intrinsic geodesic curvature and a fixed-clock relative metric floor

The same finite Fourier position and meridional jets occur at the join of the Γ20 shoulder and the positive disk through the sixtieth and sixty-eighth positions. An isometric circle action transitive on this rim is impossible for that frozen metric. Its registered metric also has ordinary relative tensor error strictly greater than $9.28085588059188\,10^{-12}$ against every angle-independent comparison tensor on the rim. The latter bound allows a first 1 ppm approximation.

Write $a=F_s$, $b=F_u$, $c=F_{uu}$ and $e=a-b(a\cdot b)/|b|^2$. The inward signed geodesic curvature of the spatial rim is its acceleration in the unit-speed parameter projected on $e/|e|$, or $c\cdot e/(|b|^2|e|)$. At the material angles $u=2\pi j/8192$ the true values belong to

| $j$ | Directed interval |
|---:|---|
| 1670 | $[-0.030128339573706482,-0.030128339573706475]$ |
| 1674 | $[-0.0301283390163691,-0.030128339016369094]$ |

Their difference is strictly greater than $5.57337379225776\,10^{-10}$. Every connected group of isometries mapping the rim to itself preserves the inward conormal and its intrinsic geodesic curvature. A transitive action would make this scalar constant. This argument allows arbitrary regular reparametrizations preserving the rim. There is no quantitative $C^0$ metric claim arising from these two curvature values.

Independently, take the same material tangent vector $v=2^{-30}(-13176464,301276379)$ at the registered angles $j=7677,4616$. Set $p=|dF_{7677}v|^2$ and $q=|dF_{4616}v|^2$. If $(1-\varepsilon)H\preceq G\preceq(1+\varepsilon)H$ holds at both angles for the same matrix $H$ in the current $(s,u)$ frame, then $\varepsilon\ge(q-p)/(q+p)$. The directed enclosure of this ratio is $[9.280855880591884,9.280855880591888]\,10^{-12}$. The argument uses no second derivatives. A change in the registered first jets requires fresh evaluation of this bound.

The numerical search chose the two sites and integer test vector. The verifier recomputed the quantities at those exact rational multiples of $\pi$ from every one of the 1025 original Fourier modes, converting every real and imaginary binary64 coefficient to its exact dyadic rational. All trigonometric values and final divisions used 224-bit Arb balls and the exported endpoints were checked against the original balls. The highest Fourier coefficient of $|F_u|^2$ at frequency 2048 is also a strictly negative exact rational in the receipt.

Original canonical world 48304160070. Source [exact rim verification](../scripts/r940_check_the_exact_registered_gram_and_intrinsic_geodesic_curvature_of_the_frozen_gamma20_cap_rim.py) at 7c16f963f4945bcadefc853377edba772891d099. Parameters [frozen-rim check](../params/check_the_saved_gamma20_rim_two_jet_as_one_frozen_circle_orbit_before_precision_continuation.json) at 1fa82ec2214466b283d969cb632cfa86517ecaf9. Run 48357852713, job 148495921687, artifact 16311107507, 617 bytes, SHA-256 a4936550db3cd265c5a237919f84c619cb297a2595f427a7cb62477188c39ad0.
