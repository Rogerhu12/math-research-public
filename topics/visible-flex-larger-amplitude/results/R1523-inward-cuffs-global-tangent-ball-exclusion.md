# R1523. Inward cuffs force a global diameter incompatible with the required reach

**Status: proved for the specified reflected side and its four actual candidate inputs.** This is a quantitative application of the interior tangent-ball argument of R1454. It does not exclude a different side, an asymmetric receiver, or an arbitrary closed isometric deformation.

For the four inward-facing cuffs returned by the complete 32768-input experiment, every embedded closed completion with the prescribed reflected initial pose has
$$
 \frac{\operatorname{reach}(F_0(M))}{D_0}
 <\frac{21}{2\sqrt{7389}+42}<0.099.
 \tag{1}
$$
This contradicts the required initial ratio $0.1$, independently of the unknown shoulder, its metric, cap curvature or material witness.

## 1. Actual side and its orientation

Write $r_c>0$ for the horizontal cuff radius and $b>0$ for the side scale. On the upper half of the side the actual prescribed meridian is
$$
 \begin{aligned}
 r(t)&=r_c-b\bigl(\sin t+\tfrac1{10}\sqrt{\sin t}\bigr),\\
 z(t)&=b\int_t^{\pi/2}
       \bigl(\sin v+\tfrac1{20}\sqrt{\sin v}\bigr)\,dv,
       \qquad 0\le t\le\pi/2.
 \end{aligned}
 \tag{2}
$$
The lower side is its reflection in $z=0$. The upper and lower disks, including their as-yet unknown shoulders, are reflected copies in the specified initial pose. They are joined only along this common side. The waist radius $r_c-11b/10$ is positive for the inputs below.

On the open interval the positive speed and unit meridian tangent are
$$
 a(t)=b\left(1+\frac1{20\sqrt{\sin t}}\right),\qquad
 T(t)=(-\cos t,-\sin t).
 \tag{3}
$$
The endpoint at $t=0$ is regular in its true arclength: $t$ is of second order in that arclength and the meridian curvature tends to zero. Thus the singularity of $a(t)$ is a coordinate feature, consistent with a $C^2$ flat cuff. At the waist the absolute meridian principal curvature is
$$
 |\kappa_m(\pi/2)|=\frac{20}{21b}.
 \tag{4}
$$
Put $\tau=\operatorname{reach}(F_0(M))$. The focal bound from positive reach therefore gives
$$
 \tau\le\frac{21b}{20}.
 \tag{5}
$$
The cuff height satisfies
$$
 z_R=z(0)\ge\frac{21b}{20},
 \tag{6}
$$
because $\sqrt{\sin v}\ge\sin v$ and $\int_0^{\pi/2}\sin v\,dv=1$.

The signs of the actual outward normals are forced by the embedded reflected pose. An upper-half material point in $z=0$ away from the common waist would coincide with the distinct reflected lower-half material point. Injectivity forbids that. Consequently the waist circle is the complete intersection of the closed surface with the plane $z=0$. Along a radial ray in that plane the unbounded side is exterior. The waist outward normal is $+e_r$. Continuity along (2) gives
$$
 n_{\rm out}(t)=\sin t\,e_r-\cos t\,e_z.
 \tag{7}
$$
The upper cuff outward normal is $-e_z$ and the lower cuff outward normal is $+e_z$. This is an inward-facing pair of flat cuffs; reversing both signs would not describe the bounded region of this embedded initial pose.

## 2. Two interior balls give a whole-body diameter lower bound

For every $0<\rho<\tau$, the interior tangent balls at opposite cuff points have centers
$$
 c_+=(r_c,0,z_R+\rho),\qquad
 c_-=(-r_c,0,-z_R-\rho).
 \tag{8}
$$
Both open balls of radius $\rho$ lie in the bounded region of the closed surface. The diameter of that compact region equals the diameter of its boundary: a maximizing pair cannot have an endpoint in the interior, since that endpoint could be moved slightly away from the other.

The span of these two balls therefore yields
$$
 D_0\ge 2\sqrt{r_c^2+(z_R+\rho)^2}+2\rho.
$$
Letting $\rho\uparrow\tau$ gives
$$
 D_0\ge 2\sqrt{r_c^2+(z_R+\tau)^2}+2\tau.
 \tag{9}
$$
This uses actual points and actual interior normals. Neither twice a chosen origin radius nor a sampled diameter is substituted for $D_0$.

For $r,z>0$, the function
$$
 f(s)=\frac{s}{2\sqrt{r^2+(z+s)^2}+2s}
$$
is increasing for $s\ge0$. After multiplication by positive factors, its derivative has numerator $r^2+z^2+zs>0$. Its denominator also increases with $r$ and $z$. Hence (5), (6), (9), and $r_c/b>15/4$ imply
$$
 \frac{\tau}{D_0}
 \le f(\tau)
 <\frac{21/20}
 {2\sqrt{(15/4)^2+(21/10)^2}+21/10}
 =\frac{21}{2\sqrt{7389}+42}.
 \tag{10}
$$
Since $7389>(171/2)^2$, the last quantity is less than $21/213<0.099$. The proof covers every possible unknown shoulder consistent with the stated actual reflected pose.

## 3. The four literal inputs meet the strict hypothesis

The original producer is cf0e4564038d8aca7f9e19e842645450b558be25. Its full return is 2ce96cd26c852d184e2f05b1d79fdb8203fa6f6c. The four selected inputs have cuff sign $-1$. The following rational bounds follow directly from their literal parameter values; the gap is much larger than their printed last digit.

| Input order | $1000r_c>$ | $1000b<$ | $1000(4r_c-15b)>$ |
|---|---:|---:|---:|
| 1 | 1458 | 383 | 87 |
| 2 | 1395 | 356 | 240 |
| 3 | 1416 | 360 | 264 |
| 4 | 1436 | 368 | 224 |

Thus all four have $r_c/b>15/4$. No numerical integration or additional scientific run is used in (1). The follow-on shoulder producer d20b982f456b6bb77cc561102bb81e53eccc702e was prepared but never started; no unfinished scientific budget is reclassified as a completed failure.

The original finite experiment completed at run 48416792434, job 148706982968, after an actual pull at 2026-12-09T22:07:56.160631244Z, head 1a81f913647fa823708ded35dec53c8cfa44a02e. The three README comparisons were unchanged. The complete three-package literal source is retained in scripts/r1523. The unchanged complete small return is in the Actions artifact of publication run 48422393192, filename original-32768-inward-cuff-return.json, SHA-256 749f112a787067f8a0be172ebe370c70d8b5b95ee4b745458fd190770dfdbfee. No raw reproducible return is added to Git.

## 4. Scope of the earlier finite selectors

For corresponding labels $x_i,y_i$ and normalized positive weights $w_i$, center both weighted point sets and put $C=\sum_iw_i x_i y_i^T$. Orthogonal Procrustes gives
$$
 \min_{Q\in O(3),\,a\in\mathbb R^3}
 \sum_iw_i|y_i-Qx_i-a|^2
 =\sum_iw_i(|x_i-\bar x|^2+|y_i-\bar y|^2)
    -2\|C\|_*.
 \tag{11}
$$
The square root is a valid lower bound for the maximum material error over the same labels, including improper rigid motions. It is not an upper bound for the full surface.

The two moving-pole midpoint and the midpoint of two fixed, vertically opposite cuff labels are also legitimate virtual marks: each registered midpoint error is at most the largest constituent material error. At phase $\pi$ their distance change gives the additional lower witness $\min(|d|,r_c)$, hence $|d|$ when $|d|\le r_c$, as holds in the four rows.

Let $L$ be the maximum of such chosen lower witnesses. The condition $D_0\le5L$ is sufficient for this witness to pay $0.2D_0$. Its failure alone does not exclude a stronger true material witness. Therefore the aggregate "hardware" rejection count in the original finite selector is not, by itself, a mathematical infeasibility certificate. In particular no impossibility for all other 32764 words follows from that count. The same caution applies to earlier selectors that mixed curvature, placement and this sufficient-witness test.

Likewise, positive sampled normal-ball clearances at $0.1D_{\rm lower}$ do not certify reach $0.1D_0$. The four exclusions above use neither of those shortcuts: (9) and the waist focal bound directly contradict the required ratio for the actual entire initial surface.
