# Harmonic registration of the complete torus and a conformal movie with two material marks

**Proved for the entire family.** A smooth closed embedded torus movie has $D_0=3$, reach $>.362$ throughout, $\delta_{\rm mat}>.9984$ and $\delta_{\rm E}>0$. It has one marked conformal structure and exactly constant total area. One scalar conformal density still has to be matched at the same harmonic material coordinates. This is a different condition and a different movie from the [complete torus with a fixed material area form](R940-a-complete-area-registered-genus-one-motion-has-a-third-diameter-material-displacement-and-two-free-intrinsic-metric-components.md).

## A global registration condition

On a marked smooth Riemannian two-torus use closed harmonic one-forms $\omega_1,\omega_2$ with periods $(2\pi,0),(0,2\pi)$ on the fixed positive $u,v$ cycles. The primitive pair modulo $2\pi$, based at one fixed point, defines $H:T^2\to T^2$. A nonzero real harmonic one-form has no zeros here: in isothermal charts an isolated zero of its holomorphic differential has strictly negative index for the dual vector field, whereas the total index on the torus is zero. The harmonic space is spanned by any such $\omega$ and $*\omega$, so the two normalized forms are everywhere independent. The period map is therefore a local diffeomorphism of degree one and a global chart. The star acts on these forms by a constant matrix. In harmonic coordinates the metric is a positive scalar density times one constant positive matrix of determinant one. Equivalently its dual constant matrix is the period-average conductivity
$$
 C=(2\pi)^{-2}\int_T
 (\langle\omega_i,\omega_j\rangle_g)_{ij}\,dA_g .
$$
In these conventions $g=j_H C^{-1}$ in the $H$ chart. Multiplying a metric by a positive scalar function leaves its star and harmonic one-forms unchanged in dimension two. An orientation-preserving isometry in the identity marking class must carry each normalized form to its counterpart, by uniqueness in its cohomology class. Thus its material-coordinate expression between the two harmonic tori is a *single global translation*. Conversely equality of $C$ and of the translated density functions suffices for exact isometry. A continuously tracked re-registration beginning at the identity stays in this marking class.

This gives an obstruction for the preceding four-material-mark ansatz. If the two raw embeddings have the reflection $J(u,v)=(u,-v)$ as an isometry, then $J^*\omega_2=-\omega_2$. Hence the second harmonic coordinate is constant on each of the two fixed circles $v=0,\pi$. Its two constants differ by $\pi$: reflecting the oriented half-meridian and reversing it completes the full period. Four initial points on $v=0$ cannot therefore be sent by an identity-class isometry to two points on $v=0$ and two on $v=\pi$. This conclusion permits arbitrary smooth shape changes within the indicated source and target symmetry class. A bound for a finite nonzero metric error would require an additional quantitative argument. The area-registered fit ran as **47791489353 / 146534553043**. Four accepted whole-shape steps reduced the maximum held nine-time relative Gram error from 13.47713 to 12.05271. Its artifact is **16047400499**, 3,416,523 bytes, SHA-256 **4c34309a43af5f83abc35c93a2a5c60ea30ad45220fc4dc1b0584976e4be39cf**.

## A two-mark conformal movie on a nontight torus

Let $S$ be the actual smooth torus $X(u,v)=e_r(u)+a(u)(\cos v\,e_r(u)+\sin v\,e_z)$ with $a(u)=.5+.005(\cos4u-1)$. Its reach is at least $.365$, $D_0=3$, $\int K_+>4\pi+.00015$, and $|X|\le1.5$ by the cited entire normal-tube proof. Its harmonic chart $H$ sends $v=0,\pi$ to fixed second-coordinate circles a half period apart. The analogous $u\mapsto-u$ reflection makes the first harmonic coordinate constant on each $u=0,\pi$. Thus the normalized translation $(0,\pi)$ takes each of the two material points $(u,0)$ for $u=0,\pi$ to $(u,\pi)$.

For $0\le t\le1$ put $b=.001t$ and apply the following orientation-preserving conformal map of space:
$$
 T_b(x)=\frac{x-b e_x |x|^2}{d_b(x)},\qquad
 d_b(x)=1-2b x_1+b^2|x|^2 .
$$
This is inversion, translation by $-be_x$ and inversion, with its removable value at the origin understood. Its differential has all singular values $d_b^{-1}$. Normalize total area by
$$
 \sigma_b=\left(\frac1{\operatorname{area}S}\int_S d_b^{-2}\,dA\right)^{-1/2}.
$$
The complete material family in fixed canonical coordinates is
$$
 F_t(\eta)=\sigma_b T_b\!\left(X\!\left(H^{-1}(\eta+(0,\pi t))\right)\right).
$$
Everything is smooth in space and time. The period forms before applying the material translation are exactly those of $S$. Hence the metric of this family is $\lambda_t(\eta)C^{-1}$ with the *same* constant matrix $C$ and
$$
 \lambda_t(\eta)=\sigma_b^2 j_H(\eta+(0,\pi t))\,
 d_b\!\left(X(H^{-1}(\eta+(0,\pi t)))\right)^{-2}.
$$
Its integral in the fixed material chart is independent of $t$. Only the two positive $x$-axis and negative $x$-axis outer points are prescribed as material witnesses. Their initial distance is 3 and terminal distance $\sigma_{.001}/(1-.001^2/4)<1.00301$, because $\sigma_b\le(1+1.5 b)^2$. The arbitrary-orthogonal material lower bound follows by half the chord change.

Every source normal ball of radius $r<.365$ has center $c$ with $|c|\le1.5+r$. The Möbius pole stays outside all these closed balls; their images are balls with radius
$$
 r/[1-2b c_1+b^2(|c|^2-r^2)]\ge r/(1+b(1.5+r))^2 .
$$
They remain tangent and empty on their two sides. The uniform subsequent scale satisfies $\sigma_b\ge(1-1.5b)^2$. Letting $r$ increase to $.365$ proves the stated all-time reach.

## A strict volume difference on these very images

Let $\Omega$ be the bounded solid, and use brackets for area or volume averages. Before uniform scaling the area and volume ratios are $A(b)=\langle d_b^{-2}\rangle_S$ and $V(b)=\langle d_b^{-3}\rangle_\Omega$. Both are even analytic functions by reflection in $x_1$. Write their quadratic coefficients as
$$
 a_2=-2\langle |x|^2\rangle_S+12\langle x_1^2\rangle_S,\qquad
 v_2=-3\langle |x|^2\rangle_\Omega+24\langle x_1^2\rangle_\Omega .
$$
Integration in each meridian disk with volume element $\rho(1+\rho\cos v)\,d\rho\,dv\,du$ gives $\langle|x|^2\rangle_\Omega=1+m$ and $\langle x_1^2\rangle_\Omega=(1+3m/4)/2$, $m=\int a^4du/\int a^2du\ge.49^2$. Fourfold symmetry in $u$ justifies the horizontal factor one-half. Hence $v_2\ge 9+6(.49)^2>10.44$.

For surface area put $H_0=1+a\cos v$ and $w=\sqrt{H_0^2+(a')^2}$. The true density $aw$ differs from $aH_0$ by a factor between 1 and 1.0008. Under weight $aH_0$ the two moments are $1+2m_s$ and $(1+3m_s/2)/2$, where $m_s=\int a^3du/\int a\,du\in[.49^2,.5^2]$. Therefore
$$
 a_2\le -2(1+2(.49)^2)/1.0008+6(1+1.5(.5)^2)\,1.0008<5.31 .
$$
In particular $2v_2-3a_2>4.9$. To cover the literal terminal parameter, on the complex circle $|b|=1/8$ factor $d_b(x)$ into the two linear factors with coefficients $x_1\pm i\sqrt{|x|^2-x_1^2}$. Each has modulus at least $1-1.5/8$. Thus $|V(b)^2-A(b)^3|\le 2(1-1.5/8)^{-12}<25$. Its constant and odd coefficients vanish, so the absolute Taylor tail after the quadratic term is at most $25(8b)^4/[1-(8b)^2]$ for real $|b|<1/8$. At $b=.001$ this is below $.11\cdot10^{-6}$, while the quadratic term exceeds $4.9\cdot10^{-6}$. Consequently after the actual area normalization the bounded volume is strictly larger than at time zero. Congruent closed embedded torus images, including reflected images, have equal bounded volume. Compactness of admissible alignments for bounded Hausdorff discrepancy gives $\delta_{\rm E}>0$.

The proof preserves the conformal class and total area, the all-time tube, the material lower bound and the image change on this one closed motion. It does not establish equality of the scalar functions $\lambda_t$. The revised spatial search below allows the unparametrized initial and terminal shapes to change.

## Three complete harmonic refinements and five independently variable shapes

Run [47794371813](https://github.com/Rogerhu12/math-research-public/actions/runs/47794371813) finished the three periodic bilinear finite-element solves. The scalar corrector for each unit period solves $\operatorname{div}(B(e_i+\nabla h_i))=0$, $B=\sqrt{\det G}\,G^{-1}$, with the additive value fixed at the origin. The two normalized periods and the orientation remain the same. The inverse was evaluated in physical material coordinates on a separate $64\times64$ grid, at nine times. The discrepancy between the sampled determinant-normalized Gram and the constant conformal matrix decreased from $.002585$ to $.000625$ to $.000156$ on harmonic grids $24,48,96$. The terminal material density ratios are as follows.

| Harmonic grid | Minimum terminal/initial area density | Maximum terminal/initial area density | Peak relative metric error |
| --- | ---: | ---: | ---: |
| 24 | .1134963 | 8.846129 | 7.848837 |
| 48 | .1134838 | 8.847103 | 7.847761 |
| 96 | .1134799 | 8.847403 | 7.847567 |

The reference family's exact conformal and total-area properties coexist with a large material density change. The determinant-one modulus is essentially unchanged under refinement. The third raw numerical capacity matrix is diagonal up to $5\cdot10^{-20}$, with diagonal entries $.56954112,1.75590207$ and determinant $1.00005843$.

The joint experiment independently varied 33 smooth trigonometric shape coefficients at five physical times and two registered harmonic translations in the intermediate frames. The first and last translations preserve the two marked components' prescribed end positions. Odd meridional modes release the former horizontal mirror condition. Each evaluation recomputed both harmonic forms, absolute area scale, scalar density, capacity matrix and the true physical Gram of that shape. After nine accepted steps the objective moved from $1.104323$ to $.391534$. The independent nine-time assessment with $64\times64$ harmonic and physical material grids gave a peak relative metric error $3.69400$, a sampled curvature maximum $3.51644$, and a signed two-ball gap $-.003637$ already at radius $.307$. The actual two-marker chord bound was $1.050647$, more than $.32211$ of the initial enclosing diameter, with a numerical signed-volume difference $-.011749$. These fields fail both the target metric and normal radius. The calculations do not rule out other unrestricted endpoint shapes.

The reproducible [whole-metric source](../scripts/r940_solve_the_registered_conformal_density_and_period_matrix_of_an_entire_marked_torus_movie.py) is blob **0ab87e27e26cc1f9e37934dce57a7a8c8b6a3b60**. The [exact computation parameters](../computations/20261207-full-torus-canonical-harmonic-density-and-period-solve.json) were triggered at **ab5e53029ed8facd0d334044f4a6c3a31aaa7e95**. Artifact **16048866664**, 6153457 bytes, SHA-256 **e4c10691e8712652853e84a80afe12bfe8a062148b56ac0059e4674f91d5a7d0**, contains all three original raw/world-coordinate metrics, their harmonic markings, the joint coefficients, and the independently computed nine metrics and world positions.

## Free spatial centerline, free terminal world positions and the two intrinsic paths

A second full computation released the central space curve, the orientation of its transverse sections and the endpoint locations. Its two material marks began on the short-chord side. Their two final world positions were variables, and the active material inequality used the increase of their actual chord. Each of the three fitted physical states had 33 cross-section, 18 spatial centerline and four transverse perturbation coefficients. Intermediate and final canonical translations could change. Every accepted step tested the sampled physical curvature, enclosing initial diameter and signed normal ball separations.

Run [47797066264](https://github.com/Rogerhu12/math-research-public/actions/runs/47797066264) took ten accepted steps. The objective decreased from $.705072$ to $.443141$. Independent nine-time evaluation produced the sampled relative metric peak $4.979498$, curvature maximum $3.160547$, initial enclosing diameter $3.068993$ and material lower bound $.933748$. The signed two-sphere gap at radius $.316$ was at least $-3.34\cdot10^{-16}$ on that grid, and the numerical enclosed volume changed by $.008184$. The terminal sampled diameter was $3.085214$. These numbers show a thick-looking numerical movie with an adequate chord signal but large material strain. The [world source](../scripts/r940_test_registered_thick_torus_deformation_with_a_free_space_centerline_and_unprescribed_terminal_stations.py) at blob **2e9f5447cba8bdd145e79729e45395a9823451e2** and [configuration](../computations/20261207-free-spatial-core-conformal-torus-with-two-free-terminal-stations.json) reproduce all states. Artifact **16049097303**, 2329450 bytes, SHA-256 **fe031c9dc49ca419464c7ca1f7cc7102f9b578099aead27034820e5b95c918ff**, stores their positions, metrics, material preimages, actual end marks and harmonic matrices.

There is a separate essential path test for any proposed pair of labels at two *complete* endpoints. Write $d_i$ for its bare chord, $U_i$ for the length of any known joining material path in the actual surface at endpoint $i$, and $k=\sqrt{(1+\epsilon)/(1-\epsilon)}$. A common metric within $\epsilon$ requires both $d_1\le kU_0$ and $d_0\le kU_1$. In the original analytic half-period conformal family these already provide a strict failure at one ppm. The initial outer marks have $d_0=3$. The terminal inner marks are joined by the image of half of the original inner horizontal section, of length at most $\pi\sqrt{.51^2+.02^2}<1.604$ before the transformation. The terminal conformal length factor is at most $(1+.0015)^2/(1-.0015)^2$, giving $U_1<1.615$. Thus even those two marks on those two complete endpoint shapes cannot carry the common metric. This numerical value uses the genuine analytic section and does not transfer to the new free endpoints.

The independent path-only computation [47802445260](https://github.com/Rogerhu12/math-research-public/actions/runs/47802445260) kept the previously saved physical states. The first pair has an actual computed initial path of length 2.00344 and a terminal chord 2.83150. The original registration failed a two-end inequality by 1.29472 on the finer material grid. All 1024 tested harmonic translations failed some path inequality between the two endpoint shapes on that grid. This is a finite comparison on the two given bodies. The artifact is **16051292629**, 40834199 bytes, SHA-256 **9d6827bac2ccdcdb49a0d1d13f2feb628571695d0e5bd9a7b27e6debd17208d0**.
