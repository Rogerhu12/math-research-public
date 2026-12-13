# A balanced folding sphere with fixed section areas, fixed volume and a common material area form

**Proved.** Changing the four turns of each long side and adding a moving straight interval at its middle makes it possible to keep the whole horizontal area profile. There is a $C^2$-continuous family of closed $C^2$ embedded spheres with
$$
        D_0<9.86,\qquad \inf_t\operatorname{reach}\ge1,\qquad
              \delta_{\rm mat}>3.00>.30D_0,\qquad \delta_{\rm E}>1.08 .
$$
The displacements use the same last pose. At **each** fixed height through the motion the perimeter and the enclosed planar area of the horizontal section are constant. The total surface area, enclosed volume and total mean curvature are constant. One can preserve the full area form at every material point, along with the arclength tensor on every horizontal contour. The exact common metric includes the complete straight cylinder and the full upper and lower rims over the two returns.

On the rest of the rims only one shear coefficient remains in the displayed registration. This coefficient changes, and the two plane disks are only registered with fixed area form. **An isometric filling of the two remaining disks is open.** This motion changes the planar profiles of the [two long sides](R940-two-long-odd-turns-on-a-thick-sphere-with-exact-transfer-across-every-straight-window-of-the-returns.md) themselves. It does not require a reciprocal crossing.

## Four turns with two independently placed straight portions

Take
$$
 A=10.10,\quad B=\pi/2,\quad R=1.007,\quad
 r_\beta=R-.001(B-\beta),\quad T=r_\beta\beta,\quad T_0=RB,
 \qquad .46\le\beta\le B .
$$
Use the quintic step $h$ from the [paired turn construction](R940-a-closed-sphere-with-a-true-conjugate-period-four-paired-turns-and-two-open-metric-disks.md), with $\varepsilon=10^{-8}$. Define on $[0,1]$
$$
      H'(z)=\frac{h(z/\varepsilon)h((1-z)/\varepsilon)}{1-\varepsilon},
             \qquad H(0)=0 .
$$
Then $H(1)=1$ and $H(1-z)=1-H(z)$. A turn from zero to $\beta$ has length $T$ and tangent angle $\beta H(s/T)$. Write
$$
      C=T\int_0^1\cos(\beta H),\qquad S=T\int_0^1\sin(\beta H),
                      \qquad b=C(B)=S(B).
$$
The turn rate is at most $1/(r_\beta(1-\varepsilon))<1/1.005$.

The upper long side starts at $(-X/2,b)$ with horizontal tangent. First take a straight lead of length $e$, a turn from zero to $\beta$, a straight of length $m$ at that angle, then a turn back to zero by reversing the angle profile. Write
$$
                  p=2C+m\cos\beta,\qquad Y=2S+m\sin\beta
$$
for the displacement after the lead. Next comes a horizontal platform of length $w$. Finish with the reflection of the first portion in $x=0$, traversed in reverse, ending at $(X/2,b)$. The required lengths and horizontal extent satisfy
$$
              2e+4T+2m+w=A,\qquad X=2e+2p+w.                            \tag{1}
$$
Use the reflection in $y=0$ as lower side. The right return joining the ends at $x=X/2$ uses two consecutive clockwise turns of magnitude $B$ and length $T_0$, so it has horizontal displacement zero and vertical drop $2b$. Use its reflection on the left. The full planar perimeter is $P=2(A+2T_0)$.

There are two stages, each occupying half the time with linear variation of its indicated parameter.

1. Keep $\beta=B$ and $w=0$. Decrease $m$ from $(A-4T_0)/2$ to zero. Use (1) for $e$.
2. Keep $m=0$ and decrease $\beta$ from $B$ to $.46$. Set
$$
             F=b(T-T_0)+2b^2-b C-C S,\qquad w=2F/S .                    \tag{2}
$$
Use (1) again for $e$. This starts at $w=0$.

The length and area calculation is exact. Each pair of turns with its inclined straight is centrally symmetric about the midpoint of its chord. Its signed area relative to that chord is zero, since the two halves have opposite deviations related by a half-turn and parameter reversal. Thus the extra area of the upper part above $y=b$ is $(p+w)Y$. The returns enclose constant areas relative to their chords. Apart from those constants the entire planar area is
$$
                            2\{bX+(p+w)Y\}.
$$
In the first stage $p=2b,\ Y=2b+m,\ X=A-4T_0-2m+4b$. The dependence on $m$ cancels. In the second stage $X=A-4T+4C$, and requiring the same area gives exactly (2).

## The platform exists over the full interval

Here are bounds proving the required two nonnegative straight lengths in (2). Denote by bars the quantities with $H(z)$ replaced by $z$, keeping $r_\beta$ fixed as a function of $\beta$. Then $\bar b=R,\ \bar C=r_\beta\sin\beta,\ \bar S=r_\beta(1-\cos\beta)$. With $d=.001(B-\beta)$ one has
$$
 \begin{split}
 F_*&=R^2(\beta-B+2-2\sin\beta+\sin\beta\cos\beta),\\
 \bar F-F_*&=-Rd(\beta-\sin\beta)+(2Rd-d^2)\sin\beta(1-\cos\beta).
 \end{split}
$$
The derivative $F_*'=-2R^2\cos\beta(1-\cos\beta)$ is nonpositive and $F_*(B)=0$. Moreover
$$
   \beta-\sin\beta\le\beta(1-\cos\beta)\le(\pi/2)\sin\beta(1-\cos\beta).
$$
Consequently for $\beta<B$,
$$
                     .000018(B-\beta)<\bar F-F_*<.0023.
$$
For example the lower bound uses $\sin(.46)>.443$ and $1-\cos(.46)>.103$.

The smoothing cannot reverse this inequality near the endpoint. In detail $|H(z)-z|\le2.1\cdot10^{-8}$ by integration, giving
$$
 |C-\bar C|,\ |S-\bar S|,\ |b-R|<6\cdot10^{-8},\qquad
 |C'-\bar C'|,\ |S'-\bar S'|<1.3\cdot10^{-7}.
$$
Here primes on $C,S$ denote derivatives in $\beta$. For the latter estimate differentiate the integrals, using $T<1.59,\ T'<1.01$ and
$|H\sin(\beta H)-z\sin(\beta z)|\le(1+\beta)|H-z|$, and similarly for cosine. Since the unbarred and barred derivatives are bounded by $2.7$, substitution in $F'=bT'-(b+S)C'-CS'$ gives $|F'-\bar F'|<2\cdot10^{-6}$. Both values vanish at $B$, hence $F\ge0$ and $F\le F_*+.003$. Also $S\ge1-\cos\beta$.

For the upper bound on $w$, use the monotonicity of $F_*$ and $1-\cos\beta$ from the left endpoint of each interval and the value of $T$ at its right endpoint. The estimates are
     
| $\beta$ | Upper bound on $2(F_*+.003)/(1-\cos\beta)$ | Lower bound on $A-4T$ |
|---|---:|---:|
| $.46$ to $.50$ | $7.85$ | $8.08$ |
| $.50$ to $.70$ | $6.54$ | $7.28$ |
| $.70$ to $B$ | $2.91$ | $3.77$ |

The entries use only elementary trigonometric substitution, for example alternating series through degree thirteen with the next term as error. Thus $w\le A-4T$ and $e\ge0$. At a vanishing straight length the adjacent turns meet with both curvature and its first two derivatives zero. The curves are continuous in at least spatial $C^3$ throughout both stages.

## The closed body and the full tube

Let $\gamma(s)$ be the plane curve in the preceding order with the upper side going to the right, and $\nu$ the outer unit normal. For $|\xi|\le1.005$ the offsets $\gamma+\xi\nu$ have strictly positive speed factor. The upper long side stays at height at least $b+\xi>0$ and its $x$ coordinate is nondecreasing, strictly except for the possible vertical straights in the first stage. On either vertical straight the $y$ coordinate is strictly monotone. The two returns stay outside the vertical strip $|x|<X/2$ and move monotonically between the two long sides in $y$. This proves embedding. In fact the support relative to the origin is positive on every layer. In the first half of the upper long side $x\le0,\ y>0$, the normal has nonpositive first and nonnegative second coordinate. When the normal is horizontal, $x<0$ since a positive part of the turn still remains before the midpoint. Reflection gives the rest of the long sides. On the upper half of the right return both coordinates and both components of the normal are nonnegative, and the scalar product is strictly positive. The other return portions follow by reflection. The layers are therefore radial graphs and strictly nested, as in the paired-turn proof.

Use the cylinder $(\gamma,z)$ for $|z|\le H_c=.30$. For each of the two rims use the previous vertical turn of length $U=1.575$, with ramps $.001$ and no end gap. With its angle $\psi$ measured from the vertical define
$$
                 r'=\sin\psi,\quad j'=\cos\psi,\qquad r(0)=j(0)=0 .
$$
Use $(\gamma-r\nu,H_c+j)$ on top and its reflection below. Finish by the two plane disks at the terminal radius shift $a=r(U)=j(U)<1.005$. The normal offset proof of the paired-turn construction applies. Indeed at signed offset $|\xi|<1$ the shift $-r+\xi\cos\psi$ belongs to $[-a,1]$ by $a-r\ge\cos\psi$. The height increases strictly to the terminal plane at fixed $\xi$, and at fixed interior height the horizontal shift increases in $\xi$ with derivative $1/\cos\psi$. This proves disjointness through all normal layers including the planes, so the reach is at least one.

## What is kept at every height

Use the continuous tangent angle $\phi(s)$ with $\phi(0)=0$, so $\phi(P)=-2\pi$, and $\nu=(-\sin\phi,\cos\phi)$. The planar inward shift by $r$ has speed factor $1+r\phi'$ and perimeter $P-2\pi r$. If $A_*$ denotes the constant planar area enclosed by $\gamma$, the shifted planar area is
$$
                          A_*-Pr+\pi r^2 .
$$
This follows by integrating the layer Jacobian. Since $r,j$ are fixed functions, these two identities prove both section assertions throughout the body, and by integration prove preservation of volume. The rim area per unit meridian length is $P-2\pi r$, so the total surface area is also constant.

For the sum of principal curvatures with convention $-\mathrm d\mathcal N$ use $\phi'$ on the cylinder and on the rim
$$
                  \frac{\phi'\cos\psi}{1+r\phi'}-\psi' .
$$
Multiplication by the area density makes this affine in $\phi'$, whose integral is fixed. This proves the mean curvature assertion, even per unit meridian length. The disks are planar. On any subarc with fixed endpoint tangent angles the same integrals apply using its own angle difference and length.

## Registration of the rims and the terminal disks

Use $s_0$ for arclength at time zero and $s$ for arclength at the current time. With subscripts on $\phi$ denoting the time, take at each rim height $v$
$$
             s+r(v)\phi_t(s)=s_0+r(v)\phi_0(s_0).                         \tag{3}
$$
Both sides run strictly increasingly from zero to $P-2\pi r(v)$. Thus this is a uniform regular orientation-preserving registration. It is smooth through the seam in the required derivatives, since both sides have the same change of period there. Use the same formula through the disk edge with $r(v)=a+v-U$; the outer profile joins that linear function to second order. At the cylinder it joins $s=s_0$ with the same regularity. In the two fixed returns $s=s_0$ for every layer, since the entire angle profiles there have the same arclength positions and the preceding long side has zero net turn.

The metric on the rim in these fixed coordinates is
$$
  \left[(1+r\phi'_0)\,ds_0+
                r'(\phi_0(s_0)-\phi_t(s))\,dv\right]^2+dv^2.             \tag{4}
$$
Indeed the original two squared terms are $(1+r\phi_t')^2ds^2$ and $dv^2$, and one differentiates (3). In particular the area density and the tangential metric at each level agree exactly, and the same holds in the plane collars. The full product cylinder and the entire two return segments of each rim have common metric. They form an annulus in the sphere with two complementary disks. To see that a genuine shear remains on the other segments, at the initial time an arbitrarily short positive arclength into the upper long side gives positive angle, whereas at the last time there is a straight lead of positive length. At a fixed $v$ in the interior of the rim a sufficiently small such material arclength is still in that final straight by (3), and $r'>0$.

The area-preserving collar maps admit exact area-preserving extensions over both terminal disks, including the specified labels near their edges. Here is the argument. On each of the two time stages differentiate the collar maps at fixed material labels, and regard the result as a spatial velocity field on their moving planar image. It has zero divergence by the fixed area element. Its flux across the terminal contour is zero by differentiating the fixed planar area. Hence on the annular image the closed one-form
$$
                    V_x\,dy-V_y\,dx
$$
is exact, since the integral on a generator is zero. Take a primitive by integration with its constant fixed at the moving point of label zero on the boundary. Multiply that primitive by a smooth cutoff supported in the collar, one near the boundary, using the layer coordinate $r$. Extend it by zero and recover the velocity from the same formula for its differential. This gives a divergence-free field on the plane agreeing with the prescribed one near the boundary. The collar extends to both sides of the terminal contour since $a<1.005$. The fixed ramps, their vanishing derivatives at the joins and the implicit function in (3) give at least two continuous spatial derivatives for the original velocity on each time stage. The extension has the same regularity and can be taken continuous up to each stage endpoint. Integrate the field on the two stages successively. Its planar flow transports the boundary, preserves area by the divergence equation, and agrees with (3) in an open neighborhood of the boundary by uniqueness. This proves the claimed whole-surface registration, continuous in spatial $C^2$ including at the change of stage.

## Diameter and the two displacements

Initially the upper rise is
$$
          Y_0=2b+(A-4T_0)/2,\qquad b+Y_0<4.908 .
$$
For every inward shift $0\le r\le a$ we have
$$
                        |\gamma_0-r\nu_0|<4.91-r .                      \tag{5}
$$
For the central crown, compare the turn of length $T_0$ on either side of the highest point with the circle of radius $R(1-\varepsilon)$ tangent there. At matched angles the positions differ by at most $\varepsilon T_0$ by integrating $1-R(1-\varepsilon)|\phi'_0|$. The normals agree, and $a<R(1-\varepsilon)$, giving (5) on the crown. On the initial turn of the first half of the upper side $|x|\le2b,\ |y|\le2b$, so (5) holds there. The joining straight obeys the estimate by convexity. The right return has $|x|\le3b,\ |y|\le b$ throughout the inward shifts. The other pieces follow by reflection.

On the rim we have $r\ge1-\cos\psi$, $j\le\sin\psi+.005$ by integration against $\psi'$. This and (5) give
$$
             D_0\le2\left(1+\sqrt{3.91^2+.305^2}\right)<9.86.
$$
The terminal faces attain their largest distance at their boundaries. The initial horizontal extent of one long side is $X_0=4b<4.029$ and the last is
$$
                  X_1=A-4T(.46)+4C(.46)>10.035 .
$$
These inequalities follow from the preceding bounds on $b,C$, using the same sine series for the last one. The same two endpoints, marked at height zero on the cylinder, give $\delta_{\rm mat}>3.00$. The two return midpoints give $D_1\ge X_1+2b>12.04$, whence $\delta_{\rm E}>1.08$ from the diameter change.

## Reproduction

The [script](../scripts/r940_mesh_the_balanced_folding_sphere_with_fixed_section_areas_and_volume.js) computes the turns, both stages of the balance, the moving registrations (3) and the closed physical images. For instance use

```sh
node scripts/r940_mesh_the_balanced_folding_sphere_with_fixed_section_areas_and_volume.js 0.75 10 > balanced-shell-three-quarters.obj
```

The second argument is the subdivision count. Use equal counts for all poses. The plane faces are triangulated by subdividing radial rays, using the radial graph result. Their interior mesh labels sample the positions. The flow above specifies the area-preserving interior registration. Ramp quadrature uses the composite Simpson rule on $16$ panels, with circular and straight integrals on the rest. The script checks the orientation of every paired edge and the Euler characteristic. With count $10$ it gives $11802$ vertices and $23600$ faces.

The values below are **numerical diagnostics** of that mesh. The invariance of area and volume concerns the actual surfaces proved above.

| Time | Horizontal extent $X$ | Rise $Y$ | Platform $w$ | Mesh area | Mesh volume |
|---|---:|---:|---:|---:|---:|
| $0$ | $4.02800$ | $3.90042$ | $0$ | $99.2743$ | $59.3663$ |
| $1/4$ | $5.91442$ | $2.95721$ | $0$ | $99.2739$ | $59.3655$ |
| $1/2$ | $7.80083$ | $2.01400$ | $0$ | $99.2748$ | $59.3654$ |
| $3/4$ | $9.43290$ | $.95153$ | $.82527$ | $99.2807$ | $59.3586$ |
| $1$ | $10.03541$ | $.20912$ | $7.74296$ | $99.2731$ | $59.3516$ |

Equation (4) isolates the remaining rim shear. The two disk interiors and these rim regions must still be handled together for a common metric.
