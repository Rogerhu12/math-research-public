# R2609. Exact meridian speed by a pointwise horizontal image change and an arclength diffeomorphism

On the actual all-time R2151 sphere the remaining image-certification problem for exact meridional speed can be reduced to one scalar function of longitude. The pointwise image change below has world displacement $<3.06\,10^{-5}$, and its subsequent material registration moves each point by $<1.29\,10^{-7}$ along that same image. The final position fixes the initial map and realizes the full fixed meridional Gram everywhere. Its image, principal curvatures and reach are exactly those of the pointwise deformation before registration. This differs from the integrated tangent images of R2589/R2601. There are also actual transverse trial fields that preserve the entire meridian Gram to first order and lift to finite, exactly meridian-normalized positions.

Let $Z=A_tF_t$ be the polar alignment of R2160, $p=Z_\perp$, $h=|p|$, $a=.01$, and define the smooth ambient horizontal field
$$
 W(Z)=w(h)p,\qquad w(h)=\sqrt{h^2+a^2}-a .
$$
The material upper meridians join one pole to the waist. Write $s$ for any regular oriented parameter along one such meridian, $U=Z_s$, $T=U/|U|$, $dl=|U|ds$, and let $L,L_0$ be its current and initial lengths. R2589 gives $L<8.65$, $|dl_0/dl-1|<\eta=7.41\,10^{-9}$ and $h_{\rm waist}>.44555$ uniformly. The R2249 weighted radius bound and alignment imply $h<1.990$. On the meridian at longitude $q$, consider the actual image
$$
 X_\sigma=Z+\sigma(q) W(Z).
$$
The spatial matrix $A=DW$ is symmetric and positive semidefinite. It has eigenvalues $0,w,w+hw'$, and $\|A\|\le2h<3.98$. Furthermore $\|D^2W[v,v]\|\le3|w'|+h|w''|<3.39$ for $|v|=1$, since $hw''\le2/(3\sqrt3)$. The latter bound holds at the axis by continuity.

**One scalar with a uniformly positive derivative.** At a fixed longitude, $\mathcal L(\sigma)=\int|(I+\sigma A)U|ds$. Its derivative at zero is $\int T^\top A T\,dl$. Decomposing horizontally into radial and azimuthal components and then using total variation gives
$$
 \int T^\top A T\,dl
 \ge\frac1L\left(\int_0^{h_{\rm waist}}\sqrt{w(h)+hw'(h)}\,dh\right)^2
 >\frac{.270^2}{L}.
$$
Indeed $w+hw'\ge2(h-a)$ for $h\ge a$, using $\sqrt{h^2+a^2}\le h+a$. The radial primitive argument works without monotonicity of $h$ along the material curve. More generally, for $|\sigma|\le8\,10^{-6}$,
$$
 \mathcal L'(\sigma)=
 \int\frac{U^\top A U+\sigma|AU|^2}{|(I+\sigma A)U|}\,ds
 \ge \frac{1-3.98|\sigma|}{1+3.98|\sigma|}\frac{.270^2}{L}.
$$
Here $A^2\le3.98 A$. Since $|L_0-L|\le\eta L$, the strictly increasing length has a unique root $\mathcal L(\sigma)=L_0$ in this interval and $|\sigma|<7.7\,10^{-6}$. The implicit equation gives $\sigma$, its first two longitude derivatives and their continuity in $t$. Both original vertical reflections preserve $\sigma$, and $\sigma=0$ at clock zero. The position change of $X_\sigma$ from $Z$ is bounded by $7.7\,10^{-6}(1.990)^2<3.06\,10^{-5}$.

**The material registration and its cost.** On each upper meridian match the accumulated $X_\sigma$ arclength from the pole to the corresponding initial arclength. Strictly positive radial speeds and equality of the total lengths give a unique increasing onto reparameterization. Use the same registration on the reflected lower half. Since $A\ge0$, the change $dl_\sigma-dl$ has a constant sign along the entire meridian at each longitude. Its integral in absolute value is exactly $|L_0-L|$. Thus every partial arclength mismatch with $dl_0$ is at most $2\eta L<1.29\,10^{-7}$. This bounds the world displacement of the matching point by the same number. The complete changed sphere differs from $F_t$ by $<3.08\,10^{-5}$ including polar alignment. R2194/R2249 leave both quotient displacement witnesses strict.

The map is smooth in longitude off the poles with two continuous spatial derivatives under the integrals. At ordinary native seams the physical first jets and their two tangential longitude derivatives have matching traces in the native transition, and the second radial jets obey its chain rule. Using arclength as the local transverse parameter gives the same two image jets on both sides, including when the inverse image crosses a native seam. At a pole $p=O(r)$ with the same differentiated angular bounds, and $W=O(r^3)$ with first and second Cartesian derivatives $O(r^2),O(r)$. Multiplication by the angular $C^2$ function $\sigma$ preserves these bounds. The aligned and target radial metrics already agree through order one there by R2589, so the inverse radial coordinate differs from the identity by $O(r^3)$, with the same order after up to two angular derivatives, $O(r^2)$ after one radial derivative and $O(r)$ after two. Thus the registration extends with identity polar two-jet. At the waist the speeds are even in signed transverse coordinate. With total lengths matched at the waist this gives an odd local reparameterization across it. These arguments give strong continuity in spatial $C^2$ for the entire compact movie. The material reparameterization is a diffeomorphism independently of transverse image rank.

**A reach test involving only the pre-registration image.** For clarity, measure the following derivatives in the actual induced metric of $Z$ and operator norms on its unit tangents. It suffices that the two finite, pole-regular quantities
$$
 \sup |W|\,|\nabla\sigma|\le2.5\,10^{-5},\qquad
 \sup\bigl(|W|\,\|\nabla^2\sigma\|+2\|DW\|\,|\nabla\sigma|\bigr)\le2.5\,10^{-4}.
$$
These weighted expressions extend by zero at a pole. The product rule, $\|\nabla^2 Z\|<3.023$ (R2245 and the near-identity constant polar alignment), and the two ambient bounds above give $\|d(\sigma W)\|<5.6\,10^{-5}$ and $\|\nabla^2(\sigma W)\|<.00038$. Thus the new curvature is below $(3.023+.00038)/(1-.000056)^2<3.02373$ and the tangent plane changes by less than $.00006$ in normal norm. The aligned initial tube and its weighted support surplus at radius $.3308$ follow from R2249 with the polar affine perturbation. The change of radius to $.3307$, both new position and plane errors, and both polar affine errors together consume less than $.001$ of the original support surplus $.11476$, by the R2155/R2249 support estimate. Since $.3307(3.02373)<1$, the same offset argument gives reach at least $.3307>.1D_0$ by R2194. These two weighted derivative inequalities have not been certified over the whole movie. Their inputs come directly from $L(\sigma,q)=L_0(q)$ by one and two longitude differentiations. They require no differentiation of an inverse radial map for image certification.

**Joint controls for the two remaining metric entries.** At a meridionally registered base image write $T=X_s/|X_s|$ from pole to waist. Let $B$ be an equivariant true image displacement, vanishing near the poles for simplicity and respecting waist reflection. Take any smooth compensating field $W$ with $\int T\cdot W_s\,ds>0$, for instance the very field $W(Z)$ occurring in $X_\sigma=Z+\sigma W(Z)$, carried along by the base registration. With $b=(\int T\cdot B_s ds)/(\int T\cdot W_s ds)$ put $C=B-bW$. Adding a small image field $vB$ and solving again for the compensating coefficient is possible by the scalar implicit theorem. The derivative of the closed-length image is $C$. Differentiation of its true arclength registration gives the physical position derivative
$$
 \mathcal P B=C-T\int_{\rm pole}^{s}T\cdot C_u\,du .
$$
The integral vanishes at both ends, and $T\cdot(\mathcal PB)_s=0$ on the entire meridian. An arbitrary even scalar of longitude can multiply this mode, with the same conclusion. The mixed and angular variations are evaluated from this single three-dimensional field by the ordinary differential of the Gram. The formula permits a joint fit followed by a genuine nonlinear length solve and registration, with all radial speeds still exact. Achieving the required full fixed metric and range of the remaining two changes remains open.

[R2589 all-time polar alignment and meridian bounds](R2589-exact-fixed-metric-speed-on-every-complete-physical-meridian.md) · [R2249 physical image and tube bounds](R2249-a-uniform-spatial-C2-neighborhood-with-the-full-fine-sphere-tube.md) · [fixed R2151 whole-time Gram source](https://github.com/Rogerhu12/math-research-public/actions/runs/48908561029).
