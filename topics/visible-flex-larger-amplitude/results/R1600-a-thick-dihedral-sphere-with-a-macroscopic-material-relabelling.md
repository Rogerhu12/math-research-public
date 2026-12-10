# R1600. A thick dihedral sphere with a certified macroscopic material relabelling and an exact reflection-cell criterion

**Status: proved.** One specified closed embedded $C^2$ sphere $F$ has actual diameter $D_0<3.28$, maximum absolute principal curvature below $3.025$ and reach at least $.329>D_0/10$. Its actual first form $g$ admits a material quarter turn. The corresponding parameterized copies have full $E(3)$ material distance at least $.664>.20243D_0$. The entire intrinsic isometry group is finite. The positive-Gauss-curvature orientation condition of R1597 holds at every material point. The missing motion is a single continuous isometric segment starting from $F$ and ending at a state with the adjacent material reflection realized in space, with the required normal tube throughout. Such a segment would give the full macroscopic motion and a noncongruent image by reflection. The two known endpoint copies themselves have congruent images.

## The frozen immersion and metric

All decimals specifying the input are exact rationals. Let $t=\tanh x$ and write
$$
 P_4(y)=\sum_{i=0}^4 p_i {4\choose i}y^i(1-y)^{4-i},
 \qquad (p_0,p_1,p_2,p_3,p_4)=(1.4375,.546,.502,.565,1).
$$
Put $B=.5704$, $L=.2415$, $e=.332$, $f(0)=0$, $f'=t^3P_4(t^2)$ and use the auxiliary functions
$$
 P=Bf',\quad Q=P'/2-P^2,\quad h=e^{-2Bf},\quad
 G''+QG=0,\quad G(0)=1,\quad G'(0)=0 .
$$
Here $G$ denotes the scalar inverse radius. Define
$$
 r=1/G,\qquad z(0)=0,\quad z'=Lr^2,\qquad
 u=G'/G,\quad a=rh,\quad b=h(u+P/2)/L .
$$
With $q$ a $2\pi$-periodic material variable, write
$$
 X=(r\cos q,r\sin q,z),\qquad
 Y=(a\cos^3q,-a\sin^3q,b\cos 2q),\qquad F=X+eY .
$$
This definition fixes the whole physical input. The exact first variation of the metric at $X$ in direction $Y$ is zero. In the longitudinal row its coefficient is $r'a'+z'b'=0$, using $u'+u^2=-Q$ and $h'=-2Ph$. The mixed coefficient is $-(3r'a+ra'+4z'b)\sin(2q)/2=0$. The angular coefficient vanishes because the horizontal part of $Y_q$ is the real multiple $-3a\sin(2q)e^{iq}/2$ of the radius. Hence
$$
 g=F^*\mathrm{Eucl}=X^*\mathrm{Eucl}+e^2\,dY^{\mathsf T}dY .
$$
The forms are identified on the same material sphere. For the rotation $A$ through $\pi/2$ about the vertical axis, $X(x,q+\pi/2)=AX(x,q)$ and $Y(x,q+\pi/2)=-AY(x,q)$. Both the shift by $\pi/2$ and the reflection $\sigma_0(x,q)=(x,-q)$ preserve $g$. The latter has the actual spatial reflection in the horizontal $x_1$ axis in each horizontal plane. The half-turn about the vertical axis and the reflection in the equatorial plane are also realized in space. At every finite $x$ the positive metric $X^*\mathrm{Eucl}$ gives regularity of $F$.

The interval proof below gives $G>0$ through $x=16$ and $G'/G>.9999B$ on the remaining ray. The coefficients of the ODE are analytic in $v=e^{-2x}$ at $v=0$. The two Frobenius exponents are $\pm B/2$, with noninteger difference. Thus $G=A_+e^{Bx}(1+O(v))+A_-e^{-Bx}(1+O(v))$, with convergent analytic factors and $A_+>0$. Also $f=x+\mathrm{const}+O(v)$ with analytic remainder. In the ordinary polar variables $(r\cos q,r\sin q)$, the inverse radius variable $e^{-Bx}$ equals $A_+r(1+O(r^2))$ with differentiated expansions. Consequently
$$
 z=z_{\rm pole}-Lr^2/(2B)+O(r^4),\quad
 a=k r^3+O(r^5),\quad b=k' r^2+O(r^4).
$$
Derivatives of the remainders to order two reduce the order by at most the number of differentiations. This follows by the analytic two-variable expansions in $e^{-2Bx}$ and $v$ and $2/B>3$. The leading horizontal perturbations are cubic Cartesian monomials and the vertical perturbation is a quadratic harmonic polynomial. Both poles are regular $C^2$ points, with the lower one obtained by the equatorial reflection. In particular the domain with the two poles added is a genuine connected closed sphere.

## Bounds on the whole surface and both sides of its normal tube

Let $W(X)=(X_1,X_2,.12X_3)$, $n$ the outward unit normal, and $T=.329$. On the whole sphere the following inequalities hold:
$$
 2|F|<3.28,\qquad -3.025\, I<II<3.025\,I,\qquad
 W(F)\cdot n>T(n_1^2+n_2^2+.12n_3^2).
 \tag{1}
$$
Here $I=g$ in the quadratic-form inequality. The symmetry $(x,q)\mapsto(-x,q+\pi)$ gives central symmetry of the image, so $D_0=2\max|F|$.

For clarity, each signed offset $F_s=F+sn$, $|s|\le T$, is regular since $3.025T<1$. Its tangent orientation remains that of $F$. The last inequality in (1) gives $W(F_s)\cdot n>0$ at every offset. Every orbit of $W$ outside the origin meets the unit sphere exactly once; along the flow the Euclidean radius strictly increases from zero to infinity. The projection along these orbits restricted to each $F_s$ is a local diffeomorphism to the unit sphere. Compactness and the simple connectivity of that target make it a diffeomorphism. This first proves embeddedness of $F$ itself. Along every fixed orbit the height in flow time of the graph of $F_s$ strictly increases with $s$: after differentiating at fixed orbit, its derivative times $W(F_s)\cdot n$ is the normal speed $1$. Thus the offsets are pairwise disjoint. A nearest point at Euclidean distance below $T$ lies along one of these signed normals. The unique representation on the offsets proves $\operatorname{reach}(F)\ge T$.

### Directed evaluation

The [original Arb verifier](../scripts/r1600/directed_geometry.py) and [polar continuation](../scripts/r1600/directed_poles.py) use 128-bit ball arithmetic and exact rational constants. The compact and polar half-domains together cover $0\le x\le\infty$, $0\le 2q\le\pi$. The complementary angles follow by the actual material and spatial reflections $q\mapsto-q$ and $q\mapsto q+\pi$; they preserve the meridian, the normal bound and both eigenvalue tests also at the reflected points. No quarter-turn spatial symmetry is used to reduce this geometric cover.

For compact integration set $V=-Q$ and $D_t=(1-t^2)\partial_t$. Polynomial pairs $A_j,B_j$ for $G^{(j)}=A_jG+B_jG'$ start from $(1,0)$ and recur by $(D_t A_j+B_jV,\ A_j+D_tB_j)$. On an interval of length $\delta$, $|G|\le(|G_i|+\delta|G_i'|)/(1-\delta^2\sup|V|/2)$ follows by integrating twice. This encloses $G,G'$ throughout the interval. Taylor propagation through order four uses $G^{(5)},G^{(6)}$ on that same full interval for the fifth-order remainders. For $I_0' =G^{-2}$ the third derivative of $I_0$ is $6G'^2/G^4-2V/G^2$; the full-cell enclosure completes its quadratic propagation. The checks for finiteness and $G>0$ precede division.

On each spatial box the two positive-definiteness checks in (1) use the leading minor and determinant of $3.025 I\pm II$ with both signs, with the interval norm of every square taken nonnegative. The weighted inequality uses the unoriented cross-product magnitude and the prescribed outward sign. The squared norm of $F$ is convex as a quadratic polynomial in $\cos2q$, so the two axial values suffice for diameter. On the tail use $r$ as independent variable and $k=hG^2$. The regular polar first and second differential arrays are
$$
 F_r,\quad F_q/r;\qquad F_{rr},\quad F_{rq}/r-F_q/r^2,\quad F_{qq}/r^2+F_r/r .
$$
The subtracted connection terms are tangential. At $x=16$ the Riccati equation $u'=V-u^2$ places the whole remaining ray between $.9999B$ and $1.0001B$. There $0<(t^3P_4(t^2))_t<10$, hence $0<f'\le1$, $V\le B^2$. The constant-coefficient comparison gives $G(x)\le\max(G(16),G'(16)/B)e^{B(x-16)}$. Since $1-f'\le10(1-\tanh x)$,
$$
 0\le k\le h(16)\max(G(16),G'(16)/B)^2\exp(20B e^{-32}).
$$
The exterior height increment is at most $L/(2\inf u\,G(16)^2)$. The full independent interval of $k$ is divided into 128 closed subintervals. This includes the axis limit in the regular polar arrays.

In the [original compact job](https://github.com/Rogerhu12/math-research-public/actions/runs/48564965760/job/149217106579), all angular cells in $0\le x\le4$ passed before the printed panel at index 2048. Its first polar-array box stopped because the exact constant $1$ was represented as a Python integer in the finite-ball guard. The [remaining compact and exterior jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48565337259) promote that scalar and cover just the untested geometry. All 6144 cells for $4\le x\le16$ and all 128 exterior cells passed; each allowed the full angular interval. These results prove (1), including the poles by continuity. Original sources, inputs, output identities and failed physical clock fits are in the [finite-motion record](../notes/2026-12-10-r1600-frozen-dihedral-metric-and-reflection-cell-budgets.md).

## Curvature signs and the intrinsic isometry group

The same angular boxes cover the R1597 sign condition at finite $x$. With $V_2=1+(G'/L)^2$, $\eta=-h(G'+2PG)/L$, $c=\cos2q$, $s=\sin2q$, put
$$
 T_1=3hV_2,\qquad D_1=1+e^2[\eta^2c^2+((3h/2)^2+4b^2/r^2)s^2],
 \qquad H_1=1+e^2\eta^2s^2/(4V_2).
$$
Only $Q>0$ can reverse the two local definite second-form labels. There the verified sufficient alternatives are $eH_1T_1<D_1$ or
$$
 (eH_1T_1)^2 (Q c^2-P^2s^2)< QD_1^2 .
$$
On the exterior $V=-Q>0$. The positive-curvature interchange obstruction therefore does not occur anywhere on this actual sphere. This statement imposes no sufficiency on the nonlinear isometric equations.

To identify the intrinsic group write $p=p_0$, $c=\cos 2q$ and $U=1+(9/4)e^2\sin^22q$. At $x=0$ the normal is represented horizontally by $e^{iq}(1+(3/2)ie\sin2q)/\sqrt U$. Expanding the exact data gives
$$
 r=1+Bp x^4/8+O(x^6),\quad a=1-3Bp x^4/8+O(x^6),
 \quad b=O(x^7),\quad z'=L+O(x^4).
$$
Indeed $w=u+P/2$ solves $w'=3P^2/4+Pw-w^2$, $w(0)=0$. The leading coefficients of $II_{xx}$ and $II_{qq}$ are respectively $(3Bp/2)x^2(U-3ec)/\sqrt U$ and $-(U+3ec)/\sqrt U$; the mixed coefficient contributes only higher order. The first-form determinant has initial value $L^2U$. Thus
$$
 K_g(x,q)=-\frac{3Bp}{2L^2}x^2\left(1-\frac{9e^2\cos^22q}{U^2}\right)+O(x^4).
$$
Since $3e=.996<1$, the waist is an isolated circular component of the intrinsic zero set. Along the waist the normal distance coordinate is $Lx+O(x^2)$, with a sign chosen on either side; the limiting coefficient of $K_g$ divided by squared distance to the waist is nonconstant around that circle. Any intrinsic isometries uniformly approaching the identity preserve the waist and this coefficient, hence fix a chosen waist point with an isolated level value when sufficiently close. A close circle isometry cannot reverse the direction around the waist, so it fixes the waist pointwise. At the chosen point its derivative acts by either sign on the perpendicular line. The negative sign gives the known material equatorial reflection, by uniqueness of a connected Riemannian isometry with prescribed value and differential. It is separated from the identity. The other sign gives the identity. Thus the identity is isolated in the isometry group. Compactness of the distance-isometry group of a compact metric space follows by the equicontinuity argument applied to maps and inverses. A compact group with isolated identity is finite.

## Exact reflection and the material and image tests

Put $\sigma_1(x,q)=(x,-q-\pi/2)$. Consider any continuous path in the strong spatial $C^2$ topology of $g$-isometric embeddings from $F$ to $H$ with $H\circ\sigma_1=A_1H$ for a spatial reflection $A_1$. Write $F\circ\sigma_0=A_0 F$. Append the reversed path with $\sigma_1$ on the material and $A_1$ on the image. At the join its value is precisely $H$ as a map, so all two spatial jets agree. At the finish it is $A_1A_0 F\circ\sigma_0\sigma_1$. Both material reflections preserve this same $g$. The second portion uses exactly the first portion's images up to rigid motion, hence retains any reach lower bound proved on the first portion. In an approximate calculation any operator-norm error of the full relative metric is preserved under the conjugation. A bound by $\eta$ on each entry in a fixed orthonormal frame gives operator norm at most $2\eta$ and entails no growth from repeated reflections.

At the waist the distance between labels $q=0,\pi$ is initially $2(1+e)$ and after the relabelling equals $2(1-e)$. The triangle inequality gives material distance at least $2e=.664$ after *every* rigid alignment including reflections. If the entire exact film had congruent images, each material map would belong to the union of the $E(3)$ orbits of $F\circ\psi$ over the finite intrinsic isometry group. Each orbit is closed in uniform topology: a convergent sequence has bounded translations, and its orthogonal parts have a convergent subsequence. Distinct orbits in this finite union are therefore relatively open as well as closed. A connected film remains in its starting orbit, contradicting the positive material distance just proved. At least one image changes up to congruence on the film.

The full isometric reflection segment and its all-time tube remain open. The initial certificate, the finite relabelling and the segment criterion use one fixed physical input.
