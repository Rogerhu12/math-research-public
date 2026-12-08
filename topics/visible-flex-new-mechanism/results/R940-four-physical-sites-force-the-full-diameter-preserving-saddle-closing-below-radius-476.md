# Four physical sites force the diameter-preserving saddle closing below radius .476

**Proved.** For the original maximal visible core $\Omega$, set $R=.49$, $s=.482$, $L=R+s=.972$, $\Gamma=\{d_\Omega\ge L\}$ and $C=\{d_\Gamma\ge s\}$. This is the proposed closing $(\Omega+\overline B_L)\ominus\overline B_s$, with its previous closed-set endpoint convention. Its initial diameter is exactly $4.82$, and the reach of its boundary is **strictly below $.476$**. The proof uses two actual points of $\Omega$ and two actual exterior hard centers. All remaining core and hard constraints can be left in place.

## One point belongs to the actual closing

Let $A$ be the true inward center of the receiving fillet at its left azimuth. At $h=-.710$ use the genuine two-contact point $P$ of the [whole physical saddle-corner curve](R940-a-whole-contact-curve-meets-the-true-moving-saddle-corner-and-the-rounded-receiver-with-every-radial-segment-admissible.md). Both $A,P$ belong to $\Omega$. At this same parameter let $b_1=A+.98n(\theta)$ be the exterior fillet center, and let $b_2$ be the exterior center of the material saddle corner $(.755,.05)$. By definition $d_\Omega(b_i)\ge .98$ for both $i$. In particular $\overline B(b_i,.008)\subset\Gamma$.

Put $\lambda=18/25$, $m=(1-\lambda)A+\lambda P$, $V=\lambda(1-\lambda)|P-A|^2$ and $k=\sqrt{L^2-V}$. Each point $z$ satisfies
$$
 \min(|z-A|^2,|z-P|^2)\le |z-m|^2+V .
$$
Hence $B(m,k)\subset\{d_\Omega<L\}$. Take $u=(b_1-m)/|b_1-m|$ and let $f$ be the normalized orthogonal projection of $b_2-m$ onto $u^\perp$. Define
$$
 w=\frac{u+(29/200)f}{|u+(29/200)f|},\qquad
 x=m+(k-s-10^{-5})w .
$$
The computed squared margin $L^2-[(|x-m|+s)^2+V]$ exceeds $.000017$. Thus the entire closed ball $\overline B(x,s)$ misses $\Gamma$ and $x\in C$, even with the strict interior margin. In physical coordinates $x$ lies within $4.0\cdot10^{-7}$ in each component of $(.341539,.005706,-.064442)$.

## A radius-.476 ball contained in the body cannot cover this point

For $\rho>0$, if $\overline B(q,\rho)\subset C$ then $d_\Gamma(q)\ge s+\rho$. This follows by taking the line from $q$ to a nearest point of $\Gamma$, using the definition $d_\Gamma\ge s$ throughout $\overline B(q,\rho)$. Because each $\overline B(b_i,.008)$ belongs to $\Gamma$, an inner ball of radius $\rho$ covering $x$ must satisfy
$$
 |q-x|\le\rho,\qquad |q-b_1|\ge R+\rho,\qquad |q-b_2|\ge R+\rho .
$$

To maximize $|q-b_2|$ subject to the first two conditions, one may take $|q-x|=\rho$. If $q$ were strictly inside this ball, displace it a small positive distance in a direction perpendicular to both $q-b_1$ and $q-b_2$; both squared distances increase. Set $d=|x-b_1|$, $e=(x-b_1)/d$, $z=x-b_2$, $t=z\cdot e$, $z_\perp=\sqrt{|z|^2-t^2}$ and
$$
 c=\frac{(R+\rho)^2-d^2-\rho^2}{2d\rho}.
$$
Writing $q=x+\rho v$ gives $v\cdot e\ge c$. The directed test gives $0<c<1$ and $t<c|z|$. The exact maximum squared distance to $b_2$ in this spherical cap is therefore
$$
 |z|^2+\rho^2+2\rho\,[tc+z_\perp\sqrt{1-c^2}].
$$
The upper bounds on the square root are as follows.

| Inner radius $\rho$ | Maximum distance from $q$ to $b_2$, strict upper bound | Required distance $R+\rho$ |
|---:|---:|---:|
| $.482$ | $.971524$ | $.972$ |
| $.480$ | $.969686$ | $.970$ |
| $.478$ | $.967837$ | $.968$ |
| $.477$ | $.966916$ | $.967$ |
| $.476$ | $.965995$ | $.966$ |

A compact regular-closed body with boundary reach at least $\rho$ is a union of its closed inner $\rho$-balls. For completeness, a point at distance at least $\rho$ from the exterior is itself an eligible center. A point at smaller distance has a unique nearest boundary point and lies on the inward normal segment. Extending that segment to distance $\rho$ gives an inner ball covering it; the endpoint follows by closedness. Boundary points follow by the same normal extension or by limits from the interior. The prior opening criterion establishes regular closure for this $C$. The point $x$ contradicts that necessary condition already at $\rho=.476$.

## Scope and reproduction

This rules out the [specific full closing of the maximal star](R940-real-toroidal-contact-wings-supply-new-interior-segments-for-the-full-diameter-preserving-saddle-closing.md). In fact, the same four-site obstruction to $\rho=s$ applies to any regular completion that contains the two entire inner $R$-balls at $A,P$ and excludes the two open exterior $R$-balls at $b_1,b_2$. Such a completion would be closed under $s$-closing by exterior rolling, forcing the same point $x$. Here $P$ is a free added core site. The two physical hard patches alone do not require retaining $P$. Their common metric and the motion equations remain available for another completion, with the new complete surface and its reach to be checked separately.

The four-site proof uses native run 47967645952, job 147145375109, trigger 5f14ba99f7755df53620542b8e7fffba3941e1e7 and 180-bit Arb output. The verifier has blob c19babd329ac551caf28c1f1b234fc7b0046d2b2 and imports the registered interval expression 8cecf92254887df41665e2cfcebf81885849207c. It reads the 834-interval receipt from artifact 16123997385, checking the membership of $h$ before using $P$. The 879-byte result archive 16126217213 has SHA-256 f2b568f91e52e7b0169af00a67534cd89cf48526fecb73694e0f6094ec9f945a. The preliminary spatial searches 47964901024 and 47965757929 returned no whole-space obstruction; they are independent of the four-site proof.
