# An area packing rule for unmarked motion with arbitrarily thin screw data

**Proved.** In an arbitrary family of closed embedded surfaces suppose each contains an open screw patch of area at least $a>0$, whose axis-normalized pitch is nonzero. Assume every nonempty open subset of each patch contains a point where the normal has both nonzero axial and nonzero transverse components. Among surfaces congruent to one fixed reference surface of area $A_0$, there are at most $\lfloor A_0/a\rfloor$ distinct **absolute** pitches. There is no uniform patch width across different applications of this rule. It suffices that the area lower bound be positive in the particular film.

For the [second changed meridian](./R940-a-new-initial-screw-phase-and-meridian-fit-the-inward-hull-and-marked-displacement-after-the-four-ball-obstruction.md) on $0<h\le1.557$, the complete width $|s|<.046$ therefore allows at most **350** parameter values with zero unmarked displacement if the completed initial surface has $D_0\le8.7$ and reach at least $.1D_0$. The rule still gives finitely many exceptional parameters for any fixed thinner positive width. In particular a strict terminal marked inequality persists simultaneously with positive unmarked displacement at some time arbitrarily close to the end, regardless of the filling. The rule is conditional on the closed embeddings and does not produce the filling.

## Disjoint open images in the reference surface

Zero optimized Hausdorff distance between compact embedded surfaces gives an actual congruence, since rotations and reflections form a compact group and translations in a minimizing sequence are bounded. Choose one such placement per different absolute pitch. On any nonempty open overlap the two transported infinitesimal screws are tangent. In coordinates for the first one write the field as $Z\times x+\lambda Z$, $Z$ the unit vertical vector. The second has the form $a\times x+c$, $|a|=1$. Its absolute pitch is $|a\cdot c|$, including under a reflected placement.

At a point of the overlap with the stated normal property, follow the first screw for a short open interval in the overlap. After rotating about and translating along the axis its points and normals are
$$
        (r\cos u,r\sin u,\lambda u),\qquad
        (A\cos u-B\sin u,A\sin u+B\cos u,C)
$$
with $C\ne0$ and $A^2+B^2>0$. The tangency identity for the second field has coefficients in $1,\cos u,\sin u,u\cos u,u\sin u$ as in [the quantitative screw test](./R940-a-short-open-screw-patch-forces-a-quantitative-unmarked-gap-after-arbitrary-closed-completions.md). These functions are independent on every open interval, by applying $(d^2/du^2+1)$ once and then comparing the ordinary sinusoidal terms. The last two coefficients have squared sum $\lambda^2(A^2+B^2)(a_x^2+a_y^2)$, so $a_x=a_y=0$. The constant coefficient is $C(c_z-\lambda a_z)$ by tangency of the first field. Hence $|a\cdot c|=|\lambda|$. Patches of distinct absolute pitch must have disjoint open images. Summing their areas over any finite selection proves the counting rule.

## Explicit count for the new initial phase

Use the [profile and notation](./R940-a-new-initial-screw-phase-and-meridian-fit-the-inward-hull-and-marked-displacement-after-the-four-ball-obstruction.md) of the second changed family. Its actual pitch is $\lambda(h)=h/\omega(h)$. At the unique maximum $\alpha$ the logarithm of $f$ is strictly concave in $w$ and
$$
    (\log f)_{wh}=-4hjj'/(j^2-h^2)^2<0
$$
for $h>0$, because $j'>0$ on the maximum chart. Thus $\alpha$ decreases from zero to a value greater than $-.31$ by the terminal enclosure. On this range $j(\alpha)>2.35$ by the displayed trigonometric coefficients. Consequently
$$
   \frac{d\lambda}{dh}=
       \frac{j(\alpha)^2-2h^2}{\omega(j(\alpha)^2-h^2)}>0.
$$
The axial normal component has magnitude $|j'|/(\omega\sqrt K)$, nonzero off finitely many meridians. It cannot be one at these points since the screw tangent has nonzero axial component. This checks the required open-set property.

Writing $v$ for the displayed derivative at pitch zero, the metric gives the following area bound for a retained half-width $b$:
$$
    a_b=2b\int_0^{4\pi} j\sqrt K\,dw
      \ \ge\ 2b\int_0^{4\pi}j|v|\,dw
      = 16b(2.674)(1.483)
                  \left(1-\frac{.117}{3}-\frac{.030}{15}\right).
$$
The sine terms integrate to zero by reflection and the integral of $|\sin(w/2)|\cos(nw)$ is $-8/(4n^2-1)$. For $b=.046$ this gives $a_b\ge2.798974716608$.

Use $R=D_0/10$. The open normal tube for $|t|<R$ injects into a box of side $D_0+2R$. Its Jacobian integrated in $t$ is $2R+2R^3 K_{\rm Gauss}/3\ge4R/3$ since both principal curvatures are bounded by $1/R$. Therefore
$$
       A_0\le\frac{3(D_0+2R)^3}{4R}
                  \le980.9424,\qquad A_0/a_{.046}<351 .
$$
For smaller widths replace the denominator by the corresponding lower bound above. Continuity of any fixed finite marked discrepancy at the endpoint suffices to choose an interval of positive length on which the strict marked inequality holds. Removing finitely many parameters leaves the simultaneous witnesses. For the stated full width, any 351 distinct positive parameters in that interval suffice.