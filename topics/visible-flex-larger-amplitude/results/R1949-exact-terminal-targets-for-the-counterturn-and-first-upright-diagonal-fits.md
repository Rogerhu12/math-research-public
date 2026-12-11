# R1949 Exact terminal targets for the counterturn and the first upright diagonal fits

Use the circular R1925 core at $q=.67$, not a sector mesh of a smoothing. For the **whole closed unit parallel sphere**, with $\mathcal H$ integrating the sum of the outward principal curvatures,
$$
 204.930858<\mathcal A<204.930984,\qquad
 114.204861<\mathcal H<114.204943 .
$$
Both terminal inclinations have these same values by the exchange of axes. We reduce all moving clips to one-dimensional integrals. This improves the endpoint estimates from independent graph quadrature in R1937. We also give results of varying the upright core over the full height of the upper straights.

## The terminal face atlas

Use the R1925 variables $q,h,c,C_s,C,A,B,p,Y,X,V,Z,O,T,b,M,H,\ell,x_*,R$, in particular $R=2.01$. Let $\beta_*=\arccos(qc)$, so $\sin\beta_*=c$, and set $k_*=\sqrt{1+\ell^2}$. Above $C$ the x wall is $x=X_0(z)=A-\ell(z-C)$. Parametrize the circular clip of the y ceiling by
$$
 d=2\sin\lambda,\quad r=2-2\cos\lambda,\qquad
 y=Y-qu+hr,\quad z=C_s+hu+qr.
$$
Here d denotes the active linear distance of R1925. The wall coordinates and distances are in the orthonormal $(x,u,r)$ system. For $\lambda<\pi/2$ the equation for the y ceiling is the equality in the angular constraint, restricted by the axial profiles. Its three types are

1. **Axial** with $u=d,\ 0\le x\le x_*$, where the ceiling is the axial circle. It continues up to $\lambda_f=a-T$ including the portion beyond $\pi/2$.
2. **Angular** with $x=x_*+(R-d)\sin\beta,\ u=R-(R-d)\cos\beta$, $0\le\beta\le\beta_*$.
3. **Linear in u** with $x=p+qu-d/c$, $u\ge R-(R-d)\cos\beta_*$.

On the latter two pieces $x\ge x_*$, hence $z\le C+(A-x_*)/\ell<V$. Also $u\ge d$, so $u^2+(2-r)^2\ge4$, and $y<O$. This verifies the axial-circle ceiling. Conversely the active minimum over angles gives precisely these formulas. The low x bound is automatic since $x\le p+qu$ and $a_0+qz/h=p+qu+q^2r/h$. In the high plane $r=0$, the additional area between the low x bound and the angular boundary occurs for $0<u<u_*=R(1-qc)$, less than $(C-C_s)/h$. For larger u the terminal linear boundary on that plane coincides with the low x bound until height C and lies outside the x clip thereafter.

For the angular face the remaining upper bound is $x+\ell(z-C)\le A$. Write
$$
 F=\sin\beta-\ell h\cos\beta,\quad L_*=\ell q,\quad
 B_*=[x_*+\ell(C_s-C+hR+2q)+RF-A]/2 .
$$
The test is $F\sin\lambda+L_*\cos\lambda\ge B_*$. It is strict at zero since this is the high-plane arc strictly below C and the upper x clip is then slack. It fails already at $\pi/2$, where the worst case is obtained by minimizing F because $R-2>0$. Explicitly
$$
 x_*+\ell(C_s-C+hR+2q)-(R-2)\ell h>A .
$$
Thus the interval is $0\le\lambda\le\phi(\beta)$ for a unique falling-side root. With $G=F^2+L_*^2$, $D=\sqrt{G-B_*^2}$,
$$
 \sin\phi=(F B_*+L_*D)/G,\quad
 \cos\phi=(L_*B_*-F D)/G,\quad
 \phi'=-(R-2\sin\phi)F'/(2D).
$$
In particular $\phi$ decreases strictly. Denote $\lambda_t=\phi(\beta_*)$ and $\lambda_0=\phi(0)$. We obtain $1.02631<\lambda_t<1.02632$, $1.17789<\lambda_0<1.17790$ and $\lambda_0<\pi/2<\lambda_f$. The y coordinate stays positive throughout the sheet. For example $u\le R-(R-d)qc$ on the angular part, so
$y\ge Y-qR(1-qc)+2h-2\sqrt{h^2+q^4c^2}>0$.

On the linear face the allowable u interval starts at $R-(R-d)qc$ and ends at
$$
 U=\frac{A-p+\ell(C-C_s-qr)+d/c}{q+\ell h}.
$$
Write its length as $J(\lambda)$. This is nonnegative exactly through $\lambda_t$, by the angular test at $\beta_*$. The height on its upper x edge is strictly increasing and its minimum y at each $\lambda$ is attained on that edge. The interval checks below include positivity. On the axial part $z=C_s+2h\sin\lambda+2q(1-\cos\lambda)$ increases throughout $[0,\lambda_f]$, with $z'=2\sin(a-\lambda)>0$. Thus the whole width $x_*$ remains up to $\lambda_0$, after which the width is $X_0(z)$. At $\lambda_f$ the short straight continues tangentially to the top, since $\delta=0$ and $v=T<a$. These observations account for all strips of the clipped graph.

## Area and curvature coefficients

Work in one upper quadrant. The fixed areas of the central slab, the remaining low x panel, the high plane and the top are
$$
 \frac{2a_0 C_s}h,\qquad
 \frac{(C-C_s)(B+Y)}{2h},\qquad
 (p-x_*)u_*+qu_*^2/2-R^2(\beta_*-\sin\beta_*\cos\beta_*)/2,
 \qquad mM .
$$
For the y ceiling the pairs of area and face curvature integral are as follows.

* Linear face, $0\le\lambda\le\lambda_t$, integrate $(2J/c,-J/c)\,d\lambda$.
* Angular face, $0\le\beta\le\beta_*$, integrate
$(2R\phi-4(1-\cos\phi),-R\phi+4(1-\cos\phi))\,d\beta$.
* Axial arc, start with $(2,-1)x_*\lambda_0$, then integrate $(2,-1)X_0(z)\,d\lambda$ up to $\lambda_f$.
* Short straight, add $b(X_0(V)+m)/2$ to area.

Indeed both cylinders have meridional curvature $-1/2$. The angular face has area density $2(R-d)$ and the second curvature $d/(2(R-d))$. The linear and angular faces agree in tangent data at their common boundary.

For the upper x wall add $k_*\int y\,dz$ from C to H. For the corner where this wall meets the y ceiling add to the curvature coefficient
$$
 \int \sqrt{k_*^2 dz^2+dy^2}
 \ \arccos\frac{\sin\lambda\sin\beta+
       \ell(q\cos\lambda-h\sin\lambda\cos\beta)}{k_*}.
$$
The parameter paths are the linear edge at $u=U,\ \beta=\beta_*$, then the angular root traversed from $\beta_*$ to zero, then the axial arc at $\beta=0$. On the angular edge x increases with $\beta$ since $\phi'<0$, so z decreases. The straight from V to H adds $k_*(H-V)(X+M)/2$ to area and
$b\sqrt{1+\ell^2\sin^2 T}\arccos(-\ell\cos T/k_*)$
to curvature. The remaining edge terms are
$$
 \frac{C}{hc}\arccos(-q^2)
 +B(\arccos h+\arccos(1/k_*))
 +M\arccos(\ell/k_*)+m(\pi-T).
$$
These include the full low corner through C, the x kink and the two top edges. Multiplying all sector totals by eight gives $A_K,H_K$. Use the R1937 parallel formulas $\mathcal A=A_K+H_K+4\pi$ and $\mathcal H=H_K+8\pi$.

## Certified integration

Run 48784258917, job 149980381865, encloses the preceding three path integrals with 192, 768 and 3072 panels **each**. Endpoints are integers at scale $10^{16}$. Square roots use integer square root. Taylor sums through degrees 32 or 33 at argument magnitude at most 3.2 include an extra last-place unit covering the theoretical remainder, with arithmetic rounded outwards throughout. Floating-point proposals for inverse cosine and T are used only between verified brackets. On a panel of width w the integral average differs from the midpoint value by at most
$$
 w\,\operatorname{diam}(f'(\text{panel}))/8 .
$$
Subtract the midpoint of the derivative interval times the centred variable before integrating. The code uses first-order interval arithmetic on the explicit integrands and adds this error to the enclosed midpoint. The 3072-panel result includes
$$
\begin{split}
 103.2923673980&< A_K <103.2924107566,\\
 89.0721199978&< H_K <89.0722016926,\\
 1.6435966958&< M <1.6435967100,\qquad
 3.8122329283<H<3.8122329284.
\end{split}
$$
Artifact 16522650136 contains `pole_radius.json` with SHA256 `b2ea9fd3c754fb605db10f174bcda8e1081af5238217d74523fe5365a3c8fce5`. Use the [endpoint manifest](../notes/r1949-126.json) and the R1839 source loader.

## Earlier free diagonal search

Before the endpoint enclosure, run 48782062995, job 149972770491, applied the R1945 formulas on the **entire upright straight span**, $B=6.14-\pi/2-m$, starting at $z=w$. It used the provisional targets 204.931509 and 114.20, which differ slightly from the enclosed true pair. For each radius 2.01, 2.16, 2.45, 2.85, 3.6 and 5 it tested 8580 tuples of flat width and two angle endpoints. The numbers passing the geometric screen were respectively 2711, 2973, 3115, 2712, 1856 and 918. For each radius it also refined the best four starts in each of three scoring classes, using order-18 quadrature and a limit of 42 function evaluations per fit, then order 55 for final reporting. The classes were free, angular span at least .79 with flat at least .31, and flat .42. The latter two used penalties in refinement, so a returned fit need not meet its class bounds.

At radius 2.01 a free fit with $(m,a,f)=(.30659086295,1.00930816886,-.12956456710)$ to the shown precision attained the provisional targets to displayed numerical accuracy using the full saved coordinates. The minimum reported axis width exceeded .052 and the face curvature screen had slack .0377. The angular strip contributions to negative curvature totalled 5.00245. These floating-point tests do not certify an exact solution. They motivate a separate simultaneous matching to the true terminal quantities. Artifact 16521182504 contains `diagonal.npz` with SHA256 `7485c1cbc5dec66cf93fdf3a1ba59548d1ad125e429e1d8009e6c43d24d713c5` and `diagonal.json` with SHA256 `13e579042732eb127ff93f450ca07a6bbced9465fc552338af7203e261fe3f02`. The [diagonal manifest](../notes/r1949-125.json) restores this producer.
