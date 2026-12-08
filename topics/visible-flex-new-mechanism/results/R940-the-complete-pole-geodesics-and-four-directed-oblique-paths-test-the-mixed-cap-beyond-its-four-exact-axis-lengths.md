# Pole-to-rim geodesics and a uniform obstruction on the four-amplitude family

The [four axial arclength equations](R940-a-certified-negative-return-with-small-Dirichlet-potential-carries-a-complete-world-cap-past-the-convex-meridian-obstruction.md) have simultaneous solutions. Every point in the same four-amplitude box nevertheless has a different, shorter route to the rim. These paths test a physical change of registration as well as the designated material chart.

## Four oblique paths, uniform on the box

Let $C$ be the potential-corrected mixed physical disk from the hundredth iterate, and let each of its four clamped world controls range independently over $[.9,1.1]$ times the saved amplitude. Along $\arg z=k\pi/4$, for $k=1,3,5,7$, just two of the four angular factors are nonzero and both equal $1/4$. Each complete physical curve is affine in the two active amplitudes. Its length, the integral of the norm of its velocity, is convex in both amplitudes together. It is bounded above by the largest of the four lengths at the corners of their rectangle.

For each corner, the Fourier factors of the original physical curves have real and imaginary parts in $\mathbb Q+\mathbb Q/\sqrt2$. Separate those pieces before multiplying the original spline and Fourier coefficients. The polynomial antiderivative and chord inequalities of the axial proof then apply on every true original knot interval. Using 224-bit arithmetic and 512 chords gives

| Initial material ray | Upper bound for the full length at every point of the four-control box |
|---:|---:|
| $\pi/4$ | 5.450176970 |
| $3\pi/4$ | 5.450347415 |
| $5\pi/4$ | 5.451137713 |
| $7\pi/4$ | 5.451215224 |

For the certified fixed radial metric $g$, the intrinsic distance from its pole to its boundary is greater than $5.60846617$. Suppose a material registration takes this pole to the designated physical pole and takes the boundary onto the boundary. Every physical path above pulls back to a path of $g$-length at least $5.60846617$. Consequently, the lower tensor inequality $G\ge(1-\varepsilon)g$ requires
$$
 \varepsilon\ \ge\ 1-\bigl(5.450176970/5.60846617\bigr)^2
 \ >\ .05564996 .
$$
This holds for the four exact axial roots and for every other amplitude in their box. A different world field or a different radial target requires its own test.

Source commit **0cb12742038fa1ad95957b9eeebf23cfa123d514**, blob **d17c5b3fedc3d95ff866235736b2d51d263d64dc**, trigger **4b36fc57bd950dfe42f65be97b62cef5c1b1e228**, run **48132752291**, job **147713028456**, artifact **16199673142** (3528 bytes, SHA256 **343931705aaa0f2484ac9038091a171d6071556864ff5008a1c6294db957cb77**).

## A scalar comparison along actual geodesics

In a geodesic polar chart from a regular pole the physical metric reads $d\ell^2+j(\ell,\omega)^2d\omega^2$. Here $\omega$ is the initial angle in the actual orthonormal tangent plane and $j$ solves $j''+K_F j=0$, $j(0)=0,\ j'(0)=1$. These facts may be used directly for a smooth metric. On a piecewise smooth disk the numerical flow below crosses the physical pieces using their actual continuous two-jets. The numerical coverage does not by itself establish the regularity or injectivity of an exponential chart on the entire disk.

Suppose this chart is regular through the rim, with every ray first hitting it transversely at $\ell=L_b(\omega)$, with increasing degree-one edge map $\beta(\omega)$. The map is then a diffeomorphism of disks if it is a local diffeomorphism including the pole and boundary. Indeed it is a proper local homeomorphism of disks, and its boundary degree is one. Equivalently one may use the covering on the open disk with properness there supplied by the boundary mapping. An intrinsic path in this disk has length at least its net change of $\ell$. The radial geodesic achieves that bound.

For a radial target $d\ell^2+J(\ell)^2d\omega^2$ compare $w=j/J$ up to the common radius. In the regular chart
$$
 (J^2 w')'=(K_g-K_F)J^2w,\qquad w(0)=1,\quad (J^2w')(0)=0 .
$$
For each $\omega$ and $b$ in the chart define
$$
 B_\omega(b)=\int_0^b |K_g(s)-K_F(s,\omega)|J(s)^2
                 \int_s^b J(t)^{-2}\,dt\,ds .
$$
Twice integrating the differential identity and applying Grönwall with the integrable kernel obtained by fixing the outer upper endpoint $b$ give $|w-1|\le e^{B_\omega(b)}-1$ on $[0,b]$. Thus $B_\omega(b)<\log 2$ gives an explicit positive lower bound and upper bound for $j/J$. Exact curvature agreement, the common length $L_b=L$, and the required degree-one boundary angle $\beta(\omega)=\omega+\omega_0$ identify the whole radial metric with the prescribed boundary registration. Matching a physical outer collar to order two remains part of constructing a closed embedded object.

Before cut, the circumference average $\bar J=(2\pi)^{-1}\int j\,d\omega$ satisfies $-\bar J''/\bar J=\int K_Fj\,d\omega/\int j\,d\omega$. Its area coordinate has $dA/d\ell=2\pi\bar J$. The angular variation of $j/\bar J$ gives the remaining metric discrepancy if this area-matched target is chosen.

## Two full numerical exponential maps on the retained fields

The actual Fourier and spline world two-jets determine the geodesic equation. Write $r=|z|$, $u=\arg z$, let $\gamma$ be the angle of the material-plane tangent, and set $v=(\cos(\gamma-u),\sin(\gamma-u))$ in the plane's radial and angular orthonormal frame. In these coordinates the Euclidean covariant Hessian has components $F_{rr}$, $F_{ru}/r-F_u/r^2$, $F_{uu}/r^2+F_r/r$. Let $T=dF$, $g_F=T^\top T$, and $c=g_F^{-1}T^\top\operatorname{Hess}F(v,v)$. As long as $\cos(\gamma-u)>0$,
$$
 u_r=\frac{\tan(\gamma-u)}r,\qquad
 \gamma_r=-\frac{v^\perp\cdot c}{\cos(\gamma-u)},\qquad
 \ell_r=\frac{|Tv|}{\cos(\gamma-u)}.
$$
Integrate the Jacobi equation with this $\ell$ simultaneously. The final first-variation identities are $L_b'=\langle T_{\rm end},F_u\rangle\beta'$ and $j_{\rm end}=|T_{\rm end}\times F_u|\beta'$, where $T_{\rm end}$ denotes the physical unit tangent. The following are finite prices from 192 starting angles, 768 nominal radial steps and all intervening spline breakpoints.

| Physical disk | Range of exit lengths | Peak $|2\log(j/J)|$ before the common rim | Maximum $|\beta-\omega|$ | Minimum $j$ at the rim |
|---|---:|---:|---:|---:|
| Original hundredth iterate | 5.464282 to 5.754588 | .521377 | .083504 | 2.315646 |
| Saved four-length correction | 5.376090 to 5.608497 | .822419 | .173636 | 1.990472 |

All tested rays reached the rim. On the corrected field the smallest material radial cosine was $.9741358$, while the largest world angle obliquity cosine against the boundary tangent was $.2259631$. Refining 96 starting angles and 384 steps to the reported grid reduced the numerical discrepancies in the two independent endpoint identities from $.012984$ and $.030959$ to $.001751$ and $.006345$. The interval proof in the first section requires no numerical minimizing-geodesic assertion.

At a fixed physical material rim point, with the pole and boundary held fixed and a smooth branch of geodesics, the derivative of its geodesic length in world direction $Z$ is $\int T_{\rm unit}\cdot dZ$. The endpoint-angle term is already removed by using the same physical rim label. This yields a physical load from all the actual rays. Source commit **c38cde4dde8aa137c0eb6add5d1da24bbacff4f3**, blob **f94d7f4f49db127b35654d6bff398c9198468f6e**, trigger **a416474825ce355e3a7dc0942a68a3b8ad11d0f2**, run **48131980879**, job **147710274854**, artifact **16200086530** (3628478 bytes, SHA256 **20190b94021a803b8e98c87f9c9267f0834f9b612237d6a7590243ed39aa3d1c**).

## One complete physical step from the distance variations

At each registered rim point the first variation of distance supplies a row on every world coefficient. The finite physical change used 7 interior radial splines, 25 real angular functions and three Cartesian components, with zero two-jets on the original pole and rim. The same least-squares direction used 280 current principal-curvature constraints and 280 true material Gram constraints. The selected trial used one eighth of the coupled direction. New nonlinear geodesics were solved on each candidate field that met the initial size and rank filters. The retained field was then evaluated on all 385 by 4096 physical sites and a separate 192-angle, 768-radial-step geodesic grid.

| Quantity | Four-control starting field | New physical field |
|---|---:|---:|
| Minimum exit length | 5.376091 | 5.405814 |
| Maximum exit length | 5.608497 | 5.611473 |
| Largest interior $|2\log(j/J)|$ | .822419 | .731031 |
| Largest absolute logarithmic Gram eigenvalue in the original material chart | .310579 | .294604 |
| Maximum absolute principal curvature | 1.413279 | 1.367876 |
| Twice maximum world radius | 9.517335 | 9.523726 |

The registration-aware distance RMS on the working rays changed from $.024942$ to $.021778$ relative to the target length. The full new Gram range is $[.7448271,1.2581701]$. The determinant defect is $1.0715661$ and the physical principal-curvature maximum still exceeds $1/.955$. The rigorous path bounds for the preceding four-parameter family do not transfer to the changed field. Source commit **79920320db4b0515483bbc29d9bfd695e6c35850**, blob **a5a50adb9169e701b2ef0b590cc7f91dfad1bc3e**, trigger **6884061110c28737bd33d8685d6719f661fd2a2c**, run **48133288268**, job **147714937183**, artifact **16200282382** (1773135 bytes, SHA256 **3ccd2cfcf8f6565a0f41dab0dbd095bbe77801acbdd446315a08964f4484cf15**).

## The angular metric and edge azimuth have direct world derivatives

Assume the full polar chart is regular for a differentiable family of smooth immersed disks and the chosen starting frame and pole are fixed. Along a unit-speed ray use the parallel unit tangent $T$ and side $S$. Let $Z$ vary the actual physical map, $h=\delta(F^*e)$, and let $V=aT+bS$ be the variation of the intrinsic material geodesic at fixed arc length. The variational geodesic equation gives
$$
 a'=-\tfrac12h(T,T),\qquad
 b''+K_F b=-\langle S,\delta\Gamma(T,T)\rangle ,
$$
with zero initial conditions when the physical first two jets at the pole are fixed. Primes are intrinsic arc-length derivatives. In material coordinates, for any tangent $v$,
$$
 \langle S,\delta\Gamma(v,v)\rangle
 =\langle dF(S), Z_{vv}-dZ(\Gamma(v,v))\rangle
  + B(v,v)\,\langle N,dZ(S)\rangle .
$$
Here $B(v,v)=\langle N,F_{vv}\rangle$ and the first physical and second coordinate derivatives are taken in the same chart. Differentiate $\langle F_k,F_{ij}\rangle=G_{km}\Gamma^m_{ij}$ to obtain this formula, which only requires two physical and two variation derivatives. The angular metric of the varying exponential chart is the pullback metric. Differentiating it at fixed intrinsic $\ell$ gives
$$
 \delta\log j=\tfrac12h(S,S)+\frac{\partial_\omega b+a j'}j .
$$
Indeed $\nabla_{\partial_\omega}T=j'S$ and $\partial_\omega=jS$. Interpolating all the rays to the same $\ell$ before taking $\partial_\omega$ is essential.

At the rim, with $T^r,S^r$ referring to derivatives of the original material radius, the exit time and azimuth derivatives at fixed starting direction are
$$
 \delta L_b=-a-b S^r/T^r,\qquad
 \delta\beta=b(S^\theta-S^rT^\theta/T^r).
$$
These formulas follow by differentiating the condition $r=1$ and the original boundary angle. A constant rotation can be subtracted from $\beta-\omega$ when the initial frame phase is free. This calculation applies on regular rays. In particular, its use on the saved piecewise $C^2$ maps is numerical and independently tested.

The second full-world step recovered the first changed disk and its 192 true-ray solutions. It used 525 interior physical coefficients, 22 common arc-length levels, the endpoint-length and azimuth rows, plus the principal-curvature and Gram rows. A signed pair of independent complete geodesic solves gave the following RMS differences.

| Quantity | Analytic derivative RMS | Signed difference RMS | RMS of the discrepancy |
|---|---:|---:|---:|
| $2\log(j/J)$ | 1.2198975 | 1.2196999 | .0012972 |
| $L_b/L-1$ | .0288058 | .0288052 | .0000099 |
| $\beta-\omega$ after removing its mean | .1641805 | .1641093 | .0002223 |

A physical step of one quarter reduced the transverse logarithmic peak over all tested radii from $.731031$ to $.508361$ and the RMS on the fixed levels from $.265338$ to $.214165$. Normalized length RMS decreased from $.020690$ to $.016729$. Edge azimuth RMS decreased from $.106080$ to $.081861$. The new exit lengths range from $5.446807$ to $5.665224$. The new twice-maximum world radius is $9.435947$. The finer 385 by 4096 world lattice found maximum curvature $1.3691043$, compared with $1.3678759$ on the parent. The smaller working lattice had reported a slight curvature improvement. The finer original-chart Gram range is $[.7427018,1.2751447]$. The intrinsic gains therefore leave the tube and full metric open.

Source commit **bb141b113e94de99419d1de9d083a7e8cfc34db9**, blob **128ab6f64e9604ee7b5afe3b6b2b7d2d795746c2**, trigger **f2c3025caaaf2e6ff5522d5b2287a090cee2eedb**, run **48134252073**, job **147718336591**, artifact **16201301595** (1771563 bytes, SHA256 **ff2bac8bf7f7750de9fff65f7a87aac99671396e70b8e8701ca0948ccfd54710**).
