# R2180. Exact whole-waist and polar metrics on the embedded angular-normalized sphere

**Proved.** The R2164 construction has a variant on the same initial sphere, with the same two displacement lower bounds, which remains a spatial-$C^2$ movie of embeddings and satisfies all three Gram equations on the complete waist and at both poles for every time. Its angular Gram entry is still exact throughout the sphere. For every tolerance $\delta>0$ a fixed neighborhood of the waist and poles has full relative Gram discrepancy below $\delta$ for all times. This uses compactness without specifying the sizes of those neighborhoods.

Use the meridian coordinate $x$ signed across the waist and keep the original longitude $q$. The equatorial reflection of R2151 sends $x$ to $-x$ and multiplies the third Cartesian coordinate by $-1$. Thus its waist position and angular velocity are horizontal, while its transverse velocity is vertical and nonzero. The same statements hold for the target $g_*=F_0^*e$, in particular $g_{*xq}(0,q)=0$.

Let $P=A_tF_t$ be the polar-aligned map and apply the R2164 scalar perimeter balance and based circle inverse to its waist. Denote their values there by $s_0(t)$ and $\psi_0(t,\cdot)$. For raw waist longitude $z$ prescribe the positive factor
$$
 B_t(z)=
 \frac{\sqrt{g_{*xx}(0,\psi_0(t,\cdot)^{-1}(z))}}
      {|\exp(s_0(t)W)P_x(0,z)|}.
$$
Choose a signed-meridian collar of radius $a$ strictly inside the first native shoulder cell on each side of the waist and disjoint from the R2118 terminal outer-shoulder witness. Inside it define a meridian material diffeomorphism $(x,z)\mapsto(\chi_t(x,z),z)$ as the unit-time flow of
$$
 x\,\eta(x)\log B_t(z)\,\partial_x,
$$
where $\eta(x)=\eta_0(x/a)$ is a smooth even cutoff equal to one near $x=0$ and zero off the collar. This flow exists globally, is a diffeomorphism for every value of the finite positive factor and has $\chi_t(0,z)=0$, $\partial_x\chi_t(0,z)=B_t(z)$. It respects the equatorial and longitude mirrors. At $t=0$ the factor is one and the diffeomorphism is the identity.

Apply R2164 anew to $H_t(x,z)=P(x',z)$ with $x'=\chi_t(x,z)$. The waist positions and angular derivatives are unchanged at this stage, so its scalar balance and based inverse on the waist are still precisely $s_0,\psi_0$. Both $s_t(x)$ and $\psi_t(x,z)$ are even across the waist; this follows from equivariance of $H_t$ and uniqueness of both scalar normalizations. Their first meridian derivatives vanish there. Hence after setting $S=e^{sW}H$ and $Y(x,q)=S(x,\psi_t(x,q))$, one obtains
$$
 Y_x(0,q)=e^{s_0W}P_x(0,\psi_0(q))B_t(\psi_0(q)).
$$
It is vertical with squared norm $g_{*xx}(0,q)$. The angular derivative is horizontal with squared norm $g_{*qq}(0,q)$, proving all three identities. The original equatorial and outer-shoulder displacement witnesses are unchanged from R2164, and the polar construction is identical on neighborhoods of both poles. Orbit projection remains a diffeomorphism to the orbit sphere; hence the physical maps are embedded, with $Y_0=F_0$. The collar can be chosen to retain the whole reach equivalence of R2176. In the scaled coordinate $x/a$ the flow equation is independent of $a$. Smoothness of its compact family of flows gives $|\chi-x|+|\partial_q\chi|=O(a)$ uniformly in time and longitude. Thus $H_q=P_q(\chi,q)+P_x(\chi,q)\chi_q$ converges uniformly to $P_q$ on the collar as $a\to0$. The original angular speed has a positive uniform lower bound there. The logarithms of the perimeters at the R2164 heights differ by $O(a)$, and the monotone slope $\partial_s\log L\ge .12$ makes the compensating heights differ by $O(a)$. Off the collar they are identical. In particular one may fix $a$ so that $\|s\|_\infty<4\,10^{-5}$, and the reach gate for this exact-waist embedded movie is equivalent to the single physical curvature bound in R2176.

Finally the relative spectral discrepancy is continuous on the compact product of material sphere and time interval, using regular coordinates at both poles. It vanishes on the product of the waist and poles with that whole time interval. Uniform continuity yields the stated fixed neighborhoods. Their complements are compact interior annuli on which longitude is a regular variable and the two-field equations in R2168 apply. This does not bound the discrepancy on those complementary annuli. [Embedded flow normalization](R2164-embedded-angular-isometry-on-the-entire-physical-sphere-by-a-weighted-flow.md) · [Two-field coordinates](R2168-two-scalar-fields-parametrize-nearby-embedded-movies-with-the-prescribed-angular-gram-entry.md) · [Reach transfer](R2176-the-full-reach-gate-for-the-embedded-angular-solution-reduces-to-its-principal-curvatures.md)
