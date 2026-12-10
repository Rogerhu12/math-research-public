# R1646. A narrow speed and area enclosure for the common conformal motion

Take the exact closed family of [R1640](R1640-one-marked-conformal-class-for-the-whole-broad-torus-motion.md), before its final change to harmonic coordinates. The multiplier on the original curve of centers is $1+u(h)$, and the scale for equal total area is $\lambda(h)$. Over the entire continuous stroke,
$$
             .1h-.006<u(h)<.1h+.0045,\qquad
             \lambda(h)>.9979.                                   \tag{1}
$$
The scale estimate in fact holds if one uses any speed in this closed interval at that time. Thus a two-sided physical reach calculation can use these small coupled regions. For instance it suffices to verify unscaled reach $.29814$ at all such parameters since $.9979(.29814)>.29751>.1D_0$. The initial image and its diameter are unchanged. The present proof supplies the parameter bounds. The normal injectivity test is separate.

Write $u_-,u_+$ for the two affine endpoints. They lie in R1640's original crossing interval. Denote the original minimum angular energy by $E_*$ and the energy of a test one-form by $\mathcal D$. For each closed time interval of length $1/128$ there are two **fixed** integral-period representatives $\alpha$ of $dx$ and $\beta$ of $dy$. The [directed integral estimates](../notes/2026-12-10-r1646-integrated-spatial-affine-enclosures.md) give
$$
 \mathcal D_{h,u_+}(\alpha)<.273111,\qquad
 \mathcal D_{h,u_-}(\beta)<3.65801,\qquad
 A_{h,u_+}<24.96701.
$$
Here $A$ denotes full surface area before the final scale. Independent initial tests $\alpha_*,\beta_*$ satisfy
$$
 \mathcal D_{0,0}(\alpha_*)<.273257,\quad
 \mathcal D_{0,0}(\beta_*)<3.66104,\quad A_{0,0}>24.86798.
$$

As in R1632, unit wedge integral pairs either meridian test with every angular test. Consequently
$$
 E(h,u_+)<.273111<1/3.66104<E_*<.273257<1/3.65801<E(h,u_-).
$$
The unique crossing of R1640 lies between the two new walls. This argument requires no numerical approximation of the actual minimizer.

For the same fixed $h$, write the area element as $|V|p$ in the notation of R1640. The first factor is unchanged, $p$ is convex in $u$, and the verified lower wall of R1640 has $p_u>0$ throughout the surface. Hence area is increasing across the entire new interval and
$$
 \lambda(h)^2=\frac{A_{0,0}}{A_{h,u(h)}}>\frac{24.86798}{24.96701}>.9979^2 .
$$

There is also a stronger displacement consequence. The terminal center change is positive. The two original labels and harmonic translation of R1640 give final diameter $>2(.9979)(1.726075)>3.4448$ and material displacement $>.9979(1.726075)-.318492>1.4039$. With $D_0<2.974995$ the respective Hausdorff and material bounds modulo all Euclidean motions exceed $.0789D_0$ and $.4718D_0$. The uniform scalar error left by this conformal construction is a separate issue.
