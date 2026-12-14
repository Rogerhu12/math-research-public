# R3333. Independent axial factors on the left chord

Keep R3329 except for its dilation. Let $E_0=L(f),E_1=F(h)$ denote the unscaled endpoint maps, $X=(1-v)E_0+vE_1$ and $u=v(1-v)$. Apply the following diagonal map to the actual position $X$ on the entire sphere
$$
 X_i\longmapsto\sqrt{1+10^{-9} u a_i(v)}X_i,\qquad
 a_i(v)=(1-v)a_i^0+va_i^1,
$$
with $10^5 a^0=(459000,447887,414000)$, $10^5 a^1=(522000,510887,477000)$. The R2698 strain supremum on the chord falls below $1.40091301$ ppb, a strict drop above $.02251198$ ppb. The fixed reference and the R3329 endpoint and geometrical properties are retained.

**Signed test.** Put $G_i(Y)=dY_i\otimes dY_i$ and $G=\sum_i G_i$, $D=E_1-E_0$, $U=g'$. Price the cubic
$$
 B=10^9(G(X)-U)+u\sum_i((1-v)a_i^0 G_i(E_0)+v a_i^1 G_i(E_1)).
$$
All three slopes $a_i^1-a_i^0$ have the same value $b$. Subtracting the actual strain in ppb gives exactly
$$
 u^2\left[\sum_i a_i(v)G_i(D)+b(G(E_1)-G(E_0))\right].
$$
By R3301 the norm in $U$ is bounded by $(5.221\cdot10.5+1.051\cdot .53)10^{-9}/16<4\cdot10^{-9}$ ppb.

Use the R3329 verification over 1378 shoulder cells with the component Grams split before addition. In the controls of $3B$, replace $a_1 U$ and $a_2 U$ there by $\sum_i a_i^0 G_i(E_0)$ and $\sum_i a_i^1 G_i(E_1)$ respectively. This keeps the R3329 denominator and arithmetic reserve. [Check](https://github.com/Rogerhu12/math-research-public/actions/runs/49210688231) yielded 4611 visited intervals, margins above $.00000173$ on the cover and $r\le 1400913$. On the disk the actual price is at most $.08+(5.222-.07)^2/(4\cdot5.222)$ by the R3301 upper strain $.08(1-v)+.01v$ and positive addition $5.222u$, with negative magnitude below $.09$. Report SHA-256

    c9cdbe8a06558eeaa34b7ada65102aa427f16dc13256e2049f0dab98d3f5b1d5

**Lower bound for the preceding motion.** At the R3313 cell index 625 use radial argument $-.5390625$ in local coordinates, angle $1.383267175475877$ (both rounded to binary64), direction $(-1000000,-82690)$ and $v=472/1000$. The witness routine in the same run uses 640-bit ball arithmetic as in R3313. The signed Rayleigh quotient of the strain in ppb with sign $+1$ exceeds $1.42342499770$.

**Geometry.** For a linear map with least and greatest stretches $m,M$, reach is multiplied by at least $m^2/M$. In the tangent-distance quotient the numerator increases by at least $m^2$ while distance to the tangent plane increases by at most $M$. Here $2\min_i a_i(v)>\max_i a_i(v)$, giving $m^2\ge M$ even at the endpoints. The marked half-distance is on the first axis and the new speed cost is below $.124$ by R3301 since $|(u a_1)'|\le5.221+1.051/4$. The factors are one at both ends, and the maps depend continuously on time in spatial $C^2$.

**All positive steps.** Interpolate the three squared axial factors affinely from R3329's common squared dilation to the displayed new factors. At fraction $s$ each directional strain is exactly affine in $s$, so the true peak on the chord drops by more than $.02251198s$ ppb for each $0<s\le1$, compared to $s=0$. Indeed convexity alone gives the linear lower bound on the drop. For reach, write the squared factors as $1+b_i$ where $2\min b_i\ge\max b_i\ge0$ persists by interpolation. This gives $m^2\ge M$ again. For marked decrease, the derivative of the first squared factor is a convex combination, and the division by twice its square root costs at most $1/2$. The same $.124$ allowance suffices.
